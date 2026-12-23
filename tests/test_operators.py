# -*- coding: utf-8 -*-
"""Permanent tests for the orthogonal operator cluster -- production line X.

Scope of this file
------------------
Every test states in its comment (a) which ledger clause of
``docs/REPORT.md`` section 9 (X1-X9) it checks, (b) where the expected
value comes from -- always an independent source: a hand-computed
constant, a literal list written out by hand, or the elementary
definition -- and never from the output of the implementation under test,
and (c) what a failure would mean.

Expectation provenance
----------------------
* X1  the phase identity ``u^{-1} - (u+g)^{-1} = g*(u(u+g))^{-1} (mod q)``
     is an elementary congruence; the numerical side is recomputed here
     with plain Python complex exponentials.
* X2  the residue purity is recomputed from an independent survivor set
     (a from-scratch boolean mask) and an independent Omega labelling
     (trial division).
* X3  the chi-square statistic is recomputed here from the independent
     class sizes; the null is a deterministic random-sign control.
* X4  the exact identity ``sum lam(m)lam(n) = sum lam(u)nu(u)`` is
     recomputed on both sides from independent primitives.
* X6/X7/X9  the statements are proved in the module docstring; here they
     are checked against an independent recomputation of every
     representation of every survivor, plus one fully hand-computed
     anchor (u = 19499 = 31*37*17) whose two representations
     (31, 629) and (37, 527) are written out literally.
* X8  the four witnesses are recomputed here from their definitions
     (divisors of the witness integer inside the factor window).  The scope
     of X8 is refined: C1, C2, C3 are non-definitional and each gets one
     witness; C4 is entailed by the minimality of the tier, so its
     necessity is witnessed with the tier pinned (W_d) and its sharpness
     is measured.
* X10/X11  these are *observations*, not theorems; the tests only pin the
     shape of the output and the internal consistency (a locked set of
     the shift side is a subset of the shift-side weights, the coverage
     is a subset of the Omega = 3 layer).

Coverage notes (what the assertions do and do not prove)
-------------------------------------------------------
* The X6 checks are **pointwise certificates**: they show that no
  computed point contradicts the theorem on the grids listed here.  They
  do not replace the proof in the module docstring.
* The X3 statement is a mechanism statement plus a quantitative
  observation; the test pins the mechanism (the zero class carries the
  parity) and that the remaining classes sit at the null level.
* The X7 check is vacuous when the locked set is empty -- the test then
  asserts that the locked set is empty rather than pretending a fraction
  was measured.
"""
import cmath
import math
from collections import defaultdict

import numpy as np
import pytest

from twinsieve.operators import (
    boundary_counterexamples,
    box_tier,
    disjoint_box_conditions,
    factorization_weight,
    fixed_tier_sharpness,
    joint_shift_observation,
    kloosterman_difference_phase,
    kloosterman_product_phase,
    least_prime_above,
    omega3_box_coverage,
    omega_lock_certificate,
    operator_cluster_scan,
    phase_identity_report,
    residue_parity_profile,
    residue_partition_null_test,
    tier_entailment_scan,
    smooth_bilinear_interface,
    typeII_identity_residual,
    typeII_parity_report,
)


# ---------------------------------------------------------------------------
# independent oracles (no import of the project library)
# ---------------------------------------------------------------------------

def oracle_primes(n):
    """Primes <= n, computed by trial division (independent of the sieve)."""
    n = int(n)
    out = []
    c = 2
    while c <= n:
        if all(c % d for d in range(2, int(math.isqrt(c)) + 1)):
            out.append(c)
        c += 1
    return out


def oracle_survivors(x, z, gap):
    """{ u <= x : no prime <= z divides u or u+gap }, from scratch."""
    x, z, gap = int(x), int(z), int(gap)
    ok = np.ones(x + 1, dtype=bool)
    ok[0] = False
    for ell in oracle_primes(z):
        ok[ell::ell] = False
        r = (-gap) % ell
        if r <= x:
            ok[r::ell] = False
    return np.nonzero(ok)[0].astype(np.int64)


def oracle_omega(n):
    """Omega(n) by trial division (independent of every library path)."""
    n = int(n)
    if n < 2:
        return 0
    c = 0
    d = 2
    while d * d <= n:
        while n % d == 0:
            n //= d
            c += 1
        d += 1 if d == 2 else 2
    if n > 1:
        c += 1
    return c


def oracle_omega_array(values):
    return np.array([oracle_omega(int(v)) for v in np.asarray(values).tolist()],
                    dtype=np.int64)


def oracle_factor_weight(values, M1, M2, N1, N2):
    """nu(u) = #{(m,n) in box : m*n = u}, recomputed independently."""
    val = set(int(v) for v in np.asarray(values).tolist())
    nu = {}
    for m in range(int(M1), int(M2) + 1):
        for n in range(int(N1), int(N2) + 1):
            v = m * n
            if v in val:
                nu[v] = nu.get(v, 0) + 1
    return nu


