# -*- coding: utf-8 -*-
"""Production line R -- the resolvability spectrum (meta-structure).

Oracles used here are independent of the implementation under test:

  * exact integer arithmetic in plain Python (survivor sets, divisibility
    counts, Omega by trial division) -- never the numpy paths of
    ``twinsieve.resolvability``;
  * exact combinatorial quantities (``math.comb(n, n//2) / 2**n``) for the
    random-parity null;
  * hand-computed constants for the acceptance criterion;
  * structural identities (the zero theorem, the cross-line coordinate
    map).

The one thing that is *shared* with the implementation is the survivor
set and the modulus list, because those are the shared primitives of the
project (``twinsieve.leftover`` / ``twinsieve.parity``); every numeric
count below is recomputed here from scratch.
"""
import math
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from twinsieve import resolvability  # noqa: E402
from twinsieve.leftover import z_rough_survivors  # noqa: E402
from twinsieve.sieve import base_primes  # noqa: E402


# ---------------------------------------------------------------------------
# independent helpers (plain Python, no numpy)
# ---------------------------------------------------------------------------

def _primes_upto(n):
    out = []
    for p in base_primes(int(n) + 2):
        p = int(p)
        if p > n:
            break
        out.append(p)
    return out


def _omega_plain(v):
    """Omega(v) by trial division -- counts prime factors with multiplicity."""
    v = int(v)
    if v < 2:
        return 0
    om = 0
    for p in _primes_upto(math.isqrt(v)):
        if p * p > v:
            break
        while v % p == 0:
            v //= p
            om += 1
    if v > 1:
        om += 1
    return om


def _survivors_plain(x, z, gap):
    """z-rough survivors computed independently of the numpy primitive.

    u is a survivor iff no prime <= z divides u*(u+gap).
    """
    primes = [p for p in _primes_upto(z)]
    out = []
    for u in range(1, int(x) + 1):
        m = u * (u + gap)
        if all(m % p for p in primes):
            out.append(u)
    return out


def _independent_grey_zone(x, z, gap):
    """Recount the three-way classification with plain Python.

    Returns (trivial, separating, flat, active, n_by_prime).

    For a prime p > z (hence p > gap for our grid, so no survivor can be
    hit twice) the survivors with p | u*(u+gap) are the multiples of p and
    the multiples of (p - gap).
    """
    surv = _survivors_plain(x, z, gap)
    sset = set(surv)
    om = {u: _omega_plain(u) for u in surv}
    trivial = separating = flat = 0
    n_by_prime = {}
    for p in _primes_upto(x):
        if p <= z:
            continue
        hits = []
        for v in range(p, x + 1, p):
            if v in sset:
                hits.append(v)
        for v in range(p - gap, x + 1 - gap, p):
            if v in sset and v not in hits:
                hits.append(v)
        n = len(hits)
        if n == 0:
            continue
        n_by_prime[p] = n
        if n == 1:
            trivial += 1
            continue
        even = sum(1 for u in hits if om[u] % 2 == 0)
        if even * 2 == n:
            flat += 1
        else:
            separating += 1
    return trivial, separating, flat, trivial + separating + flat, n_by_prime


