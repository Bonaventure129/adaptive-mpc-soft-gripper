"""Offline replay of ContactStiffnessRLS on SOFA grasp CSV logs.

Evaluates provisional per-finger stiffness estimates across material runs
(e.g., 50, 100, and 250 kPa) and optionally writes per-step replay CSVs
for plotting convergence, clamping flags, and contact gating.
"""
import argparse
import csv
import os
import sys
import numpy as np

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

from stiffness_estimator import ContactStiffnessRLS


def replay_csv(
    csv_path,
    dt=0.005,
    forgetting_factor=0.995,
    min_force_N=0.005,
    min_indent_mm=0.001,
    min_updates_for_valid=15,
    out_dir=None,
):
    ests = [
        ContactStiffnessRLS(
            dt=dt,
            forgetting_factor=forgetting_factor,
            min_force_N=min_force_N,
            min_indent_mm=min_indent_mm,
            min_updates_for_valid=min_updates_for_valid,
        )
        for _ in range(3)
    ]

    trace_rows = []
    first_valid_t = [None, None, None]
    last_row = None

    with open(csv_path, newline="") as f:
        reader = csv.DictReader(f)
        for idx, r in enumerate(reader):
            t = float(r["time_s"])
            forces = [float(r[f"normal_force{i}_N"]) for i in range(3)]
            indents = [float(r[f"obj_patch_indent{i}_mm"]) for i in range(3)]
            nodes = [int(float(r[f"contact_nodes{i}"])) for i in range(3)]
            touching = int(float(r["fingers_touching"]))

            outs = []
            for i in range(3):
                in_contact = (nodes[i] > 0) or (forces[i] > min_force_N)
                out = ests[i].update(
                    forces[i], indents[i], in_contact=in_contact, dt=dt
                )
                outs.append(out)
                if out["valid"] and first_valid_t[i] is None:
                    first_valid_t[i] = t

            trace_rows.append({
                "step": idx,
                "time_s": t,
                "fingers_touching": touching,
                "k0_N_m": outs[0]["stiffness_N_m"],
                "k1_N_m": outs[1]["stiffness_N_m"],
                "k2_N_m": outs[2]["stiffness_N_m"],
                "valid0": int(outs[0]["valid"]),
                "valid1": int(outs[1]["valid"]),
                "valid2": int(outs[2]["valid"]),
                "clamped0": int(outs[0]["clamped"]),
                "clamped1": int(outs[1]["clamped"]),
                "clamped2": int(outs[2]["clamped"]),
                "updates0": outs[0]["valid_updates"],
                "updates1": outs[1]["valid_updates"],
                "updates2": outs[2]["valid_updates"],
            })
            last_row = (t, touching, outs)

    if out_dir and trace_rows:
        os.makedirs(out_dir, exist_ok=True)
        stem = os.path.splitext(os.path.basename(csv_path))[0]
        out_path = os.path.join(out_dir, f"{stem}_rls_replay.csv")
        with open(out_path, "w", newline="") as out_f:
            writer = csv.DictWriter(out_f, fieldnames=list(trace_rows[0].keys()))
            writer.writeheader()
            writer.writerows(trace_rows)

    final_t, final_touching, final_outs = last_row
    k_vals = [o["stiffness_N_m"] for o in final_outs]
    valid_vals = [o["valid"] for o in final_outs]
    clamped_vals = [o["clamped"] for o in final_outs]
    updates_vals = [o["valid_updates"] for o in final_outs]
    k_mean = float(np.mean(k_vals))
    k_std = float(np.std(k_vals))

    print(
        f"{os.path.basename(csv_path)} | t={final_t:.3f}s touching={final_touching} "
        f"k_N_m={[round(v, 1) for v in k_vals]} mean={k_mean:.1f}±{k_std:.1f} "
        f"valid={valid_vals} clamped={clamped_vals} updates={updates_vals} "
        f"first_valid_s={[None if v is None else round(v, 3) for v in first_valid_t]}"
    )


def main():
    parser = argparse.ArgumentParser(
        description="Replay ContactStiffnessRLS offline over SOFA grasp CSV logs."
    )
    parser.add_argument("csv_files", nargs="+", help="Paths to *_grasp.csv logs")
    parser.add_argument("--dt", type=float, default=0.005)
    parser.add_argument("--forgetting-factor", type=float, default=0.995)
    parser.add_argument("--min-force", type=float, default=0.005)
    parser.add_argument("--min-indent", type=float, default=0.001)
    parser.add_argument("--min-updates", type=int, default=15)
    parser.add_argument("--out-dir", type=str, default=None)
    args = parser.parse_args()

    for path in args.csv_files:
        replay_csv(
            path,
            dt=args.dt,
            forgetting_factor=args.forgetting_factor,
            min_force_N=args.min_force,
            min_indent_mm=args.min_indent,
            min_updates_for_valid=args.min_updates,
            out_dir=args.out_dir,
        )


if __name__ == "__main__":
    main()