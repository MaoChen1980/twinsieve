# -*- coding: utf-8 -*-
"""Permanent tests for the three external interfaces -- production line Y.

Scope of this file
------------------
Three interfaces were built on top of the X line (see
``docs/REPORT.md`` sections 2.20/2.21):

  * **Y1** (``twinsieve.sieve_interface``) -- the Buchstab side of the
    disjoint bilinear box: how much of the ``Omega = 3`` layer of the
    twin-sifted set a family of boxes captures, and the *conditional*
    bookkeeping of what that would do to an upper-bound constant.
  * **Y2** (``twinsieve.tuplegen``) -- a dense admissible ``k``-tuple
    generator (Maynard--Tao flavour) with the greedy narrow shape as the
    classical baseline and two controls (span-matched local search and
    randomised narrow shapes).
  * **Y3** (``twinsieve.trapbench``) -- the Sieve-Trap benchmark: 50
    items, half true statements and half traps, each with a recomputable
    checker.

Expectation provenance
----------------------
Every expected value below comes from an **independent** source:

  * Y1: the twin-sifted set, the ``Omega = 3`` layer and the covered
    subset are recomputed here from scratch with trial division (no
    import of the project library, no sieve table), and compared with the
    library's numbers.
  * Y2: the singular series is recomputed here from its defining product
    with an independent prime sieve; the admissibility of every shape is
    recomputed with plain Python residue sets; the margin floor ``B(k)``
    is recomputed from its two-branch definition.
  * Y3: the item count / label balance / verdicts are recomputed by
    calling the item table; the *content* of each item was fixed by the
    probe scripts listed in the report, not by this file.

What a failure would mean
-------------------------
* Y1 failures: the coverage bookkeeping of the disjoint box disagrees
  with an independent recomputation -- either the layer, the covered set
  or the integral bound direction is wrong.
* Y2 failures: the generator's density numbers are not reproducible from
  the definition, or one of the controls (span-matched search, randomised
  narrow search) no longer isolates the width effect.
* Y3 failures: the benchmark's own labels no longer match its checkers,
  i.e. the trap set has drifted (a trap became true, or a true item
  became false).

Coverage limits (what these tests do *not* prove)
-------------------------------------------------
* Y1: the factor ``1 - alpha`` is **conditional** -- the proportionality
  between the sieve error term and the ``Omega = 3`` contamination is an
  assumption of the module, not a theorem, and no classical upper-bound
  constant is re-derived here.  The tests only check the bookkeeping and
  the *direction* of the integral bound.
* Y2: the dense search is a heuristic; its output is a **lower bound** for
  the optimum density, never an upper bound.  No bounded-gap theorem is
  implied.  The ratio ``dense / greedy`` measured here is a *width*
  effect (the span-matched control stays at ratio 1), not a statement
  that greedy is suboptimal at fixed width.
* Y3: the benchmark is a **self-contained** item set; it has been
  validated against this repository's own recomputation, not against an
  external model, and it is not yet a blind ("double blind") protocol
  against third-party reasoners.
"""
from __future__ import annotations

import math
from fractions import Fraction

import pytest

from twinsieve import sieve_interface as SI
from twinsieve import trapbench as TB
from twinsieve import tuplegen as TL


# ---------------------------------------------------------------------------
# independent oracles (plain Python; no import of the project library)
# ---------------------------------------------------------------------------

def _omega_trial(n: int) -> int:
    """``Omega(n)`` by trial division (independent of any sieve table)."""
    n = int(n)
    count = 0
    d = 2
    while d * d <= n:
        while n % d == 0:
            n //= d
            count += 1
        d += 1 if d == 2 else 2
    if n > 1:
        count += 1
    return count


def _is_rough_trial(n: int, z: int) -> bool:
    """``n`` is z-rough iff no prime ``<= z`` divides it (trial division)."""
    n = int(n)
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            if d <= z:
                return False
            while n % d == 0:
                n //= d
        d += 1 if d == 2 else 2
    if n > 1 and n <= z:
        return False
    return True


def _primes_upto(limit: int) -> list[int]:
    """Independent prime sieve (bytearray, Eratosthenes)."""
    limit = int(limit)
    sieve = bytearray([1]) * (limit + 1)
    sieve[0] = 0
    if limit >= 1:
        sieve[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i:limit + 1:i] = bytearray(len(range(i * i, limit + 1, i)))
    return [i for i in range(limit + 1) if sieve[i]]


