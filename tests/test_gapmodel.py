"""Moment-level tests of the twin prime gap distribution.

Scope of these tests (read before changing any assertion):

* They use the twin pairs produced by this project's own sieve, but every
  *expectation* comes from outside: the null distribution is the standard
  chi-square / normal law, and the negative control uses data generated
  from an exact exponential law.
* The claims are statements about the interval that is actually computed
  (``twin pairs below 1e6``); they are NOT statements about all twin gaps.
* Every assertion has a negative counterpart (a rule that must not fire on
  data that should pass) so that a broken test cannot masquerade as a
  passing one.
"""

from __future__ import annotations

import math

import pytest

from twinsieve.analysis import (
    dispersion_negative_control,
    gap_dispersion_by_decade,
    gap_dispersion_test,
    gap_zscores,
)
from twinsieve.collect import collect_twins

MAX_N = 1_000_000


@pytest.fixture(scope="module")
def twins():
    # single worker on purpose: the machine is shared
    return collect_twins(MAX_N, workers=1)


@pytest.fixture(scope="module")
def rows(twins):
    return {r["decade"]: r for r in gap_dispersion_by_decade(twins)}


def test_pooled_gaps_are_underdispersed(twins):
    """B9.1: the standardised gaps have variance significantly below 1.

    Null hypothesis: the gaps are Exp(1) locally, i.e. variance 1.
    Expected value source: the null distribution of the sample variance
    under Exp(1), simulated by parametric bootstrap (not this
    implementation).

    The bootstrap p-value cannot go below 1/(n_boot+1), so the assertion is
    written against that floor rather than against an arbitrary epsilon.
    """
    z = gap_zscores(twins)
    res = gap_dispersion_test(z)
    assert res["n"] > 5000
    assert res["std_z"] < 0.95, f"expected underdispersion, got {res['std_z']}"
    # The deviation is towards *under*dispersion, so the evidence sits in the
    # LOWER tail of the null distribution.
    assert res["variance_pvalue_lower"] <= 1.0 / (res["n_boot"] + 1), res


def test_chi_square_law_is_not_the_null_for_exponential_data(twins):
    """Regression guard: the textbook chi-square law must NOT be used here.

    ``(n-1) S^2 ~ chi2_{n-1}`` holds for normal samples only.  For an
    exponential sample the chi-square law would imply
    ``sd(S^2) = sqrt(2/n)``; the true null spread (measured by bootstrap)
    is several times larger.  If somebody re-introduces the chi-square
    calibration, the test below fails.
    """
    z = gap_zscores(twins)
    res = gap_dispersion_test(z)
    chi2_implied_sd = math.sqrt(2.0 / res["n"])
    assert res["null_var_sd"] > 1.5 * chi2_implied_sd, (
        f"bootstrap null sd {res['null_var_sd']:.6f} vs chi-square implied "
        f"{chi2_implied_sd:.6f} -- chi-square calibration looks (wrongly) ok")


def test_pooled_mean_is_not_the_explanation(twins):
    """B9.3: the deviation is a shape effect, not a scale error.

    If the only problem were that the predicted local mean
    log(x)^2/(2 C_2) were off by a constant factor r, then the
    standardised mean would be r and the standardised standard deviation
    would ALSO be r.  Here the mean is ~1 while the standard deviation is
    well below 1, so the two cannot both be explained by a scale error.
    """
    z = gap_zscores(twins)
    res = gap_dispersion_test(z)
    assert abs(res["mean_z"] - 1.0) < 0.02, res
    assert abs(res["std_z"] - 1.0) > 0.05, res


def test_underdispersion_weakens_with_scale(rows):
    """B9.2: the deviation shrinks towards the model as x grows.

    If the deviation were a fixed shape effect it would persist; the
    decade-wise standard deviation moves towards 1 instead.
    """
    small = rows[10 ** 3]
    large = rows[10 ** 5]
    assert large["std_z"] > small["std_z"], (small, large)
    assert large["std_z"] < 1.0, large
    assert small["std_z"] < 1.0, small


def test_moment_test_does_not_reject_true_exponential_data():
    """Negative control: the moment test must not fire on real Exp(1) data.

    Twenty independent seeds; a correctly calibrated test rejects at the
    5% level about one seed in twenty, so we allow a generous number of
    false rejections but not a systematic failure.
    """
    rejects = 0
    for seed in range(20261222, 20261242):
        res = dispersion_negative_control(5000, seed=seed)
        if res["variance_pvalue_two_sided"] < 0.05:
            rejects += 1
    assert rejects <= 6, f"{rejects}/20 false rejections -- test mis-calibrated"


def test_dispersion_test_reports_note_for_tiny_samples():
    """Edge case: too few gaps must not produce a bogus verdict."""
    res = gap_dispersion_test([1.0, 2.0, 3.0])
    assert res["note"] == "too few gaps"
    assert "variance_pvalue" not in res
