"""Tests for the graded obstruction spectrum (``twinsieve.margin``), production
line M2.

What is being checked
---------------------
M2 upgrades the *binary* admissibility verdict into a graded coordinate.
For a shift set ``H`` and a prime ``q``

    nu_q(H) = |H mod q|          (classes covered)
    m_q(H)  = q - nu_q(H)        (obstruction margin; 0 <=> obstructed)

and the truncated singular series is the **product of the margins**

    delta_Q = prod_q (m_q / q) / (1 - 1/q)^{|H|}.

The tests check the identity, the agreement with the independently
implemented ``nu``-side version, the equivalence of the graded verdict
with the classical admissibility criterion, and the tightness anchors of
the project's pattern family.  Negative cases (an obstructed shape, an
odd-offset shape) are included on purpose: an invariant that is never
violated is not evidence.

Expected values come from independent sources
---------------------------------------------
* the residue count ``nu_p`` is re-implemented inside the test file
  (``_nu`` below) instead of calling the project's helper;
* the admissible / obstructed verdict is checked against the classical
  criterion "does not cover all residue classes mod any prime q <= k",
  re-implemented by brute force;
* the pattern anchors are elementary arithmetic facts about the seven
  offsets (see the comment of each test);
* the singular-series ratios are the classical HL relations (e.g. the
  twin and the gap-6 pattern differ by exactly the local factor 2 at
  q = 3);
* the fixed-span admissible fractions are recomputed by brute force in
  the test, not read back from the JSON.

Scope: everything here is a **finite-range** statement.  No test in this
file bears on the truth of the twin-prime conjecture.

last-change: 2026-12-23 #28 round -- M2 created (10+ checks, mutation
verified: see docs/REPORT.md section 9, group M).
"""

from __future__ import annotations

import json
import os

import pytest

from twinsieve import margin, sievestate


HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
JSON_PATH = os.path.join(ROOT, "results", "obstruction.json")


# ---------------------------------------------------------------------------
# independent re-implementations (never call the project's helpers)
# ---------------------------------------------------------------------------


def _nu(offsets, q: int) -> int:
    """Number of residue classes mod ``q`` covered by ``offsets``."""
    return len({int(o) % int(q) for o in offsets})


def _primes_upto(n: int) -> list[int]:
    out = []
    for q in range(2, n + 1):
        prime = q >= 2 and all(q % d for d in range(2, int(q ** 0.5) + 1))
        if prime:
            out.append(q)
    return out


def _delta_bruteforce(offsets, primes) -> float:
    """``delta_Q`` computed straight from the textbook formula."""
    k = len(offsets)
    acc = 1.0
    for q in primes:
        nu = _nu(offsets, q)
        if nu >= q:
            return 0.0
        acc *= (1.0 - nu / q) / (1.0 - 1.0 / q) ** k
    return acc


def _admissible_bruteforce(offsets) -> bool:
    """Classical admissibility criterion, brute force over all primes."""
    k = len(offsets)
    for q in _primes_upto(max(k, 2)):
        if _nu(offsets, q) >= q:
            return False
    return True


# ---------------------------------------------------------------------------
# 1. the identity: margin form == textbook form
# ---------------------------------------------------------------------------


def test_margin_form_equals_textbook_form():
    """prod_q (m_q/q)(1-1/q)^-k == prod_q (1 - nu_q/q)(1-1/q)^-k."""
    primes = _primes_upto(200)
    for offsets in [(0, 2), (0, 6), (0, 2, 6), (0, 2, 6, 8),
                    (0, 4, 6, 10, 12, 16), (0, 2, 4, 6, 8, 10, 12)]:
        a = margin.singular_series_from_margins(offsets, primes)
        b = _delta_bruteforce(offsets, primes)
        assert a == pytest.approx(b, rel=1e-12), offsets


def test_margin_form_matches_independent_nu_implementation():
    """Two project implementations of the same number agree."""
    primes = _primes_upto(200)
    for name in ("twin", "gap6", "triplet", "quadruplet", "sextuplet"):
        pat = sievestate.PATTERNS[name]
        assert margin.singular_series_from_margins(pat, primes) == \
            pytest.approx(sievestate.truncated_singular_series(pat, primes),
                          rel=1e-12)


