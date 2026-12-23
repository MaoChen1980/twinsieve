# -*- coding: utf-8 -*-
"""Permanent tests for the multi-box side of the X line (X12 series, X13).

Scope of this file
------------------
Every test states in its comment (a) which ledger clause of
``docs/REPORT.md`` section 9 (X12.0, X12.1, X12.2, X13) it checks,
(b) where the expected value comes from -- always an independent source:
a hand-computed constant, an elementary definition recomputed here with
plain Python, or a literal list written out by hand -- and never from the
output of the implementation under test, and (c) what a failure would mean.

Expectation provenance
----------------------
* X12.0  ``u >= p1(z)^3`` for every z-rough ``u`` with ``Omega(u) = 3``
     is an elementary fact about the prime factors of ``u``.  The test
     recomputes the least prime above ``z`` with trial division, rebuilds
     the twin-sifted set with an independent boolean mask and an
     independent ``Omega`` labelling (trial division, no sieve table), and
     checks the bound value by value.  The vacuity consequence
     (``x < p1(z)^3`` implies an empty layer) is checked on the same data.
* X12.1  "no ``Omega = 2`` value is covered by two admissible boxes" is
     recomputed here by brute force: all representations of every
     ``Omega = 2`` value are listed by hand-written double loops, and the
     number of boxes covering each value is counted.
* X12.2  the three-term inclusion-exclusion identity is recomputed here
     from independently built representation sets; the pairwise overlaps
     are recomputed by set intersection, not by the module.  The explicit
     prime-triple characterisation is recomputed here with the test's own
     prime list and its own triple loop.
* X13  the greedy family is checked against the best single box, both
     recomputed here from the independently built representation sets; the
     first-factor disjointness of the returned family is checked directly.

Coverage notes (what the assertions do and do not prove)
-------------------------------------------------------
* The X12 checks are **pointwise certificates** on the grids listed
  here: they show that no computed point contradicts the propositions.
  They do not replace the proofs in the module docstring.
* The X13 checks compare the greedy family with the best single box and
  with the exhaustive optimum of a *restricted* candidate pool (the top
  twelve candidates by individual coverage).  The optimum over the full
  candidate pool is not computed (the pool is too large for an
  exhaustive search), so "greedy is optimal" is a statement about the
  restricted pool only.
* The module is exercised on small grids only; the large-grid figures in
  ``results/multibox.json`` come from ``run_multibox.py``.
"""
import os

import pytest

from twinsieve import multibox as MB
from twinsieve import sieve_interface as SI


# ---------------------------------------------------------------------------
# independent primitives (deliberately *not* the module's own helpers)
# ---------------------------------------------------------------------------

def _least_prime_above(z):
    n = int(z) + 1
    while True:
        if n < 2:
            return 2
        prime = True
        d = 2
        while d * d <= n:
            if n % d == 0:
                prime = False
                break
            d += 1
        if prime:
            return n
        n += 1


def _omega_trial(n):
    """``Omega(n)`` by trial division (independent of the sieve table)."""
    n = int(n)
    if n < 2:
        return 0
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


def _independent_layer3(x, z, gap=2):
    """The z-rough ``Omega = 3`` layer of the twin-sifted set, recomputed.

    Built with trial division and plain loops, without touching the
    project's sieve tables.  ``z``-rough means: no prime ``q <= z`` divides
    the number (the same definition as ``sieve_interface.z_rough_mask``,
    re-derived here).
    """
    x, z, gap = int(x), int(z), int(gap)
    small_primes = _primes_trial(z)

    def z_rough(n):
        return all(n % q for q in small_primes)

    out = []
    for n in range(2, x + 1):
        if not z_rough(n) or not z_rough(n + gap):
            continue
        if _omega_trial(n) == 3:
            out.append(n)
    return out


def _primes_trial(limit):
    out = []
    for n in range(2, int(limit) + 1):
        if _omega_trial(n) == 1:
            out.append(n)
    return out


def _reps_independent(values, box):
    """``u -> [(m, n)]`` recomputed with plain double loops."""
    M1, M2, N1, N2 = (int(v) for v in box)
    want = set(int(v) for v in values)
    out = {}
    for m in range(M1, M2 + 1):
        if m < 2:
            continue
        for n in range(N1, N2 + 1):
            u = m * n
            if u in want:
                out.setdefault(u, []).append((m, n))
    return out


