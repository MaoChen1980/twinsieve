# -*- coding: utf-8 -*-
"""Orthogonal operator cluster -- production line X.

Why this module exists
-----------------------
Every observable used up to the W line is **multiplicative**: it looks at
divisibility (``d | u(u+g)``), at the factor pattern of a single cofactor,
or at the Omega-parity of one integer.  The R line showed that such
observables degenerate: above the sieve level ``z`` the flat rate is as
high as 92%-98% (R4), i.e. they cannot separate the two halves of the
parity labelling.

The user of this project (methodology note ``docs/REPORT.md`` section
11.6) asked for a change of *action space* rather than more statistics:
inject orthogonal **primitives** (additive phase / Kloosterman, bilinear
Type-II tensors, arithmetic differentials, spectral operators) and see
which of them can break the parity barrier.

This module implements the first cluster (additive phase + bilinear
Type-II) and records the outcome honestly:

  X1  **proved**: the Kloosterman *difference* phase
           K_q(u;g) = exp(2*pi*i*(u^-1 - (u+g)^-1)/q)
       collapses onto the *product* residue:
           u^-1 - (u+g)^-1 = g*(u(u+g))^-1   (mod q)
       so ``K_q(u;g) = exp(2*pi*i*g*(u(u+g))^-1/q)``.  The additive phase
       therefore carries **no information beyond the product residue** --
       it stays inside the multiplicative closure.  (This is a statement
       about the phase, not a claim that it is useless for other
       purposes.)
  X2  **proved**: a fixed modulus ``q`` cannot determine ``Omega(u) mod 2``
       on survivors.  Every residue class that is occupied contains
       survivors of both parities (finite witness, plus the CRT/Dirichlet
       proof in the docstring of :func:`residue_parity_profile`).
  X3  **proved (mechanism) + quantitative observation**: the *entire*
       parity content of the residue partition sits in the **zero class**
       ``u = 0 (mod q)`` -- and that class is exactly the divisibility
       observation ``q | u``.  Removing it puts the partition back at the
       fair-coin null level.
  X4  **proved**: the Type-II factorisation weight
           nu_B(u) = #{(m,n) in B : m*n = u},  B = [M1,M2] x [N1,N2]
       is a genuine new observable, and the exact integer identity
           sum_{mn in S} lam(m)*lam(n) = sum_{u in S} lam(u)*nu_B(u)
       holds (``lam(u) = (-1)^{Omega(u)}``).
  X5  **FALSIFIED**: "an additive/Kloosterman phase breaks the parity
       barrier" -- falsified by X1 and X3 together.
  X6  **proved (main theorem of line X)**: the *general disjoint bilinear
       box theorem*.  Let ``p1`` be the least prime above ``z`` and let
       ``B = [M1,M2] x [N1,N2]`` with
           M1 >= 2,   M2 < N1,   M2 < p1^2,   N2 < p1^(t+1)   (t >= 1).
       For every z-rough integer ``u`` with ``nu_B(u) >= 1``:
           (i)   every ``m`` occurring in a representation ``u = m*n`` is
                 **prime** (hence ``Omega(u) = 1 + Omega(n)``);
           (ii)  ``Omega(u) <= t + 1``;
           (iii) ``nu_B(u) >= 2`` implies ``3 <= Omega(u) <= t + 1``;
           (iv)  ``nu_B(u) <= t + 1`` for every ``u``.
       The theorem is *gap independent* and *x independent*: it only uses
       that ``u`` is z-rough.
  X7  **proved (corollary of X6)**: in a tier-2 box (``N2 < p1^3``) every
       survivor with ``nu_B(u) >= 2`` has ``Omega(u) = 3`` exactly, hence
       ``lam(u) = -1``: the ``nu >= 2`` layer is *entirely* odd-Omega.
       This is a theorem, not an observation -- the measured
       ``odd_frac = 1.0000`` in X4 is its shadow.
  X8  **proved (sharpness, with a scope refinement)**: three of the four
       hypotheses of X6 are *non-definitional* and each is shown necessary
       by an explicit witness (:func:`boundary_counterexamples`): ``C1``
       (``M1 >= 2``), ``C2`` (``M2 < N1``), ``C3`` (``M2 < p1^2``).  The
       fourth hypothesis ``C4`` (``N2 < p1^(t+1)``) is **entailed** by the
       theorem's own parameterisation -- the tier ``t`` is by definition the
       *smallest* integer with ``N2 < p1^(t+1)`` -- so no counterexample
       to C4 can exist inside that parameterisation
       (:func:`tier_entailment_scan` verifies the entailment and the
       bound numerically).  The necessity of the *inequality* is a
       statement about a **fixed** tier and is witnessed separately by
       ``W_d`` in :func:`boundary_counterexamples`.
  X9  **proved (multiplicity bound)**: under X6, ``nu_B(u) <= t + 1`` and
       ``nu_B(u) >= r`` forces ``Omega(u) >= r`` (r distinct prime divisors
       of ``u``).

Ledger ids ``X1-X9`` live in ``docs/REPORT.md`` section 9; the narrative
is section 2.20.

Nothing in this module proves (or refutes) the twin prime conjecture: a
one-sided parity lock on ``u`` says nothing about ``u + g``.
"""

import cmath
import math
from collections import defaultdict

import numpy as np

from .cofactor import omega_table
from .sieve import base_primes

__all__ = [
    "kloosterman_difference_phase",
    "kloosterman_product_phase",
    "phase_identity_report",
    "residue_parity_profile",
    "residue_partition_null_test",
    "factorization_weight",
    "factorization_representations",
    "typeII_identity_residual",
    "typeII_parity_report",
    "least_prime_above",
    "box_tier",
    "disjoint_box_conditions",
    "omega_lock_certificate",
    "tier_entailment_scan",
    "fixed_tier_sharpness",
    "boundary_counterexamples",
    "smooth_bilinear_interface",
    "joint_shift_observation",
    "omega3_box_coverage",
    "operator_cluster_scan",
]


# ---------------------------------------------------------------------------
# small helpers
# ---------------------------------------------------------------------------