# ---------------------------------------------------------------------------
# 2. the graded verdict == the classical admissibility criterion
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("k", [2, 3, 4, 5])
def test_min_margin_ge_1_iff_admissible(k):
    """min_q m_q >= 1 (odd primes) iff the shape is admissible."""
    for offs in margin.enumerate_tuples(k, 12):
        t = margin.tightness(offs, _primes_upto(50))
        assert (t["min_margin"] >= 1) == _admissible_bruteforce(offs), offs


def test_odd_primes_up_to_k_decide_admissibility():
    """Only primes q <= k can obstruct (nu_q <= k)."""
    for k in (2, 3, 4, 5):
        primes_small = [q for q in _primes_upto(k) if q > 2]
        primes_all = [q for q in _primes_upto(50) if q > 2]
        for offs in margin.enumerate_tuples(k, 10):
            a = all(_nu(offs, q) < q for q in primes_small)
            b = all(_nu(offs, q) < q for q in primes_all)
            assert a == b


# ---------------------------------------------------------------------------
# 3. negative cases
# ---------------------------------------------------------------------------


def test_obstructed_shape_has_zero_margin():
    """(0,2,4,6) covers all three classes mod 3 -> obstructed, m_3 = 0."""
    t = margin.tightness((0, 2, 4, 6), _primes_upto(50))
    assert t["min_margin"] == 0
    assert t["admissible"] is False
    assert 3 in t["tight_primes"]
    assert margin.margin_q((0, 2, 4, 6), 3) == 0


def test_odd_offset_shape_is_obstructed_at_two():
    """An odd offset gives nu_2 = 2, hence m_2 = 0: such a shape can never
    consist of two primes > 2 (the classical reason)."""
    assert margin.margin_q((0, 3), 2) == 0
    assert margin.margin_q((0, 2, 3), 2) == 0
    # even offsets keep the degenerate m_2 = 1 (the reason q = 2 is excluded
    # from the graded coordinate)
    assert margin.margin_q((0, 2), 2) == 1
    assert margin.margin_q((0, 2, 6), 2) == 1


def test_obstructed_shape_has_zero_singular_series():
    primes = _primes_upto(200)
    assert margin.singular_series_from_margins((0, 2, 4, 6), primes) == 0.0


# ---------------------------------------------------------------------------
# 4. tightness anchors (elementary arithmetic on the offsets)
# ---------------------------------------------------------------------------


def test_near_blocking_shape_tight_set():
    """(0,2,6,8): mod 3 covers {0,2} (m=1), mod 5 covers {0,1,2,3} (m=1),
    mod 7 covers {0,1,2,6} (m=3) -> tight set {3,5}, min margin 1."""
    t = margin.tightness((0, 2, 6, 8), _primes_upto(50))
    assert t["min_margin"] == 1
    assert t["tight_primes"] == [3, 5]
    assert t["admissible"] is True


@pytest.mark.parametrize("name,min_margin,tight", [
    ("twin", 1, [3]),
    ("gap4", 1, [3]),
    ("gap6", 2, [3]),
    ("gap8", 1, [3]),
    ("triplet", 1, [3]),
    ("quadruplet", 1, [3, 5]),
    ("sextuplet", 1, [3, 5, 7]),
])
def test_pattern_tightness_anchors(name, min_margin, tight):
    """The seven project patterns in margin coordinates."""
    pat = sievestate.PATTERNS[name]
    t = margin.tightness(pat, _primes_upto(200))
    assert t["min_margin"] == min_margin, name
    assert t["tight_primes"] == tight, name
    assert t["admissible"] is True, name


def test_gap6_is_the_only_pattern_with_margin_two_at_three():
    """At q = 3 the twin/gap-4/gap-8 patterns cover 2 of 3 classes (m = 1);
    the gap-6 pattern covers 1 of 3 classes (m = 2).  Hence the gap-6
    pattern has twice the local factor -- the classical HL relation."""
    primes = _primes_upto(200)
    assert margin.margin_q(sievestate.PATTERNS["twin"], 3) == 1
    assert margin.margin_q(sievestate.PATTERNS["gap6"], 3) == 2
    d_twin = margin.singular_series_from_margins(sievestate.PATTERNS["twin"],
                                                  primes)
    d_gap6 = margin.singular_series_from_margins(sievestate.PATTERNS["gap6"],
                                                  primes)
    assert d_gap6 / d_twin == pytest.approx(2.0, rel=1e-12)


