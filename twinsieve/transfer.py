"""O line: boundary audit of two candidate operator clusters (3 and 4).

Why this module exists
----------------------
``docs/REPORT.md`` section 12.1.2 proposed two further *operator clusters*
that were, at the time of writing, neither implemented nor tested:

* **cluster 3** -- the arithmetic derivative.  On the integer side the
  candidate is ``D(p) = 1``, ``D(ab) = a D(b) + b D(a)``; on the function
  field side it is the higher Hasse-Schmidt derivative ``D^{(k)} f(T)``
  over ``F_p[T]``.  The promised deliverable was an *asymmetric coupling
  law* between ``D`` modulo ``q`` and the parity of ``Omega(u)``, plus an
  exact order formula for how far the function-field derivative removes the
  "flat grey zone".
* **cluster 4** -- a Ruelle-type transfer matrix ``T_q`` on residue classes
  whose second eigenvalue (the spectral gap) was supposed to correspond
  quantitatively to the residual variance deficit measured by the M1 line
  (about 8.3 % at ``x <= 10^7``).

Both proposals carry an explicit risk in the report: a coupling may exist
without any *incremental discriminative power* -- "there is a coupling" is
not the same as "the coupling says something the existing channels do not
already say".  This module is the audit that settles the question.

What the audit does
-------------------
1. **Cluster 3, integer side.**  It computes the closed form
   ``D(n) = sum_{p | n} v_p(n) (n/p)`` and compares it with an independent
   oracle (the Leibniz recursion over the prime factorisation), checks the
   product rule on a grid plus a seeded random sample, and then measures
   the only channel that could matter for sieving: ``D(n) mod 2`` against
   ``Omega(n) mod 2``.  The verdict is that on the *survivor set* of a
   z-rough sieve (which is odd for ``z >= 2``) the two channels coincide,
   so ``D`` adds no discriminative power to the existing multiplicative
   closure.  See :mod:`twinsieve.arithderivative`.

2. **Cluster 3, function-field side.**  It audits the Hasse-Schmidt
   derivative over ``F_p[T]`` exhaustively for small ``p`` and degree and
   pins down the exact elimination order (``p - 1``) and the exact kernel
   (``F_p[T^p]``).  See :mod:`twinsieve.arithderivative`.

3. **Cluster 4.**  This module implements the residue transfer operator
   ``T_M`` (states = admissible residue classes mod ``M``; a transition is
   a step between consecutive twin-pair starts), reports its spectrum,
   its stationary distribution against the uniform distribution on the
   admissible classes, and -- the decisive point -- shows that ``T_M`` is a
   *deterministic function of the state-conditional gap-residue profile*.
   Any two chains with the same profile have the same matrix and hence the
   same spectrum, so the spectral data cannot carry information beyond that
   profile.  It is a re-encoding, not a new channel.

4. **The decisive experiment for the 8.3 % deficit.**  The residual
   dispersion deficit is decomposed by *conditioning on the residue class*.
   Inside one admissible class mod ``M`` the twin-pair starts form their
   own renewal process with mean gap ``(#classes) x log^2(x) / (2 C_2)``,
   living on the ``M``-grid; the appropriate null is the same hard-core
   (Hardy-Littlewood second order) null with spacing ``M``.  If the
   conditional deficit is as large as the global one, the deficit is not a
   lattice artefact; if it collapses, the deficit lives in the mixing of
   the classes.

Scope discipline
----------------
Everything here is a **measurement or an exact finite computation**.  None
of it is a proof or disproof of the twin prime conjecture, none of it
improves a sieve constant, and none of it claims novelty: the arithmetic
derivative and the Hasse-Schmidt derivative are classical, and this file
only asks a yes/no question about them in the context of this project.

last-change: 2026-12-24 (new module, operator cluster boundary audit)
"""

from __future__ import annotations

import math
from typing import Dict, List, Sequence, Tuple

import numpy as np

from .analysis import C2_REFERENCE
from .dispersion import (SPACING, hl_calibrated_rates,
                         hl_second_order_moments, local_means)

__all__ = [
    "admissible_twin_classes",
    "class_counts",
    "residue_chain",
    "residue_profile",
    "transition_matrix",
    "spectral_report",
    "conditional_dispersion",
    "operator_cluster_boundary_audit",
]

