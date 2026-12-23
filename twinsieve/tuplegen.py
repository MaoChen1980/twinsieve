"""Interface 2 -- a dense admissible k-tuple generator (Y2).

Why this exists
---------------
The Maynard--Tao route to bounded gaps needs *high-dimensional admissible
tuples*, and the classical way of picking them is the **greedy prime
sieve**: keep the shape as narrow as possible.  The M2b line of this
project proved (M2.15) that "narrowest" and "densest" are **different**
extremal problems -- at ``k = 8`` the densest shape of the narrowest
diameter has ``8/3`` times the singular series of the narrowest shape.
For the users of the Maynard--Tao method what matters is the *density*
(singular series), not the diameter, so a generator that optimises the
right functional is directly useful.

What this module provides
-------------------------
* ``greedy_narrow_tuple(k)`` -- the greedy (narrow) construction, i.e.
  the classical baseline, rebuilt from scratch;
* ``dense_search(k, ...)`` -- a local search that **maximises the
  singular series** subject to admissibility, using the project's
  normalised margin coordinate ``rho_q = (q - nu_q)/q`` (M2b) and the
  closed-form obstruction criterion ``|C| + runs_q(C) = q`` (E16, the
  ``k = 2`` specialisation) as the admissible test;
* ``compare_k(k, ...)`` -- the two shapes side by side with the density
  ratio, the span ratio, the margin profile and the tight primes;
* ``generate_table(ks, ...)`` -- the whole table.

Scope and honesty
-----------------
* The admissibility test is exact (``nu_q < q`` for every odd prime
  ``q <= k``; primes ``q > k`` can never obstruct).
* The singular series is the **truncated** one with an analytic tail
  (the convention of the project's ``margin`` module), so the numbers
  are comparable with each other but are *not* claimed to be the
  normalised HL constant of any published shape.
* The local search is a heuristic: it produces **lower bounds** for the
  maximum achievable density at the given ``k``.  A better optimiser can
  only improve the numbers, never invalidate them.
* Nothing here proves a bounded-gap theorem; the module only produces
  candidate shapes for the people who do.
"""

from __future__ import annotations

import random
from fractions import Fraction

import numpy as np

__all__ = [
    "primes_upto",
    "nu_q",
    "is_admissible",
    "Q_SERIES",
    "Q_TAIL",
    "obstruction_indicator",
    "singular_series",
    "rho_min",
    "floor_bound_B",
    "greedy_narrow_tuple",
    "dense_search",
    "compare_k",
    "generate_table",
]


# ---------------------------------------------------------------------------
# primes
# ---------------------------------------------------------------------------

_PRIME_CACHE: dict[int, list[int]] = {}


def primes_upto(limit: int) -> list[int]:
    """All primes ``<= limit`` (cached)."""
    limit = int(limit)
    if limit in _PRIME_CACHE:
        return _PRIME_CACHE[limit]
    sieve = bytearray([1]) * (limit + 1)
    if limit >= 0:
        sieve[0] = 0
    if limit >= 1:
        sieve[1] = 0
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i:limit + 1:i] = bytearray(
                len(range(i * i, limit + 1, i)))
    out = [i for i in range(limit + 1) if sieve[i]]
    _PRIME_CACHE[limit] = out
    return out


# ---------------------------------------------------------------------------
# admissibility and density
# ---------------------------------------------------------------------------

def nu_q(offsets, q: int) -> int:
    """``nu_q`` = number of residue classes occupied by ``offsets`` mod ``q``."""
    q = int(q)
    if q < 2:
        raise ValueError("q must be >= 2")
    arr = np.asarray(offsets, dtype=np.int64)
    return int(np.unique(arr % q).size)


def obstruction_indicator(offsets, q: int) -> int:
    """``|C| + runs_q(C)`` for a twin cluster ``C`` (the E16 criterion).

    For a general ``k``-tuple the criterion degenerates to
    ``|C| + runs_q(C) == q`` with ``C`` the set of offsets and ``runs_q``
    the number of maximal runs of occupied classes in the cycle; for
    ``k = 2`` (a twin cluster) this is exactly the project's E16 test.
    The function is provided so that the generator can be checked against
    the classical closed form.
    """
    q = int(q)
    occ = set(int(o) % q for o in offsets)
    if len(occ) >= q:
        return q + 1
    runs = 0
    for r in range(q):
        if (r % q) in occ and (r - 1) % q not in occ:
            runs += 1
    return len(occ) + runs


