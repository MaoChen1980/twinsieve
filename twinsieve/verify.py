"""Independent, deliberately naive reference implementations.

These exist so that the fast path in ``sieve.py`` is checked against code that
shares no logic with it.  Slow by design: correctness over speed.
"""

from __future__ import annotations

import math

__all__ = ["brute_twin_pairs", "brute_twin_starts", "is_prime_trial"]


def is_prime_trial(n: int) -> bool:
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


def brute_twin_starts(max_n: int) -> list[int]:
    """All p <= max_n with p and p+2 both prime (trial division)."""
    out = []
    for p in range(3, max_n + 1, 2):
        if is_prime_trial(p) and is_prime_trial(p + 2):
            out.append(p)
    return out


def brute_twin_pairs(max_n: int) -> int:
    """Number of twin pairs (p, p+2) with p + 2 <= max_n (trial division)."""
    n = 0
    for p in range(3, max_n + 1, 2):
        if is_prime_trial(p) and is_prime_trial(p + 2):
            n += 1
    return n


def brute_prime_count(max_n: int) -> int:
    return sum(1 for p in range(2, max_n + 1) if is_prime_trial(p))


def li(x: float) -> float:
    """Offset logarithmic integral li(x) = integral_0^x dt / log t (PV at 1).

    Used only for Hardy-Littlewood comparisons; the value at small x is
    irrelevant because we only evaluate it for x >= 10.
    """
    return _li(x)


def _li(x: float) -> float:
    # Numerical integration of 1/log t from 2 to x, plus the constant
    # li(2) = 1.0451637801174928 (so that li matches the standard offset
    # definition at the low end).
    if x <= 2:
        return 0.0
    n = 200000
    h = (x - 2.0) / n
    total = 0.0
    for i in range(n + 1):
        t = 2.0 + i * h
        w = 1.0 if i in (0, n) else (4.0 if i % 2 == 1 else 2.0)
        total += w / math.log(t)
    return 1.0451637801174928 + total * h / 3.0