# ---------------------------------------------------------------------------
# 5. the analytic tail equals the brute-force product
# ---------------------------------------------------------------------------


def test_analytic_tail_equals_brute_force_product():
    """For q > span the offsets are distinct mod q, so nu_q = k and the
    factor is shape independent; the split product must equal the plain
    product over all primes."""
    primes = _primes_upto(500)
    for offs in [(0, 2), (0, 2, 6), (0, 2, 6, 8)]:
        span = max(offs) - min(offs)
        tail = margin._tail_product(len(offs), primes, span)
        direct = margin._shape_dependent_delta(offs, primes, len(offs), tail)
        assert direct == pytest.approx(_delta_bruteforce(offs, primes),
                                       rel=1e-12)


# ---------------------------------------------------------------------------
# 6. structural regularities of the spectrum (finite-range observations)
# ---------------------------------------------------------------------------


def test_best_shape_dominates_worst_shape_in_every_margin():
    """The singular-series optimum is not worse than the minimum, prime by
    prime."""
    spec = margin.spectrum(3, 18, primes=_primes_upto(200), q_limit=200)
    best = tuple(spec["delta_Q_best"]["offsets"])
    worst = tuple(spec["delta_Q_worst"]["offsets"])
    assert spec["delta_Q_best"]["delta_Q"] >= spec["delta_Q_worst"]["delta_Q"]
    for q in _primes_upto(200):
        assert margin.margin_q(best, q) >= margin.margin_q(worst, q)


def test_admissible_fraction_decreases_with_k_at_fixed_span():
    """At a fixed span the share of admissible shapes decreases with k."""
    span = 24
    fracs = []
    for k in (2, 3, 4, 5, 6):
        shapes = list(margin.enumerate_tuples(k, span))
        adm = [o for o in shapes if _admissible_bruteforce(o)]
        fracs.append(len(adm) / len(shapes))
    assert all(fracs[i] >= fracs[i + 1] for i in range(len(fracs) - 1))


def test_admissible_count_matches_brute_force():
    """The module's admissible subset equals the brute-force subset."""
    for k in (2, 3, 4):
        module_set = set(margin.admissible_tuples(k, 14))
        brute = {o for o in margin.enumerate_tuples(k, 14)
                 if _admissible_bruteforce(o)}
        assert module_set == brute


# ---------------------------------------------------------------------------
# 7. the produced artifact is self-consistent
# ---------------------------------------------------------------------------


def test_artifact_is_self_consistent():
    """results/obstruction.json agrees with a fresh recomputation."""
    if not os.path.exists(JSON_PATH):
        pytest.skip("results/obstruction.json not produced yet")
    with open(JSON_PATH, encoding="utf-8") as fh:
        data = json.load(fh)
    primes = _primes_upto(data["meta"]["q_limit"])
    for row in data["per_k"]:
        spec = margin.spectrum(row["k"], row["span_max"], primes=primes,
                               q_limit=row["q_limit"])
        assert row["n_shapes"] == spec["n_shapes"]
        assert row["n_admissible"] == spec["n_admissible"]
        assert row["admissible_fraction"] == \
            pytest.approx(spec["admissible_fraction"], rel=1e-12)
    for name, blk in data["patterns"].items():
        pat = sievestate.PATTERNS[name]
        assert blk["offsets"] == list(pat)
        assert blk["delta_Q_direct"] == pytest.approx(
            margin.singular_series_from_margins(
                pat, _primes_upto(data["meta"]["pattern_q_limit"])), rel=1e-12)
    assert data["cross_check"]["max_rel_deviation"] < 1e-12


def test_artifact_declares_its_scope():
    """The artifact must not be readable as a claim about the conjecture."""
    if not os.path.exists(JSON_PATH):
        pytest.skip("results/obstruction.json not produced yet")
    with open(JSON_PATH, encoding="utf-8") as fh:
        data = json.load(fh)
    assert "project-truncated" in data["meta"]["delta_scale"]
    assert "remains open" in data["meta"]["scope"]
