"""Hardy-Littlewood singular series and the second-order twin-gap model.

Why this module exists
----------------------
The lattice-aware null of :mod:`twinsieve.lattice` says: twin pairs live on
the lattice ``5 (mod 6)``, so the spacing between consecutive twin pairs is
a multiple of 6, and the analogue of an exponential gap law is a *geometric*
gap law (homogeneous Poisson process on a lattice of spacing 6).

That null is *arithmetically* correct but *statistically* flat: it predicts
the same dispersion for every spacing ``6k``.  The measured twin gaps are
**under-dispersed** relative to it (see ``docs/REPORT.md`` section 2.4: the
standardised variance is about 14 bootstrap standard deviations below the
lattice null).  The arithmetic of twin pairs explains *why* gaps must be
multiples of 6, but not *which* multiples are favoured.

That "which multiples" is exactly what the Hardy-Littlewood singular series
knows about.  Two consecutive twin pairs at distance ``6k`` form the prime
4-tuple

    A_k = {0, 2, 6k, 6k+2}

(the twin pair ``(p, p+2)`` and the twin pair ``(p+6k, p+6k+2)``).  The HL
k-tuple conjecture predicts that the number of such 4-tuples below ``x`` is

    N_k(x) ~ S(A_k) * li_4(x),      S(A) = prod_p (1 - nu_p/p) / (1 - 1/p)^4

with ``nu_p = |A mod p|`` the number of distinct residue classes of ``A``
modulo ``p``.  Multiplying the raw coincidence rate ``S(A_k)`` by the
probability that no *intermediate* twin pair occurs (a Poisson factor
``exp(-6k rho)`` with ``rho = 2 C_2 / log(x)^2``) gives the predicted
distribution of the *consecutive* twin spacing:

    P(gap = 6k)  ~  S(A_k) * exp(-6 k rho)          (shape)
    N_k(x)       ~  S(A_k) * li_4(x) * exp(-6 k rho)  (absolute count)

Everything in this module is a *model*, not a theorem: the HL k-tuple
conjecture is itself unproved.  The module therefore computes the
*ingredients* (singular series, logarithmic integrals, model weights) and
lets the caller compare them with data.

Numerical note
--------------
The infinite product is truncated at a prime cutoff ``B`` and the tail is
added analytically.  For ``p > B`` the pattern is generic (``nu_p = k``) and

    log f_p = log(1 - k/p) - k log(1 - 1/p)
            = -k(k-1)/(2 p^2) - (k^3-k)/(3 p^3) - ...

so the tail contributes ``-k(k-1)/2 * sum_{p>B} 1/p^2``.  With
``B = 10^6`` the neglected ``p^-3`` remainder is below ``10^-12`` and the
dominant error is the cancellation in ``P(2) - sum_{p<=B} 1/p^2`` (about
``10^-9`` relative).

References for the *inputs* (not for the derivation above):
  * twin prime constant C_2 = 0.6601618158468695 -- OEIS A005597;
  * prime quadruplets p, p+2, p+6, p+8 -- OEIS A007530;
  * prime zeta P(2) = sum_p 1/p^2 = 0.4522474200410654985065... -- a
    classical constant, computed via ``P(s) = sum_{m>=1} mu(m)/m log zeta(ms)``.
"""

from __future__ import annotations

import math

import numpy as np
from scipy.integrate import quad

__all__ = [
    "PRIME_ZETA_2",
    "primes_upto",
    "singular_series",
    "quadruplet_singular_series",
    "quadruplet_singular_series_many",
    "twin_gap_singular_series_many",
    "li_order",
    "li4",
    "gap_model_weights",
    "gap_model_cdf",
]

#: Prime zeta function P(2) = sum_{p prime} 1/p^2.
PRIME_ZETA_2 = 0.45224742004106549850654336483224793417323134323989

#: Default prime cutoff for the explicit product plus analytic tail.
DEFAULT_CUTOFF = 1_000_000


def primes_upto(n: int) -> np.ndarray:
    """All primes ``<= n`` (plain Eratosthenes sieve, numpy boolean array)."""
    if n < 2:
        return np.zeros(0, dtype=np.int64)
    sieve = np.ones(n + 1, dtype=bool)
    sieve[0] = sieve[1] = False
    for p in range(2, int(math.isqrt(n)) + 1):
        if sieve[p]:
            sieve[p * p::p] = False
    return np.flatnonzero(sieve).astype(np.int64)


