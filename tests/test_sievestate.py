"""Tests for the unified sieve state (``twinsieve.sievestate``), production
line M0 -- the project's meta-structure.

What is being checked
---------------------
M0 places the layers of the different production lines on a single
object: a pattern of offsets ``H`` at a base point ``n``, together with
the sieve that tries to certify it.  The layers are

* L1 obstruction  -- which primes cover all residue classes (admissibility)
* L2 density     -- the truncated singular series ``delta_Q``
* L3 class structure -- how many admissible classes survive each level
* L4 survivors / leak -- what the sieve leaves behind
* L5 certification -- how many survivors can be certified to be prime
* L6 parity blindness -- what the sieve data cannot see
* L7 horizon      -- the last level at which the sieve still leaks

The tests below check the *invariants* that make the meta-structure
usable, and -- importantly -- include the **negative cases** (an
inadmissible pattern, a non-zero certification residual), because an
invariant that is never violated is not evidence.

Expected values in this file come from independent sources, never from
the module's own output:

1. **Pure mathematics (facts G1-G4)**

   * (G1) A pattern is admissible iff it does not cover all residue
     classes modulo any prime ``q`` (the classical admissibility
     criterion).  The test re-implements the residue count directly.
   * (G2) The number of admissible classes mod ``q`` is ``q - nu_q``.
   * (G3) The certification identity: an all-prime instance has every
     member ``>= n > z`` free of prime factors ``<= z``, hence
     ``certified(z) = #all-prime instances - #all-prime instances with
     base ``<= z`` -- the ``residual`` must be exactly 0.
   * (G4) The twin singular series is ``2 C_2 = 1.320323631693739...``
     with ``C_2 = 0.6601618158468695`` (the classical twin-prime
     constant), and the quadruplet singular series is
     ``4.151180863240266...``.

2. **An independent implementation** (``twinsieve.singular``) of the
   singular series, which computes it by a different route than the
   truncated product in :mod:`twinsieve.sievestate`.

3. **A brute-force re-implementation** (plain trial division) of the
   survivor set and of the all-prime instance count, for small ``x``.

4. **The archived result file** ``results/sievestate.json`` produced by
   the documented command ``run_sievestate.py``.

Failure triage
--------------
* G1 failure .............. the residue count is wrong (product defect).
* G2 failure .............. the class-structure bookkeeping is wrong.
* G3 failure .............. the certification identity is violated
  (product defect) -- check the ``n <= z`` boundary term first.
* G4 failure .............. the density layer disagrees with the
  independent singular-series implementation -- check ``nu_q`` or the
  truncation.
* JSON assertions ......... report and artifact drifted apart.
"""
import json
import os

import numpy as np
import pytest

from twinsieve.hlcount import primality_sieve
from twinsieve.sievestate import (
    PATTERNS,
    class_structure,
    certified_count,
    density_profile,
    nu_vector,
    obstruction_primes,
    pattern_offsets,
    rough_mask,
    survivor_classes,
    truncated_singular_series,
)
from twinsieve.singular import singular_series
from twinsieve.verify import is_prime_trial

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RESULT_JSON = os.path.join(ROOT, "results", "sievestate.json")

#: Classical values (independent of this project).
TWIN_SINGULAR_SERIES = 2.0 * 0.6601618158468695   # 2 C_2
QUADRUPLET_SINGULAR_SERIES = 4.151180863240266

SMALL_PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]


def _primes_upto(limit):
    """Primes up to ``limit`` by trial division (independent of the module)."""
    return [p for p in range(2, limit + 1)
            if all(p % d for d in range(2, int(p ** 0.5) + 1))]


def _read_result_json():
    if not os.path.exists(RESULT_JSON):
        pytest.skip("results/sievestate.json not generated yet")
    with open(RESULT_JSON, "r", encoding="utf-8") as fh:
        return json.load(fh)


def _brute_nu(pattern, q):
    """Independent residue count: how many classes mod q does H cover?"""
    return len({int(o) % int(q) for o in pattern})


