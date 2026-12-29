"""Bellows soft gripper closing on a rigid sphere."""
import csv
import os
import numpy as np
import Sofa
import Sofa.Core

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MESH = os.path.join(PROJECT, "meshes", "gripper", "finger.npz")
RUN_NAME = "baseline"         # prefix of the result files
DT = 0.005                     # s, simulation time step

N_FINGERS = 3
FINGER_OFFSET = 0.035      # m, gripping face to gripper axis at the base
MAX_PRESSURE = 16000.0     # Pa
RAMP_TIME = 1.0            # s
GRAVITY_ON = 1.3           # s, gravity starts after the fingers have closed
SPHERE_RADIUS = 0.030      # m
SPHERE_DEPTH = 0.048       # m below the finger bases
SPHERE_MASS = 0.005        # kg, light enough for these very soft fingers
FRICTION = 0.8
YOUNG = 500000             # Pa


class GraspController(Sofa.Core.Controller):

    def __init__(self, pressures, sphere, weight, **kwargs):
        Sofa.Core.Controller.__init__(self, **kwargs)
        self.pressures, self.sphere, self.weight = pressures, sphere, weight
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
            self.weight.forces.value = [[0, 0, -9.81 * SPHERE_MASS, 0, 0, 0]]
        self.steps += 1
        if self.steps % 10 == 0:
            z = self.sphere.position.value[0][2]
            print(f"t={self.time:.2f} s  pressure={value / 1000:.1f} kPa  "
                  f"sphere height={z * 1000:.1f} mm")


class DataLogger(Sofa.Core.Controller):
    """Writes one CSV row per step, plus a short summary file."""

    def __init__(self, solver, fingers, grasp, rest, dt, **kwargs):
        Sofa.Core.Controller.__init__(self, **kwargs)
        self.solver, self.fingers, self.grasp = solver, fingers, grasp
        tip = rest[:, 0] > rest[:, 0].max() - 0.004     # fingertip nodes
        self.tip, self.dt = np.where(tip)[0], dt
        folder = os.path.join(PROJECT, "results", "gripper")
        os.makedirs(folder, exist_ok=True)
        name = os.path.join(folder, f"{RUN_NAME}_dt{dt:.3f}")
        self.summary = name + "_summary.txt"
        self.file = open(name + "_grasp.csv", "w", newline="")
        self.writer = csv.writer(self.file)
        ids = range(len(fingers))
        self.writer.writerow(
            ["time_s", "pressure_Pa", "x_m", "y_m", "z_m",
             "vx_m_s", "vy_m_s", "vz_m_s"]
            + [f"normal_force{i}_N" for i in ids]
            + [f"tip_displacement{i}_m" for i in ids]
            + ["finger_finger_force_N", "net_force_z_on_sphere_N",
               "fingers_touching", "status"]
            + [f"pressure{i}_Pa" for i in ids])
        self.first_grip, self.peak = None, 0.0

    def contact_forces(self):
        """Normal force per finger from the sphere, and net force on it."""
        # Every body is quasi-static (firstOrder), so these are forces in N
        lam = np.array(self.solver.constraintForces.value)
        jacobians = [f.constraint.value.tocsr() for f in self.fingers]
        rows = []
        for jac in jacobians:
            size = np.diff(jac.indptr)
            # contact rows touch a few nodes; the pressure row touches many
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
                total -= lam[row] * direction      # reaction on the sphere
                if row % 3 == 0:                   # rows: normal, friction x2
                    if row in others:
                        between += lam[row] / 2
                    else:
                        normal[i] += lam[row]
        return normal, between, total

    def onAnimateEndEvent(self, event):
        t, pressure = self.grasp.time, self.grasp.pressure
        position = self.grasp.sphere.position.value[0][:3]
        velocity = self.grasp.sphere.velocity.value[0][:3]
        normal, between, total = self.contact_forces()
        tips = [np.linalg.norm((f.position.value - f.rest_position.value)
                               [self.tip].mean(0)) for f in self.fingers]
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
             between, total[2], touching, status, *self.grasp.finger_pressures])
        self.file.flush()
        self.latest = {
            "time": t, "pressure": list(self.grasp.finger_pressures),
            "contact_forces": normal.tolist(),
            "deformation": [float(v) for v in tips],
            "position": [float(v) for v in position],
            "velocity": [float(v) for v in velocity],
            "held": status == "held"}
        with open(self.summary, "w") as f:
            f.write(f"time_s: {t:.2f}\ntime_step_s: {self.dt}\n"
                    f"first_contact_s: {self.first_grip}\n"
                    f"peak_normal_force_N: {self.peak:.4f}\n"
                    f"sphere_height_m: {position[2]:.4f}\n"
                    f"net_contact_force_z_N: {total[2]:.4f}\n"
                    f"sphere_weight_N: {SPHERE_MASS * 9.81:.4f}\n"
                    f"fingers_touching: {touching}\nstatus: {status}\n")