def _triples_of(u, M1i, M2i, M1j, M2j):
    """All prime triples ``(m_i, m_j, p)`` with ``m_i*m_j*p == u``.

    ``m_i`` ranges over the primes of the first box's first-factor
    interval, ``m_j`` over the primes of the second box's, and ``p`` over
    the remaining prime factor.  Written with the test's own prime list
    (independent of the module under test).
    """
    out = []
    u = int(u)
    for m_i in _primes_trial(M2i):
        if m_i < M1i:
            continue
        for m_j in _primes_trial(M2j):
            if m_j < M1j:
                continue
            if u % (m_i * m_j):
                continue
            p = u // (m_i * m_j)
            if _omega_trial(p) == 1:
                out.append((m_i, m_j, p))
    return out


# ---------------------------------------------------------------------------
# X12.0 -- non-emptiness / vacuity bound
# ---------------------------------------------------------------------------

def test_X12_0_nonemptiness_bound():
    """X12.0: every z-rough ``Omega = 3`` value satisfies ``u >= p1(z)^3``.

    Expectation source: elementary factorisation fact, recomputed with
    trial division here.  A failure would mean the interface can be
    non-vacuous below ``p1(z)^3``, i.e. the vacuity claim of the report
    would be wrong.
    """
    x, z = 20000, 3
    p1 = _least_prime_above(z)
    layer = _independent_layer3(x, z)
    assert layer, "the layer must be non-empty on this grid"
    assert min(layer) >= p1 ** 3
    for u in layer:
        assert u >= p1 ** 3


def test_X12_0_vacuity_when_x_below_p1_cubed():
    """X12.0 consequence: ``x < p1(z)^3`` implies an empty ``Omega = 3`` layer.

    Expectation source: the bound of the previous test.  A failure would
    mean that a zero coverage on the large-``z`` grid points is a packing
    failure rather than an empty layer.
    """
    x, z = 100000, 50
    p1 = _least_prime_above(z)
    assert p1 == 53
    assert p1 ** 3 == 148877
    assert x < p1 ** 3
    layer = _independent_layer3(x, z)
    assert layer == []
    rep = MB.nonemptiness_report(x, z, 2)
    assert rep["vacuous"] is True
    assert rep["n_omega3"] == 0
    assert rep["layer_nonempty"] is False


def test_X12_0_report_agrees_with_independent_layer():
    """X12.0: the module's own layer agrees with the independent recomputation.

    Expectation source: the trial-division layer of the previous tests.
    A failure would mean the module's sieve table and the elementary
    definition disagree.
    """
    x, z, gap = 20000, 3, 2
    rep = MB.nonemptiness_report(x, z, gap)
    layer = _independent_layer3(x, z, gap)
    assert rep["n_omega3"] == len(layer)
    assert rep["min_layer3"] == min(layer)
    assert rep["min_layer3_ge_p1_cubed"] is True


# ---------------------------------------------------------------------------
# X12.1 -- no Omega = 2 double coverage
# ---------------------------------------------------------------------------

def test_X12_1_no_omega2_double_coverage():
    """X12.1: no ``Omega = 2`` value is covered by two admissible boxes.

    Expectation source: brute-force representation lists built here.
    A failure would mean the report's claim that a doubly covered value
    carries at least three prime factors is false, and the three-term
    inclusion-exclusion of X12.2 would lose its justification.
    """
    z = 3
    layer2 = [u for u in range(2, 20000)
              if _omega_trial(u) == 2 and u > z
              and all(u % q for q in _primes_trial(z))]
    boxes = MB.candidate_boxes(z, *MB.default_grids(z, 20000))
    assert boxes, "the candidate pool must be non-empty"
    counters = {}
    for box in boxes:
        for u in _reps_independent(layer2, box):
            counters[u] = counters.get(u, 0) + 1
    double = [u for u, c in counters.items() if c >= 2]
    assert double == [], ("values with Omega=2 covered twice: %s" % double[:5])


# ---------------------------------------------------------------------------
# X12.2 -- three-term inclusion-exclusion and the prime-triple overlap
# ---------------------------------------------------------------------------

