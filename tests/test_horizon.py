"""Tests for the sieve horizon and the last exceptions (production line G2).

What is being checked
---------------------
``run_horizon.scan_horizon`` scans the sifting levels just below the
"naive horizon" ``L(x) = largest prime p with p^2 <= x+2`` and reports,
for each level ``z``, the survivors the sieve still fails to certify as a
prime pair.

Expected values in this file come from three independent sources, never
from the runner's own output:

1. **Pure mathematics.**  If ``p`` is the smallest prime ``> L(x)`` then
   ``p > sqrt(x+2)`` (otherwise ``p^2 <= x+2`` and ``p`` would be a larger
   prime than ``L(x)``).  A composite ``m <= x+2`` has a prime factor
   ``<= sqrt(m) <= sqrt(x+2) < p``; that factor is ``<= L(x)`` because
   every prime ``< p`` is ``<= L(x)``.  Hence

       (H1) every composite m <= x+2 has a prime factor <= L(x),

   so at the level ``z = L(x)`` *no* z-rough composite exists at all and
   the leak must be exactly 0 with ``M[1][1] == |S|``.  This is the
   mechanism behind the observed "the blind spot dies before the naive
   horizon" behaviour, and it is checked here against an independent
   smallest-prime-factor sieve rather than against the runner.

2. **An independent brute force** (plain Python trial division) of the
   prime/composite status and the factor counts of the individual
   exception numbers reported by the runner.

3. **The reference run** ``results/leftover_horizon.json`` (produced by
   ``python run_horizon.py --out results/leftover_horizon.json``), used
   only for the values that are expensive to recompute (x = 10**7) and
   for cross-checking the cheap ones.

Failure triage
--------------
* H1 failure (a composite with all prime factors ``> L``) ... the naive
  horizon definition or the level scan is wrong; re-derive H1 before
  touching any expected value.
* leak(L) != 0 ........................ the survivor set or the class
  matrix is wrong (product defect), not the fact.
* exception shape failure ............. the pairing mechanism
  ("a composite only blinds the sieve if it can be paired with a z-rough
  neighbour") is implemented incorrectly.
* reference-artifact mismatch ........ the stored artefact is stale
  relative to the code; re-run the reference runner.
"""
from __future__ import annotations

import json
import math
import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from run_horizon import scan_horizon  # noqa: E402

RESULTS = os.path.join(ROOT, "results", "leftover_horizon.json")

SMALL_XS = [100000, 300000, 1000000]
ALL_XS = [100000, 300000, 1000000, 3000000, 10000000]


# --- independent helpers (no module code) -------------------------------------

def _primes_upto(n):
    """All primes <= n (sieve of Eratosthenes)."""
    n = int(n)
    if n < 2:
        return []
    flag = bytearray([1]) * (n + 1)
    flag[0:2] = b"\x00\x00"
    for p in range(2, int(math.isqrt(n)) + 1):
        if flag[p]:
            flag[p * p::p] = bytearray(len(flag[p * p::p]))
    return [i for i in range(n + 1) if flag[i]]


def _largest_prime_leq(n):
    ps = _primes_upto(n)
    return ps[-1] if ps else None


def _smallest_prime_factor_array(limit):
    """spf[m] = smallest prime factor of m, for 2 <= m <= limit."""
    limit = int(limit)
    spf = list(range(limit + 1))
    for p in range(2, int(math.isqrt(limit)) + 1):
        if spf[p] == p:
            for m in range(p * p, limit + 1, p):
                if spf[m] == m:
                    spf[m] = p
    return spf


def _trial_factors(n):
    """Prime factorisation of n by trial division (multiplicity kept)."""
    out = []
    m = int(n)
    d = 2
    while d * d <= m:
        while m % d == 0:
            out.append(d)
            m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        out.append(m)
    return out


def _is_prime_brute(n):
    n = int(n)
    return n >= 2 and len(_trial_factors(n)) == 1


# --- H1: the naive horizon leaves no rough composite behind -------------------

@pytest.mark.parametrize("x", SMALL_XS)
def test_h1_every_composite_below_x_plus_2_has_a_factor_at_most_L(x):
    """H1, checked with an independent smallest-prime-factor sieve."""
    isq = int(math.isqrt(x + 2))
    L = _largest_prime_leq(isq)
    assert L is not None and L <= isq
    spf = _smallest_prime_factor_array(x + 2)
    for m in range(4, x + 3):
        if spf[m] != m:                      # m is composite
            assert spf[m] <= L, (
                "composite %d has smallest prime factor %d > L=%d"
                % (m, spf[m], L))


# --- the runner's horizon agrees with the independent definition --------------

@pytest.mark.parametrize("x", SMALL_XS)
def test_runner_naive_horizon_matches_independent_definition(x):
    blk = scan_horizon(x, depth=20, gap=2)
    isq = int(math.isqrt(x + 2))
    assert blk["isqrt_x_plus_2"] == isq
    assert blk["L_naive_horizon"] == _largest_prime_leq(isq)


