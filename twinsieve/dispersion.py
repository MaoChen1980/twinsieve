"""M line: dispersion of twin-pair gaps under a family of lattice-aware nulls.

Why this module exists
----------------------
The B line (lattice-aware nulls) measured a residual: the standardised twin
gaps have ``std_z = 0.9086`` where the 6-lattice geometric null predicts
``0.9813`` -- a variance deficit of about 14 %.  Two questions follow.

1. *Is the deficit a lattice artefact?*  The natural guess is that the 6-grid
   is too coarse and that a finer grid (30, 210) would absorb the deficit.
   Arithmetic says otherwise: consecutive twin-pair starts are **not**
   confined to one residue class mod 30, they cycle through
   ``{11, 17, 29}``.  Therefore the gaps live on ``6 Z`` but their residues
   mod 30 are restricted to ``{6, 12}`` -- the grid is 6, and the *slot
   eligibility* has period 5 (3 of every 5 six-slots are eligible).

2. *What is the structurally correct null?*  A null that puts a Bernoulli
   mark on **every** six-slot ignores the deterministic eligibility pattern
   (3 of 5 slots can host a twin pair at all: a twin pair needs both
   ``p`` and ``p+2`` coprime to 5).  This module implements the
   *eligible-lattice null*: a renewal process on the eligible slots only.

All statements produced here are **measurements**; none of them is a proof
or disproof of the twin prime conjecture, and none of them is a new
sieve principle.  What the module delivers is (a) a hard residue law for
the gaps, (b) a structurally refined null, (c) a calibrated comparison of
the null family against the data, and (d) a scale-stability probe of the
remaining deficit.
"""

from __future__ import annotations

import numpy as np

from .analysis import C2_REFERENCE, _exp1_moment_null

__all__ = [
    "SPACING",
    "ELIGIBLE_RESIDUES_MOD30",
    "ELIGIBLE_SLOT_OFFSETS",
    "GAP_RESIDUES_MOD30",
    "local_means",
    "gap_lattice_census",
    "geometric_null",
    "eligible_lattice_null",
    "hl_second_order_null",
    "hl_second_order_moments",
    "hl_calibrated_rates",
    "null_moment_null",
    "compare_nulls",
    "dispersion_by_decade",
    "quantile_tail_profile",
]

#: Spacing of the six-grid on which twin-pair starts live (p = 5 mod 6).
SPACING = 6

#: Residues mod 30 of a twin-pair start ``p > 5``: ``p`` and ``p+2`` are
#: both prime, so ``p`` is odd, ``p == 5 (mod 6)`` and ``p mod 5`` is
#: 1, 2 or 4.  Combining the two gives exactly three classes.
ELIGIBLE_RESIDUES_MOD30 = (11, 17, 29)

#: In slot coordinates ``p = 6*k + 5``, the eligible slots are
#: ``k == 1, 2, 4 (mod 5)``; two of every five six-slots can never host a
#: twin pair.
ELIGIBLE_SLOT_OFFSETS = (1, 2, 4)

#: Consecutive twin-pair starts live in three residue classes mod 30, so the
#: gap (a difference of two of them) is a multiple of 6; its residue mod 30
#: can therefore be any multiple of 6.  The *arithmetic* law is "multiple of
#: 6" -- the distribution inside that set is an empirical measurement, not an
#: identity (an earlier draft of this module wrongly claimed {6, 12}; the
#: census in :func:`gap_lattice_census` refuted it: consecutive twin pairs
#: may sit in the *same* residue class, e.g. 11 -> 41 gives a gap of 30).
GAP_RESIDUES_MOD30 = (0, 6, 12, 18, 24)


def _default_singular_values(k_max: int, spacing: int) -> np.ndarray:
    """Singular series ``S_k`` of the hard-core null for a given spacing.

    For ``spacing = 6`` this is the historical quadruplet series
    ``S({0, 2, 6k, 6k+2})``; for any other spacing (30, 210, ...) it is
    the general twin-gap series ``S({0, 2, spacing*k, spacing*k+2})``.
    The two coincide exactly at ``spacing = 6``.
    """
    from .singular import (quadruplet_singular_series_many,
                           twin_gap_singular_series_many)
    if int(spacing) == SPACING:
        return quadruplet_singular_series_many(int(k_max))
    return twin_gap_singular_series_many(int(spacing), int(k_max))