def singular_series(offsets, primes: np.ndarray | None = None,
                    cutoff: int = DEFAULT_CUTOFF) -> float:
    """Singular series ``S(A) = prod_p (1 - nu_p/p) / (1 - 1/p)^k``.

    ``offsets`` is the constellation ``A`` (a collection of integers), ``k =
    len(set(A))``.  ``nu_p`` is the number of distinct residues of ``A``
    modulo ``p``.  The product is evaluated explicitly for every prime up to
    ``cutoff`` and completed with the analytic tail described in the module
    docstring.

    ``primes`` must contain all primes up to ``max(cutoff, D)`` where ``D``
    is the largest difference of two offsets (primes above ``D`` are
    generic, ``nu_p = k``).
    """
    off = sorted({int(o) for o in offsets})
    k = len(off)
    if k == 0:
        return 1.0
    D = max(off) - min(off)
    if primes is None:
        primes = primes_upto(max(cutoff, D))
    primes = np.asarray(primes, dtype=np.int64)
    if primes.size == 0 or int(primes[-1]) < D:
        raise ValueError("prime list must cover all primes up to %d" % D)
    # explicit product up to ``eff``; the tail covers the primes above it
    eff = min(int(cutoff), int(primes[-1]))

    log_s = 0.0
    sum_inv2 = 0.0
    for p in primes:
        p = int(p)
        if p > eff:
            break
        if p <= D:
            nu = len({o % p for o in off})
        else:
            nu = k
        log_s += math.log1p(-nu / p) - k * math.log1p(-1.0 / p)
        sum_inv2 += 1.0 / (p * p)
    log_s += -k * (k - 1) / 2.0 * (PRIME_ZETA_2 - sum_inv2)
    return math.exp(log_s)


def _generic_quadruplet_series(primes: np.ndarray, cutoff: int) -> float:
    """``S`` of the *generic* 4-tuple (nu_p = 4 for every p >= 5).

    The pattern ``A_k = {0, 2, 6k, 6k+2}`` always has ``nu_2 = 1`` and
    ``nu_3 = 2``; for every prime ``p >= 5`` the residues are generic
    (``nu_p = 4``) unless ``p`` divides one of ``6k``, ``6k-2``, ``6k+2``.
    This routine evaluates the generic product once; the per-``k``
    corrections are applied by :func:`quadruplet_singular_series_many`.
    """
    log_s = 0.0
    sum_inv2 = 0.0
    eff = min(int(cutoff), int(primes[-1]))
    for p in primes:
        p = int(p)
        if p > eff:
            break
        nu = 1 if p == 2 else (2 if p == 3 else 4)
        log_s += math.log1p(-nu / p) - 4 * math.log1p(-1.0 / p)
        sum_inv2 += 1.0 / (p * p)
    log_s += -6.0 * (PRIME_ZETA_2 - sum_inv2)  # k(k-1)/2 = 6 for k = 4
    return math.exp(log_s)


def quadruplet_singular_series_many(k_max: int,
                                     primes: np.ndarray | None = None,
                                     cutoff: int = DEFAULT_CUTOFF) -> np.ndarray:
    """Singular series ``S(A_k)`` for ``k = 1 .. k_max``.

    ``A_k = {0, 2, 6k, 6k+2}`` -- the 4-tuple formed by two twin pairs at
    distance ``6k``.  The returned array is indexed by ``k`` (entry ``0`` is
    unused / zero).

    Implementation: the generic 4-tuple product is evaluated once, then each
    prime ``p >= 5`` at which the pattern is *not* generic contributes a
    correction ``(p - nu_p)/(p - 4)``.  A prime is non-generic for ``k``
    exactly when it divides ``6k`` (then ``nu_p = 2``) or ``6k - 2`` /
    ``6k + 2`` (then ``nu_p = 3``); the affected ``k`` are enumerated by
    residue class, which keeps the cost at ``O(K log log K)``.
    """
    if k_max < 1:
        return np.zeros(1, dtype=np.float64)
    lim = 6 * k_max + 2
    if primes is None:
        primes = primes_upto(max(cutoff, lim))
    primes = np.asarray(primes, dtype=np.int64)
    if primes.size == 0 or int(primes[-1]) < lim:
        raise ValueError("prime list must cover all primes up to %d" % lim)

    base = _generic_quadruplet_series(primes, cutoff)
    ratios = np.ones(k_max + 1, dtype=np.float64)
    for p in primes:
        p = int(p)
        if p < 5:
            continue
        if p > lim:
            break
        # 6k = 0 (mod p)  ->  residues {0,2,0,2}, nu = 2
        for k in range(p, k_max + 1, p):
            ratios[k] *= (p - 2) / (p - 4)
        # 6k = +-2 (mod p)  ->  nu = 3
        inv6 = pow(6, p - 2, p)
        for r in ((2 * inv6) % p, (-2 * inv6) % p):
            start = r if r != 0 else p
            for k in range(start, k_max + 1, p):
                ratios[k] *= (p - 3) / (p - 4)
    out = np.zeros(k_max + 1, dtype=np.float64)
    out[1:] = base * ratios[1:]
    return out


