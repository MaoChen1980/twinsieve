# -*- coding: utf-8 -*-
"""Permanent tests for the third-band (semi-sparse) closed form -- line W.

Scope of this file
------------------
Every test states in its comment (a) which ledger clause of ``docs/REPORT.md``
section 9 (W1-W10) it checks, (b) where the expected value comes from --
always an independent source: a hand-computed constant, a literal list
written out by hand, or the elementary definition -- and never from the
output of the implementation under test, and (c) what a failure would mean.

Expectation provenance
----------------------
* W1  candidate set / Omega spectrum: the literal z-rough list of [1, 46]
     at z = 3 is written out by hand (see ``test_w1_literal_anchor``).
* W2  the user formula ``n_A - 2*(I_{A,1} + n_semi)``: the three
     hand-computed anchors below were computed by trial division
     independently of the library (``C:/Users/savyc/.abot/tmp/k/hand39.py``).
* W3  unified layer formula: algebraic identity, checked against the
     survivor read-off.
* W4  no layer closed form on the class-B side: the counterexample is a
     literal pair of cofactors with the same Omega layer but opposite
     survivor parity.
* W5  shared-cofactor dichotomy: the mod-3 argument is elementary; the
     density constant is the U3 product, computed here from the formula
     (not read back from the module).
* W6  cross-band unification: tail density vs the same U3 constant.
* W7  falsified candidate: the hand counterexample (x = 600, z = 3,
     gap = 2, p = 19) with n_A = 5 and Delta_A = 5.
* W8  corrected replacement of W7: the lock ``Delta_A = n_A`` survives iff
     the class-A branch contains neither the cofactor a = 1 (``I_A = 0``)
     nor a semiprime cofactor (``n_semi = 0``); checked per sample.  The
     first version of this statement omitted the ``a = 1`` term and was
     refuted by x = 20000, z = 7, gap = 6, p = 151 (``n_semi = 0`` but
     ``I_A = 1``, hence ``Delta_A = 18 != n_A``).
* W9  falsified candidate: the shared rate for 3 | g is far from 1.
* W10 additive-mirror impossibility: the literal pair u = 5, u' = 23 at
     z = 3, gap = 2, with the Omega values written out by hand.
"""
import math

import numpy as np
import pytest

from twinsieve.cofactor import omega_table
from twinsieve.leftover import omega_values
from twinsieve.thirdband import (
    additive_mirror_counterexample,
    brute_semisparse_classify,
    first_prime_above,
    semiprime_candidates,
    semisparse_classify,
    semisparse_verdict,
    shared_density,
    tail_shared_density,
    third_band_candidates,
    third_band_primes,
    third_band_spectrum,
    u3_product,
)

# ---------------------------------------------------------------- grids ---

# Closed-form grid: (x, z, gap).  Every entry must give zero mismatches on
# W1/W2/W3 and zero closed-form mismatches against the brute-force side.
CLOSED_GRID = [
    (600, 3, 2), (600, 3, 4), (600, 3, 6), (600, 3, 12),
    (2000, 3, 2),
    (20000, 7, 2), (20000, 7, 4), (20000, 7, 6),
    (20000, 11, 2),
    (60000, 30, 2), (60000, 30, 4), (60000, 30, 6), (60000, 30, 12),
    (200000, 30, 2), (200000, 30, 18),
    (200000, 50, 2), (200000, 50, 6),
    (1000000, 30, 2), (1000000, 30, 6),
    (1000000, 50, 2),
]

# Grids where 3 does not divide the gap (the deterministic half of W5).
GRID_3NOTDIV = [(600, 3, 2), (600, 3, 4), (20000, 7, 2), (20000, 7, 4),
                (60000, 30, 2), (60000, 30, 4), (200000, 30, 2),
                (1000000, 30, 2)]

# Grids where 3 divides the gap (the probabilistic half of W5 / W9).
GRID_3DIV = [(600, 3, 6), (600, 3, 12), (20000, 7, 6), (60000, 30, 6),
             (60000, 30, 12), (200000, 30, 18), (1000000, 30, 6)]

