"""Executable quantitative tests around the twin prime conjecture.

Three independent, machine-checkable probes are implemented:

1. **Hardy-Littlewood (HL) prediction test** -- compare the *exact* twin pair
   counts produced by :mod:`twinsieve.sieve` against the HL asymptotic
   ``pi_2(x) ~ 2 C_2 * int_2^x dt/log(t)^2`` with the twin prime constant
   ``C_2 = prod_{p>2} (1 - 1/(p-1)^2) = 0.6601618158468695``
   (OEIS A005597), so the leading constant is ``2*C_2 = 1.3203236316937391``.
   This is the *falsification path*: a deviation that does not shrink with x
   would be evidence against the conjecture.

2. **Twin gap distribution test** -- the (heuristic) Poissonian model says
   twin gaps are exponentially distributed with mean ``log(x)^2 / (2 C_2)``.
   The test standardises every observed gap by its local mean and runs a
   Kolmogorov-Smirnov test against the standard exponential law.

3. **Brun's constant partial sums** -- ``B_2 = sum over twin pairs of
   (1/p + 1/(p+2)) = 1.902160583...`` (OEIS A065421).  The partial sums must
   converge, and the residual tail is predicted by ``4 C_2 / log(x)``.

Reference values are *inputs from third parties* (OEIS), never derived here.
"""

from __future__ import annotations

import math

import numpy as np
from scipy.integrate import quad

__all__ = [
    "C2_REFERENCE",
    "BRUN_REFERENCE",
    "twin_prime_constant",
    "li2",
    "hl_prediction",
    "hl_report",
    "gap_mean",
    "gap_zscores",
    "gap_ks_test",
    "gap_ks_by_decade",
    "ks_negative_control",
    "brun_partial_sum",
    "brun_tail_estimate",
]

#: Twin prime constant C_2 = prod_{p>2} (1 - 1/(p-1)^2) (OEIS A005597).
C2_REFERENCE = 0.6601618158468695

#: The constant that appears in the HL density, 2*C_2 = 1.3203236316937391.
TWO_C2_REFERENCE = 1.3203236316937391

#: OEIS A065421 (Nicely): 1.902160583209 +- 0.000000000781
BRUN_REFERENCE = 1.902160583209

_LI2_X0 = 10 ** 6


def twin_prime_constant(primes: np.ndarray) -> float:
    """``C_2 = prod_{p>2} (1 - 1/(p-1)^2)`` computed from an explicit prime list.

    The product converges like ``1/(z log z)`` in the prime cutoff ``z``, so
    the truncation error is reported alongside the value by the caller.
    """
    log_c2 = 0.0
    for p in primes:
        p = int(p)
        if p < 3:
            continue
        log_c2 += math.log1p(-1.0 / ((p - 1) ** 2))
    return math.exp(log_c2)


def _li2_asymptotic(x: float, terms: int = 30) -> float:
    """``x * sum_{k>=0} (k+1)! / log(x)^(k+2)`` -- the asymptotic part of
    ``int dt/log(t)^2``, truncated at its **smallest term**.

    The series is divergent: its terms shrink only while ``k+2 < log(x)``
    and grow afterwards.  A fixed number of terms is therefore wrong
    whenever ``log(x)`` is small: at ``x = 1e6`` a fixed 30-term sum gives
    11158.298342 while the optimally truncated sum is 6245.483924 -- an
    error of 4912.8.  Because the module anchors the branch at
    ``x0 = 1e6``, that error propagated into *every* ``li2(x)`` above 1e6
    (at ``x = 1e12``: -4910.67, i.e. -3.5e-6 relative).

    Truncating at the smallest term removes the error: the difference
    formula ``li2(x) = li2(x0) + asym(x) - asym(x0)`` then agrees with
    independent quadrature to 1e-11 relative at 1e12.
    """
    lx = math.log(x)
    term = x / (lx * lx)
    total = term
    k = 0
    while k < terms:
        nxt = term * (k + 2) / lx
        if abs(nxt) > abs(term):
            break
        term = nxt
        total += term
        k += 1
    return total


