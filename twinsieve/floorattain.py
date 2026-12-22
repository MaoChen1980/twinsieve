"""M2.13 - M2.16: floor attainment, the diameter gap, and density vs diameter.

First principles
----------------
The M2.9 line (see :mod:`twinsieve.bottleneck`) attaches to every admissible
``k``-tuple ``H`` the dimensionless margin

    rho_q(H) = (q - nu_q)/q = 1 - nu_q/q        (q >= 3 odd primes)

and proves the **floor** ``B(k) = min(1/P(k), 1 - k/P+(k))`` below every
admissible shape of size ``k``.  Three questions were left open; this module
closes them, all in exact rational arithmetic.

M2.13 -- the narrowest cluster need not attain the floor
    The working intuition "the narrowest admissible cluster is also the most
    obstructed one" is **false**: for ``k = 10, 12, 13`` the minimum-diameter
    cluster has ``rho_min > B(k)``.  Narrowness and obstruction are different
    objectives.

M2.14 -- floor attainment has its own diameter
    Define ``d_floor(k)`` = the smallest diameter of an admissible ``k``-tuple
    that *attains* ``rho_min = B(k)``.  Then ``d_floor(k) >= d_min(k)``, and
    the inequality is strict for some ``k`` (``k = 10``: ``+4``; ``k = 12``:
    ``+6``).  "Narrowest admissible" and "narrowest floor-attaining" are two
    different objects.

M2.15 -- density and diameter are different objectives
    Among admissible ``k``-tuples of the *same* diameter, the tuple with the
    largest singular series need not be the minimum-diameter witness:
    at ``k = 8`` the best tuple beats the canonical one by a factor ``8/3``,
    at ``k = 9`` by a factor ``2``.

    Comparison rule (exact): for a fixed ``k`` and a fixed diameter ``D`` the
    denominator ``(1-1/q)^k`` of the singular series depends on ``k`` only,
    and for ``q > D`` the offsets are pairwise distinct mod ``q``, so
    ``nu_q = k`` and the local factor is the same for every tuple of that
    ``D``.  Ordering by the numerator ``prod_{q <= D} (1 - nu_q/q)`` is
    therefore *equivalent* to ordering by the singular series.

M2.16 -- an exact attainment criterion
    For an **admissible** ``k``-tuple ``H``:

        ``rho_min(H) = B(k)``  iff
          branch ``q <= k`` (B = 1/P(k)):            ``nu_{P(k)}(H) = P(k) - 1``
          branch ``q > k`` (B = 1 - k/P+(k)):        the offsets of ``H`` are
                                                    pairwise distinct modulo
                                                    ``P+(k)``

    *Proof.*  For ``q <= k`` admissibility gives ``nu_q <= q - 1``, hence
    ``rho_q >= 1/q >= 1/P(k) >= B(k)``, with equality only at ``q = P(k)``
    (and only when the first branch is active, because the active branch is
    the *smaller* of the two).  For ``q > k`` one has ``nu_q <= k``, hence
    ``rho_q >= 1 - k/q``; the function ``q -> 1 - k/q`` is increasing, so over
    ``q > k`` the smallest possible value is at ``P+(k)``, attained exactly
    when ``nu_{P+(k)} = k``, i.e. when the offsets are pairwise distinct mod
    ``P+(k)``.  No other prime can attain ``B(k)``.  QED

Scope
-----
Everything here is (a) elementary counting, or (b) finite-range enumeration
over explicitly bounded diameter caps.  This module is **not** a new sieve
principle; it does not prove or disprove the twin-prime conjecture; and the
"first observation" of M2.13-M2.15 has not been checked against the primary
literature, so it is stated as a project-internal measurement.
"""

from __future__ import annotations

from fractions import Fraction

from . import bottleneck, clusters, margin

__all__ = [
    "rho_min_with_tail",
    "numerator_at_diameter",
    "floor_attainment_condition",
    "min_diameter_at_floor",
    "density_optimum_at_diameter",
    "floor_attainment_table",
    "density_ratio_table",
    "diameter_gap_table",
]


# ---------------------------------------------------------------------------
# the normalised margin, computed exactly and with the q > span tail
# ---------------------------------------------------------------------------