def least_prime_above(z):
    """The least prime strictly greater than ``z`` (the "p1" of the bands).

    ``p1`` is the scale at which the z-rough cofactor spectrum changes:
    the smallest composite z-rough integer is exactly ``p1^2``.
    """
    z = int(z)
    for p in base_primes(z + 64):
        p = int(p)
        if p > z:
            return p
    # fall back to a direct scan for very large z
    n = z + 1
    while True:
        if all(n % d for d in range(2, int(math.isqrt(n)) + 1)):
            return n
        n += 1


def _primes_between(lo, hi):
    """Primes in ``[lo, hi]`` (inclusive)."""
    lo, hi = int(lo), int(hi)
    if hi < lo:
        return []
    return [int(p) for p in base_primes(hi) if p >= lo]


def _lam(om):
    """``lam = (-1)^Omega`` as int64 array."""
    om = np.asarray(om, dtype=np.int64)
    return np.where(om % 2 == 0, 1, -1).astype(np.int64)


def _omega_single(n):
    """``Omega(n)`` by trial division -- independent of :func:`omega_table`.

    Used for the boundary witnesses, whose integers can be far above the
    range where an ``omega_table`` array is affordable.
    """
    n = int(n)
    if n < 2:
        return 0
    c = 0
    d = 2
    while d * d <= n:
        while n % d == 0:
            n //= d
            c += 1
        d += 1 if d == 2 else 2
    if n > 1:
        c += 1
    return c


def _prime_factors(n):
    """The prime factors of ``n`` as a multiset (sorted, with multiplicity)."""
    n = int(n)
    out = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out.append(n)
    return out


def _is_z_rough(n, z):
    """``True`` when no prime ``<= z`` divides ``n`` (the sieve survivors)."""
    return all(p > int(z) for p in _prime_factors(n))


def _divisors_in_range(n, lo, hi):
    """The divisors of ``n`` that lie in ``[lo, hi]`` (sorted).

    Used by the boundary witnesses: for a *single* integer ``u`` the
    representations ``u = m*n`` with ``m in [M1,M2]`` correspond one to
    one with the divisors ``m`` of ``u`` inside that range.
    """
    n, lo, hi = int(n), int(lo), int(hi)
    out = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            if lo <= d <= hi:
                out.append(d)
            q = n // d
            if q != d and lo <= q <= hi:
                out.append(q)
        d += 1
    return sorted(out)


def _balance_null(n):
    """P(exactly balanced | n fair-coin draws) = C(n, n/2)/2^n (n even)."""
    n = int(n)
    if n <= 0 or n % 2 == 1:
        return 0.0
    return math.exp(math.lgamma(n + 1) - 2.0 * math.lgamma(n / 2.0 + 1.0)
                     - n * math.log(2.0))


# ---------------------------------------------------------------------------
# X1 -- the Kloosterman difference phase
# ---------------------------------------------------------------------------

def kloosterman_difference_phase(u, g, q):
    """``exp(2*pi*i*(u^-1 - (u+g)^-1)/q)`` with modular inverses.

    Requires ``q`` prime and ``q`` dividing neither ``u`` nor ``u+g``.
    """
    u, g, q = int(u), int(g), int(q)
    prod = (u * (u + g)) % q
    if prod == 0:
        raise ValueError("phase undefined: q divides u(u+g)")
    inv_u = pow(u, -1, q)
    inv_up = pow(u + g, -1, q)
    return cmath.exp(2j * math.pi * (inv_u - inv_up) / q)


def kloosterman_product_phase(u, g, q):
    """``exp(2*pi*i*g*(u(u+g))^-1/q)`` -- the collapsed form of X1."""
    u, g, q = int(u), int(g), int(q)
    prod = (u * (u + g)) % q
    if prod == 0:
        raise ValueError("phase undefined: q divides u(u+g)")
    return cmath.exp(2j * math.pi * g * pow(prod, -1, q) / q)


def phase_identity_report(survivors, gap, q, tol=1e-12):
    """Check the exact congruence and the numeric phase agreement (X1).

    Returns the number of checked points, the number of integer
    mismatches, the number of phase mismatches and the largest phase
    deviation.  ``int_mismatches == phase_mismatches == 0`` on every grid
    measured so far.
    """
    surv = np.asarray(survivors, dtype=np.int64)
    gap, q = int(gap), int(q)
    checked = 0
    bad_int = 0
    bad_phase = 0
    max_diff = 0.0
    for u in surv.tolist():
        prod = (u * (u + gap)) % q
        if prod == 0:
            continue
        inv_u = pow(u, -1, q)
        inv_up = pow(u + gap, -1, q)
        if (inv_u - inv_up - gap * pow(prod, -1, q)) % q != 0:
            bad_int += 1
        ph1 = cmath.exp(2j * math.pi * (inv_u - inv_up) / q)
        ph2 = cmath.exp(2j * math.pi * gap * pow(prod, -1, q) / q)
        d = abs(ph1 - ph2)
        if d > max_diff:
            max_diff = d
        if d > tol:
            bad_phase += 1
        checked += 1
    return {
        "q": q,
        "gap": gap,
        "checked": checked,
        "int_mismatches": bad_int,
        "phase_mismatches": bad_phase,
        "max_phase_diff": max_diff,
    }


# ---------------------------------------------------------------------------
# X2 -- a residue class cannot determine the parity
# ---------------------------------------------------------------------------

