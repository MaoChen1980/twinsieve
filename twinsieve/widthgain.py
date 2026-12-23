"""M2c: the arithmetic budget of width for admissible ``k``-tuples.

First principles
----------------
The M2b line (:mod:`twinsieve.floorattain`) attaches to an admissible
``k``-tuple ``H`` the normalised margin ``rho_q = 1 - nu_q/q`` and the
shape-dependent numerator ``prod_{q <= D} (1 - nu_q/q)``.  The M2/Y2
lines then compare a *narrow* shape (the classical greedy construction,
diameter ``d_min``) with a *wide* shape, and record that the singular
series of the wide shape can be many orders of magnitude larger.  What
was missing is a **quantitative account of where the gain comes from and
what it costs**.

This module supplies that account, in exact rational arithmetic.

Setting
-------
For a shape ``H`` (a finite set of integer offsets, all even, ``0`` in
``H``) write

* ``nu_q(H)``   -- the number of residue classes occupied by ``H`` mod ``q``;
* ``D(H)``      -- the diameter ``max(H) - min(H)``;
* ``g(H)``      -- ``gcd{ o - o_0 : o in H, o != o_0 }`` (the *offset gcd*);
* ``S(H)``      -- the singular series at a fixed truncation ``Q``:

      ``S(H) = prod_{q <= Q} (1 - nu_q/q) (1 - 1/q)^{-k}``
               ``* prod_{Q < q <= Q_tail} (1 - k/q) (1 - 1/q)^{-k}``.

The factor ``prod_{q <= Q} (1 - 1/q)^{-k}`` and the whole tail are
**shape independent**, so for two shapes of the same size

      ``S(H) / S(H0) = prod_{q <= Q} (1 - nu_q(H)/q) / (1 - nu_q(H0)/q)``.   (*)

Results
-------
**M2c.1 (gain decomposition and collision accounting).**  Split (*) at
``s0 = D(H0)``:

      ``S(H)/S(H0) = C * T``,
      ``C = prod_{q <= s0} (q - nu_q(H)) / (q - nu_q(H0))``,
      ``T = prod_{s0 < q <= Q} (q - nu_q(H)) / (q - k)``.

The second identity ``nu_q(H0) = k`` for ``q > s0`` holds because two
offsets of ``H0`` differ by at most ``s0 < q``.  Every factor of ``T``
is ``>= 1`` (since ``nu_q(H) <= k``), so **the tail never costs**.

Write ``delta_q(H) = k - nu_q(H) >= 0`` for the *collision deficit* at
``q`` and

      ``mathcal{Q}(H) = { q prime : s0 < q <= D(H), delta_q(H) >= 1 }``

for the **collision primes** of ``H`` relative to the reference shape
``H0``.  Then the tail is exactly a product over collision primes,

      ``T = prod_{q in mathcal{Q}(H)} (q - nu_q(H)) / (q - k)``,

and ``T = 1`` iff ``mathcal{Q}(H)`` is empty.  Every collision prime is
paid for by an actual **collision of two offsets**: ``delta_q(H) >= 1``
means two offsets of ``H`` are congruent mod ``q``, so ``q`` divides a
non-zero difference ``o_i - o_j`` with ``|o_i - o_j| <= D(H)``.

**M2c.2 (one-class residues).**  ``nu_q(H) = 1`` iff ``q`` divides
``g(H)``.  Consequently the factor of ``T`` at ``q`` can reach its
maximum ``(q - 1)/(q - k)`` only at a prime divisor of ``g(H)``.

**M2c.3 (collision budget).**  Three facts bound the tail.

*(a) Counting.*  Each collision prime divides some difference
``|o_i - o_j|``.  All offsets are even, so every difference is a positive
even integer ``<= D(H)``; the number of *distinct odd* prime divisors of
such a difference is at most ``ceil(log_3(D(H)/2))``.  Hence

      ``|mathcal{Q}(H)| <= sum_{i<j} omega_odd(|o_i - o_j|)``
                ``<= C(k, 2) * ceil(log_3(D(H)/2))``.

*(b) Localisation of the one-class part.*  If ``q | g(H)`` then all
offsets are congruent mod ``q``, so ``H`` is a translate of ``q`` times a
set of ``k`` distinct integers and therefore ``D(H) >= q (k - 1)``.  All
project offsets are even, hence ``g(H)`` is even and an odd prime
``q | g(H)`` forces ``g(H) >= 2q``; consequently a one-class factor can
only occur at

      ``q <= D(H) / (2 (k - 1))``.

*(c) Diameter-pigeonhole lemma.*  Offsets of one residue class mod ``q``
differ by multiples of ``q``, so a class holds at most ``floor(D/q)+1``
of the ``k`` offsets; with ``nu_q`` classes occupied this gives

      ``nu_q(H) >= k q / (D(H) + q)``,

i.e. **a wide shape cannot collapse into few classes at a large prime**.

Combining (a), (b) and (c) with ``(q - nu_q)/(q - k) >= 1`` gives a
**computable upper bound on the tail**.  For each candidate prime
``q in (s0, min(D(H), Q)]`` the factor is at most

      ``(q - nu_lo(q)) / (q - k)``,
      ``nu_lo(q) = 1`` if ``q | g(H)``, else ``max(2, ceil(k q/(D(H)+q)))``,

and at most ``m = min(#candidates, C(k,2) * ceil(log_3(D(H)/2)))`` primes
can contribute at all.  Since every factor is ``>= 1``, the largest
admissible product is obtained from the ``m`` largest factors.

**The core part (``q <= s0``) is computed, not bounded.**  For a *pair of
known* shapes the core ratio is an exact rational, so this module bounds
only the tail and multiplies the two.  Any *uniform* bound on the core
would be vacuous: at a prime where the base shape is one class short the
denominator ``q - nu_q(base)`` equals 1, so a product over the small
primes is astronomically large (the measured slack of such a uniform
bound is ``~1e22``).  The tail bound is valid; it is **not claimed to be
sharp** (the measured gains sit below it, see the ``slack`` field).

**M2c.6 (tight primes and the extension-density theorem).**  A prime
``q`` is *tight* for ``H`` when the offsets occupy exactly ``q - 1``
residue classes mod ``q``; the single unoccupied class ``c_q`` is then
the only class that a new offset may not fall into.  For an **admissible**
shape the admissible even extensions of ``H`` are governed by the tight
primes alone: an even offset ``t`` extends ``H`` iff ``t mod q != c_q``
for every tight ``q``.  The Chinese remainder theorem then gives the
extension density ``prod_{q in T} (1 - 1/q)`` with counting error
``O(prod_{q in T} q)``.  The theorem is stated for admissible shapes only
(it uses ``nu_q <= q - 1``); an obstructed shape is refused with a
``ValueError`` rather than answered with a meaningless density.

**M2c.7 (occupancy profile -- where the gain sits).**  The per-prime
occupancy comparison of two shapes localises the gain.  On the scanned
points the **core** region (``q <= D(base)``) carries the dominant share
of the ratio (measured ``core_share`` between 0.9 and 1.0), while the
tail ratio stays close to 1: the narrow shape is **pinned** at
``nu_q = q - 1`` (tight) or ``nu_q = q - 2`` (near obstruction) at
several small primes, and the wide shape is not.  The width gain is
therefore produced by *near-obstruction pinning* of the narrow shape at
small primes -- not by the tail, which is the earlier (now superseded)
hypothesis recorded in the git history of this file.

**M2c.4 (tight-prime compression).**  The *tight primes* of ``H`` are the
primes attaining ``rho_min(H) = min_q (1 - nu_q/q)``.  When the tight
prime ``p`` satisfies ``p <= k`` admissibility gives ``nu_p <= p - 1``,
and ``rho_min = 1/p`` is exactly the case ``nu_p = p - 1`` (*one class
short*).  Such a shape must contain two offsets congruent mod ``p``,
hence ``D(H) >= p``.  Compressing the tight prime from ``P(k)`` (the
largest prime ``<= k``) to a smaller prime ``p`` therefore *widens* the
margin (``1/p > 1/P(k)``) and costs at least the span ``p``.  Since the
floor ``B(k)`` is attained by the narrow shapes (M2.15/M2.16), a wide
shape whose tight prime is ``< P(k)`` **beats the floor margin**.

**M2c.5 (width effect, with a small-``k`` caveat).**  Three shapes of
the same size are compared: the greedy narrow shape, the local search
**restricted to the greedy diameter**, and randomised narrow shapes at
the same diameter budget.  For ``k >= 50`` the span-matched search does
not beat the greedy shape at all (ratio exactly 1.0) while the
unrestricted search gains between ``5.6e5`` and ``8.8e7``; randomised
narrow shapes never produce an admissible candidate at all.  For
``k = 20`` the span-matched search *does* beat the greedy shape, but
only by a factor 1.1 -- so at small ``k`` there is a small genuine search
effect (the greedy construction is not optimal at its own diameter),
while the width effect is three to eight orders of magnitude larger.
The gain is therefore a **width effect**, not a search artefact; the
``k = 20`` caveat is measured and reported, not smoothed away.

Scope
-----
Everything here is exact rational arithmetic on finite shapes plus
finite-range enumeration.  This module is **not** a new sieve principle;
it does not prove or disprove the twin-prime conjecture; and the
sharpness of the bounds is **not** claimed -- the local search used to
produce wide shapes returns a *lower bound* for the optimum.
"""