def rho_min_with_tail(offsets, k: int, primes=None):
    """``(rho_min, bottleneck_primes)`` over **all** odd primes.

    For ``q > span`` the offsets are pairwise distinct mod ``q``, so
    ``nu_q = k`` and ``rho_q = 1 - k/q``, which is *increasing* in ``q``;
    the only relevant tail prime is therefore the smallest prime above the
    span.  Handling the tail explicitly avoids the case where the tail
    value is the minimum but no tail prime happens to lie inside the
    enumeration cap.
    """
    offsets = tuple(int(o) for o in offsets)
    k = int(k)
    span = offsets[-1] - offsets[0]
    if primes is None:
        primes = [q for q in bottleneck.primes_upto(max(span, 3)) if q >= 3]
    primes = [int(q) for q in primes if int(q) >= 3]

    best = None
    bns: list[int] = []
    for q in primes:
        if q > span:
            break
        nu = clusters.nu_p(offsets, q)
        if nu >= q:                       # obstructed -> rho_q would be <= 0
            return Fraction(0), [q]
        rho = Fraction(q - nu, q)
        if best is None or rho < best:
            best, bns = rho, [q]
        elif rho == best:
            bns.append(q)

    q_next = bottleneck._next_prime(span)
    tail = Fraction(q_next - k, q_next)
    if best is None or tail < best:
        best, bns = tail, [q_next]
    elif tail == best:
        bns.append(q_next)
    return best, bns


# ---------------------------------------------------------------------------
# M2.16: the exact attainment criterion
# ---------------------------------------------------------------------------


def floor_attainment_condition(k: int, offsets) -> dict:
    """M2.16: does this shape attain the floor ``B(k)``?

    Returns the branch of the floor, the branch-specific condition, whether
    the condition holds, and the independently computed ``rho_min`` so the
    criterion can be cross-checked against the definition.
    """
    k = int(k)
    offsets = tuple(int(o) for o in offsets)
    fb = bottleneck.floor_bound(k)
    B = fb["B"]
    p_le = fb["largest_prime_le_k"]
    p_gt = fb["smallest_prime_gt_k"]

    admissible = all(clusters.nu_p(offsets, q) < q
                      for q in bottleneck.primes_upto(k) if q >= 3)

    if fb["B_branch"] == "q<=k":
        nu_p = clusters.nu_p(offsets, p_le)
        holds = (nu_p == p_le - 1)
        statement = "nu_{P(k)} == P(k) - 1"
    else:
        distinct = len({o % p_gt for o in offsets}) == len(offsets)
        nu_p = clusters.nu_p(offsets, p_gt)
        holds = distinct
        statement = "offsets pairwise distinct modulo P+(k)"

    rho, bns = rho_min_with_tail(offsets, k)
    return {
        "k": k,
        "offsets": list(offsets),
        "admissible": admissible,
        "B": B,
        "B_branch": fb["B_branch"],
        "B_prime": fb["B_prime"],
        "P_le": p_le,
        "P_plus": p_gt,
        "condition": statement,
        "nu_at_B_prime": nu_p,
        "condition_holds": bool(holds),
        "attains_floor": bool(admissible and holds),
        "rho_min": rho,
        "rho_min_bottleneck_primes": bns,
        "rho_min_equals_B": (rho == B),
        # The M2.16 criterion is a statement about *admissible* shapes: an
        # obstructed shape has rho_min = 0 and therefore never attains the
        # floor, even when the branch condition happens to hold (e.g.
        # (0, 2, 4, 8, 10) at k = 5 satisfies nu_5 = P(k) - 1 but is blocked
        # at q = 3).  The composite criterion is therefore
        #     "admissible AND branch condition"  <=>  rho_min == B.
        "criterion_agrees_with_definition": (
            bool(admissible and holds) == (rho == B)),
    }


# ---------------------------------------------------------------------------
# M2.13 / M2.14: the floor-attaining diameter
# ---------------------------------------------------------------------------