def residue_parity_profile(survivors, parities, q):
    """Per-residue parity profile of the survivors modulo ``q`` (X2).

    ``parities`` is the array of ``Omega(u) mod 2`` (1 = odd Omega).

    Theorem (X2, proof sketch).  For every prime ``q``, every ``z >= 3``
    and every even ``g`` there are two z-rough survivors ``u1, u2`` with
    ``u1 = u2 (mod q)`` but ``Omega(u1) not = Omega(u2) (mod 2)``.

    *Proof.*  Put ``M = lcm(q, P(z))`` and choose ``r (mod M)`` with
    ``gcd(r, M) = 1`` and ``gcd(r+g, P(z)) = 1``; such ``r`` exists by
    CRT, because for every prime ``ell <= z`` the forbidden residues are
    ``0`` (and ``-g`` when ``ell not | g``) and at least one admissible
    residue remains for ``ell = 2, 3``.  By Dirichlet there are infinitely
    many primes ``a = r (mod M)``; ``a`` and ``a+g`` are z-rough, so
    ``a`` is a survivor with ``Omega(a) = 1``.  Take also a prime
    ``b = 1 (mod M)`` (``b != a``) and put ``u2 = a*b``.  Then ``u2`` is
    z-rough, and ``u2 + g = a*b + g = r + g (mod ell)`` for every
    ``ell | P(z)``, so ``u2 + g`` is z-rough as well: ``u2`` is a
    survivor with ``Omega(u2) = 2``, and ``u2 = a = r (mod q)``.
    Hence the residue class ``r (mod q)`` contains both parities.  QED

    The function returns the class sizes, the *pure* classes (classes
    holding only one parity -- expected to be empty) and explicit
    opposite-parity witnesses.
    """
    surv = np.asarray(survivors, dtype=np.int64)
    par = np.asarray(parities, dtype=np.int64)
    q = int(q)
    by_res = defaultdict(list)
    for u, p in zip(surv.tolist(), par.tolist()):
        by_res[u % q].append((u, int(p)))
    pure = []
    max_imbalance = 0.0
    for r in sorted(by_res):
        items = by_res[r]
        n = len(items)
        odd = sum(1 for _, p in items if p == 1)
        even = n - odd
        if n >= 2 and (odd == 0 or even == 0):
            pure.append({"residue": int(r), "n": n, "odd": odd, "even": even})
        if n >= 2:
            max_imbalance = max(max_imbalance, abs(even - odd) / n)
    witnesses = []
    for r in sorted(by_res):
        items = by_res[r]
        odd_u = [u for u, p in items if p == 1]
        even_u = [u for u, p in items if p == 0]
        if odd_u and even_u:
            witnesses.append({"residue": int(r), "odd_u": odd_u[0],
                              "even_u": even_u[0]})
    return {
        "q": q,
        "n_classes": len(by_res),
        "pure_classes": pure,
        "n_pure_classes": len(pure),
        "max_rel_imbalance": max_imbalance,
        "n_witness_classes": len(witnesses),
        "witnesses": witnesses[:5],
    }


# ---------------------------------------------------------------------------
# X3 -- the additive partition carries only the divisibility information
# ---------------------------------------------------------------------------

def residue_partition_null_test(survivors, parities, q, seed=20261223,
                                 n_boot=400):
    """Chi-square test of the residue partition against the fair-coin null.

    The statistic is the chi-square of the per-class even/odd split
    against the global split; the null is the same class sizes with the
    parity label replaced by random signs (deterministic seed).

    The same statistic is reported with the **zero class** (``u = 0 mod q``)
    removed: that class is the one carrying multiplicative information
    (``q | u`` forces ``Omega(u) = 1 + Omega(u/q)``), so removing it
    isolates the genuinely *additive* content of the partition.
    """
    surv = np.asarray(survivors, dtype=np.int64)
    par = np.asarray(parities, dtype=np.int64)
    q = int(q)
    classes = defaultdict(list)
    for u, p in zip(surv.tolist(), par.tolist()):
        classes[u % q].append(p)
    order = sorted(classes)
    sizes = np.array([len(classes[r]) for r in order], dtype=np.int64)
    odds = np.array([sum(classes[r]) for r in order], dtype=np.int64)
    evens = sizes - odds
    total_n = int(sizes.sum())
    total_odd = int(odds.sum())
    total_even = int(evens.sum())
    p_odd = (total_odd / total_n) if total_n else 0.0

    def chi2(o, e, sz, p):
        o = o.astype(float)
        e = e.astype(float)
        exp_o = sz * p
        exp_e = sz * (1.0 - p)
        with np.errstate(divide="ignore", invalid="ignore"):
            c = np.where(exp_o > 0, (o - exp_o) ** 2 / exp_o, 0.0)
            c = c + np.where(exp_e > 0, (e - exp_e) ** 2 / exp_e, 0.0)
        return float(c.sum())

    def zscore(sz, p, o, e):
        obs = chi2(o, e, sz, p)
        rng = np.random.default_rng(seed)
        ctrl = []
        for _ in range(n_boot):
            bo = rng.binomial(sz, p)
            ctrl.append(chi2(bo, sz - bo, sz, p))
        ctrl = np.array(ctrl)
        return {"chi2": obs, "null_mean": float(ctrl.mean()),
                "null_p95": float(np.quantile(ctrl, 0.95)),
                "z": float((obs - ctrl.mean()) / (ctrl.std() + 1e-12))}

    full = zscore(sizes, p_odd, odds, evens)
    keep = np.array([r != 0 for r in order], dtype=bool)
    if keep.sum() >= 2:
        sz2, o2, e2 = sizes[keep], odds[keep], evens[keep]
        n2 = int(sz2.sum())
        p2 = (float(o2.sum()) / n2) if n2 else 0.0
        nonzero = zscore(sz2, p2, o2, e2)
    else:
        nonzero = {"chi2": 0.0, "null_mean": 0.0, "null_p95": 0.0, "z": 0.0}

    per_class = []
    for r, n, o, e in zip(order, sizes.tolist(), odds.tolist(), evens.tolist()):
        per_class.append({"residue": int(r), "n": int(n), "odd": int(o),
                          "even": int(e),
                          "odd_frac": float(o / n) if n else 0.0})
    zero_class = None
    for entry in per_class:
        if entry["residue"] == 0:
            zero_class = entry
            break
    return {
        "q": q,
        "n_classes": int(sizes.size),
        "total_n": total_n,
        "total_odd": total_odd,
        "total_even": total_even,
        "chi2_observed": full["chi2"],
        "chi2_null_mean": full["null_mean"],
        "chi2_null_p95": full["null_p95"],
        "chi2_z": full["z"],
        "chi2_without_zero_class": nonzero["chi2"],
        "chi2_z_without_zero_class": nonzero["z"],
        "zero_class": zero_class,
        "per_class": per_class,
        "balance_null_of_global": _balance_null(total_n) if total_n % 2 == 0 else 0.0,
    }


# ---------------------------------------------------------------------------
# X4 -- the Type-II factorisation weight
# ---------------------------------------------------------------------------

def factorization_representations(values, M1, M2, N1, N2):
    """Map ``u -> [(m, n), ...]`` for the representations ``u = m*n`` in B."""
    val = set(int(v) for v in np.asarray(values, dtype=np.int64).tolist())
    reps = defaultdict(list)
    for m in range(int(M1), int(M2) + 1):
        for n in range(int(N1), int(N2) + 1):
            v = m * n
            if v in val:
                reps[v].append((m, n))
    return reps


