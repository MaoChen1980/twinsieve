"""Tests for the dispersion / hard-core-null layer (``twinsieve.dispersion``),
production line M1.

What is being checked
---------------------
Line M1 asks whether the observed dispersion deficit of the twin-pair
gaps (the real gaps are *less* spread out than a memoryless renewal
process) can be explained by the **arithmetic structure** of the twin
lattice: the gaps live on the six-grid, only three of every five
six-slots can host a twin pair, and the "hard core" (gap 6, i.e. a
quadruplet) is over-represented relative to a memoryless renewal.

The module therefore (a) measures the arithmetic census of the gap
lattice, and (b) compares the real standardised gaps against a family
of nulls: ``exp1`` (memoryless), ``geometric6`` (memoryless on the
six-grid), ``eligible_lattice`` (renewal on the *eligible* slots only)
and ``hl_second_order`` (hard-core null with the quadruplet singular
series, mean-calibrated per observation).

Expected values in this file come from independent sources, never from
the module's own output:

1. **Pure mathematics (facts F1-F4)**

   * (F1) If ``p > 5`` and ``p, p+2`` are prime then
     ``p mod 30 in {11, 17, 29}``: ``p`` is odd, ``p == 5 (mod 6)``
     (else one of ``p, p+2`` is divisible by 3) and ``p mod 5`` is
     1, 2 or 4 (else one member is divisible by 5).
   * (F2) Two consecutive twin starts differ by a multiple of 6, because
     both are ``5 (mod 6)``.  The only exception in the whole list is
     the transition ``(3, 5) -> (5, 7)`` (gap 2), because 3 and 5 are
     the only twin pair that touches the prime 3.
   * (F3) A gap of exactly 6 between two *consecutive* twin pairs is a
     quadruplet ``{p, p+2, p+6, p+8}``: no even number lies strictly
     between ``p+2`` and ``p+6`` that could start another twin pair.
   * (F4) The hard-core null has minimal attainable mean gap 6 (its
     smallest support point is ``k = 1``), so a calibration target
     ``mu < 6`` is unattainable and must be reported as clipped.

2. **OEIS A007530** (quadruplet counts, independent publication):
   the number of quadruplets ``{p, p+2, p+6, p+8}`` with ``p+8 <= x``
   is 2 / 5 / 12 / 38 / 166 / 899 for ``x = 10^2 .. 10^7``.

3. **A brute-force re-implementation** (plain trial division,
   ``twinsieve.verify.is_prime_trial``) of the quadruplet count and of
   the twin-pair list.

4. **Two independent code paths inside the model itself**: the exact
   moments (:func:`hl_second_order_moments`, closed-form weighted
   sums) are cross-checked against inverse-CDF *sampling*
   (:func:`hl_second_order_null`, a different implementation that
   draws random deviates).  Agreement between them is evidence that the
   moment formula and the sampler describe the same distribution.

5. **The archived result file** ``results/dispersion.json`` -- the
   numbers quoted in ``docs/REPORT.md`` for line M1 must be present in
   the file that the documented command produces.

Failure triage
--------------
* F1/F2/F3 failure .......... the census bookkeeping is wrong (product
  defect) -- check the residue arithmetic, not the fact.
* OEIS / brute-force mismatch . the twin list or the gap arithmetic is
  wrong (product defect); localise with a smaller ``x``.
* calibration deviation ..... the Newton iteration on the rate ``r``
  (exact derivative ``dE/dr = -Var[gap]``) is not converging -- check
  the backtracking line search, not the target.
* moments vs sampling ........ the two model paths disagree -- one of
  them is wrong; they are independent, so this is a real defect.
* JSON assertions ............ the report and the archived result have
  drifted apart; re-run the documented command and update both.
"""
import json
import os

import numpy as np
import pytest

from twinsieve.collect import collect_twins
from twinsieve.dispersion import (
    ELIGIBLE_RESIDUES_MOD30,
    SPACING,
    gap_lattice_census,
    geometric_null,
    hl_calibrated_rates,
    hl_second_order_moments,
    hl_second_order_null,
    local_means,
)
from twinsieve.verify import is_prime_trial

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RESULT_JSON = os.path.join(ROOT, "results", "dispersion.json")

