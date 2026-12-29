import argparse
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def kabsch_align(src: np.ndarray, dst: np.ndarray):
    """Align src (N,3) onto dst (N,3) via rigid rotation R and translation t."""
    src_c = src.mean(axis=0)
    dst_c = dst.mean(axis=0)
    h = (src - src_c).T @ (dst - dst_c)
    u, _, vt = np.linalg.svd(h)
    d = np.linalg.det(vt.T @ u.T)
    diag = np.diag([1.0, 1.0, 1.0 if d >= 0 else -1.0])
    r = vt.T @ diag @ u.T
    t = dst_c - r @ src_c
    aligned = (src @ r.T) + t
    return aligned, r, t


def summarize_run(csv_path: str, label: str, steady_t: float = 2.0):
    df = pd.read_csv(csv_path)
    f_sum = df[["normal_force0_N", "normal_force1_N", "normal_force2_N"]].sum(axis=1)
    df["total_normal_force_N"] = f_sum
    steady = df[df["time_s"] >= steady_t]

    mean_f = steady["total_normal_force_N"].mean()
    mean_rms_mm = steady["obj_elastic_rms_m"].mean() * 1e3
    mean_max_mm = steady["obj_max_disp_m"].mean() * 1e3
    mean_rad_um = steady["obj_radial_comp_m"].mean() * 1e6
    k_eff = mean_f / max(steady["obj_elastic_rms_m"].mean(), 1e-12)
    return {
        "label": label,
        "csv": csv_path,
        "steady_force_N": mean_f,
        "steady_rms_mm": mean_rms_mm,
        "steady_max_mm": mean_max_mm,
        "steady_radial_um": mean_rad_um,
        "k_eff_N_per_m": k_eff,
        "df": df,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", nargs="+", required=True,
                        help="label=path/to/grasp.csv entries")
    parser.add_argument("--out-dir", default="results/analysis")
    parser.add_argument("--steady-t", type=float, default=2.0)
    args = parser.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    summaries = []
    for item in args.runs:
        label, path = item.split("=", 1)
        summaries.append(summarize_run(path, label, args.steady_t))

    print(f"{'Run':<14} {'F_sum(N)':>10} {'RMS(mm)':>10} {'Max(mm)':>10} {'Rad(um)':>10} {'k_eff(N/m)':>12}")
    for s in summaries:
        print(f"{s['label']:<14} {s['steady_force_N']:>10.4f} {s['steady_rms_mm']:>10.3f} "
              f"{s['steady_max_mm']:>10.3f} {s['steady_radial_um']:>10.2f} {s['k_eff_N_per_m']:>12.2f}")

    # 1. Force vs deformation (elastic RMS & max disp)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    for s in summaries:
        df = s["df"]
        axes[0].plot(df["total_normal_force_N"], df["obj_elastic_rms_m"] * 1e3, label=s["label"])
        axes[1].plot(df["total_normal_force_N"], df["obj_max_disp_m"] * 1e3, label=s["label"])
    axes[0].set_xlabel("Sum of normal forces (N)")
    axes[0].set_ylabel("Object elastic RMS (mm)")
    axes[0].set_title("Force vs. Elastic RMS")
    axes[1].set_xlabel("Sum of normal forces (N)")
    axes[1].set_ylabel("Object max displacement (mm)")
    axes[1].set_title("Force vs. Max Displacement")
    for ax in axes:
        ax.grid(True, alpha=0.3)
        ax.legend()
    fig.tight_layout()
    fig.savefig(os.path.join(args.out_dir, "force_vs_deformation.png"), dpi=150)

    # 2. Time histories
    fig, axes = plt.subplots(2, 1, sharex=True, figsize=(8, 6))
    for s in summaries:
        df = s["df"]
        axes[0].plot(df["time_s"], df["total_normal_force_N"], label=s["label"])
        axes[1].plot(df["time_s"], df["obj_elastic_rms_m"] * 1e3, label=s["label"])
    axes[0].set_ylabel("Sum normal force (N)")
    axes[1].set_ylabel("Elastic RMS (mm)")
    axes[1].set_xlabel("Simulation time (s)")
    axes[0].grid(True, alpha=0.3)
    axes[1].grid(True, alpha=0.3)
    axes[0].legend()
    fig.tight_layout()
    fig.savefig(os.path.join(args.out_dir, "sweep_timeseries.png"), dpi=150)


if __name__ == "__main__":
    main()