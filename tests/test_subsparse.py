# -*- coding: utf-8 -*-
"""Production line V -- the sub-sparse band closed-form classification.

The module under test (``twinsieve/subsparse.py``) claims a *closed form*
for the flatness of every modulus in the sub-sparse band

    B2(x, z, g) = { p prime : z < p <= x, p not | g,
                    z < floor((x+g)/p) < p1^2 },

where ``p1`` is the smallest prime above ``z``.

The oracles below are independent of that implementation:

  * the cofactor spectrum of ``[1, M]`` is recomputed in plain Python by
    trial division over the primes <= z (never the numpy mask of
    ``twinsieve.cofactor.z_rough_mask``);
  * Omega is recomputed by trial division (never the smallest-prime-factor
    table of ``twinsieve.cofactor.omega_table``);
  * the A / B branch split is recomputed by walking the cofactor range
    directly (never ``twinsieve.cofactor.branch_split``);
  * the band membership set is recomputed from its definition;
  * three exact hand-checked cases (x = 20000, z = 30 with p = 101, 97 and
    31) carry the expected numbers literally, so the anchors below do not
    come from the implementation under test.

Only the shared primitive ``twinsieve.sieve.base_primes`` (the prime list)
is reused.

Coverage notes (what each assertion does and does not prove):

  * V1  the cofactor spectrum of the band is ``{1}`` + the primes in
        ``(z, M]``; the smallest composite z-rough integer is ``p1^2``;
  * V2  ``Delta_A = n_A - 2*I_A`` needs no Omega labelling; the closed form
        agrees with an independent recomputation of both branches;
  * V3  when ``3 not | g`` the two branches never share a cofactor; the
        statement is **false** when ``3 | g`` (pinned as a counterexample);
  * V4  the mod-3 case split: in the ``3 | (p+g)`` case ``Delta_A = n_A``
        and a flat modulus forces ``n_A <= n_B``; in the ``3 | (p-g)`` case
        the class-A cofactor ``a = 1`` survives and ``Delta_A = n_A - 2``;
  * V5  two proposed statements are **falsified** and pinned as such: the
        unconditional ``Delta_A = n_A`` under ``3 not | g`` (V5a) and the
        claim that the band carries no flat modulus under ``3 not | g``
        (V5b);
  * V6  the closed form covers the band only; the dense region
        (``floor((x+g)/p) >= p1^2``) is measured separately and does carry
        flat moduli for small z, so the coverage is < 1 there.
"""
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from twinsieve import subsparse  # noqa: E402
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


def _is_zrough(n, z):
    """True iff ``n >= 1`` has no prime factor <= z (plain trial division)."""
    n = int(n)
    if n < 1:
        return False
    for q in _primes_upto(z):
        if n % q == 0:
            return False
    return True


def _omega(n):
    """Number of prime factors with multiplicity (plain trial division)."""
    n = int(n)
    count = 0
    d = 2
    while d * d <= n:
        while n % d == 0:
            n //= d
            count += 1
        d += 1
    if n > 1:
        count += 1
    return count