def _search_floor(k: int, half_cap: int) -> tuple | None:
    """An admissible ``k``-tuple of half-span ``<= half_cap`` attaining ``B(k)``.

    Depth-first over the half-offsets ``0 = a_0 < a_1 < ... < a_{k-1}``
    (the offsets are ``2*a_i``; all-even is WLOG because admissibility forces
    one parity and a translation makes it even).  Pruning: as soon as some
    prime ``p <= k`` has all of its residue classes covered by the chosen
    prefix, no completion can be admissible.
    """
    primes = [q for q in bottleneck.primes_upto(k) if q >= 3]
    counts = [dict() for _ in primes]
    # The zero offset is part of the shape and occupies the residue 0 mod
    # every prime; it must be in the counts from the start, otherwise the
    # pruning would miss "class 0 already used" and could return an
    # obstructed shape.
    for i, p in enumerate(primes):
        counts[i][0] = 1
    chosen: list[int] = []

    def rec(start: int, depth: int):
        if depth == k - 1:
            offs = tuple(2 * h for h in (0,) + tuple(chosen))
            cond = floor_attainment_condition(k, offs)
            if cond["admissible"] and cond["condition_holds"]:
                return offs
            return None
        remaining = k - 1 - depth
        last_start = half_cap - (remaining - 1)
        for a in range(start, last_start + 1):
            added = []
            ok = True
            for i, p in enumerate(primes):
                r = (2 * a) % p
                c = counts[i]
                new = c.get(r, 0) + 1
                c[r] = new
                added.append((i, r, new))
                if len(c) >= p:            # all classes covered -> prune
                    ok = False
                    break
            if ok:
                chosen.append(a)
                got = rec(a + 1, depth + 1)
                if got is not None:
                    return got
                chosen.pop()
            for i, r, new in reversed(added):
                c = counts[i]
                if new == 1:
                    del c[r]
                else:
                    c[r] = new - 1
        return None

    return rec(1, 0)


def min_diameter_at_floor(k: int, max_half: int = 64) -> dict:
    """M2.14: the smallest diameter of a floor-attaining admissible ``k``-tuple.

    The search deepens the half-span cap ``h`` upwards and stops at the
    first ``h`` for which a floor-attaining shape exists; that first ``h``
    gives the true minimum diameter ``d_floor(k)`` over all admissible
    shapes (not a lower bound imposed by a window).

    ``max_half`` is a safety cap: if it is exhausted without a hit the
    result is ``found = False`` and must be read as "no floor-attaining
    tuple within the cap".
    """
    k = int(k)
    if k < 1:
        raise ValueError("k must be >= 1")
    if k == 1:
        return {"k": 1, "d_floor": 0, "witness": [0], "found": True,
                "max_half": int(max_half), "half_cap_at_hit": 0}
    max_half = int(max_half)
    for h in range(k - 1, max_half + 1):
        sol = _search_floor(k, h)
        if sol is not None:
            return {"k": k, "d_floor": sol[-1] - sol[0], "witness": list(sol),
                    "found": True, "max_half": max_half, "half_cap_at_hit": h}
    return {"k": k, "d_floor": None, "witness": None, "found": False,
            "max_half": max_half}


# ---------------------------------------------------------------------------
# M2.15: density vs diameter
# ---------------------------------------------------------------------------


def numerator_at_diameter(offsets, k: int, diameter: int, primes=None) -> Fraction:
    """``prod_{q <= diameter} (1 - nu_q/q)`` -- the shape-dependent numerator.

    For ``q > span`` the offsets are pairwise distinct mod ``q`` and
    ``nu_q = k``; the caller restricts to shapes of exactly this diameter,
    so all primes ``q <= diameter`` satisfy ``q <= span``.
    """
    offsets = tuple(int(o) for o in offsets)
    k = int(k)
    diameter = int(diameter)
    if primes is None:
        primes = bottleneck.primes_upto(diameter)
    prod = Fraction(1)
    for q in primes:
        q = int(q)
        if q < 3 or q > diameter:
            continue
        nu = clusters.nu_p(offsets, q)
        if nu >= q:
            return Fraction(0)
        prod *= Fraction(q - nu, q)
    return prod


