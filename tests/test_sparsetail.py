# -*- coding: utf-8 -*-
"""Production line U -- the sparse-tail closed-form classification.

The module under test (``twinsieve/sparsetail.py``) claims a *closed form*
for the flatness of every modulus in the sparse tail

    T(x, z, g) = { p prime : z < p <= x, p not | g, floor((x+g)/p) <= z }.

The oracles below are independent of that implementation:

  * the survivor set is recomputed in plain Python by trial division over
    the primes <= z (never the numpy path of ``twinsieve.leftover``);
  * Omega is recomputed by trial division (never the smallest-prime-factor
    table of ``twinsieve.cofactor.omega_table``);
  * the A / B branch split is recomputed by walking the survivor list and
    testing divisibility directly;
  * the tail membership set is recomputed from its definition;
  * the U3 density product is recomputed here from a literal prime list;
  * two exact hand-computed cases (x = 100, z = 3, gap = 6 and gap = 2)
    carry the expected kind counts literally, so the numbers below do not
    come from the implementation under test.

Only the shared primitive ``twinsieve.sieve.base_primes`` (the prime list)
is reused.

Coverage notes (what each assertion does and does not prove):

  * U1  the closed-form kind of every tail modulus equals the kind
        measured by the global-Omega branch split;
  * U2  if 3 does not divide the gap, the tail carries no parity
        information at all (no flat, no separating modulus);
  * U3  the observed density of "both branches non-empty" agrees with the
        local-factor product (an *asymptotic* prediction, checked with a
        tolerance, not an exact finite identity);
  * U4  if 3 does not divide the gap, every flat prime of the whole
        modulus range lies in the band (z, (x+g)//(z+1)];
  * U5  the four kinds form a partition of the tail.
"""
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from twinsieve import sparsetail  # noqa: E402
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


def _survivors_plain(x, z, gap):
    """Survivors of the sieve by P(z): gcd(u(u+gap), P(z)) = 1."""
    small = _primes_upto(z)
    out = []
    for u in range(1, int(x) + 1):
        if all(u % q != 0 and (u + gap) % q != 0 for q in small):
            out.append(u)
    return out


def _omega_plain(n):
    """Number of prime factors of n, with multiplicity (trial division).

    The prime list goes up to sqrt(n): Omega must see *all* prime factors,
    not only those below the sieve level z.
    """
    n = int(n)
    if n < 2:
        return 0
    count = 0
    for p in base_primes(int(n ** 0.5) + 3):
        p = int(p)
        if p * p > n:
            break
        while n % p == 0:
            n //= p
            count += 1
    if n > 1:
        count += 1
    return count


def _survivor_table_plain(x, z, gap):
    """Survivors with their Omega parity, computed once (trial division)."""
    surv = _survivors_plain(x, z, gap)
    return [(u, _omega_plain(u) % 2) for u in surv]


def _branches_plain(x, z, gap, p, table=None):
    """Class A / B / C split of the survivors hit by the modulus p."""
    if table is None:
        table = _survivor_table_plain(x, z, gap)
    a, b = [], []
    for u, par in table:
        in_a = (u % p == 0)
        in_b = ((u + gap) % p == 0)
        if in_a and in_b:
            continue                      # class C: overlap, not counted
        if in_a:
            a.append(par)
        elif in_b:
            b.append(par)
    even_A = sum(1 for par in a if par == 0)
    even_B = sum(1 for par in b if par == 0)
    return {
        "n_A": len(a), "n_B": len(b),
        "even_A": even_A, "odd_A": len(a) - even_A,
        "even_B": even_B, "odd_B": len(b) - even_B,
    }


def _kind_plain(x, z, gap, p, table=None):
    """The S-line kind of one modulus, measured with the plain oracle."""
    br = _branches_plain(x, z, gap, p, table=table)
    n_total = br["n_A"] + br["n_B"]
    delta = (br["even_A"] - br["odd_A"]) + (br["even_B"] - br["odd_B"])
    if n_total == 0:
        return "inactive"
    if n_total == 1:
        return "trivial"
    if delta == 0:
        return "flat"
    return "separating"


def _tail_plain(x, z, gap):
    """The sparse tail from its definition."""
    out = []
    for p in _primes_upto(x):
        if p <= z:
            continue
        if gap % p == 0:
            continue
        if (int(x) + int(gap)) // p <= z:
            out.append(p)
    return out


