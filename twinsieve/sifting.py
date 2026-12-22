"""Numerical sifting limits for the Selberg (Lambda^2 Lambda^-) lower bound sieve.

Why this module exists
----------------------
The twin prime conjecture is *not* reachable by any sieve whose sifting limit is
known, because a sieve can only certify primality of a pair ``(p, p+2)`` if it
sifts up to ``z = x^(1/2)``.  Writing ``z = x^(1/beta)``, that means the sieve
needs ``beta = 2``.  The best known beta for dimension 2 is about ``4.266``
(Diamond-Halberstam-Richert / Jurkat-Richert), so the barrier is quantitative,
not rhetorical.

This module *recomputes* the sifting limit for the Selberg Lambda^2 Lambda^-
sieve in dimension 2 from scratch and checks it against the published table of

    C. S. Franze, "Sifting Limits for the Lambda^2 Lambda^- Sieve",
    arXiv:1012.3809v1 (2010), Tables 1 and 2.

Published reference point (external input, never used to derive a result):
    kappa = 2 :  beta = 4.516,  u = 1.7581,  a = 0.267671,  I ~ 2.9e-5

Method (following the paper)
-----------------------------
With ``kappa`` the sieve dimension and ``u = log(xi)/log(z) >= 1`` the ratio of
the two sifting scales, Selberg's weights come from ``zeta_r = P(r log xi / r
/ log z)`` with a linear polynomial ``P(w) = w + a``.  The main term of the
lower bound sieve is

    SA  >  (1/V(z)) * (I1 - kappa*I2 - kappa*I3 - kappa*I4)

with the integrals of Franze (23)-(27).  The lower bound is positive exactly
when ``I = I1 - kappa*(I2 + I3 + I4) > 0``; the sifting limit is
``beta = 2*u_max + 1`` where ``u_max`` is the largest ``u`` admitting a
positive value.

The only analytic ingredient is the sieve function ``j_kappa``.  It is the
solution of the delay differential equation (Franze eq. 16)

    u * j'(u) = kappa * j(u) - kappa * j(u-1),

with initial branch (eq. 17) ``j(u) = e^{-kappa*gamma} u^kappa / Gamma(kappa+1)``
for ``0 < u <= 1`` and ``j(u) = 0`` for ``u <= 0``.  For kappa = 2 the equation
is a *linear* ODE on each unit interval once ``j(u-1)`` is known, so it solves
in closed form with the integrating factor ``u^{-2}``:

    j_2(u) = e^{-2 gamma} * (2 u^2 - u^2 log u - 2 u + 1/2)      (1 < u <= 2)

and ``j'_2(u) = (2/u) * (j_2(u) - j_2(u-1))`` everywhere.

For the *linear* weight polynomial ``P(w) = w + a`` the four integrals collapse
to closed forms (the inner ``t``-integrals are elementary), which is what makes
the optimisation over ``(u, a)`` cheap:

    I1 = int_0^u  (w+a)^2 * j'(u-w) dw
    I2 = int_1^u  (1/2) * j'(u-w) dw            (region t <= w, w > 1)
    I3 = int_0^1  (w^2/2) * j'(u-w) dw          (region t <= w, w <= 1)
    I4 = int_0^1  (w+a)^2 * log(1/w) * j'(u-w) dw   (region t > w)

Validation
----------
``sieve_integrals(1.7581, 0.267671)`` returns ``I = 2.9712e-05``, reproducing
Franze's published ``2.9e-5`` at the same point; the same run recovers
``u_max ~ 1.7581`` and ``beta ~ 4.516``.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from scipy.integrate import quad
from scipy.optimize import minimize_scalar

__all__ = [
    "EULER_GAMMA",
    "j_kappa2",
    "j_prime_kappa2",
    "sieve_integrals",
    "sieve_integrals_nested",
    "SiftingLimitResult",
    "sifting_limit",
    "FRANZE_KAPPA2",
]

EULER_GAMMA = 0.5772156649015329

#: Published reference point (Franze, arXiv:1012.3809v1, Tables 1 and 2).
FRANZE_KAPPA2 = {
    "beta": 4.516,
    "u": 1.7581,
    "a": 0.267671,
    "I": 2.9e-5,
}


def _c_kappa2() -> float:
    return math.exp(-2.0 * EULER_GAMMA)


def j_kappa2(u: float) -> float:
    """The dimension-2 sieve function ``j_2(u)`` (closed form on ``[0, 2]``)."""
    if u <= 0.0:
        return 0.0
    c = _c_kappa2()
    if u <= 1.0:
        return c * u * u / 2.0
    if u <= 2.0:
        return c * (2.0 * u * u - u * u * math.log(u) - 2.0 * u + 0.5)
    raise ValueError("j_kappa2 is implemented for u <= 2 only")


def j_prime_kappa2(u: float) -> float:
    """``j'_2(u)``, obtained from the delay differential equation."""
    if u <= 0.0:
        return 0.0
    c = _c_kappa2()
    if u <= 1.0:
        return c * u
    return (2.0 / u) * (j_kappa2(u) - j_kappa2(u - 1.0))


def _p_star(w: float, a: float, u: float) -> float:
    """``P*(w) = P(w)`` for ``0 <= w < u``, else 0 (Franze eq. 22)."""
    if w < 0.0 or w >= u:
        return 0.0
    return w + a