def oracle_lam(n):
    """lam(n) = (-1)^{Omega(n)}."""
    return 1 if oracle_omega(n) % 2 == 0 else -1


# The grids used by the tests (small enough to keep the suite fast).
GRID = [
    (20000, 3, 2),
    (20000, 7, 2),
    (20000, 7, 6),
    (50000, 11, 2),
]


# ---------------------------------------------------------------------------
# X1 -- the Kloosterman difference phase collapses onto the product residue
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("x,z,gap,q", [
    (20000, 3, 2, 5),
    (20000, 3, 2, 7),
    (20000, 7, 2, 11),
    (20000, 7, 6, 7),
])
def test_x1_phase_identity_against_independent_oracle(x, z, gap, q):
    """X1: the congruence and the two phases agree on every survivor.

    Failure meaning: the additive phase would carry information outside
    the multiplicative closure, which is exactly what X5 (falsified)
    claims it cannot.
    """
    surv = oracle_survivors(x, z, gap)
    rep = phase_identity_report(surv, gap, q)
    assert rep["int_mismatches"] == 0
    assert rep["phase_mismatches"] == 0
    assert rep["max_phase_diff"] < 1e-9
    checked = 0
    for u in surv.tolist():
        prod = (u * (u + gap)) % q
        if prod == 0:
            continue
        ph1 = kloosterman_difference_phase(u, gap, q)
        ph2 = kloosterman_product_phase(u, gap, q)
        assert abs(ph1 - ph2) < 1e-9
        assert abs(ph1) < 1e-9 + 1.0
        checked += 1
    assert checked == rep["checked"] > 0


def test_x1_phase_undefined_when_q_divides_the_product():
    """X1 negative case: the phase is undefined for q | u(u+g).

    Failure meaning: the identity would be applied outside its domain.
    """
    with pytest.raises(ValueError):
        kloosterman_difference_phase(5, 2, 5)
    with pytest.raises(ValueError):
        kloosterman_product_phase(3, 2, 5)


def test_x1_identity_is_not_a_general_identity():
    """X1 negative case: the congruence really uses the product residue.

    A wrong sign in the identity would still be 'close'; here the
    congruence is checked against a *wrong* variant and must fail.
    """
    gap, q = 2, 7
    u = 11
    inv_u = pow(u, -1, q)
    inv_up = pow(u + gap, -1, q)
    prod = (u * (u + gap)) % q
    assert (inv_u - inv_up - gap * pow(prod, -1, q)) % q == 0
    assert (inv_u - inv_up + gap * pow(prod, -1, q)) % q != 0


# ---------------------------------------------------------------------------
# X2 -- a residue class cannot determine the parity
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("x,z,gap,q", [
    (20000, 3, 2, 5),
    (20000, 3, 2, 7),
    (20000, 7, 2, 11),
    (20000, 7, 6, 13),
    (50000, 11, 2, 5),
])
def test_x2_no_pure_residue_class(x, z, gap, q):
    """X2: every occupied residue class holds both parities.

    Failure meaning: a fixed modulus would become a parity detector,
    which the CRT/Dirichlet argument in the module docstring forbids.
    """
    surv = oracle_survivors(x, z, gap)
    par = oracle_omega_array(surv) % 2
    rep = residue_parity_profile(surv, par, q)
    assert rep["n_pure_classes"] == 0
    assert rep["n_witness_classes"] == rep["n_classes"]
    # independent recomputation of the witness classes
    by_res = defaultdict(list)
    for u, p in zip(surv.tolist(), par.tolist()):
        by_res[u % q].append((u, int(p)))
    n_mixed = 0
    for items in by_res.values():
        odds = [p for _, p in items if p == 1]
        evens = [p for _, p in items if p == 0]
        if odds and evens:
            n_mixed += 1
    assert n_mixed == rep["n_witness_classes"]


def test_x2_witnesses_are_reproducible():
    """X2: the reported witnesses really are survivors of opposite parity.

    Failure meaning: the witness list is decorative, not evidence.
    """
    surv = oracle_survivors(20000, 7, 2)
    par = oracle_omega_array(surv) % 2
    rep = residue_parity_profile(surv, par, 11)
    assert rep["witnesses"]
    for w in rep["witnesses"]:
        assert w["odd_u"] % 11 == w["even_u"] % 11 == w["residue"]
        assert oracle_omega(w["odd_u"]) % 2 == 1
        assert oracle_omega(w["even_u"]) % 2 == 0


# ---------------------------------------------------------------------------
# X3 -- the parity content of the residue partition sits in the zero class
# ---------------------------------------------------------------------------