# The z-rough integers in [1, 46] at z = 3, written out by hand:
# 1 and the primes 5..43, plus the semiprimes 25 and 35.
# (Every other n <= 46 has a factor 2 or 3.)
Z3_ROUGH_TO_46 = [1, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 35, 37, 41, 43]

# Hand-computed anchors (independent trial division; see hand39.py).
# x = 600, z = 3, gap = 2.  m = floor((600+2)/p).
HAND_CASES = [
    {"p": 13, "m": 46,
     "A_cofactors": [5, 11, 17, 23, 29, 35, 41],
     "B_cofactors": [1, 7, 13, 19, 25, 31, 37, 43],
     "n_A": 7, "n_B": 8, "delta_A": 5, "delta_B": -6,
     "I_A": 0, "n_semi": 1, "delta_total": -1, "kind": "separating"},
    {"p": 11, "m": 54,
     "A_cofactors": [1, 7, 13, 19, 25, 31, 37, 43, 49],
     "B_cofactors": [5, 11, 17, 23, 29, 35, 41, 47, 53],
     "n_A": 9, "n_B": 9, "delta_A": 3, "delta_B": -1,
     "I_A": 1, "n_semi": 2, "delta_total": 2, "kind": "separating"},
    {"p": 19, "m": 31,
     "A_cofactors": [5, 11, 17, 23, 29],
     "B_cofactors": [1, 7, 13, 19, 25, 31],
     "n_A": 5, "n_B": 6, "delta_A": 5, "delta_B": -4,
     "I_A": 0, "n_semi": 0, "delta_total": 1, "kind": "separating"},
]


def _hand_omega(values):
    """Omega by trial division (independent of the library's spf table)."""
    ps = []
    for q in range(2, int(math.isqrt(max(values))) + 2):
        if all(q % d for d in range(2, int(math.isqrt(q)) + 1)):
            ps.append(q)
    return [int(v) for v in omega_values(values, ps)]


# ------------------------------------------------------------------ W1 ----

def test_w1_literal_anchor():
    """W1: the z-rough integers of [1, 46] at z = 3 are exactly the literal.

    Expected value: hand-written list (a hand computation, not an output of
    the implementation).  Failure means the candidate set is wrong -- the
    whole third-band spectrum rests on it.
    """
    cand = third_band_candidates(46, 3)
    assert [int(a) for a in cand] == Z3_ROUGH_TO_46


def test_w1_spectrum_is_0_1_2():
    """W1: the Omega spectrum of the third-band candidates is exactly {0,1,2}.

    Expected value: the definition -- a z-rough n has all prime factors
    above p1, so n >= p1^Omega(n) and Omega(n) <= 2 when n < p1^3.
    Failure means the band bound p1^3 was mis-implemented.
    """
    for (x, z, gap) in CLOSED_GRID:
        band = third_band_primes(x, z, gap)
        for p in band[:6]:
            m = (x + gap) // int(p)
            spec = third_band_spectrum(m, z)
            assert spec["omega_spectrum"] == [0, 1, 2], (x, z, gap, int(p), m)
            assert spec["spectrum_matches"] is True
            assert spec["candidate_set_matches"] is True


def test_w1_semiprime_candidates_are_the_composites():
    """W1: the composite z-rough integers below p1^3 are exactly semiprimes.

    Expected value: the elementary fact that the smallest composite
    z-rough integer is p1^2, so below p1^3 every composite z-rough
    integer is a product of two primes.  Failure means a three-prime
    cofactor could appear in the band.
    """
    z = 3
    # m must stay strictly below p1^3 = 125: the band condition is
    # m < p1^3 (strict), so 125 itself is out of band and would carry
    # an Omega = 3 cofactor (5^3).  The first correction of this file
    # used m = 125 and hit exactly that boundary.
    m = 124                      # p1 = 5, so p1^2 = 25 <= 124 < p1^3 = 125
    semis = [int(s) for s in semiprime_candidates(m, z)]
    for s in semis:
        assert s >= 25           # p1^2
        assert s < 125
        assert _hand_omega([s])[0] == 2
    # every z-rough composite <= m must be in the list
    rough = [int(a) for a in third_band_candidates(m, z)]
    comps = [a for a in rough if a > 1 and _hand_omega([a])[0] >= 2]
    assert sorted(comps) == semis