def twin_gap_singular_series_many(spacing: int, k_max: int,
                                  primes: np.ndarray | None = None,
                                  cutoff: int = DEFAULT_CUTOFF) -> np.ndarray:
    """Singular series of ``{0, 2, M k, M k + 2}`` for ``k = 1 .. k_max``.

    This is the shape series of "two twin pairs at distance ``M k``" for a
    *general* lattice spacing ``M`` (a multiple of 6).  The twin-pair gap
    law of this project lives on the six-grid (``M = 6``); the
    residue-class-conditional version lives on the ``M = 30`` or
    ``M = 210`` grid.  The returned array is indexed by ``k`` (entry ``0``
    is unused / zero).

    The rule for the number of distinct residues ``nu_p`` of the
    constellation ``{0, 2, M k, M k + 2}`` is

    * ``nu_2 = 1`` (``M`` is even, so all four offsets are even);
    * ``nu_3 = 2`` (``3 | M``, so the offsets collapse to ``{0, 2}``);
    * for ``p >= 5``: ``nu_p = 2`` if ``p | M`` (all offsets collapse to
      ``{0, 2}``), ``nu_p = 2`` if ``k == 0 (mod p)`` (``M k == 0``),
      ``nu_p = 3`` if ``M k == +-2 (mod p)``, and ``nu_p = 4`` otherwise.

    The same rule holds for the *class-conditional* constellation
    ``{r, r + 2, r + M k, r + M k + 2}`` with ``gcd(r, M) = 1``: the
    offsets ``r`` and ``r + 2`` are always present, so ``nu_p`` is the
    same function of ``p`` and ``k``.  That is what makes this series
    usable for the within-class null.

    For ``M = 6`` the function reproduces
    :func:`quadruplet_singular_series_many` exactly (that identity is
    checked by the test suite as a cross-validation against an
    independent implementation).
    """
    M = int(spacing)
    if M < 6 or M % 6 != 0:
        raise ValueError("spacing must be a positive multiple of 6")
    if k_max < 1:
        return np.zeros(1, dtype=np.float64)
    lim = M * k_max + 2
    if primes is None:
        primes = primes_upto(max(cutoff, lim))
    primes = np.asarray(primes, dtype=np.int64)
    if primes.size == 0 or int(primes[-1]) < lim:
        raise ValueError("prime list must cover all primes up to %d" % lim)

    # generic base: nu_2 = 1, nu_3 = 2, nu_p = 4 for p >= 5
    log_s = 0.0
    sum_inv2 = 0.0
    eff = min(int(cutoff), int(primes[-1]))
    for p in primes:
        p = int(p)
        if p > eff:
            break
        nu = 1 if p == 2 else (2 if p == 3 else 4)
        log_s += math.log1p(-nu / p) - 4 * math.log1p(-1.0 / p)
        sum_inv2 += 1.0 / (p * p)
    log_s += -6.0 * (PRIME_ZETA_2 - sum_inv2)  # k(k-1)/2 = 6 for a 4-tuple
    base = math.exp(log_s)

    ratios = np.ones(k_max + 1, dtype=np.float64)
    for p in primes:
        p = int(p)
        if p < 5:
            continue
        if p > lim:
            break
        if M % p == 0:
            # every k collapses to nu_p = 2 -> one global correction
            ratios[1:] *= (p - 2) / (p - 4)
            continue
        # M k == 0 (mod p)  ->  nu_p = 2
        for k in range(p, k_max + 1, p):
            ratios[k] *= (p - 2) / (p - 4)
        # M k == +-2 (mod p)  ->  nu_p = 3
        inv_m = pow(M, p - 2, p)
        for r in ((2 * inv_m) % p, (-2 * inv_m) % p):
            start = r if r != 0 else p
            for k in range(start, k_max + 1, p):
                ratios[k] *= (p - 3) / (p - 4)

    out = np.zeros(k_max + 1, dtype=np.float64)
    out[1:] = base * ratios[1:]
    return out


