"""M0: the unified sieve state -- the project's meta-structure.

Idea
----
Every production line of this project studies the *same* object: a finite
pattern of offsets ``H`` (a twin pair ``{0, 2}``, a triplet ``{0, 2, 6}``,
a cluster, ...) placed at a base point ``n``, and the sieve that tries to
tell whether ``n + o`` is prime for every ``o in H``.

Each line used to look at one *layer* of that object:

* E line -- which primes obstruct the pattern (admissibility);
* I line -- how the surviving residue classes are distributed;
* G line -- how many survivors the sieve leaves, and how many of them
  are not prime after all (the leak);
* H line -- how many survivors can be *certified* to be prime;
* J line -- which part of the survivor data the sieve cannot see
  (the parity blindness);
* G2 line -- the last level ``z0`` at which the sieve still leaves
  non-prime survivors behind.

This module puts all layers on one object, ``SieveState``, so that a
pattern can be *navigated* layer by layer instead of being re-implemented
once per line.  The point is not a new sieve; it is a single place where
the project's questions become coordinates of one state.

What is *not* claimed
---------------------
Nothing here is a new sieve principle, and nothing here proves or
disproves the twin-prime conjecture.  The module only makes the existing
quantities comparable across patterns (one object, one interface) and
exposes the cross-layer regularities that this makes visible.
"""

from __future__ import annotations

import numpy as np

from . import clusters

# ---------------------------------------------------------------------------
# pattern family
# ---------------------------------------------------------------------------

#: Named patterns used across the project.  Two-member patterns with an
#: even gap are the ones for which the parity layer is defined; all
#: patterns support the obstruction / density / class-structure layers.
PATTERNS: dict[str, tuple[int, ...]] = {
    "twin": (0, 2),
    "gap4": (0, 4),
    "gap6": (0, 6),
    "gap8": (0, 8),
    "triplet": (0, 2, 6),
    "quadruplet": (0, 2, 6, 8),
    "sextuplet": (0, 4, 6, 10, 12, 16),
}


def pattern_offsets(name: str) -> tuple[int, ...]:
    """Return the offsets of a named pattern (raises ``KeyError``)."""
    return PATTERNS[name]


def is_two_member(pattern) -> bool:
    """True for two-member patterns (the ones with a single prime gap)."""
    return len(pattern) == 2


# ---------------------------------------------------------------------------
# layer 1: obstruction / admissibility
# ---------------------------------------------------------------------------


def nu_vector(pattern, primes) -> dict[int, int]:
    """``nu_q`` per prime: number of residue classes covered by ``pattern``.

    This is the admissibility criterion of a ``k``-tuple in explicit
    form: the pattern is admissible iff ``nu_q < q`` for every prime ``q``.
    """
    return {int(q): int(clusters.nu_p(pattern, int(q))) for q in primes}


def obstruction_primes(pattern, primes) -> list[int]:
    """Primes ``q`` for which the pattern covers *all* residue classes.

    Such a pattern can never occur (``nu_q == q``).  For an admissible
    pattern the list is empty.
    """
    out = []
    for q in primes:
        if int(clusters.nu_p(pattern, int(q))) == int(q):
            out.append(int(q))
    return out


def survivor_classes(pattern, q: int) -> list[int]:
    """Residue classes mod ``q`` that the pattern does *not* cover.

    These are exactly the classes in which a base point may survive the
    sieve at level ``q``.
    """
    covered = {int(o) % int(q) for o in pattern}
    return [a for a in range(int(q)) if a not in covered]


# ---------------------------------------------------------------------------
# layer 2: density (truncated singular series)
# ---------------------------------------------------------------------------


def truncated_singular_series(pattern, primes) -> float:
    """``delta_Q``: the singular series of the pattern truncated at level Q.

        delta_Q = prod_{q <= Q} (1 - nu_q / q) / (1 - 1/q)^{|H|}

    As ``Q -> infinity`` this converges to the (untruncated) singular
    series; the truncation is what makes the *level* a coordinate of the
    state: it says how much of the arithmetic correction is already
    visible at a given sieve depth.
    """
    k = len(pattern)
    value = 1.0
    for q in primes:
        q = int(q)
        nu = int(clusters.nu_p(pattern, q))
        if nu >= q:
            return 0.0
        value *= (1.0 - nu / q) / (1.0 - 1.0 / q) ** k
    return float(value)


def density_profile(pattern, primes) -> list[dict]:
    """``delta_Q`` for increasing levels Q (one entry per prime)."""
    out = []
    acc = 1.0
    k = len(pattern)
    for q in primes:
        q = int(q)
        nu = int(clusters.nu_p(pattern, q))
        if nu >= q:
            out.append({"Q": q, "delta_Q": 0.0, "nu_q": nu})
            continue
        acc *= (1.0 - nu / q) / (1.0 - 1.0 / q) ** k
        out.append({"Q": q, "delta_Q": float(acc), "nu_q": nu})
    return out


# ---------------------------------------------------------------------------
# layer 3: class structure
# ---------------------------------------------------------------------------


