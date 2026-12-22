"""Tests for the statistical probes in :mod:`twinsieve.analysis`.

Expected values come from third parties (OEIS) or from independent
re-derivations, never from the implementation under test.
"""

from __future__ import annotations

import math

import numpy as np
from scipy.integrate import quad

from twinsieve.analysis import (
    BRUN_REFERENCE,
    C2_REFERENCE,
    brun_partial_sum,
    brun_tail_estimate,
    gap_mean,
    gap_zscores,
    gap_ks_by_decade,
    hl_prediction,
    hl_report,
    ks_negative_control,
    li2,
    twin_prime_constant,
)
from twinsieve.collect import collect_twins
from twinsieve.sieve import base_primes, count_twins

# Twin pairs below 100, listed by hand (independent of the implementation).
KNOWN_TWINS_BELOW_100 = [(3, 5), (5, 7), (11, 13), (17, 19), (29, 31),
                         (41, 43), (59, 61), (71, 73)]


def test_twin_prime_constant_matches_reference():
    c2 = twin_prime_constant(base_primes(1_000_000))
    # truncation error of the Euler product at z = 1e6 is ~1/(z log z)
    assert abs(c2 - C2_REFERENCE) < 1e-6


def test_li2_agrees_with_direct_quadrature():
    for x in (10.0, 100.0, 1000.0, 100_000.0):
        direct, _ = quad(lambda t: 1.0 / math.log(t) ** 2, 2.0, x,
                         epsabs=1e-13, epsrel=1e-13)
        assert abs(li2(x) - direct) < 1e-9 * max(1.0, direct)


def test_li2_large_value_agrees_with_quadrature():
    """The asymptotic branch must match direct quadrature at 1e6."""
    direct, _ = quad(lambda t: 1.0 / math.log(t) ** 2, 2.0, 1e6,
                     epsabs=1e-12, epsrel=1e-12, limit=500)
    assert abs(li2(1e6) - direct) < 1e-6 * direct


def test_hl_prediction_close_to_exact_count_at_1e6():
    """HL prediction at 1e6 vs the exact count 8169 (OEIS A007508)."""
    pred = hl_prediction(1_000_000)
    assert abs(pred - 8169.0) / 8169.0 < 0.02


def test_hl_report_shape_and_ratio_trend():
    counts = {10: (2, 4), 100: (8, 25), 1000: (35, 168),
              10_000: (205, 1229), 100_000: (1224, 9592),
              1_000_000: (8169, 78498)}
    rows = hl_report(counts)
    assert len(rows) == 6
    ratios = [r["ratio"] for r in rows]
    # the exact count approaches the HL prediction from below, and the
    # relative gap shrinks by more than two orders of magnitude over the
    # range 10 -> 1e6
    assert ratios[-1] > ratios[0]
    assert ratios[-1] - 1.0 < 0.02
    # poisson_z = (exact - predicted)/sqrt(predicted): it is *negative* at the
    # small decades (the exact count sits below the HL curve there) and the
    # sign must agree with the sign of (ratio - 1) in every row.
    for r in rows:
        assert r["poisson_z"] * (r["ratio"] - 1.0) > 0.0
    # the standardised deviation shrinks as x grows
    assert abs(rows[-1]["poisson_z"]) < abs(rows[0]["poisson_z"])


def test_brun_partial_sum_known_pairs():
    twins = np.array([p for p, _ in KNOWN_TWINS_BELOW_100], dtype=np.int64)
    expected = sum(1.0 / p + 1.0 / (p + 2) for p, _ in KNOWN_TWINS_BELOW_100)
    assert abs(brun_partial_sum(twins) - expected) < 1e-12
    assert expected < BRUN_REFERENCE


def test_collect_twins_matches_sieve_counts():
    stats = count_twins(100_000, block_ints=20_000, workers=1, verbose=False)
    twins = collect_twins(100_000, block_ints=20_000, workers=1)
    assert twins.size == stats.twin_count
    assert twins[0] == 3 and twins[-1] + 2 <= 100_000
    # the pair list must match the sieve's own power-of-ten count
    assert int((twins + 2 <= 100_000).sum()) == stats.counts_at[100_000][0]


def test_gap_mean_matches_density_formula():
    x = 1e6
    expected = math.log(x) ** 2 / (2 * C2_REFERENCE)
    assert abs(gap_mean(x) - expected) < 1e-9


