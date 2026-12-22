"""Tests for the sieve-leftover layer (``twinsieve.leftover``), production line G.

What is being checked
---------------------
The module measures how much of a sifted set a sieve *cannot* certify:
the survivors of ``gcd(n*(n+gap), P(z)) = 1`` are split by the number of
prime factors (``Omega``) of their two members, and the fraction that the
sieve cannot recognise as a prime pair is the *leak*.

Expected values in this file come from three independent sources, never
from the module's own output:

1. **Pure mathematics (facts F1/F2)** -- no code involved:

   * (F1) If ``z >= isqrt(x+2)`` then every z-rough ``m <= x+2`` is prime
     (a composite ``m <= x+2`` has a prime factor ``<= sqrt(m) <= sqrt(x+2)
     <= z``).  Hence ``M[1][1] == |S|`` and ``leak == 0``.
   * (F2) A z-rough ``m <= x+2`` satisfies
     ``Omega(m) <= floor(log(x+2)/log z)``.

2. **An independent counting path** -- ``twinsieve.sextuplet.count_shape_direct``
   (a direct sieve count, unrelated to the survivor-set machinery).
   A twin pair ``(p, p+2)`` survives the z-sieve exactly when ``p > z``,
   so

       M[1][1](x, z) == count_shape_direct(x, (0, 2))
                      - count_shape_direct(z, (0, 2)).

3. **A brute-force re-implementation** (plain Python trial division) of
   both the survivor set and the Omega-class matrix, for small ``x``.

Failure triage
--------------
* F1/F2 failure .......... the class-matrix bookkeeping is wrong
  (product defect); re-check the Omega attribution, not the fact.
* disagreement with ``count_shape_direct`` ... the survivor set is wrong
  (product defect in the sieving / mod-6 restriction).
* disagreement with the brute force ....... same as above, but localise
  with a smaller ``x`` (the brute force is the slow but certain oracle).
* tolerance failure on leak / excess / Brun ratio ... re-examine the
  *definition* being used before changing any expected value; these are
  measured regularities, not theorems, and the reference run is
  ``results/leftover_profile.json`` (x = 10**7).
"""
from __future__ import annotations

import json
import math
import os

import pytest

from twinsieve.leftover import (brun_main_term, count_rough_integers,
                                factor_class_matrix, leftover_profile,
                                omega_values, z_rough_survivors)
from twinsieve.sextuplet import count_shape_direct

RESULTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                        "results", "leftover_profile.json")


# --- independent brute force -------------------------------------------------

def _small_primes(n):
    out = []
    for p in range(2, n + 1):
        if all(p % q for q in out):
            out.append(p)
    return out


def _brute_survivors(x, z, gap=2):
    """Survivor set by direct trial division (independent of the module)."""
    ps = _small_primes(z)
    out = []
    for n in range(1, x + 1):
        if all(n % p and (n + gap) % p for p in ps):
            out.append(n)
    return out


def _brute_omega(m):
    """Omega(m) by direct trial division (independent of the module)."""
    if m < 2:
        return 0
    k = 0
    d = 2
    while d * d <= m:
        while m % d == 0:
            m //= d
            k += 1
        d += 1
    if m > 1:
        k += 1
    return k


def _brute_class_matrix(x, z, gap=2):
    mat = {}
    for n in _brute_survivors(x, z, gap):
        key = (_brute_omega(n), _brute_omega(n + gap))
        mat[key] = mat.get(key, 0) + 1
    kmax = max((max(a, b) for a, b in mat), default=0) + 1
    out = [[0] * kmax for _ in range(kmax)]
    for (a, b), c in mat.items():
        out[a][b] = c
    return out


# --- fact F1: threshold ------------------------------------------------------

@pytest.mark.parametrize("x", [10 ** 4, 10 ** 5, 10 ** 6])
def test_f1_leak_is_zero_at_threshold(x):
    """F1: for z >= isqrt(x+2) every survivor is prime, so leak == 0.

    Expected value: the mathematical fact F1 (see module docstring), not a
    recorded number.  Covers 'absent leak' explicitly -- the leak must be
    exactly 0.0, not merely small.
    """
    z = int(math.isqrt(x + 2))
    prof = factor_class_matrix(x, z)
    assert prof["z"] == z
    assert prof["leak"] == 0.0
    assert prof["m11"] == prof["survivors"]
    assert prof["p11"] == 1.0


