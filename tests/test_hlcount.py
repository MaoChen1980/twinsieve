"""Tests for the Hardy--Littlewood density decomposition and the constellation
counting law (``twinsieve.hlcount``).

Every pinned number below was measured with the project's own machinery
(``run_clusters.py`` -> ``results/cluster_law.json``); the *laws* are the
assertions, the numbers are the regression anchors.
"""
from __future__ import annotations

import numpy as np
import pytest

from twinsieve.clusters import enumerate_block_patterns
from twinsieve.hlcount import (density_cancellation_residual, li_n_asympt,
                                li_n_asympt_with_truncation, li_n_contamination,
                                li_n_exact, primality_sieve)
from twinsieve.sextuplet import series_detail

X = 10 ** 7
K_MAX = 12


@pytest.fixture(scope="module")
def sieve():
    return primality_sieve(X + 6 * K_MAX + 2)


# --- P1: the small-t contamination is a constant in x ----------------------

@pytest.mark.parametrize("n", [2, 3, 4, 5, 6, 7, 8])
def test_contamination_is_essentially_constant_in_x(n):
    """``li_n(x) - li_n_asympt(x)`` must not grow with x.

    The contamination is the integral over the region where the prime
    density model ``1/log^n t`` is invalid (t near 2).  It is a *constant*
    K_n plus the (O(1)) truncation error of the asymptotic series.
    """
    ks = [li_n_contamination(x, n)
          for x in (10 ** 6, 10 ** 7, 10 ** 8, 10 ** 9, 10 ** 10)]
    spread = max(ks) - min(ks)
    assert spread < 0.6, "K_%d varies with x: %r" % (n, ks)
    if n >= 4:
        rel = spread / max(abs(k) for k in ks)
        # The residual spread is the optimal-truncation error of the
        # (divergent) asymptotic series: an O(1) absolute error, hence a
        # *relative* error that shrinks as K_n grows.  Measured spreads:
        # n=4 0.024, n=5 0.0064, n=6 0.0012, n=7 0.0006, n=8 0.00002.
        assert rel < 0.03, "K_%d relative spread %.4f" % (n, rel)
    if n >= 6:
        rel = spread / max(abs(k) for k in ks)
        assert rel < 0.01, "K_%d relative spread %.4f" % (n, rel)


def test_contamination_grows_with_order():
    """K_n grows with n, and its *relative* size explodes."""
    k4 = li_n_contamination(X, 4)
    k6 = li_n_contamination(X, 6)
    k8 = li_n_contamination(X, 8)
    assert k4 < k6 < k8, (k4, k6, k8)
    rel4 = k4 / li_n_asympt(X, 4)
    rel6 = k6 / li_n_asympt(X, 6)
    rel8 = k8 / li_n_asympt(X, 8)
    assert rel4 < 0.05, rel4          # quadruplets: harmless
    assert rel6 > 1.0, rel6           # sextuplets: the integral is dominated by junk
    assert rel8 > 10.0, rel8          # 8-tuples: hopeless


def test_li_n_exact_and_asympt_agree_for_large_x():
    """For large x the contamination is negligible relative to li_n."""
    for n in (2, 4):
        e = li_n_exact(10 ** 12, n)
        a = li_n_asympt(10 ** 12, n)
        assert abs(e - a) / e < 1e-4, (n, e, a)


# --- P2/P4: the counting law -----------------------------------------------

def _family_aggregate(r, sieve):
    """(measured, predicted) counts of all admissible clusters of radius r."""
    n_members = 2 * r + 4
    measured = 0
    predicted = 0.0
    for sh in enumerate_block_patterns(r=r, k_max=K_MAX):
        if not sh.admissible:
            continue
        s = series_detail(sh.offsets).singular
        off = sh.offsets
        mask = sieve[: X + 1].copy()
        for o in off:
            mask &= sieve[o: o + X + 1]
        measured += int(mask.sum())
        predicted += s * li_n_asympt(X, n_members)
    return measured, predicted


def test_counting_law_six_member_clusters(sieve):
    """6-member clusters: measured count matches ``S * li_6_asympt(x)``.

    Measured: 3594 vs 3552.10 predicted (ratio 1.0118) at x = 1e7 over the 47
    admissible shapes.  The raw integral ``li_6`` would have predicted
    14443.9 (ratio 0.2488) -- i.e. it over-predicts by a factor of 4.
    """
    measured, predicted = _family_aggregate(1, sieve)
    ratio = measured / predicted
    assert 0.98 < ratio < 1.05, (measured, predicted, ratio)


def test_counting_law_eight_member_clusters(sieve):
    """8-member clusters: the raw integral over-predicts by ~700x.

    Measured 321 vs 281.81 predicted with the large-t density (ratio 1.139
    over all p, because the small-p decades are model-invalid); the last
    decade [1e6, 1e7) alone gives ratio 0.9988.  With the raw ``li_8`` the
    prediction would be 226404.7.
    """
    measured, predicted = _family_aggregate(2, sieve)
    assert measured == 321, measured
    raw = sum(series_detail(sh.offsets).singular * li_n_exact(X, 8)
              for sh in enumerate_block_patterns(r=2, k_max=K_MAX)
              if sh.admissible)
    assert raw / measured > 100.0, (raw, measured)
    assert 0.5 < measured / predicted < 2.0, (measured, predicted)