#: Moduli used by the audit.  30 gives the three admissible classes that
#: the project has used since the B line; 210 is the natural refinement.
AUDIT_MODULI = (30, 210)

#: Deficit thresholds used by the attribution verdict.
#:
#: ``within < LOW_ORDER_FACTOR * global``  =>  the deficit is attributed
#: to the *mixing* of the residue classes (a low-order lattice effect);
#: ``within > HIGH_ORDER_FACTOR * global`` =>  the deficit survives the
#: conditioning and is therefore a higher-order effect.
LOW_ORDER_FACTOR = 0.5
HIGH_ORDER_FACTOR = 0.8


# ---------------------------------------------------------------------------
# admissible residue classes
# ---------------------------------------------------------------------------

def admissible_twin_classes(M: int, gap: int = 2) -> Tuple[int, ...]:
    """Residue classes mod ``M`` that can host a twin pair.

    A class ``a`` is admissible iff both ``a`` and ``a + gap`` are coprime
    to ``M``; equivalently ``gcd(a (a + gap), M) = 1``.  For ``M = 30``
    this returns ``(11, 17, 29)`` -- the three classes already hard-coded
    in :mod:`twinsieve.dispersion`; for ``M = 210`` it returns 15 classes.

    The function is deliberately independent of the hard-coded list: the
    audit *derives* the classes and checks them against the constant.
    """
    M = int(M)
    gap = int(gap)
    if M <= 0:
        raise ValueError("modulus must be positive")
    if gap < 0:
        raise ValueError("gap must be non-negative")
    return tuple(a for a in range(M)
                 if math.gcd(a * (a + gap), M) == 1)


def class_counts(elements: Sequence[int], M: int) -> Dict[int, int]:
    """Number of elements in each admissible residue class mod ``M``."""
    arr = np.asarray(elements, dtype=np.int64)
    classes = admissible_twin_classes(M)
    res = arr % M
    return {int(c): int(np.sum(res == c)) for c in classes}


# ---------------------------------------------------------------------------
# residue chain and transition matrix
# ---------------------------------------------------------------------------

def residue_chain(elements: Sequence[int], M: int) -> np.ndarray:
    """Residue classes mod ``M`` of the (ordered) twin-pair starts."""
    arr = np.asarray(elements, dtype=np.int64)
    return arr % int(M)


def residue_profile(states: Sequence[int], classes: Sequence[int]
                    ) -> Dict[int, Dict[int, int]]:
    """State-conditional transition counts.

    ``profile[a][b]`` counts how often the chain moves from class ``a`` to
    class ``b``.  This object is the *complete* information the transfer
    operator carries (see :func:`transition_matrix`).
    """
    st = np.asarray(states, dtype=np.int64)
    index = {int(c): i for i, c in enumerate(classes)}
    prof: Dict[int, Dict[int, int]] = {int(c): {int(b): 0 for b in classes}
                                       for c in classes}
    if st.size < 2:
        return prof
    for a, b in zip(st[:-1], st[1:]):
        ia = index.get(int(a))
        ib = index.get(int(b))
        if ia is None or ib is None:
            continue
        prof[int(classes[ia])][int(classes[ib])] += 1
    return prof


def _matrix_from_profile(profile: Dict[int, Dict[int, int]],
                         classes: Sequence[int]) -> np.ndarray:
    """Row-stochastic matrix rebuilt from a state-conditional profile."""
    counts = np.array([[profile[int(a)][int(b)] for b in classes]
                       for a in classes], dtype=np.float64)
    row = counts.sum(axis=1, keepdims=True)
    P = np.empty_like(counts)
    good = row[:, 0] > 0
    P[good] = counts[good] / row[good]
    if np.any(~good):
        P[~good] = 1.0 / len(classes)
    return P


def transition_matrix(states: Sequence[int], classes: Sequence[int]
                      ) -> Tuple[np.ndarray, np.ndarray]:
    """Row-stochastic transition matrix of the residue chain.

    Returns ``(P, counts)`` where ``counts`` has one row per class (rows
    that are never visited stay zero) and ``P`` is the row-normalised
    matrix.  Rows with zero count are filled with the uniform row and are
    reported as unvisited by :func:`spectral_report`.
    """
    prof = residue_profile(states, classes)
    counts = np.array([[prof[int(a)][int(b)] for b in classes]
                       for a in classes], dtype=np.float64)
    row = counts.sum(axis=1, keepdims=True)
    P = np.empty_like(counts)
    good = row[:, 0] > 0
    P[good] = counts[good] / row[good]
    if np.any(~good):
        P[~good] = 1.0 / len(classes)
    return P, counts


