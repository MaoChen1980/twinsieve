"""Six-tuple ("interior twin") structure of the twin-gap distribution.

Why this module exists
----------------------
The second-order twin-gap model in :mod:`twinsieve.singular` assumes the
*Poisson* factor ``exp(-6 k rho)``: the probability that no *intermediate*
twin pair occurs between two twin pairs at distance ``6k`` is treated as
``exp(-6 k rho)`` with ``rho = 2 C_2 / log(x)^2``.

That factor was **falsified by measurement** (``docs/REPORT.md``, ledger
entry B9.4-h): at ``x = 1e7`` the measured fraction of distance-``6k`` twin
pairs that carry an interior twin pair is systematically *below* the Poisson
prediction (``k = 2``: measured ``0.9996`` vs Poisson ``0.9700``).

This module supplies the *arithmetic* replacement.  Whether an interior twin
pair can occur at all is decided by the **admissibility** of the associated
6-tuple shape -- a purely arithmetic fact -- not by a Poisson rate.

The shape
---------
Let ``p`` be a twin-pair start (``p`` and ``p+2`` prime).  A twin pair at
distance ``6k`` with an interior twin pair at distance ``6m`` (``0 < m < k``)
means the six numbers

    p, p+2, p+6m, p+6m+2, p+6k, p+6k+2

are all prime, i.e. the prime constellation

    H(k, m) = {0, 2, 6m, 6m+2, 6k, 6k+2}.

A constellation is *admissible* unless some prime ``q`` has all ``q`` residue
classes covered by the shape's offsets -- in which case the constellation
cannot occur except for a finite number of **exceptional instances** where
one of the six numbers equals ``q`` itself.

First-principles admissibility rule
----------------------------------
All offsets of ``H(k, m)`` are even, so ``q = 2`` never obstructs.  Modulo 3
the offsets are ``{0, 2}`` (``6m``, ``6m+2``, ``6k``, ``6k+2`` are ``0`` and
``2``), so ``q = 3`` never obstructs either.  For ``q >= 7`` six offsets
cannot cover ``q`` classes, so ``q = 5`` is the *only* possible obstruction.

Modulo 5 the offsets of ``H(k, m)`` are (since ``6 = 1 (mod 5)``)

    {0, 2, m, m+2, k, k+2},

and the shape is admissible iff that set has at most **four** distinct
residues (five distinct residues would cover ``Z/5Z`` and obstruct).  This
gives the closed rule implemented by :func:`obstruction_rule`:

    k mod 5 == 0 -> never obstructed
    k mod 5 == 1 -> obstructed iff m mod 5 in {2, 4}
    k mod 5 == 2 -> obstructed iff m mod 5 == 1
    k mod 5 == 3 -> obstructed iff m mod 5 == 4
    k mod 5 == 4 -> obstructed iff m mod 5 in {1, 3}

Measured at ``x = 1e7`` (direct sieve counts): ``k = 2, m = 1`` obstructed
(1 instance, the exceptional ``p = 5``); ``k = 4, m = 1`` obstructed (1
instance, ``p = 5``); ``k = 4, m = 3`` obstructed (0 instances); the
admissible positions ``k = 3, m = 1`` and ``k = 3, m = 2`` gave 35 and 34.

Exceptional instances
----------------------
When the obstruction prime is ``q``, an exceptional instance must have
``p + o = q`` for one of the offsets ``o``.  Those candidates are finitely
many and are enumerated exactly by :func:`exceptional_instances`.

The counting identity
---------------------
Let ``B_k`` be the number of twin pairs at distance ``6k`` (not necessarily
consecutive) and ``A_k`` the number of *consecutive* ones.  Then

    A_k = B_k - |{distance-6k pairs carrying at least one interior twin}|

holds exactly, and the count on the right is the inclusion-exclusion sum of
the 6-tuple counts ``N6(k, m)`` (the first correction is the 8-tuple
count, which is usually zero because 8-tuples are inadmissible mod 5).

Model
-----
With ``S_k`` the singular series of the 4-tuple ``{0, 2, 6k, 6k+2}`` and
``S_ext(k, m)`` the singular series of ``H(k, m)`` (``0`` when
inadmissible), the HL conditional density of an interior twin pair at
position ``m`` is

    q_m(t) = (S_ext(k, m) / S_k) / log(t)^2,

and the conditional model for the fraction of distance-``6k`` twin pairs
that carry no interior twin pair is

    f_k(t) = prod_{m=1}^{k-1} (1 - q_m(t))            (independence)
    f_k(t) = exp(-sum_{m=1}^{k-1} q_m(t))             (Poisson in the rate)

Both are *models*, not theorems: the HL k-tuple conjecture is unproved, and
the two variants differ only in how the (weakly correlated) interior
positions are combined.

Everything in this module is a *model*; the module computes the ingredients
(singular series, admissibility, exceptional instances, conditional rates)
and lets the caller compare them with data.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np

from .singular import (
    DEFAULT_CUTOFF,
    PRIME_ZETA_2,
    primes_upto,
    quadruplet_singular_series_many,
    singular_series,
)

__all__ = [
    "shape_offsets",
    "obstruction_rule",
    "SeriesDetail",
    "series_detail",
    "six_tuple_series_many",
    "four_tuple_series_many",
    "exceptional_instances",
    "count_shape_direct",
    "TwinGapStructure",
    "twin_gap_structure",
    "conditional_rates",
    "model_fractions",
    "POISSON_UNCONDITIONAL",
]

#: Name of the unconditional-Poisson baseline (kept for the comparison table).
POISSON_UNCONDITIONAL = "poisson_unconditional"


# --- shapes ----------------------------------------------------------------

def shape_offsets(k: int, m: int) -> tuple[int, ...]:
    """Offsets of the 6-tuple ``H(k, m) = {0, 2, 6m, 6m+2, 6k, 6k+2}``.

    ``k`` is the distance (in blocks of 6) between the two endpoint twin
    pairs; ``m`` is the distance of the interior twin pair.  Requires
    ``1 <= m < k``.
    """
    k = int(k)
    m = int(m)
    if k < 1:
        raise ValueError("k must be >= 1")
    if not (1 <= m < k):
        raise ValueError("m must satisfy 1 <= m < k (got m=%d, k=%d)" % (m, k))
    return (0, 2, 6 * m, 6 * m + 2, 6 * k, 6 * k + 2)


def obstruction_rule(k: int, m: int) -> int | None:
    """Obstruction prime of ``H(k, m)``, or ``None`` if it is admissible.

    Only ``q = 5`` can obstruct a 6-tuple shape of this form (see the module
    docstring).  The rule is checked exhaustively against
    :func:`series_detail` in ``tests/test_sextuplet.py``.
    """
    k = int(k)
    m = int(m)
    residues = {0, 2, m % 5, (m + 2) % 5, k % 5, (k + 2) % 5}
    return 5 if len(residues) == 5 else None


# --- singular series -------------------------------------------------------

@dataclass
class SeriesDetail:
    """Singular series of a shape plus its admissibility information."""

    offsets: tuple[int, ...]
    singular: float
    admissible: bool
    obstruction_prime: int | None = None
    obstruction_nu: int | None = None
    notes: dict = field(default_factory=dict)

    def as_dict(self) -> dict:
        return {
            "offsets": list(self.offsets),
            "singular": self.singular,
            "admissible": self.admissible,
            "obstruction_prime": self.obstruction_prime,
            "obstruction_nu": self.obstruction_nu,
            "notes": dict(self.notes),
        }


def _nu_p(offsets: tuple[int, ...], p: int) -> int:
    """Number of distinct residue classes of ``offsets`` modulo ``p``."""
    return len({o % p for o in offsets})


def series_detail(offsets, primes: np.ndarray | None = None,
                  cutoff: int = DEFAULT_CUTOFF) -> SeriesDetail:
    """Singular series of a constellation, with inadmissible shapes -> 0.

    Unlike :func:`twinsieve.singular.singular_series`, which raises
    ``ValueError`` when a prime ``p`` is covered completely (the logarithm
    ``log(1 - nu/p)`` is undefined for ``nu = p``), this function reports
    the obstruction and returns a singular series of ``0``.

    The admissible case is evaluated with the same product + analytic tail
    as :func:`twinsieve.singular.singular_series`, so the two agree to
    machine precision (``tests/test_sextuplet.py`` pins that).
    """
    off = tuple(sorted({int(o) for o in offsets}))
    if not off:
        return SeriesDetail(off, 1.0, True)
    kk = len(off)
    D = off[-1] - off[0]
    if primes is None:
        primes = primes_upto(max(cutoff, D))
    primes = np.asarray(primes, dtype=np.int64)

    for p in primes:
        p = int(p)
        if p > D:
            break
        nu = _nu_p(off, p)
        if nu == p:
            return SeriesDetail(off, 0.0, False, p, nu,
                                {"reason": "all residue classes covered"})

    s = singular_series(off, primes=primes, cutoff=cutoff)
    return SeriesDetail(off, float(s), True, None, None)


def _prefix_tables(primes: np.ndarray, cutoff: int) -> dict:
    """Prefix sums over primes of the generic 6-tuple log-factor and 1/p^2.

    For a shape whose offsets span a range ``D >= 14``, every prime
    ``p > D`` is generic (``nu_p = 6``): the six offsets are distinct
    integers in ``[0, D]`` and ``p > D``, so they occupy six distinct
    residue classes.  The product over those primes is therefore a *prefix
    difference* independent of the shape; only primes ``p <= D`` need a
    per-shape correction.

    The generic factor ``log(1 - 6/p) - 6 log(1 - 1/p)`` is only defined
    for ``p > 6``; primes ``2, 3, 5`` are *never* generic for a 6-tuple
    (a 6-element offset set covers at most ``min(6, p)`` residue classes,
    and at ``p = 5`` it generically covers all five -> obstruction).  Those
    three primes are always ``<= D`` and are therefore handled per shape.
    """
    eff = min(int(cutoff), int(primes[-1]))
    n = int(primes.size)
    g = np.zeros(n + 1, dtype=np.float64)
    inv2 = np.zeros(n + 1, dtype=np.float64)
    log_s = 0.0
    sum_inv2 = 0.0
    for i in range(n):
        p = int(primes[i])
        if p <= eff:
            sum_inv2 += 1.0 / (p * p)
            if p >= 7:
                log_s += math.log1p(-6.0 / p) - 6.0 * math.log1p(-1.0 / p)
        g[i + 1] = log_s
        inv2[i + 1] = sum_inv2
    return {"g": g, "inv2": inv2, "eff": eff, "n": n}


def six_tuple_series_many(k_max: int, primes: np.ndarray | None = None,
                           cutoff: int = DEFAULT_CUTOFF) -> tuple[np.ndarray, dict]:
    """Singular series of every shape ``H(k, m)`` with ``1 <= m < k <= k_max``.

    Returns ``(S, info)`` where ``S`` is a ``(k_max+1) x (k_max+1)`` array
    with ``S[k][m]`` the singular series of ``H(k, m)`` (entries with
    ``m >= k`` are ``0``) and ``info`` a dict with the obstruction records
    ``info["obstruction"][(k, m)] = prime``.

    Implementation: the product over primes ``p > D`` (where ``D`` is the
    shape's span) is generic and shared; primes ``p <= D`` are corrected
    individually.  The analytic tail uses the same
    ``-k(k-1)/2 * (P(2) - sum 1/p^2)`` form as
    :func:`twinsieve.singular.singular_series`.
    """
    if k_max < 2:
        return np.zeros((k_max + 1, k_max + 1)), {"obstruction": {}}
    lim = 6 * k_max + 2
    if primes is None:
        primes = primes_upto(max(cutoff, lim))
    primes = np.asarray(primes, dtype=np.int64)
    if primes.size == 0 or int(primes[-1]) < lim:
        raise ValueError("prime list must cover all primes up to %d" % lim)

    tab = _prefix_tables(primes, cutoff)
    g, inv2, eff, npr = tab["g"], tab["inv2"], tab["eff"], tab["n"]
    # number of primes <= eff and <= D, as *indices* into ``primes``
    idx_eff = int(np.searchsorted(primes, eff, side="right"))
    # tail: -k(k-1)/2 * (P(2) - sum_{p<=eff} 1/p^2), k = 6
    tail = -6.0 * 5.0 / 2.0 * (PRIME_ZETA_2 - inv2[idx_eff])

    S = np.zeros((k_max + 1, k_max + 1), dtype=np.float64)
    obstruction: dict[tuple[int, int], int] = {}

    for k in range(2, k_max + 1):
        for m in range(1, k):
            off = shape_offsets(k, m)
            D = off[-1] - off[0]
            log_s = 0.0
            obstructed = None
            # primes p <= D: the actual nu_p matters, so evaluate them one by one
            for idx in range(npr):
                p = int(primes[idx])
                if p > eff or p > D:
                    break
                nu = _nu_p(off, p)
                if nu == p:
                    obstructed = p
                    break
                log_s += math.log1p(-nu / p) - 6.0 * math.log1p(-1.0 / p)
            if obstructed is not None:
                obstruction[(k, m)] = obstructed
                S[k, m] = 0.0
                continue
            # primes D < p <= eff: generic (nu_p = 6), shared by every shape
            idx_D = int(np.searchsorted(primes, D, side="right"))
            if idx_eff > idx_D:
                log_s += g[idx_eff] - g[idx_D]
            S[k, m] = math.exp(log_s + tail)
    return S, {"obstruction": obstruction}


def four_tuple_series_many(k_max: int, primes: np.ndarray | None = None,
                           cutoff: int = DEFAULT_CUTOFF) -> np.ndarray:
    """Singular series ``S_k`` of the 4-tuples ``{0, 2, 6k, 6k+2}``.

    Thin wrapper around :func:`twinsieve.singular.quadruplet_singular_series_many`
    so that callers of this module need not import both.
    """
    return quadruplet_singular_series_many(k_max, primes=primes, cutoff=cutoff)


# --- counting ---------------------------------------------------------------

def _primality_sieve(n: int) -> np.ndarray:
    """Boolean primality flags for ``0..n`` (numpy Eratosthenes)."""
    if n < 2:
        return np.zeros(max(n + 1, 0), dtype=bool)
    is_prime = np.ones(n + 1, dtype=bool)
    is_prime[0] = is_prime[1] = False
    for p in range(2, int(math.isqrt(n)) + 1):
        if is_prime[p]:
            is_prime[p * p::p] = False
    return is_prime


def count_shape_direct(max_n: int, offsets, primality=None) -> int:
    """Count ``p <= max_n`` with ``p + o`` prime for every ``o`` in offsets.

    A *direct* sieve count, independent of the twin-start bookkeeping used
    in :func:`twin_gap_structure`; the two are cross-checked in
    ``tests/test_sextuplet.py``.

    ``primality`` optionally supplies a boolean primality array covering
    ``0..max_n + span`` (as returned by :func:`_primality_sieve`); passing it
    avoids rebuilding the sieve for every shape in a large enumeration.
    """
    off = tuple(sorted({int(o) for o in offsets}))
    if not off:
        return int(max_n)
    span = max(off)
    if primality is None:
        primality = _primality_sieve(int(max_n) + span)
    else:
        need = int(max_n) + span
        if primality.size < need + 1:
            raise ValueError("primality array too small: need %d entries" % (need + 1))
    mask = primality[: int(max_n) + 1]
    for o in off:
        mask = mask & primality[o: o + int(max_n) + 1]
    return int(mask.sum())


def _is_prime_small(n: int) -> bool:
    """Trial division primality test (independent of the vectorised sieve)."""
    if n < 2:
        return False
    if n % 2 == 0 and n > 2:
        return False
    for d in range(3, int(math.isqrt(n)) + 1, 2):
        if n % d == 0:
            return False
    return True


def exceptional_instances(offsets, obstruction_prime: int,
                          max_n: int = 10 ** 9) -> list[dict]:
    """Enumerate the exceptional instances of an inadmissible shape.

    If the obstruction prime ``q`` covers all residue classes, a
    constellation can only occur when one of its members *equals* ``q``.
    Every candidate start is therefore ``p = q - o`` for one of the offsets
    ``o``; the candidates are checked for primality directly.
    """
    off = tuple(sorted({int(o) for o in offsets}))
    q = int(obstruction_prime)
    out: list[dict] = []
    seen: set[int] = set()
    for o in off:
        p = q - o
        if p <= 0 or p > max_n or p in seen:
            continue
        seen.add(p)
        members = [p + x for x in off]
        if all(m == q or _is_prime_small(m) for m in members):
            out.append({"p": p, "members": members})
    return sorted(out, key=lambda d: d["p"])


@dataclass
class TwinGapStructure:
    """Measured structure of the twin gaps up to ``x``.

    Attributes
    ----------
    b_k : counts of *all* twin pairs at distance ``6k`` (not necessarily
        consecutive).
    a_k : counts of *consecutive* twin pairs at distance ``6k``.
    interior : ``interior[(k, m)]`` counts of distance-``6k`` twin pairs
        that also carry an interior twin pair at distance ``6m``.
    interior_union : ``interior_union[k]`` counts of distance-``6k`` twin
        pairs carrying at least one interior twin pair.
    """

    x: int
    n_twins: int
    b_k: dict[int, int]
    a_k: dict[int, int]
    interior: dict[tuple[int, int], int]
    interior_union: dict[int, int]

    def as_dict(self) -> dict:
        return {
            "x": self.x,
            "n_twins": self.n_twins,
            "b_k": {str(k): v for k, v in sorted(self.b_k.items())},
            "a_k": {str(k): v for k, v in sorted(self.a_k.items())},
            "interior": {f"{k}:{m}": v
                         for (k, m), v in sorted(self.interior.items())},
            "interior_union": {str(k): v
                               for k, v in sorted(self.interior_union.items())},
        }


def twin_gap_structure(twin_starts, k_max: int) -> TwinGapStructure:
    """Measure ``B_k``, ``A_k`` and the interior-twin counts from data.

    ``twin_starts`` is the ascending array of twin-pair starts ``p`` (with
    ``p`` and ``p+2`` prime).

    * ``B_k`` = number of ``p`` with ``p`` and ``p+6k`` both twin starts.
    * ``A_k`` = number of *consecutive* twin pairs with gap ``6k``.
    * ``interior[(k, m)]`` = number of ``p`` with ``p``, ``p+6m`` and
      ``p+6k`` all twin starts.
    """
    S = np.asarray(twin_starts, dtype=np.int64)
    b_k: dict[int, int] = {}
    a_k: dict[int, int] = {}
    interior: dict[tuple[int, int], int] = {}
    interior_union: dict[int, int] = {}

    if S.size >= 2:
        diffs = np.diff(S)
        gaps = diffs // 6
        for g, cnt in zip(*np.unique(gaps, return_counts=True)):
            a_k[int(g)] = int(cnt)

    for k in range(1, k_max + 1):
        shifted = S - 6 * k
        both = np.intersect1d(S, shifted, assume_unique=True)
        b_k[k] = int(both.size)
        union_p: np.ndarray | None = None
        for m in range(1, k):
            triple = np.intersect1d(np.intersect1d(S, S - 6 * m,
                                                   assume_unique=True),
                                    shifted, assume_unique=True)
            interior[(k, m)] = int(triple.size)
            union_p = triple if union_p is None else np.union1d(union_p, triple)
        interior_union[k] = 0 if union_p is None else int(union_p.size)
    return TwinGapStructure(x=int(S[-1]) if S.size else 0,
                            n_twins=int(S.size),
                            b_k=b_k, a_k=a_k,
                            interior=interior, interior_union=interior_union)


# --- conditional model ------------------------------------------------------

def conditional_rates(k: int, s_k: float, s_ext_row: np.ndarray,
                      x: float) -> np.ndarray:
    """Conditional HL rates ``q_m(x) = (S_ext(k, m) / S_k) / log(x)^2``.

    ``s_ext_row`` holds ``S_ext(k, m)`` for ``m = 1 .. k-1`` (index ``m``);
    inadmissible shapes contribute ``0``.
    """
    k = int(k)
    if s_k <= 0:
        raise ValueError("s_k must be positive")
    l2 = math.log(x) ** 2
    rates = np.zeros(max(k - 1, 0), dtype=np.float64)
    for m in range(1, k):
        rates[m - 1] = float(s_ext_row[m]) / s_k / l2
    return rates


def _decade_grid(x: float, t0: float, npts: int) -> np.ndarray:
    """Grid of ``t`` values, dense per decade, from ``t0`` to ``x``."""
    xs: list[np.ndarray] = []
    a = float(t0)
    while a < x:
        b = min(a * 10.0, x)
        xs.append(np.linspace(a, b, npts))
        if b >= x:
            break
        a = b
    return np.concatenate(xs)


def model_fractions(k: int, s_k: float, s_ext_row: np.ndarray, x: float,
                    t0: float = 5.0, npts: int = 4001) -> dict:
    """Model fractions of distance-``6k`` twin pairs with no interior twin.

    Returns a dict with

    * ``independence``: ``int w(t) prod_m (1 - q_m(t)) dt / int w(t) dt``,
    * ``poisson_rate``: ``int w(t) exp(-sum_m q_m(t)) dt / int w(t) dt``,
    * ``poisson_unconditional``: ``exp(-6 (k-1) rho)`` with
      ``rho = 2 C_2 / log(x)^2`` (the falsified baseline),

    where ``w(t) = 1 / log(t)^4`` is the 4-tuple density factor.

    The conditional rates are clamped to ``[0, 1]`` in the *independence*
    variant: for very small ``t`` the HL local density is not valid, and an
    unclamped factor can flip sign.  The integration starts at ``t0 = 5``
    because no 6-tuple shape can be realised below ``p = 5``.
    """
    from .analysis import C2_REFERENCE

    k = int(k)
    rho = 2.0 * C2_REFERENCE / math.log(x) ** 2
    poisson_uncond = math.exp(-6.0 * (k - 1) * rho)
    if k == 1:
        return {"independence": 1.0, "poisson_rate": 1.0,
                "poisson_unconditional": 1.0,
                "rates": [], "weight_total": None}

    grid = _decade_grid(x, t0, npts)
    l2 = np.log(grid) ** 2
    w = 1.0 / (l2 ** 2)

    q = np.zeros((k - 1, grid.size), dtype=np.float64)
    for m in range(1, k):
        c = float(s_ext_row[m]) / s_k
        q[m - 1] = c / l2

    q_clamped = np.clip(q, 0.0, 1.0)
    f_indep = np.prod(1.0 - q_clamped, axis=0)
    f_pois = np.exp(-q.sum(axis=0))

    num_indep = float(np.trapezoid(f_indep * w, grid))
    num_pois = float(np.trapezoid(f_pois * w, grid))
    den = float(np.trapezoid(w, grid))
    return {
        "independence": num_indep / den if den else float("nan"),
        "poisson_rate": num_pois / den if den else float("nan"),
        "poisson_unconditional": poisson_uncond,
        "rates": [float(r) for r in conditional_rates(k, s_k, s_ext_row, x)],
        "weight_total": den,
    }
