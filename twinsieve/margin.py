"""M2: graded obstruction strength -- the *margin spectrum* of a k-tuple.

First principles
----------------
Admissibility is a **binary** verdict: a shift set ``H`` is admissible iff
no prime ``q`` covers all residue classes, i.e. iff

    nu_q(H) = |H mod q| < q      for every prime q.

Because ``nu_q(H) <= |H| = k``, only primes ``q <= k`` can ever obstruct,
so the verdict is decided by finitely many bits.  But the *distance* to the
verdict is not binary at all: for each odd prime ``q`` one may ask **how
many classes are still free**.  Define the obstruction margin

    m_q(H) = q - nu_q(H)      (odd primes q)

``m_q = 0`` means obstruction at ``q``; ``m_q = 1`` means the pattern
covers all but one class -- a *near-blocking* layer.  ``q = 2`` is excluded
on purpose: all project offsets are even, hence ``nu_2 = 1`` and
``m_2 = 1`` for every single shape, which would make the minimum margin
degenerate and therefore useless as a coordinate.

The margin spectrum turns the binary verdict into a graded coordinate:

* ``min_q m_q >= 1``  <=>  the shape is admissible  (obstruction criterion);
* ``min_q m_q``        is the *tightness* of the shape;
* the set of primes attaining the minimum is the *tight set*.

The second, and more useful, fact is that the singular series is a
**product of margins**:

    delta_Q = prod_{q <= Q} (1 - nu_q/q) / (1 - 1/q)^k
            = prod_{q <= Q} (m_q/q) / (1 - 1/q)^k .

So the density of a pattern is literally the accumulated slack of its
arithmetic obstructions.  This makes the margin spectrum a *predictive*
coordinate rather than a decorative one, and it is the reason the graded
layer belongs into the project's meta-structure (the unified sieve state)
next to the binary obstruction layer.

What is *not* claimed
---------------------
Nothing here is a new sieve principle, and nothing here proves or
disproves the twin-prime conjecture.  The module re-expresses the
admissibility criterion in a graded form, enumerates the resulting
finite spectra, and checks the identity and the monotonicity that the
re-expression predicts.  All enumerations are **finite-range observations**
unless stated otherwise.
"""

from __future__ import annotations

from itertools import combinations
from math import log

from . import clusters

__all__ = [
    "margin_q",
    "margin_profile",
    "tightness",
    "singular_series_from_margins",
    "enumerate_tuples",
    "admissible_tuples",
    "spectrum",
]


# ---------------------------------------------------------------------------
# margin spectrum of one shape
# ---------------------------------------------------------------------------


def margin_q(offsets, q: int) -> int:
    """``m_q = q - nu_q`` for one prime ``q`` (0 means obstruction)."""
    q = int(q)
    if q < 2:
        raise ValueError("q must be >= 2")
    return q - clusters.nu_p(offsets, q)


def margin_profile(offsets, primes) -> dict[int, int]:
    """Margin per prime.  ``q = 2`` is included but flagged separately.

    The profile is returned for *all* given primes; callers that care about
    the graded (non-degenerate) coordinate should drop ``q = 2``.
    """
    return {int(q): margin_q(offsets, int(q)) for q in primes}


def tightness(offsets, primes) -> dict:
    """The graded obstruction verdict of one shape.

    ``min_margin`` is taken over **odd** primes only (see the module
    docstring: for even offsets ``m_2 == 1`` always, so including it would
    make the coordinate degenerate).
    """
    prof = margin_profile(offsets, primes)
    odd = {q: m for q, m in prof.items() if q > 2}
    if not odd:
        return {"min_margin": None, "tight_primes": [], "margin_profile": prof}
    lo = min(odd.values())
    tight = sorted(q for q, m in odd.items() if m == lo)
    return {
        "min_margin": int(lo),
        "tight_primes": tight,
        "margin_profile": prof,
        "admissible": bool(lo >= 1),
    }


def singular_series_from_margins(offsets, primes) -> float:
    """The singular series written as a product of **margins**.

        delta_Q = prod_q (m_q/q) / (1 - 1/q)^k

    This is an independent formulation of the same number that
    :func:`twinsieve.sievestate.truncated_singular_series` computes from
    the ``nu_q`` side; the two are cross-checked against each other.
    """
    k = len(offsets)
    value = 1.0
    for q in primes:
        q = int(q)
        m = margin_q(offsets, q)
        if m <= 0:
            return 0.0
        value *= (m / q) / (1.0 - 1.0 / q) ** k
    return float(value)


# ---------------------------------------------------------------------------
# finite enumeration of shapes
# ---------------------------------------------------------------------------