@pytest.mark.parametrize("x", SMALL_XS)
def test_leak_is_zero_exactly_at_the_naive_horizon(x):
    """H1 consequence: at z = L(x) every survivor is a certified pair."""
    blk = scan_horizon(x, depth=20, gap=2)
    L = blk["L_naive_horizon"]
    rows = {r["z"]: r for r in blk["rows"]}
    assert L in rows
    row = rows[L]
    assert row["leak"] == 0.0
    assert row["uncertified"] == 0
    assert row["m11"] == row["survivors"]


# --- the real horizon sits strictly below the naive one -----------------------

@pytest.mark.parametrize("x", SMALL_XS)
def test_real_horizon_is_strictly_below_the_naive_horizon(x):
    """The blind spot dies *before* L(x): z0 < L(x)."""
    blk = scan_horizon(x, depth=20, gap=2)
    L = blk["L_naive_horizon"]
    z0 = blk["z0_last_leaking_level"]
    assert z0 is not None, "no leaking level found in the scanned window"
    assert z0 < L
    rows = {r["z"]: r for r in blk["rows"]}
    # z0 is the largest scanned level with a nonzero leak
    assert rows[z0]["leak"] > 0.0
    assert all(rows[z]["leak"] == 0.0 for z in rows if z > z0)


# --- the shape of the last exceptions -----------------------------------------

@pytest.mark.parametrize("x", SMALL_XS)
def test_last_level_exception_shape(x):
    """Every uncertified survivor at z0 has one composite member which is a
    semiprime, and a partner which is prime (verified by trial division)."""
    blk = scan_horizon(x, depth=20, gap=2)
    last = blk["last_bad"]
    assert last is not None
    z = last["z"]
    assert last["m11"] == last["survivors"] - last["uncertified"]
    assert 1 <= last["uncertified"] <= 3
    assert last["exceptions"]
    for exc in last["exceptions"]:
        n = int(exc["n"])
        assert exc["composite_member"] in ("n", "n+2")
        comp = n if exc["composite_member"] == "n" else n + 2
        partner = n + 2 if exc["composite_member"] == "n" else n
        # composite member: exactly two prime factors (semiprime), both > z
        f_comp = _trial_factors(comp)
        assert len(f_comp) == 2, "composite member %d factors %r" % (comp, f_comp)
        assert all(f > z for f in f_comp)
        # partner: prime
        assert _is_prime_brute(partner)
        assert exc["partner_is_prime"] is True
        assert exc["composite_is_semiprime"] is True
        # the pair really is z-rough (both members escape every prime <= z)
        for p in _primes_upto(z):
            assert comp % p and partner % p


def test_known_exception_numbers_are_what_they_claim():
    """Concrete reference values (x = 10**5, z = 311), verified by trial
    division -- not by the runner's own factorisation."""
    assert _trial_factors(97969) == [313, 313]
    assert _is_prime_brute(97967)
    assert _trial_factors(99221) == [313, 317]
    assert _is_prime_brute(99223)


# --- reference artefact --------------------------------------------------------

def test_reference_artifact_is_present_and_self_consistent():
    with open(RESULTS, "r", encoding="utf-8") as fh:
        payload = json.load(fh)
    v = payload["verdict"]
    assert v["leak_zero_at_L_all"] is True
    assert v["z0_below_L_all"] is True
    assert v["all_exceptions_semiprime"] is True
    assert v["all_partners_prime"] is True
    assert v["max_last_level_uncertified"] <= 3
    # reference range of the leak at the last leaking level: 5.09e-05 (x=10^7)
    # .. 1.66e-03 (x=10^5)
    assert 0.0 < v["max_last_level_leak"] < 2e-3
    assert payload["gap"] == 2
    assert payload["xs"] == ALL_XS


def test_reference_artifact_rows_match_a_fresh_scan():
    """Cheap part of the reference run must reproduce bit-for-bit."""
    with open(RESULTS, "r", encoding="utf-8") as fh:
        payload = json.load(fh)
    ref = {b["x"]: b for b in payload["blocks"]}
    for x in SMALL_XS:
        blk = scan_horizon(x, depth=20, gap=2)
        r = ref[x]
        assert blk["L_naive_horizon"] == r["L_naive_horizon"]
        assert blk["z0_last_leaking_level"] == r["z0_last_leaking_level"]
        assert blk["last_bad"]["survivors"] == r["last_bad"]["survivors"]
        assert blk["last_bad"]["uncertified"] == r["last_bad"]["uncertified"]
        assert blk["last_bad"]["leak"] == pytest.approx(
            r["last_bad"]["leak"], rel=1e-12)


def test_reference_artifact_large_x_block():
    """x = 10**7 block of the reference run (too slow to recompute here).

    Reference values, from ``python run_horizon.py`` (single process):
    L(x) = 3137, z0 = 3136, |S| = 58900, leak = 5.093e-05, 3 exceptions.
    """
    with open(RESULTS, "r", encoding="utf-8") as fh:
        payload = json.load(fh)
    ref = {b["x"]: b for b in payload["blocks"]}[10000000]
    assert ref["L_naive_horizon"] == 3137
    assert ref["z0_last_leaking_level"] == 3136
    last = ref["last_bad"]
    assert last["survivors"] == 58900
    assert last["uncertified"] == 3
    assert last["leak"] == pytest.approx(5.093e-05, rel=1e-3)
    for exc in last["exceptions"]:
        assert exc["composite_is_semiprime"] is True
        assert exc["partner_is_prime"] is True