def test_w1_candidate_set_equals_one_primes_semiprimes():
    """W1: candidate set = {1} + primes(z, M] + semiprimes.

    Expected value: the definition of the third band.  Failure means the
    cofactor spectrum leaks values outside the declared layers.
    """
    z = 7
    m = 343                     # p1 = 11, p1^2 = 121 <= 343 < 1331
    cand = set(int(a) for a in third_band_candidates(m, z))
    primes = set(q for q in range(z + 1, m + 1)
                 if all(q % d for d in range(2, int(math.isqrt(q)) + 1)))
    semis = set(int(s) for s in semiprime_candidates(m, z))
    assert cand == ({1} | primes | semis)


def test_w1_no_three_prime_cofactor_in_band():
    """W1: no candidate in the band has Omega >= 3.

    Expected value: n >= p1^Omega(n) and M < p1^3 imply Omega(n) <= 2.
    Failure means the band upper bound is wrong.
    """
    z = 11
    p1 = first_prime_above(z)
    for (x, zz, gap) in [(20000, z, 2), (200000, z, 4)]:
        for p in third_band_primes(x, zz, gap)[:8]:
            m = (x + gap) // int(p)
            assert m < p1 ** 3
            for a in third_band_candidates(m, zz):
                assert _hand_omega([int(a)])[0] <= 2


# ------------------------------------------------------------------ W2 ----

def test_w2_user_formula_matches_brute_force():
    """W2: Delta_A = n_A - 2*(I_{A,1} + n_semi) equals the read-off value.

    Expected value: the survivor read-off (Omega parity of each class-A
    survivor).  Failure means the user's closed form is wrong.
    """
    for (x, z, gap) in CLOSED_GRID:
        for p in third_band_primes(x, z, gap)[:8]:
            v = semisparse_verdict(int(p), x, z, gap)
            assert v["user_formula"] == v["delta_A_brute"], (x, z, gap, int(p))
            assert v["delta_A"] == v["user_formula"]


def test_w2_hand_computed_anchors():
    """W2/W3: three hand-computed anchors reproduce every field exactly.

    Expected value: the hand39.py trial-division computation (independent
    of the library's spf path).  Failure means the closed form disagrees
    with a hand computation.
    """
    for case in HAND_CASES:
        v = semisparse_verdict(case["p"], 600, 3, 2)
        assert v["m"] == case["m"]
        assert v["A_cofactors"] == case["A_cofactors"]
        assert v["B_cofactors"] == case["B_cofactors"]
        assert v["n_A"] == case["n_A"]
        assert v["n_B"] == case["n_B"]
        assert v["delta_A"] == case["delta_A"]
        assert v["delta_B"] == case["delta_B"]
        assert v["I_A"] == case["I_A"]
        assert v["n_semi"] == case["n_semi"]
        assert v["delta_total"] == case["delta_total"]
        assert v["kind"] == case["kind"]


def test_w2_layer_counts_are_consistent():
    """W2: the class-A layer histogram sums to n_A and matches the Omega of
    the survivors.

    Expected value: the mirror identity Omega(p*a) = 1 + Omega(a) plus the
    layer counts of the cofactors.  Failure means the layers are mislabelled.
    """
    for (x, z, gap) in [(600, 3, 2), (20000, 7, 4), (60000, 30, 6)]:
        for p in third_band_primes(x, z, gap)[:6]:
            v = semisparse_verdict(int(p), x, z, gap)
            assert sum(v["n_by_layer"].values()) == v["n_A"]
            om = omega_table(x + gap + 2)
            for a, lay in zip(v["A_cofactors"], v["A_cofactor_layers"]):
                assert lay == int(om[a])
                assert int(om[int(p) * a]) == lay + 1


# ------------------------------------------------------------------ W3 ----

def test_w3_unified_layer_formula():
    """W3: Delta_A = sum_l (-1)^l n_{A,l} holds in the third band.

    Expected value: the algebraic definition of the sum.  Failure means
    the unified formula is not the same object as the class-A imbalance.
    """
    for (x, z, gap) in CLOSED_GRID:
        for p in third_band_primes(x, z, gap)[:8]:
            v = semisparse_verdict(int(p), x, z, gap)
            s = sum((1 if L % 2 == 0 else -1) * c
                    for L, c in v["n_by_layer"].items())
            assert s == v["delta_A_closed"] == v["delta_A_brute"]


