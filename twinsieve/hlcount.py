"""HL counting predictions for prime constellations, split into an exact and a
local (large-``t``) part.

Why this module exists
----------------------
The Hardy--Littlewood count of a constellation ``H`` with ``n`` members is

    N_H(x) ~ S(H) * int_2^x dt / log(t)^n  =  S(H) * li_n(x).

The integrand ``1 / log(t)^n`` is the *large-``t``* prime density; near
``t = 2`` it is meaningless (``log 2 = 0.693``, so ``1/log^n(2) = 25`` for
``n = 8``), and the integral over the small-``t`` region is a **constant
contamination** that does *not* shrink as ``x`` grows:

    li_n(x) = li_n_asympt(x) + K_n + o(1),

where ``li_n_asympt(x) = x/log^n(x) * sum_j (n)_j / log^j(x)`` is the
asymptotic expansion (the large-``t`` contribution) and ``K_n`` depends only
on ``n``.

The contamination ``K_n`` is negligible for ``n = 2`` (twins) and small for
``n = 4`` (quadruplets), but it **dominates** for ``n >= 6`` at moderate ``x``:
measured at ``x = 1e7`` it is ``0.09 %`` of ``li_2``, ``1.7 %`` of ``li_4``
and ``313 %`` of ``li_6``.  Using ``li_n(x)`` as the prediction for a
6-member constellation therefore over-predicts by a factor of ~4, while
``li_n_asympt(x)`` is the correct finite-``x`` leading prediction.

This module exposes both, so that predictions can be computed under either
convention and compared against measured counts.

Scope / caveats
---------------
* ``li_n_asympt`` truncates the (divergent) asymptotic series at its
  smallest term -- the standard optimal truncation.  The residual error is
  then ``O(1/log^{2n} x)``-ish relative to the retained sum, which is below
  the resolution of the counts being compared.
* ``li_n_exact`` is the segmented quadrature of
  :func:`twinsieve.analysis.li_order_quad` and is accurate to ~1e-13
  absolute.
* Neither function is a theorem about the twin-prime conjecture: they are
  counting integrals used as *predictions*.
"""

from __future__ import annotations

import math

import numpy as np

from .analysis import li_order_quad

__all__ = [
    "li_n_exact",
    "li_n_asympt",
    "li_n_contamination",
    "constellation_prediction",
    "primality_sieve",
]


def li_n_exact(x: float, n: int) -> float:
    """``int_2^x dt / log(t)^n`` by segmented quadrature (exact integral)."""
    n = int(n)
    if n < 1:
        raise ValueError("order n must be >= 1")
    if x <= 2.0:
        return 0.0
    return li_order_quad(float(x), n)


def li_n_asympt(x: float, n: int, terms: int = 64) -> float:
    """Asymptotic (large-``t``) part of ``li_n``.

    ``x/log^n(x) * sum_{j>=0} (n)_j / log^j(x)`` with the rising factorial
    ``(n)_j = n (n+1) ... (n+j-1)``, truncated at the smallest term (the
    asymptotic series diverges beyond that point).
    """
    return li_n_asympt_with_truncation(x, n, terms)[0]


def li_n_asympt_with_truncation(x: float, n: int,
                                 terms: int = 64) -> tuple[float, int]:
    """``li_n_asympt`` together with the truncation index ``J`` actually used.

    The expansion is ``F_n(x) = sum_{j=0}^{J} (n)_j * x / log^(n+j)(x)`` with
    the rising factorial ``(n)_j``; ``J`` is the largest index that was kept
    (the series is cut just before its terms start growing again).
    """
    n = int(n)
    if n < 1:
        raise ValueError("order n must be >= 1")
    x = float(x)
    lx = math.log(x)
    if lx <= 0.0:
        return 0.0, 0
    term = x / (lx ** n)
    total = term
    j_max = 0
    for j in range(int(terms)):
        nxt = term * (n + j) / lx
        if abs(nxt) > abs(term):
            break
        term = nxt
        total += term
        j_max = j + 1
    return total, j_max