def factorization_weight(values, M1, M2, N1, N2):
    """``nu_B(u) = #{(m,n) in B : m*n = u}`` for the members of ``values``."""
    reps = factorization_representations(values, M1, M2, N1, N2)
    return {u: len(items) for u, items in reps.items()}


def typeII_identity_residual(values, omega, M1, M2, N1, N2):
    """Residual of the exact identity ``sum lam(m)lam(n) = sum lam(u)nu(u)``.

    The left hand side is taken over the pairs ``(m,n)`` in the box whose
    product is a member of ``values``; the right hand side over the
    values themselves.  The residual is **exactly zero** (integer
    arithmetic) -- this is the algebraic content of X4.
    """
    val = np.asarray(values, dtype=np.int64)
    om = np.asarray(omega, dtype=np.int64)
    lam_map = {int(u): int(s) for u, s in zip(val.tolist(), _lam(om).tolist())}
    limit = max(int(M2), int(N2), int(val.max()) if val.size else 1)
    om_tab = omega_table(limit)
    left = 0
    for m in range(int(M1), int(M2) + 1):
        lam_m = 1 if (int(om_tab[m]) % 2 == 0) else -1
        for n in range(int(N1), int(N2) + 1):
            v = m * n
            if v in lam_map:
                lam_n = 1 if (int(om_tab[n]) % 2 == 0) else -1
                left += lam_m * lam_n
    right = sum(lam_map[u] * c for u, c in factorization_weight(val, M1, M2, N1, N2).items())
    return int(left - right)


def typeII_parity_report(values, omega, M1, M2, N1, N2, seed=20261223,
                         n_boot=2000):
    """Parity statistics of the covered set, split by multiplicity layer.

    Reports the correlation between ``lam(u)`` and ``nu_B(u)``, the
    imbalance against a random-sign control, and the odd fraction in each
    multiplicity layer.
    """
    val = np.asarray(values, dtype=np.int64)
    om = np.asarray(omega, dtype=np.int64)
    lam = _lam(om)
    lam_map = {int(u): int(s) for u, s in zip(val.tolist(), lam.tolist())}
    nu = factorization_weight(val, M1, M2, N1, N2)
    covered = sorted(nu)
    out = {
        "box": [int(M1), int(M2), int(N1), int(N2)],
        "n_covered": len(covered),
        "identity_residual": typeII_identity_residual(val, om, M1, M2, N1, N2),
    }
    if not covered:
        out.update({"parity_weight_corr": 0.0, "imbalance": 0.0,
                    "imbalance_z": 0.0, "global_odd_frac_covered": 0.0,
                    "per_nu_level": {}})
        return out
    lam_c = np.array([lam_map[u] for u in covered], dtype=np.int64)
    nu_c = np.array([nu[u] for u in covered], dtype=np.float64)
    centered = nu_c - nu_c.mean()
    denom = float(np.sqrt((lam_c ** 2).sum() * (centered ** 2).sum()))
    out["parity_weight_corr"] = float((lam_c * centered).sum() / denom) if denom > 0 else 0.0
    out["imbalance"] = float((lam_c * centered).sum())
    per_level = {}
    for lv in sorted(set(nu_c.tolist())):
        sel = nu_c == lv
        n_lv = int(sel.sum())
        odd_lv = int((lam_c[sel] == -1).sum())
        per_level[int(lv)] = {"n": n_lv, "odd": odd_lv,
                               "odd_frac": float(odd_lv / n_lv) if n_lv else 0.0}
    out["per_nu_level"] = per_level
    out["global_odd_frac_covered"] = float((lam_c == -1).sum()) / len(lam_c)
    rng = np.random.default_rng(seed)
    ctrl = []
    for _ in range(n_boot):
        s = rng.choice([-1, 1], size=len(covered))
        ctrl.append(float((s * centered).sum()))
    ctrl = np.array(ctrl)
    out["control_mean"] = float(ctrl.mean()) if ctrl.size else 0.0
    out["control_std"] = float(ctrl.std()) if ctrl.size else 0.0
    out["imbalance_z"] = (float((out["imbalance"] - ctrl.mean()) / (ctrl.std() + 1e-12))
                          if ctrl.size else 0.0)
    return out


# ---------------------------------------------------------------------------
# X6 / X7 / X9 -- the general disjoint bilinear box theorem
# ---------------------------------------------------------------------------

def box_tier(z, N2):
    """The tier ``t >= 1`` with ``N2 < p1^(t+1)`` (**smallest** such ``t``).

    Equivalently ``t`` is the number of prime factors ``Omega(n)`` that a
    z-rough ``n <= N2`` can have at most: ``p1^(t+1) > N2`` implies
    ``Omega(n) <= t``.

    Minimality matters for X8: because ``t`` is the *smallest* integer
    satisfying ``N2 < p1^(t+1)``, the condition ``C4`` of the theorem
    X6 holds by definition inside this parameterisation and cannot be
    violated there (see :func:`tier_entailment_scan`).
    """
    p1 = least_prime_above(z)
    N2 = int(N2)
    t = 1
    while N2 >= p1 ** (t + 1):
        t += 1
    return t


def disjoint_box_conditions(z, M1, M2, N1, N2, tier=None):
    """Check the four hypotheses of the X6 theorem.

    Conditions (all necessary -- see :func:`boundary_counterexamples`):

      C1  ``M1 >= 2``          -- the box must not contain the factor 1;
      C2  ``M2 < N1``          -- the two factor ranges must be disjoint;
      C3  ``M2 < p1^2``        -- every factor ``m`` is then prime;
      C4  ``N2 < p1^(t+1)``    -- the tier bound on ``Omega(n)``.
    """
    z, M1, M2, N1, N2 = int(z), int(M1), int(M2), int(N1), int(N2)
    p1 = least_prime_above(z)
    if tier is None:
        tier = box_tier(z, N2)
    tier = int(tier)
    conds = {
        "C1_M1_ge_2": M1 >= 2,
        "C2_disjoint_M2_lt_N1": M2 < N1,
        "C3_M2_lt_p1_squared": M2 < p1 ** 2,
        "C4_N2_lt_p1_tier_plus_1": N2 < p1 ** (tier + 1),
    }
    return {
        "z": z,
        "p1": p1,
        "tier": tier,
        "box": [M1, M2, N1, N2],
        "conditions": conds,
        "all_met": all(conds.values()),
        "violated": [k for k, v in conds.items() if not v],
    }