def test_x3_zero_class_carries_the_parity_information():
    """X3 mechanism: the zero class is the odd one out, the rest is null.

    Failure meaning: the residue partition would carry additive
    information beyond divisibility, contradicting X1.
    """
    surv = oracle_survivors(20000, 7, 2)
    par = oracle_omega_array(surv) % 2
    # q must be > z: for q <= z every survivor is coprime to q, so the
    # zero class is empty and there is nothing to single out.
    rep = residue_partition_null_test(surv, par, 11)
    assert rep["zero_class"] is not None
    assert rep["n_classes"] >= 2
    # the zero class is not at the null level ...
    assert abs(rep["chi2_z"]) > 2.0
    # ... while the partition without it is
    assert abs(rep["chi2_z_without_zero_class"]) < 3.0


def test_x3_statistic_is_recomputed_independently():
    """X3: the chi-square value is recomputed from independent class sizes.

    Failure meaning: the library statistic does not measure what it
    claims to measure.
    """
    surv = oracle_survivors(20000, 7, 2)
    par = oracle_omega_array(surv) % 2
    rep = residue_partition_null_test(surv, par, 7)
    sizes = defaultdict(int)
    odds = defaultdict(int)
    for u, p in zip(surv.tolist(), par.tolist()):
        sizes[u % 7] += 1
        odds[u % 7] += int(p)
    total = sum(sizes.values())
    p_odd = sum(odds.values()) / total
    chi2 = 0.0
    for r, sz in sizes.items():
        exp_o = sz * p_odd
        exp_e = sz * (1 - p_odd)
        chi2 += (odds[r] - exp_o) ** 2 / exp_o
        chi2 += ((sz - odds[r]) - exp_e) ** 2 / exp_e
    assert abs(chi2 - rep["chi2_observed"]) < 1e-6


# ---------------------------------------------------------------------------
# X4 -- the Type-II factorisation weight
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("x,z,gap,box", [
    (50000, 7, 2, (30, 99, 300, 999)),
    (50000, 7, 6, (30, 99, 300, 999)),
    (50000, 11, 2, (31, 120, 121, 2000)),
])
def test_x4_identity_residual_is_exactly_zero(x, z, gap, box):
    """X4: the exact integer identity holds on both sides.

    Failure meaning: the Type-II weight would not be a genuine new
    observable, and the whole line would collapse back into the
    multiplicative closure.
    """
    surv = oracle_survivors(x, z, gap)
    om = oracle_omega_array(surv)
    assert typeII_identity_residual(surv, om, *box) == 0
    # independent recomputation of both sides
    lam_map = {int(u): oracle_lam(u) for u in surv.tolist()}
    left = 0
    for m in range(box[0], box[1] + 1):
        for n in range(box[2], box[3] + 1):
            v = m * n
            if v in lam_map:
                left += oracle_lam(m) * oracle_lam(n)
    nu = oracle_factor_weight(surv, *box)
    right = sum(lam_map[u] * c for u, c in nu.items())
    assert left == right


def test_x4_weight_is_non_trivial():
    """X4: the weight actually varies (some survivors have nu >= 2).

    Failure meaning: the "new observable" would be constant and carry no
    information at all.
    """
    surv = oracle_survivors(50000, 7, 2)
    om = oracle_omega_array(surv)
    rep = typeII_parity_report(surv, om, 30, 99, 300, 999)
    assert rep["n_covered"] > 0
    levels = rep["per_nu_level"]
    assert any(lv >= 2 for lv in levels)
    assert rep["identity_residual"] == 0


def test_x4_collision_layer_is_odd_in_a_tier_two_box():
    """X7 (measured shadow): the nu >= 2 layer of a tier-2 box is odd.

    Failure meaning: X7 would be false.
    """
    surv = oracle_survivors(50000, 7, 2)
    om = oracle_omega_array(surv)
    rep = typeII_parity_report(surv, om, 30, 99, 300, 999)
    lvl = rep["per_nu_level"].get(2)
    assert lvl is not None
    assert lvl["odd_frac"] == 1.0


def test_x4_smooth_bilinear_interface_identity():
    """X4/X11 interface: W(n)^2 - W(n) counts the ordered off-diagonal pairs.

    Failure meaning: the analytic interface to a smooth bilinear weight
    would not represent the discrete multiplicity.
    """
    surv = oracle_survivors(50000, 7, 2)
    om = oracle_omega_array(surv)
    rep = smooth_bilinear_interface(surv, om, 30, 99, 300, 999)
    assert rep["identity_residual"] == 0
    nu = oracle_factor_weight(surv, 30, 99, 300, 999)
    expect = sum(c * c - c for c in nu.values())
    assert rep["sum_offdiagonal"] == expect
    assert rep["n_collision"] == sum(1 for c in nu.values() if c >= 2)


# ---------------------------------------------------------------------------
# X6 / X7 / X9 -- the general disjoint bilinear box theorem
# ---------------------------------------------------------------------------

ADMISSIBLE_BOXES = [
    (7, (30, 99, 300, 999)),
    (7, (2, 10, 11, 120)),
    (11, (30, 99, 300, 999)),
    (30, (31, 200, 961, 5000)),
    (3, (6, 24, 25, 124)),
]