def density_optimum_at_diameter(k: int, diameter: int) -> dict:
    """M2.15: the densest admissible ``k``-tuple of exactly this diameter.

    "Densest" = largest singular series, which (for fixed ``k`` and fixed
    diameter) is the same ordering as the largest numerator
    ``prod_{q <= diameter} (1 - nu_q/q)``; the comparison is exact
    rational arithmetic, never floating point.
    """
    k = int(k)
    diameter = int(diameter)
    primes = bottleneck.primes_upto(diameter)
    small = [q for q in primes if 3 <= q <= k]

    best_p = None
    best_w = None
    n_adm = 0
    n_seen = 0
    for offs in margin.enumerate_tuples(k, diameter):
        if offs[-1] - offs[0] != diameter:
            continue
        n_seen += 1
        if not all(clusters.nu_p(offs, q) < q for q in small):
            continue
        n_adm += 1
        p = numerator_at_diameter(offs, k, diameter, primes)
        if best_p is None or p > best_p:
            best_p, best_w = p, tuple(offs)

    return {
        "k": k,
        "diameter": diameter,
        "n_shapes_at_diameter": n_seen,
        "n_admissible_at_diameter": n_adm,
        "best_numerator": best_p,
        "best_offsets": list(best_w) if best_w else None,
    }


# ---------------------------------------------------------------------------
# tables
# ---------------------------------------------------------------------------


def floor_attainment_table(ks, max_half: int = 64) -> list[dict]:
    """For each ``k``: ``B(k)``, its branch, whether the *narrowest*
    admissible cluster attains it, and the narrowest cluster that does."""
    out = []
    for k in ks:
        k = int(k)
        md = bottleneck.min_diameter(k, max_half=max_half)
        df = min_diameter_at_floor(k, max_half=max_half)
        fb = bottleneck.floor_bound(k)
        narrow_cond = None
        if md.get("witness"):
            narrow_cond = floor_attainment_condition(k, md["witness"])
        floor_cond = None
        if df.get("witness"):
            floor_cond = floor_attainment_condition(k, df["witness"])
        out.append({
            "k": k,
            "B": fb["B"],
            "B_branch": fb["B_branch"],
            "d_min": md.get("d_min"),
            "d_min_witness": md.get("witness"),
            "d_min_attains_floor": (narrow_cond or {}).get("rho_min_equals_B"),
            "d_min_condition_holds": (narrow_cond or {}).get("condition_holds"),
            "d_floor": df.get("d_floor"),
            "d_floor_witness": df.get("witness"),
            "d_floor_found": df.get("found"),
            "d_floor_attains_floor": (floor_cond or {}).get("rho_min_equals_B"),
            "diameter_gap": (None if (df.get("d_floor") is None
                                      or md.get("d_min") is None)
                             else df["d_floor"] - md["d_min"]),
        })
    return out


def density_ratio_table(ks, diameters) -> list[dict]:
    """For each ``(k, D)``: the canonical (min-diameter) witness, the
    densest tuple of that diameter, and the exact ratio between them."""
    out = []
    for k, D in zip(ks, diameters):
        k = int(k)
        D = int(D)
        md = bottleneck.min_diameter(k, max_half=D // 2)
        canon = tuple(md["witness"]) if md.get("witness") else None
        best = density_optimum_at_diameter(k, D)
        best_w = tuple(best["best_offsets"]) if best["best_offsets"] else None
        if canon is None or best_w is None:
            ratio = None
        else:
            pc = numerator_at_diameter(canon, k, D)
            pb = numerator_at_diameter(best_w, k, D)
            ratio = (pb / pc) if pc else None
        out.append({
            "k": k,
            "diameter": D,
            "canonical_offsets": list(canon) if canon else None,
            "canonical_numerator": (numerator_at_diameter(canon, k, D)
                                    if canon else None),
            "densest_offsets": list(best_w) if best_w else None,
            "densest_numerator": best["best_numerator"],
            "n_admissible_at_diameter": best["n_admissible_at_diameter"],
            "ratio_densest_over_canonical": ratio,
            "same_tuple": (canon == best_w),
        })
    return out


def diameter_gap_table(ks, max_half: int = 64) -> list[dict]:
    """``d_floor(k) - d_min(k)`` for each ``k`` (M2.14's headline table)."""
    rows = []
    for k in ks:
        k = int(k)
        md = bottleneck.min_diameter(k, max_half=max_half)
        df = min_diameter_at_floor(k, max_half=max_half)
        d_min = md.get("d_min")
        d_floor = df.get("d_floor")
        rows.append({
            "k": k,
            "d_min": d_min,
            "d_floor": d_floor,
            "gap": (None if (d_min is None or d_floor is None)
                    else d_floor - d_min),
            "d_min_witness": md.get("witness"),
            "d_floor_witness": df.get("witness"),
            "d_floor_found": df.get("found"),
        })
    return rows
