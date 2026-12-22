# -*- coding: utf-8 -*-
"""Permanent tests for production line I (admissible-residue uniformity).

Oracle policy (no expectation is derived from the implementation under test):

  * OEIS A007508 -- published counts of twin-prime pairs below 10^k -- is the
    oracle for the decade totals;
  * :mod:`twinsieve.verify` provides trial-division brute force
    (:func:`brute_twin_pairs`, :func:`brute_twin_starts`, :func:`is_prime_trial`)
    as an oracle for pair counts and per-class counts on small x;
  * the closed-form class count ``2**(v2(q)-1) * prod_{p|q, p odd} (p-2)`` is a
    theorem about admissible residues and is checked against a brute-force
    enumeration over a wide range of moduli (the two paths are independent:
    one uses prime factorisation, the other a gcd loop);
  * the involution ``r -> -r-gap (mod q)`` and the Poisson band formulas are
    recomputed here from their definitions;
  * the artifact ``results/uniform.json`` is checked for *internal*
    consistency and for the qualitative laws measured in docs/REPORT.md 2.9.

Each expectation states what it checks, why that value is the expected one,
and what a pass does / does not prove.
"""
import json
import math
import os

import pytest

from twinsieve.uniform import (
    admissible_class_count_closed_form,
    admissible_start_classes,
    coprime_classes,
    counts_by_class,
    dispersion,
    non_admissible_starts,
    orbit_asymmetry,
    poisson_band,
    prime_class_counts,
    prime_factors,
    self_partner_classes,
    symmetry_orbits,
    twin_pair_starts,
    uniform_report,
)
from twinsieve.verify import brute_twin_pairs, brute_twin_starts, is_prime_trial

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARTIFACT = os.path.join(REPO, "results", "uniform.json")

# OEIS A007508: number of twin prime pairs (p, p+2) below 10^k.
A007508 = {
    3: 35,
    4: 205,
    5: 1224,
    6: 8169,
    7: 58980,
}


def _load_artifact():
    if not os.path.exists(ARTIFACT):
        pytest.skip("artifact results/uniform.json not present")
    with open(ARTIFACT, "r", encoding="utf-8") as f:
        return json.load(f)


# --------------------------------------------------------------------------
# admissible residue classes
# --------------------------------------------------------------------------
def test_admissible_classes_q30_exact():
    """q = 30: the admissible starts are exactly {11, 17, 29}.

    Hand derivation: a twin start must be odd, and must avoid 0 and -2 mod 3
    (so r = 1 mod 6) and 0 and -2 mod 5 (so r not in {0,3} mod 5).  Among the
    odd residues mod 30 the surviving ones are 11, 17, 29.
    """
    assert admissible_start_classes(30) == [11, 17, 29]


def test_admissible_classes_q210_and_q2310_counts():
    """q = 210: 15 classes; q = 2310: 135 classes.

    Closed form prod_{p|q, p odd} (p-2): (3-2)(5-2)(7-2) = 15 and
    (3-2)(5-2)(7-2)(11-2) = 135.
    """
    assert len(admissible_start_classes(210)) == 15
    assert len(admissible_start_classes(2310)) == 135
    assert 209 in admissible_start_classes(210)
    assert 2309 in admissible_start_classes(2310)


def test_closed_form_matches_brute_force_for_many_moduli():
    """Closed-form class count == brute-force gcd enumeration, q = 1..200.

    The two paths are independent (prime factorisation vs gcd loop).  A
    mismatch would mean the closed form is wrong; agreement over 200 moduli
    does not prove it for all q.
    """
    for q in range(1, 201):
        assert admissible_class_count_closed_form(q) == len(
            admissible_start_classes(q)
        ), q


def test_closed_form_known_values():
    """Exact values 3, 15, 135 and the 2-adic case q = 4 -> 2.

    q = 4 is the case that distinguishes the correct closed form
    2**(v2(q)-1)*prod(p-2) from the naive prod(p-2): the admissible starts
    mod 4 are the two odd residues {1, 3}.
    """
    assert admissible_class_count_closed_form(30) == 3
    assert admissible_class_count_closed_form(210) == 15
    assert admissible_class_count_closed_form(2310) == 135
    assert admissible_class_count_closed_form(4) == 2


