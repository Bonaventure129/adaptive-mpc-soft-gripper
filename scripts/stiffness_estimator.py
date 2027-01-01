"""Online recursive least-squares (RLS) contact stiffness and viscoelastic estimators.

Primary model (quasi-static stiffness):
    F(t) = k * delta(t)

Secondary model (viscoelastic, gated on excitation & conditioning):
    F(t) = k * delta(t) + c * delta_dot(t)

Internal units:
    force: N
    indentation: mm
    indentation rate: mm/s
    k_internal: N/mm   -> stiffness_N_m = k_internal * 1000.0
    c_internal: N*s/mm -> damping_Ns_m  = c_internal * 1000.0
"""
from collections import deque
import numpy as np


class ContactStiffnessRLS:
    """Primary 1-parameter RLS estimator for effective contact stiffness (F = k * delta)."""

    def __init__(
        self,
        dt=0.005,
        forgetting_factor=0.995,
        initial_covariance=1e3,
        min_force_N=0.005,
        min_indent_mm=0.001,
        min_indent_change_mm=0.002,
        min_excitation_span_mm=0.01,
        max_stiffness_N_m=1e7,
        max_cov_trace=1e4,
        min_updates_for_valid=15,
        window_size=40,
        reset_policy="preserve",  # "preserve" | "reset_on_break"
    ):
        self.dt = float(dt)
        self.lam = float(forgetting_factor)
        self.initial_covariance = float(initial_covariance)
        self.min_force_N = float(min_force_N)
        self.min_indent_mm = float(min_indent_mm)
        self.min_indent_change_mm = float(min_indent_change_mm)
        self.min_excitation_span_mm = float(min_excitation_span_mm)
        self.max_k_N_per_mm = float(max_stiffness_N_m) / 1000.0
        self.max_cov_trace = float(max_cov_trace)
        self.min_updates_for_valid = int(min_updates_for_valid)
        self.reset_policy = reset_policy

        self.theta = 0.0  # N/mm
        self.P = float(initial_covariance)
        self.info_gram = 0.0
        self.prev_indent = None
        self.indent_history = deque(maxlen=int(window_size))
        self.samples = 0
        self.valid_updates = 0
        self.last_residual = np.nan
        self.last_clamped = False
        self.last_updated = False

    def reset_contact_window(self, reset_estimate=False):
        self.prev_indent = None
        self.indent_history.clear()
        if reset_estimate:
            self.theta = 0.0
            self.P = self.initial_covariance
            self.info_gram = 0.0
            self.valid_updates = 0
            self.last_clamped = False

    def update(self, force_N, indentation_mm, in_contact=True, dt=None):
        step_dt = float(self.dt if dt is None else dt)
        force = float(force_N)
        indent = float(indentation_mm)
        self.last_updated = False

        if not np.isfinite(force) or not np.isfinite(indent) or step_dt <= 0.0:
            return self.get_estimate()

        if not in_contact:
            self.reset_contact_window(reset_estimate=(self.reset_policy == "reset_on_break"))
            return self.get_estimate()

        prev_d = self.prev_indent
        self.prev_indent = indent
        self.indent_history.append(indent)
        self.samples += 1

        if prev_d is None:
            return self.get_estimate()

        delta_d = abs(indent - prev_d)
        if force < self.min_force_N or indent < self.min_indent_mm:
            return self.get_estimate()
        if delta_d < self.min_indent_change_mm and self.valid_updates == 0:
            return self.get_estimate()

        phi = indent
        denom = self.lam + self.P * phi * phi
        if not np.isfinite(denom) or denom <= 1e-12:
            return self.get_estimate()

        gain = (self.P * phi) / denom
        residual = force - self.theta * phi
        theta_raw = self.theta + gain * residual

        # Projected/clamped update with explicit flag (covariance stays un-shrunk).
        clamped = False
        if theta_raw < 0.0:
            theta_next = 0.0
            clamped = True
        elif theta_raw > self.max_k_N_per_mm:
            theta_next = self.max_k_N_per_mm
            clamped = True
        else:
            theta_next = float(theta_raw)

        p_next = ((1.0 - gain * phi) * self.P) / self.lam
        if not np.isfinite(p_next):
            return self.get_estimate()

        # Inflate covariance slightly if projection occurred so filter stays aware of bound hit.
        if clamped:
            p_next = min(p_next * 1.25, self.max_cov_trace * 2.0)

        self.theta = theta_next
        self.P = float(p_next)
        self.info_gram = self.lam * self.info_gram + phi * phi
        self.valid_updates += 1
        self.last_residual = float(residual)
        self.last_clamped = clamped
        self.last_updated = True
        return self.get_estimate()

    def excitation_span_mm(self):
        if len(self.indent_history) < 2:
            return 0.0
        arr = np.asarray(self.indent_history, dtype=float)
        return float(np.max(arr) - np.min(arr))

    def get_estimate(self):
        span_mm = self.excitation_span_mm()
        excited = (span_mm >= self.min_excitation_span_mm) or (self.info_gram >= 1e-4)
        cov_ok = np.isfinite(self.P) and (self.P <= self.max_cov_trace)
        valid = (
            np.isfinite(self.theta)
            and self.valid_updates >= self.min_updates_for_valid
            and excited
            and cov_ok
            and (not self.last_clamped)
        )
        return {
            "model": "F = k * delta",
            "stiffness_N_m": float(self.theta * 1000.0),
            "damping_Ns_m": 0.0,
            "updated": bool(self.last_updated),
            "valid": bool(valid),
            "damping_identifiable": False,
            "clamped": bool(self.last_clamped),
            "excitation_span_mm": float(span_mm),
            "gram_eig_min": float(self.info_gram),
            "cov_trace": float(self.P),
            "samples": int(self.samples),
            "valid_updates": int(self.valid_updates),
            "residual_N": float(self.last_residual),
        }