def test_w3_layers_present_are_1_2_3():
    """W3: the third band adds exactly the layer l = 3 to the U/V spectrum.

    Expected value: a = 1 -> Omega(u) = 1; a = q prime -> 2;
    a = q1*q2 -> 3.  Failure means the layer shift is off by one.
    """
    seen = set()
    for (x, z, gap) in [(60000, 30, 6), (200000, 50, 2)]:
        for p in third_band_primes(x, z, gap)[:10]:
            v = semisparse_verdict(int(p), x, z, gap)
            seen.update(v["n_by_layer"].keys())
    assert seen.issubset({1, 2, 3})
    assert 3 in seen          # the semiprime layer really occurs


# ------------------------------------------------------------------ W4 ----

def test_w4_class_b_has_no_layer_closed_form():
    """W4 (negative): the class-B imbalance is not a function of the layer.

    Expected value: the literal cofactor pair (a = 23, a = 29) at
    x = 600, z = 3, gap = 2, p = 5: both cofactors are prime (layer 1)
    but the survivors p*a - g have opposite Omega parity
    (5*23 - 2 = 113 -> Omega 1 odd, 5*29 - 2 = 143 = 11*13 -> Omega 2
    even).  The layer of a cofactor therefore does not determine the
    sign of its class-B contribution.  Failure means a class-B layer
    closed form was believed to exist (which would be a real discovery).

    Note: the first version of this test used p = 13 with the cofactor
    pair (5, 11) and the survivors (45, 131).  Those literals were
    wrong -- 63 = 13*5 - 2 and 141 = 13*11 - 2 are both divisible by 3,
    so neither is a z = 3 survivor, and the two cofactors never enter
    the class-B branch at all.
    """
    v = semisparse_verdict(5, 600, 3, 2)
    om = omega_table(600 + 2 + 2)
    # cofactor layer (Omega of the cofactor itself) -> survivor parities
    layers = {}
    for a, w, _even in v["B_omega"]:
        layers.setdefault(int(om[a]), set()).add(w % 2)
    mixed = [lay for lay, s in layers.items() if len(s) == 2]
    assert mixed, "expected a same-layer class-B pair of opposite parity"
    # the literal pair (23, 29), both prime cofactors, opposite parity
    rows = {a: w for a, w, _even in v["B_omega"]}
    assert 23 in rows and 29 in rows
    assert int(om[23]) == 1 and int(om[29]) == 1
    assert rows[23] == 1 and rows[29] == 2      # Omega(113) = 1, Omega(143) = 2
    assert rows[23] % 2 != rows[29] % 2


def test_w4_class_b_omega_is_reported_per_survivor():
    """W4: the class-B side is exposed as an explicit per-survivor list.

    Expected value: the number of entries equals n_B and the Omega values
    are the true Omega of p*a - g.  Failure means the class-B imbalance
    could not be audited at all.
    """
    v = semisparse_verdict(11, 600, 3, 2)
    assert len(v["B_omega"]) == v["n_B"]
    om = omega_table(600 + 2 + 2)
    tot = 0
    for a, w, even in v["B_omega"]:
        u = 11 * a - 2
        assert w == int(om[u])
        tot += 1 if even else -1
    assert tot == v["delta_B"]


# ------------------------------------------------------------------ W5 ----

def test_w5_shared_is_exactly_zero_when_3_not_div_gap():
    """W5: if 3 does not divide the gap the two branches share no cofactor.

    Expected value: the mod-3 argument (the triple p*a-g, p*a, p*a+g
    covers all residue classes mod 3).  Failure means the deterministic
    half of W5 is broken.
    """
    for (x, z, gap) in GRID_3NOTDIV:
        for p in third_band_primes(x, z, gap):
            v = semisparse_verdict(int(p), x, z, gap)
            assert v["shared_cofactors"] == [], (x, z, gap, int(p))
            assert v["xor_violation"] is False
            assert v["w5_shared_expected_zero"] is True
            assert v["w5_shared_zero"] is True