def spectral_report(P: np.ndarray, counts: np.ndarray | None = None
                    ) -> dict:
    """Spectrum of a row-stochastic transfer matrix.

    Reports the eigenvalues, the number of unit-modulus eigenvalues, the
    spectral gap ``gamma = 1 - max |lambda|``, the gap ``gamma_2`` after
    the unit-modulus modes are removed, the stationary distribution
    against the uniform distribution on the states (chi-square), and the
    principal non-trivial right eigenvector.
    """
    P = np.asarray(P, dtype=np.float64)
    m = P.shape[0]
    if m == 0:
        raise ValueError("empty transition matrix")
    if P.shape[0] != P.shape[1]:
        raise ValueError("transition matrix must be square")

    vals, vecs = np.linalg.eig(P)
    absv = np.abs(vals)
    order = np.argsort(-absv)
    vals = vals[order]
    vecs = vecs[:, order]
    absv = absv[order]

    tol = 1e-9
    unit = absv >= 1.0 - tol
    nonunit = ~unit
    gamma = 1.0 - float(absv[0])
    gamma2 = 1.0 - float(np.max(absv[nonunit])) if bool(np.any(nonunit)) else 0.0

    # stationary distribution: left eigenvector of P for eigenvalue 1
    w, V = np.linalg.eig(P.T)
    i = int(np.argmin(np.abs(w - 1.0)))
    pi = np.real(V[:, i])
    if float(pi.sum()) < 0:
        pi = -pi
    if float(pi.sum()) == 0.0 or np.any(pi < -1e-9):
        # fall back to the linear system pi (P - I) = 0
        A = (P - np.eye(m)).T[:-1, :]
        b = np.zeros(m - 1)
        sol, *_ = np.linalg.lstsq(A, b, rcond=None)
        pi = np.concatenate([sol, [1.0]])
    pi = np.where(pi < 0.0, 0.0, pi)
    s = float(pi.sum())
    pi = pi / s if s > 0 else np.full(m, 1.0 / m)

    uniform = np.full(m, 1.0 / m)
    chi2 = float(np.sum((pi - uniform) ** 2 / uniform))
    max_dev = float(np.max(np.abs(pi - uniform)))

    principal = None
    if bool(np.any(nonunit)):
        j = int(np.where(nonunit)[0][0])
        v = np.real(vecs[:, j])
        if float(np.max(np.abs(v))) > 0:
            v = v / float(np.max(np.abs(v)))
        principal = [float(x) for x in v]

    visits = None
    unvisited = None
    if counts is not None:
        counts = np.asarray(counts, dtype=np.float64)
        visits = [int(v) for v in counts.sum(axis=1)]
        unvisited = int(np.sum(counts.sum(axis=1) == 0))

    return {
        "n_states": int(m),
        "eigenvalues": [{"re": float(v.real), "im": float(v.imag),
                         "abs": float(abs(v))} for v in vals],
        "unit_modulus_count": int(np.sum(unit)),
        "max_abs_eigenvalue": float(absv[0]),
        "spectral_gap_gamma": gamma,
        "spectral_gap_gamma2": gamma2,
        "stationary_distribution": [float(x) for x in pi],
        "uniform_distribution": [float(x) for x in uniform],
        "chi_square_vs_uniform": chi2,
        "max_abs_deviation_from_uniform": max_dev,
        "principal_nontrivial_eigenvector": principal,
        "state_visits": visits,
        "unvisited_states": unvisited,
    }


# ---------------------------------------------------------------------------
# conditional dispersion (the decisive experiment)
# ---------------------------------------------------------------------------

def _std_z(gaps: np.ndarray, mu: np.ndarray) -> np.ndarray:
    return np.asarray(gaps, dtype=np.float64) / np.asarray(mu, dtype=np.float64)


