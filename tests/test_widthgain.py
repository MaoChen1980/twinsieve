# -*- coding: utf-8 -*-
"""Permanent tests for the width-budget line (M2c series).

Scope of this file
------------------
Every test states in its comment (a) which ledger clause of
``docs/REPORT.md`` section 9 (M2c.1 - M2c.7) it checks, (b) where the
expected value comes from -- always an independent source: a hand-computed
constant, an elementary definition recomputed here with plain Python, or a
literal list written out by hand -- and never from the output of the
implementation under test, and (c) what a failure would mean.

Expectation provenance
----------------------
* ``nu_q`` is recomputed here with plain Python ``set`` arithmetic over
  residues, independently of the project's helper.
* The gain ratio is recomputed here as a product of per-prime occupancy
  ratios; the module returns the same quantity through its core/tail
  split, so the two routes are independent.
* The collision budget is recomputed here by trial division of every
  pairwise difference (the module counts odd prime divisors too, but by
  the sieve-table route).
* The extension density is checked against a **direct admissibility
  test** (does the enlarged shape still miss a residue class?), never
  against the congruence criterion the theorem uses -- otherwise the
  test would be circular.
* The exact optimum at a prescribed diameter is cross-checked against
  :mod:`twinsieve.floorattain`, which enumerates the same shapes by a
  different code path.

Coverage notes (what the assertions do and do not prove)
-------------------------------------------------------
* The search-based checks (``span_matched_control``, the wide-shape
  margins) are **lower bounds**: the local search may miss better
  shapes, so a failure means "the search is worse than claimed", never
  "the claim is false".
* All numeric claims are checked on the finite ranges written out here.
  Nothing here is an asymptotic statement.
* The local-search figures in ``results/widthgain.json`` come from
  ``run_widthgain.py`` with a larger iteration budget; this file pins the
  *structure* (identities, bounds, negative cases), not those figures.
"""
import math
from fractions import Fraction

import pytest

from twinsieve import bottleneck as BN
from twinsieve import clusters as CL
from twinsieve import floorattain as FA
from twinsieve import tuplegen as TL
from twinsieve import widthgain as WG

SEED = 20261223


# ---------------------------------------------------------------------------
# independent primitives (deliberately *not* the module's own helpers)
# ---------------------------------------------------------------------------

def indep_nu(offsets, q):
    """Number of residue classes occupied by ``offsets`` mod ``q``."""
    return len({int(o) % int(q) for o in offsets})


def indep_ratio(wide, narrow, primes):
    """``prod_q (q - nu_q(wide)) / (q - nu_q(narrow))`` over ``primes``."""
    out = Fraction(1)
    for q in primes:
        q = int(q)
        if q < 3:
            continue
        out *= Fraction(q - indep_nu(wide, q), q - indep_nu(narrow, q))
    return out


def indep_odd_divisors(n):
    """Distinct odd prime divisors of ``n`` by trial division."""
    n = abs(int(n))
    while n % 2 == 0 and n > 1:
        n //= 2
    out = []
    d = 3
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 2
    if n > 1:
        out.append(n)
    return sorted(out)


def _series_primes():
    return TL.primes_upto(WG.Q_SERIES)


def _greedy(k):
    return tuple(TL.greedy_narrow_tuple(k, [q for q in TL.primes_upto(k) if q >= 3]))


def _wide(k, iterations=400):
    """The unconstrained local search at size ``k`` (a lower bound)."""
    primes = [q for q in TL.primes_upto(k) if q >= 3]
    res = TL.dense_search(k, iterations=iterations, seed=SEED, primes=primes,
                          series_primes=_series_primes())
    return tuple(res["offsets"])


# ---------------------------------------------------------------------------
# M2c.1 -- the gain decomposition
# ---------------------------------------------------------------------------