def _family_with_disjoint_ranges(z, x):
    """A small family of admissible boxes with disjoint first-factor ranges.

    The boxes are chosen so that they **do** overlap in their coverage
    (otherwise the overlap and triple-overlap tests would be vacuous).
    """
    gm, gn = MB.default_grids(z, x)
    cands = MB.candidate_boxes(z, gm, gn)
    layer = _independent_layer3(x, z)
    sets = [set(_reps_independent(layer, b).keys()) for b in cands]
    fam = []
    used = []
    cur = set()
    while len(fam) < 4:
        best = None
        for i, box in enumerate(cands):
            if any(box[0] <= u1 and u0 <= box[1] for (u0, u1) in used):
                continue
            gain = len(sets[i] - cur)
            overlap = len(sets[i] & cur)
            key = (overlap > 0, gain)
            if best is None or key > best[0]:
                best = (key, i)
        if best is None:
            break
        _, i = best
        fam.append(cands[i])
        used.append((cands[i][0], cands[i][1]))
        cur |= sets[i]
    return fam


def test_X12_2_three_term_identity_exact():
    """X12.2: ``|union| = sum c_i - sum d_ij + sum t_ijk`` holds exactly.

    Expectation source: the identity is recomputed here from
    independently built representation sets.  A failure would mean the
    correction to the pair count is not exact, so the reported coverage
    could not be trusted.
    """
    z, x = 3, 20000
    layer = _independent_layer3(x, z)
    fam = _family_with_disjoint_ranges(z, x)
    assert len(fam) >= 3
    sets = [set(_reps_independent(layer, b).keys()) for b in fam]
    import itertools
    c = sum(len(s) for s in sets)
    d = sum(len(sets[a] & sets[b])
            for a, b in itertools.combinations(range(len(sets)), 2))
    t = sum(len(sets[a] & sets[b] & sets[c3])
            for a, b, c3 in itertools.combinations(range(len(sets)), 3))
    union = set().union(*sets)
    assert c - d + t == len(union)

    rep = MB.joint_coverage(layer, fam)
    assert rep["identity_residual"] == 0
    assert rep["union_size"] == len(union)
    assert rep["first_factor_ranges_disjoint"] is True
    assert rep["max_multiplicity"] <= 3


def test_X12_2_triple_term_is_load_bearing():
    """X12.2 (negative): dropping the triple term breaks the identity.

    Expectation source: the identity of the previous test.  A failure
    would mean the third-order term is never needed, i.e. that the
    truncation at order three is not the sharp statement it is.
    """
    # Grid (z = 7, x = 50000) is used because it is the smallest grid in
    # this file whose admissible family has a non-empty triple overlap
    # (measured: sum_t = 53); on (z = 3, x = 20000) the triple term is
    # identically zero and the negative test would be vacuous.
    z, x = 7, 50000
    layer = _independent_layer3(x, z)
    fam = _family_with_disjoint_ranges(z, x)
    sets = [set(_reps_independent(layer, b).keys()) for b in fam]
    import itertools
    d = sum(len(sets[a] & sets[b])
            for a, b in itertools.combinations(range(len(sets)), 2))
    t = sum(len(sets[a] & sets[b] & sets[c3])
            for a, b, c3 in itertools.combinations(range(len(sets)), 3))
    union = set().union(*sets)
    assert t > 0, "this grid must exhibit a triple overlap"
    assert sum(len(s) for s in sets) - d != len(union)