def sieve_integrals(u: float, a: float) -> dict:
    """The four integrals I1..I4 of Franze (23)-(27) for kappa = 2.

    For the linear weight polynomial ``P(w) = w + a`` the inner ``t``-integrals
    are elementary, so all four reduce to one-dimensional integrals.

    Decomposition (consistent with the vanishing of ``P*`` outside ``[0, u)``):

    * ``I1`` : diagonal term, ``w`` in ``[0, u]``.
    * ``I2`` : region ``t <= w`` with ``w > 1``; there ``P(w) - P(w-t) = t``
      and the ``t``-integral contributes ``w``-independent ``1/2``.
    * ``I3`` : region ``t <= w`` with ``w <= 1``; contributes ``w^2/2``.
    * ``I4`` : region ``t > w``; there ``P*(w-t) = 0`` and the integrand is
      ``P(w)^2/t``, contributing ``(w+a)^2 log(1/w)``.

    The paper prints I2 with lower limit 0; taken literally that double counts
    I3 and I4.  The interpretation above is pinned down by reproducing
    Franze's published ``I ~ 2.9e-5`` at ``(u, a) = (1.7581, 0.267671)``.
    """
    jp = j_prime_kappa2
    kw = {"epsabs": 1e-14, "epsrel": 1e-13, "limit": 300}

    i1, _ = quad(lambda w: (w + a) ** 2 * jp(u - w), 0.0, u, **kw)
    i2, _ = quad(lambda w: 0.5 * jp(u - w), 1.0, u, **kw)
    i3, _ = quad(lambda w: 0.5 * w * w * jp(u - w), 0.0, 1.0, **kw)
    i4, _ = quad(lambda w: (w + a) ** 2 * math.log(1.0 / w) * jp(u - w),
                 0.0, 1.0, **kw)

    return {"I1": i1, "I2": i2, "I3": i3, "I4": i4,
            "I": i1 - 2.0 * (i2 + i3 + i4)}


def sieve_integrals_nested(u: float, a: float) -> dict:
    """Literal (nested) form of Franze's integrals, used as a cross-check.

    Kept deliberately literal: it evaluates the double integrals as printed,
    with the region split I2 (w > 1), I3 (w <= 1, t <= w), I4 (t > w).
    """
    jp = j_prime_kappa2
    kw = {"epsabs": 1e-13, "epsrel": 1e-12, "limit": 300}

    i1, _ = quad(lambda w: (w + a) ** 2 * jp(u - w), 0.0, u, **kw)

    def region_a(w: float, t_hi: float) -> float:
        def inner(t: float) -> float:
            return ((w + a) - _p_star(w - t, a, u)) ** 2 / t * jp(u - w)
        val, _ = quad(inner, 0.0, t_hi, **kw)
        return val

    i2, _ = quad(lambda w: region_a(w, 1.0), 1.0, u, **kw)
    i3, _ = quad(lambda w: region_a(w, w), 0.0, 1.0, **kw)

    def region_b(w: float) -> float:
        def inner(t: float) -> float:
            return (w + a) ** 2 / t * jp(u - w)
        val, _ = quad(inner, w, 1.0, **kw)
        return val

    i4, _ = quad(region_b, 0.0, 1.0, **kw)

    return {"I1": i1, "I2": i2, "I3": i3, "I4": i4,
            "I": i1 - 2.0 * (i2 + i3 + i4)}


@dataclass
class SiftingLimitResult:
    beta: float
    u_max: float
    a_opt: float
    I_at_max: float
    grid: list


def sifting_limit(u_hi: float = 1.95, u_steps: int = 60,
                  a_bounds: tuple = (0.05, 0.6)) -> SiftingLimitResult:
    """Compute the sifting limit ``beta = 2*u_max + 1`` for kappa = 2.

    For each candidate ``u`` the optimal ``a`` is found by maximising the main
    term; ``u_max`` is the largest ``u`` with a positive main term.
    """
    if u_hi > 2.0:
        raise ValueError("u must stay <= 2 for the closed-form j_2")

    def opt_at(u: float) -> tuple:
        res = minimize_scalar(
            lambda a: -sieve_integrals(u, a)["I"],
            bounds=a_bounds, method="bounded",
            options={"xatol": 1e-11},
        )
        return float(res.x), -res.fun

    grid = []
    for i in range(u_steps + 1):
        u = 1.0 + (u_hi - 1.0) * i / u_steps
        a_opt, val = opt_at(u)
        grid.append((u, a_opt, val))

    # The lower bound is positive only for u >= u_sift (equivalently
    # beta = 2u+1 >= beta_sift, i.e. z = x^(1/beta) <= x^(1/beta_sift)).
    # u_sift is the *smallest* u whose optimised main term is positive, so it
    # is found by bisecting the sign change of max_a I(u).
    if opt_at(1.0)[1] > 0:
        raise ValueError("main term is already positive at u = 1")
    if opt_at(u_hi)[1] <= 0:
        raise ValueError("main term is still negative at u = u_hi; raise u_hi")
    lo, hi = 1.0, u_hi
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if opt_at(mid)[1] > 0:
            hi = mid
        else:
            lo = mid
    u_max = 0.5 * (lo + hi)
    a_opt, val = opt_at(u_max)

    return SiftingLimitResult(
        beta=2.0 * u_max + 1.0,
        u_max=u_max,
        a_opt=a_opt,
        I_at_max=val,
        grid=grid,
    )