class ViscoelasticRLS:
    """Secondary 2-parameter RLS estimator (F = k * delta + c * delta_dot)."""

    def __init__(
        self,
        dt=0.005,
        forgetting_factor=0.995,
        initial_covariance=1e3,
        min_force_N=0.005,
        min_indent_mm=0.001,
        min_rate_excitation_mm_s=0.05,
        min_gram_eig_min=1e-4,
        max_regressor_corr=0.95,
        max_stiffness_N_m=1e7,
        max_damping_Ns_m=1e6,
        max_cov_trace=1e5,
        min_updates_for_valid=25,
        rate_alpha=0.6,
        rate_mode="causal_fir",  # "causal_fir" | "ema"
        fir_taps=5,
        window_size=60,
        reset_policy="preserve",
    ):
        self.dt = float(dt)
        self.lam = float(forgetting_factor)
        self.min_force_N = float(min_force_N)
        self.min_indent_mm = float(min_indent_mm)
        self.min_rate_excitation_mm_s = float(min_rate_excitation_mm_s)
        self.min_gram_eig_min = float(min_gram_eig_min)
        self.max_regressor_corr = float(max_regressor_corr)
        self.max_k_N_per_mm = float(max_stiffness_N_m) / 1000.0
        self.max_c_Ns_per_mm = float(max_damping_Ns_m) / 1000.0
        self.max_cov_trace = float(max_cov_trace)
        self.min_updates_for_valid = int(min_updates_for_valid)
        self.rate_alpha = float(rate_alpha)
        self.rate_mode = rate_mode
        self.reset_policy = reset_policy

        self.theta = np.zeros(2, dtype=float)
        self.P = np.eye(2, dtype=float) * float(initial_covariance)
        self.gram = np.zeros((2, 2), dtype=float)

        self.indent_buf = deque(maxlen=max(2, int(fir_taps)))
        self.filtered_rate_mm_s = 0.0
        self.phi_history = deque(maxlen=int(window_size))
        self.samples = 0
        self.valid_updates = 0
        self.last_residual = np.nan
        self.last_clamped = False
        self.last_updated = False

    def reset_contact_window(self, reset_estimate=False):
        self.indent_buf.clear()
        self.filtered_rate_mm_s = 0.0
        self.phi_history.clear()
        if reset_estimate:
            self.theta = np.zeros(2, dtype=float)
            self.P = np.eye(2, dtype=float) * 1e3
            self.gram = np.zeros((2, 2), dtype=float)
            self.valid_updates = 0
            self.last_clamped = False

    def _estimate_rate(self, step_dt):
        if len(self.indent_buf) < 2:
            return None
        if self.rate_mode == "causal_fir":
            y = np.asarray(self.indent_buf, dtype=float)
            n = len(y)
            x = np.arange(n, dtype=float) * step_dt
            xm = x.mean()
            ym = y.mean()
            denom = float(np.sum((x - xm) ** 2))
            if denom <= 1e-12:
                return 0.0
            slope = float(np.sum((x - xm) * (y - ym)) / denom)
            self.filtered_rate_mm_s = slope
            return slope

        raw_rate = (self.indent_buf[-1] - self.indent_buf[-2]) / step_dt
        self.filtered_rate_mm_s = (
            self.rate_alpha * raw_rate + (1.0 - self.rate_alpha) * self.filtered_rate_mm_s
        )
        return self.filtered_rate_mm_s

    def _conditioning_metrics(self):
        eig_min = float(np.min(np.linalg.eigvalsh(0.5 * (self.gram + self.gram.T))))
        if len(self.phi_history) < 5:
            return eig_min, 1.0, 0.0, False
        arr = np.asarray(self.phi_history, dtype=float)
        d_std = float(np.std(arr[:, 0]))
        v_std = float(np.std(arr[:, 1]))
        rate_rms = float(np.sqrt(np.mean(arr[:, 1] ** 2)))
        if d_std < 1e-12 or v_std < 1e-12:
            corr = 1.0
        else:
            corr = float(abs(np.corrcoef(arr[:, 0], arr[:, 1])[0, 1]))
            if not np.isfinite(corr):
                corr = 1.0
        identifiable = (
            eig_min >= self.min_gram_eig_min
            and rate_rms >= self.min_rate_excitation_mm_s
            and corr <= self.max_regressor_corr
        )
        return eig_min, corr, rate_rms, identifiable

    def update(self, force_N, indentation_mm, in_contact=True, dt=None):
        step_dt = float(self.dt if dt is None else dt)
        force = float(force_N)
        indent = float(indentation_mm)
        self.last_updated = False

        if not np.isfinite(force) or not np.isfinite(indent) or step_dt <= 0.0:
            return self.get_estimate()

        if not in_contact:
            self.reset_contact_window(reset_estimate=(self.reset_policy == "reset_on_break"))
            return self.get_estimate()

        self.indent_buf.append(indent)
        self.samples += 1

        rate_mm_s = self._estimate_rate(step_dt)
        if rate_mm_s is None:
            return self.get_estimate()

        phi = np.array([indent, rate_mm_s], dtype=float)
        self.phi_history.append(phi)

        if force < self.min_force_N or indent < self.min_indent_mm:
            return self.get_estimate()

        denom = self.lam + float(phi @ self.P @ phi)
        if not np.isfinite(denom) or denom <= 1e-12:
            return self.get_estimate()

        gain = (self.P @ phi) / denom
        residual = force - float(phi @ self.theta)
        theta_raw = self.theta + gain * residual

        theta_next = theta_raw.copy()
        clamped = False
        if theta_next[0] < 0.0:
            theta_next[0] = 0.0
            clamped = True
        elif theta_next[0] > self.max_k_N_per_mm:
            theta_next[0] = self.max_k_N_per_mm
            clamped = True
        if theta_next[1] < 0.0:
            theta_next[1] = 0.0
            clamped = True
        elif theta_next[1] > self.max_c_Ns_per_mm:
            theta_next[1] = self.max_c_Ns_per_mm
            clamped = True

        eye2 = np.eye(2, dtype=float)
        p_next = ((eye2 - np.outer(gain, phi)) @ self.P) / self.lam
        p_next = 0.5 * (p_next + p_next.T)
        if clamped:
            p_next = p_next * 1.25
        if not np.all(np.isfinite(p_next)):
            return self.get_estimate()

        self.theta = theta_next
        self.P = p_next
        self.gram = self.lam * self.gram + np.outer(phi, phi)
        self.valid_updates += 1
        self.last_residual = float(residual)
        self.last_clamped = clamped
        self.last_updated = True
        return self.get_estimate()

    def get_estimate(self):
        eig_min, corr, rate_rms, identifiable = self._conditioning_metrics()
        cov_trace = float(np.trace(self.P))
        cov_ok = np.isfinite(cov_trace) and (cov_trace <= self.max_cov_trace)
        valid = (
            np.all(np.isfinite(self.theta))
            and self.valid_updates >= self.min_updates_for_valid
            and identifiable
            and cov_ok
            and (not self.last_clamped)
        )
        return {
            "model": "F = k * delta + c * delta_dot",
            "stiffness_N_m": float(self.theta[0] * 1000.0),
            "damping_Ns_m": float(self.theta[1] * 1000.0),
            "updated": bool(self.last_updated),
            "valid": bool(valid),
            "damping_identifiable": bool(identifiable),
            "regressor_corr": float(corr),
            "rate_rms_mm_s": float(rate_rms),
            "clamped": bool(self.last_clamped),
            "gram_eig_min": float(eig_min),
            "cov_trace": cov_trace,
            "samples": int(self.samples),
            "valid_updates": int(self.valid_updates),
            "residual_N": float(self.last_residual),
        }