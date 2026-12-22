"""Permanent tests for the M2.13 - M2.16 line (:mod:`twinsieve.floorattain`).

Expected-value sources (never the output of the code under test):

* ``A008407`` -- the *published* table of minimum admissible diameters
  (OEIS, fetched 2026-12-23).  This is the H(k) of the Maynard--Tao /
  Polymath8b bounded-gap literature and is the external anchor for
  ``d_min``.  OEIS caveat: values past a(342) are only "best known".
* ``B(k)`` is recomputed here by element counting, with the test's own
  prime helpers, and compared against the module's ``floor_bound``.
* ``rho_min`` is recomputed here from ``(q - nu_q)/q`` with the test's own
  loop (the module's own routine is not called).
* The M2.15 density ratios ``8/3`` and ``2`` are derived below from
  **hand-written residue-count tables** (``NU_*``), i.e. from the shape
  geometry, not from any project output.  They are additionally
  cross-checked against the project's pre-existing singular-series routine
  ``sievestate.truncated_singular_series`` (a different code path).
* The M2.16 criterion is checked against the *definition* of ``rho_min``
  for every shape the module reports.

Scope: these are finite-range tests over explicit diameter caps.
"""

from __future__ import annotations

import json
import os

from fractions import Fraction

from twinsieve import bottleneck, clusters, floorattain, margin, sievestate

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
JSON_PATH = os.path.join(ROOT, "results", "floorattain.json")

# ---------------------------------------------------------------------------
# external expected values
# ---------------------------------------------------------------------------

# OEIS A008407 (fetched 2026-12-23): minimum diameter of an admissible
# k-tuple = H(k) of the bounded-gap literature.
A008407 = {
    2: 2, 3: 6, 4: 8, 5: 12, 6: 16, 7: 20, 8: 26,
    9: 30, 10: 32, 11: 36, 12: 42, 13: 48, 14: 50,
}

# Hand-written residue counts.  Each entry is "number of distinct residue
# classes mod q covered by the shape", computed by hand from the offsets.
CANON8 = (0, 2, 6, 8, 12, 18, 20, 26)
BEST8 = (0, 2, 6, 12, 14, 20, 24, 26)
NU_CANON8 = {3: 2, 5: 4, 7: 6, 11: 8, 13: 7, 17: 8, 19: 8, 23: 8}
NU_BEST8 = {3: 2, 5: 4, 7: 5, 11: 7, 13: 7, 17: 8, 19: 8, 23: 8}

CANON9 = (0, 2, 6, 8, 12, 18, 20, 26, 30)
BEST9 = (0, 2, 6, 12, 14, 20, 24, 26, 30)
NU_CANON9 = {3: 2, 5: 4, 7: 6, 11: 8, 13: 8, 17: 9, 19: 9, 23: 9, 29: 9}
NU_BEST9 = {3: 2, 5: 4, 7: 5, 11: 8, 13: 8, 17: 9, 19: 9, 23: 9, 29: 9}
# Note on the k = 9 tables: for q = 17, 19, 23, 29 the nine offsets are
# pairwise distinct modulo q, so nu_q = 9 = k (not 8).  An earlier revision of
# this file mis-transcribed those four entries as 8; the residue counter
# caught it.  The k = 9 density ratio is unaffected: only q = 7 differs
# between CANON9 and BEST9, giving 2/(1/7) = 2.


# ---------------------------------------------------------------------------
# test-local helpers (independent of the module under test)
# ---------------------------------------------------------------------------


def _is_prime(n: int) -> bool:
    n = int(n)
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def _primes_upto(n: int):
    return [q for q in range(2, int(n) + 1) if _is_prime(q)]