@pytest.mark.parametrize("z,box", ADMISSIBLE_BOXES)
def test_x6_certificate_has_no_violation(z, box):
    """X6: no computed point contradicts the four conclusions.

    Failure meaning: the theorem (or its implementation) is wrong.
    """
    x = 100000
    gap = 2
    surv = oracle_survivors(x, z, gap)
    om = oracle_omega_array(surv)
    cert = omega_lock_certificate(surv, om, z, *box)
    assert cert["conditions"]["all_met"], cert["conditions"]
    assert cert["n_violations"] == 0, cert["violations"][:5]
    assert cert["n_nonprime_factors"] == 0
    assert cert["multi_max"] <= cert["conditions"]["tier"] + 1
    assert cert["omega_max"] <= cert["conditions"]["tier"] + 1


@pytest.mark.parametrize("z,box", ADMISSIBLE_BOXES)
def test_x6_representations_are_recomputed_independently(z, box):
    """X6 (i)-(iv): every representation satisfies the theorem.

    The check is done here on the independent representation map, not on
    the certificate.
    """
    x, gap = 100000, 2
    surv = oracle_survivors(x, z, gap)
    om = oracle_omega_array(surv)
    om_map = {int(u): int(o) for u, o in zip(surv.tolist(), om.tolist())}
    tier = box_tier(z, box[3])
    p1 = least_prime_above(z)
    reps = oracle_factor_weight(surv, *box)
    for u, c in reps.items():
        assert c <= tier + 1                      # X6 (iv) / X9
        for m in range(box[0], box[1] + 1):
            if u % m == 0:
                n = u // m
                if box[2] <= n <= box[3]:
                    assert oracle_omega(m) == 1   # X6 (i)
                    assert om_map[u] == 1 + oracle_omega(n)
        if c >= 2:
            assert 3 <= om_map[u] <= tier + 1      # X6 (iii)


def test_x6_hand_anchor_u_19499():
    """X6/X7 hand anchor: u = 31*37*17 = 19499.

    The divisors of 19499 are 1, 17, 31, 37, 527, 629, 1147, 19499; the
    ones inside [30, 99] are 31 and 37, giving exactly the two
    representations (31, 629) and (37, 527) -- both inside
    [30, 99] x [300, 999].  Hence nu = 2 and Omega(u) = 3.
    """
    u = 31 * 37 * 17
    assert u == 19499
    assert sorted(d for d in range(1, u + 1) if u % d == 0) == \
        [1, 17, 31, 37, 527, 629, 1147, 19499]
    assert oracle_omega(u) == 3
    cert = omega_lock_certificate(np.array([u]), np.array([3]), 7,
                                  30, 99, 300, 999)
    assert cert["n_violations"] == 0
    assert cert["n_locked"] == 1
    assert cert["locked"][0]["nu"] == 2
    assert cert["locked"][0]["omega"] == 3
    assert cert["locked"][0]["odd"] == 1


def test_x6_hand_anchor_is_a_two_prime_counterexample_without_disjointness():
    """X8 hand anchor: u = 13*17 = 221 in the box [13,17] x [13,17].

    The two representations (13, 17) and (17, 13) give nu = 2 while
    Omega(u) = 2 < 3 -- the disjointness hypothesis is what forbids it.
    """
    u = 13 * 17
    assert oracle_omega(u) == 2
    cert = omega_lock_certificate(np.array([u]), np.array([2]), 7,
                                  13, 17, 13, 17)
    assert cert["conditions"]["violated"] == ["C2_disjoint_M2_lt_N1"]
    assert cert["n_locked"] == 1
    assert cert["n_violations"] >= 1


@pytest.mark.parametrize("z,box", [
    (7, (30, 99, 300, 999)),
    (7, (31, 120, 121, 1000)),
    (11, (30, 99, 300, 999)),
    (3, (6, 24, 25, 124)),
])
def test_x7_tier_two_box_locks_omega_to_three(z, box):
    """X7: in a tier-2 box every locked survivor has Omega = 3 exactly.

    Failure meaning: the tier-2 parity lock would be false.
    """
    x, gap = 100000, 2
    assert box_tier(z, box[3]) == 2
    surv = oracle_survivors(x, z, gap)
    om = oracle_omega_array(surv)
    cert = omega_lock_certificate(surv, om, z, *box)
    assert cert["n_violations"] == 0
    for entry in cert["locked"]:
        assert entry["omega"] == 3
        assert entry["odd"] == 1
    if cert["n_locked"]:
        assert cert["locked_odd_frac"] == 1.0


def test_x7_is_vacuous_when_the_locked_set_is_empty():
    """X7: an empty locked set is reported as such (no fake fraction).

    Failure meaning: the certificate would claim a parity lock where
    there is none.
    """
    x, z, gap, box = 100000, 50, 6, (30, 99, 300, 999)
    surv = oracle_survivors(x, z, gap)
    om = oracle_omega_array(surv)
    cert = omega_lock_certificate(surv, om, z, *box)
    assert cert["n_locked"] == 0
    assert cert["n_violations"] == 0


