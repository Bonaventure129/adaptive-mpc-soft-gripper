"""Bellows soft gripper closing on a deformable FEM sphere."""
import csv
import os
import sys
import numpy as np
import Sofa
import Sofa.Core

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS_DIR = os.path.join(PROJECT, "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

MESH = os.path.join(PROJECT, "meshes", "gripper", "finger.npz")
OBJECT_MESH = os.path.join(PROJECT, "meshes", "object", "sphere.npz")
RUN_NAME = os.environ.get("GRIPPER_RUN_NAME", "deformable")
SAVE_SNAPSHOT = os.environ.get("GRIPPER_SAVE_SNAPSHOT", "0") == "1"
INSPECT_CONTACTS = os.environ.get("GRIPPER_INSPECT_CONTACTS", "0") == "1"
MAX_STEPS = int(os.environ.get("GRIPPER_MAX_STEPS", "0"))
SIM_DURATION = float(os.environ.get("GRIPPER_SIM_DURATION", "3.0"))
DT = 0.005                     # s, simulation time step

N_FINGERS = 3
FINGER_OFFSET = 0.035          # m, gripping face to gripper axis at the base
MAX_PRESSURE = 16000.0         # Pa
RAMP_TIME = 1.0                # s
GRAVITY_ON = 1.3               # s, gravity starts after the fingers have closed
SPHERE_RADIUS = 0.030          # m
SPHERE_DEPTH = 0.048           # m below the finger bases
SPHERE_MASS = 0.005            # kg, light enough for these very soft fingers
OBJECT_YOUNG = float(os.environ.get("GRIPPER_OBJECT_YOUNG", "100000.0"))
OBJECT_POISSON = 0.45          # nearly incompressible soft elastic object
PATCH_CONE_DEG = 25.0          # angular radius around each finger axis for local dimple check
CONTACT_PROX_M = 0.0022        # proximity fallback matching LocalMinDistance alarmDistance
CONTACT_SAMPLE_STRIDE = 10     # compute proximity every N steps + final step
FRICTION = 0.8
YOUNG = 500000                 # Pa

if INSPECT_CONTACTS:
    try:
        from inspect_sofa_contacts import (
            inspect_contacts,
            inspect_contact_hierarchy,
            inspect_contact_pairs,
            inspect_live_contact,
        )
    except ImportError:
        inspect_contacts = None
        inspect_contact_hierarchy = None
        inspect_contact_pairs = None
        inspect_live_contact = None
else:
    inspect_contacts = None
    inspect_contact_hierarchy = None
    inspect_contact_pairs = None
    inspect_live_contact = None


class GraspController(Sofa.Core.Controller):

    def __init__(self, pressures, sphere_dofs, weight, **kwargs):
        Sofa.Core.Controller.__init__(self, **kwargs)
        self.pressures = pressures
        self.sphere_dofs = sphere_dofs
        self.weight = weight
        self.time, self.steps, self.pressure = 0.0, 0, 0.0
        self.finger_pressures = [0.0] * len(pressures)

    def onAnimateBeginEvent(self, event):
        self.time += event["dt"]
        value = MAX_PRESSURE * min(self.time / RAMP_TIME, 1.0)
        self.pressure = value
        self.finger_pressures = [value] * len(self.pressures)
        for p in self.pressures:
            p.value.value = [value]
        if self.time >= GRAVITY_ON:
            n_nodes = len(self.sphere_dofs.position.value)
            fz = (-9.81 * SPHERE_MASS) / max(n_nodes, 1)
            self.weight.forces.value = [[0.0, 0.0, fz] for _ in range(n_nodes)]
        self.steps += 1
        if self.steps % 10 == 0:
            z = np.asarray(self.sphere_dofs.position.value)[:, 2].mean()
            print(f"t={self.time:.2f} s  pressure={value / 1000:.1f} kPa  "
                  f"sphere height={z * 1000:.1f} mm")


class DataLogger(Sofa.Core.Controller):
    """Writes one CSV row per step, plus a short summary and optional snapshot."""

    def __init__(self, root, solver, fingers, finger_contacts,
                 sphere_collision_dofs, skin_rest, skin_tris, grasp, rest,
                 obj_rest, dt, **kwargs):
        Sofa.Core.Controller.__init__(self, **kwargs)
        self.root = root
        self.solver = solver
        self.fingers = fingers
        self.finger_contacts = finger_contacts
        self.sphere_collision_dofs = sphere_collision_dofs
        self.skin_rest = np.asarray(skin_rest, dtype=float)
        self.skin_rest_center = self.skin_rest.mean(axis=0)
        self.skin_rest_rad = np.linalg.norm(
            self.skin_rest - self.skin_rest_center, axis=1
        )
        self.skin_tris = np.asarray(skin_tris, dtype=int)
        self.grasp = grasp
        self.obj_rest = np.asarray(obj_rest, dtype=float)
        self.rest_center = self.obj_rest.mean(axis=0)
        rest_rel = self.obj_rest - self.rest_center
        self.rest_rad = np.linalg.norm(rest_rel, axis=1)
        self.rest_dir = rest_rel / (self.rest_rad[:, None] + 1e-12)

        cos_thresh = np.cos(np.deg2rad(PATCH_CONE_DEG))
        self.patch_masks = []
        for i in range(N_FINGERS):
            angle = 2.0 * np.pi * i / N_FINGERS
            axis = np.array([np.cos(angle), np.sin(angle), 0.0])
            self.patch_masks.append((self.rest_dir @ axis) > cos_thresh)

        tip = rest[:, 0] > rest[:, 0].max() - 0.004     # fingertip nodes
        self.tip, self.dt = np.where(tip)[0], dt
        folder = os.path.join(PROJECT, "results", "gripper")
        os.makedirs(folder, exist_ok=True)
        self.base_name = os.path.join(folder, f"{RUN_NAME}_dt{dt:.3f}")
        self.summary = self.base_name + "_summary.txt"
        self.file = open(self.base_name + "_grasp.csv", "w", newline="")
        self.writer = csv.writer(self.file)
        ids = range(len(fingers))
        self.writer.writerow(
            ["time_s", "pressure_Pa", "x_m", "y_m", "z_m",
             "vx_m_s", "vy_m_s", "vz_m_s"]
            + [f"normal_force{i}_N" for i in ids]
            + [f"tip_displacement{i}_m" for i in ids]
            + ["finger_finger_force_N", "net_force_z_on_sphere_N",
               "fingers_touching", "status",
               "obj_mean_disp_m", "obj_max_disp_m",
               "obj_elastic_rms_m", "obj_kabsch_rms_m",
               "obj_kabsch_max_m", "obj_kabsch_rot_deg",
               "obj_radial_comp_m", "obj_kabsch_radial_comp_m",
               "obj_patch_indent0_mm", "obj_patch_indent1_mm",
               "obj_patch_indent2_mm", "obj_patch_indent_mean_mm",
               "contact_nodes0", "contact_nodes1", "contact_nodes2"]
            + [f"pressure{i}_Pa" for i in ids])
        self.first_grip, self.peak = None, 0.0
        self.peak_deform, self.peak_kabsch = 0.0, 0.0
        self.step_count = 0
        self.last_snapshot = None
        self.snapshot_saved = False
        self.contact_inspected = False
        self.live_contact_inspected = False
        self.hierarchy_inspected = False
        self.pair_contact_inspected = False
        n_surf = len(self.skin_rest)
        self.cached_contact = (
            np.full(n_surf, -1, dtype=int),
            np.full(n_surf, np.inf, dtype=float),
            [0] * len(self.finger_contacts),
        )

    def contact_forces(self):
        """Normal force per finger from the object, and net force on it."""
        lam = np.array(self.solver.constraintForces.value)
        jacobians = [f.constraint.value.tocsr() for f in self.fingers]
        rows = []
        for jac in jacobians:
            size = np.diff(jac.indptr)
            rows.append(set(np.where((size > 0) & (size < 1000))[0]))
        normal = np.zeros(len(self.fingers))
        total = np.zeros(3)
        between = 0.0
        for i, jac in enumerate(jacobians):
            others = set().union(*(r for k, r in enumerate(rows) if k != i))
            for row in rows[i]:
                if row >= len(lam):
                    continue
                direction = np.asarray(jac[row].todense()).reshape(-1, 3).sum(0)
                total -= lam[row] * direction
                if row % 3 == 0:
                    if row in others:
                        between += lam[row] / 2
                    else:
                        normal[i] += lam[row]
        return normal, between, total

    def extract_contact_nodes(self, surface_pos, normal):
        """Associate sphere surface collision nodes with nearest finger."""
        n_nodes = len(surface_pos)
        finger_id = np.full(n_nodes, -1, dtype=int)
        min_dist = np.full(n_nodes, np.inf, dtype=float)

        for i, fc_dofs in enumerate(self.finger_contacts):
            if normal[i] <= 0.005:
                continue
            fc_pos = np.asarray(fc_dofs.position.value, dtype=float)
            if fc_pos.size == 0:
                continue
            diffs = surface_pos[:, None, :] - fc_pos[None, :, :]
            dists = np.linalg.norm(diffs, axis=2).min(axis=1)
            active = dists <= CONTACT_PROX_M
            closer = active & (dists < min_dist)
            finger_id[closer] = i
            min_dist[closer] = dists[closer]

        counts = [
            int(np.sum(finger_id == i))
            for i in range(len(self.finger_contacts))
        ]
        return finger_id, min_dist, counts

    @staticmethod
    def _kabsch_transform(src, dst):
        """Return aligned src, rotation R, and translation t mapping src -> dst."""
        src_c = src.mean(axis=0)
        dst_c = dst.mean(axis=0)
        h = (src - src_c).T @ (dst - dst_c)
        u, _, vt = np.linalg.svd(h)
        d = np.linalg.det(vt.T @ u.T)
        diag = np.diag([1.0, 1.0, 1.0 if d >= 0.0 else -1.0])
        r = vt.T @ diag @ u.T
        t = dst_c - r @ src_c
        aligned = (src @ r.T) + t
        cos_theta = np.clip((np.trace(r) - 1.0) * 0.5, -1.0, 1.0)
        rot_deg = float(np.degrees(np.arccos(cos_theta)))
        return aligned, r, t, rot_deg

    def _radial_compression(self, points, ref_points):
        center = points.mean(axis=0)
        ref_center = ref_points.mean(axis=0)
        vals = []
        for i in range(N_FINGERS):
            angle = 2.0 * np.pi * i / N_FINGERS
            axis = np.array([np.cos(angle), np.sin(angle), 0.0])
            proj_0 = np.abs((ref_points - ref_center) @ axis).max()
            proj_t = np.abs((points - center) @ axis).max()
            vals.append(max(0.0, proj_0 - proj_t))
        return float(np.mean(vals))

    def _patch_indentations_mm(self, pos_aligned):
        """Local inward radial dimple (mm) per finger contact patch."""
        aligned_rad = np.linalg.norm(pos_aligned - self.rest_center, axis=1)
        indents = []
        for mask in self.patch_masks:
            if np.any(mask):
                val = float((self.rest_rad[mask] - aligned_rad[mask]).max() * 1e3)
                indents.append(max(0.0, val))
            else:
                indents.append(0.0)
        return indents, float(np.mean(indents))

    def compute_deformation(self, pos, surface_pos, normal, t_val, compute_contacts):
        """Compute Kabsch metrics, local patch dimples, and surface contact info."""
        u = pos - self.obj_rest
        u_mean = u.mean(axis=0)
        u_rel = u - u_mean
        mean_disp = float(np.linalg.norm(u, axis=1).mean())
        max_disp = float(np.linalg.norm(u, axis=1).max())
        elastic_rms = float(np.sqrt(np.mean(np.sum(u_rel ** 2, axis=1))))
        raw_radial_comp = self._radial_compression(pos, self.obj_rest)

        if compute_contacts and np.all(np.isfinite(surface_pos)) and len(surface_pos) > 0:
            self.cached_contact = self.extract_contact_nodes(surface_pos, normal)
        finger_id, min_dist, contact_counts = self.cached_contact

        if np.all(np.isfinite(pos)) and len(pos) >= 3:
            try:
                pos_aligned, r_mat, t_vec, rot_deg = self._kabsch_transform(
                    pos, self.obj_rest
                )
                u_kabsch = pos_aligned - self.obj_rest
                kabsch_rms = float(np.sqrt(np.mean(np.sum(u_kabsch ** 2, axis=1))))
                kabsch_max = float(np.linalg.norm(u_kabsch, axis=1).max())
                kabsch_radial_comp = self._radial_compression(
                    pos_aligned, self.obj_rest
                )
                patch_indents_mm, patch_mean_mm = self._patch_indentations_mm(
                    pos_aligned
                )

                surface_aligned = (surface_pos @ r_mat.T) + t_vec
                surface_rad = np.linalg.norm(
                    surface_aligned - self.skin_rest_center, axis=1
                )
                contact_indents_mm = []
                for i in range(N_FINGERS):
                    m = finger_id == i
                    if np.any(m):
                        val = float(
                            (self.skin_rest_rad[m] - surface_rad[m]).max() * 1e3
                        )
                        contact_indents_mm.append(max(0.0, val))
                    else:
                        contact_indents_mm.append(0.0)

                self.last_snapshot = {
                    "time_s": np.array([t_val]),
                    "object_young_Pa": np.array([OBJECT_YOUNG]),
                    "obj_rest": self.obj_rest.copy(),
                    "skin_rest": self.skin_rest.copy(),
                    "skin_tris": self.skin_tris.copy(),
                    "pos_final": pos.copy(),
                    "surface_pos_final": surface_pos.copy(),
                    "pos_aligned_final": pos_aligned.copy(),
                    "surface_aligned_final": surface_aligned.copy(),
                    "R_final": r_mat,
                    "t_final": t_vec,
                    "rot_deg_final": np.array([rot_deg]),
                    "patch_indent_mm_final": np.array(patch_indents_mm),
                    "contact_finger_id": finger_id.copy(),
                    "contact_min_dist_m": min_dist.copy(),
                    "contact_normal_force_N": normal.copy(),
                    "contact_indent_mm_final": np.array(contact_indents_mm),
                    "contact_node_counts": np.array(contact_counts, dtype=int),
                }
            except np.linalg.LinAlgError:
                kabsch_rms, kabsch_max = elastic_rms, max_disp
                rot_deg = 0.0
                kabsch_radial_comp = raw_radial_comp
                patch_indents_mm, patch_mean_mm = [0.0] * N_FINGERS, 0.0
        else:
            kabsch_rms, kabsch_max = elastic_rms, max_disp
            rot_deg = 0.0
            kabsch_radial_comp = raw_radial_comp
            patch_indents_mm, patch_mean_mm = [0.0] * N_FINGERS, 0.0

        return (mean_disp, max_disp, elastic_rms,
                kabsch_rms, kabsch_max, rot_deg,
                raw_radial_comp, kabsch_radial_comp,
                patch_indents_mm, patch_mean_mm, contact_counts)

    def _write_snapshot_if_needed(self):
        if not SAVE_SNAPSHOT or self.snapshot_saved or self.last_snapshot is None:
            return
        snap_path = self.base_name + "_snapshot.npz"
        np.savez(snap_path, **self.last_snapshot)
        self.snapshot_saved = True
        print(f"Saved snapshot: {snap_path}", flush=True)

    def onAnimateEndEvent(self, event):
        t, pressure = self.grasp.time, self.grasp.pressure
        pos = np.asarray(self.grasp.sphere_dofs.position.value, dtype=float)
        surface_pos = np.asarray(
            self.sphere_collision_dofs.position.value, dtype=float
        )
        vel = np.asarray(self.grasp.sphere_dofs.velocity.value, dtype=float)
        position = pos.mean(axis=0)
        velocity = vel.mean(axis=0)
        normal, between, total = self.contact_forces()
        tips = [np.linalg.norm((f.position.value - f.rest_position.value)
                               [self.tip].mean(0)) for f in self.fingers]

        if inspect_contacts is not None and not self.contact_inspected and t >= 0.6:
            self.contact_inspected = True
            inspect_contacts(self.root, label=f"active_contact_t={t:.2f}s")

        if (inspect_live_contact is not None
                and not self.live_contact_inspected
                and t >= 0.6):
            self.live_contact_inspected = True
            inspect_live_contact(
                self.root, solver=self.solver, label=f"t={t:.2f}s"
            )

        if (inspect_contact_hierarchy is not None
                and not self.hierarchy_inspected
                and t >= 0.6):
            self.hierarchy_inspected = True
            inspect_contact_hierarchy(self.root, label=f"t={t:.2f}s")

        if (inspect_contact_pairs is not None
                and not self.pair_contact_inspected
                and t >= 0.6):
            self.pair_contact_inspected = True
            inspect_contact_pairs(
                self.root,
                sphere_col_dofs=self.sphere_collision_dofs,
                finger_contact_dofs=self.finger_contacts,
                label=f"t={t:.2f}s",
            )

        reached_steps = MAX_STEPS > 0 and (self.step_count + 1) >= MAX_STEPS
        reached_time = SIM_DURATION > 0 and t >= SIM_DURATION - 1e-9
        is_final_or_snap = SAVE_SNAPSHOT and (reached_steps or reached_time)
        compute_contacts = (
            (self.step_count % CONTACT_SAMPLE_STRIDE == 0) or is_final_or_snap
        )

        (mean_disp, max_disp, elastic_rms,
         kabsch_rms, kabsch_max, rot_deg,
         raw_radial_comp, kabsch_radial_comp,
         patch_indents_mm, patch_mean_mm,
         contact_counts) = self.compute_deformation(
            pos, surface_pos, normal, t, compute_contacts
        )
        self.peak_deform = max(self.peak_deform, elastic_rms)
        self.peak_kabsch = max(self.peak_kabsch, kabsch_rms)

        touching = int((normal > 0.005).sum())
        if position[2] < -(SPHERE_DEPTH + 0.05):
            status = "dropped"
        elif t < GRAVITY_ON:
            status = "closing"
        elif touching >= 2 and np.linalg.norm(velocity) < 0.005:
            status = "held"
        else:
            status = "moving"
        if touching and self.first_grip is None:
            self.first_grip = t
        self.peak = max(self.peak, normal.max())

        self.writer.writerow(
            [round(t, 4), pressure, *position, *velocity, *normal, *tips,
             between, total[2], touching, status,
             mean_disp, max_disp, elastic_rms, kabsch_rms, kabsch_max,
             rot_deg, raw_radial_comp, kabsch_radial_comp,
             *patch_indents_mm, patch_mean_mm,
             *contact_counts,
             *self.grasp.finger_pressures])
        self.file.flush()
        self.latest = {
            "time": t,
            "pressure": list(self.grasp.finger_pressures),
            "contact_forces": normal.tolist(),
            "deformation": [float(v) for v in tips],
            "position": [float(v) for v in position],
            "velocity": [float(v) for v in velocity],
            "held": status == "held",
            "object_deformation_m": kabsch_rms,
            "object_elastic_rms_m": elastic_rms,
            "object_kabsch_rms_m": kabsch_rms,
            "object_kabsch_max_m": kabsch_max,
            "object_kabsch_rot_deg": rot_deg,
            "object_radial_compression_m": kabsch_radial_comp,
            "object_raw_radial_compression_m": raw_radial_comp,
            "object_patch_indent_mm": patch_indents_mm,
            "object_patch_indent_mean_mm": patch_mean_mm,
            "contact_node_counts": contact_counts,
        }
        with open(self.summary, "w") as f:
            f.write(f"time_s: {t:.2f}\ntime_step_s: {self.dt}\n"
                    f"first_contact_s: {self.first_grip}\n"
                    f"peak_normal_force_N: {self.peak:.4f}\n"
                    f"sphere_height_m: {position[2]:.4f}\n"
                    f"net_contact_force_z_N: {total[2]:.4f}\n"
                    f"sphere_weight_N: {SPHERE_MASS * 9.81:.4f}\n"
                    f"object_young_Pa: {OBJECT_YOUNG:.1f}\n"
                    f"object_elastic_rms_m: {elastic_rms:.6f}\n"
                    f"object_peak_elastic_rms_m: {self.peak_deform:.6f}\n"
                    f"object_kabsch_rms_m: {kabsch_rms:.6f}\n"
                    f"object_peak_kabsch_rms_m: {self.peak_kabsch:.6f}\n"
                    f"object_kabsch_max_m: {kabsch_max:.6f}\n"
                    f"object_kabsch_rot_deg: {rot_deg:.4f}\n"
                    f"object_radial_comp_m: {raw_radial_comp:.6f}\n"
                    f"object_kabsch_radial_comp_m: {kabsch_radial_comp:.6f}\n"
                    f"object_patch_indent_mm: {[round(v, 5) for v in patch_indents_mm]}\n"
                    f"object_patch_indent_mean_mm: {patch_mean_mm:.5f}\n"
                    f"contact_node_counts: {contact_counts}\n"
                    f"fingers_touching: {touching}\nstatus: {status}\n")

        self.step_count += 1
        if reached_steps or reached_time:
            self._write_snapshot_if_needed()

    def onSimulationEndEvent(self, event):
        if SAVE_SNAPSHOT and not self.snapshot_saved and self.last_snapshot is not None:
            surface_pos = np.asarray(
                self.sphere_collision_dofs.position.value, dtype=float
            )
            normal, _, _ = self.contact_forces()
            pos = np.asarray(self.grasp.sphere_dofs.position.value, dtype=float)
            self.compute_deformation(pos, surface_pos, normal, self.grasp.time, True)
        self._write_snapshot_if_needed()
        self.close()

    def close(self):
        self._write_snapshot_if_needed()
        if hasattr(self, "file") and not self.file.closed:
            self.file.close()

    def __del__(self):
        try:
            self.close()
        except Exception:
            pass


def place(points, angle):
    """Finger hangs downwards, gripping face towards the central axis."""
    out = np.array([np.cos(angle), np.sin(angle), 0.0])
    down = np.array([0.0, 0.0, -1.0])
    side = np.cross(out, down)
    local = points - np.array([0.0, 0.008, 0.0])
    return (np.outer(local[:, 0], down) + np.outer(local[:, 1], side)
            + np.outer(local[:, 2] + FINGER_OFFSET, out))


def box_mesh(x, y, z):
    c = np.array([[x[i], y[j], z[k]] for i in (0, 1) for j in (0, 1)
                  for k in (0, 1)])
    faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1),
             (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    points = np.vstack([c[list(f)] for f in faces])
    triangles = []
    for i in range(0, 24, 4):
        triangles += [[i, i + 1, i + 2], [i, i + 2, i + 3]]
    return points, triangles


def cylinder_mesh(radius, bottom, top, sides=48):
    angle = np.linspace(0, 2 * np.pi, sides, endpoint=False)
    ring = np.c_[radius * np.cos(angle), radius * np.sin(angle)]
    low = np.c_[ring, np.full(sides, bottom)]
    high = np.c_[ring, np.full(sides, top)]
    points = np.vstack([low, high, low, high,
                        [[0, 0, bottom], [0, 0, top]]])
    triangles = []
    for i in range(sides):
        j = (i + 1) % sides
        triangles += [[i, j, sides + j], [i, sides + j, sides + i],
                      [4 * sides, 2 * sides + j, 2 * sides + i],
                      [4 * sides + 1, 3 * sides + i, 3 * sides + j]]
    return points, triangles


def add_mount(root):
    yellow, grey = [0.95, 0.75, 0.1, 1.0], [0.55, 0.57, 0.6, 1.0]
    parts = [("hub", cylinder_mesh(0.022, 0.018, 0.030), yellow),
             ("wrist", cylinder_mesh(0.014, 0.030, 0.062), grey)]
    for i in range(N_FINGERS):
        angle = 2 * np.pi * i / N_FINGERS
        for name, ranges in (
                ("clamp", ((-0.002, 0.010), (-0.002, 0.018), (-0.002, 0.019))),
                ("post", ((-0.028, -0.002), (0.002, 0.014), (0.004, 0.015))),
                ("arm", ((-0.028, -0.020), (0.002, 0.014),
                         (-FINGER_OFFSET, 0.004)))):
            points, triangles = box_mesh(*ranges)
            parts.append((f"{name}{i}", (place(points, angle), triangles),
                          yellow))
    mount = root.addChild("mount")
    for name, (points, triangles), colour in parts:
        part = mount.addChild(name)
        part.addObject("MeshTopology", name="topology",
                       position=points.tolist(), triangles=triangles)
        part.addObject("OglModel", src="@topology", color=colour)


def add_finger(root, data, index, angle):
    nodes = place(data["nodes"], angle)
    finger = root.addChild(f"finger{index}")
    finger.addObject("EulerImplicitSolver", firstOrder=True)
    finger.addObject("SparseLDLSolver", template="CompressedRowSparseMatrixMat3x3d")
    finger.addObject("TetrahedronSetTopologyContainer", name="topology",
                     position=nodes.tolist(), tetrahedra=data["tets"].tolist())
    finger.addObject("MechanicalObject", name="dofs", template="Vec3",
                     position=nodes.tolist())
    finger.addObject("UniformMass", totalMass=0.015)
    finger.addObject("TetrahedronFEMForceField", method="large",
                     youngModulus=YOUNG, poissonRatio=0.45)
    base = np.where(data["nodes"][:, 0] < 1e-4)[0]
    finger.addObject("RestShapeSpringsForceField", points=base.tolist(),
                     stiffness=1e9)
    finger.addObject("LinearSolverConstraintCorrection")

    def child(name, key):
        node = finger.addChild(name)
        node.addObject("MeshTopology", name="topology",
                       position=place(data[key + "_nodes"], angle).tolist(),
                       triangles=data[key + "_tris"].tolist())
        return node

    cavity = child("cavity", "cavity")
    cavity.addObject("MechanicalObject", position="@topology.position")
    pressure = cavity.addObject("SurfacePressureConstraint", template="Vec3",
                                triangles="@topology.triangles",
                                value=0.0, valueType="pressure")
    cavity.addObject("BarycentricMapping", mapForces=True, mapMasses=False)

    contact = child("contact", "contact")
    contact_dofs = contact.addObject("MechanicalObject",
                                      position="@topology.position")
    for model in ("TriangleCollisionModel", "LineCollisionModel",
                  "PointCollisionModel"):
        contact.addObject(model, group=10 + index)
    contact.addObject("BarycentricMapping")

    visual = child("visual", "skin")
    visual.addObject("OglModel", src="@topology", color=[0.85, 0.9, 0.95, 1.0])
    visual.addObject("BarycentricMapping", mapForces=False, mapMasses=False)
    return pressure, contact_dofs


def add_deformable_sphere(root, obj_data):
    """Add an unanchored Vec3 FEM sphere at z = -SPHERE_DEPTH."""
    offset = np.array([0.0, 0.0, -SPHERE_DEPTH])
    nodes = np.asarray(obj_data["nodes"], dtype=float) + offset
    tets = np.asarray(obj_data["tets"], dtype=int)
    skin_nodes = np.asarray(obj_data["skin_nodes"], dtype=float) + offset
    skin_tris = np.asarray(obj_data["skin_tris"], dtype=int)

    ball = root.addChild("sphere")
    ball.addObject("EulerImplicitSolver", firstOrder=True)
    ball.addObject("SparseLDLSolver", template="CompressedRowSparseMatrixMat3x3d")
    ball.addObject("TetrahedronSetTopologyContainer", name="topology",
                   position=nodes.tolist(), tetrahedra=tets.tolist())
    dofs = ball.addObject("MechanicalObject", name="dofs", template="Vec3",
                          position=nodes.tolist())
    ball.addObject("UniformMass", totalMass=SPHERE_MASS)
    ball.addObject("TetrahedronFEMForceField", method="large",
                   youngModulus=OBJECT_YOUNG, poissonRatio=OBJECT_POISSON)
    weight = ball.addObject("ConstantForceField",
                            forces=[[0.0, 0.0, 0.0] for _ in range(len(nodes))])
    ball.addObject("LinearSolverConstraintCorrection")

    shape = ball.addChild("collision")
    shape.addObject("MeshTopology", name="topology",
                    position=skin_nodes.tolist(), triangles=skin_tris.tolist())
    col_dofs = shape.addObject("MechanicalObject", template="Vec3",
                               position="@topology.position")
    for model in ("TriangleCollisionModel", "LineCollisionModel",
                  "PointCollisionModel"):
        shape.addObject(model, group=1)
    shape.addObject("BarycentricMapping", mapForces=True, mapMasses=False)

    look = ball.addChild("visual")
    look.addObject("MeshTopology", name="topology",
                   position=skin_nodes.tolist(), triangles=skin_tris.tolist())
    look.addObject("OglModel", src="@topology", color=[0.6, 0.9, 0.2, 1.0])
    look.addObject("BarycentricMapping", mapForces=False, mapMasses=False)
    return dofs, col_dofs, weight, nodes, skin_nodes, skin_tris


def createScene(root):
    root.dt = DT
    root.gravity = [0.0, 0.0, 0.0]
    root.addObject("RequiredPlugin", pluginName=[
        "Sofa.Component.AnimationLoop",
        "Sofa.Component.Collision.Detection.Algorithm",
        "Sofa.Component.Collision.Detection.Intersection",
        "Sofa.Component.Collision.Geometry",
        "Sofa.Component.Collision.Response.Contact",
        "Sofa.Component.Constraint.Lagrangian.Correction",
        "Sofa.Component.Constraint.Lagrangian.Solver",
        "Sofa.Component.LinearSolver.Direct",
        "Sofa.Component.MechanicalLoad",
        "Sofa.Component.IO.Mesh",
        "Sofa.Component.Mapping.Linear",
        "Sofa.Component.Mapping.NonLinear",
        "Sofa.Component.Mass",
        "Sofa.Component.ODESolver.Backward",
        "Sofa.Component.SolidMechanics.FEM.Elastic",
        "Sofa.Component.SolidMechanics.Spring",
        "Sofa.Component.StateContainer",
        "Sofa.Component.Topology.Container.Constant",
        "Sofa.Component.Topology.Container.Dynamic",
        "Sofa.Component.Visual",
        "Sofa.GL.Component.Rendering3D",
        "SoftRobots",
    ])
    root.addObject("VisualStyle", displayFlags="showVisualModels")
    root.addObject("InteractiveCamera", position=[0.19, -0.19, 0.04],
                   lookAt=[0.0, 0.0, -0.025], zNear=0.001, zFar=2.0)
    root.addObject("FreeMotionAnimationLoop")
    solver = root.addObject("BlockGaussSeidelConstraintSolver",
                            maxIterations=250, tolerance=1e-7,
                            computeConstraintForces=True)
    root.addObject("CollisionPipeline")
    root.addObject("BruteForceBroadPhase")
    root.addObject("BVHNarrowPhase")
    root.addObject("LocalMinDistance", alarmDistance=0.002,
                   contactDistance=0.0008)
    root.addObject("CollisionResponse", response="FrictionContactConstraint",
                   responseParams=f"mu={FRICTION}")

    data = np.load(MESH)
    finger_built = [add_finger(root, data, i, 2 * np.pi * i / N_FINGERS)
                    for i in range(N_FINGERS)]
    pressures = [p for p, _ in finger_built]
    finger_contacts = [c for _, c in finger_built]

    obj_data = np.load(OBJECT_MESH)
    (sphere_dofs, sphere_col_dofs, weight,
     obj_rest, skin_rest, skin_tris) = add_deformable_sphere(root, obj_data)

    add_mount(root)
    grasp = root.addObject(GraspController(pressures, sphere_dofs, weight,
                                           name="controller"))
    fingers = [root.getChild(f"finger{i}").dofs for i in range(N_FINGERS)]
    root.addObject(DataLogger(root, solver, fingers, finger_contacts,
                              sphere_col_dofs, skin_rest, skin_tris, grasp,
                              data["nodes"], obj_rest, root.dt.value,
                              name="logger"))

    if inspect_contacts is not None:
        inspect_contacts(root, label="scene_init")

    return root