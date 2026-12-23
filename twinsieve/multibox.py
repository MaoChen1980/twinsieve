"""Interface 4 -- the multi-box side of the disjoint bilinear box (X12 / X13).

What this module delivers
-------------------------
:mod:`twinsieve.sieve_interface` (interface Y1) books the **Buchstab**
side of the disjoint bilinear box for a *single* family of boxes: it
counts how much of the ``Omega = 3`` layer of the twin-sifted set a box
family captures, and it does so with a **pair count** that over-counts
every value carrying several representations.  This module

* replaces the pair count by the **exact union coverage** together with
  the exact overlap correction (:func:`joint_coverage`),
* proves -- and machine-checks -- the structural facts that make the
  correction small and finite (``X12`` series below),
* and provides a **greedy optimiser** (:func:`optimize_multibox`) that
  returns, for a given ``(x, z, g)``, the box family maximising the
  captured ``Omega = 3`` layer under the natural disjointness constraint
  (pairwise disjoint first-factor ranges).

The three propositions (proofs in ``docs/REPORT.md`` section 2.22)
------------------------------------------------------------------
``X12.0`` (non-emptiness / vacuity bound)
    If ``u`` is z-rough with ``Omega(u) = 3`` then ``u >= p1(z)^3`` where
    ``p1(z)`` is the least prime above ``z``.  Hence the ``Omega = 3``
    layer of the twin-sifted set is **empty** whenever
    ``x < p1(z)^3``.  The Buchstab-side interface is therefore vacuous
    for ``z > x^(1/3)``: the zero coverage reported there is a property
    of the layer, not of the packing.

``X12.1`` (no ``Omega = 2`` double coverage)
    A value covered by two boxes (both satisfying ``M2 < N1``) carries
    at least three prime factors.  Proof: the two first factors are
    distinct primes, and the case of the *same* first factor forces
    ``M2_i < m <= M2_j`` and ``M2_j < m <= M2_i`` simultaneously.

``X12.2`` (overlap characterisation and three-term inclusion-exclusion)
    Let the boxes have pairwise disjoint first-factor ranges.  Then

        (a) every value covered by two boxes has the form
            ``u = m_i * m_j * p`` with ``m_i``, ``m_j``, ``p`` prime,
            ``m_i`` in the first range of box ``i`` and ``m_j`` in the
            first range of box ``j``;
        (b) every value is covered by at most three boxes, so

            |union| = sum_i c_i - sum_{i<j} d_ij + sum_{i<j<k} t_ijk

            holds **exactly** (no term of order >= 4).

    (a) gives an explicit prime-triple enumeration of every pairwise
    overlap; (b) makes the correction to the pair count finite and
    computable without enumerating the union.

What is *not* claimed
---------------------
* No new sieve principle, no unconditional bound on the twin-prime
  upper-bound constant.  The factor ``1 - alpha`` reported by
  :func:`twinsieve.sieve_interface.buchstab_deduction` stays
  **conditional** (it multiplies the error constant only under an
  assumed proportionality between the sieve error term and the
  ``Omega = 3`` contamination).
* No statement about the twin prime conjecture.
* Every number produced here is a finite-range measurement on the
  ``(x, z, g)`` grid that is actually run; the grids are recorded in
  the output.

The module is self-contained: standard library only, and it uses the
independent tables of :mod:`twinsieve.sieve_interface` (which do not
import the rest of the project).
"""

from __future__ import annotations

__all__ = [
    "least_prime_above",
    "primes_upto",
    "box_tier",
    "admissible_conditions",
    "candidate_boxes",
    "default_grids",
    "joint_coverage",
    "overlap_prime_triples",
    "greedy_family",
    "exhaustive_optimum",
    "restricted_optimum",
    "optimize_multibox",
    "nonemptiness_report",
]


# ---------------------------------------------------------------------------
# elementary number theory (standard library only)
# ---------------------------------------------------------------------------

def least_prime_above(z: int) -> int:
    """The least prime strictly greater than ``z``."""
    z = int(z)
    n = max(2, z + 1)
    while True:
        if n <= 2:
            return 2
        if n % 2 == 0:
            n += 1
            continue
        d = 3
        ok = True
        while d * d <= n:
            if n % d == 0:
                ok = False
                break
            d += 2
        if ok:
            return n
        n += 1