def enumerate_tuples(k: int, span_max: int):
    """All ``k``-tuples of even offsets with ``0`` included, ``span <= span_max``.

    Only even offsets are generated: a shape with an odd offset has
    ``nu_2 = 2`` and is obstructed at ``q = 2`` for every other shape --
    such shapes are exactly the ones that can never contain two primes
    ``p > 2`` at once, so they are outside the project's subject matter.
    """
    k = int(k)
    span_max = int(span_max)
    if k < 1:
        raise ValueError("k must be >= 1")
    if span_max < 0:
        raise ValueError("span_max must be >= 0")
    if span_max % 2:
        span_max -= 1
    if span_max < 2 * (k - 1):
        return
    pool = list(range(2, span_max + 1, 2))
    for rest in combinations(pool, k - 1):
        yield (0,) + rest


def admissible_tuples(k: int, span_max: int, primes=None):
    """The admissible subset of :func:`enumerate_tuples`.

    Admissibility is decided by the odd primes ``q <= k`` only: ``nu_q <= k``
    so no prime ``q > k`` can cover all classes.
    """
    k = int(k)
    if primes is None:
        primes = [q for q in range(3, k + 1) if _is_prime(q)]
    primes = [int(q) for q in primes if 3 <= int(q) <= k]
    out = []
    for offs in enumerate_tuples(k, span_max):
        if all(clusters.nu_p(offs, q) < q for q in primes):
            out.append(offs)
    return out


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


# ---------------------------------------------------------------------------
# singular series tails (shape independent for q > span)
# ---------------------------------------------------------------------------


def _tail_product(k: int, primes, span: int) -> float:
    """Shape-independent tail ``prod_{q > span} (1 - k/q)(1 - 1/q)^-k``.

    For ``q > span`` the offsets are pairwise distinct modulo ``q``, so
    ``nu_q = k`` and the factor no longer depends on the shape.  The tail
    is positive because ``span >= 2(k-1) >= k`` for every shape this
    module enumerates.
    """
    acc = 1.0
    for q in primes:
        q = int(q)
        if q <= span:
            continue
        acc *= (1.0 - k / q) / (1.0 - 1.0 / q) ** k
    return acc


def _shape_dependent_delta(offsets, primes, k: int, tail: float) -> float:
    """Truncated singular series of one shape, tail handled analytically."""
    span = max(offsets) - min(offsets)
    value = 1.0
    for q in primes:
        q = int(q)
        if q > span:
            break
        nu = clusters.nu_p(offsets, q)
        if nu >= q:
            return 0.0
        value *= (1.0 - nu / q) / (1.0 - 1.0 / q) ** k
    return float(value * tail)


# ---------------------------------------------------------------------------
# the spectrum of one size k
# ---------------------------------------------------------------------------


def spectrum(k: int, span_max: int, primes=None, q_limit: int = 1000) -> dict:
    """Full graded-obstruction spectrum for all shapes of size ``k``.

    Returns the admissible shapes with their margin profile, tightness and
    truncated singular series, plus the aggregate histograms (by minimum
    margin and by tight set).
    """
    k = int(k)
    if primes is None:
        primes = [q for q in range(2, q_limit + 1) if _is_prime(q)]
    primes = sorted(int(q) for q in primes)
    tail_cache: dict[int, float] = {}

    all_shapes = list(enumerate_tuples(k, span_max))
    adm = admissible_tuples(k, span_max)

    rows = []
    by_min_margin: dict[int, int] = {}
    by_tight: dict[str, int] = {}
    for offs in adm:
        t = tightness(offs, primes)
        span = max(offs) - min(offs)
        if span not in tail_cache:
            tail_cache[span] = _tail_product(k, primes, span)
        delta = _shape_dependent_delta(offs, primes, k, tail_cache[span])
        key = "+".join(str(q) for q in t["tight_primes"])
        by_min_margin[t["min_margin"]] = by_min_margin.get(t["min_margin"], 0) + 1
        by_tight[key] = by_tight.get(key, 0) + 1
        rows.append({
            "offsets": list(offs),
            "span": max(offs) - min(offs),
            "min_margin": t["min_margin"],
            "tight_primes": t["tight_primes"],
            "delta_Q": delta,
        })

    rows.sort(key=lambda r: (-r["delta_Q"], r["offsets"]))
    best = rows[0] if rows else None
    worst = rows[-1] if rows else None
    deltas = [r["delta_Q"] for r in rows]

    return {
        "k": k,
        "span_max": int(span_max),
        "q_limit": int(q_limit),
        "n_shapes": len(all_shapes),
        "n_admissible": len(adm),
        "admissible_fraction": (len(adm) / len(all_shapes)) if all_shapes else None,
        "min_margin_histogram": {str(kk): vv for kk, vv in sorted(by_min_margin.items())},
        "tight_set_histogram": dict(sorted(by_tight.items())),
        "delta_Q_best": best,
        "delta_Q_worst": worst,
        "delta_Q_spread_ratio": (max(deltas) / min(deltas)) if deltas else None,
        "shapes": rows,
    }