def _B_of_k(k: int) -> Fraction:
    """``B(k)`` from element counting, written out independently here."""
    p_le = None
    for q in range(int(k), 2, -1):
        if _is_prime(q):
            p_le = q
            break
    p_gt = int(k) + 1
    while not _is_prime(p_gt):
        p_gt += 1
    branches = []
    if p_le is not None:
        branches.append(Fraction(1, p_le))
    branches.append(Fraction(p_gt - int(k), p_gt))
    return min(branches)


def _rho_min_of(offsets, k: int) -> Fraction:
    """``rho_min`` recomputed from the definition, with its own loop."""
    offsets = tuple(int(o) for o in offsets)
    span = offsets[-1] - offsets[0]
    best = None
    for q in _primes_upto(max(span, 3)):
        if q < 3 or q > span:
            continue
        nu = len({o % q for o in offsets})
        if nu >= q:
            return Fraction(0)
        rho = Fraction(q - nu, q)
        if best is None or rho < best:
            best = rho
    q_next = int(span) + 1
    while not _is_prime(q_next):
        q_next += 1
    tail = Fraction(q_next - int(k), q_next)
    if best is None or tail < best:
        best = tail
    return best


def _admissible(offsets, k: int) -> bool:
    return all(clusters.nu_p(offsets, q) < q for q in _primes_upto(k) if q >= 3)


# ---------------------------------------------------------------------------
# M2.9 / M2.11: the external anchor for d_min
# ---------------------------------------------------------------------------


def test_d_min_matches_published_table():
    """d_min must reproduce the published A008407 table (external anchor)."""
    for k, published in sorted(A008407.items()):
        md = bottleneck.min_diameter(k, max_half=60)
        assert md["found"] is True, "no admissible tuple found for k=%d" % k
        assert md["d_min"] == published, (
            "k=%d: d_min=%s but published A008407 says %s"
            % (k, md["d_min"], published))
        assert md["witness"][0] == 0
        assert md["witness"][-1] - md["witness"][0] == md["d_min"]
        assert _admissible(md["witness"], k)


# ---------------------------------------------------------------------------
# M2.16: the floor and its attainment criterion
# ---------------------------------------------------------------------------


def test_floor_bound_recomputed_independently():
    """The module's B(k) must equal the test's own element-counting value."""
    for k in range(2, 15):
        assert bottleneck.floor_bound(k)["B"] == _B_of_k(k), (
            "k=%d: B(k) mismatch" % k)


def test_criterion_agrees_with_definition():
    """M2.16: the branch condition must coincide with rho_min == B(k)."""
    for k in range(2, 13):
        md = bottleneck.min_diameter(k, max_half=60)
        c = floorattain.floor_attainment_condition(k, md["witness"])
        assert c["admissible"] is True
        assert c["criterion_agrees_with_definition"] is True, (
            "k=%d: criterion disagrees with the definition" % k)
        assert c["rho_min"] == _rho_min_of(md["witness"], k), (
            "k=%d: rho_min mismatch against the independent recompute" % k)
        if c["B_branch"] == "q<=k":
            assert c["condition"] == "nu_{P(k)} == P(k) - 1"
            assert c["condition_holds"] == (c["rho_min_equals_B"])
        else:
            assert c["condition"] == "offsets pairwise distinct modulo P+(k)"
            assert c["condition_holds"] == (c["rho_min_equals_B"])


def test_criterion_rejects_obstructed_shape():
    """Regression: a shape blocked at a small prime must not be reported as
    floor-attaining, even when the branch condition happens to hold.

    ``(0, 2, 4, 8, 10)`` for ``k = 5`` covers all three classes mod 3 (it is
    obstructed), yet it satisfies the branch condition ``nu_5 = 5 - 1``.
    This is the exact shape that exposed a missing zero-offset in the
    search's residue bookkeeping.
    """
    shape = (0, 2, 4, 8, 10)
    assert _admissible(shape, 5) is False
    c = floorattain.floor_attainment_condition(5, shape)
    assert c["admissible"] is False
    assert c["rho_min_equals_B"] is False
    assert c["criterion_agrees_with_definition"] is True