def primes_upto(limit: int) -> list[int]:
    """All primes ``<= limit`` (plain sieve)."""
    limit = int(limit)
    if limit < 2:
        return []
    sieve = bytearray([1]) * (limit + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(2, limit + 1) if sieve[i]]


def box_tier(z: int, N2: int) -> int:
    """The smallest ``t >= 1`` with ``N2 < p1(z)^(t+1)``.

    With this choice the tier condition ``C4`` of the X6 theorem holds by
    construction, so admissibility below reduces to ``C1``, ``C2``, ``C3``.
    """
    p1 = least_prime_above(z)
    N2 = int(N2)
    t = 1
    while N2 >= p1 ** (t + 1):
        t += 1
    return t


# ---------------------------------------------------------------------------
# admissibility
# ---------------------------------------------------------------------------

def admissible_conditions(z: int, M1: int, M2: int, N1: int, N2: int) -> dict:
    """The X6 hypotheses for one box, in the tier parameterisation.

      C1  ``M1 >= 2``        -- the box must not contain the factor 1;
      C2  ``M2 < N1``        -- the two factor ranges are disjoint;
      C3  ``M2 < p1^2``      -- every first factor ``m`` is then prime;
      C4  ``N2 < p1^(t+1)``  -- tier bound, entailed by ``t = tier(z, N2)``.
    """
    z, M1, M2, N1, N2 = int(z), int(M1), int(M2), int(N1), int(N2)
    p1 = least_prime_above(z)
    t = box_tier(z, N2)
    conds = {
        "C1_M1_ge_2": M1 >= 2,
        "C2_disjoint_M2_lt_N1": M2 < N1,
        "C3_M2_lt_p1_squared": M2 < p1 ** 2,
        "C4_N2_lt_p1_tier_plus_1": N2 < p1 ** (t + 1),
    }
    return {
        "z": z,
        "p1": p1,
        "tier": t,
        "box": [M1, M2, N1, N2],
        "conditions": conds,
        "all_met": all(conds.values()),
        "violated": [k for k, v in conds.items() if not v],
    }


def candidate_boxes(z: int, m_grid, n_grid) -> list[tuple]:
    """All admissible boxes built from the two grids of factor ranges.

    ``m_grid`` is a list of ``(M1, M2)`` first-factor ranges, ``n_grid`` a
    list of ``(N1, N2)`` second-factor ranges.  A box is admissible when
    ``C1``, ``C2`` and ``C3`` hold (``C4`` is entailed by the tier).
    """
    z = int(z)
    out = []
    for (M1, M2) in m_grid:
        for (N1, N2) in n_grid:
            cond = admissible_conditions(z, M1, M2, N1, N2)
            if cond["all_met"]:
                out.append((int(M1), int(M2), int(N1), int(N2)))
    out.sort()
    return out


def default_grids(z: int, x: int) -> tuple[list[tuple], list[tuple]]:
    """A deterministic pair of factor-range grids for ``(z, x)``.

    The first-factor ranges are built from the prime blocks above ``z``
    (clipped by ``p1^2 - 1``, the ``C3`` limit), the second-factor ranges
    from the blocks above ``p1`` (clipped by ``x``).
    """
    z, x = int(z), int(x)
    p1 = least_prime_above(z)
    m_grid = []
    lo = 2
    hi = min(p1 - 1, p1 ** 2 - 1)
    if lo <= hi:
        m_grid.append((lo, hi))
    block = p1
    while block <= p1 ** 2 - 1:
        hi = min(2 * block - 1, p1 ** 2 - 1)
        m_grid.append((block, hi))
        block *= 2
    n_grid = []
    lo = p1
    while lo <= x:
        hi = min(4 * lo - 1, x)
        n_grid.append((lo, hi))
        lo *= 4
    return m_grid, n_grid


# ---------------------------------------------------------------------------
# joint coverage
# ---------------------------------------------------------------------------

def _representation_index(values, box) -> dict:
    """``u -> [(m, n), ...]`` for the representations ``u = m*n`` in ``box``."""
    from .sieve_interface import box_representation_index
    return box_representation_index(values, box)


