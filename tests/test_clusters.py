"""Tests for the twin-cluster obstruction hierarchy (``twinsieve.clusters``).

The hierarchy is a first-principles consequence of two facts:

* every offset of a twin cluster is even  ->  ``nu_2 = 1 < 2``;
* every offset is ``0`` or ``2 (mod 3)``  ->  ``nu_3 <= 2 < 3``;

so the only possible obstruction primes are ``q >= 5`` with ``q <= N``
(``N`` = number of members), because ``nu_q <= N`` can only reach ``q`` when
``q <= N``.  ``r`` interior twin pairs give ``N = 2r + 4`` members, hence

    r = 1 (N = 6):  q = 5 only
    r = 2 (N = 8):  q = 5 and q = 7      <- the new layer
    r = 3 (N = 10): q = 5, 7
"""
from __future__ import annotations

import pytest

from twinsieve.clusters import (block_offsets, classify_blocks,
                                enumerate_block_patterns, nu_p,
                                obstruction_primes)
from twinsieve.hlcount import primality_sieve
from twinsieve.sextuplet import exceptional_instances

X = 10 ** 7
K_MAX = 12


def test_block_offsets():
    assert block_offsets((0, 1, 3)) == (0, 2, 6, 8, 18, 20)
    assert block_offsets((0, 2)) == (0, 2, 12, 14)


def test_two_and_three_never_obstruct():
    """``nu_2 = 1`` and ``nu_3 <= 2`` for every twin-cluster shape."""
    for r in (1, 2, 3):
        for sh in enumerate_block_patterns(r=r, k_max=K_MAX):
            assert nu_p(sh.offsets, 2) == 1, sh.blocks
            assert nu_p(sh.offsets, 3) <= 2, sh.blocks


@pytest.mark.parametrize("r", [1, 2, 3])
def test_obstruction_primes_are_bounded_by_member_count(r):
    """Every obstruction prime q satisfies 5 <= q <= N = 2r + 4."""
    n_members = 2 * r + 4
    for sh in enumerate_block_patterns(r=r, k_max=K_MAX):
        for q in sh.obstruction_primes:
            assert 5 <= q <= n_members, (sh.blocks, q, n_members)


def test_mod7_layer_exists_for_eight_member_clusters():
    """The second obstruction layer (q = 7) really occurs.

    Measured at k_max = 12: 8 of the 220 eight-member cluster shapes are
    obstructed mod 7 *without* being obstructed mod 5, and 16 are obstructed
    by both.
    """
    only7 = [sh for sh in enumerate_block_patterns(r=2, k_max=K_MAX)
             if sh.obstruction_primes == [7]]
    both = [sh for sh in enumerate_block_patterns(r=2, k_max=K_MAX)
            if sh.obstruction_primes == [5, 7]]
    assert len(only7) == 8, [sh.blocks for sh in only7]
    assert len(both) == 16, [sh.blocks for sh in both]
    # the layer is genuinely new: no 6-member shape is obstructed mod 7
    for sh in enumerate_block_patterns(r=1, k_max=K_MAX):
        assert 7 not in sh.obstruction_primes, sh.blocks


def test_obstruction_rule_agrees_with_the_old_mod5_rule():
    """The general obstruction test reproduces the closed-form mod-5 rule."""
    from twinsieve.sextuplet import obstruction_rule

    for k in range(2, K_MAX + 1):
        for m in range(1, k):
            off = block_offsets((0, m, k))
            obs = obstruction_primes(off)
            rule = obstruction_rule(k, m)
            assert (obs == [5]) == (rule == 5), (k, m, obs, rule)


def test_mod7_obstructed_shapes_have_no_instances():
    """Shapes obstructed mod 7 (and not mod 5) produce no instance at all.

    An exceptional instance would need a member equal to 7; all offsets are
    even, so the only candidate start is p = 5 (the pair (5, 7)), and none of
    the eight shapes has all its members prime there.
    """
    pr = primality_sieve(X + 6 * K_MAX + 2)
    only7 = [sh for sh in enumerate_block_patterns(r=2, k_max=K_MAX)
             if sh.obstruction_primes == [7]]
    for sh in only7:
        mask = pr[: X + 1].copy()
        for o in sh.offsets:
            mask &= pr[o: o + X + 1]
        assert int(mask.sum()) == 0, (sh.blocks, int(mask.sum()))
        for q in sh.obstruction_primes:
            assert exceptional_instances(sh.offsets, q, max_n=X) == [], sh.blocks


def test_blocked_shapes_produce_exactly_their_exceptional_instances():
    """Every instance of an obstructed shape is an exceptional instance.

    Measured at x = 1e7: the 19 mod-5-obstructed 6-member shapes give 9
    instances and there are exactly 9 exceptional instances; the 137
    obstructed 8-member shapes give 18 instances and 18 exceptional
    instances.
    """
    pr = primality_sieve(X + 6 * K_MAX + 2)
    for r, expected in ((1, 9), (2, 18)):
        total_inst = 0
        total_exc = 0
        for sh in enumerate_block_patterns(r=r, k_max=K_MAX):
            if sh.admissible:
                continue
            mask = pr[: X + 1].copy()
            for o in sh.offsets:
                mask &= pr[o: o + X + 1]
            total_inst += int(mask.sum())
            for q in sh.obstruction_primes:
                total_exc += len(exceptional_instances(sh.offsets, q, max_n=X))
        assert total_inst == total_exc == expected, (r, total_inst, total_exc)


def test_classify_blocks_shape():
    sh = classify_blocks((0, 1, 3))
    assert sh.offsets == (0, 2, 6, 8, 18, 20)
    assert sh.n_members == 6
    assert sh.admissible
    assert sh.as_dict()["obstruction_primes"] == []