def class_structure(pattern, primes) -> dict:
    """How much room the survivors have at each level.

    ``surplus_q = q - nu_q`` is the number of admissible classes mod q;
    ``density_q = 1 - nu_q / q`` is the fraction of base points that
    survive the level-q test.
    """
    rows = []
    for q in primes:
        q = int(q)
        nu = int(clusters.nu_p(pattern, q))
        rows.append({
            "q": q,
            "nu_q": nu,
            "surplus_q": q - nu,
            "density_q": float(1.0 - nu / q),
            # M2: the graded obstruction margin (0 == obstruction).  For even
            # offsets ``margin_2 == 1`` always, so the graded coordinate is
            # taken over the odd primes.
            "margin_q": q - nu,
        })
    min_surplus = min((r["surplus_q"] for r in rows), default=None)
    critical = None
    for r in rows:
        if r["surplus_q"] == min_surplus:
            critical = r["q"]
            break
    odd_rows = [r for r in rows if r["q"] > 2]
    min_margin = min((r["margin_q"] for r in odd_rows), default=None)
    tight = sorted(r["q"] for r in odd_rows if r["margin_q"] == min_margin)
    return {
        "rows": rows,
        "min_surplus": min_surplus,
        "critical_prime": critical,
        "min_margin_odd": min_margin,
        "tight_primes_odd": tight,
    }


# ---------------------------------------------------------------------------
# layer 4/5: survivors, leak and certification
# ---------------------------------------------------------------------------


def rough_mask(pattern, x: int, z: int, primes=None) -> np.ndarray:
    """Boolean mask over ``n = 0..x``: are all ``n + o`` free of factors <= z?

    The mask is built by the classical "mark the multiples" sieve; it is
    pattern-agnostic, which is the whole point of the meta-structure.
    """
    maxoff = max(pattern)
    size = int(x) + maxoff + 1
    rough = np.ones(size, dtype=bool)
    if primes is None:
        from .sieve import base_primes
        primes = base_primes(int(z))
    for p in primes:
        p = int(p)
        if p > z:
            break
        rough[0::p] = False
    n = int(x) + 1
    mask = rough[0:n].copy()
    for o in pattern:
        if o:
            mask &= rough[o:o + n]
    return mask


def all_prime_mask(pattern, x: int, is_prime: np.ndarray) -> np.ndarray:
    """Boolean mask over ``n = 0..x``: are all ``n + o`` actually prime?"""
    n = int(x) + 1
    ok = np.ones(n, dtype=bool)
    for o in pattern:
        ok &= is_prime[o:o + n]
    return ok


def certified_count(pattern, x: int, z: int, is_prime: np.ndarray,
                    primes=None) -> dict:
    """Layer 5: certification, plus the residual of the counting identity.

    The identity generalises H1: a pattern instance whose members are
    all prime has every member ``>= n > z`` free of prime factors
    ``<= z``; hence

        #all-prime instances with base <= x
            = #z-rough survivors  -  #non-prime survivors,
    and, equivalently, the count of all-prime instances that start at
    ``n <= z`` accounts exactly for the difference between "survivors"
    and "certified".  The reported ``residual`` is

        certified(z) - (A(x) - A_start_le_z),

    which must be exactly 0 for every pattern and every z.
    """
    rmask = rough_mask(pattern, x, z, primes=primes)
    pmask = all_prime_mask(pattern, x, is_prime)
    survivors = int(rmask.sum())
    certified = int((rmask & pmask).sum())
    a_x = int(pmask.sum())
    a_le_z = int(pmask[:int(z) + 1].sum())
    predicted = a_x - a_le_z
    return {
        "survivors": survivors,
        "certified": certified,
        "all_prime_instances": a_x,
        "all_prime_start_le_z": a_le_z,
        "predicted_certified": predicted,
        "residual": certified - predicted,
        "leak_fraction": float((survivors - certified) / survivors)
        if survivors else 0.0,
    }


# ---------------------------------------------------------------------------
# the unified state
# ---------------------------------------------------------------------------


def sieve_state(pattern, x: int, z: int, is_prime: np.ndarray,
                primes=None, gap: int | None = None) -> dict:
    """One snapshot of the unified sieve state of a pattern.

    Returns every layer the project measures for that pattern, so that
    two patterns can be compared layer by layer.
    """
    pattern = tuple(int(o) for o in pattern)
    if primes is None:
        from .sieve import base_primes
        primes = base_primes(int(z))
    primes = [int(p) for p in primes if int(p) <= z]

    nu = nu_vector(pattern, primes)
    obst = obstruction_primes(pattern, primes)
    delta = truncated_singular_series(pattern, primes)
    cstruct = class_structure(pattern, primes)
    cert = certified_count(pattern, x, z, is_prime, primes=primes)

    state = {
        "pattern": list(pattern),
        "x": int(x),
        "z": int(z),
        "admissible": len(obst) == 0,
        "obstruction_primes": obst,
        "nu_q": {str(q): v for q, v in nu.items()},
        "min_nu_surplus": cstruct["min_surplus"],
        "critical_prime": cstruct["critical_prime"],
        "delta_Q": delta,
        "survivors": cert["survivors"],
        "certified": cert["certified"],
        "certified_residual": cert["residual"],
        "leak_fraction": cert["leak_fraction"],
        "class_rows": cstruct["rows"],
    }

    if gap is not None and is_two_member(pattern):
        from . import parity
        audit = parity.sieve_blindness_audit(int(x), int(z), int(z),
                                              gap=int(gap))
        state["parity_blindness"] = {
            "parity_determined": audit.get("parity_determined"),
            "survivor_data_all_zero": audit.get("survivor_data_all_zero"),
            "data_vectors_identical": audit.get("witness", {}).get(
                "data_vectors_identical"),
        }
    return state


__all__ = [
    "PATTERNS",
    "pattern_offsets",
    "is_two_member",
    "nu_vector",
    "obstruction_primes",
    "survivor_classes",
    "truncated_singular_series",
    "density_profile",
    "class_structure",
    "rough_mask",
    "all_prime_mask",
    "certified_count",
    "sieve_state",
]