def _u3_product_plain(z, gap):
    """The U3 local-factor product, recomputed from a literal prime list."""
    if gap % 3 != 0:
        return 0.0
    dens = 1.0
    for q in [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59,
              61, 67, 71, 73, 79, 83, 89, 97]:
        if q > z:
            break
        if gap % q == 0:
            continue
        dens *= (q - 3.0) / (q - 1.0)
    return dens


# ---------------------------------------------------------------------------
# hand-computed exact cases (x = 100, z = 3)
#
# z = 3  ->  "z-rough" means "not divisible by 2 or 3".
# gap = 6 ->  p +- 6 is odd and congruent to p (mod 3), so for every prime
#             p > 3 both p+6 and p-6 are z-rough; the tail is therefore
#             flat or separating, never inactive and never trivial.
#             Tail primes: 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97
#             (floor((100+6)/p) <= 3  <=>  p >= 27).
#             flat  <=>  Omega(p - 6) is even:
#               31->25=5^2 (2)   41->35=5*7 (2)   61->55=5*11 (2)
#               71->65=5*13 (2)  83->77=7*11 (2)  97->91=7*13 (2)
#             separating <=> Omega(p - 6) is odd (the remaining ten primes).
# gap = 2 ->  p +- 2 is odd, and exactly one of p-2, p+2 is divisible by 3
#             (p mod 3 is 1 or 2), so exactly one branch is non-empty and
#             every tail modulus is trivial.
# ---------------------------------------------------------------------------

TAIL_100_Z3 = [29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83,
               89, 97]
FLAT_100_Z3_GAP6 = [31, 41, 61, 71, 83, 97]


# ---------------------------------------------------------------------------
# U1: the closed form
# ---------------------------------------------------------------------------

def test_tail_membership_matches_definition():
    """The tail is exactly the set prescribed by its definition."""
    for (x, z, gap) in [(100, 3, 6), (100, 3, 2), (2000, 30, 6),
                        (2000, 7, 6), (2000, 11, 12)]:
        got = [int(p) for p in sparsetail.sparse_tail_primes(x, z, gap)]
        assert got == _tail_plain(x, z, gap), (x, z, gap)


def test_u1_hand_computed_case_gap6():
    """U1 on a hand-computed case: 6 flat, 10 separating, 0 inactive."""
    res = sparsetail.sparse_tail_classify(100, 3, 6)
    assert res["kinds"] == {"inactive": 0, "trivial": 0,
                            "flat": 6, "separating": 10}
    assert res["flat_examples"] == FLAT_100_Z3_GAP6
    assert res["tail_size"] == 16


def test_u1_hand_computed_case_gap2_is_all_trivial():
    """gap = 2 at z = 3: the mod-3 obstruction leaves only trivial moduli."""
    res = sparsetail.sparse_tail_classify(100, 3, 2)
    assert res["kinds"] == {"inactive": 0, "trivial": 16,
                            "flat": 0, "separating": 0}


def test_u1_closed_form_equals_plain_measurement():
    """U1: the closed-form verdict equals the plain-Python measurement."""
    for (x, z, gap) in [(2000, 30, 6), (2000, 7, 6), (2000, 11, 12),
                        (2000, 30, 12), (5000, 50, 6)]:
        cf = sparsetail.sparse_tail_classify(x, z, gap)
        table = _survivor_table_plain(x, z, gap)
        plain = {"inactive": 0, "trivial": 0, "flat": 0, "separating": 0}
        for p in _tail_plain(x, z, gap):
            plain[_kind_plain(x, z, gap, p, table=table)] += 1
        assert cf["kinds"] == plain, (x, z, gap)


def test_u1_verdict_matches_plain_for_each_tail_prime():
    """U1 element-wise: every single tail modulus gets the same verdict."""
    x, z, gap = 2000, 7, 6
    for p in _tail_plain(x, z, gap):
        v = sparsetail.sparse_tail_verdict(p, x, z, gap)
        assert v["kind"] == _kind_plain(x, z, gap, p), p