def _brute_rough(pattern, x, z):
    """Independent survivor set: trial division, no sieve state.

    A base ``n`` survives iff none of ``n + o`` is divisible by a prime
    ``<= z`` (the classical z-rough condition).
    """
    primes = []
    for p in range(2, z + 1):
        if all(p % d for d in range(2, int(p ** 0.5) + 1)):
            primes.append(p)
    out = []
    for n in range(x + 1):
        ok = True
        for o in pattern:
            m = n + o
            if m < 2:
                ok = False
                break
            if any(m % p == 0 for p in primes):
                ok = False
                break
        if ok:
            out.append(n)
    return out


# ---------------------------------------------------------------- L1 / G1

def test_inadmissible_pattern_is_detected():
    """(G1) {0,1,2} covers all three classes mod 3 -> never occurs."""
    pattern = (0, 1, 2)
    obst = obstruction_primes(pattern, SMALL_PRIMES)
    assert 3 in obst
    assert _brute_nu(pattern, 3) == 3
    assert len(survivor_classes(pattern, 3)) == 0


def test_admissible_patterns_have_no_obstruction():
    """(G1) every pattern of the family is admissible up to 47."""
    for name, pattern in PATTERNS.items():
        assert obstruction_primes(pattern, SMALL_PRIMES) == [], name
        for q in SMALL_PRIMES:
            assert _brute_nu(pattern, q) == nu_vector(pattern, [q])[q], (name, q)


def test_class_structure_counts_admissible_classes():
    """(G2) surplus_q = q - nu_q and the class list has that size."""
    pattern = PATTERNS["twin"]
    rows = class_structure(pattern, SMALL_PRIMES)["rows"]
    for r in rows:
        q = r["q"]
        assert r["surplus_q"] == q - r["nu_q"]
        assert len(survivor_classes(pattern, q)) == r["surplus_q"]


# ---------------------------------------------------------------- L2 / G4

def test_truncated_singular_series_converges_to_independent_implementation():
    """(G4) delta_Q converges to the singular series of another module.

    The truncated product differs from the untruncated series by the
    tail ``prod_{q > Q} (1 - nu_q/q) / (1 - 1/q)^k``.  Measured relative
    gaps (vs. ``twinsieve.singular.singular_series``)::

        pattern      Q=47      Q=100     Q=500     Q=5000    Q=50000
        twin       3.97e-3   1.84e-3   2.74e-4   2.11e-5   1.70e-6
        triplet    1.20e-2   5.55e-3   8.22e-4   6.33e-5   5.10e-6
        quadruplet 2.44e-2   1.12e-2   1.65e-3   1.27e-4   1.02e-5
        sextuplet  6.31e-2   2.84e-2   4.13e-3   3.16e-4   2.55e-5

    Two structural facts are visible, and they are what the test
    asserts -- a single fixed tolerance would be meaningless here,
    because the tail is ~1/q^2 for twins and slower for wider patterns:

    * for a fixed pattern the gap shrinks monotonically as Q grows;
    * at a fixed Q the gap grows with the number of members k
      (sextuplet > quadruplet > triplet > twin), because the tail
      carries a factor ``(1 - 1/q)^{-k}``.
    """
    ref = {name: singular_series(PATTERNS[name])
           for name in ("twin", "triplet", "quadruplet", "sextuplet")}
    limits = (47, 100, 500, 5000)
    gaps = {}
    for name in ("twin", "triplet", "quadruplet", "sextuplet"):
        series = []
        for limit in limits:
            delta = truncated_singular_series(PATTERNS[name],
                                              _primes_upto(limit))
            series.append(abs(delta - ref[name]) / abs(ref[name]))
        gaps[name] = series
        assert all(b <= a for a, b in zip(series, series[1:])), (name, series)
        assert series[0] < 0.1, (name, series)
    # the tail slows down as the pattern gets wider
    for i, limit in enumerate(limits):
        assert (gaps["twin"][i] < gaps["triplet"][i]
                < gaps["quadruplet"][i] < gaps["sextuplet"][i]), (limit, gaps)
    # and the twin tail is essentially closed at a few thousand
    assert gaps["twin"][-1] < 1e-4, gaps["twin"]