from __future__ import annotations

import math
from fractions import Fraction

from . import clusters, margin
from . import tuplegen as _tl

__all__ = [
    "offset_gcd",
    "one_class_primes",
    "tight_primes",
    "tight_prime_set",
    "extension_density",
    "gain_decomposition",
    "collision_accounting",
    "budget_bound_for_shapes",
    "occupancy_gain",
    "nu_distribution",
    "width_scan",
    "span_matched_control",
    "exact_optimum_at_diameter",
    "Q_SERIES",
    "Q_TAIL",
]

Q_SERIES = _tl.Q_SERIES
Q_TAIL = _tl.Q_TAIL


# ---------------------------------------------------------------------------
# basic shape arithmetic
# ---------------------------------------------------------------------------


def offset_gcd(offsets) -> int:
    """``g(H) = gcd{ o - o_0 : o in H, o != o_0 }`` (0 if ``|H| = 1``).

    The value is the arithmetic obstruction of M2c.2/M2c.3: a prime
    ``q`` occupies a **single** residue class of ``H`` exactly when it
    divides this gcd.
    """
    offs = sorted({int(o) for o in offsets})
    if len(offs) < 2:
        return 0
    o0 = offs[0]
    g = 0
    for o in offs[1:]:
        g = math.gcd(g, abs(o - o0))
    return int(g)