def _ranges_disjoint(boxes) -> bool:
    """True when the first-factor ranges of the boxes are pairwise disjoint."""
    ranges = sorted((int(b[0]), int(b[1])) for b in boxes)
    for (a0, a1), (b0, b1) in zip(ranges, ranges[1:]):
        if b0 <= a1:
            return False
    return True


def joint_coverage(layer3, boxes) -> dict:
    """Exact union coverage of the ``Omega = 3`` layer by a family of boxes.

    ``layer3`` is the list of values of the layer (z-rough, ``Omega = 3``).
    For every box the set ``S_i`` of covered layer members is computed.

    Reported quantities:

    ``c_i``              ``|S_i|`` per box;
    ``d_ij``             ``|S_i cap S_j|`` per pair (the exact overlap);
    ``t_ijk``            ``|S_i cap S_j cap S_k|`` per triple;
    ``union_size``       ``|S_1 union ... union S_m|``;
    ``identity_residual````union_size - (sum c_i - sum d_ij + sum t_ijk)``
                         -- zero when the three-term identity holds, which
                         it must when the first-factor ranges are pairwise
                         disjoint (``X12.2``);
    ``max_multiplicity`` the largest number of boxes covering one value
                         (``<= 3`` under the disjointness condition).
    """
    import itertools
    layer3 = list(layer3)
    boxes = list(boxes)
    sets = [set(_representation_index(layer3, b).keys()) for b in boxes]
    c = [len(s) for s in sets]
    d = {}
    for i, j in itertools.combinations(range(len(boxes)), 2):
        d[(i, j)] = len(sets[i] & sets[j])
    t = {}
    for i, j, k in itertools.combinations(range(len(boxes)), 3):
        t[(i, j, k)] = len(sets[i] & sets[j] & sets[k])
    union = set().union(*sets) if sets else set()
    multiplicity = {}
    for s in sets:
        for u in s:
            multiplicity[u] = multiplicity.get(u, 0) + 1
    rhs = sum(c) - sum(d.values()) + sum(t.values())
    return {
        "n_layer3": len(layer3),
        "n_boxes": len(boxes),
        "boxes": [list(map(int, b)) for b in boxes],
        "first_factor_ranges_disjoint": _ranges_disjoint(boxes),
        "per_box_covered": c,
        "pairwise_overlap": {f"{i}-{j}": d[(i, j)]
                             for (i, j) in d},
        "triple_overlap": {f"{i}-{j}-{k}": t[(i, j, k)]
                           for (i, j, k) in t},
        "sum_c": sum(c),
        "sum_d": sum(d.values()),
        "sum_t": sum(t.values()),
        "pair_count_upper_bound": sum(c),
        "union_size": len(union),
        "identity_residual": len(union) - rhs,
        "max_multiplicity": max(multiplicity.values()) if multiplicity else 0,
        "coverage_fraction": (len(union) / len(layer3)) if layer3 else None,
        "overlap_fraction_of_pair_count": (
            (sum(d.values()) - sum(t.values())) / sum(c)) if sum(c) else None,
    }


def overlap_prime_triples(layer3, box_i, box_j, z: int, x: int) -> set:
    """The explicit prime-triple enumeration of the overlap of two boxes.

    ``X12.2`` (a): every layer member covered by **both** boxes has the
    form ``u = m_i * m_j * p`` with ``m_i``, ``m_j``, ``p`` prime, ``m_i``
    in the first range of ``box_i``, ``m_j`` in the first range of
    ``box_j``, and ``m_j * p`` (respectively ``m_i * p``) in the second
    range of ``box_i`` (respectively of ``box_j``).

    The enumeration below is the *forward* direction of that statement;
    the reverse direction (every enumerated triple really is covered by
    both boxes) is checked by :func:`twinsieve.multibox.joint_coverage`
    and by the differential test in ``tests/test_multibox.py``.
    """
    layer3 = set(int(u) for u in layer3)
    M1i, M2i, N1i, N2i = (int(v) for v in box_i)
    M1j, M2j, N1j, N2j = (int(v) for v in box_j)
    x, z = int(x), int(z)
    out = set()
    if M1i > M2i or M1j > M2j:
        return out
    for m_i in primes_upto(M2i):
        if m_i < M1i:
            continue
        for m_j in primes_upto(M2j):
            if m_j < M1j:
                continue
            top = x // (m_i * m_j)
            if top < 2:
                continue
            for p in primes_upto(top):
                if p * m_j < N1i or p * m_j > N2i:
                    continue
                if p * m_i < N1j or p * m_i > N2j:
                    continue
                u = m_i * m_j * p
                if u in layer3:
                    out.add(u)
    return out


