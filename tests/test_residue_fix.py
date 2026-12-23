# -*- coding: utf-8 -*-
"""Regression tests for the mod-6 residue defect (D39).

Before this fix, ``twinsieve.leftover._base_residue`` assumed that an even
gap admits exactly one admissible residue class mod 6.  That is false when
``3 | gap``: for ``gap = 6`` the admissible classes are ``r = 1`` and
``r = 5``, and the old code returned only the first one, so
``z_rough_survivors`` returned *half* of the survivors for every gap in
``{6, 12, 18, ...}``.

The oracle below is independent: the survivor set is recomputed in plain
Python by trial division over the primes <= z, and the admissible residue
classes are recomputed by brute force over ``r = 0..5``.

The gap classes {2, 4, 10} (3 does not divide the gap) are the ones the
published artefacts use; they are re-checked here so that the fix cannot
silently change them.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from twinsieve.leftover import (_base_residue, _base_residues,  # noqa: E402
                                _base_universe, z_rough_survivors)
from twinsieve.sieve import base_primes  # noqa: E402


def _primes_upto(n):
    out = []
    for p in base_primes(int(n) + 2):
        p = int(p)
        if p > n:
            break
        out.append(p)
    return out


def _survivors_plain(x, z, gap):
    small = _primes_upto(z)
    return [u for u in range(1, int(x) + 1)
            if all(u % q != 0 and (u + gap) % q != 0 for q in small)]


def _residues_plain(gap):
    return tuple(r for r in range(6)
                 if r % 2 == 1 and (r % 3) != 0 and ((r + gap) % 3) != 0)


# ---------------------------------------------------------------------------
# the residue classes themselves
# ---------------------------------------------------------------------------

def test_residue_cardinality():
    assert _base_residues(2) == (5,)
    assert _base_residues(4) == (1,)
    assert _base_residues(10) == (1,)
    assert _base_residues(6) == (1, 5)
    assert _base_residues(12) == (1, 5)
    assert _base_residues(18) == (1, 5)


def test_residues_match_the_brute_force_set():
    for gap in [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]:
        assert _base_residues(gap) == _residues_plain(gap), gap


def test_deprecated_single_accessor_refuses_the_ambiguous_case():
    """The old accessor must not silently pick one of the two classes."""
    assert _base_residue(2) == 5
    assert _base_residue(4) == 1
    for gap in [6, 12, 18]:
        try:
            _base_residue(gap)
        except ValueError:
            continue
        raise AssertionError("gap=%d: the accessor must refuse" % gap)


# ---------------------------------------------------------------------------
# the survivor set
# ---------------------------------------------------------------------------

def test_survivors_match_the_plain_oracle():
    for gap in [2, 4, 6, 10, 12, 18]:
        for z in [3, 5, 7, 11, 30]:
            for x in [60, 200, 1000]:
                got = [int(u) for u in z_rough_survivors(x, z, gap=gap)]
                assert got == _survivors_plain(x, z, gap), (x, z, gap)


def test_survivors_for_3_dividing_gap_use_both_residue_classes():
    """The regression itself: both admissible classes must be represented."""
    x, z, gap = 1000, 5, 6
    got = [int(u) for u in z_rough_survivors(x, z, gap=gap)]
    classes = sorted({u % 6 for u in got})
    assert classes == [1, 5], classes
    assert len(got) > len([u for u in got if u % 6 == 1])


def test_universe_contains_every_survivor():
    for gap in [2, 4, 6, 12]:
        for z in [3, 7]:
            x = 500
            uni = set(int(u) for u in _base_universe(x, gap))
            surv = [int(u) for u in z_rough_survivors(x, z, gap=gap)]
            assert set(surv) <= uni, (x, z, gap)


def test_universe_for_a_single_class_gap_is_the_old_behaviour():
    """For 3 not | gap the universe is exactly one arithmetic progression."""
    for gap, r0 in [(2, 5), (4, 1), (10, 1)]:
        uni = [int(u) for u in _base_universe(100, gap)]
        assert uni == list(range(r0, 101, 6)), (gap, uni[:5])


def test_survivor_count_is_strictly_larger_for_the_three_dividing_gap():
    """Sanity: dropping a residue class loses survivors."""
    x, z = 1000, 5
    full = len(_survivors_plain(x, z, 6))
    half = len([u for u in _survivors_plain(x, z, 6) if u % 6 == 1])
    assert full > half
