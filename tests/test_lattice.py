"""Tests for the lattice structure of twin pairs and the lattice-aware null.

Expectation sources are *independent* of this implementation:

* the residue statements are pure arithmetic (a twin pair above 3 is
  ``5 mod 6``), so the tests check the implementation against that
  derivation rather than against a stored output;
* the quadruplet counts are the OEIS A007530 b-file values
  (https://oeis.org/A007530/b007530.txt): 38 quadruplets with
  ``p + 8 <= 10**5``, 166 with ``p + 8 <= 10**6``;
* the lattice null's own moments are analytic: a geometric variable with
  mean ``m`` has variance ``m (m - 1)``, so the standardised gap variance
  must be ``(m - 1) / m`` in expectation.

Scope: the residue census is checked exhaustively up to 10**6; the
"all gaps are multiples of 6" statement is a theorem, not a sample, and
the test only confirms that no counterexample appears below the bound.
"""

from __future__ import annotations

import numpy as np
import pytest

from twinsieve import lattice
from twinsieve.collect import collect_twins

# OEIS A007530 b-file (prime quadruplets p, p+2, p+6, p+8)
OEIS_QUADRUPLETS_LE_1E5 = 38
OEIS_QUADRUPLETS_LE_1E6 = 166
OEIS_QUADRUPLET_FIRST = [5, 11, 101, 191, 821, 1481, 1871, 2081, 3251, 3461]


@pytest.fixture(scope="module")
def twins_1e6():
    return collect_twins(1_000_000, workers=1)


def test_twin_pair_residues_are_five_mod_six_above_three(twins_1e6):
    res = lattice.twin_pair_residues(twins_1e6)
    assert res["exception_count"] == 1
    assert res["exceptions"] == [3]
    assert res["residues"][5] == res["n"] - 1


def test_consecutive_twin_spacings_are_multiples_of_six(twins_1e6):
    res = lattice.gap_residues(twins_1e6)
    assert res["exception_count"] == 1
    exc = res["exceptions"][0]
    assert exc["from"] == 3 and exc["to"] == 5 and exc["gap"] == 2
    assert res["residues"][0] == res["n"] - 1
    assert res["min_gap"] == 2


def test_quadruplet_count_matches_oeis_a007530(twins_1e6):
    quads = lattice.quadruplet_starts(twins_1e6, max_n=1_000_000)
    assert len(quads) == OEIS_QUADRUPLETS_LE_1E6
    assert list(quads[:len(OEIS_QUADRUPLET_FIRST)]) == OEIS_QUADRUPLET_FIRST


def test_quadruplet_starts_are_eleven_mod_thirty_above_five(twins_1e6):
    quads = lattice.quadruplet_starts(twins_1e6, max_n=1_000_000)
    res = lattice.quadruplet_residues(quads)
    assert res["exception_count"] == 1
    assert res["exceptions"] == [5]
    assert res["residues"][11] == res["n"] - 1


def test_lattice_null_draws_live_on_the_six_lattice():
    mu = np.full(2000, 120.0)
    rng = np.random.default_rng(1)
    draws = lattice.lattice_gap_null(mu, rng)
    assert np.all(draws % 6 == 0)
    assert draws.min() >= 6


def test_lattice_null_mean_matches_the_requested_local_mean():
    mu = np.full(200_000, 120.0)
    rng = np.random.default_rng(2)
    draws = lattice.lattice_gap_null(mu, rng)
    # geometric mean is m = mu / 6 steps, so the gap mean is mu
    assert abs(draws.mean() - 120.0) / 120.0 < 0.02


def test_lattice_null_variance_follows_the_geometric_prediction():
    """Std of the standardised gap must be sqrt((m-1)/m), not 1."""
    mu = np.full(200_000, 120.0)          # m = 20 steps
    rng = np.random.default_rng(3)
    z = lattice.lattice_gap_null(mu, rng) / mu
    expected = np.sqrt((20.0 - 1.0) / 20.0)
    assert abs(z.std(ddof=1) - expected) < 0.01
    # and it must be *below* the continuous exponential value of 1
    assert z.std(ddof=1) < 1.0


def test_lattice_null_is_more_concentrated_than_the_continuous_null():
    mu = np.full(50_000, 196.0)          # the mean gap at x = 10**7
    rng = np.random.default_rng(4)
    z_lat = lattice.lattice_gap_null(mu, rng) / mu
    z_exp = rng.exponential(size=mu.size)
    assert z_lat.std(ddof=1) < z_exp.std(ddof=1)
    # ~0.98 vs ~1.00: the lattice effect is real but small
    assert 0.95 < z_lat.std(ddof=1) < 0.995