def test_u5_kinds_partition_the_tail():
    """U5: the four kinds form a partition of the tail."""
    for (x, z, gap) in [(2000, 30, 2), (2000, 30, 6), (2000, 30, 12),
                        (5000, 50, 6)]:
        res = sparsetail.sparse_tail_classify(x, z, gap)
        assert sum(res["kinds"].values()) == res["tail_size"]
        assert set(res["kinds"]) == {"inactive", "trivial", "flat",
                                     "separating"}


# ---------------------------------------------------------------------------
# U2: the mod-3 obstruction
# ---------------------------------------------------------------------------

def test_u2_no_parity_information_when_3_does_not_divide_gap():
    """U2: for 3 not | gap the tail has neither flat nor separating moduli."""
    for (x, z, gap) in [(2000, 30, 2), (2000, 30, 4), (2000, 30, 8),
                        (2000, 30, 10), (5000, 50, 2)]:
        res = sparsetail.sparse_tail_classify(x, z, gap)
        assert res["kinds"]["flat"] == 0, (x, z, gap)
        assert res["kinds"]["separating"] == 0, (x, z, gap)
        assert res["observed_both_density"] == 0.0


def test_u2_obstruction_is_switched_off_when_3_divides_gap():
    """The obstruction is a property of the gap, not of the tail size."""
    res = sparsetail.sparse_tail_classify(2000, 30, 6)
    assert res["kinds"]["flat"] + res["kinds"]["separating"] > 0


# ---------------------------------------------------------------------------
# U3: the residue-class density
# ---------------------------------------------------------------------------

def test_u3_product_is_zero_exactly_when_3_does_not_divide_gap():
    for gap in [2, 4, 8, 10, 14]:
        assert sparsetail.tail_flat_density(30, gap) == 0.0
    for gap in [6, 12, 18]:
        assert sparsetail.tail_flat_density(30, gap) > 0.0


def test_u3_product_matches_the_independent_recomputation():
    for (z, gap) in [(30, 6), (30, 12), (50, 6), (7, 6), (11, 12),
                      (30, 2), (100, 6)]:
        got = sparsetail.tail_flat_density(z, gap)
        want = _u3_product_plain(z, gap)
        assert got == pytest.approx(want, rel=1e-12), (z, gap)


def test_u3_observed_density_is_close_to_the_prediction():
    """U3 is an asymptotic density: compare with a tolerance, not exactly."""
    for (x, z, gap) in [(20000, 30, 6), (20000, 30, 12), (50000, 50, 6)]:
        res = sparsetail.sparse_tail_classify(x, z, gap)
        pred = res["predicted_both_density"]
        obs = res["observed_both_density"]
        assert pred == pytest.approx(_u3_product_plain(z, gap), rel=1e-12)
        assert abs(obs - pred) < 0.05, (x, z, gap, obs, pred)


# ---------------------------------------------------------------------------
# U4: band confinement
# ---------------------------------------------------------------------------

def test_u4_band_formula():
    assert sparsetail.flat_prime_band_upper(1000000, 30, 2) == 1000002 // 31
    assert sparsetail.flat_prime_band_upper(1000, 30, 4) == 1004 // 31
    # 3 | gap -> the band does not constrain the flat primes at all
    assert sparsetail.flat_prime_band_upper(1000000, 30, 6) is None
    assert sparsetail.flat_prime_band_upper(1000000, 30, 12) is None


def test_u4_all_flat_primes_lie_in_the_band():
    """U4: a plain-Python full scan finds no flat prime outside the band."""
    x, z, gap = 20000, 30, 2
    band = (x + gap) // (z + 1)
    table = _survivor_table_plain(x, z, gap)
    flat = []
    for p in _primes_upto(x):
        if p <= z or gap % p == 0:
            continue
        if _kind_plain(x, z, gap, p, table=table) == "flat":
            flat.append(p)
    assert flat, "the scan must find at least one flat modulus to be a test"
    assert all(p <= band for p in flat), (flat, band)


def test_u4_classify_reports_no_band_violation():
    for (x, z, gap) in [(2000, 30, 2), (5000, 50, 4), (2000, 30, 10)]:
        res = sparsetail.sparse_tail_classify(x, z, gap)
        assert res["flat_outside_band"] == 0, (x, z, gap)


# ---------------------------------------------------------------------------
# guards: the module must refuse the cases it cannot judge
# ---------------------------------------------------------------------------