def test_gap_zscores_shape():
    twins = np.array([3, 5, 11, 17, 29, 41], dtype=np.int64)
    z = gap_zscores(twins)
    assert z.size == twins.size - 1
    assert np.all(z > 0)
    # raw gaps are 2, 6, 6, 12, 12; at these tiny scales the predicted mean
    # gap grows like log(x)^2/(2 C_2), so the standardised gaps stay O(1)
    raw = np.diff(twins)
    assert np.allclose(z * np.array([gap_mean((t0 + t1) / 2)
                                     for t0, t1 in zip(twins[:-1], twins[1:])]),
                       raw)


def test_brun_tail_estimate_sign_and_scale():
    tail = brun_tail_estimate(1e8)
    assert 0.1 < tail < 0.2
    assert brun_tail_estimate(1e12) < tail


def test_ks_negative_control_accepts_exactly_exponential_data():
    """The KS machinery itself must not reject true exponential data.

    Origin of the expectation: the control sample *is* exponential by
    construction, so under H0 the p-value is uniform on [0, 1]; a fixed seed
    makes this deterministic.  If this test fails, the KS rejection seen on
    the real twin gaps cannot be blamed on the test implementation.
    """
    ctrl = ks_negative_control(20000)
    assert ctrl["pvalue"] > 0.01
    assert ctrl["statistic"] < 0.02


def test_gap_ks_by_decade_partitions_the_gaps():
    """Every gap must land in exactly one decade bucket."""
    twins = collect_twins(100_000, block_ints=20_000, workers=1)
    rows = gap_ks_by_decade(twins)
    assert rows
    assert sum(r["n"] for r in rows) == twins.size - 1
    assert [r["decade"] for r in rows] == sorted(r["decade"] for r in rows)
    # every bucket is a power of ten
    for r in rows:
        assert r["decade"] == int(10 ** round(math.log10(r["decade"])))


def test_li2_matches_independent_change_of_variables():
    """li2() must match an *independent* evaluation path.

    The module computes ``int_2^x dt/log(t)^2`` by segmented quadrature.  An
    independent path is the substitution ``t = e^u`` (``dt = e^u du``,
    ``log t = u``), giving ``int_{log 2}^{log x} e^u/u^2 du`` -- a different
    integrand and a different quadrature, sharing no code.

    History: the module previously used an asymptotic difference formula.
    It was falsified by direct measurement (relative error -3.47e-6 at
    ``x = 10^12``; the anchor's absolute error does not cancel in the
    difference) and replaced by segmented quadrature.
    """
    from scipy.integrate import quad

    for x in (1e7, 1e8, 1e12):
        direct, _ = quad(lambda t: 1.0 / math.log(t) ** 2, 2.0, x,
                         epsabs=1e-9, epsrel=1e-12, limit=400)
        assert abs(li2(x) - direct) / direct < 1e-9, (x, li2(x), direct)


def test_li2_known_values():
    """Pinned regression anchors for li2.

    Obtained twice by independent methods (segmented quadrature and the
    ``t = e^u`` substitution), agreeing to ~1e-16 relative.  These replace
    the old asymptotic-branch values, which were wrong by up to 3.5e-6
    relative (``li2(1e7)`` was 44499.9686851385, not 44499.55684165368).
    """
    assert abs(li2(1e7) - 44499.55684165368) < 1e-6
    assert abs(li2(1e8) - 333530.1918836853) < 1e-6
    assert abs(li2(1e12) - 1416743457.3741064) < 1e-3


def test_gap_ks_by_decade_has_power_against_a_degenerate_shape():
    """Positive control: a gap distribution that is *not* exponential must be
    rejected.

    The synthetic gaps are all exactly equal to the predicted local mean, so
    the standardised gaps are all 1.0 -- the most non-exponential shape
    possible while keeping the mean right.
    """
    from twinsieve.analysis import gap_mean

    starts = []
    x = 1000.0
    while x < 1e5:
        starts.append(x)
        x += gap_mean(x)
    twins = np.array(starts, dtype=np.float64)
    rows = gap_ks_by_decade(twins)
    checked = [r for r in rows if not r.get("note")]
    assert checked
    for r in checked:
        assert r["pvalue"] < 0.001
    # and the mean is right, so this is a shape failure, not a scale failure
    assert abs(np.mean(gap_zscores(twins)) - 1.0) < 0.05