@pytest.mark.parametrize("x", [10 ** 4, 10 ** 5])
def test_f1_above_threshold_still_zero(x):
    """F1 holds for every z above the threshold, not only at it."""
    z = int(math.isqrt(x + 2))
    for z2 in (z + 1, z * 2, z * 3):
        prof = factor_class_matrix(x, z2)
        assert prof["leak"] == 0.0, (x, z2)
        assert prof["m11"] == prof["survivors"], (x, z2)


@pytest.mark.parametrize("x", [10 ** 4, 10 ** 5, 10 ** 6])
def test_f1_m11_equals_independent_twin_count(x):
    """Cross-check M[1][1] against the independent direct sieve count.

    A twin pair (p, p+2) survives the z-sieve iff p > z, so the expected
    count is count_shape_direct(x, (0,2)) - count_shape_direct(z, (0,2)).
    """
    z = int(math.isqrt(x + 2))
    prof = factor_class_matrix(x, z)
    expected = count_shape_direct(x, (0, 2)) - count_shape_direct(z, (0, 2))
    assert prof["m11"] == expected
    assert prof["survivors"] == expected  # leak == 0 => nothing else survives


# --- fact F2: Omega bound ----------------------------------------------------

@pytest.mark.parametrize("x,z", [(10 ** 4, 100), (10 ** 5, 215), (10 ** 6, 1000),
                                 (10 ** 6, 31), (2 * 10 ** 5, 1000)])
def test_f2_omega_upper_bound(x, z):
    """F2: Omega(m) <= floor(log(x+2)/log z) for every z-rough m <= x+2.

    The expected bound is the closed form; the module's own ``omega_max``
    is only the observed value.
    """
    bound = int(math.floor(math.log(x + 2) / math.log(z)))
    prof = factor_class_matrix(x, z)
    assert prof["omega_max"] <= bound, (x, z, prof["omega_max"], bound)


def test_f2_bound_is_tight_enough_to_constrain():
    """The bound must actually bite for small z (otherwise F2 is vacuous).

    At z = 31 and x = 10**6 the bound is 4, and the observed maximum is
    strictly below the trivial Omega <= log2(x) but above 1 -- i.e. the
    z-rough condition removes small factors and the class matrix has
    non-trivial classes beyond [1][1].
    """
    prof = factor_class_matrix(10 ** 6, 31)
    assert prof["omega_max"] >= 2
    assert prof["omega_max"] <= 4


# --- brute force cross-check -------------------------------------------------

@pytest.mark.parametrize("gap", [2, 4])
def test_survivor_set_matches_brute_force(gap):
    """The vectorised survivor set equals the brute-force one (small x)."""
    x, z = 2000, 40
    got = z_rough_survivors(x, z, gap=gap)
    assert list(got) == _brute_survivors(x, z, gap)


@pytest.mark.parametrize("gap", [2, 4])
def test_class_matrix_matches_brute_force(gap):
    """The Omega-class matrix equals the brute-force one (small x)."""
    x, z = 2000, 40
    prof = factor_class_matrix(x, z, gap=gap)
    assert prof["class_matrix"] == _brute_class_matrix(x, z, gap)


def test_class_matrix_rows_sum_to_survivors():
    """Internal consistency: the matrix partitions the survivor set."""
    for x, z in ((10 ** 5, 100), (10 ** 5, 1000)):
        prof = factor_class_matrix(x, z)
        total = sum(sum(row) for row in prof["class_matrix"])
        assert total == prof["survivors"]
        assert prof["m11"] == prof["class_matrix"][1][1]


def test_omega_values_agree_with_brute_force():
    """omega_values (vectorised trial division) matches the brute force."""
    vals = list(range(2, 500))
    ps = _small_primes(23)
    got = list(omega_values(vals, ps))
    assert got == [_brute_omega(v) for v in vals]


# --- regularity G-1: leak decreases with z -----------------------------------

def test_leak_is_monotone_in_theta():
    """G-leak regularity (measured, x = 10**6): leak decreases with z.

    This is an *observed* regularity of the reference run, not a theorem;
    the reference numbers live in results/leftover_profile.json (x = 10**7).
    Scope: gap 2, theta grid 0.2 .. 0.5.
    """
    rows = leftover_profile(10 ** 6, [0.2, 0.25, 0.3, 1 / 3, 0.4, 0.45, 0.5])
    leaks = [r["leak"] for r in rows]
    assert all(leaks[i + 1] <= leaks[i] + 1e-12
               for i in range(len(leaks) - 1)), leaks
    assert leaks[-1] == 0.0  # F1 threshold
    assert leaks[0] > 0.5    # a small z leaves the majority uncertified