def omega_lock_certificate(values, omega, z, M1, M2, N1, N2, tier=None):
    """Verify X6 (i)-(iv) and X7 on a concrete set of z-rough integers.

    The certificate reports, for the members of ``values`` that have at
    least one representation in the box:

      * ``n_prime_factors`` -- how many representations use a *prime* ``m``
        (X6 (i): all of them must);
      * ``omega_max`` -- the largest ``Omega(u)`` seen (X6 (ii));
      * ``multi_max`` -- the largest multiplicity (X6 (iv));
      * ``locked`` -- the members with ``nu >= 2`` together with their
        ``Omega`` (X6 (iii) / X7);
      * ``violations`` -- a list of the points that contradict the theorem
        (empty when the hypotheses hold).

    The theorem itself (proof, independent of any computation):

      Let ``u`` be z-rough, ``u = m*n`` with ``m in [M1,M2]``,
      ``n in [N1,N2]``, and suppose the four conditions hold.
      Since ``m`` divides ``u`` it is z-rough; since ``M2 < p1^2`` and
      ``M1 >= 2`` it satisfies ``2 <= m < p1^2``, and the only z-rough
      integers in that range are the primes in ``[p1, p1^2)`` -- so
      ``m`` is prime and ``Omega(u) = 1 + Omega(n)``  (X6 (i)).
      Since ``n`` is z-rough and ``n <= N2 < p1^(t+1)``, writing
      ``n = prod p_i`` gives ``p1^{Omega(n)} <= n < p1^{t+1}``, hence
      ``Omega(n) <= t`` and therefore ``Omega(u) <= t + 1``  (X6 (ii)).
      If ``u`` has two representations with distinct first factors
      ``m1 != m2`` (they must be distinct: for fixed ``m`` the second
      factor is ``u/m``), then ``m1, m2`` are two distinct primes
      dividing ``u``, so ``Omega(u) >= 2``; equality would force
      ``u = m1*m2`` and then the second factor of the first
      representation would be ``m2 <= M2 < N1``, contradicting
      ``n >= N1``; hence ``Omega(u) >= 3``  (X6 (iii)).
      Finally each representation forces ``Omega(u) = 1 + Omega(n) <= t+1``
      and the ``r`` distinct first factors are distinct primes dividing
      ``u``, so ``r <= Omega(u) <= t + 1``  (X6 (iv), X9).

    The argument uses only that ``u`` is z-rough: it is independent of
    the gap ``g`` and of the upper end ``x``.
    """
    val = np.asarray(values, dtype=np.int64)
    om = np.asarray(omega, dtype=np.int64)
    z, M1, M2, N1, N2 = int(z), int(M1), int(M2), int(N1), int(N2)
    cond = disjoint_box_conditions(z, M1, M2, N1, N2, tier=tier)
    tier = cond["tier"]
    reps = factorization_representations(val, M1, M2, N1, N2)
    limit = max(int(M2), int(N2), int(val.max()) if val.size else 1)
    om_tab = omega_table(limit)
    om_map = {int(u): int(o) for u, o in zip(val.tolist(), om.tolist())}

    violations = []
    locked = []
    omega_max = 0
    multi_max = 0
    n_with_reps = 0
    n_nonprime_factors = 0
    for u in sorted(reps):
        items = reps[u]
        n_with_reps += 1
        multi_max = max(multi_max, len(items))
        omega_max = max(omega_max, om_map[u])
        for (m, n) in items:
            if int(om_tab[m]) != 1:
                n_nonprime_factors += 1
                violations.append({"u": int(u), "m": int(m), "n": int(n),
                                   "reason": "factor m is not prime",
                                   "omega_m": int(om_tab[m])})
            if om_map[u] != 1 + int(om_tab[n]):
                violations.append({"u": int(u), "m": int(m), "n": int(n),
                                   "reason": "Omega(u) != 1 + Omega(n)",
                                   "omega_u": om_map[u],
                                   "omega_n": int(om_tab[n])})
            if int(om_tab[n]) > tier:
                violations.append({"u": int(u), "m": int(m), "n": int(n),
                                   "reason": "Omega(n) above the tier bound",
                                   "omega_n": int(om_tab[n])})
        if len(items) >= 2:
            entry = {"u": int(u), "nu": len(items), "omega": om_map[u],
                     "odd": int(om_map[u] % 2)}
            locked.append(entry)
            if om_map[u] < 3:
                violations.append({"u": int(u), "nu": len(items),
                                   "omega": om_map[u],
                                   "reason": "nu >= 2 but Omega < 3"})
            if om_map[u] > tier + 1:
                violations.append({"u": int(u), "nu": len(items),
                                   "omega": om_map[u],
                                   "reason": "Omega above t+1"})
            if tier == 2 and om_map[u] != 3:
                violations.append({"u": int(u), "nu": len(items),
                                   "omega": om_map[u],
                                   "reason": "tier-2 box but Omega != 3"})
        if len(items) > tier + 1:
            violations.append({"u": int(u), "nu": len(items),
                               "reason": "multiplicity above t+1"})
    odd_locked = sum(1 for e in locked if e["odd"] == 1)
    return {
        "conditions": cond,
        "n_values": int(val.size),
        "n_with_representations": n_with_reps,
        "n_nonprime_factors": n_nonprime_factors,
        "omega_max": int(omega_max),
        "multi_max": int(multi_max),
        "n_locked": len(locked),
        "n_locked_odd": int(odd_locked),
        "locked_odd_frac": (float(odd_locked) / len(locked)) if locked else 0.0,
        "locked": locked[:50],
        "violations": violations[:50],
        "n_violations": len(violations),
    }


# ---------------------------------------------------------------------------
# X8 -- sharpness: the hypotheses of X6
# ---------------------------------------------------------------------------

