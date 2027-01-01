"""Standalone ROS 2 Jazzy stiffness estimator node with step-sync support."""
import math
import numpy as np
import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool, Float64, Float64MultiArray, Int32, String

from stiffness_estimator import ContactStiffnessRLS, ViscoelasticRLS


class StiffnessEstimatorNode(Node):
    def __init__(self):
        super().__init__("stiffness_estimator")

        self.declare_parameter("dt", 0.005)
        self.declare_parameter("forgetting_factor", 0.995)
        self.declare_parameter("min_force_N", 0.005)
        self.declare_parameter("min_indent_mm", 0.001)
        self.declare_parameter("min_updates_for_valid", 15)
        self.declare_parameter("require_all_three", True)
        self.declare_parameter("enable_viscoelastic", False)
        self.declare_parameter("signed_vertical_forces", False)
        self.declare_parameter("use_sync_topic", True)
        self.declare_parameter("sphere_mass_kg", 0.005)
        self.declare_parameter("gravity_z_m_s2", -9.81)
        self.declare_parameter("force_provenance", "provisional_jacobian_row_mod3")
        self.declare_parameter("indent_provenance", "proxy_patch_radial_mm")

        self.dt = float(self.get_parameter("dt").value)
        lam = float(self.get_parameter("forgetting_factor").value)
        min_f = float(self.get_parameter("min_force_N").value)
        min_d = float(self.get_parameter("min_indent_mm").value)
        min_upd = int(self.get_parameter("min_updates_for_valid").value)
        self.require_all_three = bool(self.get_parameter("require_all_three").value)
        self.enable_viscoelastic = bool(self.get_parameter("enable_viscoelastic").value)
        self.signed_vertical_forces = bool(self.get_parameter("signed_vertical_forces").value)
        self.use_sync_topic = bool(self.get_parameter("use_sync_topic").value)
        self.mass = float(self.get_parameter("sphere_mass_kg").value)
        self.gz = float(self.get_parameter("gravity_z_m_s2").value)
        self.force_provenance = str(self.get_parameter("force_provenance").value)
        self.indent_provenance = str(self.get_parameter("indent_provenance").value)

        self.stiffness_estimators = [
            ContactStiffnessRLS(
                dt=self.dt, forgetting_factor=lam, min_force_N=min_f,
                min_indent_mm=min_d, min_updates_for_valid=min_upd,
            )
            for _ in range(3)
        ]
        self.visco_estimators = (
            [
                ViscoelasticRLS(dt=self.dt, forgetting_factor=lam, min_force_N=min_f, min_indent_mm=min_d)
                for _ in range(3)
            ]
            if self.enable_viscoelastic else None
        )

        self.latest_forces = None
        self.latest_indents = None
        self.latest_mask = [False, False, False]
        self.latest_vz = 0.0
        self.latest_sim_time = None
        self.prev_sim_time = None
        self.prev_vz = None
        self.fingers_touching = 0
        self.last_step = None
        self.dropped_out_of_order = 0

        if self.use_sync_topic:
            # Expected layout: [sim_time_s, step, f0..2, d0..2, mask0..2, vz]
            self.create_subscription(Float64MultiArray, "/gripper/state_sync", self._on_sync, 20)
        else:
            self.create_subscription(Float64MultiArray, "/gripper/contact_forces_N", self._on_forces, 10)
            self.create_subscription(Float64MultiArray, "/object/patch_indent_mm", self._on_indents, 10)
            self.create_subscription(Float64MultiArray, "/gripper/contact_mask", self._on_mask, 10)
            self.create_subscription(Int32, "/gripper/fingers_touching", self._on_touching, 10)
            self.create_subscription(Float64, "/object/vz_m_s", self._on_vz, 10)
            self.create_subscription(Float64, "/sim/time_s", self._on_sim_time, 10)
            self.timer = self.create_timer(self.dt, self._process_latest)

        self.pub_k_fingers = self.create_publisher(Float64MultiArray, "/object/estimated_stiffness_fingers_N_m", 10)
        self.pub_c_fingers = self.create_publisher(Float64MultiArray, "/object/estimated_damping_fingers_Ns_m", 10)
        self.pub_k_proxy = self.create_publisher(Float64, "/object/estimated_stiffness_sum_proxy_N_m", 10)
        self.pub_valid = self.create_publisher(Bool, "/object/stiffness_valid", 10)
        self.pub_damping_valid = self.create_publisher(Bool, "/object/damping_identifiable", 10)
        self.pub_eq_res = self.create_publisher(Float64, "/object/force_balance_residual_z_N", 10)
        self.pub_eq_valid = self.create_publisher(Bool, "/object/force_balance_valid", 10)
        self.pub_meta = self.create_publisher(String, "/object/stiffness_provenance", 10)

    def _on_sync(self, msg):
        if len(msg.data) < 12:
            return
        d = msg.data
        sim_time = float(d[0])
        step = int(round(float(d[1])))

        if self.last_step is not None and step <= self.last_step:
            self.dropped_out_of_order += 1
            self.get_logger().warning(
                f"Dropping non-increasing / duplicate sync sample: step={step} <= last_step={self.last_step} "
                f"(total_dropped={self.dropped_out_of_order})"
            )
            return

        self.last_step = step
        self.latest_sim_time = sim_time
        self.latest_forces = np.asarray(d[2:5], dtype=float)
        self.latest_indents = np.asarray(d[5:8], dtype=float)
        self.latest_mask = [bool(x > 0.5) for x in d[8:11]]
        self.fingers_touching = int(sum(self.latest_mask))
        self.latest_vz = float(d[11])
        self._process_latest()

    def _on_forces(self, msg):
        if len(msg.data) >= 3:
            self.latest_forces = np.asarray(msg.data[:3], dtype=float)

    def _on_indents(self, msg):
        if len(msg.data) >= 3:
            self.latest_indents = np.asarray(msg.data[:3], dtype=float)

    def _on_mask(self, msg):
        if len(msg.data) >= 3:
            self.latest_mask = [bool(x > 0.5) for x in msg.data[:3]]

    def _on_touching(self, msg):
        self.fingers_touching = int(msg.data)

    def _on_vz(self, msg):
        self.latest_vz = float(msg.data)

    def _on_sim_time(self, msg):
        self.latest_sim_time = float(msg.data)

    def _process_latest(self):
        if self.latest_forces is None or self.latest_indents is None:
            return

        step_dt = self.dt
        if self.latest_sim_time is not None and self.prev_sim_time is not None:
            dt_sim = self.latest_sim_time - self.prev_sim_time
            if dt_sim > 1e-6:
                step_dt = dt_sim
        self.prev_sim_time = self.latest_sim_time

        k_vals, c_vals, valid_flags, damp_flags, clamped_flags = [], [], [], [], []
        for i in range(3):
            active_i = bool(self.latest_mask[i])
            res_k = self.stiffness_estimators[i].update(
                self.latest_forces[i], self.latest_indents[i], in_contact=active_i, dt=step_dt
            )
            k_vals.append(res_k["stiffness_N_m"])
            valid_flags.append(res_k["valid"])
            clamped_flags.append(res_k["clamped"])
            if self.visco_estimators is not None:
                res_c = self.visco_estimators[i].update(
                    self.latest_forces[i], self.latest_indents[i], in_contact=active_i, dt=step_dt
                )
                c_vals.append(res_c["damping_Ns_m"])
                damp_flags.append(res_c["damping_identifiable"])
            else:
                c_vals.append(0.0)
                damp_flags.append(False)

        active_indices = [i for i, m in enumerate(self.latest_mask) if m]
        if self.require_all_three:
            stiffness_valid = bool(self.fingers_touching >= 2 and all(valid_flags))
            damping_valid = bool(self.fingers_touching >= 2 and all(damp_flags))
        else:
            stiffness_valid = bool(len(active_indices) >= 2 and all(valid_flags[i] for i in active_indices))
            damping_valid = bool(len(active_indices) >= 2 and all(damp_flags[i] for i in active_indices))

        self.pub_k_fingers.publish(Float64MultiArray(data=[float(v) for v in k_vals]))
        self.pub_c_fingers.publish(Float64MultiArray(data=[float(v) for v in c_vals]))
        proxy_val = float(sum(k_vals[i] for i in active_indices)) if stiffness_valid else math.nan
        self.pub_k_proxy.publish(Float64(data=proxy_val))
        self.pub_valid.publish(Bool(data=stiffness_valid))
        self.pub_damping_valid.publish(Bool(data=damping_valid))

        eq_valid = False
        eq_res = math.nan
        if self.signed_vertical_forces and self.prev_vz is not None and step_dt > 0.0:
            az = (self.latest_vz - self.prev_vz) / step_dt
            eq_res = float(np.sum(self.latest_forces) + self.mass * self.gz - self.mass * az)
            eq_valid = True
        self.prev_vz = self.latest_vz
        self.pub_eq_res.publish(Float64(data=eq_res))
        self.pub_eq_valid.publish(Bool(data=eq_valid))

        self.pub_meta.publish(String(
            data=(
                f"status=provisional;sync={self.use_sync_topic};"
                f"force={self.force_provenance};indent={self.indent_provenance};"
                f"dropped_out_of_order={self.dropped_out_of_order};"
                f"clamped={clamped_flags};sum_is_unvalidated_proxy=True"
            )
        ))


def main(args=None):
    rclpy.init(args=args)
    node = StiffnessEstimatorNode()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()