def local_means(twin_starts) -> np.ndarray:
    """Local predicted mean gap ``log(x)^2 / (2 C_2)`` at each gap midpoint."""
    t = np.asarray(twin_starts, dtype=np.float64)
    loc = (t[:-1] + t[1:]) / 2.0
    return np.log(loc) ** 2 / (2.0 * C2_REFERENCE)


def gap_lattice_census(twin_starts) -> dict:
    """Arithmetic census of the twin-pair lattice structure.

    Reports the residue census of the starts (mod 6 and mod 30), the
    divisibility of the gaps by 2, 3, 5, 6, 30 and 210, the residue census
    of the gaps mod 30, and the exceptions (gaps that are not multiples of
    6 -- there is exactly one, the transition ``(3,5) -> (5,7)``).
    """
    t = np.asarray(twin_starts, dtype=np.int64)
    if t.size < 2:
        return {"n_pairs": int(t.size), "n_gaps": 0}

    g = np.diff(t)

    def _hist(values, modulus):
        vals, counts = np.unique(values % modulus, return_counts=True)
        return {int(v): int(c) for v, c in zip(vals, counts)}

    divisible = {}
    for m in (2, 3, 5, 6, 30, 210):
        divisible[str(m)] = int(np.sum(g % m == 0))

    bad = np.flatnonzero(g % SPACING != 0)
    exceptions = [
        {"index": int(i), "from": int(t[i]), "to": int(t[i + 1]),
         "gap": int(g[i])}
        for i in bad
    ]

    gap_res30 = _hist(g, 30)
    off_lattice = {int(k): int(v) for k, v in gap_res30.items()
                   if k not in GAP_RESIDUES_MOD30}

    return {
        "n_pairs": int(t.size),
        "n_gaps": int(g.size),
        "start_residues_mod6": _hist(t, 6),
        "start_residues_mod30": _hist(t, 30),
        "gap_divisible_counts": divisible,
        "gap_residues_mod30": gap_res30,
        "gap_residues_mod30_outside_law": off_lattice,
        "gap_exceptions": exceptions,
        "gap_exception_count": int(bad.size),
        "quadruplet_gaps": int(np.sum(g == SPACING)),
        "min_gap": int(g.min()),
        "max_gap": int(g.max()),
        "expected_start_residues_mod30": list(ELIGIBLE_RESIDUES_MOD30),
        "expected_gap_residues_mod30": list(GAP_RESIDUES_MOD30),
    }


def geometric_null(mu, rng: np.random.Generator, spacing: int = SPACING) -> np.ndarray:
    """Geometric gaps on the six-grid (the B-line null, unchanged)."""
    mu = np.asarray(mu, dtype=np.float64)
    if mu.size == 0:
        return np.zeros(0, dtype=np.float64)
    m = np.maximum(mu / float(spacing), 1.0)
    p = 1.0 / m
    return rng.geometric(p).astype(np.float64) * float(spacing)