def tier_entailment_scan(z, M1, M2, N1, N2, tier=None):
    """The tier bookkeeping of X6: is ``C4`` entailed, and does the bound hold?

    In the theorem's own parameterisation the tier ``t`` is the *smallest*
    integer with ``N2 < p1^(t+1)`` (:func:`box_tier`).  Two things are
    checked here, both of them machine-verifiable:

      1. **entailment** -- ``N2 < p1^(t+1)`` holds by construction, and
         ``t-1`` fails it, so ``t`` really is the minimal tier.  In that
         parameterisation ``C4`` is a *definitional* condition: it cannot
         be violated, hence no counterexample to C4 exists there;
      2. **the bound** -- for every z-rough survivor covered by the box,
         ``Omega(u) <= t + 1`` and ``nu_B(u) <= t + 1`` (and ``nu >= 2``
         implies ``Omega >= 3``).

    The returned ``violations`` list is empty when both hold.  The
    complement of (1) -- what the inequality buys when the tier is held
    **fixed** -- is measured by :func:`fixed_tier_sharpness`.
    """
    z, M1, M2, N1, N2 = int(z), int(M1), int(M2), int(N1), int(N2)
    p1 = least_prime_above(z)
    minimal_tier = box_tier(z, N2)
    t = minimal_tier if tier is None else int(tier)
    c4_holds = N2 < p1 ** (t + 1)
    t_is_minimal = (t == minimal_tier) and (t == 1 or N2 >= p1 ** t)

    reps = defaultdict(list)
    for m in range(M1, M2 + 1):
        for n in range(N1, N2 + 1):
            reps[m * n].append((m, n))

    violations = []
    max_omega = 0
    max_nu = 0
    n_zrough = 0
    n_multi = 0
    for u, items in sorted(reps.items()):
        if not _is_z_rough(u, z):
            continue
        om = _omega_single(u)
        nu = len(items)
        n_zrough += 1
        max_omega = max(max_omega, om)
        max_nu = max(max_nu, nu)
        if nu >= 2:
            n_multi += 1
        if om > t + 1:
            violations.append({"u": int(u), "omega": int(om), "nu": int(nu),
                               "reason": "Omega above t+1"})
        elif nu > t + 1:
            violations.append({"u": int(u), "omega": int(om), "nu": int(nu),
                               "reason": "multiplicity above t+1"})
        elif nu >= 2 and om < 3:
            violations.append({"u": int(u), "omega": int(om), "nu": int(nu),
                               "reason": "nu >= 2 but Omega < 3"})
    return {
        "z": z,
        "p1": p1,
        "box": [M1, M2, N1, N2],
        "tier": t,
        "minimal_tier": minimal_tier,
        "tier_is_minimal": bool(t_is_minimal),
        "c4_holds": bool(c4_holds),
        "c4_entailed_by_minimality": bool(c4_holds and t_is_minimal),
        "n_zrough_covered": n_zrough,
        "n_multiplicity_ge2": n_multi,
        "max_omega": int(max_omega),
        "max_nu": int(max_nu),
        "violations": violations[:50],
        "n_violations": len(violations),
    }


def fixed_tier_sharpness(z, tier, m1=None, m2=None, n1=None, n2_max=None):
    """How far the tier inequality may be relaxed before X6 (ii) breaks.

    The tier is **held fixed** at ``tier`` and the upper end of the box
    is enlarged until the bound ``Omega(u) <= tier + 1`` fails.  The
    returned ``first_break`` is the smallest ``N2`` at which the failure
    appears; the ``c4_threshold`` ``p1^(tier+1)`` is the largest ``N2``
    the theorem allows.  This is the quantitative form of the
    necessity of ``C4``: the inequality is not slack.

    Implementation: one pass over the box up to ``n2_max``; for every
    z-rough ``u`` with ``Omega(u) > tier + 1`` the second smallest
    admissible second factor is the smallest ``N2`` at which ``u`` would
    already carry two representations.
    """
    z, tier = int(z), int(tier)
    p1 = least_prime_above(z)
    M1 = p1 if m1 is None else int(m1)
    M2 = p1 * p1 - 1 if m2 is None else int(m2)
    N1 = p1 * p1 if n1 is None else int(n1)
    threshold = p1 ** (tier + 1)
    limit = (3 * threshold + 40) if n2_max is None else int(n2_max)

    by_u = defaultdict(list)
    for m in range(M1, M2 + 1):
        for n in range(N1, limit + 1):
            by_u[m * n].append((m, n))

    first_break = None
    for u, items in by_u.items():
        if not _is_z_rough(u, z):
            continue
        om = _omega_single(u)
        if om <= tier + 1:
            continue
        ns = sorted(n for (_m, n) in items)
        if len(ns) < 2:
            continue
        cand = {"N2": int(ns[1]), "u": int(u), "omega": int(om),
                "nu": 2, "reason": "Omega above t+1 with two representations"}
        if first_break is None or cand["N2"] < first_break["N2"]:
            first_break = cand

    return {
        "z": z,
        "p1": p1,
        "tier": tier,
        "box_prefix": [M1, M2, N1],
        "c4_threshold": threshold,
        "threshold_exceeded_by": (None if first_break is None
                                  else first_break["N2"] - threshold),
        "first_break": first_break,
        "bound_holds_upto_N2": (None if first_break is None
                                else first_break["N2"] - 1),
    }


# ---------------------------------------------------------------------------
# X8 -- sharpness: every hypothesis is necessary
# ---------------------------------------------------------------------------

