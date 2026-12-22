"""Regression tests for the 6-tuple / interior-twin machinery.

Why this module exists
----------------------
The Hardy-Littlewood k-tuple route predicts the *number* of twin pairs at a
given distance, but the *presence of an interior twin pair* is governed by
arithmetic, not by a Poisson intensity: the six offsets

    H(k, m) = {0, 2, 6m, 6m+2, 6k, 6k+2}

can only be realised when the six offsets do not cover all residue classes
modulo 5.  Because ``6 = 1 (mod 5)`` the residues are
``{0, 2, m, m+2, k, k+2} (mod 5)``, so admissibility is a *closed-form*
condition on ``(k mod 5, m mod 5)``.  That is why the "Poisson gap factor"
model of the twin-gap distribution fails (see ``docs/REPORT.md`` section 9).

Every expectation below is either
  * a value produced by an independent probe (``probe_sext.py``) or by the
    literature constant ``C_4``, or
  * a consequence of the closed-form admissibility rule itself
    (the rule-vs-implementation consistency test is a consistency check
    between two independent derivations, not a fit).
"""

from __future__ import annotations

import math

import numpy as np
import pytest

from twinsieve.collect import collect_twins
from twinsieve.sextuplet import (
    count_shape_direct,
    exceptional_instances,
    four_tuple_series_many,
    obstruction_rule,
    series_detail,
    shape_offsets,
    six_tuple_series_many,
    twin_gap_structure,
)

#: Cutoff used by ``probe_sext.py``; the values below are its outputs.
PROBE_CUTOFF = 200_000


def test_quadruplet_singular_series_pinned_value():
    """S({0,2,6,8}) = (27/2) * C_4 -- pinned from the literature constant.

    ``C_4 = 0.307494878758327093123354486071076853`` gives
    ``S = 4.151180863240266``.  Source: the same value already pinned in
    ``tests/test_singular.py``.  The default cutoff (1e6) reproduces it
    exactly; a smaller cutoff truncates the prime product and loses
    ~2e-11 relative accuracy.
    """
    d = series_detail((0, 2, 6, 8))
    assert d.admissible
    assert d.obstruction_prime is None
    assert d.singular == pytest.approx(4.151180863240266, rel=1e-12)
    d_small = series_detail((0, 2, 6, 8), cutoff=PROBE_CUTOFF)
    assert d_small.singular == pytest.approx(4.151180863240266, rel=1e-9)


def test_sextuplet_singular_series_matches_probe():
    """The 6-tuple singular series agrees with ``probe_sext.py`` output."""
    for offs, expect in (((0, 2, 6, 8, 18, 20), 34.5972),
                         ((0, 2, 12, 14, 18, 20), 34.5972)):
        d = series_detail(offs, cutoff=PROBE_CUTOFF)
        assert d.admissible, offs
        assert d.singular == pytest.approx(expect, abs=5e-4), offs


def test_minimal_sextuplet_is_obstructed_by_five():
    """The minimal sextuplet {0,2,6,8,12,14} is inadmissible mod 5.

    Its residues mod 5 are {0,2,1,3,2,4} -> all five classes covered.
    """
    d = series_detail((0, 2, 6, 8, 12, 14), cutoff=PROBE_CUTOFF)
    assert not d.admissible
    assert d.obstruction_prime == 5
    assert d.obstruction_nu == 5
    assert d.singular == 0.0


def test_obstruction_rule_matches_implementation():
    """The closed-form rule and the product implementation must agree.

    The rule is derived independently (``6 = 1 mod 5``), the implementation
    enumerates residue classes.  Any disagreement is a real defect.
    """
    S, info = six_tuple_series_many(12, cutoff=PROBE_CUTOFF)
    for k in range(2, 13):
        for m in range(1, k):
            rule = obstruction_rule(k, m)
            det = series_detail(shape_offsets(k, m), cutoff=PROBE_CUTOFF)
            assert (rule is None) == det.admissible, (k, m)
            assert rule == det.obstruction_prime, (k, m)
            if det.admissible:
                assert S[k, m] == pytest.approx(det.singular, rel=1e-9), (k, m)
            else:
                assert S[k, m] == 0.0, (k, m)
                assert info["obstruction"][(k, m)] == det.obstruction_prime


def test_obstruction_rule_closed_form():
    """The closed-form table from the report (residues mod 5)."""
    # k mod 5 == 0 -> never obstructed
    for m in range(1, 12):
        if 5 % 5 == 0:
            assert obstruction_rule(5, m) is None
    assert obstruction_rule(5, 1) is None
    assert obstruction_rule(5, 2) is None
    assert obstruction_rule(5, 3) is None
    assert obstruction_rule(5, 4) is None
    # k mod 5 == 1 -> obstructed iff m mod 5 in {2, 4}
    assert obstruction_rule(6, 2) == 5
    assert obstruction_rule(6, 4) == 5
    assert obstruction_rule(6, 1) is None
    assert obstruction_rule(6, 3) is None
    # k mod 5 == 2 -> obstructed iff m mod 5 == 1
    assert obstruction_rule(7, 1) == 5
    assert obstruction_rule(7, 2) is None
    # k mod 5 == 3 -> obstructed iff m mod 5 == 4
    assert obstruction_rule(8, 4) == 5
    assert obstruction_rule(8, 1) is None
    # k mod 5 == 4 -> obstructed iff m mod 5 in {1, 3}
    assert obstruction_rule(9, 1) == 5
    assert obstruction_rule(9, 3) == 5
    assert obstruction_rule(9, 2) is None