#: OEIS A007530 -- number of quadruplets {p, p+2, p+6, p+8} with p+8 <= x.
OEIS_A007530 = {100: 2, 1000: 5, 10_000: 12, 100_000: 38,
                 1_000_000: 166, 10_000_000: 899}


def _brute_quadruplets(x: int) -> int:
    """Independent quadruplet count by trial division (no sieve state)."""
    n = 0
    p = 3
    while p + 8 <= x:
        if (is_prime_trial(p) and is_prime_trial(p + 2)
                and is_prime_trial(p + 6) and is_prime_trial(p + 8)):
            n += 1
        p += 2
    return n


@pytest.fixture(scope="module")
def twins_1e6():
    return collect_twins(1_000_000, block_ints=20_000_000, workers=1)


@pytest.fixture(scope="module")
def census_1e6(twins_1e6):
    return gap_lattice_census(twins_1e6)


# ---------------------------------------------------------------- F1 / F2

def test_start_residues_follow_F1(census_1e6):
    """(F1) every twin start above 5 sits in {11, 17, 29} mod 30."""
    residues = census_1e6["start_residues_mod30"]
    small = {r for r in residues if r not in (3, 5)}
    assert small <= set(ELIGIBLE_RESIDUES_MOD30), residues
    assert census_1e6["expected_start_residues_mod30"] == [11, 17, 29]


def test_gaps_are_multiples_of_six_with_one_exception(census_1e6):
    """(F2) all gaps are multiples of 6 except the transition (3,5)->(5,7)."""
    assert census_1e6["gap_exception_count"] == 1
    exc = census_1e6["gap_exceptions"][0]
    assert (exc["from"], exc["to"], exc["gap"]) == (3, 5, 2)
    # every remaining gap is divisible by 6
    assert census_1e6["gap_divisible_counts"]["6"] == census_1e6["n_gaps"] - 1
    assert census_1e6["gap_divisible_counts"]["2"] == census_1e6["n_gaps"]
    # the single off-law residue is the exception gap 2
    assert census_1e6["gap_residues_mod30_outside_law"] == {2: 1}


# ------------------------------------------------------------------ F3

def test_quadruplet_gaps_match_brute_force(census_1e6):
    """(F3) gap==6 between consecutive twins <=> quadruplet; brute-force check."""
    assert census_1e6["quadruplet_gaps"] == _brute_quadruplets(1_000_000)


def test_quadruplet_gaps_match_oeis_A007530():
    """OEIS A007530: 899 quadruplets up to 10^7 (and 166 up to 10^6)."""
    census = gap_lattice_census(
        collect_twins(10_000_000, block_ints=20_000_000, workers=1))
    assert census["quadruplet_gaps"] == OEIS_A007530[10_000_000]
    for x in (100, 1000, 10_000, 100_000):
        assert _brute_quadruplets(x) == OEIS_A007530[x]


# ------------------------------------------------------------------ F4

def test_calibration_reaches_the_requested_mean():
    """The calibrated hard-core null has mean exactly mu (relative dev < 1e-6)."""
    mu = np.array([6.0, 12.0, 30.0, 100.0, 300.0])
    cal = hl_calibrated_rates(mu, k_max=1000)
    assert cal["mean_ratio_max_dev"] < 1e-6
    assert cal["clipped_below_6"] == 0
    mom = hl_second_order_moments(mu, k_max=1000, logr=cal["logr"])
    assert np.allclose(mom["mean_z"], 1.0, rtol=1e-6)


def test_calibration_clips_unattainable_targets_below_six():
    """(F4) mu < 6 is unattainable for the hard-core null and is reported."""
    cal = hl_calibrated_rates(np.array([5.0]), k_max=1000)
    assert cal["clipped_below_6"] == 1
    mom = hl_second_order_moments(np.array([5.0]), k_max=1000, logr=cal["logr"])
    # the target was replaced by the limit 6 (the mean gap is 6, not 5)
    assert float(mom["mean_z"][0]) * 5.0 == pytest.approx(6.0, rel=1e-6)


# ------------------------------------------- two independent model paths

