import os
from collections import Counter
import gmsh
import numpy as np

RADIUS_MM = 30.0
PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(PROJECT, "meshes", "object")
os.makedirs(OUT, exist_ok=True)

gmsh.initialize()
gmsh.option.setNumber("General.Terminal", 0)
gmsh.model.occ.addSphere(0.0, 0.0, 0.0, RADIUS_MM)
gmsh.model.occ.synchronize()

# Coarse-to-medium tet mesh for fast Stage 3 lockstep runs; refine later for papers
gmsh.option.setNumber("Mesh.CharacteristicLengthMin", 3.0)
gmsh.option.setNumber("Mesh.CharacteristicLengthMax", 5.5)
gmsh.model.mesh.generate(3)

tags, coords, _ = gmsh.model.mesh.getNodes()
_, tet_nodes = gmsh.model.mesh.getElementsByType(4)
gmsh.finalize()

used = np.unique(tet_nodes)
lookup = {t: i for i, t in enumerate(tags)}
pts = coords.reshape(-1, 3)[[lookup[t] for t in used]]
remap = {t: i for i, t in enumerate(used)}
tets = np.array([remap[t] for t in tet_nodes]).reshape(-1, 4)

# Ensure positive signed tetrahedral volume
p0, p1, p2, p3 = pts[tets[:, 0]], pts[tets[:, 1]], pts[tets[:, 2]], pts[tets[:, 3]]
signed_vol = np.einsum("ij,ij->i", np.cross(p1 - p0, p2 - p0), p3 - p0) / 6.0
flip = signed_vol < 0
tets[flip, 1], tets[flip, 2] = tets[flip, 2].copy(), tets[flip, 1].copy()

# Extract outward-facing boundary surface triangles
faces = []
for t in tets:
    for k in range(4):
        f = [t[j] for j in range(4) if j != k]
        a, b, c = pts[f]
        if np.dot(np.cross(b - a, c - a), pts[t[k]] - a) > 0:
            f[1], f[2] = f[2], f[1]
        faces.append(f)

count = Counter(tuple(sorted(f)) for f in faces)
skin_tris = np.array([f for f in faces if count[tuple(sorted(f))] == 1])

nodes_m = pts / 1000.0
skin_ids = np.unique(skin_tris)
skin_nodes_m = nodes_m[skin_ids]
skin_tris_local = np.searchsorted(skin_ids, skin_tris)

np.savez(
    os.path.join(OUT, "sphere.npz"),
    nodes=nodes_m,
    tets=tets,
    skin_nodes=skin_nodes_m,
    skin_tris=skin_tris_local,
)
print(f"Nodes: {len(nodes_m)}  Tets: {len(tets)}  Surface tris: {len(skin_tris_local)}")