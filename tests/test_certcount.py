# -*- coding: utf-8 -*-
"""Permanent tests for production line H (certified counting).

Oracle policy (no expectation is derived from the implementation under test):

  * OEIS A007508 -- published counts of twin-prime pairs below 10^k -- is the
    oracle for the decade totals and for P2(z) = A(z);
  * :mod:`twinsieve.verify` provides trial-division brute force
    (:func:`brute_twin_pairs`, :func:`is_prime_trial`) as an oracle for the
    certified counts and the survivor counts on small x;
  * the twin prime constant C2 is checked against its OEIS A005597 value;
  * the artifact ``results/certcount.json`` is checked for *internal*
    consistency and for the qualitative laws measured in docs/REPORT.md 2.8.

Each expectation below states what it checks, why the value is the expected
one, and what a pass does / does not prove.
"""
import json
import math
import os

import pytest

from twinsieve.certcount import (C2, certified_curve, certified_twin_count,
                                 survivor_count, twin_pairs_start_leq,
                                 twin_pairs_upto)
from twinsieve.hlcount import primality_sieve
from twinsieve.verify import brute_twin_pairs, is_prime_trial

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARTIFACT = os.path.join(REPO, "results", "certcount.json")

# OEIS A007508: number of twin prime pairs (p, p+2) below 10^k.
A007508 = {
    3: 35,
    4: 205,
    5: 1224,
    6: 8169,
    7: 58980,
}


# --------------------------------------------------------------------------
# constants
# --------------------------------------------------------------------------
def test_c2_matches_oeis_a005597():
    """C2 = 0.6601618158... is the published twin prime constant (A005597).

    The comparison is exact (bit-for-bit on the parsed float) so that a
    corrupted constant is caught, not just a grossly wrong one.
    """
    assert C2 == 0.66016181584686957392781211001455577843262336


# --------------------------------------------------------------------------
# totals and P2 against the published decade counts
# --------------------------------------------------------------------------
@pytest.mark.parametrize("k,expected", sorted(A007508.items()))
def test_total_twin_pairs_matches_oeis(k, expected):
    """A(10^k) must equal the published count of twin pairs below 10^k."""
    assert twin_pairs_upto(10 ** k) == expected


@pytest.mark.parametrize("k,expected", sorted(A007508.items()))
def test_p2_at_decade_matches_oeis(k, expected):
    """P2(10^k) counts twin pairs whose *start* is <= 10^k; that is the same
    set as A(10^k) (a start <= 10^k has its partner <= 10^k + 2), so the
    published decade count is the oracle."""
    assert twin_pairs_start_leq(10 ** k) == expected


# --------------------------------------------------------------------------
# the identity M11(z) = A(x) - P2(z), and its brute-force cross-check
# --------------------------------------------------------------------------
def test_identity_holds_for_a_z_grid():
    """(H1) certified count = total - small-start twins, on a z grid."""
    x = 100000
    total = twin_pairs_upto(x)
    for z in (5, 7, 11, 25, 50, 100, 200, 316):
        m11 = certified_twin_count(x, z)
        assert m11 == total - twin_pairs_start_leq(z)


def test_certified_count_matches_brute_force():
    """Cross-check the numpy implementation against trial-division brute force.

    Brute force: for every n <= x, the pair (n, n+2) is counted iff both are
    prime (trial division) and n > z (the sieve condition for a prime pair).
    """
    x = 30000
    for z in (5, 13, 25, 60, 150):
        expected = 0
        for n in range(3, x + 1, 2):
            if n <= z:
                continue
            if is_prime_trial(n) and is_prime_trial(n + 2):
                expected += 1
        assert certified_twin_count(x, z) == expected


def test_survivor_count_matches_brute_force():
    """Cross-check |S(z,x)| against a direct gcd computation.

    The oracle builds the primorial of the primes <= z explicitly (trial
    division), then counts the n whose product n(n+2) is coprime to it.
    """
    x = 20000
    for z in (5, 7, 11, 25, 47):
        primorial = 1
        for p in range(2, z + 1):
            if is_prime_trial(p):
                primorial *= p
        expected = sum(1 for n in range(1, x + 1)
                       if math.gcd(n * (n + 2), primorial) == 1)
        assert survivor_count(x, z) == expected


def test_certified_count_never_exceeds_survivor_count():
    """Sanity: a certified pair is a survivor."""
    x = 50000
    for z in (5, 11, 25, 60, 150, 223):
        assert certified_twin_count(x, z) <= survivor_count(x, z)


def test_certified_count_is_non_increasing_in_z():
    """Deeper sieving removes more twin pairs (those with small starts), so the
    certified count can only go down -- this is the 'error' side of (H1)."""
    x = 100000
    counts = [certified_twin_count(x, z) for z in (5, 11, 25, 60, 150, 300)]
    assert counts == sorted(counts, reverse=True)


def test_survivor_count_is_non_increasing_in_z():
    """More sieving => fewer survivors (z = 25 adds no new prime vs z = 23)."""
    x = 50000
    counts = [survivor_count(x, z) for z in (5, 11, 23, 25, 50, 100)]
    assert counts == sorted(counts, reverse=True)