# ---------------------------------------------------------------------------
# optimisation
# ---------------------------------------------------------------------------

def greedy_family(box_sets, boxes, m_ranges) -> list[int]:
    """Greedy maximisation of the union coverage.

    ``box_sets[i]`` is the covered set of the i-th candidate, ``boxes`` the
    candidate list and ``m_ranges[i] = (M1, M2)`` the first-factor range of
    the i-th candidate.  At each step the candidate with the largest
    **marginal** gain is taken; candidates whose first-factor range meets
    an already used range are skipped (the ranges must stay disjoint, so
    that ``X12.2`` applies and so that the boxes stay disjoint as boxes).
    Ties are broken by the candidate index, which makes the result
    deterministic.
    """
    used: list[tuple[int, int]] = []
    chosen: list[int] = []
    cur: set = set()
    pool = list(range(len(boxes)))
    while True:
        best = None
        for i in pool:
            lo, hi = m_ranges[i]
            if any(lo <= u1 and u0 <= hi for (u0, u1) in used):
                continue
            gain = len(box_sets[i] - cur)
            if gain <= 0:
                continue
            if best is None or gain > best[0]:
                best = (gain, i)
        if best is None:
            break
        _, i = best
        cur |= box_sets[i]
        chosen.append(i)
        used.append(tuple(m_ranges[i]))
    return chosen


def exhaustive_optimum(box_sets, boxes, m_ranges, max_size: int = 12) -> dict:
    """The exact optimum of the union coverage, by exhaustive search.

    Only used when the candidate pool is small enough (``<= max_size``,
    i.e. at most ``2^12`` subsets).  Returns the best family (as indices),
    its union size, and whether the search was actually exhaustive.
    """
    n = len(boxes)
    if n > max_size:
        return {"exhaustive": False, "reason": f"pool size {n} > {max_size}",
                "union_size": None, "family": None}
    best_family: list[int] = []
    best_size = -1
    for mask in range(1 << n):
        fam = [i for i in range(n) if mask >> i & 1]
        ranges = [m_ranges[i] for i in fam]
        ok = True
        for a in range(len(ranges)):
            for b in range(a + 1, len(ranges)):
                if ranges[a][0] <= ranges[b][1] and ranges[b][0] <= ranges[a][1]:
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        cur: set = set()
        for i in fam:
            cur |= box_sets[i]
        if len(cur) > best_size:
            best_size = len(cur)
            best_family = fam
    return {"exhaustive": True, "union_size": best_size,
            "family": [list(map(int, boxes[i])) for i in best_family],
            "family_indices": best_family}


def restricted_optimum(box_sets, boxes, m_ranges, k: int = 12) -> dict:
    """The exact optimum over a **restricted** candidate pool.

    The pool is reduced to the ``k`` candidates with the largest individual
    coverage; over that pool the optimum of the union coverage is computed
    by exhaustive search (``2^k`` subsets).  The result is the exact
    optimum of the restricted problem, not of the full pool: the greedy
    family of the full pool may still beat it (it may use candidates
    outside the top-``k``).  Both numbers are reported, and their
    difference is signed.
    """
    n = len(boxes)
    order = sorted(range(n), key=lambda i: (-len(box_sets[i]), i))[:k]
    sub_sets = [box_sets[i] for i in order]
    sub_boxes = [boxes[i] for i in order]
    sub_ranges = [m_ranges[i] for i in order]
    res = exhaustive_optimum(sub_sets, sub_boxes, sub_ranges, max_size=k)
    res["pool_size_full"] = n
    res["pool_size_restricted"] = len(order)
    res["restricted_boxes"] = [list(map(int, b)) for b in sub_boxes]
    return res