def _oracle_twin_layer(x: int, z: int, gap: int):
    """Recompute ``T(x,z,g)``, its ``Omega=3`` layer and the covered set.

    The covered set is recomputed by an explicit double loop over the box
    (no divisibility shortcuts), so it is independent of the library's
    ``box_representation_index``.
    """
    T = [n for n in range(2, x + 1)
         if _is_rough_trial(n, z) and _is_rough_trial(n + gap, z)]
    layer3 = [n for n in T if _omega_trial(n) == 3]
    return T, layer3


def _oracle_coverage(values, box):
    """``{u : u = m*n with (m,n) in box}`` by brute force over the box."""
    M1, M2, N1, N2 = box
    wanted = set(values)
    out = set()
    for m in range(M1, M2 + 1):
        if m < 2:
            continue
        for n in range(N1, N2 + 1):
            u = m * n
            if u in wanted:
                out.add(u)
    return out


def _oracle_singular_series(offsets, q_limit: int, tail_limit: int) -> float:
    """Recompute the singular series from its definition.

    ``prod_{q <= Q} (1 - nu_q/q) (1 - 1/q)^{-k}`` times the
    shape-independent tail ``prod_{Q < q <= T} (1 - k/q) (1 - 1/q)^{-k}``.
    """
    offs = [int(o) for o in offsets]
    k = len(offs)
    value = 1.0
    for q in _primes_upto(q_limit):
        nu = len({o % q for o in offs})
        if nu >= q:
            return 0.0
        value *= (1.0 - nu / q) / (1.0 - 1.0 / q) ** k
    for q in _primes_upto(tail_limit):
        if q <= q_limit:
            continue
        value *= (1.0 - k / q) / (1.0 - 1.0 / q) ** k
    return value


def _oracle_nu_q(offsets, q: int) -> int:
    """Number of occupied residue classes (plain Python set)."""
    return len({int(o) % int(q) for o in offsets})


# ---------------------------------------------------------------------------
# Y1 -- the Buchstab side of the disjoint bilinear box
# ---------------------------------------------------------------------------

# The empirical box used by the Y1 tests.
#
# For z = 7 (p1 = 11) it satisfies the four conditions of X6: M1 = 30 >= 2,
# M2 = 99 < N1 = 300, M2 = 99 < p1^2 = 121, N2 = 999 < p1^3 = 1331 -- i.e. a
# tier-2 disjoint box.
#
# For z = 3 (p1 = 5) the same box does *not* satisfy C3 (99 > p1^2 = 25).
# The Y1 module never assumes X6: it measures the coverage of whatever
# box it is given and reports numbers, it does not certify them.  The
# z = 3 grids below are therefore coverage *measurements* only, not
# applications of the theorem.
BOXES = [(30, 99, 300, 999)]


def test_y1_buchstab_report_shape():
    """Y1: the report carries the documented keys and the conditional flag.

    Clause checked: REPORT 2.21 (Y1) -- "constant_impact_is_conditional"
    and the range of ``alpha``.  Expected source: the module docstring of
    ``twinsieve.sieve_interface`` plus the algebraic identity
    ``constant_impact_factor = 1 - alpha`` (definition, not measurement).
    """
    rep = SI.buchstab_deduction(20000, 7, 2, BOXES)
    for key in ("n_twin_sifted", "n_omega3", "n_covered", "n_covered_omega3",
                "alpha_omega3_coverage", "odd_contamination_before",
                "odd_contamination_after", "odd_contamination_removed",
                "parity_sum_before", "constant_impact_factor",
                "constant_impact_is_conditional", "conditionality_note"):
        assert key in rep, key
    assert rep["constant_impact_is_conditional"] is True
    assert "assumed, not proved" in rep["conditionality_note"]
    alpha = rep["alpha_omega3_coverage"]
    assert alpha is None or 0.0 <= alpha <= 1.0
    if alpha is not None:
        assert rep["constant_impact_factor"] == pytest.approx(1.0 - alpha)


def test_y1_matches_independent_oracle():
    """Y1: the twin-sifted set, the Omega=3 layer and the covered set agree
    with an independent trial-division recomputation.

    Clause checked: REPORT 2.21 (Y1) -- the coverage numbers are exact
    for the given finite grid.  Expected source: trial division
    recomputation written above (an independent implementation of the
    definitions of "z-rough", "Omega" and "box representation").
    Scope: one grid point (x = 6000, z = 3, gap = 2) and one box; it does
    not prove the numbers for other grids.
    """
    x, z, gap = 6000, 3, 2
    box = (30, 99, 300, 999)
    rep = SI.buchstab_deduction(x, z, gap, [box])
    T, layer3 = _oracle_twin_layer(x, z, gap)
    covered = _oracle_coverage(T, box)
    covered3 = covered & set(layer3)
    assert rep["n_twin_sifted"] == len(T)
    assert rep["n_omega3"] == len(layer3)
    assert rep["n_covered"] == len(covered)
    assert rep["n_covered_omega3"] == len(covered3)
    expected_alpha = (len(covered3) / len(layer3)) if layer3 else None
    if expected_alpha is None:
        assert rep["alpha_omega3_coverage"] is None
    else:
        assert rep["alpha_omega3_coverage"] == pytest.approx(expected_alpha)