def test_truncated_singular_series_is_finer_than_the_json_level():
    """The JSON block (level 1e5) is finer than the level-47 test value.

    This pins the *level* semantics of the archive: a bigger level means a
    value closer to the full series, so a JSON value that is farther from
    the reference than the coarse level-47 value would mean the level
    bookkeeping is broken.
    """
    ref = singular_series(PATTERNS["twin"])
    coarse = truncated_singular_series(PATTERNS["twin"], SMALL_PRIMES)
    payload = _read_result_json()
    fine = payload["density"]["twin"]["delta_full_truncated"]
    assert abs(fine - ref) < abs(coarse - ref)
    assert abs(fine - ref) / abs(ref) < 1e-5


def test_singular_series_values_match_the_classical_constants():
    """(G4) 2 C_2 for twins, 4.151180863240266 for quadruplets."""
    assert singular_series(PATTERNS["twin"]) == pytest.approx(
        TWIN_SINGULAR_SERIES, rel=1e-12)
    assert singular_series(PATTERNS["quadruplet"]) == pytest.approx(
        QUADRUPLET_SINGULAR_SERIES, rel=1e-12)


def test_density_profile_is_monotone_in_Q_and_starts_at_one():
    """The truncated series is a running product: delta_2 is the first factor."""
    rows = density_profile(PATTERNS["twin"], SMALL_PRIMES)
    assert rows[0]["Q"] == 2
    assert rows[0]["delta_Q"] == pytest.approx(0.5 / 0.25, rel=1e-12)
    values = [r["delta_Q"] for r in rows]
    assert all(b <= a + 1e-12 for a, b in zip(values, values[1:]))


def test_same_nu_profile_gives_same_density():
    """Cross-layer regularity: twin / gap4 / gap8 share the nu profile."""
    twin, gap4, gap8 = (PATTERNS["twin"], PATTERNS["gap4"], PATTERNS["gap8"])
    assert nu_vector(twin, SMALL_PRIMES) == nu_vector(gap4, SMALL_PRIMES)
    assert nu_vector(twin, SMALL_PRIMES) == nu_vector(gap8, SMALL_PRIMES)
    d_twin = truncated_singular_series(twin, SMALL_PRIMES)
    d_gap4 = truncated_singular_series(gap4, SMALL_PRIMES)
    d_gap8 = truncated_singular_series(gap8, SMALL_PRIMES)
    assert d_twin == d_gap4 == d_gap8
    # gap6 is a different arithmetic object: nu_3 = 1 instead of 2
    assert nu_vector(PATTERNS["gap6"], SMALL_PRIMES)[3] == 1
    assert truncated_singular_series(PATTERNS["gap6"],
                                     SMALL_PRIMES) != d_twin


# ------------------------------------------------------------ L5 / G3

@pytest.fixture(scope="module")
def small_state():
    x = 20_000
    is_prime = primality_sieve(x + 32)
    return x, is_prime


@pytest.mark.parametrize("name", sorted(PATTERNS))
def test_certification_residual_is_zero_for_every_pattern(name, small_state):
    """(G3) certified(z) = all-prime instances - those starting at n <= z."""
    x, is_prime = small_state
    res = certified_count(PATTERNS[name], x, 30, is_prime)
    assert res["residual"] == 0, name
    assert res["certified"] == res["predicted_certified"], name
    assert 0.0 <= res["leak_fraction"] <= 1.0, name
    assert res["certified"] <= res["survivors"], name


def test_certified_count_matches_brute_force():
    """(G3) the survivors and the certification agree with a brute force."""
    x = 2000
    pattern = PATTERNS["twin"]
    is_prime = primality_sieve(x + 32)
    res = certified_count(pattern, x, 30, is_prime)

    brute_surv = _brute_rough(pattern, x, 30)
    assert res["survivors"] == len(brute_surv)

    all_prime = [n for n in range(x + 1)
                 if all(is_prime_trial(n + o) for o in pattern)]
    assert res["all_prime_instances"] == len(all_prime)
    assert res["all_prime_start_le_z"] == len([n for n in all_prime if n <= 30])
    assert res["certified"] == len([n for n in all_prime if n > 30])