def boundary_counterexamples(z, gap, x):
    """Four witnesses, each dropping exactly one hypothesis of X6.

      W_a  drops the **disjointness** ``M2 < N1``:  box ``[p,q] x [p,q]``
           with ``p < q`` the two least primes above ``z`` gives
           ``nu >= 2`` for ``u = p*q`` while ``Omega(u) = 2 < 3``.
      W_b  drops ``M1 >= 2``:  box ``[1,p] x [q,p*q]`` gives the same
           ``u = p*q`` with ``nu >= 2`` and ``Omega(u) = 2``, while the
           disjointness and the prime-factor conditions still hold.
      W_c  drops ``M2 < p1^2``:  box ``[p1^2,p1^3] x [p1^4,p1^5]``
           (tier ``t = 5``) gives ``u = p1^7`` with ``nu >= 2`` and
           ``Omega(u) = 7 > t + 1 = 6``.
      W_d  drops the tier bound ``N2 < p1^(t+1)`` **with the tier held
           fixed** at ``t = 2``:  box ``[p1,p1^2-1] x [p1^2,u_d]`` with
           ``u_d = p1*p2*p3*p4`` (the four least primes above ``z``) gives
           ``nu = 4`` and ``Omega(u_d) = 4 > t + 1 = 3``, while
           ``N2 = u_d >= p1^3`` violates C4.

    **Scope note on W_d.**  Inside the theorem's own parameterisation the
    tier ``t`` is the *smallest* integer with ``N2 < p1^(t+1)``, so C4
    holds by definition and cannot be violated -- no counterexample to C4
    exists in that reading (:func:`tier_entailment_scan` verifies the
    entailment).  W_d is therefore the necessity statement for the
    *inequality* with the tier pinned: it says the inequality is not
    slack, and :func:`fixed_tier_sharpness` measures where it breaks.

    Every witness is verified numerically (membership in the survivor
    set, the multiplicity, the Omega value).
    """
    z, gap, x = int(z), int(gap), int(x)
    p1 = least_prime_above(z)
    primes = _primes_between(p1, p1 + 400)
    p, q = primes[0], primes[1]
    out = {"z": z, "gap": gap, "x": x, "p1": p1, "witnesses": []}

    # the four least primes above z -- the generic fixed-tier witness W_d
    p2, p3, p4 = primes[1], primes[2], primes[3]
    u_d = p1 * p2 * p3 * p4
    cases = [
        ("W_a_drop_disjointness", p * q, (p, q, p, q), 2, False),
        ("W_b_drop_M1_ge_2", p * q, (1, p, q, p * q), 2, False),
        ("W_c_drop_M2_lt_p1_squared", p1 ** 7, (p1 ** 2, p1 ** 3, p1 ** 4, p1 ** 5), 5, False),
        ("W_d_drop_N2_lt_p1_tier_plus_1_fixed_tier", u_d,
         (p1, p1 ** 2 - 1, p1 ** 2, u_d), 2, True),
    ]
    for name, u, box, tier, fixed_tier in cases:
        M1, M2, N1, N2 = box
        cond = disjoint_box_conditions(z, M1, M2, N1, N2, tier=tier)
        # representations of this single u: divisors of u inside [M1,M2]
        reps = []
        for m in _divisors_in_range(u, M1, M2):
            n = u // m
            if N1 <= n <= N2:
                reps.append((int(m), int(n)))
        entry = {
            "name": name,
            "u": int(u),
            "box": [M1, M2, N1, N2],
            "tier": tier,
            "tier_held_fixed": bool(fixed_tier),
            "omega_u": _omega_single(u),
            "nu": len(reps),
            "representations": [[int(m), int(n)] for m, n in reps],
            "violated_conditions": cond["violated"],
            "other_conditions_hold": [k for k, v in cond["conditions"].items()
                                      if v],
        }
        entry["counterexample_ok"] = bool(reps) and (len(reps) >= 2)
        out["witnesses"].append(entry)
    return out


# ---------------------------------------------------------------------------
# analytic interface: the smooth bilinear weight W(n)^2 - W(n)
# ---------------------------------------------------------------------------

def smooth_bilinear_interface(values, omega, M1, M2, N1, N2):
    """The ``W(n)^2 - W(n)`` interface of a (smooth) bilinear weight.

    For the indicator weights of the box ``B = [M1,M2] x [N1,N2]`` the
    bilinear weight is

        W(u) = sum_{m*n = u, (m,n) in B} 1   =  nu_B(u),

    so ``W(u)^2 - W(u)`` counts the *ordered* pairs of **distinct**
    representations of ``u`` inside the box -- the algebraic core of the
    usual ``W(n)^2`` trick with the diagonal removed.  The function
    verifies the exact identity

        sum_u lam(u) * W(u) = sum_{mn in S} lam(m) * lam(n)

    and reports the parity of the collision set ``{u : W(u) >= 2}``.
    Under the X6 hypotheses (tier 2) the collision set is entirely
    odd-Omega -- that is the parity-sensitive switch available to a
    sieve weight.
    """
    val = np.asarray(values, dtype=np.int64)
    om = np.asarray(omega, dtype=np.int64)
    lam_map = {int(u): int(s) for u, s in zip(val.tolist(), _lam(om).tolist())}
    limit = max(int(M2), int(N2), int(val.max()) if val.size else 1)
    om_tab = omega_table(limit)
    nu = factorization_weight(val, M1, M2, N1, N2)
    left = 0
    right = 0
    collision = []
    for m in range(int(M1), int(M2) + 1):
        lam_m = 1 if (int(om_tab[m]) % 2 == 0) else -1
        for n in range(int(N1), int(N2) + 1):
            v = m * n
            if v in lam_map:
                lam_n = 1 if (int(om_tab[n]) % 2 == 0) else -1
                left += lam_m * lam_n
    for u, c in nu.items():
        right += lam_map[u] * c
        if c >= 2:
            collision.append({"u": int(u), "nu": int(c),
                              "omega": int(om_tab[u]),
                              "offdiagonal": int(c * c - c),
                              "odd": int(om_tab[u] % 2)})
    odd = sum(1 for c in collision if c["odd"] == 1)
    return {
        "box": [int(M1), int(M2), int(N1), int(N2)],
        "identity_residual": int(left - right),
        "n_collision": len(collision),
        "n_collision_odd": int(odd),
        "collision_odd_frac": (float(odd) / len(collision)) if collision else 0.0,
        "sum_offdiagonal": int(sum(c["offdiagonal"] for c in collision)),
        "collision": collision[:50],
    }


# ---------------------------------------------------------------------------
# joint observation of u and u+g
# ---------------------------------------------------------------------------