def test_decade_resolved_counting_law(sieve):
    """Decade-resolved law: ``S * (li_n_asympt(x1) - li_n_asympt(x0))``.

    Holds tightly for the large-p decades; the small-p decades are excluded
    because the density model is invalid there (and the counts are tiny).
    """
    n_members = 6
    meas = {d: 0 for d in ((10 ** 5, 10 ** 6), (10 ** 6, 10 ** 7))}
    pred = {d: 0.0 for d in meas}
    for sh in enumerate_block_patterns(r=1, k_max=K_MAX):
        if not sh.admissible:
            continue
        s = series_detail(sh.offsets).singular
        off = sh.offsets
        mask = sieve[: X + 1].copy()
        for o in off:
            mask &= sieve[o: o + X + 1]
        pos = np.flatnonzero(mask)
        for d in meas:
            x0, x1 = d
            meas[d] += int(((pos >= x0) & (pos < x1)).sum())
            pred[d] += s * (li_n_asympt(x1, n_members) - li_n_asympt(x0, n_members))
    for d in meas:
        ratio = meas[d] / pred[d]
        assert 0.95 < ratio < 1.06, (d, meas[d], pred[d], ratio)


# --- E17: density-cancellation identity -------------------------------------
#
# Task clause: ledger entry E17 -- the HL leading density 1/log^n t is not a
# rough stand-in for d/dt li_n_asympt(t); it agrees with it up to the *last*
# term of the asymptotic expansion.
#
# Analytic derivation (independent of this implementation):
#   F_n(x) = sum_{j=0}^{J} (n)_j * x / log^(n+j)(x),  (n)_j = rising factorial
#   d/dx [ (n)_j x / log^(n+j) x ] = (n)_j / log^(n+j) x
#                                          - (n)_j (n+j) x / log^(n+j+1) x
#   and (n)_j (n+j) = (n)_{j+1}, so the terms telescope:
#   F_n'(x) = 1/log^n x - (n)_{J+1} / log^(n+J+1) x.
#
# Expected values below come from that closed form (and from the fundamental
# theorem of calculus for li_n_exact), NOT from the implementation.
#
# Failure triage:
#   * identity mismatch  -> product defect in li_n_asympt_with_truncation
#   * residual mismatch  -> defect in density_cancellation_residual
#   * tolerance exceeded -> finite-difference step too large for the scale
#                            (revisit the step, not the identity)


def _rising(n, j):
    """(n)_j = n (n+1) ... (n+j-1)  (analytic reference implementation)."""
    r = 1.0
    for k in range(j):
        r *= (n + k)
    return r


@pytest.mark.parametrize("n", [2, 4, 6])
@pytest.mark.parametrize("x", [1e4, 1e5, 1e6, 1e7])
def test_density_cancellation_identity(n, x):
    """Central difference of F_n equals 1/log^n x minus the last term.

    Scope: proves the identity at the sampled (n, x) grid, i.e. that the
    density of the asymptotic expansion is the HL density up to the final
    expansion term.  It does NOT say the expansion converges (it diverges
    beyond the optimal truncation).
    """
    h = 1e-6 * x
    fd = (li_n_asympt(x + h, n) - li_n_asympt(x - h, n)) / (2.0 * h)
    lead = 1.0 / np.log(x) ** n
    j_used = li_n_asympt_with_truncation(x, n)[1]
    expected = lead - _rising(n, j_used + 1) / np.log(x) ** (n + j_used + 1)
    rel = abs(fd - expected) / abs(expected)
    assert rel < 1e-6, (n, x, fd, expected, rel)


@pytest.mark.parametrize("n", [2, 4, 6])
@pytest.mark.parametrize("x", [1e4, 1e6])
def test_exact_integral_has_exact_hl_density(n, x):
    """``d/dt li_n_exact(t) = 1/log^n t`` exactly (fundamental theorem).

    The counting-function contamination K_n is therefore invisible to any
    density weight -- this is the reason ledger E11's original premise
    ("the density weight is polluted by K_n") does not hold.
    """
    h = 1e-4 * x
    fd = (li_n_exact(x + h, n) - li_n_exact(x - h, n)) / (2.0 * h)
    lead = 1.0 / np.log(x) ** n
    rel = abs(fd - lead) / lead
    assert rel < 1e-6, (n, x, fd, lead, rel)


@pytest.mark.parametrize("n", [2, 4, 6, 8])
@pytest.mark.parametrize("x", [1e4, 1e6, 1e9])
def test_density_cancellation_residual_matches_closed_form(n, x):
    """``density_cancellation_residual`` must equal the closed-form residual.

    The residual is relative: ``|F_n'(x) - 1/log^n x| / (1/log^n x)``, which
    equals ``(n)_{J+1} / log^(J+1) x`` by the identity above.
    """
    out = density_cancellation_residual(n, x)
    j_used = out["J"]
    expected = _rising(n, j_used + 1) / np.log(x) ** (j_used + 1)
    rel = abs(out["rel_residual"] - expected) / expected
    assert rel < 1e-10, (n, x, out, expected, rel)
    assert out["correction"] > 0.0, (n, x, out)


def test_contamination_is_counting_layer_only():
    """K_n is large at the counting layer but absent from the density.

    At n=8 the counting gap is ~4.2 (it dwarfs the predicted count for
    small x) while the *density* of the exact integral still equals
    1/log^8 t to within the finite-difference tolerance of the test above.
    This is the concrete evidence that E11's premise was wrong.
    """
    gap = li_n_contamination(1e5, 8)
    assert gap > 1.0, gap
    h = 1e-4 * 1e5
    fd = (li_n_exact(1e5 + h, 8) - li_n_exact(1e5 - h, 8)) / (2.0 * h)
    lead = 1.0 / np.log(1e5) ** 8
    assert abs(fd - lead) / lead < 1e-6, (fd, lead)
