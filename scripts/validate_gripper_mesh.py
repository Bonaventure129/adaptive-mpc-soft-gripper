import numpy as np
from collections import Counter

data = np.load("meshes/gripper/finger.npz")

nodes = data["nodes"]
tets = data["tets"]

# Tetrahedral volumes
p0 = nodes[tets[:, 0]]
p1 = nodes[tets[:, 1]]
p2 = nodes[tets[:, 2]]
p3 = nodes[tets[:, 3]]

signed_volumes = np.einsum(
    "ij,ij->i",
    np.cross(p1-p0, p2-p0),
    p3-p0
) / 6.0

volumes = np.abs(signed_volumes)

print("=== TETRAHEDRAL QUALITY ===")
print("Tetrahedra:", len(tets))
print("Zero/near-zero volume:", np.sum(volumes < 1e-15))
print("Minimum volume (m^3):", volumes.min())
print("Maximum volume (m^3):", volumes.max())
print("Mean volume (m^3):", volumes.mean())

# Count faces shared by tetrahedra
faces = np.vstack([
    tets[:, [0, 1, 2]],
    tets[:, [0, 1, 3]],
    tets[:, [0, 2, 3]],
    tets[:, [1, 2, 3]]
])

face_counts = Counter(
    map(tuple, np.sort(faces, axis=1))
)

print("\n=== VOLUME TOPOLOGY ===")
print("Boundary faces:", sum(v == 1 for v in face_counts.values()))
print("Interior faces:", sum(v == 2 for v in face_counts.values()))
print("Non-manifold faces:", sum(v > 2 for v in face_counts.values()))

# Surface edge incidence
def check_surface(name):
    triangles = data[name + "_tris"]
    edges = np.vstack([
        triangles[:, [0, 1]],
        triangles[:, [1, 2]],
        triangles[:, [2, 0]]
    ])

    edges = np.sort(edges, axis=1)
    _, counts = np.unique(edges, axis=0, return_counts=True)

    print(f"\n{name.upper()} SURFACE")
    print("Triangles:", len(triangles))
    print("Edges used once:", np.sum(counts == 1))
    print("Edges used twice:", np.sum(counts == 2))
    print("Edges used more than twice:", np.sum(counts > 2))

check_surface("skin")
check_surface("cavity")
check_surface("contact")