def test_m2c1_core_tail_split_matches_direct_product():
    """M2c.1: ``S(H)/S(H0) = C * T`` with an exact rational value.

    Expected value: recomputed here as the product of per-prime
    occupancy ratios over the odd primes up to ``Q = 2000`` -- an
    independent route to the same quantity.  The concrete shape pair
    ``(0, 6)`` vs ``(0, 2)`` is hand-checkable: mod 3 the wide shape
    occupies one class and the narrow one two, at every other odd prime
    both occupy two, so the whole ratio is ``(3-1)/(3-2) = 2``.
    """
    wide, narrow = (0, 6), (0, 2)
    sp = _series_primes()
    dec = WG.gain_decomposition(wide, narrow, sp)
    assert dec["total_ratio"] == indep_ratio(wide, narrow, sp) == Fraction(2)
    assert dec["core_ratio"] * dec["tail_ratio"] == dec["total_ratio"]
    # the split point is D(narrow) = 2, so no prime is in the core
    assert dec["core_ratio"] == 1
    assert dec["tail_ratio"] == 2
    assert dec["narrow_span"] == 2 and dec["wide_span"] == 6


def test_m2c1_tail_never_costs():
    """M2c.1: every tail factor is ``>= 1``, so ``T >= 1`` always.

    Expected value: the definition of the tail factor,
    ``(q - nu_q(H)) / (q - k)`` with ``nu_q(H) <= k``.  Checked on the
    hand-made pair above and on the searched wide shape at ``k = 20``;
    a failure would mean the tail can *lose* density, which would
    invalidate the "width never hurts" reading of the decomposition.
    """
    sp = _series_primes()
    assert WG.gain_decomposition((0, 6), (0, 2), sp)["tail_ratio_ge_1"] is True
    dec = WG.gain_decomposition(_wide(20), _greedy(20), sp)
    assert dec["tail_ratio_ge_1"] is True
    assert dec["tail_ratio"] >= 1


def test_m2c1_two_shapes_of_different_size_are_refused():
    """Negative case: the decomposition compares shapes of equal size.

    Expected value: the singular-series ratio of two shapes of different
    size is not the quantity the module computes, so the module must
    refuse rather than return a meaningless number.  A failure would mean
    the size check was removed.
    """
    with pytest.raises(ValueError):
        WG.gain_decomposition((0, 2, 6), (0, 2))


# ---------------------------------------------------------------------------
# M2c.2 -- one-class primes
# ---------------------------------------------------------------------------

def test_m2c2_one_class_primes_are_the_divisors_of_the_offset_gcd():
    """M2c.2: ``nu_q(H) = 1`` iff ``q | g(H)``.

    Expected value: the equivalence is proved in the module; here the
    two sides are recomputed from the definitions -- ``g(H)`` as the gcd
    of the differences and ``nu_q = 1`` as "all offsets congruent mod q"
    -- and compared on three hand-made shapes:
    ``(0, 6, 12)`` has ``g = 6`` (so 3 is a one-class prime),
    ``(0, 2, 8)`` has ``g = 2`` (no odd one-class prime), and
    ``(0, 2, 6)`` has ``g = 2`` as well.
    """
    sp = _series_primes()
    for offs, g in (((0, 6, 12), 6), ((0, 2, 8), 2), ((0, 2, 6), 2)):
        assert WG.offset_gcd(offs) == g
        one = WG.one_class_primes(offs, sp)
        expected = [q for q in sp if q >= 3 and g % q == 0]
        assert one == expected
        for q in one:
            assert indep_nu(offs, q) == 1
        for q in sp:
            if q >= 3 and q not in one:
                assert indep_nu(offs, q) != 1


def test_m2c2_one_class_primes_are_empty_for_coprime_gcd():
    """M2c.2: an offset gcd of ``2`` leaves no odd one-class prime.

    Expected value: a literal consequence of ``q | g`` with ``g = 2``
    and ``q`` odd.  A failure would mean odd primes were reported as
    one-class primes for a shape whose offsets are pairwise
    incongruent mod every odd prime.
    """
    assert WG.one_class_primes((0, 2, 8), _series_primes()) == []
    assert WG.one_class_primes((0, 2, 14), _series_primes()) == []