def _odd_prime_divisors(n: int, primes) -> list[int]:
    """Distinct **odd** prime divisors of ``n`` (from the given prime list)."""
    n = abs(int(n))
    if n <= 1:
        return []
    return [int(q) for q in primes if q >= 3 and n % int(q) == 0]


def one_class_primes(offsets, primes=None) -> list[int]:
    """The primes ``q`` for which ``H`` occupies a single residue class.

    Equivalently ``q | g(H)`` (M2c.2).  ``primes`` defaults to the odd
    primes up to the diameter.
    """
    offs = tuple(int(o) for o in offsets)
    if primes is None:
        primes = [q for q in _tl.primes_upto(max(offs[-1] - offs[0], 3)) if q >= 3]
    g = offset_gcd(offs)
    if g <= 1:
        return []
    out = []
    for q in primes:
        q = int(q)
        if q >= 3 and g % q == 0:
            out.append(q)
    return out


def tight_primes(offsets, primes=None) -> tuple[Fraction, list[int]]:
    """``(rho_min, tight primes)`` -- the M2b margin coordinate.

    The tight primes are the primes at which the normalised margin
    ``1 - nu_q/q`` is smallest; ``rho_min`` is that minimum.
    """
    offs = tuple(int(o) for o in offsets)
    if primes is None:
        primes = [q for q in _tl.primes_upto(max(offs[-1] - offs[0], 3)) if q >= 3]
    prof = {}
    for q in primes:
        q = int(q)
        if q < 3:
            continue
        prof[q] = Fraction(q - _tl.nu_q(offs, q), q)
    if not prof:
        return Fraction(0), []
    lo = min(prof.values())
    return lo, sorted(q for q, v in prof.items() if v == lo)


# ---------------------------------------------------------------------------
# M2c.1: the gain decomposition
# ---------------------------------------------------------------------------


def gain_decomposition(offsets, base_offsets, primes=None, q_limit: int = Q_SERIES) -> dict:
    """Split ``S(offsets) / S(base_offsets)`` into a core and a tail part.

    ``base_offsets`` is the *narrow* reference shape (typically the
    greedy construction); ``offsets`` is the wide shape.  The ratio is
    returned as an exact :class:`~fractions.Fraction`.

    The split point is ``s0 = D(base_offsets)``: for ``q > s0`` the base
    shape occupies ``k`` distinct classes, so its factor is ``(q-k)/q``
    and the tail factor of the wide shape is ``(q - nu_q)/(q - k) >= 1``.
    The returned ``tail_primes`` are the **collision primes** of M2c.1.
    """
    h = tuple(int(o) for o in offsets)
    h0 = tuple(int(o) for o in base_offsets)
    k = len(h)
    if len(h0) != k:
        raise ValueError("the two shapes must have the same size")
    s0 = max(h0) - min(h0)
    if primes is None:
        primes = _tl.primes_upto(q_limit)
    primes = [int(q) for q in primes if 3 <= int(q) <= q_limit]

    core = Fraction(1)
    tail = Fraction(1)
    terms = []
    tail_primes = []
    for q in primes:
        q = int(q)
        if q > s0:
            nu_h = _tl.nu_q(h, q)
            nu_h0 = k            # offsets of the base shape differ by < q
            if nu_h >= q:
                raise ValueError("shape is obstructed at q=%d" % q)
            num = Fraction(q - nu_h, q - nu_h0)
            tail *= num
            if num != 1:
                terms.append({"q": q, "nu_wide": nu_h, "nu_narrow": nu_h0,
                              "factor": num, "region": "tail"})
                tail_primes.append(q)
        else:
            nu_h = _tl.nu_q(h, q)
            nu_h0 = _tl.nu_q(h0, q)
            if nu_h >= q or nu_h0 >= q:
                raise ValueError("shape is obstructed at q=%d" % q)
            num = Fraction(q - nu_h, q - nu_h0)
            core *= num
            if num != 1:
                terms.append({"q": q, "nu_wide": nu_h, "nu_narrow": nu_h0,
                              "factor": num, "region": "core"})
    return {
        "k": k,
        "narrow_span": s0,
        "wide_span": max(h) - min(h),
        "core_ratio": core,
        "tail_ratio": tail,
        "total_ratio": core * tail,
        "tail_ratio_ge_1": tail >= 1,
        "n_terms": len(terms),
        "n_tail_primes": len(tail_primes),
        "tail_primes": tail_primes[:32],
        "terms": terms,
        "q_limit": int(q_limit),
    }


# ---------------------------------------------------------------------------
# M2c.1 (second half) / M2c.3: collision accounting
# ---------------------------------------------------------------------------