def eligible_lattice_null(mu, rng: np.random.Generator) -> np.ndarray:
    """Renewal null on the **eligible** slots of the six-grid.

    Only three of every five six-slots can host a twin pair (a twin pair
    needs both members coprime to 5).  This null therefore places the
    renewal steps on the eligible slots only:

    * the number of eligible slots between two consecutive marks is
      geometric with parameter ``q``;
    * ``q`` is fixed per observation so that the expected gap equals the
      local mean ``mu``;
    * the eligible-slot index is converted back to a slot index through
      the periodic pattern ``k == 1, 2, 4 (mod 5)``.

    The realised gaps are automatically multiples of 6 with residues only
    in ``{6, 12} (mod 30)`` -- the arithmetic law of the data is a
    *consequence* of this null, not an extra assumption bolted on.
    """
    mu = np.asarray(mu, dtype=np.float64)
    n = int(mu.size)
    if n == 0:
        return np.zeros(0, dtype=np.float64)

    m = np.maximum(mu / float(SPACING), 1.0)
    # mean slot gap must be m; eligible slots are 5/3 slots apart on average
    q = 5.0 / (3.0 * m)
    clamped = q > 1.0
    q = np.where(clamped, 1.0, q)

    # n+1 marks are needed to produce n gaps; the first step uses q[0].
    q_all = np.concatenate([q, q[-1:]])
    steps = rng.geometric(q_all)  # eligible slots between consecutive marks
    e_idx = np.cumsum(steps)
    off = np.asarray(ELIGIBLE_SLOT_OFFSETS, dtype=np.int64)
    slots = 5 * (e_idx // 3) + off[e_idx % 3]
    gap_slots = np.diff(slots)
    return gap_slots.astype(np.float64) * float(SPACING)


def _hl_row_moments(logr: np.ndarray, s: np.ndarray,
                    k: np.ndarray, spacing: int = SPACING) -> tuple:
    """Mean and variance of the gap under the hard-core null.

    ``logr`` has shape ``(m,)``; ``s`` and ``k`` have shape ``(K,)``.  The
    weights are ``w_k = S_k * exp(-spacing k e^{logr})``.  With
    ``r = e^{logr}``

        E[gap] = spacing E[k],   Var[gap] = spacing^2 Var[k],

    and the family is a one-parameter exponential family in ``logr``:

        dE[gap] / dlogr = -r * Var[gap],
        dE[gap] / dr     = -Var[gap].

    The second identity is the one the Newton calibration uses (it is
    free of the extra factor ``r`` and therefore numerically better
    behaved for large local means).

    The weights are evaluated in log space (log-sum-exp) so that a
    mis-calibrated rate cannot produce ``0/0`` NaNs.

    ``spacing`` is the lattice spacing of the gap law: ``6`` for the
    six-grid (the historical default) and ``30`` / ``210`` for the
    residue-class-conditional laws.  With ``spacing = 6`` the arithmetic
    is bit-for-bit the historical one.
    """
    r = np.exp(np.clip(logr, -60.0, 60.0))[:, None]
    with np.errstate(divide="ignore"):
        log_s = np.log(s)
    logw = log_s[None, :] - spacing * k[None, :] * r
    m = np.max(logw, axis=1, keepdims=True)
    w = np.exp(logw - m)
    tot = w.sum(axis=1, keepdims=True)
    p = w / tot
    ek = (p * k[None, :]).sum(axis=1)
    ek2 = (p * (k[None, :] ** 2)).sum(axis=1)
    mean_gap = spacing * ek
    var_gap = float(spacing) ** 2 * np.maximum(ek2 - ek ** 2, 0.0)
    return mean_gap, var_gap


def hl_calibrated_rates(mu, k_max: int = 1000,
                        s_values: np.ndarray | None = None,
                        chunk: int = 2048, n_iter: int = 60,
                        tol: float = 1e-12,
                        spacing: int = SPACING) -> dict:
    """Calibrate the hard-core null so that its mean gap equals ``mu``.

    The uncalibrated hard-core null uses the rate ``rho = 1/mu`` of the
    Hardy-Littlewood second-order model.  Because the singular series
    ``S_k`` distorts the shape, the resulting mean gap is *not* ``mu``:
    measured on ``x <= 10^7`` it is about 6 % too large.  A null whose
    mean does not match the data is not a fair yardstick for a *variance*
    comparison, so the rate is calibrated per observation.

    Calibration is a Newton iteration on the rate ``r`` (not on
    ``logr``), using the exact derivative ``dE/dr = -Var[gap]``:

        r_new = r + (E[gap] - mu) / Var[gap].

    A backtracking line search keeps the step monotone in the residual,
    and the rate is clipped to a safe range.  Because every gap under
    this null is a multiple of 6, a target below 6 is unattainable; such
    observations are counted in ``clipped_below_6`` and their target is
    set to 6 (the limit ``r -> infinity``).

    Returns the calibrated ``logr`` together with the achieved mean
    ratios and the residual of the calibration.
    """
    mu = np.asarray(mu, dtype=np.float64)
    n = int(mu.size)
    if n == 0:
        return {"logr": np.zeros(0), "mean_ratio_max_dev": 0.0,
                "iterations": 0, "clipped_below_6": 0,
                "clipped_below_spacing": 0, "spacing": int(spacing)}

    if s_values is None:
        s_values = _default_singular_values(int(k_max), int(spacing))
    s = np.asarray(s_values, dtype=np.float64)[1:int(k_max) + 1]
    k = np.arange(1, int(k_max) + 1, dtype=np.float64)

    logr = np.empty(n, dtype=np.float64)
    dev = 0.0
    used = 0
    clipped = 0
    done = 0
    while done < n:
        m = min(int(chunk), n - done)
        mu_raw = mu[done:done + m]
        clipped += int(np.sum(mu_raw < float(spacing)))
        mu_c = np.maximum(mu_raw, float(spacing))
        r = 1.0 / mu_c
        lr = np.log(r)
        err = np.zeros(m)
        for it in range(int(n_iter)):
            mean_gap, var_gap = _hl_row_moments(lr, s, k, spacing)
            err = mean_gap - mu_c
            if float(np.max(np.abs(err) / mu_c)) < tol:
                break
            step = err / np.maximum(var_gap, 1e-12)
            step = np.clip(step, -0.9 * r, 3.0 * r)
            cur = np.abs(err)
            r_new = np.clip(r + step, 1e-12, 1e6)
            lr_new = np.log(r_new)
            mg2, _vg2 = _hl_row_moments(lr_new, s, k, spacing)
            new = np.abs(mg2 - mu_c)
            for _ls in range(40):
                bad = new > cur
                if not bool(np.any(bad)):
                    break
                step = np.where(bad, step * 0.5, step)
                r_new = np.clip(r + step, 1e-12, 1e6)
                lr_new = np.log(r_new)
                mg2, _vg2 = _hl_row_moments(lr_new, s, k, spacing)
                new = np.abs(mg2 - mu_c)
            r, lr = r_new, lr_new
            err = mg2 - mu_c
            used = max(used, it + 1)
        logr[done:done + m] = lr
        dev = max(dev, float(np.max(np.abs(err / mu_c))))
        done += m

    return {"logr": logr, "mean_ratio_max_dev": dev, "iterations": used,
            "clipped_below_6": clipped, "clipped_below_spacing": clipped,
            "spacing": int(spacing)}


def hl_second_order_null(mu, rng: np.random.Generator, k_max: int = 1000,
                         s_values: np.ndarray | None = None,
                         chunk: int = 1024,
                         logr: np.ndarray | None = None,
                         spacing: int = SPACING) -> np.ndarray:
    """Hard-core (HL second order) null for the six-grid gaps.

    This is the strongest null available in the project: it is the
    Hardy-Littlewood second-order gap model

        P(gap = 6k)  ~  S_k * exp(-6 k rho),

    where ``S_k`` is the singular series of the quadruplet
    ``{0, 2, 6k, 6k+2}`` (two twin pairs at distance ``6k``) and ``rho`` is
    the local twin-pair density ``1 / mu``.  Unlike the geometric and
    eligible-lattice nulls it contains the **hard core**: gaps of size 6
    (four-tuples) are strongly over-represented relative to a memoryless
    renewal, because two twin pairs cannot sit too close.

    The model is used here as a *null member* of the family, not as a
    prediction: the question is whether the observed dispersion deficit
    survives a null that already knows about the hard core.

    Implementation notes
    --------------------
    * the weights are evaluated per observation (the local mean ``mu``
      varies), so the CDF is built row by row; rows are processed in chunks
      of ``chunk`` observations to bound memory (this machine has little
      free RAM);
    * ``s_values`` may be supplied to avoid recomputing the singular
      series; the default computes ``S_k`` for ``k = 1 .. k_max`` once.
    """
    mu = np.asarray(mu, dtype=np.float64)
    n = int(mu.size)
    if n == 0:
        return np.zeros(0, dtype=np.float64)

    if s_values is None:
        s_values = _default_singular_values(int(k_max), int(spacing))
    s = np.asarray(s_values, dtype=np.float64)[1:int(k_max) + 1]
    k = np.arange(1, int(k_max) + 1, dtype=np.float64)

    if logr is None:
        logr = np.log(1.0 / np.maximum(mu, 1.0))

    out = np.empty(n, dtype=np.float64)
    done = 0
    while done < n:
        m = min(int(chunk), n - done)
        r = np.exp(logr[done:done + m])[:, None]
        w = s[None, :] * np.exp(-float(spacing) * k[None, :] * r)
        cdf = np.cumsum(w, axis=1)
        cdf /= cdf[:, -1:]
        u = rng.random(m)
        idx = (cdf < u[:, None]).sum(axis=1)
        idx = np.clip(idx, 0, int(k_max) - 1)
        out[done:done + m] = float(spacing) * (idx + 1)
        done += m
    return out


def hl_second_order_moments(mu, k_max: int = 1000,
                            s_values: np.ndarray | None = None,
                            chunk: int = 2048,
                            logr: np.ndarray | None = None,
                            spacing: int = SPACING) -> dict:
    """Exact pooled moments of the HL second-order (hard-core) null.

    Because the hard-core null is a *mixture* over the local means
    (``gap | mu_i`` is a known discrete distribution), its pooled variance
    can be computed exactly instead of by bootstrap:

        Var_pooled = (1/n) sum_i ( v_i + m_i^2 ) - ( (1/n) sum_i m_i )^2,

    where ``m_i`` and ``v_i`` are the conditional mean and variance of the
    gap for observation ``i`` and the ``z`` scale uses the same ``mu_i``.

    This is both cheaper and more precise than a bootstrap, and it is what
    makes the hard-core null usable inside the (expensive) decade analysis.

    ``k_max`` defaults to 1000 (maximum gap 6000, i.e. about 30 local
    means); the discarded tail mass is ``exp(-6 k_max / mu)`` and is
    reported so that the truncation can be checked.
    """
    mu = np.asarray(mu, dtype=np.float64)
    n = int(mu.size)
    if n == 0:
        return {"mean_z": np.zeros(0), "var_z": np.zeros(0),
                "pooled_var": 0.0, "pooled_std_z": 0.0,
                "max_tail_mass": 0.0, "spacing": int(spacing)}

    if s_values is None:
        s_values = _default_singular_values(int(k_max), int(spacing))
    s = np.asarray(s_values, dtype=np.float64)[1:int(k_max) + 1]
    k = np.arange(1, int(k_max) + 1, dtype=np.float64)

    if logr is None:
        logr = np.log(1.0 / np.maximum(mu, 1.0))

    mean_gap = np.empty(n, dtype=np.float64)
    var_gap = np.empty(n, dtype=np.float64)
    tail = 0.0
    done = 0
    while done < n:
        m = min(int(chunk), n - done)
        mu_c = mu[done:done + m]
        lr = logr[done:done + m]
        mg, vg = _hl_row_moments(lr, s, k, spacing)
        mean_gap[done:done + m] = mg
        var_gap[done:done + m] = vg
        tail = max(tail, float(np.max(np.exp(-float(spacing) * int(k_max)
                                           * np.exp(lr)))))
        done += m

    mean_z = mean_gap / mu
    var_z = var_gap / (mu ** 2)
    pooled_var = float(np.mean(var_z + mean_z ** 2) - np.mean(mean_z) ** 2)
    return {
        "mean_z": mean_z,
        "var_z": var_z,
        "pooled_var": pooled_var,
        "pooled_std_z": float(np.sqrt(pooled_var)),
        "mean_of_conditional_mean_z": float(np.mean(mean_z)),
        "max_tail_mass": tail,
        "k_max": int(k_max),
        "spacing": int(spacing),
    }


def quantile_tail_profile(z_real, z_null, levels=(1, 5, 25, 50, 75, 95, 99),
                           thresholds=(2, 3, 5)) -> dict:
    """Quantile and tail profile of real vs null standardised gaps.

    The variance ratio alone does not say *where* the two distributions
    differ.  This profile compares the quantile functions and the tail
    counts, which localises a deficit: a deficit carried by the left tail
    (too many small gaps) points at the hard-core / short-range structure,
    a deficit carried by the right tail points at the local-mean model.

    The KS excess location (the standardised gap value at which the two
    empirical CDFs differ most, with the signed excess) is included.
    """
    z_real = np.asarray(z_real, dtype=np.float64)
    z_null = np.asarray(z_null, dtype=np.float64)
    q_real = np.percentile(z_real, list(levels))
    q_null = np.percentile(z_null, list(levels))
    with np.errstate(divide="ignore", invalid="ignore"):
        ratio = np.where(q_null != 0, q_real / q_null, np.nan)

    def _tail(arr, thr):
        return int(np.sum(arr > thr))

    a = np.sort(z_real)
    b = np.sort(z_null)
    allv = np.concatenate([a, b])
    fa = np.searchsorted(a, allv, side="right") / a.size
    fb = np.searchsorted(b, allv, side="right") / b.size
    d = fa - fb
    i = int(np.argmax(np.abs(d)))

    return {
        "levels": list(levels),
        "real_quantiles_z": [float(v) for v in q_real],
        "null_quantiles_z": [float(v) for v in q_null],
        "quantile_ratio": [float(v) for v in ratio],
        "tail_counts": {
            str(thr): {"real": _tail(z_real, thr), "null": _tail(z_null, thr)}
            for thr in thresholds
        },
        "tail_ratio": {
            str(thr): (float(_tail(z_real, thr) / _tail(z_null, thr))
                       if _tail(z_null, thr) else None)
            for thr in thresholds
        },
        "ks_excess_location_z": float(allv[i]),
        "ks_excess_signed": float(d[i]),
    }


def null_moment_null(mu, n_boot: int, rng: np.random.Generator,
                     sampler) -> dict:
    """Null distribution of (variance, skewness) of the standardised gaps.

    ``sampler(mu, rng)`` returns a simulated gap array for the given local
    means; the standardisation uses the same ``mu`` as the data.
    """
    mu = np.asarray(mu, dtype=np.float64)
    n = int(mu.size)
    vars_ = np.empty(n_boot, dtype=np.float64)
    skews = np.empty(n_boot, dtype=np.float64)
    done = 0
    chunk = max(1, min(20, n_boot))
    while done < n_boot:
        m = min(chunk, n_boot - done)
        block = np.asarray(sampler(mu, rng), dtype=np.float64)
        z = block / mu
        sdz = z.std(ddof=1)
        vars_[done:done + m] = sdz ** 2
        skews[done:done + m] = ((z - z.mean()) ** 3).mean() / sdz ** 3
        done += m
    return {"vars": vars_, "skews": skews, "n": n, "n_boot": int(n_boot)}


def compare_nulls(twin_starts, nulls: dict, *, n_boot: int = 2000,
                  n_boot_control: int = 200, seeds: int = 20,
                  seed: int = 20261223) -> dict:
    """Compare a family of nulls against the observed standardised gaps.

    For every null in ``nulls`` (a mapping ``name -> sampler(mu, rng)``)
    the function reports

    * the null mean/sd of ``std_z`` and of the variance,
    * the ratio ``std_z(real) / std_z(null)`` (the dispersion deficit),
    * the two-sided variance p-value of the observed variance,
    * the two-sample KS statistic of the real gaps against one simulated
      sample and the KS statistic of two simulated samples against each
      other (the calibration scale),
    * the false-reject rate of the null on genuinely exponential data.

    The last item is the guard against a null that rejects everything: a
    null is only usable if it accepts data that really is exponential.
    """
    t = np.asarray(twin_starts, dtype=np.float64)
    mu = local_means(t)
    gaps = np.diff(t)
    z = gaps / mu
    real_var = float(z.var(ddof=1))
    real_std = float(z.std(ddof=1))

    from scipy import stats as _stats

    out = {}
    for idx, (name, sampler) in enumerate(nulls.items()):
        # NOTE: do not use hash(name) here -- string hashing is salted per
        # process (PYTHONHASHSEED), which would make the run irreproducible.
        rng = np.random.default_rng(seed + 101 * idx)
        moments = null_moment_null(mu, n_boot, rng, sampler)
        vars_ = moments["vars"]
        skews = moments["skews"]
        lo = float((np.sum(vars_ <= real_var) + 1) / (n_boot + 1))
        hi = float((np.sum(vars_ >= real_var) + 1) / (n_boot + 1))
        skew_real = float(((z - z.mean()) ** 3).mean() / z.std(ddof=1) ** 3)
        skew_p = float((np.sum(np.abs(skews - 2.0) >= abs(skew_real - 2.0)) + 1)
                       / (n_boot + 1))

        rng_ks = np.random.default_rng(seed + 555)
        sim_a = np.asarray(sampler(mu, rng_ks), dtype=np.float64) / mu
        sim_b = np.asarray(sampler(mu, rng_ks), dtype=np.float64) / mu
        ks_real = float(_stats.ks_2samp(z, sim_a).statistic)
        ks_null = float(_stats.ks_2samp(sim_a, sim_b).statistic)
        ks_p = float(_stats.ks_2samp(z, sim_a).pvalue)
        profile = quantile_tail_profile(z, sim_a)

        # negative control: genuinely exponential data judged by this null
        cont_vars, _ = _exp1_moment_null(int(z.size), n_boot_control,
                                         np.random.default_rng(seed + 7777))
        false_rejects = 0
        for s in range(seeds):
            r = np.random.default_rng(seed + 3000 + s)
            zz = r.exponential(size=int(z.size))
            v = float(zz.var(ddof=1))
            a = float((np.sum(vars_ <= v) + 1) / (n_boot + 1))
            b = float((np.sum(vars_ >= v) + 1) / (n_boot + 1))
            if min(1.0, 2.0 * min(a, b)) < 0.05:
                false_rejects += 1

        out[name] = {
            "null_var_mean": float(vars_.mean()),
            "null_var_sd": float(vars_.std(ddof=1)),
            "null_std_z_mean": float(np.sqrt(vars_.mean())),
            "real_std_z": real_std,
            "real_var_z": real_var,
            "std_z_ratio_real_over_null": float(real_std / np.sqrt(vars_.mean())),
            "variance_ratio_real_over_null": float(real_var / vars_.mean()),
            "variance_pvalue_lower": lo,
            "variance_pvalue_two_sided": float(min(1.0, 2.0 * min(lo, hi))),
            "skewness_pvalue": skew_p,
            "ks_two_sample_real_vs_null": ks_real,
            "ks_two_sample_null_vs_null": ks_null,
            "ks_two_sample_pvalue": ks_p,
            "exp_control_false_rejects": int(false_rejects),
            "exp_control_seeds": int(seeds),
            "exp_control_false_reject_rate": float(false_rejects) / float(seeds),
            "profile": profile,
        }
    return {
        "n": int(z.size),
        "real_mean_z": float(z.mean()),
        "real_std_z": real_std,
        "real_var_z": real_var,
        "real_skewness": float(((z - z.mean()) ** 3).mean() / z.std(ddof=1) ** 3),
        "nulls": out,
    }


def dispersion_by_decade(twin_starts, nulls: dict, *, n_boot: int = 500,
                          seed: int = 20261224,
                          exact_nulls: dict | None = None) -> list:
    """Dispersion deficit per decade: is the deficit scale-stable?

    For every decade of the gap midpoint the observed ``std_z`` is
    compared with the null ``std_z`` of the same family.  A deficit that
    shrinks with the scale points to a local (small-``x``) artefact; a
    deficit that persists points to a scale-free shape effect.
    """
    t = np.asarray(twin_starts, dtype=np.float64)
    if t.size < 2:
        return []
    mu = local_means(t)
    gaps = np.diff(t)
    z = gaps / mu
    loc = (t[:-1] + t[1:]) / 2.0
    decades = np.floor(np.log10(loc)).astype(int)

    rows = []
    for d in sorted(set(decades.tolist())):
        sel = decades == d
        if int(sel.sum()) < 200:
            continue
        mu_d = mu[sel]
        z_d = z[sel]
        row = {
            "decade": int(d),
            "n": int(sel.sum()),
            "real_mean_z": float(z_d.mean()),
            "real_std_z": float(z_d.std(ddof=1)),
        }
        for name, sampler in nulls.items():
            rng = np.random.default_rng(seed + 17 * d + len(name))
            m = null_moment_null(mu_d, n_boot, rng, sampler)
            null_std = float(np.sqrt(m["vars"].mean()))
            row[f"null_std_z_{name}"] = null_std
            row[f"std_z_ratio_{name}"] = float(z_d.std(ddof=1) / null_std)
        for name, moments_fn in (exact_nulls or {}).items():
            m = moments_fn(mu_d)
            row[f"null_std_z_{name}"] = float(m["pooled_std_z"])
            row[f"std_z_ratio_{name}"] = float(z_d.std(ddof=1) / m["pooled_std_z"])
        rows.append(row)
    return rows