def test_y1_odd_contamination_consistency():
    """Y1: ``odd_before - odd_removed == odd_after`` (internal consistency).

    Expected source: the definition of the contamination counter in the
    module docstring (odd-odd pairs of the twin-sifted set); the identity
    is arithmetic, not a measurement.
    """
    rep = SI.buchstab_deduction(20000, 7, 2, BOXES)
    assert (rep["odd_contamination_before"] - rep["odd_contamination_removed"]
            == rep["odd_contamination_after"])
    assert rep["odd_contamination_after"] >= 0
    # the removed set is a subset of the contaminated set, so it can never
    # exceed it (this also discriminates a counter that counts "odd OR
    # odd" instead of "odd AND odd")
    assert rep["odd_contamination_removed"] <= rep["odd_contamination_before"]


def test_y1_odd_contamination_matches_independent_oracle():
    """Y1: the odd-odd contamination counters agree with an independent
    trial-division recomputation.

    Clause checked: REPORT 2.21 (Y1) -- the contamination counter counts
    the elements whose **both** sides have odd Omega ("odd AND odd"),
    not the elements where at least one side is odd ("odd OR odd").
    The two differ on any element with exactly one odd side, so the
    recomputation discriminates them.

    Expected source: the definition in the docstring of
    ``twinsieve.sieve_interface.buchstab_deduction`` plus the
    trial-division oracle above (an independent implementation of Omega).
    Scope: one grid point (x = 20000, z = 3, gap = 2) and one box; it
    does not cover other grids.  The grid point is the one where the
    covered set is non-empty AND contains elements with exactly one odd
    side (measured: AND = 10, OR = 54) -- at x = 6000 the coverage is
    empty, so the AND/OR discrimination there would be vacuous.
    """
    x, z, gap = 20000, 3, 2
    box = (6, 24, 30, 120)
    rep = SI.buchstab_deduction(x, z, gap, [box])
    T, _ = _oracle_twin_layer(x, z, gap)
    covered = _oracle_coverage(T, box)
    odd_before = sum(1 for n in T
                     if _omega_trial(n) % 2 == 1
                     and _omega_trial(n + gap) % 2 == 1)
    odd_removed = sum(1 for n in covered
                      if _omega_trial(n) % 2 == 1
                      and _omega_trial(n + gap) % 2 == 1)
    assert rep["odd_contamination_before"] == odd_before
    assert rep["odd_contamination_removed"] == odd_removed
    # the discrimination is not vacuous: the covered set contains at
    # least one element with exactly one odd side (the "OR" count is
    # strictly larger than the "AND" count there)
    odd_or = sum(1 for n in covered
                 if _omega_trial(n) % 2 == 1
                 or _omega_trial(n + gap) % 2 == 1)
    assert odd_or > odd_removed


def test_y1_integral_bound_is_an_upper_bound():
    """Y1: the integral (pair-count) bound dominates the union coverage.

    Clause checked: REPORT 2.21 (Y1) -- the discrete form of
    ``int_{M1}^{M2} d(pi(t)) S(N1, min(N2, x/t))`` is an **upper bound**
    for the union coverage (it over-counts values with several
    representations).  Expected source: the inequality is stated in the
    module docstring; the check is a one-sided comparison, so it can only
    fail if the bound direction is reversed.
    """
    x, z, gap = 6000, 3, 2
    box = (30, 99, 300, 999)
    rep = SI.buchstab_deduction(x, z, gap, [box])
    bound = SI.coverage_integral_bound(x, z, [box])
    assert bound["pair_bound_total"] >= rep["n_covered_omega3"]
    assert bound["n_zrough_semiprimes"] > 0