@pytest.mark.parametrize("z,box", [
    (7, (30, 99, 300, 999)),
    (11, (30, 99, 300, 999)),
    (30, (31, 200, 961, 5000)),
])
def test_x9_multiplicity_bound(z, box):
    """X9: nu <= t + 1 and nu >= r forces Omega(u) >= r.

    Failure meaning: the multiplicity bound (the generalised form of
    X6 (iv)) would be false.
    """
    x, gap = 100000, 2
    surv = oracle_survivors(x, z, gap)
    om = oracle_omega_array(surv)
    om_map = {int(u): int(o) for u, o in zip(surv.tolist(), om.tolist())}
    tier = box_tier(z, box[3])
    nu = oracle_factor_weight(surv, *box)
    for u, c in nu.items():
        assert c <= tier + 1
        if c >= 2:
            assert om_map[u] >= c


def test_x9_r_is_the_number_of_distinct_prime_divisors():
    """X9 (r >= 2 case): nu <= Omega(u) because the first factors are
    distinct prime divisors of u.

    Failure meaning: the bound nu <= Omega(u) would be violated, which
    would break the proof of X6 (iii).
    """
    x, z, gap, box = 100000, 7, 2, (30, 99, 300, 999)
    surv = oracle_survivors(x, z, gap)
    om = oracle_omega_array(surv)
    om_map = {int(u): int(o) for u, o in zip(surv.tolist(), om.tolist())}
    nu = oracle_factor_weight(surv, *box)
    for u, c in nu.items():
        assert c <= om_map[u]


# ---------------------------------------------------------------------------
# X8 -- every hypothesis of X6 is necessary
# ---------------------------------------------------------------------------

def test_x8_four_witnesses_each_drop_exactly_one_hypothesis():
    """X8: the four witnesses violate exactly one condition each.

    Failure meaning: either a hypothesis is not necessary, or the
    witness does not actually violate the conclusion.

    Scope note (old -> new, 2026-12-23): the earlier wording "all four
    hypotheses are necessary, each with a witness" was an overclaim.  The
    probe ``probe_c4.py`` showed that C4 (``N2 < p1^(t+1)``) cannot be
    violated inside the theorem's own parameterisation, because the tier
    ``t`` is *by definition* the smallest integer with that inequality.
    The corrected scope: C1, C2, C3 are non-definitional and each gets
    one witness; C4's necessity is a statement about a *fixed* tier and
    is witnessed by W_d (tier pinned), with the sharpness measured
    separately by ``fixed_tier_sharpness``.
    """
    rep = boundary_counterexamples(7, 2, 100000)
    names = [w["name"] for w in rep["witnesses"]]
    assert names == ["W_a_drop_disjointness", "W_b_drop_M1_ge_2",
                     "W_c_drop_M2_lt_p1_squared",
                     "W_d_drop_N2_lt_p1_tier_plus_1_fixed_tier"]
    for w in rep["witnesses"]:
        assert len(w["violated_conditions"]) == 1
        assert w["counterexample_ok"]
        assert w["nu"] >= 2
        assert len(w["other_conditions_hold"]) == 3
        # the conclusion of X6 (iii) fails for each witness
        tier = w["tier"]
        assert not (3 <= w["omega_u"] <= tier + 1)


def test_x8_witness_d_is_the_only_fixed_tier_witness():
    """X8: exactly one witness holds the tier fixed.

    Expected source: the scope refinement recorded in
    ``twinsieve.operators.boundary_counterexamples`` -- only W_d is a
    fixed-tier witness; the other three drop a *geometric* condition
    (C1/C2/C3) and are read with the natural (minimal) tier.

    Failure meaning: the scope refinement (C4 is definitional) would be
    wrong, or a geometric witness would have been mislabelled.
    """
    rep = boundary_counterexamples(7, 2, 100000)
    fixed = [w["name"] for w in rep["witnesses"] if w["tier_held_fixed"]]
    assert fixed == ["W_d_drop_N2_lt_p1_tier_plus_1_fixed_tier"]
    for w in rep["witnesses"]:
        if w["name"].startswith("W_d"):
            assert w["violated_conditions"] == ["C4_N2_lt_p1_tier_plus_1"]
        else:
            assert w["tier_held_fixed"] is False
            assert w["violated_conditions"][0] != "C4_N2_lt_p1_tier_plus_1"