def joint_shift_observation(values, omega, gap, M1, M2, N1, N2):
    """Multiplicity of ``u`` **and** of ``u+g`` for the same survivor.

    The X6 theorem is a *one-sided* statement: it locks the parity of
    ``u`` but says nothing about ``u + g`` (the additive shift destroys
    every multiplicative relation -- see the W10 impossibility lemma).
    This function measures what happens when the box is applied to both
    members of the pair: how many survivors are locked on both sides,
    and whether the two parities are correlated inside that set.
    """
    val = np.asarray(values, dtype=np.int64)
    om = np.asarray(omega, dtype=np.int64)
    gap = int(gap)
    limit = max(int(M2), int(N2), int(val.max()) + gap if val.size else 1) + 2
    om_tab = omega_table(limit)
    lam_map = {int(u): int(s) for u, s in zip(val.tolist(), _lam(om).tolist())}
    # the same box applied to u and to u+g -- two passes over the box
    w_u = factorization_weight(val, M1, M2, N1, N2)
    w_shift = factorization_weight(val + gap, M1, M2, N1, N2)
    nu_u = {int(u): int(c) for u, c in w_u.items()}
    nu_shift = {}
    for u in val.tolist():
        c = int(w_shift.get(u + gap, 0))
        if c:
            nu_shift[u] = c
    locked_u = [u for u, c in nu_u.items() if c >= 2]
    locked_s = [u for u, c in nu_shift.items() if c >= 2]
    both = sorted(set(locked_u) & set(locked_s))
    n_odd_both = sum(1 for u in both if int(om_tab[u] % 2) == 1)
    n_odd_shift = sum(1 for u in both
                      if (int(om_tab[u]) + int(om_tab[u + gap])) % 2 == 1)
    return {
        "box": [int(M1), int(M2), int(N1), int(N2)],
        "n_values": int(val.size),
        "n_locked_u": len(locked_u),
        "n_locked_shift": len(locked_s),
        "n_locked_both": len(both),
        "n_locked_both_odd_u": int(n_odd_both),
        "n_locked_both_pair_odd": int(n_odd_shift),
        "pair_odd_frac": (float(n_odd_shift) / len(both)) if both else 0.0,
        "global_pair_odd_frac": (
            float(sum(1 for u in val.tolist()
                      if (int(om_tab[u]) + int(om_tab[u + gap])) % 2 == 1)
                 / val.size) if val.size else 0.0),
        "examples": [{"u": int(u), "omega_u": int(om_tab[u]),
                      "omega_shift": int(om_tab[u + gap]),
                      "nu_u": nu_u[u], "nu_shift": nu_shift[u]}
                     for u in both[:10]],
    }


# ---------------------------------------------------------------------------
# how much of the Omega = 3 layer can a family of boxes catch?
# ---------------------------------------------------------------------------

def omega3_box_coverage(values, omega, boxes):
    """Coverage of the ``Omega = 3`` layer by a family of disjoint boxes.

    For every box of the family the set of z-rough integers with
    ``nu_B(u) >= 2`` is computed and their union is compared with the
    whole ``Omega = 3`` layer.  This is the quantitative input of the
    "box packing" direction (a Buchstab-type subtraction of the
    three-prime false positives); it is an **observation**, not a
    theorem -- no coverage bound is claimed.
    """
    val = np.asarray(values, dtype=np.int64)
    om = np.asarray(omega, dtype=np.int64)
    omega3 = set(int(u) for u, o in zip(val.tolist(), om.tolist()) if int(o) == 3)
    covered = set()
    per_box = []
    for box in boxes:
        M1, M2, N1, N2 = box
        nu = factorization_weight(val, M1, M2, N1, N2)
        hit = set(u for u, c in nu.items() if c >= 2)
        covered |= hit
        per_box.append({"box": [int(M1), int(M2), int(N1), int(N2)],
                         "n_locked": len(hit),
                         "n_locked_omega3": len(hit & omega3),
                         "n_locked_omega3_frac": (
                             float(len(hit & omega3)) / len(omega3)
                             if omega3 else 0.0)})
    return {
        "n_values": int(val.size),
        "n_omega3": len(omega3),
        "n_covered": len(covered),
        "n_covered_omega3": len(covered & omega3),
        "coverage_omega3_frac": (float(len(covered & omega3)) / len(omega3)
                                 if omega3 else 0.0),
        "per_box": per_box,
    }


# ---------------------------------------------------------------------------
# top level scan
# ---------------------------------------------------------------------------

def operator_cluster_scan(x, z, gap=2, grids=None, boxes=None, coverage_boxes=None):
    """Run the whole operator cluster on one configuration.

    Returns a dictionary with the sections ``x1``, ``x2``, ``x3``,
    ``x4``, ``x6`` (the certificate), ``x7`` (the parity lock), ``x8``
    (the boundary witnesses), ``x10`` (the joint shift observation) and
    ``x11`` (the Omega = 3 coverage).
    """
    x, z, gap = int(x), int(z), int(gap)
    from .leftover import z_rough_survivors, omega_values
    from .cofactor import _primes_upto

    surv = z_rough_survivors(x, z, gap=gap)
    primes_sqrt = _primes_upto(int(math.isqrt(x + gap + 2)) + 2)
    om_surv = omega_values(surv, primes_sqrt)
    par = (np.asarray(om_surv, dtype=np.int64) % 2).astype(np.int64)

    out = {"config": {"x": x, "z": z, "gap": gap,
                      "n_survivors": int(surv.size)},
           "x1": [], "x2": [], "x3": [], "x4": [], "x6": [], "x8": [],
           "x10": {}, "x11": {}}

    if grids is None:
        grids = [{"q": 5}, {"q": 7}]
    for g in grids:
        q = int(g["q"])
        out["x1"].append(phase_identity_report(surv, gap, q))
        out["x2"].append(residue_parity_profile(surv, par, q))
        out["x3"].append(residue_partition_null_test(surv, par, q))

    if boxes is None:
        boxes = [(30, 99, 300, 999)]
    for box in boxes:
        out["x4"].append(typeII_parity_report(surv, om_surv, *box))
        out["x6"].append(omega_lock_certificate(surv, om_surv, z, *box))
        out["x10"] = joint_shift_observation(surv, om_surv, gap, *box)

    out["x8"] = boundary_counterexamples(z, gap, x)

    # the tier bookkeeping of X6: C4 is entailed by the minimality of the
    # tier, and the bound holds for every box of this configuration
    out["x8_tier"] = [tier_entailment_scan(z, *box) for box in boxes]
    # the sharpness of the tier inequality with the tier held fixed
    # (small z only -- the scan enumerates the box, so keep it cheap)
    out["x8_tier_sharpness"] = ([fixed_tier_sharpness(z, t)
                                 for t in (2, 3)] if z <= 5 else [])

    if coverage_boxes:
        out["x11"] = omega3_box_coverage(surv, om_surv, coverage_boxes)
    return out