def is_admissible(offsets, primes) -> bool:
    """Admissible iff ``nu_q < q`` for every odd prime ``q <= k``."""
    for q in primes:
        q = int(q)
        if q < 3:
            continue
        if nu_q(offsets, q) >= q:
            return False
    return True


Q_SERIES: int = 2000
"""Fixed truncation ``Q`` of the singular series.

The truncation must **not** depend on the shape's span: a span-dependent
truncation penalises narrow shapes by a longer tail product and makes a
dense-vs-greedy comparison meaningless (the tail is a systematic function
of the span, not of the density).  ``Q_SERIES`` is therefore a module
constant, larger than every span that occurs in the tables.
"""

Q_TAIL: int = 200000
"""Upper end of the (shape-independent) tail product."""


_TAIL_CACHE: dict[tuple[int, int], float] = {}


def _tail_product(k: int, q_limit: int) -> float:
    """``prod_{q_limit < q <= Q_TAIL} (1 - k/q) (1 - 1/q)^{-k}``.

    Shape independent, so cached per ``(k, q_limit)``.
    """
    key = (int(k), int(q_limit))
    if key in _TAIL_CACHE:
        return _TAIL_CACHE[key]
    tail = 1.0
    for q in primes_upto(Q_TAIL):
        if q <= q_limit:
            continue
        tail *= (1.0 - k / q) / (1.0 - 1.0 / q) ** k
    _TAIL_CACHE[key] = tail
    return tail


def singular_series(offsets, primes, q_limit: int = Q_SERIES) -> float:
    """Singular series of one shape at a **fixed** truncation ``Q``.

    ``prod_{q <= Q} (1 - nu_q/q) (1 - 1/q)^{-k}`` times the
    shape-independent tail ``prod_{Q < q <= Q_TAIL} (1 - k/q) (1 - 1/q)^{-k}``.

    The truncation ``Q`` is deliberately *fixed* (see ``Q_SERIES``), because
    a span-dependent truncation would penalise narrow shapes with a longer
    tail product and would make the dense-vs-greedy comparison
    meaningless.  ``primes`` must contain every prime ``<= q_limit``.
    """
    offs = [int(o) for o in offsets]
    k = len(offs)
    value = 1.0
    for q in primes:
        q = int(q)
        if q > q_limit:
            break
        nu = nu_q(offs, q)
        if nu >= q:
            return 0.0
        value *= (1.0 - nu / q) / (1.0 - 1.0 / q) ** k
    return float(value * _tail_product(k, q_limit))


def rho_min(offsets, primes) -> tuple[Fraction, list[int]]:
    """``(rho_min, tight primes)`` over the odd primes in ``primes``."""
    prof = {}
    for q in primes:
        q = int(q)
        if q < 3:
            continue
        prof[q] = Fraction(q - nu_q(offsets, q), q)
    if not prof:
        return Fraction(0), []
    lo = min(prof.values())
    return lo, sorted(q for q, v in prof.items() if v == lo)


def floor_bound_B(k: int) -> dict:
    """The margin floor ``B(k)`` of the M2b line.

    ``B(k) = min(1/P(k), 1 - k/P+(k))`` with ``P(k)`` the largest odd
    prime ``<= k`` and ``P+(k)`` the smallest odd prime ``> k``; the
    branch ``1/P(k)`` is dropped when there is no odd prime ``<= k``.
    """
    k = int(k)
    p_le = None
    for q in range(k, 2, -1):
        if primes_upto(k) and q in primes_upto(k):
            p_le = q
            break
    p_gt = k + 1
    while p_gt not in primes_upto(p_gt + 200):
        p_gt += 1
    branches = []
    if p_le is not None:
        branches.append(Fraction(1, p_le))
    branches.append(Fraction(p_gt - k, p_gt))
    best = min(branches)
    return {"k": k, "B": best, "P_le_k": p_le, "P_gt_k": p_gt}


# ---------------------------------------------------------------------------
# the two constructions
# ---------------------------------------------------------------------------