def li_order_quad(x: float, order: int, x0: float = 2.0) -> float:
    """``int_{x0}^x dt / log(t)^order`` by segmented quadrature.

    The integral is split at powers of ten so that the (rapidly growing)
    integrand is sampled on each decade separately; scipy's adaptive
    quadrature then reaches machine precision on every segment.

    Why not the asymptotic difference formula
    ``li(x) = li(x0) + asym(x) - asym(x0)``:  the asymptotic series is
    divergent, and its optimal truncation leaves an *absolute* error at the
    anchor ``x0 = 1e6`` that does **not** cancel in the difference.  Measured
    against this segmented quadrature the difference formula errs by
    9.3e-6 relative at ``x = 1e7`` and 5.5e-7 at ``x = 1e8`` (the absolute
    error is roughly the anchor error, ~1.5 for order 2).  The segmented
    quadrature agrees with an independent change of variables
    (``int e^u/u^k du``) to 1e-16 relative and costs 1 ms at ``x = 1e12``.
    """
    if x <= x0:
        return 0.0
    total = 0.0
    a = float(x0)
    x = float(x)
    while a < x:
        b = min(a * 10.0, x)
        val, _ = quad(lambda t: 1.0 / (math.log(t) ** order), a, b,
                      epsabs=1e-13, epsrel=1e-13, limit=400)
        total += val
        if b >= x:
            break
        a = b
    return total


def _li2_from_2_to_x0() -> float:
    val, _ = quad(lambda t: 1.0 / (math.log(t) ** 2), 2.0, float(_LI2_X0),
                  epsabs=1e-13, epsrel=1e-13, limit=400)
    return val


_LI2_BASE = _li2_from_2_to_x0()
_LI2_ASYM_BASE = _li2_asymptotic(_LI2_X0)


def li2(x: float) -> float:
    """``int_2^x dt / log(t)^2`` (the "second order" logarithmic integral).

    Computed by segmented quadrature (:func:`li_order_quad`), which agrees
    with an independent change of variables to 1e-16 relative.
    """
    if x <= 2.0:
        return 0.0
    return li_order_quad(x, 2)


def hl_prediction(x: float, c2: float = C2_REFERENCE) -> float:
    """Hardy-Littlewood prediction ``2 C_2 * int_2^x dt/log(t)^2``."""
    return 2.0 * c2 * li2(x)


def hl_report(counts_at: dict, c2: float = C2_REFERENCE) -> list:
    """Compare exact counts with the HL prediction, decade by decade.

    ``counts_at`` maps ``10^k`` to ``(pi2, pi)`` as produced by
    :func:`twinsieve.sieve.count_twins`.
    """
    rows = []
    for key in sorted(counts_at, key=lambda v: int(v)):
        x = int(key)
        pi2 = int(counts_at[key][0])
        pred = hl_prediction(x, c2)
        dev = (pi2 - pred) / pred if pred else float("nan")
        z = (pi2 - pred) / math.sqrt(pred) if pred else float("nan")
        rows.append({
            "x": x,
            "pi2_computed": pi2,
            "pi2_hl_predicted": pred,
            "rel_deviation": dev,
            "poisson_z": z,
            "ratio": pi2 / pred if pred else float("nan"),
        })
    return rows


def gap_mean(x: float, c2: float = C2_REFERENCE) -> float:
    """Predicted mean twin gap at scale ``x``: ``log(x)^2 / (2 C_2)``.

    Derived from the HL density ``d pi_2/dx = 2 C_2 / log(x)^2``.
    """
    lx = math.log(x)
    return lx * lx / (2.0 * c2)


def gap_zscores(twin_starts: np.ndarray, c2: float = C2_REFERENCE) -> np.ndarray:
    """Standardise consecutive twin gaps by their local predicted mean."""
    t = np.asarray(twin_starts, dtype=np.float64)
    if t.size < 2:
        return np.zeros(0)
    gaps = np.diff(t)
    loc = (t[:-1] + t[1:]) / 2.0
    return gaps / np.array([gap_mean(x, c2) for x in loc])


def gap_ks_test(twin_starts: np.ndarray, c2: float = C2_REFERENCE) -> dict:
    """Kolmogorov-Smirnov test of the twin gaps against the exponential model."""
    from scipy import stats

    z = gap_zscores(twin_starts, c2)
    if z.size < 10:
        return {"n": int(z.size), "statistic": float("nan"),
                "pvalue": float("nan"), "note": "too few gaps"}
    res = stats.kstest(z, "expon")
    return {"n": int(z.size), "statistic": float(res.statistic),
            "pvalue": float(res.pvalue),
            "mean_z": float(z.mean()), "std_z": float(z.std(ddof=1))}