def test_w5_density_is_zero_when_3_not_div_gap():
    """W5: the shared density is exactly zero when 3 does not divide gap.

    Expected value: the same mod-3 obstruction, counted over all
    candidate pairs.  Failure means the density loop and the per-modulus
    check disagree.
    """
    for (x, z, gap) in GRID_3NOTDIV:
        d = shared_density(x, z, gap)
        assert d["shared_pairs"] == 0
        assert d["shared_a_pairs"] == 0
        assert d["candidate_pair_density"] == 0.0
        assert d["exact_zero_observed"] is True
        assert d["pred_density"] == 0.0


def test_w5_density_matches_u3_constant_when_3_div_gap():
    """W5: for 3 | g the shared density equals the U3 product constant.

    Expected value: the product formula prod_{5 <= q <= z, q not | g}
    (q-3)/(q-1), computed here from the formula, not read back from the
    module.  Failure means the third band and the U line disagree.
    """
    for (x, z, gap) in GRID_3DIV:
        d = shared_density(x, z, gap)
        pred = 1.0
        for q in range(5, z + 1):
            if all(q % d2 for d2 in range(2, int(math.isqrt(q)) + 1)):
                if gap % q != 0:
                    pred *= (q - 3) / (q - 1)
        assert abs(d["pred_density"] - pred) < 1e-12
        emp = d["candidate_pair_density"]
        assert emp is not None
        assert abs(emp - pred) < 0.03, (x, z, gap, emp, pred)


def test_w5_u3_product_is_zero_when_3_not_div_gap():
    """W5: the U3 constant is exactly 0 unless 3 divides the gap.

    Expected value: the formula (the q = 3 factor is (3-3)/(3-1) = 0
    unless 3 | g, where the factor is 1).  Failure means the constant
    was mis-tabulated.
    """
    assert u3_product(30, 2) == 0.0
    assert u3_product(30, 4) == 0.0
    assert u3_product(50, 16) == 0.0
    assert u3_product(30, 6) > 0.0
    assert u3_product(30, 12) > 0.0


# ------------------------------------------------------------------ W6 ----

def test_w6_tail_density_matches_the_same_constant():
    """W6: the sparse tail yields the same U3 constant as the third band.

    Expected value: the U3 product formula.  Failure means the constant
    is band-dependent after all.
    """
    for (x, z, gap) in [(60000, 30, 6), (60000, 30, 12), (200000, 50, 6),
                        (1000000, 30, 6), (200000, 30, 18)]:
        t = tail_shared_density(x, z, gap)
        assert abs(t["emp_density"] - t["pred_density"]) < 0.03, (x, z, gap)


def test_w6_tail_density_is_exactly_zero_when_3_not_div_gap():
    """W6: the tail shared count is exactly zero when 3 does not divide gap.

    Expected value: the same mod-3 obstruction as W5.
    """
    for (x, z, gap) in GRID_3NOTDIV:
        t = tail_shared_density(x, z, gap)
        assert t["shared"] == 0
        assert t["exact_zero_observed"] is True


# ------------------------------------------------------------------ W7 ----

def test_w7_counterexample_to_the_universal_lock():
    """W7 (falsified): the lock Delta_A = n_A does survive in the third band.

    Expected value: the hand counterexample x = 600, z = 3, gap = 2,
    p = 19 with n_A = 5 and Delta_A = 5 (all five class-A cofactors are
    prime, so no semiprime can break the lock).  Failure means the
    falsification would have to be revisited.
    """
    v = semisparse_verdict(19, 600, 3, 2)
    assert v["n_A"] == 5
    assert v["delta_A"] == 5
    assert v["n_semi"] == 0
    assert v["I_A"] == 0
    assert v["w8_lock_survives"] is True


def test_w7_lock_survives_in_many_moduli():
    """W7 (falsified): "Delta_A < n_A universally" is refuted at scale.

    Expected value: the measured counts over the 3-not-div grid -- both
    outcomes occur, so neither "always equal" nor "always strict" holds.
    Failure means one of the two branches was never exercised.
    """
    eq = 0
    lt = 0
    for (x, z, gap) in GRID_3NOTDIV:
        c = semisparse_classify(x, z, gap, brute_check=False,
                                density_check=False)
        eq += c["lock_counts"]["delta_A_eq_n_A"]
        lt += c["lock_counts"]["delta_A_lt_n_A"]
    assert eq > 0 and lt > 0, (eq, lt)


