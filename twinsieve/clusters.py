"""Twin *clusters*: constellations built from several twin pairs, and the
arithmetic obstruction hierarchy that decides whether they can occur.

First principles
----------------
A twin pair at block ``b`` (blocks measured in steps of 6) means the two
numbers ``6b`` and ``6b+2``.  A *cluster* of ``r`` interior twin pairs
between an endpoint pair at block ``0`` and one at block ``k`` has the offset
set

    C(0, m_1, ..., m_r, k) = {0, 2} u {6 m_i, 6 m_i + 2} u {6 k, 6 k + 2},

i.e. ``N = 2r + 4`` members (``r`` interior pairs plus two endpoint pairs).

A constellation is *admissible* unless some prime ``q`` has all ``q``
residue classes covered by the offsets.  Two structural facts follow
immediately and are the whole content of this module:

1. ``q = 2`` never obstructs: every offset is even, so ``nu_2 = 1 < 2``.
2. ``q = 3`` never obstructs: every offset is ``0`` or ``2 (mod 3)``, so
   ``nu_3 <= 2 < 3``.

Therefore the obstruction primes of a twin cluster are exactly the primes

    q in {5, 7, 11, 13, ...} with  q <= N = 2r + 4,

because ``nu_q <= N`` can only reach ``q`` when ``q <= N``.  This yields the
**obstruction hierarchy**:

    r = 1 (N = 6):   q = 5 only            -- the rule already established
    r = 2 (N = 8):   q = 5 and q = 7       -- a second, previously
                                              unexamined obstruction layer
    r = 3 (N = 10):  q = 5, 7
    r = 4 (N = 12):  q = 5, 7, 11

Modulo ``q`` the offsets of a cluster are

    {0, 2} u {6 m_i, 6 m_i + 2} u {6 k, 6 k + 2},

and since ``6`` is invertible mod every ``q >= 5`` the positions ``m_i`` act
as free parameters: the shape is obstructed mod ``q`` iff those residues
cover all of ``Z/qZ``.

Exceptional instances
----------------------
When a shape is obstructed at ``q`` it can still occur when one of its
members *equals* ``q``.  All offsets are even, so a member equal to ``q``
forces the start ``p = q - o``; for ``q = 7`` the only viable candidate is
``p = 5`` (the exceptional twin pair ``(5, 7)``), and for ``q = 5`` it is
``p = 5`` or ``p = 3``.  :func:`twinsieve.sextuplet.exceptional_instances`
enumerates such candidates exactly.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from .hlcount import primality_sieve

__all__ = [
    "block_offsets",
    "nu_p",
    "obstruction_primes",
    "cluster_admissible",
    "ClusterShape",
    "classify_blocks",
    "enumerate_block_patterns",
    "block_residues",
    "run_count",
    "obstructed_at_q",
    "obstruction_primes_closed",
    "possible_obstruction_primes",
]


def block_offsets(blocks) -> tuple[int, ...]:
    """Offset set of the twin pairs sitting at the given blocks.

    ``blocks = (0, 1, 3)`` gives ``(0, 2, 6, 8, 18, 20)``.
    """
    out: set[int] = set()
    for b in blocks:
        b = int(b)
        out.add(6 * b)
        out.add(6 * b + 2)
    return tuple(sorted(out))


def nu_p(offsets, p: int) -> int:
    """Number of distinct residue classes of ``offsets`` modulo ``p``."""
    p = int(p)
    if p < 2:
        raise ValueError("p must be >= 2")
    return len({int(o) % p for o in offsets})


def obstruction_primes(offsets) -> list[int]:
    """All primes ``q`` for which the offsets cover every residue class mod q.

    Only primes ``q <= min(N, D)`` can obstruct: for ``q > N`` the offsets
    occupy at most ``N < q`` classes, and for ``q > D`` (span) they are all
    distinct modulo ``q``.
    """
    off = tuple(sorted({int(o) for o in offsets}))
    n = len(off)
    if n == 0:
        return []
    span = off[-1] - off[0]
    limit = min(n, span)
    if limit < 2:
        return []
    flags = primality_sieve(limit)
    out: list[int] = []
    for q in range(2, limit + 1):
        if flags[q] and nu_p(off, q) == q:
            out.append(q)
    return out


def cluster_admissible(offsets) -> bool:
    """``True`` iff no prime covers all residue classes of the offsets."""
    return not obstruction_primes(offsets)


@dataclass
class ClusterShape:
    """A twin-cluster shape together with its arithmetic classification."""

    blocks: tuple[int, ...]
    offsets: tuple[int, ...]
    n_members: int
    obstruction_primes: list[int]

    @property
    def admissible(self) -> bool:
        return not self.obstruction_primes

    def as_dict(self) -> dict:
        return {
            "blocks": list(self.blocks),
            "offsets": list(self.offsets),
            "n_members": self.n_members,
            "obstruction_primes": list(self.obstruction_primes),
            "admissible": self.admissible,
        }


def classify_blocks(blocks) -> ClusterShape:
    """Classify the cluster shape given by its block indices."""
    bl = tuple(sorted({int(b) for b in blocks}))
    off = block_offsets(bl)
    return ClusterShape(blocks=bl, offsets=off, n_members=len(off),
                        obstruction_primes=obstruction_primes(off))


def enumerate_block_patterns(r: int, k_max: int):
    """All cluster shapes with ``r`` interior twin pairs.

    A shape is ``(0, m_1, ..., m_r, k)`` with ``1 <= m_1 < ... < m_r < k <=
    k_max``.  Yields :class:`ClusterShape` objects in lexicographic order of
    the block tuple.
    """
    r = int(r)
    k_max = int(k_max)
    if r < 0:
        raise ValueError("r must be >= 0")
    if r == 0:
        for k in range(1, k_max + 1):
            yield classify_blocks((0, k))
        return
    for k in range(r + 1, k_max + 1):
        for mids in _combinations(range(1, k), r):
            yield classify_blocks((0,) + mids + (k,))


def _combinations(items, r):
    if r == 0:
        yield ()
        return
    items = list(items)
    for i in range(len(items) - r + 1):
        for tail in _combinations(items[i + 1:], r - 1):
            yield (items[i],) + tail


# ---------------------------------------------------------------------------
# Closed-form obstruction criterion (no enumeration of shapes involved)
# ---------------------------------------------------------------------------
#
# The twin pair sitting at block ``b`` contributes the offsets ``6b`` and
# ``6b + 2``.  For a prime ``q >= 5`` the map ``b -> 6b (mod q)`` is a
# bijection, so with
#
#     C = { 6b mod q : b in blocks }
#
# the residue set of the whole cluster is exactly ``C u (C + 2)`` and hence
#
#     nu_q = |C u (C + 2)| = |C| + runs_q(C),
#
# where ``runs_q(C)`` is the number of maximal runs of ``C`` in the cycle
# ``x -> x + 2 (mod q)`` (a single ``q``-cycle, since ``q`` is odd).
#
# Therefore
#
#     the cluster is obstructed at q   <=>   |C| + runs_q(C) == q.        (*)
#
# Immediate consequences:
#   * ``runs_q(C) <= |C|`` and ``|C| <= P`` (``P`` = number of twin pairs),
#     so an obstruction needs ``q <= 2P = N`` -- the obstruction hierarchy,
#     now proved from (*) instead of tabulated;
#   * for a fixed ``q`` the obstruction depends only on the *run structure*
#     of the block residues, i.e. it is decidable in O(P^2) for a single
#     shape, without enumerating all shapes;
#   * ``q = 7`` is special because ``6 = -1 (mod 7)``, so the residue of a
#     block is just ``-b``: the "adjacency" relation becomes a statement
#     about differences of block indices.
#
# For ``q = 5`` and ``P = 4`` (six-member clusters, ``r = 1``) (*) reduces
# to the classical sextuplet rule: ``|C| = 4`` and one single run, i.e. the
# four block residues form four consecutive elements of the ``+2`` cycle
# modulo 5 -- exactly ``obstruction_rule`` of ``twinsieve.sextuplet``.


def block_residues(blocks, q: int) -> set[int]:
    """``C = {6b mod q : b in blocks}`` -- residues of the pairs' first member."""
    q = int(q)
    if q < 2:
        raise ValueError("q must be >= 2")
    return {(6 * int(b)) % q for b in blocks}