def test_x8_witness_d_values_are_hand_checkable():
    """X8: the fixed-tier witness W_d is written out by hand.

    z = 3 gives p1 = 5; the four least primes above 3 are 5, 7, 11, 13,
    so ``u_d = 5*7*11*13 = 5005`` with ``Omega(u_d) = 4``.  The box is
    ``[5, 24] x [25, 5005]``; the four representations are
    ``(5, 1001), (7, 715), (11, 455), (13, 385)``.  The tier is pinned at
    ``t = 2``, so the conclusion of X6 (ii) would demand
    ``Omega(u_d) <= t + 1 = 3`` -- but ``Omega(u_d) = 4``.

    Expected source: hand arithmetic, not the implementation output.

    Scope: pins the numerical content of one witness; it does not prove
    that no smaller witness exists.
    """
    rep = boundary_counterexamples(3, 2, 100000)
    w = rep["witnesses"][3]
    assert w["name"].startswith("W_d")
    assert w["u"] == 5 * 7 * 11 * 13 == 5005
    assert w["omega_u"] == 4
    assert w["nu"] == 4
    assert w["tier"] == 2
    assert w["nu"] > w["tier"] + 1
    assert w["box"] == [5, 24, 25, 5005]
    assert sorted(tuple(r) for r in w["representations"]) == [
        (5, 1001), (7, 715), (11, 455), (13, 385)]


