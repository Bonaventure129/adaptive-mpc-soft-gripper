import os
from collections import Counter
import gmsh
import numpy as np

# ---------- Finger design (mm) ----------
LENGTH, WIDTH, HEIGHT = 88.0, 16.0, 17.0
SPINE = 4.0                      # bottom (gripping) layer
BASE_LEN = 9.0
N_BELLOWS, PITCH, FIRST, THICK = 11, 7.0, 13.0, 5.5
WALL = 1.4

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(PROJECT, "meshes", "gripper")
os.makedirs(OUT, exist_ok=True)

gmsh.initialize()
gmsh.option.setNumber("General.Terminal", 0)
occ = gmsh.model.occ

def box(x0, x1, y0, y1, z0, z1):
    return (3, occ.addBox(x0, y0, z0, x1 - x0, y1 - y0, z1 - z0))

def rounded_box(x0, x1, y0, y1, z1, radius):
    """Box whose two long top edges are rounded."""
    b = box(x0, x1, y0, y1, 0, z1)
    occ.synchronize()
    edges = []
    for dim, tag in gmsh.model.getBoundary([b], combined=False,
                                           oriented=False, recursive=False):
        for _, e in gmsh.model.getBoundary([(dim, tag)], combined=False,
                                           oriented=False, recursive=False):
            bx0, _, bz0, bx1, _, bz1 = gmsh.model.occ.getBoundingBox(1, e)
            if bz0 > z1 - 0.1 and bx1 - bx0 > (x1 - x0) - 0.1:
                edges.append(e)
    return occ.fillet([b[1]], sorted(set(edges)), [radius])[0]

def union(parts):
    return occ.fuse(parts[:1], parts[1:])[0]

centres = [FIRST + i * PITCH for i in range(N_BELLOWS)]
half = THICK / 2
solid = [box(0, LENGTH, 0, WIDTH, 0, SPINE), box(0, BASE_LEN, 0, WIDTH, 0, HEIGHT)]
air = [box(centres[0], centres[-1], 6, 10, 2.0, 3.5)]          # air channel
for c in centres:
    solid.append(box(c - half, c + half, 0, WIDTH, 2, HEIGHT))
    air.append(box(c - half + WALL, c + half - WALL, 1.5, WIDTH - 1.5,
                   2.0, HEIGHT - 1.5))

body = occ.intersect(union(solid), [rounded_box(0, LENGTH, 0, WIDTH, HEIGHT, 5.0)])[0]
cavity = occ.intersect(union(air), [rounded_box(0, LENGTH, 1.5, WIDTH - 1.5,
                                                HEIGHT - 1.5, 4.0)])[0]
result = occ.cut(body, cavity)[0]
occ.synchronize()
assert len([v for v in result if v[0] == 3]) == 1, "expected one solid"

gmsh.option.setNumber("Mesh.CharacteristicLengthMin", 1.4)
gmsh.option.setNumber("Mesh.CharacteristicLengthMax", 2.6)
gmsh.model.mesh.generate(3)
tags, coords, _ = gmsh.model.mesh.getNodes()
_, tet_nodes = gmsh.model.mesh.getElementsByType(4)
gmsh.finalize()

used = np.unique(tet_nodes)
lookup = {t: i for i, t in enumerate(tags)}
pts = coords.reshape(-1, 3)[[lookup[t] for t in used]]
remap = {t: i for i, t in enumerate(used)}
tets = np.array([remap[t] for t in tet_nodes]).reshape(-1, 4)

# Surfaces: faces used by only one tetrahedron, normals pointing out of rubber
faces = []
for t in tets:
    for k in range(4):
        f = [t[j] for j in range(4) if j != k]
        a, b, c = pts[f]
        if np.dot(np.cross(b - a, c - a), pts[t[k]] - a) > 0:
            f[1], f[2] = f[2], f[1]
        faces.append(f)
count = Counter(tuple(sorted(f)) for f in faces)
skin = [f for f in faces if count[tuple(sorted(f))] == 1]

parent = list(range(len(pts)))
def find(i):
    while parent[i] != i:
        parent[i] = parent[parent[i]]
        i = parent[i]
    return i
for a, b, c in skin:
    parent[find(b)] = find(a)
    parent[find(c)] = find(a)
shells = {}
for f in skin:
    shells.setdefault(find(f[0]), []).append(f)
assert len(shells) == 2, f"expected 2 surfaces, found {len(shells)}"
outer, inner = sorted(shells.values(), reverse=True,
                      key=lambda s: np.ptp(pts[np.unique(s)], axis=0).prod())
inner = [[a, c, b] for a, b, c in inner]      # cavity normals into the rubber

def compact(tris):
    tris = np.array(tris)
    ids = np.unique(tris)
    return pts[ids] / 1000.0, np.searchsorted(ids, tris)

# Only the flat gripping face and tip need collision triangles
contact = [f for f in outer if pts[f, 2].max() < 3.0]

data = {"nodes": pts / 1000.0, "tets": tets}
for name, tris in (("skin", outer), ("cavity", inner), ("contact", contact)):
    data[name + "_nodes"], data[name + "_tris"] = compact(tris)
np.savez(os.path.join(OUT, "finger.npz"), **data)
print(f"Nodes: {len(pts)}  Tetrahedra: {len(tets)}  "
      f"Contact triangles: {len(contact)}")
