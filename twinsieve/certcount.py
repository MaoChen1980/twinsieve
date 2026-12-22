# -*- coding: utf-8 -*-
"""Certified counting of twin primes (production line H).

First-principles restatement
----------------------------
Production line G measured what a sieve *cannot* see: the survivor set

    S(z, x) = { n in [1, x] : gcd(n * (n + 2), P(z)) = 1 }

still contains many non-prime-pairs (the *leak*), and G found that at deep
sieving limits the leak vanishes only at the last layer.  G therefore answered
"what does the sieve miss?", but left the practical question open:

    Can a sieve *count* twin primes at all?

This module answers it by adding the only missing ingredient: **certification**.

Define

    A(x)   = #{ twin pairs (n, n+2) : n <= x, both prime }        (truth)
    P2(z)  = #{ twin pairs (n, n+2) : n <= z, both prime }        (small-start twins)
    M11(z) = #{ n in S(z, x) : n and n+2 are both prime }          (certified count)

and the following **exact identity** (proved, not fitted):

    (H1)   M11(z) = A(x) - P2(min(z, x)).

Proof.  A twin pair (n, n+2) has both members prime, so every prime factor of
n(n+2) is >= n.  Hence gcd(n(n+2), P(z)) = 1 iff no prime <= z divides n(n+2)
iff n > z (because if n <= z then n itself is a prime factor <= z; if n > z
then n and n+2 are both prime > z, hence coprime to P(z)).  So the certified
count is exactly the number of twin pairs whose start exceeds z.  QED

Consequences that are the actual content of this module:

  * (H2) **Shallow-sieve advantage.**  The certified count is *almost unbiased*
    for shallow z, because the only error term is P2(z) -- the twin pairs with
    a small start, which are few and explicitly enumerable.  At x = 10^7,
    z = 25 already certifies 58,976 of the 58,980 twin pairs (relative error
    6.8e-05) even though the sieve itself "sees" only 16.6% prime pairs
    (leak = 0.834543 at that layer).  The blind spot of a sieve produces
    *false positives*, and certification removes all of them.
  * (H3) **Cost law.**  Certification costs one primality test per survivor,
    so the workload is |S(z, x)|.  Measured |S| follows |S| ~ c * x / log^2 z
    with c ~ 0.37 (x = 10^7, z in [25, 3162]); deeper sieving is *cheaper*.
  * (H4) **Precision-cost asymmetry.**  The error is P2(z) ~ 2*C2*z/log^2 z
    while the cost is |S| ~ c*x/log^2 z, so error/cost ~ z/x: tightening the
    relative error by a factor of 10 costs only a logarithmic amount of extra
    work.  Shallow sieving + full certification is therefore the *optimal*
    strategy for counting twin primes, not a compromise.
  * (H5) **No contradiction with the sieve barrier.**  Certified counting needs
    primality tests, which are exactly what a pure sieve forbids.  The barrier
    is untouched; this module is a counting tool, not a proof of the twin
    prime conjecture.

Everything here is exact integer arithmetic; the only "predicted" quantities
are the HL/Brun reference values used as comparison oracles (C2 from
OEIS A005597).

Provenance: derived in docs/REPORT.md section 2.8 (ledger group H).
"""
import math

import numpy as np

from .hlcount import primality_sieve
from .leftover import z_rough_survivors

__all__ = [
    "C2",
    "twin_pairs_upto",
    "twin_pairs_start_leq",
    "certified_twin_count",
    "survivor_count",
    "certified_curve",
]

# Twin prime constant (independent source: OEIS A005597).
C2 = 0.66016181584686957392781211001455577843262336


def twin_pairs_upto(x: int, is_prime: np.ndarray | None = None) -> int:
    """Return ``A(x)`` = number of twin pairs (n, n+2) with n <= x."""
    x = int(x)
    if x < 3:
        return 0
    if is_prime is None:
        is_prime = primality_sieve(x + 2)
    n = np.arange(1, x + 1, dtype=np.int64)
    return int((is_prime[n] & is_prime[n + 2]).sum())


def twin_pairs_start_leq(z: int, is_prime: np.ndarray | None = None) -> int:
    """Return ``P2(z)`` = number of twin pairs (n, n+2) with n <= z."""
    z = int(z)
    if z < 3:
        return 0
    if is_prime is None:
        is_prime = primality_sieve(z + 2)
    n = np.arange(1, z + 1, dtype=np.int64)
    return int((is_prime[n] & is_prime[n + 2]).sum())


def survivor_count(x: int, z: int, primes=None, gap: int = 2) -> int:
    """Return ``|S(z, x)|`` -- the number of z-rough candidates (cost of certification)."""
    return int(z_rough_survivors(x, z, primes=primes, gap=gap).size)


def certified_twin_count(x: int, z: int, primes=None, gap: int = 2,
                          is_prime: np.ndarray | None = None) -> int:
    """Return ``M11(z)`` = number of *certified* twin pairs inside S(z, x).

    Certification is an exact primality test of both members (Eratosthenes
    flags), not a heuristic.  The count is exact: it equals the number of
    twin pairs whose start exceeds ``z``.
    """
    x = int(x)
    z = int(z)
    cand = z_rough_survivors(x, z, primes=primes, gap=gap)
    if cand.size == 0:
        return 0
    if is_prime is None:
        is_prime = primality_sieve(x + 2)
    ok = is_prime[cand] & is_prime[cand + gap]
    return int(ok.sum())


def certified_curve(x: int, zs, primes=None, gap: int = 2) -> list:
    """Certified-count curve over a grid of sifting limits ``zs``.

    Every row is exact integer arithmetic.  The reference columns
    (``hl_local``, ``predicted_survivors``) are HL/Brun reference values used
    only for comparison; they are never used to compute the counts.
    """
    x = int(x)
    is_prime = primality_sieve(x + 2)
    a_total = twin_pairs_upto(x, is_prime)
    rows = []
    for z in zs:
        z = int(z)
        if z < 3:
            continue
        surv = int(z_rough_survivors(x, z, primes=primes, gap=gap).size)
        m11 = certified_twin_count(x, z, primes=primes, gap=gap, is_prime=is_prime)
        p2 = twin_pairs_start_leq(min(z, x), is_prime)
        lz = math.log(z)
        rows.append({
            "z": z,
            "survivors": surv,
            "certified": m11,
            "truth_total": a_total,
            "small_start_twins_p2": p2,
            "error": m11 - a_total,
            "rel_error": (m11 - a_total) / a_total if a_total else 0.0,
            "certified_fraction_of_survivors": (m11 / surv) if surv else 0.0,
            "hl_local_p2": 2.0 * C2 * z / (lz * lz),
            "survivor_c_eff": (surv * lz * lz / x) if x else 0.0,
            "predicted_survivors_hl": 2.0 * C2 * x / (lz * lz),
            "identity_holds": (m11 == a_total - p2),
        })
    return rows