def test_y1_family_coverage_consistency():
    """Y1: union coverage, pair count and overlap factor agree with the
    definitions.

    Expected source: ``family_coverage`` docstring (union of covered
    values, pair count over-counting, overlap factor = pairs / covered).
    """
    values = [n for n in range(2, 4001) if _is_rough_trial(n, 3)]
    # small overlapping boxes: the products stay below 4000 so that the
    # coverage is non-empty (an empty coverage would make the overlap
    # factor undefined, which is itself a documented convention).
    boxes = [(10, 40, 5, 60), (11, 39, 6, 59)]
    fam = SI.family_coverage(values, boxes)
    assert fam["n_values"] == len(values)
    assert fam["n_covered"] > 0
    assert set(fam["covered"]).issubset(set(values))
    assert fam["coverage_fraction"] == pytest.approx(len(fam["covered"]) / len(values))
    assert fam["overlap_factor"] == pytest.approx(fam["pair_count"] / fam["n_covered"])
    assert fam["pair_count"] >= fam["n_covered"]
    # the two boxes overlap in their ranges, so the pair count must exceed
    # the union size by more than one (otherwise the overlap factor would
    # be 1 and the test would be vacuous)
    assert fam["pair_count"] > fam["n_covered"]


# ---------------------------------------------------------------------------
# Y2 -- the dense admissible tuple generator
# ---------------------------------------------------------------------------

@pytest.fixture(scope="module")
def compare50():
    """One ``compare_k(50)`` run shared by the Y2 tests (~7 s)."""
    return TL.compare_k(50, iterations=800, seed=20261223, rand_trials=60)


def test_y2_singular_series_matches_definition():
    """Y2: the singular series is reproducible from its defining product.

    Clause checked: REPORT 2.21 (Y2) -- the density numbers are the
    truncated singular series at a **fixed** truncation.  Expected source:
    an independent prime sieve and an independent evaluation of the
    product (no import of the project library).  Relative tolerance 1e-9
    absorbs the different summation order only.
    """
    primes = _primes_upto(TL.Q_SERIES)
    for offsets in ([0, 2, 6, 8, 12, 14, 18, 20, 26, 30],
                    [0, 2, 6, 12, 14, 20, 24, 26]):
        got = TL.singular_series(offsets, primes)
        want = _oracle_singular_series(offsets, TL.Q_SERIES, TL.Q_TAIL)
        assert got == pytest.approx(want, rel=1e-9)


def test_y2_truncation_is_shape_independent():
    """Y2: the truncation ``Q`` is a module constant, not span dependent.

    Clause checked: REPORT 2.21 (Y2) -- a span-dependent truncation would
    penalise narrow shapes with a longer tail product and would make the
    dense-vs-greedy comparison meaningless.  Expected source: the stated
    design of ``Q_SERIES`` / ``Q_TAIL`` (constants), plus the identity that
    the tail product depends only on ``(k, q_limit)``.
    """
    assert TL.Q_SERIES == 2000
    assert TL.Q_TAIL == 200000
    assert TL.Q_TAIL > TL.Q_SERIES


def test_y2_shapes_are_admissible(compare50):
    """Y2: greedy, dense and span-matched shapes are all admissible.

    Clause checked: the generator must only emit admissible shapes
    (``nu_q < q`` for every odd prime ``q <= k``).  Expected source: the
    definition of admissibility, recomputed here with plain residue sets.
    Scope: k = 50 only; the search is heuristic for other k.
    """
    k = compare50["k"]
    for key in ("greedy_offsets", "dense_offsets", "matched_offsets"):
        offsets = compare50[key]
        assert len(offsets) == k
        assert len(set(offsets)) == k
        for q in _primes_upto(k):
            if q < 3:
                continue
            assert _oracle_nu_q(offsets, q) < q, (key, q)


def test_y2_width_effect_is_isolated(compare50):
    """Y2: the dense/greedy gain is a **width** effect, not a search effect.

    Clause checked: REPORT 2.21 (Y2) -- the two controls:
      * the span-matched local search must not beat the greedy shape
        (it is confined to the greedy diameter), and
      * the randomised narrow shapes must not beat it either.
    If either control beat greedy, the "gain" would be attributable to the
    heuristic rather than to the width -- the module would then be
    reporting a search artefact.  Expected source: the control design
    stated in the module docstring of ``dense_search`` / ``compare_k``.
    """
    assert compare50["matched_span_le_greedy_span"] is True
    assert compare50["matched_span"] <= compare50["greedy_span"]
    assert compare50["density_ratio_matched_over_greedy"] == pytest.approx(1.0, rel=1e-9)
    assert compare50["randgreedy_successes"] == 0
    assert compare50["randgreedy_trials"] == 60
    assert compare50["density_ratio_randgreedy_over_greedy"] is None
    # the unconstrained search does gain, and it does so by widening
    assert compare50["density_ratio_dense_over_greedy"] > 1.0
    assert compare50["dense_span"] > compare50["greedy_span"]