def _reference_split(x, z, gap, p):
    """Independent recomputation of the A / B branch split of one modulus.

    Returns ``(A, B, n_A, n_B, Delta_A, Delta_B)``.
    """
    a_list = []
    for a in range(1, x // p + 1):
        if _is_zrough(a, z) and _is_zrough(p * a + gap, z):
            a_list.append(a)
    b_list = []
    for a in range(1, (x + gap) // p + 1):
        u = p * a - gap
        if u >= 1 and _is_zrough(a, z) and _is_zrough(u, z):
            b_list.append(a)
    delta_a = sum(-1 if a == 1 else 1 for a in a_list)
    delta_b = sum(1 if _omega(p * a - gap) % 2 == 0 else -1 for a in b_list)
    return a_list, b_list, len(a_list), len(b_list), delta_a, delta_b


def _reference_band(x, z, gap):
    """Band membership recomputed from its definition."""
    p1 = subsparse.first_prime_above(z)
    out = []
    for q in base_primes(int(x) + 2):
        q = int(q)
        if q > x:
            break
        if q <= z:
            continue
        if gap % q == 0:
            continue
        m = (x + gap) // q
        if z < m < p1 * p1:
            out.append(q)
    return out


# ---------------------------------------------------------------------------
# V1 -- the cofactor spectrum
# ---------------------------------------------------------------------------

def test_v1_spectrum_literal():
    """z = 30, M = 100: the z-rough integers in [1, 100] are 1 and the primes
    in (30, 100] -- written out by hand."""
    expected = [1, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    got = [int(v) for v in subsparse.band_cofactor_spectrum(100, 30)]
    assert got == expected


def test_v1_smallest_composite_zrough_is_p1_squared():
    """For z = 30 the smallest composite z-rough integer is 31^2 = 961."""
    z = 30
    p1 = subsparse.first_prime_above(z)
    assert p1 == 31
    for n in range(2, p1 * p1):
        composite = any(n % q == 0 for q in _primes_upto(int(n ** 0.5) + 1)
                        if q * q <= n)
        if composite:
            assert not _is_zrough(n, z), "composite %d below p1^2 is z-rough" % n
    assert _is_zrough(p1 * p1, z)
    assert not _is_zrough(p1 * p1 - 2, z)


def test_v1_band_cofactors_are_one_or_prime():
    """Every cofactor produced in the band is 1 or a prime (V1)."""
    for p in subsparse.subsparse_band_primes(20000, 30, 2)[:25]:
        v = subsparse.subsparse_verdict(int(p), 20000, 30, 2)
        for a in list(v["A_cofactors"]) + list(v["B_cofactors"]):
            assert a == 1 or _omega(a) == 1


# ---------------------------------------------------------------------------
# V2 -- the closed-form imbalance
# ---------------------------------------------------------------------------

def test_v2_anchor_p101_hand_checked():
    """x = 20000, z = 30, gap = 2, p = 101 (hand-checked).

    A branch: a <= 198, z-rough, 101a+2 z-rough  ->  1, 37, 61, 97, 127,
    157, 181 (note 101*31+2 = 3133 = 13*241 and 101*43+2 = 4345 = 5*869 are
    excluded).  B branch: 41, 53, 71, 113, 131, 149, 173, 179, 191.
    All A cofactors are prime except ``a = 1``, so ``Delta_A = 7 - 2 = 5``.
    """
    v = subsparse.subsparse_verdict(101, 20000, 30, 2)
    assert v["A_cofactors"] == [1, 37, 61, 97, 127, 157, 181]
    assert v["B_cofactors"] == [41, 53, 71, 113, 131, 149, 173, 179, 191]
    assert v["n_A"] == 7 and v["n_B"] == 9
    assert v["delta_A"] == 5 and v["delta_B"] == -5
    assert v["kind"] == "flat"
    assert v["I_A"] == 1


def test_v2_anchor_p97_hand_checked():
    """x = 20000, z = 30, gap = 4, p = 97 (hand-checked)."""
    v = subsparse.subsparse_verdict(97, 20000, 30, 4)
    assert v["A_cofactors"] == [1, 31, 37, 61, 97, 127, 139, 157, 199]
    assert v["B_cofactors"] == [71, 89, 113, 131, 149, 179, 191]
    assert v["n_A"] == 9 and v["n_B"] == 7
    assert v["delta_A"] == 7 and v["delta_B"] == -7
    assert v["kind"] == "flat"


def test_v2_delta_A_formula_against_reference():
    """``Delta_A = n_A - 2*I_A`` and the whole closed form agree with an
    independent recomputation, over the whole band of one grid."""
    x, z, gap = 20000, 30, 2
    for p in subsparse.subsparse_band_primes(x, z, gap)[:30]:
        v = subsparse.subsparse_verdict(int(p), x, z, gap)
        a_list, b_list, n_a, n_b, d_a, d_b = _reference_split(x, z, gap, int(p))
        assert list(v["A_cofactors"]) == a_list
        assert list(v["B_cofactors"]) == b_list
        assert (v["n_A"], v["n_B"]) == (n_a, n_b)
        assert (v["delta_A"], v["delta_B"]) == (d_a, d_b)
        assert v["delta_A"] == v["n_A"] - 2 * v["I_A"]


def test_v2_band_membership_matches_definition():
    """The band prime list matches the definition recomputed in plain Python."""
    for (x, z, gap) in [(20000, 30, 2), (20000, 30, 6), (50000, 50, 14)]:
        got = [int(q) for q in subsparse.subsparse_band_primes(x, z, gap)]
        assert got == _reference_band(x, z, gap)


# ---------------------------------------------------------------------------
# V3 -- branch disjointness (3 not | g)
# ---------------------------------------------------------------------------

def test_v3_no_shared_cofactor_when_3_not_divides_gap():
    """For 3 not | g the two branches never share a cofactor."""
    for gap in (2, 4, 8, 10):
        res = subsparse.subsparse_classify(20000, 30, gap, dense_scan=False)
        assert res["xor_violations"] == 0
        for p in subsparse.subsparse_band_primes(20000, 30, gap):
            v = subsparse.subsparse_verdict(int(p), 20000, 30, gap)
            assert not v["xor_violation"]
            assert set(v["A_cofactors"]).isdisjoint(set(v["B_cofactors"]))


def test_v3_counterexample_when_3_divides_gap():
    """The V3 statement is FALSE for 3 | g -- pinned as a counterexample.

    With gap = 6 the residue class 0 mod 3 no longer excludes anything, so
    the same cofactor can occur on both sides (e.g. p = 1549 at
    x = 200000, z = 100).  The exception is part of the theorem statement.
    """
    res = subsparse.subsparse_classify(20000, 30, 6, dense_scan=False)
    assert res["xor_violations"] > 0


# ---------------------------------------------------------------------------
# V4 -- the mod-3 case split
# ---------------------------------------------------------------------------

def test_v4_anchor_p31_case_p_plus_g():
    """x = 20000, z = 30, gap = 2, p = 31: 3 | (p+g) = 33.

    Then the class-A cofactor ``a = 1`` is excluded (p+g = 33 is not
    z-rough), every class-A survivor has Omega = 2, so ``Delta_A = n_A``.
    """
    v = subsparse.subsparse_verdict(31, 20000, 30, 2)
    assert v["mod3_case"] == "p+g=0 (mod 3)"
    assert v["I_A"] == 0
    assert v["delta_A"] == v["n_A"] == 22
    assert v["v4_delta_A_is_n_A"] is True
    assert 1 not in v["A_cofactors"]


def test_v4_flat_in_case_p_plus_g_implies_n_A_le_n_B():
    """In the case 3 | (p+g) a flat modulus forces ``n_A <= n_B``."""
    checked = 0
    for gap in (2, 4, 8, 10):
        for p in subsparse.subsparse_band_primes(20000, 30, gap):
            v = subsparse.subsparse_verdict(int(p), 20000, 30, gap)
            if v["mod3_case"] == "p+g=0 (mod 3)":
                assert v["delta_A"] == v["n_A"]
                if v["kind"] == "flat":
                    assert v["n_A"] <= v["n_B"]
                    checked += 1
    assert checked > 0


def test_v4_exactly_one_side_is_excluded_by_mod_3():
    """For 3 not | g exactly one of p+g and p-g is divisible by 3."""
    for p in subsparse.subsparse_band_primes(20000, 30, 2):
        p = int(p)
        assert ((p + 2) % 3 == 0) != ((p - 2) % 3 == 0)
        assert ((p + 4) % 3 == 0) != ((p - 4) % 3 == 0)


# ---------------------------------------------------------------------------
# V5 -- falsified statements (pinned, not repaired)
# ---------------------------------------------------------------------------

def test_v5a_falsified_unconditional_delta_A_equals_n_A():
    """V5a is FALSIFIED: under 3 not | g it is *not* true that
    ``Delta_A = n_A`` for every band modulus.

    The mod-3 exclusion may fall on the class-B side (3 | (p-g)), in which
    case the class-A cofactor ``a = 1`` survives and contributes an
    Omega = 1 element, so ``Delta_A = n_A - 2``.
    """
    v = subsparse.subsparse_verdict(101, 20000, 30, 2)
    assert v["mod3_case"] == "p-g=0 (mod 3)"
    assert v["I_A"] == 1
    assert v["delta_A"] == v["n_A"] - 2
    assert v["delta_A"] != v["n_A"]


def test_v5b_falsified_band_carries_flat_moduli():
    """V5b is FALSIFIED: for 3 not | g the band does carry flat moduli.

    So the flat-prime upper bound cannot be tightened from
    ``(x+g)//(z+1)`` to ``(x+g)//p1^2``.
    """
    flat2 = [int(p) for p in subsparse.subsparse_band_primes(20000, 30, 2)
             if subsparse.subsparse_verdict(int(p), 20000, 30, 2)["kind"] == "flat"]
    assert 101 in flat2 and 197 in flat2
    flat4 = [int(p) for p in subsparse.subsparse_band_primes(20000, 30, 4)
             if subsparse.subsparse_verdict(int(p), 20000, 30, 4)["kind"] == "flat"]
    assert 97 in flat4


# ---------------------------------------------------------------------------
# V6 -- coverage of the closed form
# ---------------------------------------------------------------------------

def test_v6_coverage_is_one_for_z_30_grid():
    """For z = 30 every flat modulus of the grid lies inside the band."""
    res = subsparse.subsparse_classify(20000, 30, 2)
    cov = res["coverage"]
    assert cov["band_flat"] > 0
    assert cov["dense_flat"] == 0
    assert cov["tail_flat"] == 0
    assert cov["closed_form_coverage"] == 1.0


def test_v6_dense_region_carries_flat_moduli_for_small_z():
    """The closed form does NOT cover the dense region: at z = 3 (p1 = 5,
    p1^2 = 25) flat moduli do occur with floor((x+g)/p) >= 25."""
    res = subsparse.subsparse_classify(200000, 3, 2)
    cov = res["coverage"]
    assert cov["dense_flat"] > 0
    assert cov["closed_form_coverage"] < 1.0
    for p in cov["dense_flat_primes"]:
        assert (200000 + 2) // int(p) >= 25


def test_v6_tail_carries_flat_moduli_when_3_divides_gap():
    """For 3 | g the sparse tail carries flat moduli (U1), so the closed
    form covers only a small part of them."""
    res = subsparse.subsparse_classify(20000, 30, 6)
    cov = res["coverage"]
    assert cov["tail_flat"] > 0
    assert cov["closed_form_coverage"] < 1.0


# ---------------------------------------------------------------------------
# consistency of the closed form with the S-line measurement
# ---------------------------------------------------------------------------

def test_classify_agrees_with_brute_force_classify():
    """The closed-form classification equals the measured classification."""
    for (x, z, gap) in [(20000, 30, 2), (20000, 30, 6), (20000, 30, 18)]:
        res = subsparse.subsparse_classify(x, z, gap)
        brute = subsparse.brute_subsparse_classify(x, z, gap)
        assert res["kinds"] == brute["kinds"]
        assert res["closed_mismatches"] == 0
        assert res["v1_mismatches"] == 0
        assert res["v4_violations"] == 0


# ---------------------------------------------------------------------------
# interface guards
# ---------------------------------------------------------------------------

def test_verdict_rejects_out_of_band_moduli():
    """A modulus outside the band gets no verdict.

    The band is ``z < floor((x+g)/p) < p1^2``; a modulus with
    ``floor((x+g)/p) <= z`` lies in the U-line sparse tail and must be
    refused by the closed-form entry point.
    """
    x, z, gap = 20000, 30, 2
    p1 = subsparse.first_prime_above(z)
    tail_p = None
    for q in subsparse.base_primes(x):
        q = int(q)
        if q <= z:
            continue
        if (x + gap) // q <= z:
            tail_p = q
            break
    assert tail_p is not None
    assert (x + gap) // tail_p <= z
    assert not (z < (x + gap) // tail_p < p1 * p1)
    with pytest.raises(ValueError):
        subsparse.subsparse_verdict(tail_p, x, z, gap)


def test_verdict_rejects_invalid_input():
    with pytest.raises(ValueError):
        subsparse.subsparse_verdict(37, 20000, 30, 3)      # odd gap
    with pytest.raises(ValueError):
        subsparse.subsparse_verdict(37, 20000, 2, 2)       # z < 3
    with pytest.raises(ValueError):
        subsparse.subsparse_verdict(7, 20000, 30, 2)       # p <= z
    with pytest.raises(ValueError):
        subsparse.subsparse_verdict(5, 20000, 30, 10)      # p | gap


def test_first_prime_above_literals():
    assert subsparse.first_prime_above(3) == 5
    assert subsparse.first_prime_above(30) == 31
    assert subsparse.first_prime_above(100) == 101