def test_leak_depends_only_weakly_on_the_gap():
    """G line, negative control: gap 4 (cousin) behaves like gap 2 (twin).

    The two gaps have the same singular series, so the leak curve must
    agree; a large gap-dependent difference would mean the measurement
    is twin-specific (i.e. an artefact), not a property of the sieve.
    """
    thetas = [0.2, 0.25, 0.3, 1 / 3, 0.4, 0.45, 0.5]
    r2 = leftover_profile(10 ** 6, thetas, gap=2)
    r4 = leftover_profile(10 ** 6, thetas, gap=4)
    for a, b in zip(r2, r4):
        assert abs(a["leak"] - b["leak"]) < 0.01, (a["z"], a["leak"], b["leak"])


def test_excess_correlation_is_small():
    """G-const regularity: within the survivor set the twin correlation
    is indistinguishable from zero (|excess| < 0.01).

    The 2*C2 excess of the twin-prime constant is a *small-prime* effect
    and is absorbed by conditioning on z-roughness; what is left after
    conditioning is what this test measures.  Measured regularity, not a
    theorem; reference values in results/leftover_profile.json.
    """
    for gap in (2, 4):
        for r in leftover_profile(10 ** 6, [0.2, 0.3, 1 / 3, 0.4, 0.45],
                                  gap=gap):
            assert abs(r["excess_correlation"]) < 0.01, (gap, r["z"],
                                                        r["excess_correlation"])


def test_brun_product_is_near_exact_for_small_theta():
    """G-brun regularity: for theta <= 1/3 the naive sieve product is
    accurate to about 1% (the basic lemma's error term only shows up
    near the threshold).

    Expected range from the reference run (x = 10**6 and 10**7): 0.999 ..
    1.012.  Measured regularity, not a theorem.
    """
    for r in leftover_profile(10 ** 6, [0.2, 0.25, 0.3, 1 / 3]):
        assert 0.99 <= r["brun_ratio_finite"] <= 1.02, (r["z"],
                                                        r["brun_ratio_finite"])


def test_brun_main_term_normalisation():
    """The finite Brun main term uses the correct local factors.

    q = 2 removes 1 residue class, q = 3 removes 2 (both n and n+gap are
    non-zero mod 3 for the single admissible class), q >= 5 removes 2.
    The product therefore starts at (1-1/2)*(1-2/3) = 1/3 before the
    q >= 5 factors -- and the "one surviving residue class mod 6" is
    accounted for by the factor 1/6 in the formula.  Checked here by
    recomputing the product from the prime list, independently of the
    module's internal loop.
    """
    x, z = 10 ** 5, 100
    ps = _small_primes(z)
    prod = 1.0
    for q in ps:
        if q < 5:
            continue
        prod *= 1.0 - 2.0 / q
    expected = x * prod / 6.0
    got = brun_main_term(x, z)["finite"]
    assert got == pytest.approx(expected, rel=1e-12)


def test_count_rough_integers_matches_brute_force():
    """Single-number benchmark count: z-rough integers <= x."""
    x, z = 5000, 30
    ps = _small_primes(z)
    expected = sum(1 for m in range(1, x + 1) if all(m % p for p in ps))
    assert count_rough_integers(x, z) == expected


# --- the stored artefact -----------------------------------------------------

@pytest.mark.skipif(not os.path.exists(RESULTS),
                    reason="results/leftover_profile.json not present")
def test_stored_artifact_is_internally_consistent():
    """The committed x = 10**7 run satisfies its own recorded verdict.

    Checks the stored artefact (not a re-computation, which would take a
    minute) so that the published numbers cannot silently drift away from
    the recorded claims.
    """
    with open(RESULTS, encoding="utf-8") as fh:
        data = json.load(fh)
    v = data["verdict"]
    assert v["leak_monotone_decreasing"] is True
    assert v["leak_zero_at_threshold"] is True
    assert v["max_abs_excess_correlation"] < 0.01
    for gap, rows in data["rows_by_gap"].items():
        for r in rows:
            assert sum(sum(row) for row in r["class_matrix"]) == r["survivors"]
            assert r["m11"] == r["class_matrix"][1][1]
        leaks = [r["leak"] for r in sorted(rows, key=lambda r: r["theta"])]
        assert all(leaks[i + 1] <= leaks[i] + 1e-12
                   for i in range(len(leaks) - 1)), gap