# ---------------------------------------------------------------------------
# M2.13: the narrowest cluster need not attain the floor
# ---------------------------------------------------------------------------


def test_narrowest_cluster_does_not_always_attain_the_floor():
    """M2.13 counter-examples: k = 10 and k = 12."""
    for k in (10, 12):
        md = bottleneck.min_diameter(k, max_half=60)
        c = floorattain.floor_attainment_condition(k, md["witness"])
        assert c["rho_min_equals_B"] is False, (
            "k=%d: expected the narrowest cluster NOT to attain the floor" % k)
        assert c["rho_min"] > c["B"]


def test_narrowest_cluster_does_attain_the_floor_for_control_ks():
    """Control: for k = 8 and k = 9 the narrowest cluster does attain it."""
    for k in (8, 9):
        md = bottleneck.min_diameter(k, max_half=60)
        c = floorattain.floor_attainment_condition(k, md["witness"])
        assert c["rho_min_equals_B"] is True


# ---------------------------------------------------------------------------
# M2.14: the diameter gap
# ---------------------------------------------------------------------------


def test_d_floor_never_below_d_min():
    """A floor-attaining shape is admissible, so d_floor >= d_min."""
    for k in range(2, 13):
        md = bottleneck.min_diameter(k, max_half=60)
        df = floorattain.min_diameter_at_floor(k, max_half=60)
        assert df["found"] is True, "k=%d: no floor-attaining shape found" % k
        assert df["d_floor"] >= md["d_min"], (
            "k=%d: d_floor=%s < d_min=%s (impossible)"
            % (k, df["d_floor"], md["d_min"]))


def test_d_floor_witness_is_admissible_and_attains_the_floor():
    """The witness must satisfy the definition, recomputed independently."""
    for k in range(2, 13):
        df = floorattain.min_diameter_at_floor(k, max_half=60)
        w = tuple(df["witness"])
        assert _admissible(w, k), "k=%d: floor witness is obstructed" % k
        assert _rho_min_of(w, k) == _B_of_k(k), (
            "k=%d: floor witness does not attain B(k)" % k)


def test_diameter_gap_headline_values():
    """M2.14 headline: the gap is positive at k = 10 (+4) and k = 12 (+6).

    Origin: a project-internal discovery, cross-verified by two independent
    search implementations (the standalone tmp probe and the module).
    """
    expected = {10: 4, 12: 6}
    for k, gap in expected.items():
        md = bottleneck.min_diameter(k, max_half=60)
        df = floorattain.min_diameter_at_floor(k, max_half=60)
        assert df["d_floor"] - md["d_min"] == gap, (
            "k=%d: gap %s != %s" % (k, df["d_floor"] - md["d_min"], gap))


def test_d_floor_reports_not_found_within_a_tiny_cap():
    """The cap must be honoured: a floor-attaining shape may not exist below
    the cap, and the module must say so rather than invent one."""
    df = floorattain.min_diameter_at_floor(12, max_half=10)
    assert df["found"] is False
    assert df["d_floor"] is None
    assert df["witness"] is None


# ---------------------------------------------------------------------------
# M2.15: density vs diameter
# ---------------------------------------------------------------------------


def test_density_ratio_k8_is_eight_thirds_from_hand_tables():
    """M2.15 at k = 8, expected ratio derived from the hand-written tables."""
    expected = Fraction(1)
    for q in sorted(NU_CANON8):
        expected *= (Fraction(1) - Fraction(NU_BEST8[q], q)) / (
            Fraction(1) - Fraction(NU_CANON8[q], q))
    assert expected == Fraction(8, 3), expected

    row = floorattain.density_ratio_table([8], [26])[0]
    assert tuple(row["canonical_offsets"]) == CANON8
    assert tuple(row["densest_offsets"]) == BEST8
    assert row["ratio_densest_over_canonical"] == Fraction(8, 3)
    assert row["same_tuple"] is False