def test_moments_agree_with_sampling():
    """Closed-form moments and inverse-CDF sampling describe the same law."""
    mu = np.full(4000, 170.0)
    cal = hl_calibrated_rates(mu, k_max=1000)
    mom = hl_second_order_moments(mu, k_max=1000, logr=cal["logr"])
    rng = np.random.default_rng(20261223)
    draws = hl_second_order_null(mu, rng, k_max=1000, logr=cal["logr"])
    assert draws.shape == mu.shape
    # (i) the mean is the calibrated one
    assert float(draws.mean()) == pytest.approx(170.0, rel=0.05)
    # (ii) the variance matches the closed-form conditional variance
    assert float(draws.var(ddof=1)) == pytest.approx(float(mom["var_z"][0]) *
                                                        170.0 ** 2, rel=0.15)
    # (iii) the support is the six-grid
    assert np.all(draws % SPACING == 0)
    # (iv) the hard-core null is *less* dispersed than a memoryless renewal
    #      (the six-grid itself already compresses the variance)
    assert mom["pooled_std_z"] < 0.95


def test_hard_core_null_reproduces_the_observed_quadruplet_rate():
    """The hard-core null reproduces the observed rate of gap == 6 (i.e. of
    quadruplets), while a memoryless renewal over-predicts it.

    Independent reference: the observed rate is 899 / 58979 = 1.524 %
    (OEIS A007530 quadruplet count / measured number of gaps), the two
    nulls are simulated from the same local means.
    """
    t = collect_twins(10_000_000, block_ints=20_000_000, workers=1)
    mu = local_means(t)
    real_rate = float(np.mean(np.diff(t) == SPACING))
    assert real_rate == pytest.approx(899.0 / 58979.0, rel=1e-3)

    rng = np.random.default_rng(7)
    geo = geometric_null(mu, rng)
    cal = hl_calibrated_rates(mu, k_max=1000)
    hc = hl_second_order_null(mu, rng, k_max=1000, logr=cal["logr"])

    hc_rate = float(np.mean(hc == SPACING))
    geo_rate = float(np.mean(geo == SPACING))
    assert hc_rate == pytest.approx(real_rate, rel=0.25)
    assert geo_rate > 2.0 * real_rate


# ------------------------------------------------------------- JSON file

@pytest.fixture(scope="module")
def payload():
    if not os.path.exists(RESULT_JSON):
        pytest.skip("results/dispersion.json not generated yet")
    with open(RESULT_JSON, "r", encoding="utf-8") as fh:
        return json.load(fh)


def test_json_reports_the_calibrated_mean(payload):
    """The archived run used the calibrated null: its mean matches the data."""
    hc = payload["hard_core"]
    assert hc["calibration"]["mean_ratio_max_dev"] < 1e-6
    assert hc["mean_of_conditional_mean_z"] == pytest.approx(1.0, abs=0.02)
    assert hc["max_discarded_tail_mass"] < 1e-9


def test_json_keeps_the_uncalibrated_audit_trail(payload):
    """old -> new: the uncalibrated null had a 6 % mean bias, kept for audit."""
    unc = payload["hard_core"]["uncalibrated"]
    assert unc["mean_of_conditional_mean_z"] > 1.03
    assert unc["null_pooled_std_z"] > 1.0


def test_json_hard_core_trigger_fired(payload):
    """The pre-registered trigger (null std_z < 0.95) fired: the hard-core
    null explains part of the dispersion deficit."""
    hc = payload["hard_core"]
    assert hc["null_pooled_std_z"] < 0.95
    assert hc["std_z_ratio_real_over_null"] > 0.95
    assert hc["variance_ratio_real_over_null"] > 0.90


def test_json_negative_controls_behave_as_documented(payload):
    """exp1 null: no false rejects on true Exp(1) data; hard-core null: all."""
    nulls = payload["comparison"]["nulls"]
    assert nulls["exp1"]["exp_control_false_reject_rate"] == 0.0
    assert payload["hard_core"]["exp_control_false_reject_rate"] == 1.0


def test_json_gap_residue_law(payload):
    """The eligible-lattice null reproduces the observed residue law."""
    rc = payload["residue_check"]
    assert rc["simulated_residues_within_law"] is True
    # the only off-law residue is the single (3,5)->(5,7) transition
    assert rc["real_gap_residues_mod30"]["2"] == 1