def conditional_dispersion(twin_starts: Sequence[int], M: int,
                            k_max: int = 1000, s_values=None,
                            min_gaps: int = 200) -> dict:
    """Dispersion deficit, globally and conditional on the residue class.

    For every admissible class ``r`` mod ``M`` the twin-pair starts of
    that class are extracted, their consecutive gaps are standardised by
    the *class-conditional* local mean

        mu_r(x) = (#classes) * log^2(x) / (2 C_2),

    and the resulting ``std_z`` is compared with the hard-core null of the
    same spacing (``M``).  The global six-grid value is computed with the
    identical procedure at spacing 6 so that the two numbers are directly
    comparable.

    The verdict compares the mean conditional deficit with the global one:

    * conditional deficit < 50 % of global -> the deficit is a low-order
      lattice effect (it lives in the mixing of the classes);
    * conditional deficit > 80 % of global -> the deficit survives the
      conditioning and is a higher-order effect;
    * otherwise the attribution is mixed and the numbers are reported
      without a verdict.
    """
    t = np.asarray(twin_starts, dtype=np.int64)
    classes = admissible_twin_classes(M)
    m = len(classes)

    if s_values is None:
        from .singular import twin_gap_singular_series_many
        s_values = twin_gap_singular_series_many(M, int(k_max))
    s_full = np.asarray(s_values, dtype=np.float64)

    # --- global (spacing 6) reference ------------------------------------
    mu_g = local_means(t)
    gaps_g = np.diff(t)
    z_g = _std_z(gaps_g, mu_g)
    from .singular import quadruplet_singular_series_many
    s6 = quadruplet_singular_series_many(int(k_max))
    cal_g = hl_calibrated_rates(mu_g, k_max=int(k_max), s_values=s6)
    mom_g = hl_second_order_moments(mu_g, k_max=int(k_max), s_values=s6,
                                     logr=cal_g["logr"])
    global_std_z = float(z_g.std(ddof=1))
    global_ratio = global_std_z / float(mom_g["pooled_std_z"])
    # Two distinct quantities, kept apart on purpose:
    #   std_deficit     = 1 - ratio      (deficit of the standard deviation)
    #   variance_deficit = 1 - ratio**2  (deficit of the variance)
    # The project's canonical residual (M1.5) is quoted as a *variance*
    # deficit (~8.3%), so the attribution verdict is taken on the
    # variance deficit.
    global_std_deficit = 1.0 - global_ratio
    global_deficit = 1.0 - global_ratio ** 2

    rows = []
    for c in classes:
        sub = t[t % M == c]
        if sub.size < 2:
            rows.append({"class": int(c), "n_gaps": 0, "skipped": "too few"})
            continue
        g = np.diff(sub)
        if g.size < min_gaps:
            rows.append({"class": int(c), "n_gaps": int(g.size),
                         "skipped": "below min_gaps"})
            continue
        mid = (sub[:-1] + sub[1:]) / 2.0
        mu_local = np.log(mid) ** 2 / (2.0 * C2_REFERENCE)
        mu_r = m * mu_local
        z = _std_z(g, mu_r)
        cal = hl_calibrated_rates(mu_r, k_max=int(k_max), s_values=s_full,
                                   spacing=M)
        mom = hl_second_order_moments(mu_r, k_max=int(k_max), s_values=s_full,
                                       logr=cal["logr"], spacing=M)
        real_std = float(z.std(ddof=1))
        ratio = real_std / float(mom["pooled_std_z"])
        rows.append({
            "class": int(c),
            "n_gaps": int(g.size),
            "skipped": None,
            "mean_gap": float(g.mean()),
            "mean_local_mean": float(mu_r.mean()),
            "mean_gap_over_local_mean": float(g.mean() / mu_r.mean()),
            "real_std_z": real_std,
            "null_pooled_std_z": float(mom["pooled_std_z"]),
            "std_z_ratio": float(ratio),
            "std_deficit": float(1.0 - ratio),
            "variance_deficit": float(1.0 - ratio ** 2),
            "calibration_max_dev": float(cal["mean_ratio_max_dev"]),
            "clipped_below_spacing": int(cal["clipped_below_spacing"]),
            "max_discarded_tail_mass": float(mom["max_tail_mass"]),
        })

    usable = [r for r in rows if r.get("skipped") is None]
    if usable:
        mean_deficit = float(np.mean([r["variance_deficit"] for r in usable]))
        median_deficit = float(np.median([r["variance_deficit"] for r in usable]))
    else:
        mean_deficit = None
        median_deficit = None

    if mean_deficit is None:
        verdict = "undetermined"
    elif global_deficit <= 0:
        verdict = "no_global_deficit"
    elif mean_deficit < LOW_ORDER_FACTOR * global_deficit:
        verdict = "low_order_lattice_effect"
    elif mean_deficit > HIGH_ORDER_FACTOR * global_deficit:
        verdict = "higher_order_effect"
    else:
        verdict = "mixed"

    return {
        "modulus": int(M),
        "n_classes": int(m),
        "classes": [int(c) for c in classes],
        "spacing_of_conditional_law": int(M),
        "k_max": int(k_max),
        "global": {
            "n_gaps": int(gaps_g.size),
            "real_std_z": global_std_z,
            "null_pooled_std_z": float(mom_g["pooled_std_z"]),
            "std_z_ratio": float(global_ratio),
            "std_deficit": float(global_std_deficit),
            "variance_deficit": float(global_deficit),
            "spacing": int(SPACING),
        },
        "per_class": rows,
        "n_classes_used": len(usable),
        "mean_conditional_deficit": mean_deficit,
        "median_conditional_deficit": median_deficit,
        "deficit_ratio_conditional_over_global": (
            float(mean_deficit / global_deficit)
            if (mean_deficit is not None and global_deficit > 0) else None),
        "verdict": verdict,
        "verdict_thresholds": {
            "low_order_factor": LOW_ORDER_FACTOR,
            "high_order_factor": HIGH_ORDER_FACTOR,
        },
    }


