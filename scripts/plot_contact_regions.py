import argparse
import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

FINGER_COLORS = {0: "#e63946", 1: "#2a9d8f", 2: "#f4a261"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--snapshot", required=True)
    ap.add_argument("--out", default="results/analysis/contact_regions_3d.png")
    args = ap.parse_args()

    z = np.load(args.snapshot)
    skin_rest = np.asarray(z["skin_rest"], dtype=float) * 1e3
    surf_aligned = np.asarray(z["surface_aligned_final"], dtype=float) * 1e3
    skin_tris = np.asarray(z["skin_tris"], dtype=int)
    fid = np.asarray(z["contact_finger_id"], dtype=int)
    forces = np.asarray(z["contact_normal_force_N"], dtype=float)
    e_kpa = float(z["object_young_Pa"][0]) / 1e3 if "object_young_Pa" in z else -1.0

    disp_mm = np.linalg.norm(surf_aligned - skin_rest, axis=1)
    rest_center = skin_rest.mean(axis=0)
    rest_rad = np.linalg.norm(skin_rest - rest_center, axis=1)
    al_rad = np.linalg.norm(surf_aligned - rest_center, axis=1)
    rad_indent_mm = rest_rad - al_rad

    print(f"E = {e_kpa:.0f} kPa  |  forces (N) = {np.round(forces, 5)}")
    for i in range(3):
        m = fid == i
        if np.any(m):
            vals = rad_indent_mm[m]
            print(
                f"  Finger {i}: n={int(m.sum())} | max={vals.max():.5f}, "
                f"p95={np.percentile(vals, 95):.5f}, mean={vals.mean():.5f}, "
                f"median={np.median(vals):.5f} mm"
            )
        else:
            print(f"  Finger {i}: n=0")

    cmap = plt.get_cmap("viridis")
    vmax = max(float(np.percentile(disp_mm, 99.5)), 1e-6)
    norm = plt.Normalize(vmin=0.0, vmax=vmax)

    tri_disp = disp_mm[skin_tris].mean(axis=1)
    tri_fid = fid[skin_tris]
    face_colors = []
    for t_idx in range(len(skin_tris)):
        assigned = [v for v in tri_fid[t_idx] if v >= 0]
        if len(assigned) >= 2:
            vals, cnts = np.unique(assigned, return_counts=True)
            best_f = int(vals[np.argmax(cnts)])
            rgba = list(plt.matplotlib.colors.to_rgba(FINGER_COLORS[best_f]))
            rgba[3] = 0.90
            face_colors.append(rgba)
        else:
            rgba = list(cmap(norm(tri_disp[t_idx])))
            rgba[3] = 0.65
            face_colors.append(rgba)

    fig = plt.figure(figsize=(13.5, 5.8))
    views = [
        (1, "3D Side-Oblique View", 18, -55),
        (2, "3D Top-Down View", 62, -55),
    ]
    all_pts = np.vstack([skin_rest, surf_aligned])
    mins, maxs = all_pts.min(axis=0), all_pts.max(axis=0)
    span = (maxs - mins).max() * 0.5
    mid = 0.5 * (mins + maxs)

    for idx, title, elev, azim in views:
        ax = fig.add_subplot(1, 2, idx, projection="3d")
        ref_coll = Poly3DCollection(
            skin_rest[skin_tris],
            facecolors=[(0.82, 0.82, 0.82, 0.04)] * len(skin_tris),
            edgecolors=(0.45, 0.45, 0.45, 0.14),
            linewidths=0.25,
        )
        ax.add_collection3d(ref_coll)

        def_coll = Poly3DCollection(
            surf_aligned[skin_tris],
            facecolors=face_colors,
            edgecolors=(0.12, 0.12, 0.12, 0.06),
            linewidths=0.15,
        )
        ax.add_collection3d(def_coll)

        for i in range(3):
            m = fid == i
            if np.any(m):
                ax.scatter(
                    surf_aligned[m, 0], surf_aligned[m, 1], surf_aligned[m, 2],
                    c=FINGER_COLORS[i], s=32, edgecolors="k", linewidths=0.45,
                    depthshade=False,
                )

        ax.set_xlim(mid[0] - span, mid[0] + span)
        ax.set_ylim(mid[1] - span, mid[1] + span)
        ax.set_zlim(mid[2] - span, mid[2] + span)
        ax.set_title(title)
        ax.set_xlabel("X (mm)", labelpad=6)
        ax.set_ylabel("Y (mm)", labelpad=6)
        ax.set_zlabel("Z (mm)", labelpad=8)
        ax.view_init(elev=elev, azim=azim)

    sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
    sm.set_array([])
    cbar_ax = fig.add_axes([0.92, 0.18, 0.018, 0.64])
    cbar = fig.colorbar(sm, cax=cbar_ax)
    cbar.set_label("Non-contact Kabsch |u| (mm)")

    counts = [int((fid == i).sum()) for i in range(3)]
    legend_elems = [
        Line2D([0], [0], color="gray", lw=1.2, alpha=0.6, label="Reference (skin_rest)"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor=FINGER_COLORS[0],
               markeredgecolor="k", markersize=7, label=f"Finger 0 (n={counts[0]}, est.)"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor=FINGER_COLORS[1],
               markeredgecolor="k", markersize=7, label=f"Finger 1 (n={counts[1]}, est.)"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor=FINGER_COLORS[2],
               markeredgecolor="k", markersize=7, label=f"Finger 2 (n={counts[2]}, est.)"),
    ]
    fig.legend(handles=legend_elems, loc="upper center", ncol=4, frameon=True,
               bbox_to_anchor=(0.48, 0.94))
    fig.suptitle(
        f"E = {e_kpa:.0f} kPa: Deformed Surface (skin_tris) & Proximity-Estimated Contact Regions",
        y=1.01, fontsize=13,
    )
    fig.subplots_adjust(left=0.04, right=0.89, top=0.84, bottom=0.08, wspace=0.14)

    out_dir = os.path.dirname(args.out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    fig.savefig(args.out, dpi=180, bbox_inches="tight")
    print(f"Saved {args.out}")


if __name__ == "__main__":
    main()