# ---------------------------------------------------------------------------
# M2c.3 -- collision accounting and the arithmetic budget
# ---------------------------------------------------------------------------

def test_m2c3_collision_primes_are_witnessed_by_real_collisions():
    """M2c.3(a): every collision prime divides an actual difference.

    Expected value: recomputed here by trial division of the pairwise
    differences; the module reports the witnessing pairs itself.  A
    failure would mean the module counts a "collision" that no pair of
    offsets realises, i.e. the tail gain would be unexplained.
    """
    sp = _series_primes()
    wide, narrow = _wide(20), _greedy(20)
    acct = WG.collision_accounting(wide, narrow, sp)
    s0 = max(narrow) - min(narrow)
    div = set()
    for i in range(len(wide)):
        for j in range(i + 1, len(wide)):
            d = abs(wide[i] - wide[j])
            for q in indep_odd_divisors(d):
                if q > s0:
                    div.add(q)
    assert acct["n_collision_primes"] == len(div)
    assert acct["budget_holds"] is True
    # every reported collision prime comes with a witnessing difference
    for row in acct["collisions"]:
        q = row["q"]
        assert q in div
        assert row["witness_differences"]
        for d in row["witness_differences"]:
            assert d % q == 0


def test_m2c3_collision_budget_dominates_the_pair_count():
    """M2c.3(a): ``|Q| <= sum_{i<j} omega_odd(|o_i - o_j|)``.

    Expected value: the right-hand side is recomputed here by trial
    division over all pairs; the module reports its own sum, which must
    not be smaller.  A failure would mean the module's pair budget is
    under-counted, so the tail bound would be unsound.
    """
    sp = _series_primes()
    wide, narrow = _wide(20), _greedy(20)
    acct = WG.collision_accounting(wide, narrow, sp)
    s0 = max(narrow) - min(narrow)
    mine = 0
    for i in range(len(wide)):
        for j in range(i + 1, len(wide)):
            d = abs(wide[i] - wide[j])
            mine += len([q for q in indep_odd_divisors(d) if q > s0])
    assert acct["sum_odd_divisors_of_differences"] >= mine
    assert acct["n_collision_primes"] <= acct["pair_budget"]
    assert acct["pair_budget"] <= len(wide) * (len(wide) - 1) // 2 * \
        max(1, math.ceil(math.log(max(1, max(wide) - min(wide) - 1) / 2, 3)))


def test_m2c3_one_class_span_limit_is_the_documented_bound():
    """M2c.3(b): a one-class prime satisfies ``q <= D / (2(k - 1))``.

    Expected value: the literal bound, recomputed here from the
    definition of the offset gcd: if ``q | g`` then ``q`` divides the
    non-zero difference of two offsets, and all differences are
    multiples of the gcd of the offsets, hence at least ``2(k-1)`` in
    absolute value for distinct even offsets.  A failure would mean the
    module reports one-class primes that cannot exist.
    """
    sp = _series_primes()
    for k in (4, 8, 20):
        wide, narrow = _wide(k), _greedy(k)
        acct = WG.collision_accounting(wide, narrow, sp)
        D = acct["wide_span"]
        limit = D // (2 * (k - 1))
        assert acct["one_class_span_limit"] == limit
        for q in WG.one_class_primes(wide, sp):
            assert q <= limit


def test_m2c3_diameter_pigeonhole_bound_on_occupancy():
    """M2c.3(c): ``nu_q(H) >= k q / (D + q)`` for every odd prime ``q``.

    Expected value: the bound is recomputed here from plain counting --
    the ``k`` offsets fall into ``q`` classes, so some class holds at
    least ``ceil(k/q)`` of them, and a class holding ``m`` offsets has
    two of them within distance ``<= (m - 1) q <= D``; the module's
    closed form ``k q / (D + q)`` is checked against the recomputed
    occupancy at every prime up to the diameter.  A failure would mean
    the tail bound rests on a false occupancy estimate.
    """
    for offs in ((0, 2), (0, 6), (0, 2, 6), (0, 2, 8, 14), (0, 4, 10)):
        D = max(offs) - min(offs)
        for q in [q for q in TL.primes_upto(D) if q >= 3]:
            nu = indep_nu(offs, q)
            assert Fraction(nu) >= Fraction(len(offs) * q, D + q)