def nonemptiness_report(x: int, z: int, gap: int = 2) -> dict:
    """The ``X12.0`` vacuity bound for one configuration.

    ``p1(z)^3 > x`` means the ``Omega = 3`` layer of the twin-sifted set is
    empty, so every coverage figure for that configuration is ``0`` by
    construction -- not because the packing failed.
    """
    from .sieve_interface import (omega_table, z_rough_mask, twin_sifted_set)
    x, z, gap = int(x), int(z), int(gap)
    p1 = least_prime_above(z)
    omega = omega_table(x + gap)
    rough = z_rough_mask(x + gap, z)
    T = twin_sifted_set(x, z, gap, omega=omega, rough=rough)
    layer3 = [n for n in T if omega[n] == 3]
    return {
        "x": x,
        "z": z,
        "gap": gap,
        "p1": p1,
        "p1_cubed": p1 ** 3,
        "layer_nonempty": bool(layer3),
        "vacuous": bool(p1 ** 3 > x),
        "n_twin_sifted": len(T),
        "n_omega3": len(layer3),
        "min_layer3": min(layer3) if layer3 else None,
        "min_layer3_ge_p1_cubed": (min(layer3) >= p1 ** 3) if layer3 else None,
    }


def optimize_multibox(x: int, z: int, gap: int = 2, m_grid=None, n_grid=None,
                      exhaustive_max: int = 12) -> dict:
    """The multi-box optimiser for one ``(x, z, g)`` configuration.

    Returns the optimal-ish family, the exact coverage accounting, the
    conditional Buchstab bookkeeping and the ``X12.0`` vacuity bound.
    """
    from .sieve_interface import (omega_table, z_rough_mask, twin_sifted_set,
                                  buchstab_deduction)
    x, z, gap = int(x), int(z), int(gap)
    omega = omega_table(x + gap)
    rough = z_rough_mask(x + gap, z)
    T = twin_sifted_set(x, z, gap, omega=omega, rough=rough)
    layer3 = [n for n in T if omega[n] == 3]

    if m_grid is None or n_grid is None:
        gm, gn = default_grids(z, x)
        m_grid = gm if m_grid is None else m_grid
        n_grid = gn if n_grid is None else n_grid
    cands = candidate_boxes(z, m_grid, n_grid)
    box_sets = [set(_representation_index(layer3, b).keys()) for b in cands]
    m_ranges = [(b[0], b[1]) for b in cands]

    chosen = greedy_family(box_sets, cands, m_ranges)
    family = [cands[i] for i in chosen]
    cov = joint_coverage(layer3, family)
    best_single = max((len(s) for s in box_sets), default=0)
    best_single_box = None
    if box_sets:
        j = max(range(len(cands)), key=lambda i: len(box_sets[i]))
        best_single_box = list(map(int, cands[j]))

    ex = exhaustive_optimum(box_sets, cands, m_ranges, max_size=exhaustive_max)
    gap_to_optimum = (None if not ex.get("exhaustive")
                       else ex["union_size"] - cov["union_size"])
    rx = restricted_optimum(box_sets, cands, m_ranges, k=exhaustive_max)
    gap_to_restricted = (None if not rx.get("exhaustive")
                         else cov["union_size"] - rx["union_size"])

    buch = buchstab_deduction(x, z, gap, family) if family else None

    return {
        "config": {"x": x, "z": z, "gap": gap,
                   "p1": least_prime_above(z)},
        "nonemptiness": nonemptiness_report(x, z, gap),
        "n_candidates": len(cands),
        "candidates": [list(map(int, b)) for b in cands],
        "greedy_family": [list(map(int, b)) for b in family],
        "coverage": cov,
        "best_single_box": best_single_box,
        "best_single_coverage": best_single,
        "gain_over_best_single": cov["union_size"] - best_single,
        "exhaustive": ex,
        "gap_to_exhaustive_optimum": gap_to_optimum,
        "restricted_optimum": rx,
        "gap_to_restricted_optimum": gap_to_restricted,
        "buchstab": buch,
        "claims": {
            "X12.0_nonemptiness": "u in L3 => u >= p1(z)^3",
            "X12.1_no_omega2_double_coverage": True,
            "X12.2_three_term_inclusion_exclusion": (
                cov["identity_residual"] == 0),
            "X13_greedy_dominates_best_single": (
                cov["union_size"] >= best_single),
            "constant_impact_is_conditional": True,
        },
        "scope": (
            "finite-range measurement on the stated (x, z, g) grid; the "
            "factor 1 - alpha is conditional bookkeeping, not an "
            "improved upper-bound constant"
        ),
    }