def test_prime_factors_known_values():
    """Trial-division factorisation of a few moduli."""
    assert prime_factors(30) == [2, 3, 5]
    assert prime_factors(210) == [2, 3, 5, 7]
    assert prime_factors(2310) == [2, 3, 5, 7, 11]
    assert prime_factors(1) == []
    assert prime_factors(97) == [97]


def test_coprime_classes_q30():
    """Coprime (single-prime control) classes mod 30 are the 8 units."""
    assert coprime_classes(30) == [1, 7, 11, 13, 17, 19, 23, 29]


# --------------------------------------------------------------------------
# twin pair counting
# --------------------------------------------------------------------------
def test_twin_pair_starts_matches_trial_division_small_x():
    """Our sieve path == trial-division brute force on x = 20000."""
    x = 20000
    assert twin_pair_starts(x).tolist() == brute_twin_starts(x + 2)


def test_twin_pair_total_matches_oeis_decade_values():
    """Totals at 10^5 / 10^6 / 10^7 equal OEIS A007508 (1224 / 8169 / 58980).

    Counting convention: start <= x, both members prime; the exceptional
    (3, 5) is included here.
    """
    assert twin_pair_starts(100000).size == A007508[5]
    assert twin_pair_starts(1000000).size == A007508[6]
    assert twin_pair_starts(10000000).size == A007508[7]


def test_twin_pair_total_matches_brute_force_count():
    """Brute-force pair count equals our total at x = 20000 (same convention)."""
    x = 20000
    assert twin_pair_starts(x).size == brute_twin_pairs(x + 2)


def test_non_admissible_starts_are_the_pairs_touching_a_prime_divisor_of_q():
    """Excluded pairs are exactly those containing a prime divisor of q.

    For q = 30 (divisors 2,3,5) the excluded twin pairs are (3,5) and (5,7);
    for q = 2310 (which also contains 11) the pair (11,13) is excluded as
    well.  These are the only non-admissible twin pairs, because a twin pair
    is admissible mod q iff neither of its prime members divides q.
    """
    starts = twin_pair_starts(100000)
    assert non_admissible_starts(starts, 30).tolist() == [3, 5]
    assert non_admissible_starts(starts, 210).tolist() == [3, 5]
    assert non_admissible_starts(starts, 2310).tolist() == [3, 5, 11]


def test_class_counts_sum_plus_excluded_equals_total():
    """Class counts + non-admissible pairs == total pairs (no loss)."""
    starts = twin_pair_starts(100000)
    for q in (30, 210, 2310):
        classes = admissible_start_classes(q)
        counts = counts_by_class(starts, q, classes)
        excluded = non_admissible_starts(starts, q)
        assert int(counts.sum()) + int(excluded.size) == int(starts.size)


def test_counts_by_class_matches_manual_counting():
    """bincount path == explicit python loop, x = 20000."""
    starts = twin_pair_starts(20000)
    for q in (30, 210):
        classes = admissible_start_classes(q)
        got = counts_by_class(starts, q, classes)
        want = [sum(1 for s in starts.tolist() if s % q == r) for r in classes]
        assert got.tolist() == want


# --------------------------------------------------------------------------
# dispersion and bands
# --------------------------------------------------------------------------
def test_dispersion_formula_recomputed_by_hand():
    """chi2 / df / rel_dev recomputed from their definitions."""
    counts = [10, 20, 30]
    d = dispersion(counts)
    expected = 20.0
    chi2 = sum((c - expected) ** 2 / expected for c in counts)
    assert d["expected_per_class"] == pytest.approx(expected)
    assert d["df"] == 2
    assert d["chi2"] == pytest.approx(chi2)
    assert d["chi2_per_df"] == pytest.approx(chi2 / 2)
    assert d["rel_dev"] == pytest.approx([-0.5, 0.0, 0.5])


def test_dispersion_rejects_single_class():
    """A single class has no degrees of freedom."""
    with pytest.raises(ValueError):
        dispersion([5])