def test_certified_fraction_reaches_one_at_sqrt_x():
    """(F1) at z = isqrt(x+2) every survivor is prime, so the certified
    fraction is exactly 1 -- this is the same law the G line calls leak = 0."""
    x = 100000
    z = math.isqrt(x + 2)
    assert certified_twin_count(x, z) == survivor_count(x, z)


# --------------------------------------------------------------------------
# artifact-level checks
# --------------------------------------------------------------------------
@pytest.fixture(scope="module")
def artifact():
    with open(ARTIFACT, "r", encoding="utf-8") as fh:
        return json.load(fh)


def test_artifact_is_present_and_has_expected_shape(artifact):
    assert artifact["x"] == 10000000
    assert artifact["truth_total_twin_pairs"] == 58980
    assert len(artifact["certified_curve"]) >= 10
    assert len(artifact["p2_asymptotic"]) >= 5


def test_artifact_identity_holds_on_every_row(artifact):
    """Every row of the measured curve satisfies M11 = A - P2 exactly."""
    for row in artifact["certified_curve"]:
        assert row["identity_holds"] is True
        assert row["certified"] == row["truth_total"] - row["small_start_twins_p2"]


def test_artifact_certified_fraction_is_monotone(artifact):
    """The certified fraction of survivors rises with z (deeper sieve => the
    survivors are more likely to be prime pairs)."""
    fr = [r["certified_fraction_of_survivors"] for r in artifact["certified_curve"]]
    assert fr == sorted(fr)
    assert fr[-1] == 1.0


def test_artifact_survivor_constant_law(artifact):
    """(H3) |S(z,x)| ~ c * x / log^2 z with c ~ 0.39.

    The expectation is the *measured* window: on x = 10^7 the effective
    constant c_eff = |S| * log^2 z / x lies in [0.36, 0.41] for z >= 25 and
    drops to ~0.26 at z = 5 (outside the asymptotic range).  The test guards
    the measured law against drift, it is not a theoretical claim.
    """
    rows = artifact["certified_curve"]
    checked = 0
    for row in rows:
        z = row["z"]
        if z < 25:
            continue
        assert 0.36 <= row["survivor_c_eff"] <= 0.41, (z, row["survivor_c_eff"])
        checked += 1
    assert checked >= 8
    z5 = [r for r in rows if r["z"] == 5][0]
    assert z5["survivor_c_eff"] < 0.30


def test_artifact_survivor_constant_matches_the_law(artifact):
    """The same law written with the fitted constant: |S| ~ 0.39 x / log^2 z
    within 8% on z >= 25."""
    x = artifact["x"]
    c = artifact["constants"]["survivor_constant_c_fit"]
    checked = 0
    for row in artifact["certified_curve"]:
        z = row["z"]
        if z < 25:
            continue
        pred = c * x / (math.log(z) ** 2)
        assert abs(row["survivors"] / pred - 1.0) < 0.08, (z, row["survivors"], pred)
        checked += 1
    assert checked >= 8


def test_artifact_error_is_monotone_in_z(artifact):
    """(H2) the counting error grows (more negative) with z: it is exactly
    -P2(z), the number of twin pairs whose start is <= z."""
    errs = [r["error"] for r in artifact["certified_curve"]]
    assert errs == sorted(errs, reverse=True)
    assert all(e <= 0 for e in errs)
    assert errs[0] == -artifact["certified_curve"][0]["small_start_twins_p2"]


def test_artifact_p2_ratio_converges_to_hl(artifact):
    """(H7) P2(z) exceeds the HL local density 2*C2*z/log^2 z; the excess
    shrinks as z grows (1.29 at z=100 -> 1.16 at z=10^7 on the measured grid).

    Scope: the ladder is measured with one Eratosthenes sieve up to 10^7, so
    the statement covers z <= 10^7 only.
    """
    rows = artifact["p2_asymptotic"]
    by_z = {r["z"]: r for r in rows}
    assert by_z[100]["ratio"] > 1.2
    assert by_z[10000000]["ratio"] < by_z[100]["ratio"]
    assert 1.05 < by_z[10000000]["ratio"] < 1.30


def test_artifact_best_row_is_accurate(artifact):
    """The shallowest layers are the most accurate: |error| <= 4 out of
    58,980 (relative error < 1e-4) even though the sieve only certifies
    5.9% of its survivors at z = 5."""
    rows = artifact["certified_curve"]
    shallow = [r for r in rows if r["z"] <= 25]
    for r in shallow:
        assert abs(r["rel_error"]) < 1e-4
    z5 = [r for r in rows if r["z"] == 5][0]
    assert z5["certified_fraction_of_survivors"] < 0.1
    assert z5["certified"] >= 58978


def test_curve_rows_are_internally_consistent(artifact):
    """A fresh curve on a small x reproduces the identity (no stale artifact)."""
    rows = certified_curve(20000, [5, 25, 100, 141])
    assert len(rows) == 4
    for r in rows:
        assert r["identity_holds"]
        assert r["certified"] <= r["survivors"]
        assert r["error"] == r["certified"] - r["truth_total"]