def density_cancellation_residual(n: int, x: float,
                                   terms: int = 64) -> dict:
    """Residual of the *density cancellation* identity.

    Identity (exact, for the truncated expansion ``F_n`` above):

        F_n'(x) = 1/log^n(x) - (n+J) * (n)_J / log^(n+J+1)(x),

    because ``(n+j-1) * (n)_{j-1} = (n)_j`` cancels term by term.  So the
    leading HL density ``1/log^n t`` is not a rough stand-in for
    ``d/dt li_n_asympt(t)``: it agrees with it to within the *last* term of
    the expansion.

    Consequence for the ledger: the constant contamination ``K_n`` lives in
    the *counting* function ``li_n``; its derivative vanishes, so it does
    **not** enter any density weight.  A density weight ``1/log^n t`` is
    already correct in both the "exact" and the "asymptotic" reading.

    Returns the truncation index ``J``, the relative residual
    ``|F_n'(x) - 1/log^n x| / (1/log^n x)`` and the raw correction term.
    """
    n = int(n)
    x = float(x)
    lx = math.log(x)
    if lx <= 0.0:
        return {"n": n, "x": x, "J": 0, "rel_residual": 0.0,
                "correction": 0.0}
    _value, j_max = li_n_asympt_with_truncation(x, n, terms)
    # (n)_J = (n+J-1)! / (n-1)!   and   (n)_{J+1} = (n+J) * (n)_J
    # The derivative of the truncated expansion is
    #     F_n'(x) = 1/log^n(x) - (n)_{J+1} / log^(n+J+1)(x),
    # so the correction term carries the *full* log power n+J+1.
    log_cj = math.lgamma(n + j_max) - math.lgamma(n)
    correction = (n + j_max) * math.exp(log_cj) / (lx ** (n + j_max + 1))
    lead = 1.0 / (lx ** n)
    return {
        "n": n,
        "x": x,
        "J": int(j_max),
        "correction": float(correction),
        "rel_residual": float(abs(correction) / lead),
    }


def li_n_contamination(x: float, n: int) -> float:
    """``li_n(x) - li_n_asympt(x)``: the small-``t`` contamination ``K_n(x)``.

    This converges to a constant ``K_n`` as ``x -> infinity``; the module
    docstring states the decomposition ``li_n = li_n_asympt + K_n + o(1)``.
    """
    return li_n_exact(x, n) - li_n_asympt(x, n)


def constellation_prediction(singular: float, n: int, x: float,
                             method: str = "asympt") -> float:
    """Predicted count of an ``n``-member constellation with singular series
    ``singular`` up to ``x``.

    ``method="asympt"`` uses the large-``t`` density (the correct finite-``x``
    leading prediction); ``method="exact"`` uses the raw integral
    ``int_2^x dt/log^n t`` (which over-predicts for ``n >= 6``).
    """
    if method == "asympt":
        f = li_n_asympt(x, n)
    elif method == "exact":
        f = li_n_exact(x, n)
    else:
        raise ValueError("method must be 'asympt' or 'exact' (got %r)" % method)
    return float(singular) * f


def primality_sieve(n: int) -> np.ndarray:
    """Boolean primality flags for ``0..n`` (numpy Eratosthenes).

    Public twin of the private helper in :mod:`twinsieve.sextuplet`; both
    share the same implementation so that counts computed with either entry
    point are identical.
    """
    n = int(n)
    if n < 2:
        return np.zeros(max(n + 1, 0), dtype=bool)
    is_prime = np.ones(n + 1, dtype=bool)
    is_prime[0] = is_prime[1] = False
    for p in range(2, int(math.isqrt(n)) + 1):
        if is_prime[p]:
            is_prime[p * p::p] = False
    return is_prime