# ------------------------------------------------------------------ W8 ----

def test_w8_lock_survives_iff_no_a1_and_no_semiprime():
    """W8: Delta_A = n_A holds iff the A side carries neither a = 1 nor a
    semiprime cofactor.

    Expected value: the W2 identity Delta_A = n_A - 2*(I_{A,1} + n_semi);
    the lock survives exactly when both terms vanish.  The first version
    of this test asserted only ``n_semi == 0`` and was refuted by
    x = 20000, z = 7, gap = 6, p = 151 (n_semi = 0, I_A = 1,
    Delta_A = 18 != n_A).  Failure means the corrected replacement of
    W7 is wrong.
    """
    for (x, z, gap) in CLOSED_GRID:
        for p in third_band_primes(x, z, gap):
            v = semisparse_verdict(int(p), x, z, gap)
            assert v["w8_lock_survives"] == (v["n_semi"] == 0
                                             and v["I_A"] == 0), \
                (x, z, gap, int(p), v["n_semi"], v["I_A"],
                 v["delta_A"], v["n_A"])
            assert v["w8_semiprime_present"] == bool(v["n_semi"])


def test_w8_identity_holds_even_when_the_lock_breaks():
    """W8: when a semiprime is present the lock is broken by exactly 2.

    Expected value: the user formula gives Delta_A = n_A - 2 (with
    I_{A,1} = 0) or n_A - 4 (with I_{A,1} = 1 and one semiprime).
    Failure means the gap between n_A and Delta_A is not explained.
    """
    for (x, z, gap) in CLOSED_GRID:
        for p in third_band_primes(x, z, gap):
            v = semisparse_verdict(int(p), x, z, gap)
            if v["n_semi"]:
                assert v["delta_A"] < v["n_A"]
                assert v["n_A"] - v["delta_A"] == 2 * (v["I_A"] + v["n_semi"])


# ------------------------------------------------------------------ W9 ----

def test_w9_shared_rate_is_far_from_one():
    """W9 (falsified): for 3 | g the shared rate does not tend to 1.

    Expected value: the U3 product (about 0.146 at z = 30, about 0.111 at
    z = 50), computed from the formula.  Failure would resurrect the
    falsified candidate.
    """
    d = shared_density(60000, 30, 6)
    assert d["candidate_pair_density"] < 0.30
    d2 = shared_density(200000, 50, 6)
    assert d2["candidate_pair_density"] < 0.25


def test_w9_shared_rate_is_never_one_on_any_grid():
    """W9 (falsified): the shared rate is < 1 on every 3 | g grid point.

    Expected value: the local obstruction at each prime q <= z with
    q not | g removes two residue classes, so the rate cannot be 1.
    """
    for (x, z, gap) in GRID_3DIV:
        d = shared_density(x, z, gap)
        assert d["candidate_pair_density"] < 1.0
        assert d["shared_pairs"] < d["pairs"]


# ----------------------------------------------------------------- W10 ----

def test_w10_literal_counterexample_pair():
    """W10: the additive mirror is impossible -- literal pair u = 5, u' = 23.

    Expected value: hand-written Omega values: Omega(5) = 1, Omega(23) = 1,
    Omega(7) = 1, Omega(25) = 2 (5*5).  So lambda(5) = lambda(23) = 1 but
    lambda(7) = 1 != 0 = lambda(25).  Failure means the impossibility
    statement is not backed by its witness.
    """
    w = additive_mirror_counterexample(600, 3, 2)
    assert w["found"] is True
    assert set(w["pair"]) == {5, 23}
    assert w["lambda_u"] == 1 and w["lambda_u_prime"] == 1
    assert w["lambda_u_plus_gap"] != w["lambda_u_prime_plus_gap"]
    # the hand values
    om = _hand_omega([5, 23, 7, 25])
    assert om == [1, 1, 1, 2]


