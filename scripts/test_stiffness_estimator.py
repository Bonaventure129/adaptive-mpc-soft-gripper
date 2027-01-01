"""Synthetic validation suite for ContactStiffnessRLS and ViscoelasticRLS."""
import numpy as np

from stiffness_estimator import ContactStiffnessRLS, ViscoelasticRLS


def test_stiffness_recovery_and_noise():
    rng = np.random.default_rng(42)
    dt = 0.005
    t = np.arange(0.0, 2.0, dt)
    k_true = 450.0
    delta_mm = 0.4 + 0.25 * np.sin(2.0 * np.pi * 1.5 * t)
    force_N = (k_true / 1000.0) * delta_mm + rng.normal(0.0, 0.002, len(t))

    est = ContactStiffnessRLS(dt=dt, min_updates_for_valid=20)
    out = [est.update(f, d, in_contact=True, dt=dt) for f, d in zip(force_N, delta_mm)][-1]
    err = abs(out["stiffness_N_m"] - k_true) / k_true
    assert out["valid"] and err < 0.05
    print(f"[PASS] stiffness recovery: est={out['stiffness_N_m']:.1f} N/m err={err*100:.2f}%")


def test_viscoelastic_matched_vs_true_derivative():
    rng = np.random.default_rng(7)
    dt = 0.005
    t = np.arange(0.0, 5.0, dt)
    k_true, c_true = 600.0, 120.0
    delta_mm = 0.5 + 0.35 * np.sin(2.0 * np.pi * 2.0 * t) + 0.15 * np.sin(2.0 * np.pi * 5.0 * t)
    rate_true = np.gradient(delta_mm, dt)
    noise = rng.normal(0.0, 0.001, len(t))

    # Experiment 1 (matched-rate): estimator's causal FIR slope matches force-generation rate.
    rate_probe = ViscoelasticRLS(
        dt=dt, forgetting_factor=0.998, min_updates_for_valid=30, rate_mode="causal_fir"
    )
    rates_matched = []
    for d in delta_mm:
        rate_probe.indent_buf.append(float(d))
        r = rate_probe._estimate_rate(dt)
        rates_matched.append(0.0 if r is None else r)

    force_matched = (
        (k_true / 1000.0) * delta_mm
        + (c_true / 1000.0) * np.asarray(rates_matched)
        + noise
    )
    est_matched = ViscoelasticRLS(
        dt=dt, forgetting_factor=0.998, min_updates_for_valid=30, rate_mode="causal_fir"
    )
    out_matched = [
        est_matched.update(f, d, in_contact=True, dt=dt)
        for f, d in zip(force_matched, delta_mm)
    ][-1]
    err_k_m = abs(out_matched["stiffness_N_m"] - k_true) / k_true
    err_c_m = abs(out_matched["damping_Ns_m"] - c_true) / c_true
    print(
        f"[INFO] matched-rate viscoelastic: k={out_matched['stiffness_N_m']:.1f} N/m "
        f"({err_k_m*100:.1f}%), c={out_matched['damping_Ns_m']:.1f} N*s/m "
        f"({err_c_m*100:.1f}%), ident={out_matched['damping_identifiable']}"
    )

    # Experiment 2 (true-derivative bias): force uses unfiltered np.gradient rate;
    # estimator still uses its causal FIR derivative to measure real-world lag bias.
    force_true_rate = (
        (k_true / 1000.0) * delta_mm
        + (c_true / 1000.0) * rate_true
        + noise
    )
    est_bias = ViscoelasticRLS(
        dt=dt, forgetting_factor=0.998, min_updates_for_valid=30, rate_mode="causal_fir"
    )
    out_bias = [
        est_bias.update(f, d, in_contact=True, dt=dt)
        for f, d in zip(force_true_rate, delta_mm)
    ][-1]
    err_k_b = abs(out_bias["stiffness_N_m"] - k_true) / k_true
    err_c_b = abs(out_bias["damping_Ns_m"] - c_true) / c_true
    print(
        f"[INFO] true-derivative bias (reported, not gated): k={out_bias['stiffness_N_m']:.1f} N/m "
        f"({err_k_b*100:.1f}%), c={out_bias['damping_Ns_m']:.1f} N*s/m ({err_c_b*100:.1f}%)"
    )

    assert out_matched["damping_identifiable"], "Expected identifiability under multi-tone excitation"
    assert err_k_m < 0.15 and err_c_m < 0.25


def test_step_change_and_delay():
    dt = 0.005
    t = np.arange(0.0, 4.0, dt)
    k_sched = np.where(t < 2.0, 200.0, 800.0)
    delta_mm = 0.4 + 0.2 * np.sin(2.0 * np.pi * 1.0 * t)
    force_N = (k_sched / 1000.0) * delta_mm

    force_delayed = np.roll(force_N, 2)
    est = ContactStiffnessRLS(dt=dt, forgetting_factor=0.985, min_updates_for_valid=10)
    hist = [
        est.update(f, d, in_contact=True, dt=dt)["stiffness_N_m"]
        for f, d in zip(force_delayed, delta_mm)
    ]
    assert hist[-1] > hist[len(t) // 2 - 1] * 2.0, "Expected adaptation after stiffness step-up"
    print(f"[PASS] step-change under 2-step delay: mid={hist[len(t)//2-1]:.1f} -> end={hist[-1]:.1f} N/m")


def test_low_excitation_and_contact_loss_and_bounds():
    dt = 0.005

    # 1. Static hold must not mark viscoelastic damping identifiable or valid.
    est_v = ViscoelasticRLS(dt=dt, min_updates_for_valid=20)
    out_v = [est_v.update(0.2, 0.4, in_contact=True, dt=dt) for _ in range(300)][-1]
    assert not out_v["damping_identifiable"] and not out_v["valid"]

    # 2. Varying indentation under high force must exercise and flag the upper stiffness bound.
    est_k = ContactStiffnessRLS(
        dt=dt,
        max_stiffness_N_m=500.0,
        min_indent_change_mm=0.002,
        min_updates_for_valid=5,
    )
    out_k = None
    for i in range(20):
        indentation = 0.2 + 0.01 * (i % 2)
        out_k = est_k.update(2.0, indentation, in_contact=True, dt=dt)
    assert out_k is not None and out_k["valid_updates"] > 0, "Expected active RLS updates"
    assert out_k["clamped"], "Expected upper stiffness bound to be clamped"
    assert not out_k["valid"], "Clamped estimate must not be marked valid"
    assert np.isclose(out_k["stiffness_N_m"], 500.0), f"Unexpected bound: {out_k['stiffness_N_m']}"

    # 3. Loss of contact must gate updates and preserve valid_updates count.
    before = est_k.valid_updates
    out_off = None
    for _ in range(15):
        out_off = est_k.update(0.0, 0.0, in_contact=False, dt=dt)
    assert out_off is not None and not out_off["updated"]
    assert est_k.valid_updates == before
    print("[PASS] low-excitation guard, bound-hit flag, and contact-loss gate")


if __name__ == "__main__":
    test_stiffness_recovery_and_noise()
    test_viscoelastic_matched_vs_true_derivative()
    test_step_change_and_delay()
    test_low_excitation_and_contact_loss_and_bounds()
    print("ALL TESTS COMPLETED")