def run_count(c, q: int) -> int:
    """Number of maximal runs of ``c`` in the cycle ``x -> x + 2 (mod q)``."""
    q = int(q)
    if not c:
        return 0
    return sum(1 for x in c if (x + 2) % q not in c)


def obstructed_at_q(blocks, q: int) -> bool:
    """Closed-form obstruction test ``|C| + runs_q(C) == q`` (see module docs)."""
    q = int(q)
    if q < 5:
        return False
    c = block_residues(blocks, q)
    return len(c) + run_count(c, q) == q


def obstruction_primes_closed(blocks) -> list[int]:
    """Obstruction primes via the closed form; same result as the brute force.

    The prime range is the same one the brute-force test uses: ``q <= N``
    (number of members) and ``q <= span`` (largest minus smallest offset);
    for ``q > span`` all offsets are distinct modulo ``q``.
    """
    bl = tuple(sorted({int(b) for b in blocks}))
    off = block_offsets(bl)
    n = len(off)
    if n == 0:
        return []
    span = off[-1] - off[0]
    limit = min(n, span)
    if limit < 5:
        return []
    flags = primality_sieve(limit)
    return [q for q in range(5, limit + 1) if flags[q] and obstructed_at_q(bl, q)]


def possible_obstruction_primes(n_pairs: int) -> list[int]:
    """Primes that can possibly obstruct a cluster of ``n_pairs`` twin pairs.

    A cluster of ``P`` twin pairs has ``N = 2P`` members, and (*) forces
    ``q <= N = 2P``; combined with ``q >= 5`` this gives the hierarchy.
    """
    p = int(n_pairs)
    limit = 2 * p
    if limit < 5:
        return []
    flags = primality_sieve(limit)
    return [q for q in range(5, limit + 1) if flags[q]]