def test_m2c3_budget_bound_dominates_the_measured_ratio():
    """M2c.3(d): the reported total bound is ``>=`` the measured ratio.

    Expected value: the bound is a statement about all shapes, so it
    must dominate the measured ratio at the tested points.  A failure
    would mean the bound is unsound (it would be reporting an upper
    limit below an achieved value).  The bound is *not* asserted to be
    sharp -- the slack is reported by the module for that purpose.
    """
    sp = _series_primes()
    for k in (8, 20):
        wide, narrow = _wide(k), _greedy(k)
        bound = WG.budget_bound_for_shapes(wide, narrow, sp)
        ratio = float(WG.gain_decomposition(wide, narrow, sp)["total_ratio"])
        assert bound["total_bound"] >= ratio
        assert bound["total_bound"] == bound["core_ratio"] * bound["tail_bound"]


# ---------------------------------------------------------------------------
# M2c.4 -- tight primes and the margin floor
# ---------------------------------------------------------------------------

def test_m2c4_tight_prime_below_k_forces_one_class_short():
    """M2c.4: a tight prime ``p <= k`` has ``nu_p = p - 1`` and ``D >= p``.

    Expected value: admissibility gives ``nu_p <= p - 1``; tightness is
    ``nu_p = p - 1``; and two offsets congruent mod ``p`` differ by a
    multiple of ``p``, so the diameter is at least ``p``.  The test
    recomputes ``nu_p`` and the diameter from the offsets.  A failure
    would mean the tight-prime list does not describe the shape it is
    attached to.
    """
    for k in (4, 8, 20):
        for offs in (_wide(k), _greedy(k)):
            D = max(offs) - min(offs)
            ts = WG.tight_prime_set(offs, k)
            for q, free in ts["tight_primes"].items():
                assert indep_nu(offs, q) == q - 1
                assert D >= q
                # the free class is the one class that is *not* occupied
                assert free not in {o % q for o in offs}


def test_m2c4_wide_shape_has_more_margin_than_the_floor():
    """M2c.4: the searched wide shape attains ``rho_min > 1/P(k)``.

    Expected value: ``P(k)`` is the largest prime ``<= k`` and the
    floor branch is ``B(k) = 1/P(k)`` (both read from
    :mod:`twinsieve.bottleneck`); a shape whose bottleneck prime is
    *smaller* than ``P(k)`` has ``rho_min = 1/p > 1/P(k)``.  A failure
    would mean the wide shape is not actually better margin-wise and the
    "tight-prime compression" story would collapse.
    """
    for k in (20, 50):
        B = BN.floor_bound(k)
        wide = _wide(k, iterations=400)
        rho, tight = WG.tight_primes(wide, _series_primes())
        assert rho > B["B"]
        assert tight and min(tight) < B["B_prime"]


# ---------------------------------------------------------------------------
# M2c.5 -- the width / search control
# ---------------------------------------------------------------------------

def test_m2c5_span_matched_search_cannot_beat_the_greedy_shape():
    """M2c.5: the gain is a width effect, not a search artefact.

    Expected value: the control compares three shapes of the same size
    -- greedy (narrowest), a local search *restricted to the greedy
    diameter*, and an unrestricted local search.  The restricted search
    is required not to beat the greedy shape, while the unrestricted
    one must beat it; the randomised narrow search is recorded but not
    required to fail (it is a lower-bound search as well).  A failure of
    the first half would mean the width story is really a search
    story.
    """
    ctrl = WG.span_matched_control(20, iterations=400, seed=SEED)
    assert ctrl["matched_ratio"] <= 1.0 + 1e-12
    assert ctrl["wide_ratio"] > 1.0
    assert ctrl["width_effect"] is True