def quadruplet_singular_series(k: int, primes: np.ndarray | None = None,
                               cutoff: int = DEFAULT_CUTOFF) -> float:
    """Singular series of ``A_k = {0, 2, 6k, 6k+2}`` for a single ``k``."""
    vals = quadruplet_singular_series_many(int(k), primes=primes, cutoff=cutoff)
    return float(vals[int(k)])


# --- logarithmic integrals -------------------------------------------------

_LI4_X0 = 10 ** 6


def _li4_asymptotic(x: float, terms: int = 30) -> float:
    """``x * sum_{k>=0} (4)_k / log(x)^(4+k)``, truncated at its smallest term.

    The series is divergent; a fixed number of terms is badly wrong for
    small ``log(x)`` (at ``x = 1e6`` a fixed 30-term sum gives 4.3e6
    instead of 41.3).  Stopping at the smallest term makes the difference
    formula exact to ~1e-11 relative.
    """
    lx = math.log(x)
    term = x / (lx ** 4)
    total = term
    k = 0
    while k < terms:
        nxt = term * (4.0 + k) / lx
        if abs(nxt) > abs(term):
            break
        term = nxt
        total += term
        k += 1
    return total


def _li4_from_2_to_x0() -> float:
    val, _ = quad(lambda t: 1.0 / (math.log(t) ** 4), 2.0, float(_LI4_X0),
                  epsabs=1e-13, epsrel=1e-13, limit=400)
    return val


_LI4_BASE = _li4_from_2_to_x0()
_LI4_ASYM_BASE = _li4_asymptotic(_LI4_X0)


def li4(x: float) -> float:
    """``int_2^x dt / log(t)^4`` -- the "fourth order" logarithmic integral.

    Computed by segmented quadrature (:func:`twinsieve.analysis.li_order_quad`),
    which agrees with an independent change of variables
    (``int e^u/u^4 du``) to 1e-16 relative.  The asymptotic difference formula
    is *not* used: its optimal truncation leaves an absolute error at the
    anchor that does not cancel (4.7e-4 relative at ``x = 2e6``).
    """
    if x <= 2.0:
        return 0.0
    from .analysis import li_order_quad
    return li_order_quad(x, 4)


def li_order(x: float, order: int) -> float:
    """``int_2^x dt / log(t)^order`` for ``order = 2`` (reuse the fast path)."""
    if order == 2:
        from .analysis import li2
        return li2(x)
    if order == 4:
        return li4(x)
    if x <= 2.0:
        return 0.0
    val, _ = quad(lambda t: 1.0 / (math.log(t) ** order), 2.0, float(x),
                  epsabs=1e-13, epsrel=1e-13, limit=400)
    return val


# --- the second-order gap model -------------------------------------------

def gap_model_weights(k_max: int, rho: float,
                      s_values: np.ndarray | None = None) -> np.ndarray:
    """Unnormalised HL second-order weights ``w_k = S_k * exp(-6 k rho)``.

    ``rho`` is the local twin-pair density ``2 C_2 / log(x)^2``; the
    exponential factor is the Poisson probability that no twin pair occurs
    in the ``k-1`` intermediate lattice blocks.
    """
    if s_values is None:
        s_values = quadruplet_singular_series_many(k_max)
    s_values = np.asarray(s_values, dtype=np.float64)
    k = np.arange(1, k_max + 1, dtype=np.float64)
    w = s_values[1:k_max + 1] * np.exp(-6.0 * rho * k)
    return w


def gap_model_cdf(k_max: int, rho: float,
                  s_values: np.ndarray | None = None) -> np.ndarray:
    """CDF of the normalised model ``P(gap = 6k) ~ S_k exp(-6 k rho)``.

    Returns an array of length ``k_max + 1``; entry ``i`` is
    ``P(gap <= 6 i)``.  Entry ``0`` is 0.
    """
    w = gap_model_weights(k_max, rho, s_values)
    cdf = np.zeros(k_max + 1, dtype=np.float64)
    cdf[1:] = np.cumsum(w)
    total = cdf[-1]
    if total > 0:
        cdf /= total
    return cdf