def test_guards_reject_the_unjudgeable_cases():
    with pytest.raises(ValueError):
        sparsetail.sparse_tail_verdict(31, 100, 3, 5)        # odd gap
    with pytest.raises(ValueError):
        sparsetail.sparse_tail_verdict(31, 100, 2, 6)        # z < 3
    with pytest.raises(ValueError):
        sparsetail.sparse_tail_verdict(3, 100, 3, 6)         # p <= z
    with pytest.raises(ValueError):
        sparsetail.sparse_tail_verdict(101, 100, 3, 6)       # p > x
    with pytest.raises(ValueError):
        sparsetail.sparse_tail_verdict(5, 100, 3, 10)        # p | gap
    with pytest.raises(ValueError):
        sparsetail.sparse_tail_verdict(5, 100, 3, 6)         # not in the tail
    with pytest.raises(ValueError):
        sparsetail.tail_flat_density(30, 5)                 # odd gap
    with pytest.raises(ValueError):
        sparsetail.flat_prime_band_upper(1000, 30, 5)       # odd gap


def test_guard_on_p_dividing_gap_does_not_fire_for_a_coprime_prime():
    v = sparsetail.sparse_tail_verdict(29, 100, 3, 6)
    assert v["kind"] == "separating"
    assert v["n_total"] == 2
    assert v["omega_p_minus_g"] == 1


# ---------------------------------------------------------------------------
# the three gaps of the U line that were left open in round 37
# ---------------------------------------------------------------------------

def test_gap_overlapping_modulus_inside_the_tail_is_refused():
    """A modulus that both lies in the tail and divides the gap.

    ``p = 5``, ``gap = 10``, ``z = 3``: ``floor((x+gap)/p) = 3 <= z``, so
    the modulus really is a tail modulus; but ``p | gap`` makes the two
    branches overlap, and the S-line convention is to issue no verdict at
    all in that case.  The plain oracle excludes such moduli from the
    tail by definition.
    """
    x, z, gap, p = 5, 3, 10, 5
    assert p > z
    assert (x + gap) // p <= z              # p is a tail modulus
    assert gap % p == 0                     # ... and it divides the gap
    assert p not in _tail_plain(x, z, gap)  # excluded by the definition
    with pytest.raises(ValueError) as exc:
        sparsetail.sparse_tail_verdict(p, x, z, gap)
    assert "divides gap" in str(exc.value)


def test_gap18_four_way_classification_matches_the_plain_oracle():
    """The four-way split at gap = 18 (3 | gap), against the plain oracle.

    gap = 18 was the gap listed as "not yet measured" for U2; here every
    tail modulus is judged by the plain-Python measurement and compared
    with the closed form, and the four kinds are required to partition the
    tail.
    """
    x, z, gap = 2000, 30, 18
    cf = sparsetail.sparse_tail_classify(x, z, gap)
    table = _survivor_table_plain(x, z, gap)
    plain = {"inactive": 0, "trivial": 0, "flat": 0, "separating": 0}
    for p in _tail_plain(x, z, gap):
        plain[_kind_plain(x, z, gap, p, table=table)] += 1
    assert cf["kinds"] == plain, (x, z, gap)
    assert sum(cf["kinds"].values()) == cf["tail_size"]
    assert cf["kinds"]["flat"] > 0, "3 | gap must switch the obstruction off"


def test_u3_observed_density_at_z_7_11_50():
    """U3 at the three sieve levels that were listed as not yet measured.

    The expectation is the closed local-factor product, recomputed
    independently below; the observation is the measured density, so the
    comparison is an asymptotic one (tolerance), not an exact identity.
    """
    for (x, z, gap) in [(10000, 7, 18), (10000, 11, 18), (10000, 50, 18)]:
        res = sparsetail.sparse_tail_classify(x, z, gap)
        pred = res["predicted_both_density"]
        obs = res["observed_both_density"]
        assert pred == pytest.approx(_u3_product_plain(z, gap), rel=1e-12)
        assert abs(obs - pred) < 0.05, (x, z, gap, obs, pred)
    # the complementary case: 3 does not divide the gap, so the tail
    # carries no parity information and the observed density is exactly 0
    for (x, z, gap) in [(10000, 7, 2), (10000, 11, 2), (10000, 50, 2)]:
        res = sparsetail.sparse_tail_classify(x, z, gap)
        assert res["observed_both_density"] == 0.0
        assert res["kinds"]["flat"] == 0
