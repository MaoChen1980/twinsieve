# -*- coding: utf-8 -*-
"""Sieve-leftover layer (production line G).

First-principles restatement
----------------------------
A sieve removes integers whose residue classes are covered by a small prime
q.  What survives the removal is the *sifting survivor set*

    S(z, x) = { n in [1, x] : gcd(n * (n + 2), P(z)) = 1 },

i.e. the integers n for which neither n nor n+2 has a prime factor <= z.
The twin primes are the sub-set of S(z, x) with both members prime.  A sieve
never looks at the *size* of the remaining factors, so it cannot separate the
two.  The obstruction is parity: a sieve is blind to the parity of
Omega(m), the number of prime factors of m counted with multiplicity.

This module measures that blindness exactly (integer arithmetic only):

  * the factorisation-class matrix  M[a][b] = #{ n in S : Omega(n)=a,
    Omega(n+2)=b }  -- the population the sieve cannot distinguish;
  * the *leak*  leak(z) = 1 - M[1][1] / |S(z, x)|  -- the fraction of
    survivors that the sieve cannot certify as a twin pair;
  * the *excess correlation*  E(z) = P11 - P1^2, where P11 = M[1][1]/|S| is
    the observed frequency of prime pairs among survivors and P1 is the
    single-number prime frequency among z-rough integers -- so E(z)
    separates "how much of the twin-pair density is genuine correlation"
    from "how much is local density".

Two exact facts used as test oracles (independent of this implementation):

  (F1) Threshold.  If z >= isqrt(x + 2) then every z-rough m <= x + 2 is
       prime (a composite m <= x+2 has a prime factor <= sqrt(m) <=
       sqrt(x+2) <= z).  Hence M[1][1] == |S| and leak == 0.
  (F2) Omega bound.  A z-rough m <= x+2 satisfies
       Omega(m) <= floor(log(x+2) / log z).

Provenance: derived in docs/REPORT.md section 2.7 (ledger E19-E23).
"""
import math

import numpy as np

from .sieve import base_primes

__all__ = [
    "C2",
    "z_rough_survivors",
    "count_rough_integers",
    "omega_values",
    "brun_main_term",
    "factor_class_matrix",
    "leftover_profile",
]

# Twin prime constant (independent source: OEIS A005597 / standard reference).
C2 = 0.66016181584686957392781211001455577843262336
EULER_GAMMA = 0.57721566490153286060651209008240243104215933593992


def _base_residues(gap: int) -> tuple:
    """All residues r (mod 6) with 2,3 not dividing r*(r+gap).

    For an even gap this set always exists (the two members of a prime pair
    are both coprime to 6).  It is an exact restriction, not a heuristic.

    Cardinality: 1 when 3 does not divide gap, 2 (namely r = 1 and r = 5)
    when 3 divides gap.  The earlier single-residue assumption silently
    dropped half of the survivors for gap in {6, 12, 18, ...}.
    """
    res = tuple(r for r in range(6)
                if r % 2 == 1 and (r % 3) != 0 and ((r + gap) % 3) != 0)
    if not res:
        raise ValueError("no admissible residue mod 6 for gap=%d" % gap)
    return res


def _base_residue(gap: int) -> int:
    """Deprecated single-residue accessor (kept for backward compatibility).

    Correct only when the admissible set is a singleton, i.e. when 3 does not
    divide gap.  For 3 | gap it refuses instead of silently returning one of
    the two admissible classes -- use :func:`_base_residues` instead.
    """
    res = _base_residues(gap)
    if len(res) != 1:
        raise ValueError(
            "gap=%d admits %d residue classes mod 6 (%r); use _base_residues"
            % (gap, len(res), res))
    return res[0]


def _ensure_primes(primes, limit: int) -> np.ndarray:
    """Return a prime list containing every prime <= ``limit``.

    Guard against a *silently* under-sieved run: if the caller's prime list
    stops below ``limit``, the sieve would miss small primes and the
    survivor set would come out too large (wrong, but plausible-looking).
    Extending the list is cheap and exact.
    """
    limit = int(limit)
    if primes is None:
        return base_primes(limit)
    ps = np.asarray(primes, dtype=np.int64)
    if ps.size and int(ps[-1]) >= limit:
        return ps
    return base_primes(limit)