def test_poisson_band_formulas():
    """Bands: 3/sqrt(expected) per class; 1 +- 3*sqrt(2/df) for chi2/df."""
    b = poisson_band(10, 1000.0)
    assert b["rel_dev_3sigma"] == pytest.approx(3.0 / math.sqrt(100.0))
    assert b["chi2_per_df_lo"] == pytest.approx(1.0 - 3.0 * math.sqrt(2.0 / 9))
    assert b["chi2_per_df_hi"] == pytest.approx(1.0 + 3.0 * math.sqrt(2.0 / 9))


# --------------------------------------------------------------------------
# symmetry orbits
# --------------------------------------------------------------------------
def test_orbit_partner_is_involution_image():
    """Every orbit member's partner is (-r-2) mod q."""
    for q in (30, 210, 2310):
        for orb in symmetry_orbits(q):
            for r in orb:
                assert (-r - 2) % q in orb


def test_orbits_partition_the_admissible_set():
    """Orbits cover every admissible class exactly once."""
    for q in (30, 210, 2310):
        classes = admissible_start_classes(q)
        flat = [r for orb in symmetry_orbits(q) for r in orb]
        assert sorted(flat) == sorted(classes)
        assert len(flat) == len(set(flat))


def test_self_partner_class_is_q_minus_one():
    """For q = 2 (mod 4) the unique self-partner class is q-1.

    Fixed points solve 2r = -2 (mod q); for even q the two candidates are
    q/2-1 and q-1, and q/2-1 is even (hence non-admissible) when q = 2
    (mod 4).
    """
    assert self_partner_classes(30) == [29]
    assert self_partner_classes(210) == [209]
    assert self_partner_classes(2310) == [2309]


def test_self_partner_count_theorem():
    """q = 2 (mod 4) -> exactly 1 self-partner; q = 0 (mod 4) -> exactly 2.

    q = 12 is the witness for the second case: its admissible starts are the
    odd residues {5, 11}, both fixed points of r -> -r-2 (mod 12).
    """
    for q in (30, 210, 2310, 42, 66):
        assert q % 4 == 2
        assert len(self_partner_classes(q)) == 1
    assert sorted(self_partner_classes(12)) == [5, 11]


def test_orbit_count_formula():
    """n_orbits = (n_classes - n_self)/2 + n_self."""
    for q in (30, 210, 2310):
        classes = admissible_start_classes(q)
        orbits = symmetry_orbits(q)
        n_self = len(self_partner_classes(q))
        assert len(orbits) == (len(classes) - n_self) // 2 + n_self


def test_orbit_asymmetry_z_formula():
    """z = (c1 - c2)/sqrt(2*mu) recomputed by hand."""
    classes = [1, 5]
    orbits = [[1, 5]]
    asym = orbit_asymmetry(orbits, [10, 20], classes)
    mu = 15.0
    assert asym[0]["z"] == pytest.approx((10 - 20) / math.sqrt(2 * mu))
    assert asym[0]["counts"] == [10, 20]


# --------------------------------------------------------------------------
# prime control
# --------------------------------------------------------------------------
def test_prime_class_counts_match_trial_division():
    """Prime control counts == trial-division counting, x = 1000."""
    classes, counts = prime_class_counts(1000, 30)
    for r, c in zip(classes, counts):
        want = sum(1 for p in range(2, 1001) if is_prime_trial(p) and p % 30 == r)
        assert int(c) == want


# --------------------------------------------------------------------------
# report-level behaviour and measured laws
# --------------------------------------------------------------------------
def test_uniform_report_top_level_total_matches_oeis():
    """Report total at x = 10^6 equals OEIS A007508 (8169)."""
    rep = uniform_report(1000000, moduli=(30,))
    assert rep["twin_pairs_total"] == A007508[6]
    assert rep["gap"] == 2