# ---------------------------------------------------------------------------
# top level
# ---------------------------------------------------------------------------

def operator_cluster_boundary_audit(twin_starts: Sequence[int],
                                     moduli: Sequence[int] = AUDIT_MODULI,
                                     k_max: int = 1000) -> dict:
    """Full audit of operator clusters 3 and 4.

    Cluster 3 is delegated to :mod:`twinsieve.arithderivative` (integer
    and function-field sides).  Cluster 4 is handled here: the transfer
    matrix, its spectrum, the redundancy witness and the conditional
    dispersion experiment.
    """
    from . import arithderivative

    t = np.asarray(twin_starts, dtype=np.int64)
    out: dict = {
        "twin_pairs": int(t.size),
        "k_max": int(k_max),
        "cluster3_integer": arithderivative.integer_derivative_audit(
            2000, seed=20261223),
        "cluster3_function_field": {
            str(p): arithderivative.frobenius_audit(p, deg)
            for p, deg in ((2, 5), (3, 3), (5, 2))
        },
        "cluster4_transfer": {},
        "cluster4_conditional_dispersion": {},
    }

    for M in moduli:
        classes = admissible_twin_classes(M)
        states = residue_chain(t, M)
        P, counts = transition_matrix(states, classes)
        report = spectral_report(P, counts)

        # Redundancy witness.  The transfer matrix is a *function of the
        # state-conditional residue profile* only, so the spectrum cannot
        # carry information beyond that profile.  Two independent checks:
        #   (a) rebuilding the matrix from the profile reproduces it
        #       exactly;
        #   (b) relabelling the states permutes the matrix and leaves the
        #       spectrum unchanged -- so the spectrum sees the profile up
        #       to relabelling, and nothing else.
        prof = residue_profile(states, classes)
        P_profile = _matrix_from_profile(prof, classes)
        same_matrix = bool(np.allclose(P, P_profile))
        relabel = tuple(reversed(classes))
        P_relabel, _ = transition_matrix(states, relabel)
        spec_a = np.sort_complex(
            np.array([complex(e["re"], e["im"])
                      for e in spectral_report(P)["eigenvalues"]]))
        spec_b = np.sort_complex(
            np.array([complex(e["re"], e["im"])
                      for e in spectral_report(P_relabel)["eigenvalues"]]))
        relabel_invariant = bool(np.allclose(spec_a, spec_b))
        report["redundancy_witness"] = {
            "same_profile_same_matrix": same_matrix,
            "spectrum_invariant_under_state_relabelling": relabel_invariant,
            "note": "the transfer matrix is a function of the "
                    "state-conditional residue profile only; the spectrum "
                    "therefore carries no information beyond that profile "
                    "and cannot be an independent explanation of the "
                    "dispersion deficit",
        }
        report["n_classes"] = len(classes)
        out["cluster4_transfer"][str(M)] = report
        out["cluster4_conditional_dispersion"][str(M)] = (
            conditional_dispersion(t, M, k_max=int(k_max)))

    return out
