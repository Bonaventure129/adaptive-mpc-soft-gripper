"""Synchronized /gripper/state_sync publisher for the SOFA-ROS 2 bridge.

Publishes the 12-element layout expected by StiffnessEstimatorNode:
    [sim_time_s, step, f0, f1, f2, d0, d1, d2, m0, m1, m2, vz_m_s]

Keeps SOFA physics and sync.launch.py untouched; contact masks derived from
provisional forces/node counts are explicitly labeled as provisional.
"""
import numpy as np
from std_msgs.msg import Float64MultiArray


class StateSyncPublisher:
    """Publishes monotonic, step-aligned gripper and object telemetry."""

    def __init__(self, ros_node, topic="/gripper/state_sync", min_force_N=0.005):
        self.node = ros_node
        self.topic = topic
        self.min_force_N = float(min_force_N)
        self.pub = ros_node.create_publisher(Float64MultiArray, topic, 20)
        self._last_step = -1

    def publish_sample(
        self,
        sim_time_s,
        step,
        forces_3,
        indents_3,
        mask_3,
        vz_m_s,
    ):
        step_int = int(step)
        if step_int <= self._last_step:
            return False
        self._last_step = step_int

        forces = np.asarray(forces_3, dtype=float)
        indents = np.asarray(indents_3, dtype=float)
        if forces.size < 3 or indents.size < 3:
            return False

        msg = Float64MultiArray()
        msg.data = [
            float(sim_time_s),
            float(step_int),
            float(forces[0]),
            float(forces[1]),
            float(forces[2]),
            float(indents[0]),
            float(indents[1]),
            float(indents[2]),
            1.0 if bool(mask_3[0]) else 0.0,
            1.0 if bool(mask_3[1]) else 0.0,
            1.0 if bool(mask_3[2]) else 0.0,
            float(vz_m_s),
        ]
        self.pub.publish(msg)
        return True

    def publish_from_logger(self, logger, step):
        """Extract latest values from DataLogger without altering physics."""
        latest = getattr(logger, "latest", None)
        if not latest:
            return False

        forces = latest.get("contact_forces", [0.0, 0.0, 0.0])
        indents = latest.get("object_patch_indent_mm", [0.0, 0.0, 0.0])
        node_counts = latest.get("contact_node_counts", [0, 0, 0])
        vel = latest.get("velocity", [0.0, 0.0, 0.0])

        mask = [
            (int(node_counts[i]) > 0) or (float(forces[i]) > self.min_force_N)
            for i in range(3)
        ]
        return self.publish_sample(
            sim_time_s=latest.get("time", 0.0),
            step=step,
            forces_3=forces,
            indents_3=indents,
            mask_3=mask,
            vz_m_s=vel[2] if len(vel) >= 3 else 0.0,
        )