def collision_accounting(offsets, base_offsets, primes=None,
                         q_limit: int = Q_SERIES) -> dict:
    """The collision primes of ``H`` relative to ``H0``, with witnesses.

    A *collision prime* is a prime ``q > s0 = D(H0)`` at which the wide
    shape ``H`` occupies fewer than ``k`` residue classes, i.e. two of its
    offsets coincide mod ``q``.  Each such prime is witnessed by at
    least one pair of offsets whose difference is divisible by ``q``.

    The module returns the witnesses (the colliding pairs), the exact
    number of collision primes, and the budget of M2c.3(a):

        ``|mathcal{Q}(H)| <= sum_{i<j} omega_odd(|o_i - o_j|)``
                  ``<= C(k, 2) * ceil(log_3(D(H)/2))``.
    """
    h = tuple(int(o) for o in offsets)
    h0 = tuple(int(o) for o in base_offsets)
    k = len(h)
    if len(h0) != k:
        raise ValueError("the two shapes must have the same size")
    s0 = max(h0) - min(h0)
    diameter = max(h) - min(h)
    if primes is None:
        primes = _tl.primes_upto(q_limit)
    primes = [int(q) for q in primes if 3 <= int(q) <= q_limit]

    collisions = []
    for q in primes:
        q = int(q)
        if q <= s0 or q > diameter:
            continue
        nu = _tl.nu_q(h, q)
        if nu >= k:
            continue
        # witnesses: pairs of offsets congruent mod q
        witnesses = []
        for i in range(k):
            for j in range(i + 1, k):
                if (h[i] - h[j]) % q == 0:
                    witnesses.append({"i": i, "j": j,
                                      "difference": abs(h[i] - h[j])})
        collisions.append({"q": q, "nu_wide": nu, "delta": k - nu,
                           "n_witness_pairs": len(witnesses),
                           "witness_differences": sorted({w["difference"]
                                                          for w in witnesses})})

    # budget (a): distinct odd prime divisors of the differences
    odd_div_total = 0
    per_pair = []
    for i in range(k):
        for j in range(i + 1, k):
            d = abs(h[i] - h[j])
            if d == 0:
                continue
            divs = _odd_prime_divisors(d, primes)
            odd_div_total += len(divs)
            per_pair.append({"difference": d, "n_odd_prime_divisors": len(divs)})
    max_odd_div = 0
    if diameter >= 2:
        max_odd_div = int(math.ceil(math.log(max(diameter / 2.0, 1.0), 3)))
    pair_budget = (k * (k - 1) // 2) * max_odd_div
    return {
        "k": k,
        "narrow_span": s0,
        "wide_span": diameter,
        "n_collision_primes": len(collisions),
        "collisions": collisions[:64],
        "sum_odd_divisors_of_differences": odd_div_total,
        "max_odd_divisors_per_difference": max_odd_div,
        "pair_budget": pair_budget,
        "budget_holds": len(collisions) <= pair_budget,
        "one_class_span_limit": diameter // (2 * (k - 1)) if k > 1 else 0,
        "offset_gcd": offset_gcd(h),
    }


# ---------------------------------------------------------------------------
# M2c.3: the collision budget bound
# ---------------------------------------------------------------------------


def budget_bound_for_shapes(offsets, base_offsets, primes=None,
                            q_limit: int = Q_SERIES) -> dict:
    """The computable upper bound of M2c.3 on the **tail** gain.

    The bound is built from three pieces:

    * **core** (``q <= narrow_span``): the wide shape satisfies
      ``nu_q >= 1``, so the factor is at most ``(q - 1)/(q - nu_q(base))``;
    * **tail, one-class part**: a factor may reach ``(q - 1)/(q - k)``
      only when ``nu_q(wide) = 1``, which by M2c.2 means ``q | g(wide)``;
    * **tail, rest**: every other collision prime has ``nu_q >= 2`` and
      therefore contributes at most ``(q - 2)/(q - k)``.

    Two arithmetic facts sharpen the tail:

    * all project offsets are **even**, hence ``g(wide)`` is even and an
      odd prime ``q | g(wide)`` forces ``g(wide) >= 2q``;
    * ``q | g(wide)`` forces ``D(wide) >= g(wide) (k - 1) >= 2q (k - 1)``.

    Consequently a one-class factor can only occur at
    ``q <= wide_span / (2 (k - 1))``.

    On top of that, the number of contributing primes is bounded by the
    **collision budget** of M2c.3(a): a collision prime divides a
    difference of the wide shape, and a positive even difference
    ``<= D`` has at most ``ceil(log_3(D/2))`` distinct odd prime
    divisors, so there are at most ``C(k,2) * ceil(log_3(D/2))`` of
    them.  Only the smallest such primes can carry the largest factors
    (``(q-1)/(q-k)`` decreases in ``q``), hence the bound multiplies
    the maximal factor over at most ``m`` primes, where ``m`` is the
    smaller of the budget and the number of primes in the interval.

    The bound is valid but **not claimed to be sharp**: the measured
    gains sit below it (see the ``slack`` field).
    """
    h = tuple(int(o) for o in offsets)
    h0 = tuple(int(o) for o in base_offsets)
    k = len(h)
    if len(h0) != k:
        raise ValueError("the two shapes must have the same size")
    wide_span = max(h) - min(h)
    narrow_span = max(h0) - min(h0)
    g = offset_gcd(h)
    if primes is None:
        primes = _tl.primes_upto(q_limit)
    primes = [int(q) for q in primes if 3 <= int(q) <= q_limit]

    # The core part (q <= narrow_span) is *exact* for a pair of known
    # shapes; it is computed, not bounded.  A uniform bound on it is
    # worthless: at a prime where the base shape is one class short the
    # denominator q - nu_q(base) is 1 and the factor is q - nu_q(wide),
    # so a product over the small primes is astronomically large (the
    # measured slack of such a uniform bound is ~1e22).  This function
    # therefore bounds the *tail* and multiplies it with the exact core
    # ratio, which is what `total_bound` reports.
    dec = gain_decomposition(h, h0, primes=primes, q_limit=q_limit)
    core_ratio = dec["core_ratio"]
    tail_ratio = dec["tail_ratio"]

    # one-class primes may only occur at q <= wide_span / (2 (k - 1))
    q_one_class_max = wide_span // (2 * (k - 1)) if k > 1 else 0

    # candidate collision primes: the primes in (narrow_span, wide_span]
    candidates = [q for q in primes if narrow_span < q <= min(wide_span, q_limit)]
    one_class_used = [q for q in candidates
                      if g > 0 and g % q == 0 and q <= q_one_class_max]

    # M2c.3(a): the number of collision primes is bounded by the
    # odd-prime-divisor count of the differences of the wide shape.
    if wide_span >= 2:
        max_odd_div = int(math.ceil(math.log(max(wide_span / 2.0, 1.0), 3)))
    else:
        max_odd_div = 0
    pair_budget = (k * (k - 1) // 2) * max_odd_div

    # Per-prime factor bound, using
    #   nu_q(wide) = 1              if q | g(wide)      (M2c.2 / M2c.3b)
    #   nu_q(wide) >= 2             if q does not divide g(wide)
    #   nu_q(wide) >= k q / (D+q)   by the diameter-pigeonhole lemma
    #                              (M2c.3c)
    per_prime = []
    for q in candidates:
        if q <= k:
            continue
        if q in one_class_used:
            nu_lo = 1
        else:
            nu_lo = max(2, -(-k * q // (wide_span + q)))
        if nu_lo >= q:
            continue
        per_prime.append((q, Fraction(q - nu_lo, q - k)))
    # every factor is >= 1, so the largest admissible product uses the
    # largest factors
    per_prime.sort(key=lambda t: (-t[1], t[0]))

    # at most `m` primes can contribute (M2c.3a)
    m = min(len(per_prime), pair_budget)
    chosen = per_prime[:m]
    tail_bound = Fraction(1)
    for q, f in chosen:
        tail_bound *= f
    total_bound = core_ratio * tail_bound
    return {
        "k": k,
        "narrow_span": narrow_span,
        "wide_span": wide_span,
        "offset_gcd": g,
        "one_class_span_limit": q_one_class_max,
        "one_class_primes_used": one_class_used,
        "core_ratio": core_ratio,
        "tail_ratio": tail_ratio,
        "total_ratio": dec["total_ratio"],
        "tail_bound": tail_bound,
        "total_bound": total_bound,
        "n_candidate_primes": len(candidates),
        "n_bounded_primes": len(per_prime),
        "pair_budget": pair_budget,
        "m_used": len(chosen),
        "base_offsets": list(h0),
        "wide_offsets": list(h),
        "q_limit": int(q_limit),
    }


# ---------------------------------------------------------------------------
# M2c.6: tight primes and the CRT extension-density theorem
# ---------------------------------------------------------------------------


def _free_class(offsets, q: int):
    """The single unoccupied residue class, or ``None``.

    Returns the free class when the offsets occupy exactly ``q - 1``
    classes mod ``q`` (the shape is *one class short*), else ``None``.
    """
    occupied = {int(o) % int(q) for o in offsets}
    if len(occupied) != int(q) - 1:
        return None
    for c in range(int(q)):
        if c not in occupied:
            return c
    return None


def _obstruction_primes(offsets, k: int) -> list[int]:
    """The odd primes that **cover all residue classes** of ``offsets``.

    Admissibility of a ``k``-tuple is exactly the absence of such a prime;
    only odd primes ``q <= k`` can obstruct (a prime ``q > k`` has more
    classes than the ``k`` offsets, and ``q = 2`` is handled by the parity
    convention that all offsets are even).
    """
    offs = tuple(int(o) for o in offsets)
    out = []
    for q in _tl.primes_upto(k):
        if q < 3:
            continue
        if len({o % q for o in offs}) >= q:
            out.append(int(q))
    return out


def _require_admissible(offsets, k: int) -> None:
    """Raise ``ValueError`` unless ``offsets`` is an admissible shape.

    The M2c.6 extension-density theorem is a statement about **admissible**
    shapes: the tight-prime description of the extension set uses
    ``nu_q(H) <= q - 1``, which is exactly what admissibility buys.  On an
    obstructed shape the tight-prime set is still computable but the
    theorem does not apply, so the function refuses rather than silently
    returning a wrong density.
    """
    obs = _obstruction_primes(offsets, k)
    if obs:
        raise ValueError(
            "the shape must be admissible; obstructed by prime(s) %s"
            % (obs,)
        )


def tight_prime_set(offsets, k=None, primes=None) -> dict:
    """The **tight primes** of a shape: the primes at which it is one class
    short.

    A prime ``q`` is tight for ``H`` when the offsets occupy exactly
    ``q - 1`` residue classes mod ``q``; the remaining class ``c_q`` is the
    *free class*.  Admissibility (``nu_q < q``) forces ``nu_q <= q - 1``,
    so ``q - 1`` is the worst admissible occupancy, and the free class is
    then the only class that a new offset may not fall into.

    All primes up to ``max(D(H), k + 1)`` are inspected: above the span
    the offsets occupy ``k`` classes, so the only tight prime beyond the
    span can be ``q = k + 1``.
    """
    offs = tuple(int(o) for o in offsets)
    k = int(k) if k is not None else len(offs)
    span = max(offs) - min(offs)
    limit = max(span, k + 1)
    if primes is None:
        primes = _tl.primes_upto(limit)
    tight = {}
    for q in primes:
        q = int(q)
        if q < 3 or q > limit:
            continue
        free = _free_class(offs, q)
        if free is not None:
            tight[q] = free
    return {
        "k": k,
        "span": span,
        "tight_primes": tight,
        "tight_primes_list": sorted(tight),
        "n_tight": len(tight),
        "checked_upto": limit,
        "admissible": not _obstruction_primes(offs, k),
    }


def extension_density(offsets, k=None, primes=None, window=None) -> dict:
    """M2c.6: the **extension density theorem**.

    Let ``H`` be an admissible shape and ``T`` its set of tight primes.
    An even offset ``t`` (not already in ``H``) extends ``H`` to an
    admissible shape iff

        ``t mod q != c_q``   for every ``q in T``.

    Indeed, if ``nu_q(H) <= q - 2`` then adding one offset keeps
    ``nu_q <= q - 1``; if ``nu_q(H) = q - 1`` the new offset must avoid
    the single free class.  The forbidden conditions are congruences
    modulo **distinct primes**, so the Chinese remainder theorem gives

        ``#{admissible even extensions in [lo, hi]}``
            ``= (number of even candidates) * prod_{q in T} (1 - 1/q)``
            ``+ O(prod_{q in T} q)``.

    The density ``prod_{q in T} (1 - 1/q)`` is thus the exact rate at
    which a shape can be extended, and it is governed *entirely* by the
    tight primes.  With ``window=(lo, hi)`` the count is verified by
    brute force against a **direct** admissibility test (not against the
    congruence criterion, which would be circular).
    """
    offs = tuple(int(o) for o in offsets)
    k = int(k) if k is not None else len(offs)
    _require_admissible(offs, k)
    ts = tight_prime_set(offs, k, primes)
    density = Fraction(1)
    modulus = 1
    for q in ts["tight_primes_list"]:
        density *= Fraction(q - 1, q)
        modulus *= q
    out = {
        "k": k,
        "span": ts["span"],
        "tight_primes": ts["tight_primes"],
        "n_tight": ts["n_tight"],
        "crt_density": density,
        "crt_modulus": modulus,
    }
    if window is not None:
        lo, hi = int(window[0]), int(window[1])
        occupied = set(offs)
        top = max(hi, ts["span"])
        ext_primes = [q for q in _tl.primes_upto(top) if q >= 3]
        n_even = 0
        n_ok = 0
        for t in range(lo, hi + 1):
            if t % 2 != 0:
                continue
            if t in occupied:
                continue
            n_even += 1
            ok = True
            for q in ext_primes:
                if len({(o % q) for o in offs} | {t % q}) >= q:
                    ok = False
                    break
            if ok:
                n_ok += 1
        predicted = n_even * density
        out.update({
            "window": [lo, hi],
            "n_even_candidates": n_even,
            "n_admissible_extensions": n_ok,
            "predicted": float(predicted),
            "deviation": n_ok - float(predicted),
            "error_bound": modulus,
            "within_crt_error": abs(n_ok - float(predicted)) <= modulus,
        })
    return out


# ---------------------------------------------------------------------------
# M2c.7: the occupancy profile -- where the width gain actually sits
# ---------------------------------------------------------------------------


def occupancy_gain(offsets, base_offsets, primes=None,
                   q_limit: int = Q_SERIES) -> dict:
    """Per-prime occupancy comparison of a wide shape against a narrow one.

    The singular-series numerator of a shape is
    ``prod_q (1 - nu_q/q)``, so the ratio of two shapes is a product of
    **per-prime occupancy ratios**.  This function lists them, marks the
    primes at which either shape is one class short (**tight**), and
    separates the *core* region (``q <= D(base)``) from the tail.

    The measurement that matters for M2c.7 is the share of the gain that
    comes from the core region and the number of primes at which the
    narrow shape is *near* obstruction (``nu_q >= q - 2``) while the wide
    shape is not.
    """
    h = tuple(int(o) for o in offsets)
    h0 = tuple(int(o) for o in base_offsets)
    k = len(h)
    if len(h0) != k:
        raise ValueError("the two shapes must have the same size")
    s0 = max(h0) - min(h0)
    if primes is None:
        primes = _tl.primes_upto(q_limit)
    rows = []
    core = Fraction(1)
    tail = Fraction(1)
    n_tight_narrow = 0
    n_tight_wide = 0
    n_near_narrow = 0
    n_gain_primes = 0
    for q in primes:
        q = int(q)
        if q < 3:
            continue
        nu_w = _tl.nu_q(h, q)
        nu_n = _tl.nu_q(h0, q)
        if nu_w >= q or nu_n >= q:
            raise ValueError("shape is obstructed at q=%d" % q)
        ratio = Fraction(q - nu_w, q - nu_n)
        region = "core" if q <= s0 else "tail"
        if region == "core":
            core *= ratio
        else:
            tail *= ratio
        tight_w = (nu_w == q - 1)
        tight_n = (nu_n == q - 1)
        n_tight_wide += int(tight_w)
        n_tight_narrow += int(tight_n)
        near_n = (nu_n >= q - 2)
        n_near_narrow += int(near_n)
        n_gain_primes += int(ratio > 1)
        rows.append({
            "q": q,
            "nu_wide": nu_w,
            "nu_narrow": nu_n,
            "free_wide": q - nu_w,
            "free_narrow": q - nu_n,
            "ratio": ratio,
            "region": region,
            "tight_wide": tight_w,
            "tight_narrow": tight_n,
            "near_obstruction_narrow": near_n,
        })
    rows.sort(key=lambda r: (-float(r["ratio"]), r["q"]))
    return {
        "k": k,
        "narrow_span": s0,
        "wide_span": max(h) - min(h),
        "core_ratio": core,
        "tail_ratio": tail,
        "total_ratio": core * tail,
        "core_share": float(core / (core * tail)) if tail else None,
        "n_tight_narrow": n_tight_narrow,
        "n_tight_wide": n_tight_wide,
        "n_near_obstruction_narrow": n_near_narrow,
        "n_primes_with_gain": n_gain_primes,
        "n_primes": len(rows),
        "top_contributors": rows[:12],
        "rows": rows,
    }


# ---------------------------------------------------------------------------
# width scans
# ---------------------------------------------------------------------------


def nu_distribution(offsets, primes=None) -> dict:
    """The distribution of ``nu_q`` over the odd primes up to the diameter.

    This is the quantity the width effect actually moves: a narrow shape
    has ``nu_q = k`` at every prime above its span (the offsets are then
    pairwise distinct modulo ``q``), while a wide shape can place the
    offsets so that fewer classes are occupied.  The summary fields
    ``mean_nu``, ``median_nu`` and ``frac_below_half`` make the shift
    measurable without looking at the whole histogram.
    """
    offs = tuple(int(o) for o in offsets)
    span = max(offs) - min(offs)
    if primes is None:
        primes = [q for q in _tl.primes_upto(span) if q >= 3]
    hist: dict[int, int] = {}
    values = []
    for q in primes:
        q = int(q)
        if q < 3:
            continue
        nu = _tl.nu_q(offs, q)
        hist[nu] = hist.get(nu, 0) + 1
        values.append(nu)
    values.sort()
    n = len(values)
    median = values[n // 2] if n else None
    k = len(offs)
    return {
        "k": k,
        "span": span,
        "n_primes": n,
        "histogram": {str(nu): c for nu, c in sorted(hist.items())},
        "mean_nu": (sum(values) / n) if n else None,
        "median_nu": median,
        "frac_below_half": (sum(1 for v in values if v < k / 2) / n) if n else None,
        "n_at_k": hist.get(k, 0),
    }


def width_scan(k: int, widths, iterations: int = 800, seed: int = 20261223,
               rand_trials: int = 60) -> list[dict]:
    """Scan the width budget: for every width cap ``W`` measure the best
    shape found at that width.

    For each ``W`` the local search of :func:`twinsieve.tuplegen.dense_search`
    is run with ``max_span = W``; the returned shape is a **lower bound**
    for the optimum at that width, never an optimum.  The greedy narrow
    shape of the same size is the reference (``ratio = 1`` at its own
    width).
    """
    k = int(k)
    primes = [q for q in _tl.primes_upto(k) if q >= 3]
    series_primes = _tl.primes_upto(Q_SERIES)
    greedy = _tl.greedy_narrow_tuple(k, primes)
    g_series = _tl.singular_series(greedy, series_primes)

    rows = []
    for W in widths:
        W = int(W)
        res = _tl.dense_search(k, iterations=iterations, seed=seed,
                                primes=primes, series_primes=series_primes,
                                max_span=W)
        offs = res["offsets"]
        rho, tight = _tl.rho_min(offs, series_primes)
        g = offset_gcd(offs)
        one_class = one_class_primes(offs, series_primes)
        bound = budget_bound_for_shapes(offs, greedy, series_primes)
        acct = collision_accounting(offs, greedy, series_primes)
        ratio = (res["singular_series"] / g_series) if g_series else None
        occ = occupancy_gain(offs, greedy, series_primes)
        rows.append({
            "k": k,
            "width_cap": W,
            "span": res["span"],
            "singular_series": res["singular_series"],
            "ratio_vs_greedy": ratio,
            "rho_min": str(rho),
            "n_tight_primes": len(tight),
            "tight_primes": tight[:12],
            "offset_gcd": g,
            "one_class_primes": one_class[:12],
            "n_one_class_primes": len(one_class),
            "nu_distribution": nu_distribution(offs, series_primes),
            "core_share": occ["core_share"],
            "occupancy_core_ratio": str(occ["core_ratio"]),
            "occupancy_tail_ratio": str(occ["tail_ratio"]),
            "n_tight_narrow": occ["n_tight_narrow"],
            "n_tight_wide": occ["n_tight_wide"],
            "n_near_obstruction_narrow": occ["n_near_obstruction_narrow"],
            "n_collision_primes": acct["n_collision_primes"],
            "pair_budget": acct["pair_budget"],
            "collision_budget_holds": acct["budget_holds"],
            "budget_total_bound": str(bound["total_bound"]),
            # the bound is an exact rational, the measured ratio a float:
            # compare with a relative tolerance (the equality case is
            # attained, e.g. k = 20 at the greedy diameter, where the
            # bound is exactly the measured ratio)
            "bound_holds": (float(bound["total_bound"])
                            >= ratio - 1e-9 * max(1.0, abs(ratio))
                            ) if ratio is not None else None,
            "slack": (float(bound["total_bound"]) / ratio) if ratio else None,
            "is_lower_bound": True,
        })
    return rows


def span_matched_control(k: int, iterations: int = 800, seed: int = 20261223,
                          rand_trials: int = 60) -> dict:
    """The control that separates *width* from *search*.

    Three shapes of the same size are compared: the greedy narrow shape,
    the local search **restricted to the greedy diameter**, and randomised
    narrow shapes at the same diameter budget.  If the restricted search
    cannot beat the greedy shape while the unrestricted one can by many
    orders of magnitude, the gain is a **width effect**, not a search
    artefact.
    """
    k = int(k)
    primes = [q for q in _tl.primes_upto(k) if q >= 3]
    series_primes = _tl.primes_upto(Q_SERIES)
    greedy = _tl.greedy_narrow_tuple(k, primes)
    g_span = max(greedy) - min(greedy)
    g_series = _tl.singular_series(greedy, series_primes)

    matched = _tl.dense_search(k, iterations=iterations, seed=seed,
                                primes=primes, series_primes=series_primes,
                                max_span=g_span)
    wide = _tl.dense_search(k, iterations=iterations, seed=seed,
                            primes=primes, series_primes=series_primes)

    rng = _tl.random.Random(seed + 1)
    rg_best, rg_series, rg_ok = None, 0.0, 0
    for _ in range(int(rand_trials)):
        cand = _tl.random_greedy_tuple(k, g_span, primes=primes, rng=rng, strict=True)
        if cand is None:
            continue
        rg_ok += 1
        s = _tl.singular_series(cand, series_primes)
        if s > rg_series:
            rg_best, rg_series = cand, s

    return {
        "k": k,
        "greedy_span": g_span,
        "greedy_singular_series": g_series,
        "matched_span": matched["span"],
        "matched_singular_series": matched["singular_series"],
        "matched_ratio": (matched["singular_series"] / g_series) if g_series else None,
        "wide_span": wide["span"],
        "wide_singular_series": wide["singular_series"],
        "wide_ratio": (wide["singular_series"] / g_series) if g_series else None,
        "randgreedy_successes": rg_ok,
        "randgreedy_singular_series": rg_series,
        "randgreedy_ratio": (rg_series / g_series) if (g_series and rg_best) else None,
        "width_effect": bool(g_series and matched["singular_series"] <= g_series
                             and wide["singular_series"] > g_series),
    }


# ---------------------------------------------------------------------------
# exact small-size optimum at a prescribed diameter
# ---------------------------------------------------------------------------


def exact_optimum_at_diameter(k: int, diameter: int) -> dict:
    """The **exact** best numerator among admissible ``k``-tuples of
    exactly this diameter (exhaustive enumeration).

    Only feasible for small ``k`` and ``diameter`` (the number of shapes
    is ``C(diameter/2, k-1)``), and the caller must respect that.  The
    result is an exact rational, compared against every admissible shape
    of that diameter; the numerator ordering is equivalent to the
    singular-series ordering for fixed ``k`` and fixed diameter (M2.12).
    """
    k = int(k)
    diameter = int(diameter)
    primes = _tl.primes_upto(diameter)
    small = [q for q in primes if 3 <= q <= k]
    best_num = None
    best_offs = None
    n_seen = 0
    n_adm = 0
    for offs in margin.enumerate_tuples(k, diameter):
        if offs[-1] - offs[0] != diameter:
            continue
        n_seen += 1
        if not all(clusters.nu_p(offs, q) < q for q in small):
            continue
        n_adm += 1
        num = Fraction(1)
        for q in primes:
            q = int(q)
            if q < 3 or q > diameter:
                continue
            nu = clusters.nu_p(offs, q)
            if nu >= q:
                num = Fraction(0)
                break
            num *= Fraction(q - nu, q)
        if best_num is None or num > best_num:
            best_num = num
            best_offs = tuple(offs)
    rho, tight = tight_primes(best_offs, primes) if best_offs else (Fraction(0), [])
    return {
        "k": k,
        "diameter": diameter,
        "n_shapes_at_diameter": n_seen,
        "n_admissible_at_diameter": n_adm,
        "best_numerator": best_num,
        "best_offsets": list(best_offs) if best_offs else None,
        "best_rho_min": str(rho),
        "best_tight_primes": tight,
    }