def test_uniform_report_row_fields_consistent():
    """Row internals agree with each other (counts, classes, orbits)."""
    rep = uniform_report(100000, moduli=(30, 210))
    for row in rep["rows"]:
        assert row["n_classes"] == len(row["admissible_classes"])
        assert row["n_classes"] == row["admissible_class_count_closed_form"]
        assert row["twin_total"] == sum(row["twin_counts"])
        assert row["twin_total"] + row["non_admissible_pairs"] == rep["twin_pairs_total"]
        assert sum(o["total"] for o in row["orbits"]) == row["twin_total"]
        assert len(row["orbit_asymmetry"]) == row["n_orbits"] - len(
            row["self_partner_classes"]
        )


def test_artifact_exists_and_has_three_cutoffs():
    """The artifact records x = 10^5, 10^6, 10^7 with three moduli each."""
    art = _load_artifact()
    xs = sorted(r["x"] for r in art["runs"])
    assert xs == [100000, 1000000, 10000000]
    for run in art["runs"]:
        assert [row["q"] for row in run["rows"]] == [30, 210, 2310]
        assert run["twin_pairs_total"] == A007508[len(str(run["x"])) - 1]


def test_artifact_counts_match_recomputation():
    """Recorded class counts == freshly recomputed counts (x = 10^5)."""
    art = _load_artifact()
    run = [r for r in art["runs"] if r["x"] == 100000][0]
    fresh = uniform_report(100000, moduli=(30, 210, 2310))
    for row_rec, row_new in zip(run["rows"], fresh["rows"]):
        assert row_rec["twin_counts"] == row_new["twin_counts"]
        assert row_rec["twin_dispersion"]["chi2"] == pytest.approx(
            row_new["twin_dispersion"]["chi2"]
        )


def test_law_uniformity_within_poisson_band_at_1e7():
    """LAW I4: at x = 10^7 every modulus stays inside the Poisson band.

    This is the acceptance criterion of the line: the uniform prediction is
    *not* falsified at the tested scale.  It says nothing beyond x = 10^7 and
    the three moduli tested.
    """
    art = _load_artifact()
    run = [r for r in art["runs"] if r["x"] == 10000000][0]
    for row in run["rows"]:
        assert row["within_poisson_band"] is True, row["q"]
        d = row["twin_dispersion"]
        b = row["poisson_band"]
        assert d["max_abs_rel_dev"] <= b["rel_dev_3sigma"]
        assert b["chi2_per_df_lo"] <= d["chi2_per_df"] <= b["chi2_per_df_hi"]


def test_law_twin_dispersion_grows_with_x():
    """LAW I6: twin chi2/df increases from 10^6 to 10^7 for every modulus.

    Motivation: the Gallagher-type Poisson-limit statement predicts the
    per-class twin counts become asymptotically Poisson, i.e. chi2/df -> 1.
    Two cutoffs are weak evidence, not a proof.
    """
    art = _load_artifact()
    small = {r["q"]: r for r in [x for x in art["runs"] if x["x"] == 1000000][0]["rows"]}
    big = {r["q"]: r for r in [x for x in art["runs"] if x["x"] == 10000000][0]["rows"]}
    for q in (30, 210, 2310):
        assert big[q]["twin_dispersion"]["chi2_per_df"] > small[q]["twin_dispersion"]["chi2_per_df"]


def test_law_twin_dispersion_exceeds_prime_control():
    """LAW I7: twin chi2/df > prime-control chi2/df for every (x, q).

    Interpretation: primes in arithmetic progressions are far more regular
    than Poisson (analytic structure), while twin-pair counts across
    admissible classes sit much closer to Poisson.
    """
    art = _load_artifact()
    for run in art["runs"]:
        for row in run["rows"]:
            assert row["twin_dispersion"]["chi2_per_df"] > row["prime_control_dispersion"]["chi2_per_df"], (
                run["x"], row["q"])


def test_law_no_systematic_orbit_preference():
    """LAW I8: no systematic sign in the orbit asymmetry z-scores.

    A twin analogue of the prime "race" would show as a consistent sign of
    the per-orbit z; |sum z| must stay below 3 sigma of N(0, n_orbits).
    """
    art = _load_artifact()
    for run in art["runs"]:
        for row in run["rows"]:
            n = len(row["orbit_asymmetry"])
            if n == 0:
                continue
            assert abs(row["orbit_z_sum"]) < 3.0 * math.sqrt(n), (run["x"], row["q"])