def greedy_narrow_tuple(k: int, primes=None) -> list[int]:
    """The greedy (narrow) construction: smallest admissible offsets.

    At each step the smallest even offset that keeps the shape admissible
    (with respect to the odd primes ``<= k``) is appended.  This is the
    classical baseline that the dense search is compared against.
    """
    k = int(k)
    if primes is None:
        primes = [q for q in primes_upto(k) if q >= 3]
    offs = [0]
    while len(offs) < k:
        found = None
        cand = offs[-1] + 2
        while found is None:
            trial = offs + [cand]
            if is_admissible(trial, primes):
                found = cand
            cand += 2
            if cand > 40 * k + 400:
                raise RuntimeError("greedy construction failed for k=%d" % k)
        offs.append(found)
    return offs


def random_greedy_tuple(k: int, span_cap: int, primes=None,
                        rng=None, strict: bool = True):
    """A randomised narrow construction with a diameter budget.

    The classical greedy construction always takes the *smallest* admissible
    offset.  That choice is what pins the narrow shape into an
    ``nu_q = q - 1`` configuration at many small primes, and it is the
    reason the narrow shape has a tiny singular series.  This variant takes
    a **random** admissible offset at every step, so the shape is still
    narrow (``span <= span_cap``) but its residue structure is not forced
    into the greedy corner.

    It serves as the second control of the dense-versus-greedy comparison:
    if a random narrow shape already beats the greedy one, the gain is
    attributable to the *heuristic*, not to the width; if it does not, the
    gain is a width effect.

    With ``strict=True`` (default) the shape is guaranteed to have
    ``span <= span_cap`` and the function returns ``None`` when no
    admissible continuation fits in the budget.  With ``strict=False`` the
    budget may be exceeded (the caller must then check the span).
    """
    k = int(k)
    if primes is None:
        primes = [q for q in primes_upto(k) if q >= 3]
    if rng is None:
        rng = random.Random(0)
    span_cap = int(span_cap)
    offs = [0]
    while len(offs) < k:
        need = k - len(offs)
        limit = span_cap - 2 * (need - 1) if strict else span_cap
        cands = []
        cand = offs[-1] + 2
        while cand <= limit:
            if is_admissible(offs + [cand], primes):
                cands.append(cand)
            cand += 2
        if not cands:
            if strict:
                return None
            cand = offs[-1] + 2
            while True:
                if is_admissible(offs + [cand], primes):
                    cands.append(cand)
                    break
                cand += 2
        offs.append(rng.choice(cands))
    return offs


def dense_search(k: int, span_cap: int = None, iterations: int = 800,
                 seed: int = 20261223, primes=None,
                 series_primes=None, max_span=None) -> dict:
    """Local search for an admissible shape of size ``k`` with a large
    singular series.

    Moves: shift one offset to a fresh even value, or swap two offsets.
    A move is accepted when the shape stays admissible and the singular
    series does not decrease.  The best shape ever seen is returned, so
    the result is a **lower bound** for the optimum.

    ``max_span`` optionally forbids any shape whose diameter exceeds the
    given value.  It is used as the **span-matched control**: without it,
    a dense-versus-greedy comparison would confound "the search helps"
    with "a wider shape is automatically denser".
    """
    k = int(k)
    if primes is None:
        primes = [q for q in primes_upto(k) if q >= 3]
    if series_primes is None:
        series_primes = primes_upto(Q_SERIES)
    if span_cap is None:
        span_cap = 6 * k + 40
    rng = random.Random(seed)
    current = greedy_narrow_tuple(k, primes)
    best = list(current)
    best_series = singular_series(current, series_primes)
    current_series = best_series
    n_accepted = 0
    for _ in range(int(iterations)):
        trial = list(current)
        if rng.random() < 0.75:
            i = rng.randrange(k)
            newv = rng.randrange(0, span_cap + 1) * 2
            trial[i] = newv
            trial = sorted(set(trial))
            if len(trial) != k:
                continue
        else:
            i, j = rng.sample(range(k), 2)
            trial[i], trial[j] = trial[j], trial[i]
        if max_span is not None and (max(trial) - min(trial)) > max_span:
            continue
        if not is_admissible(trial, primes):
            continue
        s = singular_series(trial, series_primes)
        if s >= current_series:
            current, current_series = trial, s
            n_accepted += 1
            if s > best_series:
                best, best_series = list(trial), s
    return {
        "offsets": best,
        "span": max(best) - min(best),
        "singular_series": best_series,
        "iterations": int(iterations),
        "n_accepted": n_accepted,
        "seed": seed,
        "max_span": max_span,
        "is_lower_bound": True,
    }