def test_x8_witness_representations_are_recomputed_independently():
    """X8: the multiplicities of the witnesses are recomputed here.

    Failure meaning: the witnesses would not be witnesses.
    """
    rep = boundary_counterexamples(7, 2, 100000)
    for w in rep["witnesses"]:
        M1, M2, N1, N2 = w["box"]
        reps = [(m, w["u"] // m) for m in range(M1, M2 + 1)
                if w["u"] % m == 0 and N1 <= w["u"] // m <= N2]
        assert len(reps) == w["nu"] >= 2
        assert sorted([list(r) for r in reps]) == sorted(w["representations"])


def test_x8_witness_values_are_hand_checkable():
    """X8: the witness integers are written out by hand.

    z = 7 gives p1 = 11; the two least primes above z are 11 and 13, so
    the first two witnesses use u = 11*13 = 143 with Omega = 2; the third
    witness is 11^7 with Omega = 7.
    """
    rep = boundary_counterexamples(7, 2, 100000)
    w = rep["witnesses"]
    assert w[0]["u"] == 11 * 13 == 143
    assert w[0]["omega_u"] == 2
    assert w[1]["u"] == 143
    assert w[2]["u"] == 11 ** 7
    assert w[2]["omega_u"] == 7


@pytest.mark.parametrize("box,violated", [
    ((13, 17, 13, 17), "C2_disjoint_M2_lt_N1"),
    ((1, 11, 13, 143), "C1_M1_ge_2"),
    ((121, 1331, 14641, 161051), "C3_M2_lt_p1_squared"),
])
def test_x8_conditions_are_detected(box, violated):
    """X8: the condition checker detects the broken hypothesis.

    Failure meaning: the sharpness argument would be unverifiable.
    """
    cond = disjoint_box_conditions(7, *box)
    assert cond["violated"] == [violated]
    assert not cond["all_met"]


@pytest.mark.parametrize("z,box,violated", [
    (7, (30, 100, 100, 999), "C2_disjoint_M2_lt_N1"),
    (7, (30, 121, 200, 999), "C3_M2_lt_p1_squared"),
    (3, (6, 25, 40, 124), "C3_M2_lt_p1_squared"),
])
def test_x8_conditions_equality_boundary_is_detected(z, box, violated):
    """X8 (equality boundary): the four hypotheses are **strict**, so the
    equalities ``M2 == N1`` and ``M2 == p1^2`` already break them.

    For z = 7 (p1 = 11): ``M2 == N1 == 100`` breaks C2, and
    ``M2 == p1^2 == 121`` breaks C3.  For z = 3 (p1 = 5): ``M2 == 25``
    breaks C3.

    Expected source: the strict inequalities in the docstring of
    ``twinsieve.operators.disjoint_box_conditions``.
    Scope: pins the equality case of two hypotheses only.
    """
    cond = disjoint_box_conditions(z, *box)
    assert cond["violated"] == [violated]
    assert not cond["all_met"]


def test_x8_admissible_box_has_no_violated_condition():
    """X8 (control): an admissible box violates nothing.

    Failure meaning: the condition checker is too weak.
    """
    cond = disjoint_box_conditions(7, 30, 99, 300, 999)
    assert cond["all_met"]
    assert cond["violated"] == []
    assert cond["tier"] == 2


# ---------------------------------------------------------------------------
# tier bookkeeping
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("z,N2,tier", [
    (7, 120, 1),
    (7, 999, 2),
    (7, 2000, 3),
    (3, 124, 2),
    (30, 999, 2),
])
def test_box_tier_values(z, N2, tier):
    """X6 bookkeeping: the tier is the largest t with N2 < p1^(t+1).

    Failure meaning: the hypothesis C4 would be checked against the
    wrong tier.
    """
    assert box_tier(z, N2) == tier
    p1 = least_prime_above(z)
    assert N2 < p1 ** (tier + 1)
    assert N2 >= p1 ** tier


@pytest.mark.parametrize("z,N2,tier", [
    (3, 25, 2),
    (7, 121, 2),
    (3, 125, 3),
])
def test_box_tier_equality_boundary_is_strict(z, N2, tier):
    """X6 bookkeeping (equality boundary): the tier ladder is **strict**.

    The tier is the largest ``t`` with ``N2 < p1^(t+1)``; the inequality is
    strict, so ``N2 == p1^(t+1)`` forces the tier one step further up.
    For z = 3 (p1 = 5): ``N2 = 25`` must give tier 2 (not 1), because
    ``25 < 5^2`` is false.

    Expected source: the definition in the docstring of
    ``twinsieve.operators.box_tier`` (largest t with ``N2 < p1^(t+1)``).
    Scope: pins the equality case of the tier ladder only; it does not
    test the ladder away from the boundary.
    """
    assert box_tier(z, N2) == tier


@pytest.mark.parametrize("z,p1", [(3, 5), (7, 11), (11, 13), (30, 31),
                                  (50, 53)])
def test_least_prime_above(z, p1):
    """X6 bookkeeping: p1 is the least prime above z.

    Failure meaning: the "smallest composite z-rough integer is p1^2"
    step of the proof would use the wrong scale.
    """
    assert least_prime_above(z) == p1
    assert all(p1 % d for d in range(2, int(math.isqrt(p1)) + 1))
    assert any(p1 % d == 0 for d in range(2, int(math.isqrt(p1)) + 1)) is False


# ---------------------------------------------------------------------------
# X10 / X11 -- observations, pinned for shape and consistency only
# ---------------------------------------------------------------------------

def test_x10_joint_shift_observation_shape():
    """X10: the joint observation is internally consistent.

    Failure meaning: the observation would be misread as a two-sided
    lock; the point of X10 is that it is *not* one.
    """
    x, z, gap = 50000, 7, 2
    surv = oracle_survivors(x, z, gap)
    om = oracle_omega_array(surv)
    rep = joint_shift_observation(surv, om, gap, 30, 99, 300, 999)
    assert rep["n_values"] == surv.size
    assert rep["n_locked_u"] >= 0
    assert rep["n_locked_both"] <= min(rep["n_locked_u"],
                                       rep["n_locked_shift"])
    nu_u = oracle_factor_weight(surv, 30, 99, 300, 999)
    nu_s = oracle_factor_weight(surv + gap, 30, 99, 300, 999)
    assert rep["n_locked_u"] == sum(1 for c in nu_u.values() if c >= 2)
    assert rep["n_locked_shift"] == sum(1 for c in nu_s.values() if c >= 2)


def test_x11_coverage_is_a_subset_of_the_omega3_layer():
    """X11: the covered set of a tier-2 box lies inside Omega = 3.

    Failure meaning: the Box-Packing input for a Buchstab-type
    subtraction would be unsound.
    """
    x, z, gap = 100000, 30, 2
    surv = oracle_survivors(x, z, gap)
    om = oracle_omega_array(surv)
    om_map = {int(u): int(o) for u, o in zip(surv.tolist(), om.tolist())}
    rep = omega3_box_coverage(surv, om, [(31, 200, 961, 5000)])
    nu = oracle_factor_weight(surv, 31, 200, 961, 5000)
    covered = set(u for u, c in nu.items() if c >= 2)
    assert rep["n_covered"] == len(covered)
    assert all(om_map[u] == 3 for u in covered)
    assert rep["coverage_omega3_frac"] <= 1.0


def test_x11_coverage_is_monotone_in_the_box_family():
    """X11: adding a box cannot reduce the covered set.

    Failure meaning: the coverage bookkeeping would be inconsistent.
    """
    x, z, gap = 100000, 30, 2
    surv = oracle_survivors(x, z, gap)
    om = oracle_omega_array(surv)
    one = omega3_box_coverage(surv, om, [(31, 200, 961, 5000)])
    two = omega3_box_coverage(surv, om, [(31, 200, 961, 5000),
                                         (31, 120, 121, 2000)])
    assert two["n_covered"] >= one["n_covered"]


# ---------------------------------------------------------------------------
# the top level scan
# ---------------------------------------------------------------------------

def test_operator_cluster_scan_runs_and_agrees():
    """X1-X11: the top level scan agrees with the individual functions.

    Failure meaning: the CLI would report something the library does not
    do.
    """
    x, z, gap = 20000, 7, 2
    scan = operator_cluster_scan(x, z, gap=gap, grids=[{"q": 11}],
                                 boxes=[(30, 99, 300, 999)],
                                 coverage_boxes=[(30, 99, 300, 999)])
    assert scan["config"]["n_survivors"] > 0
    assert len(scan["x1"]) == 1 and len(scan["x2"]) == 1 and len(scan["x3"]) == 1
    assert scan["x1"][0]["int_mismatches"] == 0
    assert scan["x1"][0]["phase_mismatches"] == 0
    assert scan["x4"][0]["identity_residual"] == 0
    assert scan["x6"][0]["n_violations"] == 0
    assert scan["x8"]["witnesses"][0]["counterexample_ok"]
    assert scan["x10"]["n_values"] > 0
    assert scan["x11"]["n_values"] > 0


def test_operator_cluster_scan_x8_is_independent_of_x():
    """X8: the witnesses do not depend on the sieve range.

    Failure meaning: a witness would be an artefact of the grid rather
    than a structural fact.
    """
    a = boundary_counterexamples(7, 2, 10000)
    b = boundary_counterexamples(7, 2, 100000)
    assert [w["u"] for w in a["witnesses"]] == [w["u"] for w in b["witnesses"]]
    assert [w["nu"] for w in a["witnesses"]] == [w["nu"] for w in b["witnesses"]]


# ---------------------------------------------------------------------------
# X8 (scope refinement) -- C4 is definitional; the tier inequality is sharp
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("z,box", [
    (3, (5, 24, 25, 124)),
    (3, (6, 24, 25, 124)),
    (7, (11, 120, 121, 1330)),
    (7, (30, 99, 300, 999)),
    (11, (30, 99, 300, 999)),
])
def test_x8_c4_is_entailed_by_the_minimality_of_the_tier(z, box):
    """X8: inside the theorem's own parameterisation C4 cannot be violated.

    The tier ``t`` is the *smallest* integer with ``N2 < p1^(t+1)``, so the
    inequality holds by definition; the bound of X6 (i)-(iv) also holds on
    every covered survivor.

    Expected source: the definition of the tier
    (``twinsieve.operators.box_tier``) and the elementary proof that a
    z-rough ``n <= N2`` has ``Omega(n) <= t``.

    Scope: this pins the *entailment* and the bound on the listed boxes; it
    does not prove the bound in general (the proof is in the module
    docstring) and it does not say that C4 is useless -- see the
    fixed-tier sharpness test below.
    """
    scan = tier_entailment_scan(z, *box)
    assert scan["c4_holds"] is True
    assert scan["tier_is_minimal"] is True
    assert scan["tier"] == scan["minimal_tier"]
    assert scan["c4_entailed_by_minimality"] is True
    assert scan["n_violations"] == 0
    assert scan["violations"] == []
    assert scan["max_omega"] <= scan["tier"] + 1
    assert scan["max_nu"] <= scan["tier"] + 1
    assert scan["n_zrough_covered"] > 0


@pytest.mark.parametrize("tier,threshold,first_break", [
    (2, 125, 175),
    (3, 625, 875),
])
def test_x8_fixed_tier_sharpness_breaks_just_above_the_threshold(tier,
                                                                 threshold,
                                                                 first_break):
    """X8: the tier inequality is not slack -- it breaks just above it.

    With the tier **pinned** at ``t``, the box ``[p1, p1^2-1] x [p1^2, N2]``
    keeps X6 (ii) (``Omega(u) <= t + 1``) until ``N2`` passes the threshold
    ``p1^(t+1)``; the first ``N2`` at which it fails is measured here.

    Expected source: the thresholds are ``5^(t+1)`` for ``z = 3`` (``p1 = 5``)
    and the first breaks were obtained from the independent scan in
    ``twinsieve.operators.fixed_tier_sharpness`` (cross-checked by the
    hand arithmetic of the witness ``u = 875 = 5^3 * 7`` for tier 2 and
    ``u = 4375 = 5^4 * 7`` for tier 3).

    Scope: quantitative for ``z = 3`` and the two tiers listed; it does not
    claim the first break is the same for other ``z``.
    """
    out = fixed_tier_sharpness(3, tier)
    assert out["c4_threshold"] == threshold
    fb = out["first_break"]
    assert fb is not None
    assert fb["N2"] == first_break
    assert fb["N2"] > threshold
    assert fb["omega"] > tier + 1
    assert out["bound_holds_upto_N2"] == fb["N2"] - 1
    assert out["threshold_exceeded_by"] == fb["N2"] - threshold


def test_x8_fixed_tier_sharpness_is_below_the_next_tier():
    """X8 (cross-check): the fixed-tier break happens *before* the next tier.

    For ``z = 3`` the tier-2 threshold is ``p1^3 = 125`` and the first
    break is at ``N2 = 175``; the tier-3 threshold is ``p1^4 = 625`` and
    the first break is at ``N2 = 875``.  Both breaks are strictly above
    their own threshold -- the inequality fails as soon as it is violated,
    it does not stay true by accident -- and the tier-2 break happens
    below the tier-3 threshold, so the two tiers are not conflated.

    Expected source: hand arithmetic on ``5^k``; the break values come from
    the independent scan.
    """
    t2 = fixed_tier_sharpness(3, 2)
    t3 = fixed_tier_sharpness(3, 3)
    assert t2["first_break"]["N2"] > t2["c4_threshold"] == 5 ** 3
    assert t3["first_break"]["N2"] > t3["c4_threshold"] == 5 ** 4
    assert t2["first_break"]["N2"] < t3["c4_threshold"]
    assert t3["first_break"]["N2"] > t2["first_break"]["N2"]