def test_density_ratio_k9_is_two_from_hand_tables():
    """M2.15 at k = 9, expected ratio derived from the hand-written tables."""
    expected = Fraction(1)
    for q in sorted(NU_CANON9):
        expected *= (Fraction(1) - Fraction(NU_BEST9[q], q)) / (
            Fraction(1) - Fraction(NU_CANON9[q], q))
    assert expected == Fraction(2), expected

    row = floorattain.density_ratio_table([9], [30])[0]
    assert tuple(row["canonical_offsets"]) == CANON9
    assert tuple(row["densest_offsets"]) == BEST9
    assert row["ratio_densest_over_canonical"] == Fraction(2)
    assert row["same_tuple"] is False


def test_hand_tables_agree_with_the_residue_counter():
    """The hand-written tables must match the project's residue counter."""
    for shape, table in ((CANON8, NU_CANON8), (BEST8, NU_BEST8),
                         (CANON9, NU_CANON9), (BEST9, NU_BEST9)):
        for q, nu in table.items():
            assert clusters.nu_p(shape, q) == nu, (
                "shape %s: nu_%d = %s, hand table says %s"
                % (shape, q, clusters.nu_p(shape, q), nu))


def test_density_ratio_agrees_with_the_singular_series_routine():
    """Cross-check against the project's pre-existing singular-series code
    (a different code path that carries the (1-1/q)^k denominator)."""
    primes = [q for q in _primes_upto(40) if q >= 3]
    for canon, best, expected in ((CANON8, BEST8, 8.0 / 3.0),
                                  (CANON9, BEST9, 2.0)):
        dc = sievestate.truncated_singular_series(canon, primes)
        db = sievestate.truncated_singular_series(best, primes)
        assert abs(db / dc - expected) < 1e-9, (db / dc, expected)


def test_density_optimum_is_maximal_among_admissible_tuples():
    """Brute-force re-verification: no admissible tuple of that diameter has
    a larger numerator than the one the module reports."""
    for k, D in ((8, 26), (9, 30)):
        best = floorattain.density_optimum_at_diameter(k, D)
        reported = floorattain.numerator_at_diameter(
            tuple(best["best_offsets"]), k, D)
        primes = [q for q in _primes_upto(D) if q >= 3]
        for offs in margin.enumerate_tuples(k, D):
            if offs[-1] - offs[0] != D:
                continue
            if not all(clusters.nu_p(offs, q) < q for q in primes if q <= k):
                continue
            prod = Fraction(1)
            for q in primes:
                prod *= Fraction(1) - Fraction(clusters.nu_p(offs, q), q)
            assert prod <= reported, (offs, prod, reported)


# ---------------------------------------------------------------------------
# the artefact
# ---------------------------------------------------------------------------


def test_results_json_matches_a_fresh_computation():
    """results/floorattain.json must agree with a fresh run of the module."""
    assert os.path.exists(JSON_PATH), "results/floorattain.json is missing"
    with open(JSON_PATH, encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["meta"]["criterion_disagreements"] == 0
    assert data["meta"]["n_criterion_rows"] > 0

    gap = {r["k"]: r["gap"] for r in data["diameter_gap"]}
    assert gap.get(10) == 4
    assert gap.get(12) == 6
    for k, g in gap.items():
        if g is not None:
            assert g >= 0, "k=%d: negative diameter gap" % k

    dens = {r["k"]: r for r in data["density"]}
    assert dens[8]["ratio_densest_over_canonical"]["num"] == 8
    assert dens[8]["ratio_densest_over_canonical"]["den"] == 3
    assert dens[9]["ratio_densest_over_canonical"]["num"] == 2
    assert dens[9]["ratio_densest_over_canonical"]["den"] == 1

    for row in data["criterion_check"]:
        assert row["criterion_agrees_with_definition"] is True