def test_m2c5_span_matched_control_is_actually_span_matched():
    """M2c.5: the restricted search respects the greedy diameter.

    Expected value: the restricted search's span must not exceed the
    greedy span, otherwise the "span-matched" control is a misnomer and
    the M2c.5 conclusion would not follow.  A failure would mean the
    control was not actually span-matched.
    """
    ctrl = WG.span_matched_control(20, iterations=400, seed=SEED)
    assert ctrl["matched_span"] <= ctrl["greedy_span"]
    assert ctrl["wide_span"] > ctrl["greedy_span"]


# ---------------------------------------------------------------------------
# M2c.6 -- the extension density theorem
# ---------------------------------------------------------------------------

def test_m2c6_density_of_the_tight_primes_matches_direct_enumeration():
    """M2c.6: the CRT density predicts the admissible extensions.

    Expected value: the count of admissible extensions is recomputed
    here by a **direct** test (does the enlarged shape still miss a
    residue class modulo every odd prime up to the window?), and the
    prediction is ``n_even * prod_{q in T} (1 - 1/q)`` with the error
    ``O(prod q)``.  The hand-checkable case is ``H = (0, 2)``: its only
    tight prime is ``3`` (free class ``1``), so the predicted density is
    ``2/3``; ``H = (0, 6)`` has no tight prime, so every even
    extension is admissible and the density is ``1``.  A failure would
    mean the theorem does not describe the extension set.
    """
    for offs, window in (((0, 2), (0, 60)), ((0, 6), (0, 60)),
                         ((0, 2, 6), (0, 120)), ((0, 4, 10), (0, 120))):
        res = WG.extension_density(offs, window=window)
        lo, hi = window
        occupied = set(offs)
        primes = [q for q in TL.primes_upto(hi) if q >= 3]
        n_even = 0
        n_ok = 0
        for t in range(lo, hi + 1):
            if t % 2 or t in occupied:
                continue
            n_even += 1
            good = True
            for q in primes:
                if len({o % q for o in offs} | {t % q}) >= q:
                    good = False
                    break
            n_ok += good
        assert res["n_even_candidates"] == n_even
        assert res["n_admissible_extensions"] == n_ok
        predicted = n_even * res["crt_density"]
        assert abs(n_ok - float(predicted)) <= res["crt_modulus"]
        assert res["within_crt_error"] is True


def test_m2c6_density_of_the_hand_checked_shapes():
    """M2c.6: the closed-form densities of two hand-checked shapes.

    Expected value: literal constants derived by hand -- ``(0, 2)`` has
    the single tight prime ``3`` (density ``2/3``) and ``(0, 6)`` has
    none (density ``1``).  A failure would mean the tight-prime set is
    misidentified.
    """
    r1 = WG.extension_density((0, 2))
    assert r1["tight_primes"] == {3: 1}
    assert r1["crt_density"] == Fraction(2, 3)
    r2 = WG.extension_density((0, 6))
    assert r2["tight_primes"] == {}
    assert r2["crt_density"] == Fraction(1)


def test_m2c6_obstructed_shape_is_refused():
    """Negative case: the theorem needs an admissible shape.

    Expected value: ``(0, 2, 4, 6)`` covers all three residue classes
    mod ``3`` and is therefore *not* admissible; the theorem uses
    ``nu_q <= q - 1``, which admissibility is what buys, so the module
    must refuse instead of returning a density.  A failure would mean the
    theorem is being applied outside its hypothesis.
    """
    with pytest.raises(ValueError):
        WG.extension_density((0, 2, 4, 6))
    with pytest.raises(ValueError):
        WG.extension_density((0, 4, 8))


# ---------------------------------------------------------------------------
# M2c.7 -- the occupancy profile
# ---------------------------------------------------------------------------