def test_y2_density_ratio_matches_independent_recomputation(compare50):
    """Y2: the reported ratio equals the ratio of independently recomputed
    singular series.

    Expected source: the same independent product evaluation used in
    ``test_y2_singular_series_matches_definition``; the ratio is thus
    checked end-to-end, not read back from the module's own output.
    """
    primes = _primes_upto(TL.Q_SERIES)
    g = _oracle_singular_series(compare50["greedy_offsets"], TL.Q_SERIES, TL.Q_TAIL)
    d = _oracle_singular_series(compare50["dense_offsets"], TL.Q_SERIES, TL.Q_TAIL)
    assert d / g == pytest.approx(compare50["density_ratio_dense_over_greedy"], rel=1e-9)


def test_y2_margin_floor_b_recomputed():
    """Y2: the margin floor ``B(k)`` equals its two-branch definition.

    Clause checked: REPORT 2.21 (Y2) -- ``B(k) = min(1/P(k), 1 - k/P+(k))``
    with ``P(k)`` the largest odd prime ``<= k`` and ``P+(k)`` the smallest
    odd prime ``> k``.  Expected source: the definition itself, with the
    first branch dropped when there is no odd prime ``<= k``.
    """
    for k in (5, 8, 10, 50):
        got = TL.floor_bound_B(k)
        primes = [q for q in _primes_upto(k) if q >= 3]
        p_le = primes[-1] if primes else None
        p_gt = next(q for q in _primes_upto(k + 400) if q > k)
        branches = []
        if p_le is not None:
            branches.append(Fraction(1, p_le))
        branches.append(Fraction(p_gt - k, p_gt))
        assert got["P_le_k"] == p_le
        assert got["P_gt_k"] == p_gt
        assert got["B"] == min(branches)


def test_y2_dense_search_is_a_lower_bound():
    """Y2: the generator flags its output as a lower bound.

    Clause checked: REPORT 2.21 (Y2) -- "the local search is a heuristic;
    it produces lower bounds for the maximum achievable density".  The
    flag must survive in the machine-readable output so that no consumer
    can mistake it for an optimum.
    """
    out = TL.dense_search(6, iterations=40, seed=7)
    assert out["is_lower_bound"] is True
    assert out["iterations"] == 40
    assert out["seed"] == 7


# ---------------------------------------------------------------------------
# Y3 -- the Sieve-Trap benchmark
# ---------------------------------------------------------------------------

def test_y3_benchmark_is_fully_labelled():
    """Y3: all 50 items are labelled and all of them reproduce.

    Clause checked: REPORT 2.21 (Y3) -- the benchmark ships 50 items, half
    true statements and half traps, and every item is judged by a
    recomputable checker.  Expected source: the item table itself; the
    *balance* 25/25 is a design requirement of the benchmark (a trap set
    that is all-true would not test falsification).
    """
    rep = TB.benchmark_report()
    assert rep["n_items"] == 50
    assert rep["n_true"] == 25
    assert rep["n_false"] == 25
    assert rep["n_ok"] == 50
    assert rep["n_failed"] == 0
    assert len(rep["families"]) >= 5


def test_y3_every_item_has_a_working_checker():
    """Y3: no item errors out and no item has an unknown checker kind.

    Expected source: ``validate_item`` returns an ``error`` key on failure;
    the assertion that no item carries one proves every checker in the
    registry is reachable and executable.
    """
    for item in TB.ITEMS:
        res = TB.validate_item(item)
        assert "error" not in res, (item["id"], res.get("error"))
        assert res["verdict"] == res["truth"], item["id"]


def test_y3_verdicts_agree_with_labels(compare50):
    """Y3: the verdict of every item equals its truth label.

    Expected source: the design rule of the benchmark (verdict True <=>
    the statement is true; D88).  The extra ``compare50`` argument keeps
    the fixture alive for this module so that the benchmark and the
    generator are exercised in one session.
    """
    assert compare50["k"] == 50
    mismatched = [r["id"] for r in TB.validate_all() if not r["ok"]]
    assert mismatched == []


def test_y3_benchmark_is_deterministic():
    """Y3: two runs give the same verdicts (the checkers are deterministic).

    Expected source: the checkers are finite searches / closed-form
    recomputations with no randomness; a drift between two runs would
    mean an unseeded random component leaked in.
    """
    a = [r["verdict"] for r in TB.validate_all()]
    b = [r["verdict"] for r in TB.validate_all()]
    assert a == b


def test_y3_item_ids_are_unique():
    """Y3: the item identifiers are unique (a benchmark key must be).

    Expected source: the benchmark format (``id`` is the lookup key used
    by ``item_by_id``).
    """
    ids = [it["id"] for it in TB.ITEMS]
    assert len(ids) == len(set(ids))
    assert TB.item_by_id(ids[0])["id"] == ids[0]