def place(points, angle):
    """Finger hangs downwards, gripping face towards the central axis."""
    out = np.array([np.cos(angle), np.sin(angle), 0.0])
    down = np.array([0.0, 0.0, -1.0])
    side = np.cross(out, down)
    local = points - np.array([0.0, 0.008, 0.0])      # centre the width
    return (np.outer(local[:, 0], down) + np.outer(local[:, 1], side)
            + np.outer(local[:, 2] + FINGER_OFFSET, out))


def icosphere(radius, subdivisions=2):
    """Triangle mesh of a sphere, used for both contact and drawing."""
    t = (1 + 5 ** 0.5) / 2
    v = [np.array(p, float) for p in
         [(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t),
          (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]]
    v = [p / np.linalg.norm(p) for p in v]
    f = [(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),
         (11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),
         (4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
    for _ in range(subdivisions):
        cache, new = {}, []
        def mid(a, b):
            key = (min(a, b), max(a, b))
            if key not in cache:
                m = v[a] + v[b]
                v.append(m / np.linalg.norm(m))
                cache[key] = len(v) - 1
            return cache[key]
        for a, b, c in f:
            ab, bc, ca = mid(a, b), mid(b, c), mid(c, a)
            new += [(a, ab, ca), (b, bc, ab), (c, ca, bc), (ab, bc, ca)]
        f = new
    return (np.array(v) * radius).tolist(), [list(x) for x in f]


def box_mesh(x, y, z):
    """Box from (min, max) ranges, with separate vertices for flat shading."""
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
    """Gripper body joining the fingers (drawn only; the bases are fixed)."""
    yellow, grey = [0.95, 0.75, 0.1, 1.0], [0.55, 0.57, 0.6, 1.0]
    parts = [("hub", cylinder_mesh(0.022, 0.018, 0.030), yellow),
             ("wrist", cylinder_mesh(0.014, 0.030, 0.062), grey)]
    for i in range(N_FINGERS):
        angle = 2 * np.pi * i / N_FINGERS
        # Ranges are in finger coordinates: x downwards, z outwards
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
    contact.addObject("MechanicalObject", position="@topology.position")
    for model in ("TriangleCollisionModel", "LineCollisionModel",
                  "PointCollisionModel"):
        contact.addObject(model, group=10 + index)   # no self-contact
    contact.addObject("BarycentricMapping")

    visual = child("visual", "skin")
    visual.addObject("OglModel", src="@topology", color=[0.85, 0.9, 0.95, 1.0])
    visual.addObject("BarycentricMapping", mapForces=False, mapMasses=False)
    return pressure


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
    pressures = [add_finger(root, data, i, 2 * np.pi * i / N_FINGERS)
                 for i in range(N_FINGERS)]

    # Rigid sphere (make it deformable once grasping works)
    pose = [0.0, 0.0, -SPHERE_DEPTH, 0.0, 0.0, 0.0, 1.0]
    ball = root.addChild("sphere")
    # Must match the fingers: mixing first and second order breaks
    # action = reaction at the contacts
    ball.addObject("EulerImplicitSolver", firstOrder=True)
    ball.addObject("SparseLDLSolver", template="CompressedRowSparseMatrixd")
    state = ball.addObject("MechanicalObject", template="Rigid3", position=pose)
    ball.addObject("UniformMass", totalMass=SPHERE_MASS)
    weight = ball.addObject("ConstantForceField",
                            forces=[[0.0] * 6])     # gravity on the sphere only
    ball.addObject("LinearSolverConstraintCorrection")

    points, triangles = icosphere(SPHERE_RADIUS)
    shape = ball.addChild("collision")
    shape.addObject("MeshTopology", name="topology", position=points,
                    triangles=triangles)
    shape.addObject("MechanicalObject", template="Vec3",
                    position="@topology.position")
    for model in ("TriangleCollisionModel", "LineCollisionModel",
                  "PointCollisionModel"):
        shape.addObject(model, group=1)
    shape.addObject("RigidMapping")

    look = ball.addChild("visual")
    look.addObject("MeshTopology", name="topology", position=points,
                   triangles=triangles)
    look.addObject("OglModel", src="@topology", color=[0.6, 0.9, 0.2, 1.0])
    look.addObject("RigidMapping")

    add_mount(root)
    grasp = root.addObject(GraspController(pressures, state, weight,
                                           name="controller"))
    fingers = [root.getChild(f"finger{i}").dofs for i in range(N_FINGERS)]
    root.addObject(DataLogger(solver, fingers, grasp, data["nodes"],
                              root.dt.value, name="logger"))
    return root
