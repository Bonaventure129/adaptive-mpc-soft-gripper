import argparse
import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import ConvexHull


def load_snapshot(path):
    z = np.load(path)
    rest = np.asarray(z["obj_rest"], dtype=float)
    aligned = np.asarray(z["pos_aligned_final"], dtype=float)
    disp_mm = np.linalg.norm(aligned - rest, axis=1) * 1e3
    e_kpa = float(z["object_young_Pa"][0]) / 1e3 if "object_young_Pa" in z else -1.0
    t_s = float(z["time_s"][0]) if "time_s" in z else -1.0
    return {
        "path": path,
        "rest": rest,
        "aligned": aligned,
        "disp_mm": disp_mm,
        "e_kpa": e_kpa,
        "t_s": t_s,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--snapshots", nargs="+", required=True)
    ap.add_argument("--out", default="results/analysis/contact_patches_aligned.png")
    ap.add_argument("--top-pct", type=float, default=95.0,
                    help="Percentile threshold for proxy high-displacement markers")
    args = ap.parse_args()

    loaded = [load_snapshot(p) for p in args.snapshots]
    vmax = max(float(np.percentile(item["disp_mm"], 99.5)) for item in loaded)

    for item in loaded:
        d = item["disp_mm"]
        print(
            f"E={item['e_kpa']:.0f} kPa (t={item['t_s']:.2f}s): "
            f"mean={d.mean():.5f} mm, p95={np.percentile(d, 95):.5f} mm, "
            f"p99.5={np.percentile(d, 99.5):.5f} mm, max={d.max():.5f} mm"
        )

    n = len(loaded)
    fig = plt.figure(figsize=(5.8 * n, 5.2))
    for idx, item in enumerate(loaded, start=1):
        ax = fig.add_subplot(1, n, idx, projection="3d")
        rest_mm = item["rest"] * 1e3
        al_mm = item["aligned"] * 1e3
        disp_mm = item["disp_mm"]

        # 1. Reference geometry (transparent convex hull)
        hull = ConvexHull(rest_mm)
        ax.plot_trisurf(
            rest_mm[:, 0], rest_mm[:, 1], rest_mm[:, 2],
            triangles=hull.simplices,
            color="lightgray", alpha=0.14, edgecolor="none"
        )

        # 2. Deformed Kabsch-aligned geometry colored by displacement
        sc = ax.scatter(
            al_mm[:, 0], al_mm[:, 1], al_mm[:, 2],
            c=disp_mm, cmap="viridis", vmin=0.0, vmax=vmax, s=11, alpha=0.9
        )

        # 3. Proxy high-displacement nodes (until SOFA contact-pair indices are logged)
        thresh = np.percentile(disp_mm, args.top_pct)
        hi = disp_mm >= thresh
        ax.scatter(
            al_mm[hi, 0], al_mm[hi, 1], al_mm[hi, 2],
            facecolors="none", edgecolors="crimson", s=26, linewidths=0.75,
            label=f"Top {100.0 - args.top_pct:.1f}% disp (proxy)" if idx == 1 else None
        )

        p995 = float(np.percentile(disp_mm, 99.5))
        ax.set_title(
            f"E = {item['e_kpa']:.0f} kPa  (p99.5={p995:.4f}, max={disp_mm.max():.4f} mm)"
        )
        ax.set_xlabel("X (mm)", labelpad=6)
        ax.set_ylabel("Y (mm)", labelpad=6)
        ax.set_zlabel("Z (mm)", labelpad=8)
        ax.view_init(elev=18, azim=-55)
        cbar = fig.colorbar(sc, ax=ax, shrink=0.62, pad=0.12)
        cbar.set_label("Kabsch |u| (mm)")

    if idx == 1 or any(True for _ in loaded):
        handles, labels = fig.axes[0].get_legend_handles_labels()
        if handles:
            fig.legend(handles, labels, loc="upper right", frameon=True)

    fig.suptitle("Kabsch-Aligned Deformed Geometry vs. Reference Sphere", y=0.98)
    fig.tight_layout(rect=[0, 0, 1, 0.93])
    out_dir = os.path.dirname(args.out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    fig.savefig(args.out, dpi=180)
    print(f"Saved {args.out}")


if __name__ == "__main__":
    main()