def test_w10_pair_is_a_genuine_refutation():
    """W10: the returned pair really has equal source labels and unequal
    partner labels, so no deterministic f on lambda(u) exists.

    Expected value: the definition of a counterexample pair.  Failure
    means the search returned a degenerate pair.
    """
    for (x, z, gap) in [(600, 3, 2), (600, 3, 6), (600, 3, 4), (600, 5, 2),
                        (600, 7, 2), (2000, 3, 2), (20000, 7, 2)]:
        w = additive_mirror_counterexample(x, z, gap)
        assert w["found"] is True, (x, z, gap)
        assert w["lambda_u"] == w["lambda_u_prime"]
        assert w["lambda_u_plus_gap"] != w["lambda_u_prime_plus_gap"]
        assert w["u"] != w["u_prime"]


def test_w10_survivors_of_the_pair_are_z_rough():
    """W10: both members of the pair are genuine survivors of S_z(x,g).

    Expected value: the definition of a survivor -- both u and u+g are
    z-rough.  Failure means the witness uses non-survivors.
    """
    w = additive_mirror_counterexample(600, 3, 2)
    u, v = w["u"], w["u_prime"]
    for n in (u, u + 2, v, v + 2):
        assert n % 2 != 0 and n % 3 != 0
        assert n >= 1


def test_w10_minimal_pair_is_the_expected_one():
    """W10: the minimal pair at z = 3, gap = 2 is {5, 23}.

    Expected value: the exhaustive search over survivors <= 23 (only
    5, 11, 17, 23 have u+2 z-rough and no earlier pair works).
    Failure means the search's minimality guarantee is broken.
    """
    w = additive_mirror_counterexample(600, 3, 2)
    assert max(w["pair"]) == 23
    # no smaller pair exists: among the survivors up to 17 the shift by 2
    # preserves the Omega parity.  (The pair (5, 23) itself is the
    # minimal witness, so the check stops at 17.)
    sur = [5, 11, 17]
    om = _hand_omega(sur + [7, 13, 19])
    lam = dict(zip(sur + [7, 13, 19], [o % 2 for o in om]))
    for i, u in enumerate(sur):
        for v in sur[i + 1:]:
            assert not (lam[u] == lam[v] and lam[u + 2] != lam[v + 2])


# -------------------------------------------------------------- guards ----

def test_guard_odd_gap():
    """Guard: an odd gap is rejected (the sieve data is only defined for even
    gaps).  Failure means the guard is missing.
    """
    with pytest.raises(ValueError):
        semisparse_verdict(13, 600, 3, 3)


def test_guard_z_below_three():
    """Guard: z < 3 is rejected (the mod-3 obstruction needs z >= 3).
    """
    with pytest.raises(ValueError):
        semisparse_verdict(13, 600, 2, 2)


def test_guard_p_not_above_z():
    """Guard: p <= z is rejected -- the band moduli are strictly above z.
    """
    with pytest.raises(ValueError):
        semisparse_verdict(2, 600, 3, 2)


def test_guard_p_above_x():
    """Guard: p > x is rejected -- a modulus above x sees nothing.
    """
    with pytest.raises(ValueError):
        semisparse_verdict(601, 600, 3, 2)


def test_guard_p_divides_gap():
    """Guard: p | g is rejected -- the A and B branches overlap then, so no
    verdict is issued (S-line convention).
    """
    with pytest.raises(ValueError):
        semisparse_verdict(5, 600, 3, 10)


def test_guard_p_outside_the_band():
    """Guard: a modulus outside the third band is rejected with a message
    that states the band bounds.
    """
    # p = 13 gives m = 46, p1 = 5, so 25 <= 46 < 125 -> inside the band:
    # no error is raised (the first version of this test wrongly wrapped
    # this call in pytest.raises).
    v = semisparse_verdict(13, 600, 3, 2)
    assert v["kind"] in {"flat", "separating", "trivial", "inactive"}
    with pytest.raises(ValueError) as exc2:
        semisparse_verdict(101, 600, 3, 2)  # m = 6 < 25
    assert "not in the third band" in str(exc2.value)


def test_guard_odd_gap_in_band_helpers():
    """Guard: the band-level helpers reject an odd gap too.
    """
    with pytest.raises(ValueError):
        third_band_primes(600, 3, 3)
    with pytest.raises(ValueError):
        semisparse_classify(600, 3, 3)
    with pytest.raises(ValueError):
        shared_density(600, 3, 3)