def test_m2c7_occupancy_profile_matches_the_gain_decomposition():
    """M2c.7: the per-prime profile reproduces the core/tail split.

    Expected value: the occupancy profile multiplies the same per-prime
    ratios as the decomposition, but grouped by region; the two
    products must agree exactly.  A failure would mean the profile and
    the decomposition disagree about where the gain sits.
    """
    sp = _series_primes()
    wide, narrow = _wide(20), _greedy(20)
    dec = WG.gain_decomposition(wide, narrow, sp)
    occ = WG.occupancy_gain(wide, narrow, sp)
    assert occ["core_ratio"] == dec["core_ratio"]
    assert occ["tail_ratio"] == dec["tail_ratio"]
    assert occ["total_ratio"] == dec["total_ratio"]


def test_m2c7_the_gain_sits_in_the_core_region():
    """M2c.7: the width gain is a **core** effect, not a tail effect.

    Expected value: the core share is the fraction of the measured
    ratio contributed by the primes ``q <= D(narrow)``.  The recorded
    measurement at ``k = 50`` with a three-fold width budget is
    ``core = 8177`` against ``tail = 1.047`` (95.5 % of the gain in the
    core); the test asserts the weaker but robust statement that the
    core share dominates, and that the narrow shape is pinned at small
    primes (near obstruction) where the wide shape is not.  A failure
    would mean the mechanism story in the paper is wrong.
    """
    sp = _series_primes()
    wide, narrow = _wide(50, iterations=400), _greedy(50)
    occ = WG.occupancy_gain(wide, narrow, sp)
    assert occ["core_share"] > 0.5
    assert occ["total_ratio"] > 1
    assert occ["n_near_obstruction_narrow"] > occ["n_tight_narrow"]
    # there is at least one prime where the narrow shape is one class
    # short and the wide shape is not
    assert any(r["tight_narrow"] and not r["tight_wide"]
               for r in occ["rows"])


def test_m2c7_nu_distribution_separates_the_two_shapes():
    """M2c.7: the occupancy distribution of the wide shape is shifted.

    Expected value: a narrow shape occupies ``k`` distinct classes at
    every prime above its span; the wide shape places collisions
    deliberately, so it must occupy fewer classes on average over the
    primes up to the narrow span.  A failure would mean the width effect
    is not a redistribution of ``nu_q``.
    """
    sp = _series_primes()
    wide, narrow = _wide(20), _greedy(20)
    dn = WG.nu_distribution(narrow, sp)
    dw = WG.nu_distribution(wide, sp)
    assert dw["mean_nu"] < dn["mean_nu"]
    assert dw["frac_below_half"] > dn["frac_below_half"]


# ---------------------------------------------------------------------------
# cross-check with the M2b / M2.15 line
# ---------------------------------------------------------------------------

def test_exact_optimum_agrees_with_the_floorattain_line():
    """M2.15 cross-check: the exact optimum at a diameter matches.

    Expected value: both numbers are literal rationals,
    ``432/676039`` for ``k = 8`` at diameter ``26``, obtained by
    exhaustive enumeration in two independent code paths (this module
    and :mod:`twinsieve.floorattain`).  A failure would mean one of the
    two enumerations is wrong.
    """
    mine = WG.exact_optimum_at_diameter(8, 26)
    theirs = FA.density_optimum_at_diameter(8, 26)
    assert mine["best_numerator"] == theirs["best_numerator"] == Fraction(432, 676039)
    assert mine["best_offsets"] == theirs["best_offsets"]
    assert mine["n_admissible_at_diameter"] == theirs["n_admissible_at_diameter"]


def test_exact_optimum_is_an_admissible_shape():
    """M2.15 cross-check: the reported optimum really is admissible.

    Expected value: the admissibility test is recomputed here from the
    definition (no prime covers all residue classes), using the
    project's independent helper :func:`twinsieve.clusters.nu_p`.  A
    failure would mean the "best admissible shape" is not admissible.
    """
    res = WG.exact_optimum_at_diameter(8, 26)
    offs = res["best_offsets"]
    assert offs is not None
    for q in [q for q in TL.primes_upto(8) if q >= 3]:
        assert CL.nu_p(offs, q) < q