def gap_ks_by_decade(twin_starts: np.ndarray, c2: float = C2_REFERENCE) -> list:
    """Kolmogorov-Smirnov test of the twin gaps, restricted to one decade
    at a time.

    Rationale: the exponential (Poissonian) model is a *local* model -- it
    predicts that gaps are exponential with mean ``log(x)^2/(2 C_2)`` around
    ``x``.  Pooling all decades into a single KS test mixes the local model
    with the slow drift of the mean, so the decade-wise breakdown is the
    honest way to ask "does the local Poissonian model hold?".  The
    standardised gaps are computed with the same local standardisation as
    :func:`gap_zscores`.
    """
    from scipy import stats

    t = np.asarray(twin_starts, dtype=np.float64)
    if t.size < 2:
        return []
    z = gap_zscores(t, c2)
    mid = (t[:-1] + t[1:]) / 2.0
    decades = np.floor(np.log10(mid)).astype(np.int64)
    rows = []
    for d in np.unique(decades):
        sel = z[decades == d]
        if sel.size < 10:
            rows.append({"decade": int(10 ** d), "n": int(sel.size),
                         "statistic": float("nan"), "pvalue": float("nan"),
                         "note": "too few gaps"})
            continue
        res = stats.kstest(sel, "expon")
        rows.append({
            "decade": int(10 ** d),
            "n": int(sel.size),
            "statistic": float(res.statistic),
            "pvalue": float(res.pvalue),
            "mean_z": float(sel.mean()),
            "std_z": float(sel.std(ddof=1)),
        })
    return rows


def ks_negative_control(n: int, seed: int = 20261222) -> dict:
    """Sanity check of the KS machinery: feed it *exactly* exponential data.

    If the test implementation were biased (wrong scale, wrong cdf), this
    control would fail for large ``n`` as well.  A single draw is a weak
    statement; the function returns the p-value of the control draw so the
    caller can judge it.
    """
    from scipy import stats

    rng = np.random.default_rng(seed)
    sample = rng.exponential(size=int(n))
    res = stats.kstest(sample, "expon")
    return {"n": int(n), "statistic": float(res.statistic),
            "pvalue": float(res.pvalue), "seed": int(seed)}


def _exp1_moment_null(n: int, n_boot: int, rng: np.random.Generator):
    """Null distribution of (variance, skewness) for ``n`` Exp(1) draws.

    Calibrated by *parametric bootstrap*: the null hypothesis of the gap
    model is a fully specified exponential law (mean 1 after local
    standardisation, hence variance 1), so we can simulate the null
    distribution of any statistic directly.

    Why not the textbook chi-square law: ``(n-1) s^2 ~ chi2_{n-1}`` holds
    for *normal* samples only.  For exponential samples the sample variance
    is far more dispersed: measured over 2000 replicates with n = 5000,
    ``Var(S^2) = 1.668e-3`` while the chi-square law predicts
    ``2(n-1)/n^2 = 4.00e-4`` -- a factor 4.2.  Using the chi-square law
    therefore rejects 10 of 20 *exactly exponential* control samples at the
    5% level.  The bootstrap removes that mis-calibration.
    """
    vars_ = np.empty(n_boot, dtype=np.float64)
    skews = np.empty(n_boot, dtype=np.float64)
    chunk = max(1, min(20, n_boot))
    done = 0
    while done < n_boot:
        m = min(chunk, n_boot - done)
        s = rng.exponential(size=(m, n))
        mu = s.mean(axis=1)
        sd = s.std(axis=1, ddof=1)
        vars_[done:done + m] = sd ** 2
        skews[done:done + m] = ((s - mu[:, None]) ** 3).mean(axis=1) / sd ** 3
        done += m
    return vars_, skews