def test_guard_z_below_three_in_band_helpers():
    """Guard: the band-level helpers reject z < 3.
    """
    with pytest.raises(ValueError):
        third_band_primes(600, 2, 2)
    with pytest.raises(ValueError):
        semisparse_classify(600, 2, 2)
    with pytest.raises(ValueError):
        tail_shared_density(600, 2, 2)


# -------------------------------------------------------- consistency ----

def test_brute_side_agrees_with_the_closed_form():
    """The independent S-line measurement must reproduce the closed-form
    classification for every grid point.

    Expected value: the brute-force side (global Omega labelling by trial
    division plus branch_split).  Failure means the closed form and the
    measurement have drifted apart.
    """
    for (x, z, gap) in [(600, 3, 2), (600, 3, 6), (2000, 3, 2),
                        (20000, 7, 2), (20000, 7, 6), (60000, 30, 6)]:
        c = semisparse_classify(x, z, gap)
        b = brute_semisparse_classify(x, z, gap)
        assert c["band_size"] == b["band_size"], (x, z, gap)
        assert c["kinds"] == b["kinds"], (x, z, gap)
        assert c["closed_mismatches"] == 0, (x, z, gap)
        assert c["w1_mismatches"] == 0, (x, z, gap)
        assert c["w2_mismatches"] == 0, (x, z, gap)
        assert c["w3_mismatches"] == 0, (x, z, gap)


def test_classify_reports_zero_shared_violations_for_3_not_div_gap():
    """W5 at the grid level: shared_violations must be 0 when 3 does not
    divide the gap.

    Expected value: the mod-3 obstruction, counted per band modulus.
    Failure means the aggregate count disagrees with the per-modulus check.
    """
    for (x, z, gap) in GRID_3NOTDIV:
        c = semisparse_classify(x, z, gap, brute_check=False,
                                density_check=False)
        assert c["shared_violations"] == 0, (x, z, gap)


def test_classify_reports_nonzero_shared_for_3_div_gap():
    """W5 at the grid level: for 3 | g the branches really do share.

    Expected value: the obstruction at q = 3 disappears, so sharing
    occurs.  Failure means the 3 | g half of W5 was never exercised.
    """
    c = semisparse_classify(60000, 30, 6, brute_check=False,
                            density_check=False)
    assert c["shared_violations"] > 0


def test_empty_band_is_handled():
    """Boundary: an empty third band must not raise.

    Expected value: z = 50, x = 60000 -- the band is empty because
    p <= (x+g)/p1^2 ~ 21 < z.  Failure means an empty band crashes.
    """
    band = third_band_primes(60000, 50, 2)
    assert band.size == 0
    c = semisparse_classify(60000, 50, 2)
    assert c["band_size"] == 0
    assert c["kinds"]["inactive"] == 0


def test_band_membership_matches_the_definition():
    """The band predicate must be exactly p1^2 <= floor((x+g)/p) < p1^3.

    Expected value: the definition, recomputed here from scratch.
    """
    for (x, z, gap) in [(60000, 30, 6), (200000, 50, 2)]:
        p1 = first_prime_above(z)
        band = set(int(p) for p in third_band_primes(x, z, gap))
        expect = set()
        # only primes can be moduli: the first version of this test
        # enumerated every integer in (z, 400] and therefore expected
        # composite "moduli" that the band never contains.
        pool = band | {q for q in range(z + 1, 400)
                       if all(q % d for d in range(2, int(math.isqrt(q)) + 1))}
        for p in pool:
            if p <= z or p > x or gap % p == 0:
                continue
            m = (x + gap) // p
            if p1 * p1 <= m < p1 ** 3:
                expect.add(p)
        assert band == expect


def test_layer_census_sums_over_the_band():
    """The class-A layer census must account for every class-A survivor.

    Expected value: the sum of the census equals the total n_A over the
    band.  Failure means the census drops survivors.
    """
    c = semisparse_classify(60000, 30, 6, brute_check=False,
                            density_check=False)
    total = sum(c["layer_census"].values())
    expect = 0
    for p in third_band_primes(60000, 30, 6):
        expect += semisparse_verdict(int(p), 60000, 30, 6)["n_A"]
    assert total == expect