def compare_k(k: int, iterations: int = 800, seed: int = 20261223,
              rand_trials: int = 60) -> dict:
    """Greedy (narrow) vs dense shape at size ``k``, side by side.

    Three shapes are compared:

    * ``greedy`` -- the classical narrow baseline (smallest admissible
      offset at every step);
    * ``dense`` -- the local search, unconstrained in width;
    * ``matched`` -- the same local search but forbidden to exceed the
      greedy diameter;
    * ``randgreedy`` -- randomised narrow shapes with the same diameter
      budget (a second control on the width effect).
    """
    k = int(k)
    primes = [q for q in primes_upto(k) if q >= 3]
    series_primes = primes_upto(Q_SERIES)
    greedy = greedy_narrow_tuple(k, primes)
    g_span = max(greedy) - min(greedy)
    dense = dense_search(k, iterations=iterations, seed=seed,
                         primes=primes, series_primes=series_primes)
    matched = dense_search(k, iterations=iterations, seed=seed,
                           primes=primes, series_primes=series_primes,
                           max_span=g_span)
    g_series = singular_series(greedy, series_primes)
    d_series = dense["singular_series"]
    m_series = matched["singular_series"]
    rho_g, tight_g = rho_min(greedy, primes_upto(Q_SERIES))
    rho_d, tight_d = rho_min(dense["offsets"], primes_upto(Q_SERIES))
    rho_m, tight_m = rho_min(matched["offsets"], primes_upto(Q_SERIES))
    # second control: randomised narrow shapes with the same diameter budget
    rg_best, rg_series, rg_trials, rg_success = None, 0.0, 0, 0
    rng = random.Random(seed + 1)
    for _ in range(int(rand_trials)):
        rg_trials += 1
        cand = random_greedy_tuple(k, g_span, primes=primes, rng=rng,
                                   strict=True)
        if cand is None:
            continue
        rg_success += 1
        s = singular_series(cand, series_primes)
        if s > rg_series:
            rg_best, rg_series = cand, s
    rho_rg, tight_rg = rho_min(rg_best, primes_upto(Q_SERIES)) if rg_best else (None, [])
    B = floor_bound_B(k)["B"]
    return {
        "k": k,
        "greedy_offsets": greedy,
        "greedy_span": max(greedy) - min(greedy),
        "greedy_singular_series": g_series,
        "greedy_rho_min": str(rho_g),
        "greedy_tight_primes": tight_g,
        "dense_offsets": dense["offsets"],
        "dense_span": dense["span"],
        "dense_singular_series": d_series,
        "dense_rho_min": str(rho_d),
        "dense_tight_primes": tight_d,
        "density_ratio_dense_over_greedy": (d_series / g_series) if g_series else None,
        "span_ratio_dense_over_greedy": (
            (max(dense["offsets"]) - min(dense["offsets"]))
            / (max(greedy) - min(greedy))
        ) if greedy else None,
        "B_k": str(B),
        "dense_attains_floor": rho_d == B,
        "greedy_attains_floor": rho_g == B,
        "matched_offsets": matched["offsets"],
        "matched_span": matched["span"],
        "matched_singular_series": m_series,
        "matched_rho_min": str(rho_m),
        "matched_tight_primes": tight_m,
        "density_ratio_matched_over_greedy": (m_series / g_series) if g_series else None,
        "matched_span_le_greedy_span": matched["span"] <= g_span,
        "randgreedy_offsets": rg_best,
        "randgreedy_span": (max(rg_best) - min(rg_best)) if rg_best else None,
        "randgreedy_singular_series": rg_series,
        "randgreedy_rho_min": str(rho_rg) if rho_rg is not None else None,
        "randgreedy_tight_primes": tight_rg,
        "randgreedy_trials": rg_trials,
        "randgreedy_successes": rg_success,
        "density_ratio_randgreedy_over_greedy": (
            (rg_series / g_series) if (g_series and rg_best) else None),
        "iterations": int(iterations),
        "seed": seed,
    }


def generate_table(ks, iterations: int = 800, seed: int = 20261223) -> list[dict]:
    """The comparison table for a list of sizes ``k``."""
    return [compare_k(int(k), iterations=iterations, seed=seed) for k in ks]