def _base_universe(x: int, gap: int) -> np.ndarray:
    """All ``n in [1, x]`` whose class mod 6 is admissible for ``gap``.

    That is: 2 does not divide n(n+gap) and 3 does not divide n(n+gap).
    This is the *universe* (pre-sieve) used by the parity and resolvability
    lines; the survivor set is a subset of it.
    """
    x = int(x)
    gap = int(gap)
    if x < 1:
        return np.zeros(0, dtype=np.int64)
    parts = [np.arange(r if r > 0 else 6, x + 1, 6, dtype=np.int64)
             for r in _base_residues(gap)]
    return np.unique(np.concatenate(parts))


def z_rough_survivors(x: int, z: int, primes=None, gap: int = 2) -> np.ndarray:
    """Return ``n in [1, x]`` with ``gcd(n*(n+gap), P(z)) = 1`` (sorted).

    ``z`` must be >= 3.  For z >= 3 the survivors are a subset of the
    admissible residue classes mod 6 given by :func:`_base_residues` (one
    class when 3 does not divide gap, two when 3 divides gap), because every
    other class has 2 | n(n+gap) or 3 | n(n+gap).
    """
    x = int(x)
    z = int(z)
    gap = int(gap)
    if x < 1:
        return np.zeros(0, dtype=np.int64)
    if z < 3:
        raise ValueError("z must be >= 3 (the mod-6 restriction needs 2 and 3)")
    if gap % 2 != 0:
        raise ValueError("gap must be even (both members must be odd)")
    primes = _ensure_primes(primes, max(z, int(math.isqrt(x + 2)) + 2))
    cand = _base_universe(x, gap)
    for q in primes:
        if q > z:
            break
        if q < 5:
            continue
        r = cand % q
        cand = cand[(r != 0) & (r != (q - gap) % q)]
    return cand


def count_rough_integers(x: int, z: int, primes=None) -> int:
    """Count integers ``m in [1, x]`` with no prime factor <= z."""
    x = int(x)
    z = int(z)
    primes = _ensure_primes(primes, z)
    ok = np.ones(x + 1, dtype=bool)
    for q in primes:
        if q > z:
            break
        ok[q::q] = False
    ok[0] = False
    return int(ok.sum())


def omega_values(values, primes_sqrt) -> np.ndarray:
    """``Omega(m)`` (prime factors with multiplicity) for each m in values.

    Exact: trial division by every prime <= sqrt(x+2).  Any factor left
    over is > sqrt(x+2); since m <= x+2 it can then only be a single prime
    factor, which is counted once.
    """
    values = np.asarray(values, dtype=np.int64)
    if values.size == 0:
        return np.zeros(0, dtype=np.int32)
    rem = values.copy()
    om = np.zeros(values.size, dtype=np.int32)
    for p in primes_sqrt:
        p = int(p)
        if p < 2:
            continue
        while True:
            div = (rem % p) == 0
            if not div.any():
                break
            rem[div] //= p
            om[div] += 1
    om += (rem > 1).astype(np.int32)
    return om


def brun_main_term(x: int, z: int, primes=None) -> dict:
    """Brun/Selberg main term for the *pairs* n, n+2 free of factors <= z.

    Two normalisations are returned:

      ``finite``  x * (1/6) * prod_{5 <= q <= z} (1 - 2/q)
                  -- the exact finite product of the naive sieve;
      ``asymptotic``  2 * C2 * exp(-2 gamma) * x / log(z)^2
                  -- its closed form (Brun's constant term).
    """
    x = int(x)
    z = int(z)
    primes = _ensure_primes(primes, z)
    prod = 1.0
    for q in primes:
        if q > z:
            break
        if q < 5:
            continue
        prod *= (1.0 - 2.0 / q)
    finite = x * prod / 6.0
    asymptotic = 2.0 * C2 * math.exp(-2.0 * EULER_GAMMA) * x / math.log(z) ** 2
    return {"finite": finite, "asymptotic": asymptotic}