def test_only_five_can_obstruct():
    """No prime other than 5 ever obstructs an H(k, m) shape.

    Six offsets cannot cover seven residue classes (so p >= 7 is safe);
    all offsets are even (so p = 2 is safe); the offsets mod 3 are
    {0, 2} (so p = 3 is safe).  Hence p = 5 is the only candidate.
    """
    for k in range(2, 20):
        for m in range(1, k):
            off = shape_offsets(k, m)
            for p in (2, 3, 7, 11, 13, 17, 19, 23):
                nu = len({o % p for o in off})
                assert nu < p, (k, m, p)


def test_exceptional_instances():
    """The only realisations of obstructed shapes are the p = 5 anomalies."""
    inst_21 = exceptional_instances(shape_offsets(2, 1), 5)
    assert len(inst_21) == 1
    assert inst_21[0]["p"] == 5
    assert inst_21[0]["members"] == [5, 7, 11, 13, 17, 19]

    inst_41 = exceptional_instances(shape_offsets(4, 1), 5)
    assert len(inst_41) == 1
    assert inst_41[0]["p"] == 5
    assert inst_41[0]["members"] == [5, 7, 11, 13, 29, 31]

    assert exceptional_instances(shape_offsets(4, 3), 5) == []


def test_count_shape_direct_matches_probe():
    """Direct sieve counts of the shapes used by ``probe_sext.py``."""
    assert count_shape_direct(10_000_000, (0, 2, 6, 8)) == 899
    assert count_shape_direct(10_000_000, (0, 2, 6, 8, 12, 14)) == 1
    assert count_shape_direct(10_000_000, (0, 2, 6, 8, 18, 20)) == 35
    assert count_shape_direct(10_000_000, (0, 2, 12, 14, 18, 20)) == 34
    # two interior twin pairs -> 8 offsets -> inadmissible mod 5
    assert count_shape_direct(10_000_000,
                              (0, 2, 6, 8, 12, 14, 18, 20)) == 0


def test_four_tuple_series_wrapper_matches_singular_module():
    """The thin wrapper returns the same values as the singular module."""
    from twinsieve.singular import quadruplet_singular_series_many
    a = four_tuple_series_many(10, cutoff=PROBE_CUTOFF)
    b = quadruplet_singular_series_many(10, cutoff=PROBE_CUTOFF)
    assert np.allclose(a, b, rtol=0, atol=0)


@pytest.mark.parametrize("x", [1_000_000, 10_000_000])
def test_twin_gap_structure_closes(x):
    """A_k = B_k - |pairs with an interior twin pair| exactly.

    Two independent paths are used: ``A_k`` comes from the consecutive-gap
    histogram, ``B_k`` and the interior counts from intersection of the
    twin-start set; the identity must hold exactly for every k.
    """
    twins = collect_twins(x, block_ints=2_000_000, workers=1)
    st = twin_gap_structure(twins, k_max=4)
    for k in range(1, 5):
        assert st.b_k[k] - st.interior_union[k] == st.a_k.get(k, 0), k
    # interior counts are a subset of B_k
    for k in range(1, 5):
        for m in range(1, k):
            assert st.interior[(k, m)] <= st.b_k[k]
    # the union is at most the sum over m (a pair may carry two interiors)
    for k in range(2, 5):
        assert st.interior_union[k] <= sum(
            st.interior[(k, m)] for m in range(1, k))


def test_interior_counts_match_the_admissibility_rule():
    """Where the rule says "obstructed", only the p = 5 anomaly can occur.

    An obstructed shape has one member divisible by 5, so a realisation
    requires that member to *equal* 5.  The start ``p`` is then forced:
    ``p = 5 - o`` for one of the offsets, and every candidate is checked
    for primality.  Hence the measured interior count of an obstructed
    shape must equal the number of its exceptional instances -- never more,
    and zero when no candidate works.
    """
    x = 1_000_000
    twins = collect_twins(x, block_ints=2_000_000, workers=1)
    st = twin_gap_structure(twins, k_max=6)
    checked_obstructed = 0
    for k in range(2, 7):
        for m in range(1, k):
            rule = obstruction_rule(k, m)
            cnt = st.interior[(k, m)]
            if rule is None:
                assert cnt >= 0
                continue
            checked_obstructed += 1
            expected = len(exceptional_instances(shape_offsets(k, m), rule,
                                                max_n=x))
            assert cnt == expected, (k, m, cnt, expected)
    assert checked_obstructed >= 3


def test_admissible_shapes_have_interior_instances():
    """Admissible shapes really occur in the data (x <= 1e7).

    Counts come from the ``probe_sext.py`` measurement: 35, 34 and 71 for
    the admissible shapes (k, m) = (3, 1), (3, 2) and (4, 2).
    """
    twins = collect_twins(10_000_000, block_ints=2_000_000, workers=1)
    st = twin_gap_structure(twins, k_max=4)
    assert st.interior[(3, 1)] == 35
    assert st.interior[(3, 2)] == 34
    assert st.interior[(4, 2)] == 71


def test_singular_series_grows_with_cutoff_consistently():
    """The 6-tuple series must not depend on the cutoff beyond truncation.

    Two cutoffs that are both large must agree to the accuracy of the
    neglected tail (relative error below 1e-6 at cutoff 2e5 vs 1e6).
    """
    d1 = series_detail((0, 2, 6, 8, 18, 20), cutoff=200_000)
    d2 = series_detail((0, 2, 6, 8, 18, 20), cutoff=1_000_000)
    assert d1.singular == pytest.approx(d2.singular, rel=1e-6)
    assert math.isfinite(d2.singular)