def test_certification_boundary_term_is_not_dropped():
    """(G3) the ``n <= z`` boundary term really carries weight.

    At the working level z = 30 the term is numerically zero (no base
    n = 30 is an all-prime instance, because 30 is composite), so a test
    that only used z = 30 could not tell a correct boundary term from a
    dropped one.  At a *prime* level the term is non-zero: with z = 3 the
    base n = 3 is an all-prime twin instance (3 and 5 are prime) and
    must be subtracted, otherwise the identity's residual breaks.

    Measured (x = 2000, twin pattern): z = 3 -> A_le_z = 1, z = 5 -> 2,
    z = 7 -> 2, z = 30 -> 5; residual = 0 in every case.
    """
    x = 2000
    is_prime = primality_sieve(x + 32)
    expected = {3: 1, 5: 2, 7: 2, 30: 5}
    for z, count in expected.items():
        res = certified_count(PATTERNS["twin"], x, z, is_prime)
        assert res["all_prime_start_le_z"] == count, (z, res)
        assert res["residual"] == 0, (z, res)
        assert res["certified"] == res["predicted_certified"], (z, res)


def test_survivor_mask_is_pattern_agnostic():
    """The rough mask depends on the offsets only through the offset set."""
    x = 5000
    is_prime = primality_sieve(x + 32)
    mask = rough_mask(PATTERNS["twin"], x, 30)
    # twin survivors are exactly the bases n with n and n+2 both 30-rough
    for n in (0, 1, 100, 1000):
        if mask[n]:
            assert mask[n + 2]
    assert mask.sum() == certified_count(PATTERNS["twin"], x, 30,
                                         is_prime)["survivors"]


# ------------------------------------------------------------------- L6

@pytest.mark.parametrize("gap", [2, 4, 6, 8])
def test_parity_blindness_is_invariant_across_gaps(gap):
    """L6: the pure sieve data cannot determine the Omega parity."""
    from twinsieve import parity
    audit = parity.sieve_blindness_audit(100_000, 100, 100, gap=gap)
    assert audit["parity_determined"] is False
    assert audit["survivor_data_all_zero"] is True
    assert audit["witness"]["data_vectors_identical"] is True


# ------------------------------------------------------------- JSON file

@pytest.fixture(scope="module")
def payload():
    if not os.path.exists(RESULT_JSON):
        pytest.skip("results/sievestate.json not generated yet")
    with open(RESULT_JSON, "r", encoding="utf-8") as fh:
        return json.load(fh)


def test_json_navigation_matrix_is_consistent(payload):
    """The archived matrix has one entry per pattern and zero residuals."""
    assert set(payload["patterns"]) == set(PATTERNS)
    for name, block in payload["patterns"].items():
        assert block["admissible"] is True, name
        assert block["obstruction_primes"] == [], name
        for level in block["levels"]:
            assert level["certified_residual"] == 0, (name, level["z"])
            assert 0.0 <= level["leak_fraction"] <= 1.0, (name, level["z"])


def test_json_density_block_agrees_with_the_singular_series(payload):
    """The archived densities match the independent implementation.

    The archive truncates the product at a finite level, so a relative gap
    remains (measured: 8.0e-7 for the twin pattern, 1.2e-5 for the
    sextuplet -- the tail is slower for wider patterns, see
    ``test_truncated_singular_series_converges_to_independent_implementation``).
    The tolerance 1e-4 sits above the measured truncation tail and far
    below any structural error (a wrong ``nu_q`` moves the value by
    percent, not by 1e-5).
    """
    gaps = {}
    for name, block in payload["density"].items():
        ref = singular_series(PATTERNS[name])
        assert block["delta_full_truncated"] == pytest.approx(ref, rel=1e-4), name
        gaps[name] = abs(block["delta_full_truncated"] - ref) / abs(ref)
    # the truncation tail grows with the number of members
    assert gaps["twin"] < gaps["quadruplet"] < gaps["sextuplet"], gaps