def factor_class_matrix(x: int, z: int, primes=None, primes_sqrt=None,
                        pi_x: int | None = None, pi_z: int | None = None,
                        gap: int = 2) -> dict:
    """Exact factorisation-class decomposition of the sifting survivors.

    Returns a dict with the survivor count, the class matrix
    ``M[a][b] = #{ n : Omega(n)=a, Omega(n+gap)=b }``, the leak, the parity
    split and the single-number benchmarks.
    """
    x = int(x)
    z = int(z)
    gap = int(gap)
    primes = _ensure_primes(primes, max(z, int(math.isqrt(x + 2)) + 2))
    if primes_sqrt is None:
        primes_sqrt = primes
    surv = z_rough_survivors(x, z, primes, gap=gap)
    om1 = omega_values(surv, primes_sqrt)
    om2 = omega_values(surv + gap, primes_sqrt)
    total = int(surv.size)
    kmax = int(max(om1.max() if om1.size else 0,
                   om2.max() if om2.size else 0)) + 1
    matrix = np.zeros((kmax, kmax), dtype=np.int64)
    if total:
        np.add.at(matrix, (om1, om2), 1)
    m11 = int(matrix[1, 1]) if kmax > 1 else 0

    even1 = int((om1 % 2 == 0).sum())
    even2 = int((om2 % 2 == 0).sum())
    both_odd = int(((om1 % 2 == 1) & (om2 % 2 == 1)).sum())

    # single-number benchmark: among z-rough integers <= x, the fraction
    # that are prime is (pi(x) - pi(z)) / #{z-rough integers <= x}
    n_rough = count_rough_integers(x, z, primes)
    if pi_x is None:
        pi_x = _pi_upto(x)
    if pi_z is None:
        pi_z = _pi_upto(z)
    p1 = ((pi_x - pi_z) / n_rough) if n_rough else float("nan")
    p11 = (m11 / total) if total else float("nan")

    main = brun_main_term(x, z, primes)
    out = {
        "x": x,
        "z": z,
        "gap": gap,
        "theta": math.log(z) / math.log(x) if x > 1 and z > 1 else float("nan"),
        "survivors": total,
        "class_matrix": [[int(v) for v in row] for row in matrix],
        "m11": m11,
        "leak": (1.0 - p11) if total else float("nan"),
        "p11": p11,
        "p1_single": p1,
        "p1_independence": p1 * p1,
        "excess_correlation": (p11 - p1 * p1) if total else float("nan"),
        "n_rough_integers": n_rough,
        "pi_x": pi_x,
        "pi_z": pi_z,
        "omega_n_even": even1,
        "omega_n2_even": even2,
        "both_odd": both_odd,
        "both_odd_fraction": (both_odd / total) if total else float("nan"),
        "omega_max": kmax - 1,
        "brun_main_finite": main["finite"],
        "brun_main_asymptotic": main["asymptotic"],
        "brun_ratio_finite": (total / main["finite"]) if main["finite"] else float("nan"),
        "hl_twin_prediction": 2.0 * C2 * x / math.log(x) ** 2,
    }
    return out


def _pi_upto(n: int) -> int:
    """Number of primes <= n (numpy Eratosthenes, independent of collect)."""
    n = int(n)
    if n < 2:
        return 0
    is_prime = np.ones(n + 1, dtype=bool)
    is_prime[0] = is_prime[1] = False
    for p in range(2, int(math.isqrt(n)) + 1):
        if is_prime[p]:
            is_prime[p * p::p] = False
    return int(is_prime.sum())


def leftover_profile(x: int, thetas, primes=None, pi_x: int | None = None,
                     gap: int = 2) -> list:
    """Class decomposition for a grid of sifting exponents theta (z = x**theta)."""
    x = int(x)
    thetas = list(thetas)
    z_max = max([max(3, int(round(x ** float(t)))) for t in thetas] or [3])
    primes = _ensure_primes(primes, max(z_max, int(math.isqrt(x + 2)) + 2))
    if pi_x is None:
        pi_x = _pi_upto(x)
    rows = []
    for theta in thetas:
        z = max(3, int(round(x ** float(theta))))
        rows.append(factor_class_matrix(x, z, primes=primes,
                                        pi_x=pi_x, gap=gap))
    return rows