def _exact_null(n_by_prime):
    """sum_p C(n_p, n_p/2) / 2^{n_p} in exact rational-free float arithmetic."""
    total = 0.0
    for n in n_by_prime.values():
        if n % 2 == 1 or n == 0:
            continue
        total += math.comb(n, n // 2) / (2 ** n)
    return total


# ---------------------------------------------------------------------------
# shared fixtures (module scope: the scans are the expensive part)
# ---------------------------------------------------------------------------

@pytest.fixture(scope="module")
def scan_gap2():
    return resolvability.grey_zone_scan(10 ** 6, 30, gap=2)


@pytest.fixture(scope="module")
def scan_gap4():
    return resolvability.grey_zone_scan(10 ** 6, 30, gap=4)


@pytest.fixture(scope="module")
def indep_gap2():
    return _independent_grey_zone(10 ** 6, 30, 2)


# ---------------------------------------------------------------------------
# 1. the primitive: resolvability of two measurement vectors
# ---------------------------------------------------------------------------

def test_identical_vectors_do_not_separate():
    r = resolvability.resolvability([0, 0], [0, 0])
    assert r["separates"] is False
    assert r["index"] == 0.0
    assert r["max_abs_diff"] == 0
    assert r["n_measurements"] == 2


def test_single_measurement_gives_maximal_index():
    r = resolvability.resolvability([3], [0])
    assert r["separates"] is True
    assert r["index"] == 1.0
    assert r["max_abs_diff"] == 3


def test_index_is_max_relative_gap_hand_computed():
    # diffs (3, 3), sums (5, 5) -> index 3/5 = 0.6
    r = resolvability.resolvability([4, 1], [1, 4])
    assert r["separates"] is True
    assert r["index"] == pytest.approx(0.6)
    assert r["max_abs_diff"] == 3


def test_mismatched_vector_lengths_are_rejected():
    with pytest.raises(ValueError):
        resolvability.resolvability([1, 2], [1])


# ---------------------------------------------------------------------------
# 2. the zero theorem -- machine-checked against plain Python
# ---------------------------------------------------------------------------

def test_zero_theorem_independent_recompute():
    """For every d whose prime factors are all <= z, d never divides
    u*(u+gap) for a survivor -- verified from scratch (squarefree d and
    non-squarefree d alike)."""
    x, z, gap = 5000, 30, 2
    surv = _survivors_plain(x, z, gap)
    assert surv, "survivor set must not be empty"
    small = _primes_upto(z)
    moduli = [1]
    for p in small:
        moduli += [m * p for m in moduli]
    checked = 0
    for d in moduli:
        if d == 1:
            continue
        for u in surv:
            assert (u * (u + gap)) % d != 0, "zero theorem violated at d=%d" % d
        checked += 1
    assert checked > 30  # the check is not vacuous


def test_zero_theorem_check_is_discriminating():
    """The module's own check must report zero on the survivors *and*
    non-zero data on the universe -- otherwise it would be vacuous."""
    chk = resolvability.zero_theorem_check(20000, 30, 3000)
    assert chk["survivor_data_all_zero"] is True
    assert chk["violations"] == []
    assert chk["moduli_count"] > 0
    assert chk["universe_moduli_with_nonzero_data"] > 0


def test_zero_theorem_holds_for_every_labelling():
    """The point of the generalisation: the sieve data vanish, so the
    resolvability index is 0 for any split of the survivors."""
    prof = resolvability.resolvability_profile(20000, 30, 3000,
                                               labels=("omega", "pair",
                                                       "omega3"))
    for lab, row in prof["rows"].items():
        assert row["level"]["index"] == 0.0, lab
        assert row["level"]["separates"] is False, lab
        assert row["level"]["max_abs_diff"] == 0, lab


# ---------------------------------------------------------------------------
# 3. the grey zone -- the refutation of the converse half of J3
# ---------------------------------------------------------------------------

def test_grey_zone_contains_flat_moduli(scan_gap2):
    """Moduli carrying a prime factor above z can still be blind."""
    assert scan_gap2["flat"] > 0
    assert scan_gap2["flat_examples"], "the flat examples must be listed"


def test_grey_zone_independent_recount_matches_module(scan_gap2, indep_gap2):
    triv, sep, flat, active, n_by_prime = indep_gap2
    assert scan_gap2["trivial"] == triv
    assert scan_gap2["separating"] == sep
    assert scan_gap2["flat"] == flat
    assert scan_gap2["active_primes"] == active
    # the per-prime hit counts must agree as well
    mod_n = {int(r["p"]): int(r["n"]) for r in scan_gap2["per_prime"]}
    assert mod_n == n_by_prime


def test_grey_zone_gap4_negative_control(scan_gap4, scan_gap2):
    """gap = 4 shows the same phenomenon -- the grey zone is not an
    artefact of the twin-prime spacing."""
    assert scan_gap4["flat"] > 0
    ratio = scan_gap4["flat"] / scan_gap2["flat"]
    assert 0.5 < ratio < 2.0


def test_random_parity_null_matches_exact_combination(scan_gap2, indep_gap2):
    _t, _s, _f, _a, n_by_prime = indep_gap2
    exact = _exact_null(n_by_prime)
    assert scan_gap2["null_random_parity_expectation"] == pytest.approx(
        exact, rel=1e-6)


def test_flat_rate_is_not_above_the_random_null(scan_gap2):
    """The grey zone is at the random-parity level, not above it."""
    active = scan_gap2["active_primes"]
    flat_rate = scan_gap2["flat"] / active
    null_rate = scan_gap2["null_random_parity_expectation"] / active
    assert flat_rate <= null_rate + 1e-12


# ---------------------------------------------------------------------------
# 4. the acceptance criterion for parity-breaking proposals
# ---------------------------------------------------------------------------

def test_acceptance_fails_when_nothing_separates():
    acc = resolvability.parity_breaking_acceptance(
        separating=0, flat=10, null_expectation=0.0, active=10)
    assert acc["checks"]["separates_some"] is False
    assert acc["verdict"] == "FAIL"


def test_acceptance_fails_when_only_trivial_moduli():
    """A single hit separates trivially for every labelling, so trivial
    moduli must not satisfy the non-triviality condition."""
    acc = resolvability.parity_breaking_acceptance(
        separating=0, flat=0, null_expectation=0.0, active=10, trivial=10)
    assert acc["checks"]["has_nontrivial_separating"] is False
    assert acc["verdict"] == "FAIL"


def test_acceptance_passes_handcrafted():
    acc = resolvability.parity_breaking_acceptance(
        separating=5, flat=1, null_expectation=10.0, active=100)
    assert acc["flat_rate"] == pytest.approx(0.01)
    assert acc["null_flat_rate"] == pytest.approx(0.10)
    assert acc["verdict"] == "PASS"


def test_acceptance_rejects_flat_rate_above_null():
    acc = resolvability.parity_breaking_acceptance(
        separating=5, flat=50, null_expectation=10.0, active=100)
    assert acc["checks"]["flat_rate_not_worse_than_null"] is False
    assert acc["verdict"] == "FAIL"


# ---------------------------------------------------------------------------
# 5. the cross-line coordinate map (the meta-structure itself)
# ---------------------------------------------------------------------------

def test_line_coordinates_cover_the_three_lines():
    coords = resolvability.LINE_COORDINATES
    assert set(coords) == {"J", "C", "E/M2"}
    for key, entry in coords.items():
        for field in ("observation_family", "labelling", "question",
                      "known_answer", "sources"):
            assert field in entry, "%s missing %s" % (key, field)
            assert isinstance(entry[field], str) and entry[field]


def test_line_coordinates_cite_the_external_constants():
    c = resolvability.LINE_COORDINATES["C"]["sources"]
    assert "doi:10.19086/da.732" in c
    assert "arXiv:1012.3809" in c