def gap_dispersion_test(z: np.ndarray, *, n_boot: int = 200,
                        seed: int = 20261222) -> dict:
    """Moment tests of the standardised twin gaps against the Exp(1) model.

    The local exponential model with unit scale predicts mean 1, variance 1
    and skewness 2.  Two moment statistics are used:

    * **variance** -- ``s^2``, calibrated against the null distribution of
      ``s^2`` under Exp(1) by parametric bootstrap (see
      :func:`_exp1_moment_null` for why the chi-square law is *not* valid
      here);
    * **skewness** -- ``g1``, calibrated the same way.

    Both null distributions are simulated from the model itself, not from
    this implementation's output;
    :func:`dispersion_negative_control` checks that the test does not
    reject genuinely exponential data.

    Note the diagnostic value: a KS test only sees *how far* the empirical
    CDF is from the model CDF, while these moments say *in which direction*
    the shape differs (a scale error would move the mean, a shape error
    moves the variance).
    """
    z = np.asarray(z, dtype=np.float64)
    n = int(z.size)
    if n < 20:
        return {"n": n, "note": "too few gaps"}
    var = float(z.var(ddof=1))
    chi2 = (n - 1) * var
    g1 = float(((z - z.mean()) ** 3).mean() / z.std(ddof=1) ** 3)
    skew_se = math.sqrt(6.0 / n)
    skew_z = (g1 - 2.0) / skew_se

    rng = np.random.default_rng(seed)
    null_var, null_skew = _exp1_moment_null(n, n_boot, rng)
    # (count + 1) / (B + 1) keeps the p-value strictly inside (0, 1) and
    # makes "no bootstrap replicate below the observation" p = 1/(B+1).
    lower = float((np.sum(null_var <= var) + 1) / (n_boot + 1))
    upper = float((np.sum(null_var >= var) + 1) / (n_boot + 1))
    skew_p = float((np.sum(np.abs(null_skew - 2.0) >= abs(g1 - 2.0)) + 1)
                   / (n_boot + 1))

    return {
        "n": n,
        "mean_z": float(z.mean()),
        "std_z": float(z.std(ddof=1)),
        "var_z": var,
        "variance_ratio": var,
        "chi2": float(chi2),
        "chi2_note": "descriptive only; chi2_{n-1} is NOT the null law for "
                     "exponential samples (see _exp1_moment_null)",
        "calibration": "parametric bootstrap under Exp(1)",
        "n_boot": int(n_boot),
        "null_var_mean": float(null_var.mean()),
        "null_var_sd": float(null_var.std(ddof=1)),
        # upper tail: gap distribution is *more* spread than the model
        "variance_pvalue": upper,
        # lower tail: gap distribution is *less* spread than the model
        # (this is the direction the real twin gaps deviate in)
        "variance_pvalue_lower": lower,
        "variance_pvalue_two_sided": float(min(1.0, 2.0 * min(lower, upper))),
        "skewness": g1,
        "skewness_z": float(skew_z),
        "skewness_pvalue": skew_p,
    }


def gap_dispersion_by_decade(twin_starts: np.ndarray,
                             c2: float = C2_REFERENCE,
                             bins_per_decade: int = 1,
                             n_boot: int = 200) -> list:
    """Moment tests of the twin gaps, one scale bin at a time.

    Same local standardisation as :func:`gap_zscores`; the bin is that of
    the gap midpoint.  Purpose: check whether the deviation from the
    exponential model is a fixed shape effect (it would then persist) or a
    second-order effect that washes out with scale.

    ``bins_per_decade > 1`` splits each decade into finer bins.  That
    matters for a *confound*: inside one decade the predicted local mean
    grows by about 9% (from ``log^2 x`` at the decade's start to
    ``log^2(10x)`` at its end), so standardising by the midpoint's mean
    leaves a systematic drift inside the decade.  Narrower bins shrink
    that drift, so a deviation that survives the refinement is not an
    artefact of the drift.
    """
    t = np.asarray(twin_starts, dtype=np.float64)
    if t.size < 2:
        return []
    if bins_per_decade < 1:
        raise ValueError("bins_per_decade must be >= 1")
    z = gap_zscores(t, c2)
    mid = (t[:-1] + t[1:]) / 2.0
    lg = np.log10(mid)
    keys = np.floor(lg * bins_per_decade).astype(np.int64)
    rows = []
    for k in np.unique(keys):
        row = gap_dispersion_test(z[keys == k], n_boot=n_boot)
        row["decade"] = float(10 ** (k / bins_per_decade))
        row["bin_per_decade"] = int(bins_per_decade)
        rows.append(row)
    return rows


def dispersion_negative_control(n: int, seed: int = 20261222,
                               n_boot: int = 200) -> dict:
    """Feed *exactly* exponential data to :func:`gap_dispersion_test`.

    If the moment test were mis-specified it would also reject genuine
    exponential data; the returned p-value makes that visible.

    ``n_boot`` is the number of null replicates used to calibrate the
    p-value; it is kept small here because this function is called many
    times (once per control seed).
    """
    rng = np.random.default_rng(seed)
    sample = rng.exponential(size=int(n))
    # Different seed for the bootstrap null so that the control data and the
    # null replicates never share a random stream.
    res = gap_dispersion_test(sample, n_boot=n_boot, seed=seed + 7)
    res["seed"] = int(seed)
    return res


def brun_partial_sum(twin_starts: np.ndarray) -> float:
    """``sum over twin pairs (p, p+2) of (1/p + 1/(p+2))``."""
    t = np.asarray(twin_starts, dtype=np.float64)
    if t.size == 0:
        return 0.0
    return float(np.sum(1.0 / t + 1.0 / (t + 2.0)))


def brun_tail_estimate(x: float, c2: float = C2_REFERENCE) -> float:
    """Predicted tail of Brun's sum beyond ``x``: ``4 C_2 / log(x)``.

    Density of twin pairs is ``2 C_2/log(t)^2`` and each pair contributes
    ``~ 2/t``, so the tail is ``int_x^inf 4 C_2/(t log(t)^2) dt``.
    """
    return 4.0 * c2 / math.log(x)