def test_X12_2_overlap_prime_triple_characterisation():
    """X12.2 (a): the pairwise overlap is exactly the prime-triple set.

    Expectation source: an independent triple enumeration written here
    (own prime list, own loop).  A failure would mean the report's
    explicit description of the overlap is wrong.
    """
    z, x = 3, 20000
    layer = _independent_layer3(x, z)
    fam = _family_with_disjoint_ranges(z, x)
    import itertools
    for i, j in itertools.combinations(range(len(fam)), 2):
        bi, bj = fam[i], fam[j]
        brute = (set(_reps_independent(layer, bi).keys())
                 & set(_reps_independent(layer, bj).keys()))
        M1i, M2i, N1i, N2i = bi
        M1j, M2j, N1j, N2j = bj
        explicit = set()
        for m_i in _primes_trial(M2i):
            if m_i < M1i:
                continue
            for m_j in _primes_trial(M2j):
                if m_j < M1j:
                    continue
                for p in _primes_trial(x // (m_i * m_j)):
                    if not (N1i <= m_j * p <= N2i):
                        continue
                    if not (N1j <= m_i * p <= N2j):
                        continue
                    u = m_i * m_j * p
                    if u in set(layer):
                        explicit.add(u)
        assert explicit == brute, (bi, bj, sorted(brute - explicit)[:5],
                                   sorted(explicit - brute)[:5])
        assert MB.overlap_prime_triples(layer, bi, bj, z, x) == brute


def test_X12_2_second_factor_range_is_load_bearing():
    """X12.2 (a, negative): dropping the second-factor ranges enlarges the set.

    Expectation source: the prime-triple characterisation of
    ``test_X12_2_overlap_prime_triple_characterisation`` -- the overlap of
    two admissible boxes is exactly the set of products
    ``m_i * m_j * p`` with ``m_i`` (resp. ``m_j``) a prime in the first
    (resp. second) box's first-factor range and with the *second* factor
    of each box's representation, ``m_j * p`` (resp. ``m_i * p``), inside
    that box's second-factor range.

    This test deletes the two second-factor range conditions and keeps
    everything else.  The resulting set must be **strictly larger** than
    the true overlap: otherwise the range conditions would be redundant
    and the explicit characterisation of X12.2(a) would be trivial.

    A failure would mean that the second-factor ranges of the boxes do
    not actually constrain the overlap -- i.e. that the explicit
    description in the report is decorative rather than load-bearing.
    """
    z, x = 3, 20000
    layer = set(_independent_layer3(x, z))
    bi, bj = _family_with_disjoint_ranges(z, x)[:2]
    M1i, M2i, N1i, N2i = bi
    M1j, M2j, N1j, N2j = bj
    brute = (set(_reps_independent(layer, bi).keys())
             & set(_reps_independent(layer, bj).keys()))
    assert brute, "the two boxes must overlap on this grid"
    loose = set()
    for m_i in _primes_trial(M2i):
        if m_i < M1i:
            continue
        for m_j in _primes_trial(M2j):
            if m_j < M1j:
                continue
            for p in _primes_trial(x // (m_i * m_j)):
                u = m_i * m_j * p
                if u in layer:
                    loose.add(u)
    # the true overlap is contained in the relaxed set
    assert brute <= loose
    # and the relaxation strictly enlarges it
    assert brute < loose, (
        "the second-factor ranges would be redundant: %d vs %d"
        % (len(brute), len(loose)))
    # every extra element violates at least one of the two range conditions
    extra = loose - brute
    for u in sorted(extra)[:50]:
        violated = False
        for m_i, m_j, p in _triples_of(u, M1i, M2i, M1j, M2j):
            if not (N1i <= m_j * p <= N2i) or not (N1j <= m_i * p <= N2j):
                violated = True
                break
        assert violated, ("extra element %d satisfies both range conditions"
                          % u)


# ---------------------------------------------------------------------------
# admissibility
# ---------------------------------------------------------------------------

def test_admissibility_rejects_violating_boxes():
    """X6 conditions: a box violating C1, C2 or C3 is not admissible.

    Expectation source: the hypotheses of the X6 theorem as written in
    the report.  A failure would mean the optimiser could select a box
    for which the theorem does not hold.
    """
    z = 3
    p1 = _least_prime_above(z)
    assert MB.admissible_conditions(z, 1, 10, 11, 100)["violated"] == ["C1_M1_ge_2"]
    assert MB.admissible_conditions(z, 2, 10, 5, 100)["violated"] == ["C2_disjoint_M2_lt_N1"]
    assert MB.admissible_conditions(z, 2, p1 ** 2, p1 ** 2 + 1, 100)["violated"] == \
        ["C3_M2_lt_p1_squared"]
    good = MB.admissible_conditions(z, 2, 10, 11, 100)
    assert good["all_met"] is True
    assert good["violated"] == []


def test_candidate_pool_contains_only_admissible_boxes():
    """Every candidate of the default pool satisfies C1, C2, C3.

    Expectation source: the X6 hypotheses.  A failure would mean the
    optimiser searches over boxes the theorem does not cover.
    """
    for z, x in [(3, 20000), (7, 50000), (11, 50000), (30, 100000)]:
        boxes = MB.candidate_boxes(z, *MB.default_grids(z, x))
        assert boxes
        for box in boxes:
            cond = MB.admissible_conditions(z, *box)
            assert cond["all_met"] is True
            assert cond["violated"] == []


# ---------------------------------------------------------------------------
# X13 -- the optimiser
# ---------------------------------------------------------------------------

def test_X13_greedy_beats_best_single_and_is_disjoint():
    """X13: the greedy family dominates the best single box.

    Expectation source: the best single box and the union coverage are
    recomputed here from the independent representation sets.  A failure
    would mean the optimiser is worse than the trivial single-box
    strategy, i.e. the tool would be useless.
    """
    z, x = 3, 20000
    layer = _independent_layer3(x, z)
    cands = MB.candidate_boxes(z, *MB.default_grids(z, x))
    sets = [set(_reps_independent(layer, b).keys()) for b in cands]
    best_single = max(len(s) for s in sets)
    res = MB.optimize_multibox(x, z, 2)
    fam = res["greedy_family"]
    assert res["coverage"]["union_size"] >= best_single
    assert res["claims"]["X13_greedy_dominates_best_single"] is True
    # the first-factor ranges of the returned family are pairwise disjoint
    ranges = sorted((b[0], b[1]) for b in fam)
    for (a0, a1), (b0, b1) in zip(ranges, ranges[1:]):
        assert b0 > a1
    # and the union is recomputed here from scratch
    union = set().union(*[set(_reps_independent(layer, b).keys()) for b in fam]) \
        if fam else set()
    assert res["coverage"]["union_size"] == len(union)


def test_X13_greedy_is_optimal_on_the_restricted_pool():
    """X13: on the tested grid the greedy family attains the restricted optimum.

    Expectation source: the exhaustive search over the top-twelve
    candidates, recomputed here.  A failure would mean the greedy
    heuristic leaves coverage on the table.
    """
    z, x = 11, 50000
    layer = _independent_layer3(x, z)
    cands = MB.candidate_boxes(z, *MB.default_grids(z, x))
    sets = [set(_reps_independent(layer, b).keys()) for b in cands]
    order = sorted(range(len(cands)), key=lambda i: (-len(sets[i]), i))[:12]
    import itertools
    best = -1
    for mask in range(1 << len(order)):
        fam = [order[i] for i in range(len(order)) if mask >> i & 1]
        ranges = [(cands[i][0], cands[i][1]) for i in fam]
        ok = all(not (ranges[a][0] <= ranges[b][1] and ranges[b][0] <= ranges[a][1])
                 for a in range(len(ranges)) for b in range(a + 1, len(ranges)))
        if not ok:
            continue
        union = set().union(*[sets[i] for i in fam]) if fam else set()
        best = max(best, len(union))
    res = MB.optimize_multibox(x, z, 2)
    assert res["restricted_optimum"]["exhaustive"] is True
    assert res["restricted_optimum"]["union_size"] == best
    assert res["gap_to_restricted_optimum"] == 0


def test_X13_output_is_deterministic():
    """X13: two runs of the optimiser return the same family.

    Expectation source: the tie-breaking rule of the greedy step (first
    candidate wins).  A failure would mean the published family cannot be
    reproduced.
    """
    a = MB.optimize_multibox(50000, 11, 2)
    b = MB.optimize_multibox(50000, 11, 2)
    assert a["greedy_family"] == b["greedy_family"]
    assert a["coverage"]["union_size"] == b["coverage"]["union_size"]


# ---------------------------------------------------------------------------
# the stored result file
# ---------------------------------------------------------------------------

def test_stored_result_file_is_self_consistent():
    """The stored ``results/multibox.json`` satisfies the X12 identities.

    Expectation source: the identities of X12.2, applied to the stored
    numbers themselves.  A failure would mean the published artifact
    disagrees with the theorem it claims to illustrate.
    """
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                         "results", "multibox.json")
    if not os.path.exists(path):
        pytest.skip("results/multibox.json has not been produced yet")
    import json
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["totals"]["all_identity_residuals_zero"] is True
    assert data["totals"]["all_overlap_characterisations_identical"] is True
    for rec in data["grid"]:
        cov = rec["coverage"]
        assert cov["identity_residual"] == 0
        assert cov["union_size"] == (cov["sum_c"] - cov["sum_d"] + cov["sum_t"])
        assert cov["max_multiplicity"] <= 3
        assert rec["claims"]["X13_greedy_dominates_best_single"] is True
    # the vacuity witness is present in the grid
    vac = [r for r in data["grid"] if r["nonemptiness"]["vacuous"]]
    assert vac, "the grid must contain the vacuous point of X12.0"
    for r in vac:
        assert r["nonemptiness"]["n_omega3"] == 0