# ---------------------------------------------------------------------------
# Closed-form obstruction criterion (*)  --  see twinsieve/clusters.py
#
# (*)   the cluster is obstructed at q  <=>  |C| + runs_q(C) == q,
#       with C = {6b mod q : b in blocks} and runs_q(C) the number of maximal
#       runs of C in the cycle x -> x + 2 (mod q).
#
# The expectations below are derived by hand from the cycle structure, not
# from the product code:  for q = 7 and P = 4 blocks, |C| <= 4 and
# runs_q(C) <= |C|, so |C| + runs = 7 forces |C| = 4 and runs = 3, i.e. the
# four block residues are pairwise distinct (6 is invertible mod 7) and the
# block residues form exactly three runs in the "+2" cycle -- equivalently:
# exactly one unordered pair of blocks differs by +-2 (mod 7).
# ---------------------------------------------------------------------------


def _mod7_rule(blocks) -> bool:
    """Independent implementation of the mod-7 rule for four-block clusters."""
    bl = sorted({int(b) for b in blocks})
    if len(bl) != 4:
        raise ValueError("the mod-7 rule below is derived for P = 4 blocks")
    if len({b % 7 for b in bl}) != 4:
        return False            # |C| < 4  ->  |C| + runs <= 6 < 7
    adj = 0
    for i in range(4):
        for j in range(i + 1, 4):
            if (bl[i] - bl[j]) % 7 in (2, 5):
                adj += 1
    return adj == 1             # runs = |C| - adj = 4 - 1 = 3


def test_closed_form_matches_brute_force_on_8651_shapes():
    """The closed form (*) reproduces the brute-force obstruction test.

    Scope: r = 1..4 (N = 6..12 members) x k_max = 8, 12, 16 -- 8651 shapes
    in total (214 + 836 + 2385 + 5216).  The two computations are independent: the brute force counts
    occupied residue classes of the offset set, the closed form counts runs of
    the block residues in the "+2" cycle.
    """
    from twinsieve.clusters import obstruction_primes_closed

    total = 0
    for r in (1, 2, 3, 4):
        for k_max in (8, 12, 16):
            for sh in enumerate_block_patterns(r=r, k_max=k_max):
                closed = obstruction_primes_closed(sh.blocks)
                assert closed == sh.obstruction_primes, (sh.blocks, closed,
                                                         sh.obstruction_primes)
                total += 1
    assert total == 8651, total


def test_hand_computed_obstruction_example():
    """blocks (0,2,3,5,6,8) -- hand-computed obstruction primes {5, 7, 11}.

    Hand computation (block residues 6b mod q, cycle x -> x + 2 mod q):
      q = 5:  C = {0,1,2,3}, |C| = 4, runs = 1  ->  4 + 1 = 5  -> blocked
      q = 7:  C = {0,1,2,4,5,6}, |C| = 6, runs = 1  ->  6 + 1 = 7  -> blocked
      q = 11: C = {0,1,3,4,7,8}, |C| = 6, runs = 5  ->  6 + 5 = 11 -> blocked
    """
    from twinsieve.clusters import obstruction_primes, obstruction_primes_closed

    blocks = (0, 2, 3, 5, 6, 8)
    assert obstruction_primes(block_offsets(blocks)) == [5, 7, 11]
    assert obstruction_primes_closed(blocks) == [5, 7, 11]


def test_mod7_rule_for_eight_member_clusters():
    """The mod-7 rule for P = 4 blocks agrees with the brute force.

    Independent sample: k_max = 20 (1140 shapes), outside the k_max = 12 range
    used when the rule was derived.
    """
    blocks_all = []
    for sh in enumerate_block_patterns(r=2, k_max=20):
        brute = 7 in sh.obstruction_primes
        assert _mod7_rule(sh.blocks) == brute, sh.blocks
        blocks_all.append(sh.blocks)
    assert len(blocks_all) == 1140, len(blocks_all)


def test_q11_layer_first_appears_at_twelve_members():
    """q = 11 cannot obstruct 10-member clusters but does obstruct 12-member.

    A cluster with P pairs has N = 2P members and (*) forces q <= N, so
    q = 11 needs N >= 11; since N = 2P is even, the first possible N is 12.
    The test checks the *enumerative* side of that statement: no 10-member
    shape is obstructed mod 11, and at least one 12-member shape is.
    """
    from twinsieve.clusters import obstruction_primes_closed

    r3 = list(enumerate_block_patterns(r=3, k_max=14))
    assert len(r3) == 1001, len(r3)
    assert not any(11 in obstruction_primes_closed(sh.blocks) for sh in r3)

    r4 = list(enumerate_block_patterns(r=4, k_max=14))
    assert len(r4) == 2002, len(r4)
    hit = [sh.blocks for sh in r4
           if 11 in obstruction_primes_closed(sh.blocks)]
    assert len(hit) == 20, len(hit)
    assert (0, 2, 3, 5, 6, 8) in hit, hit[:5]


def test_possible_obstruction_primes_follow_the_hierarchy():
    """Possible obstruction primes of a P-pair cluster: 5 <= q <= 2P."""
    from twinsieve.clusters import possible_obstruction_primes

    assert possible_obstruction_primes(3) == [5]
    assert possible_obstruction_primes(4) == [5, 7]
    assert possible_obstruction_primes(5) == [5, 7]
    assert possible_obstruction_primes(6) == [5, 7, 11]
    assert possible_obstruction_primes(7) == [5, 7, 11, 13]
    assert possible_obstruction_primes(8) == [5, 7, 11, 13]
