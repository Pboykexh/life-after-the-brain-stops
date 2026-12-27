"""Models for studying consciousness as the brain fails -- and the limits
of what such models can say about life after death.

Three independent tools, deliberately kept separate:

1. ``simulate_dying_brain`` -- a Wilson-Cowan excitatory/inhibitory
   network whose oxygen supply collapses. It tests one *mechanistic
   hypothesis* for the gamma surge sometimes recorded in dying brains:
   if inhibitory neurons fail faster than excitatory ones, the network
   can briefly disinhibit (activity and synchrony rise) before it
   collapses to silence. A surge in a model is not evidence that a
   dying person experiences anything; it only shows a surge does not
   *require* a non-physical explanation to be physically possible.

2. ``consciousness_capacity`` -- a transparent proxy combining
   arousal, integration and differentiation. It is a bookkeeping
   device for comparing states (awake, asleep, anaesthetised, coma,
   brain death), not a measurement of subjective experience.

3. ``bayesian_update`` -- how beliefs about competing hypotheses
   (cessation, survival, something else/unknown) *should* move given
   evidence of a stated strength, and how much the answer depends on
   priors when evidence is weak. This is the honest-unknown engine:
   it shows exactly which assumptions carry the conclusion.

Nothing in this module proves or disproves an afterlife, a soul, or
any religious claim. See docs/neuroscience.md and docs/spirituality.md.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-np.asarray(x, dtype=float)))


# ----------------------------------------------------------------------
# 1. Dying-brain E/I network
# ----------------------------------------------------------------------
@dataclass
class DyingBrainParams:
    duration_s: float = 120.0        # simulated seconds after arrest
    dt: float = 0.005
    oxygen_tau_s: float = 15.0
    pre_arrest_s: float = 10.0   # baseline period before arrest       # oxygen/ATP proxy decay time
    inhibitory_vulnerability: float = 3.0  # >1: inhibition fails first
    w_ee: float = 3.0
    w_ei: float = 2.5
    w_ie: float = 3.0
    w_ii: float = 1.0
    input_drive: float = 0.8         # tonic sensory/thalamic drive
    noise: float = 0.02
    seed: int = 7


def simulate_dying_brain(p: DyingBrainParams | None = None) -> dict:
    """Simulate excitatory (E) and inhibitory (I) population activity
    as oxygen collapses after circulatory arrest.

    Oxygen proxy O(t) = exp(-t/tau). Synaptic efficacy scales with O,
    but inhibitory efficacy scales with O**vulnerability, so with
    vulnerability > 1 inhibition is lost first and the network can
    transiently disinhibit before excitatory failure silences it.

    Returns dict of arrays: t, oxygen, E, I, gamma_proxy
    (E * synchrony proxy), and capacity (see below).
    """
    p = p or DyingBrainParams()
    rng = np.random.default_rng(p.seed)
    n = int(p.duration_s / p.dt)
    t = np.arange(n) * p.dt
    oxygen = np.exp(-np.maximum(0.0, t - p.pre_arrest_s) / p.oxygen_tau_s)

    E = np.zeros(n); I = np.zeros(n)
    E[0], I[0] = 0.35, 0.26  # near awake equilibrium
    tau_e, tau_i = 0.02, 0.04  # fast E, slower I (gamma-ish loop)

    for k in range(n - 1):
        o = oxygen[k]
        eff_e = o                      # excitatory efficacy
        eff_i = o ** p.inhibitory_vulnerability
        drive = p.input_drive * o     # thalamic drive dies with oxygen
        # Viability: a population whose energy supply fails cannot
        # sustain firing, however strong its inputs. Inhibitory
        # viability falls faster when vulnerability > 1.
        e_target = (o ** 0.7) * sigmoid(2.0 * (eff_e * p.w_ee * E[k]
                                               - eff_i * p.w_ei * I[k]
                                               + drive - 1.5))
        i_target = (o ** p.inhibitory_vulnerability) * sigmoid(
            2.0 * (eff_e * p.w_ie * E[k] - eff_i * p.w_ii * I[k] - 1.3))
        dE = (-E[k] + e_target) / tau_e
        dI = (-I[k] + i_target) / tau_i
        E[k + 1] = np.clip(E[k] + p.dt * dE
                           + p.noise * np.sqrt(p.dt) * rng.standard_normal(),
                           0.0, 1.0)
        I[k + 1] = np.clip(I[k] + p.dt * dI, 0.0, 1.0)

    # Gamma proxy: fast E-I loop power ~ activity that is still
    # *controlled* (both E and I present). Pure disinhibited firing
    # with no inhibition is seizure-like, not organised gamma.
    gamma_proxy = 4.0 * E * I
    # Smoothed (1 s window) for reporting; raw traces are noisy.
    w = max(1, int(1.0 / p.dt))
    kernel = np.ones(w) / w
    def smooth(x):  # edge-padded, so t=0 is not halved by zero padding
        return np.convolve(np.pad(x, w // 2, mode="edge"), kernel,
                           mode="valid")[:len(x)]
    gamma_smooth = smooth(gamma_proxy)
    e_smooth = smooth(E)

    capacity = np.array([
        consciousness_capacity(arousal=float(sigmoid((o - 0.30) / 0.06)),
                               integration=float(np.clip(4 * e * i, 0, 1)),
                               differentiation=float(np.clip(e, 0, 1)))
        for o, e, i in zip(oxygen, e_smooth,
                           smooth(I))
    ])
    return {"t": t, "oxygen": oxygen, "E": E, "I": I,
            "E_smooth": e_smooth, "gamma_proxy": gamma_smooth,
            "capacity": capacity}


def surge_summary(sim: dict, baseline_window_s: float = 10.0) -> dict:
    """Baseline vs peak gamma proxy, and time to electrical silence
    (capacity < 0.01 sustained). Silence here is a model threshold,
    not a clinical determination of death."""
    t, g, c = sim["t"], sim["gamma_proxy"], sim["capacity"]
    base = float(np.mean(g[t <= baseline_window_s]))
    post = t > baseline_window_s
    peak_i = int(np.argmax(np.where(post, g, -np.inf)))
    below = np.where(c < 0.01)[0]
    silence_t = float(t[below[0]]) if len(below) else float("nan")
    return {"baseline_gamma": base,
            "peak_gamma": float(g[peak_i]),
            "peak_time_s": float(t[peak_i]),
            "peak_over_baseline": float(g[peak_i] / base) if base > 0 else float("nan"),
            "capacity_below_0.01_s": silence_t,
            "final_capacity": float(c[-1])}


# ----------------------------------------------------------------------
# 2. Consciousness-capacity proxy (bookkeeping, not measurement)
# ----------------------------------------------------------------------
def consciousness_capacity(arousal: float, integration: float,
                           differentiation: float) -> float:
    """Geometric mean of arousal (brainstem/thalamic wakefulness),
    integration (parts influencing each other) and differentiation
    (rich, varied repertoire). All inputs in [0, 1].

    Why geometric: if any leg is zero -- no arousal (brainstem
    failure), no integration (fragmented activity), or no
    differentiation (stereotyped/silent activity) -- capacity is zero,
    matching how clinicians and theorists (global workspace,
    integrated information, recurrent processing) all treat these as
    jointly necessary, while disagreeing on sufficiency.
    """
    vals = [float(np.clip(v, 0.0, 1.0))
            for v in (arousal, integration, differentiation)]
    return float(np.prod(vals) ** (1.0 / 3.0))


# Illustrative state table: values are schematic teaching numbers,
# not patient measurements. See docs/neuroscience.md.
ILLUSTRATIVE_STATES = {
    # state: (arousal, integration, differentiation, note)
    "awake": (0.95, 0.90, 0.90, "responsive, rich repertoire"),
    "dreaming (REM)": (0.35, 0.80, 0.85, "experience without responsiveness"),
    "deep sleep (N3)": (0.45, 0.35, 0.30, "arousable, low complexity"),
    "general anaesthesia": (0.20, 0.25, 0.25, "reversible, drug-maintained"),
    "coma": (0.15, 0.20, 0.20, "no arousal, no awareness signs"),
    "unresponsive wakefulness": (0.60, 0.20, 0.20,
                                  "eyes open, sleep-wake cycles, no awareness signs"),
    "minimally conscious": (0.60, 0.45, 0.45, "fluctuating awareness signs"),
    "locked-in": (0.90, 0.85, 0.85, "awake and aware, almost no motor output"),
    "brain death (BD/DNC)": (0.0, 0.0, 0.0,
                             "permanent loss of all brain function incl. brainstem"),
}


def state_table() -> list[dict]:
    rows = []
    for name, (a, i, d, note) in ILLUSTRATIVE_STATES.items():
        rows.append({"state": name, "arousal": a, "integration": i,
                     "differentiation": d,
                     "capacity_proxy": round(consciousness_capacity(a, i, d), 3),
                     "note": note})
    return rows


# ----------------------------------------------------------------------
# 3. Bayesian honest-unknown engine
# ----------------------------------------------------------------------
HYPOTHESES = ("cessation", "survival", "unknown_other")


def bayesian_update(priors: dict, likelihood_ratios: dict) -> dict:
    """Posterior over hypotheses given evidence.

    ``likelihood_ratios[h]`` = P(evidence | h) up to a common scale
    (only ratios matter). Returns normalised posteriors. Raises on
    negative/zero-sum inputs rather than silently inventing numbers.
    """
    keys = list(priors)
    if set(keys) != set(likelihood_ratios):
        raise ValueError("priors and likelihood_ratios need the same hypotheses")
    if any(v < 0 for v in priors.values()) or sum(priors.values()) <= 0:
        raise ValueError("priors must be non-negative with positive sum")
    if any(v < 0 for v in likelihood_ratios.values()) \
            or sum(likelihood_ratios.values()) <= 0:
        raise ValueError("likelihood ratios must be non-negative with positive sum")
    unnorm = {h: priors[h] * likelihood_ratios[h] for h in keys}
    total = sum(unnorm.values())
    return {h: unnorm[h] / total for h in keys}


def prior_sensitivity(likelihood_ratios: dict,
                      prior_survival_grid=(0.01, 0.1, 0.3, 0.5, 0.7, 0.9)) -> list[dict]:
    """Posterior survival probability as the prior varies, holding the
    unknown/other prior at 0.1 and giving the rest to cessation.
    Demonstrates: weak evidence (ratios near 1) barely moves anyone;
    only strong, replicated, veridical evidence could."""
    rows = []
    for ps in prior_survival_grid:
        pu = 0.1
        pc = 1.0 - ps - pu
        if pc < 0:
            continue
        post = bayesian_update(
            {"cessation": pc, "survival": ps, "unknown_other": pu},
            likelihood_ratios)
        rows.append({"prior_survival": ps,
                     "posterior_survival": round(post["survival"], 4),
                     "posterior_cessation": round(post["cessation"], 4),
                     "posterior_unknown": round(post["unknown_other"], 4)})
    return rows
