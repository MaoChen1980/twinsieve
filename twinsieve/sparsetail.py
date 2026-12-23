# -*- coding: utf-8 -*-
"""Sparse-tail closed-form classification of sieve moduli (production line U).

Why this module exists
-----------------------
The S line (``twinsieve/cofactor.py``) *measures* flatness: for a modulus
``p > z`` it splits the survivors hit by ``p`` into the class A / B / C
branches and calls ``p`` **flat** when the even/odd sieve data coincide
(``delta_total == 0``).  That measurement needs the global Omega labelling
of every survivor, so it costs O(x) per modulus and gives no *reason*.

This module supplies the reason for one whole region of moduli -- the
**sparse tail** -- in closed form, i.e. with no global labelling at all.
It is the "structure isomorphism" step of the project: the A/B branch
split of the S line plus the mod-6 residue structure of the sieve line
combine into a *closed-form classifier* that predicts, for every tail
modulus, whether it is flat, separating or trivial, and why.

Definitions (all as in ``twinsieve/cofactor.py``)
------------------------------------------------
For an even gap ``g`` and a prime ``p > z`` with ``p not | g``:

  class A:  survivors ``u`` with ``p | u``          (then ``u = p*a``)
  class B:  survivors ``u`` with ``p | u + g``      (then ``u = p*a - g``)
  flatness: ``Delta_p = Delta_A + Delta_B == 0`` with ``n_total >= 2``
  trivial:  ``n_total == 1`` (the modulus sees a single survivor)
  separating: everything else with ``n_total >= 2``

The **sparse tail** of the modulus range is

    T(x, z, g) = { p prime : z < p <= x,  p not | g,  floor((x+g)/p) <= z }.

The theorems proved below (proofs are in the docstrings of the individual
functions; ledger ids U1-U5 in ``docs/REPORT.md`` section 9):

  U1  closed-form flat criterion on the sparse tail.
  U2  mod-3 obstruction: if 3 does not divide g, the sparse tail carries
      *no* parity information at all -- every tail modulus is inactive or
      trivial.
  U3  the tail is a residue-class phenomenon: the density of tail primes
      with both branches non-empty is a closed product over small primes.
  U4  band confinement: if 3 does not divide g, every flat prime lies in
      the band ``(z, (x+g)//(z+1)]``; the sparse tail contributes none.
  U5  complete trichotomy of the sparse tail (inactive / trivial / flat /
      separating) with an explicit reason for each verdict.

Scope: x <= 10^7, gap even, single process.  No global Omega labelling is
used by the closed-form side; the brute-force side exists only as an
independent check of the closed form.
"""
import math

import numpy as np

from .cofactor import branch_split, omega_table, z_rough_mask
from .leftover import omega_values, z_rough_survivors
from .sieve import base_primes

__all__ = [
    "sparse_tail_primes",
    "sparse_tail_verdict",
    "sparse_tail_classify",
    "brute_sparse_tail_classify",
    "tail_flat_density",
    "flat_prime_band_upper",
]


def _small_primes(z):
    """Primes <= z, ascending."""
    return [int(q) for q in base_primes(int(z)) if int(q) <= int(z)]


def sparse_tail_primes(x, z, gap):
    """The sparse tail ``T(x, z, gap)`` as an int64 array (ascending).

    A modulus belongs to the tail when the cofactor problem is *smaller
    than the sieve level*: ``floor((x+g)/p) <= z``.  Then every cofactor
    ``a`` with ``a <= floor((x+g)/p) <= z`` is z-rough only when ``a == 1``
    (a z-rough integer in ``[2, z]`` would have a prime factor <= z), so the
    cofactor sets collapse to singletons -- this is what makes the closed
    form possible.
    """
    x = int(x)
    z = int(z)
    gap = int(gap)
    if gap % 2 != 0:
        raise ValueError("gap must be even")
    if z < 3:
        raise ValueError("z must be >= 3")
    ps = [int(q) for q in base_primes(int(x))]
    lim = (x + gap) // (z + 1)  # primes strictly below the tail bound
    out = []
    for q in ps:
        if q <= z:
            continue
        if q > x:
            break
        if q <= lim:
            continue
        if (x + gap) // q > z:
            continue
        if gap % q == 0:
            continue
        out.append(q)
    return np.array(out, dtype=np.int64)


def _tables(x, z, gap):
    """Shared lookup tables: z-roughness and Omega, up to x+gap."""
    small = _small_primes(z)
    lim = int(x) + int(gap) + 2
    rough = z_rough_mask(lim, small)
    om = omega_table(lim)
    return small, rough, om


def sparse_tail_verdict(p, x, z, gap, rough=None, omega=None, small=None):
    """Closed-form verdict for one tail modulus ``p``.

    Returns a dict with

      ``kind``      one of "inactive" / "trivial" / "flat" / "separating"
      ``reason``    a short machine-readable explanation
      ``n_A`` / ``n_B``      predicted branch sizes (0 or 1)
      ``n_total``            predicted total (0, 1 or 2)
      ``omega_p_minus_g``    Omega(p - g) when ``p - g >= 1``, else None
      ``a_side`` / ``b_side``  whether ``p+g`` / ``p-g`` is z-rough

    **U1 (closed-form flat criterion).**  For ``p`` in the sparse tail with
    ``p not | g``:

        p is flat  <=>  (p+g is z-rough) and (p-g >= 1 and p-g is z-rough)
                         and Omega(p-g) is even.

    *Proof.*  By the tail condition ``floor((x+g)/p) <= z`` the class-A
    cofactor ``a`` satisfies ``a <= floor(x/p) <= z`` and is z-rough, hence
    ``a == 1``; the class-B cofactor satisfies ``a <= floor((x+g)/p) <= z``
    and is z-rough, hence ``a == 1`` as well.  So ``A_p = {1}`` iff
    ``p+g`` is z-rough, and ``B_p = {1}`` iff ``p-g >= 1`` and ``p-g`` is
    z-rough; no other cofactor can occur.

    When both branches are non-empty the two survivors are ``u_A = p`` and
    ``u_B = p-g``.  The survivor ``u_A = p`` is a prime, so ``Omega(u_A) = 1``
    is odd, and therefore ``Delta_A = even_A - odd_A = -1``.  The class-B
    survivor has ``Omega(u_B) = Omega(p-g)``, so ``Delta_B = +1`` when that
    is even and ``-1`` when it is odd.  Because ``p not | g`` the branches
    are disjoint, ``Delta_p = Delta_A + Delta_B``, and ``Delta_p == 0`` holds
    exactly when ``Delta_B = +1``, i.e. exactly when ``Omega(p-g)`` is even.
    (The case ``n_total = 1`` is "trivial" by the S-line convention and is
    never called flat.)  QED
    """
    x = int(x)
    z = int(z)
    gap = int(gap)
    p = int(p)
    if gap % 2 != 0:
        raise ValueError("gap must be even")
    if z < 3:
        raise ValueError("z must be >= 3")
    if p <= z:
        raise ValueError("p must be above the sieve level z")
    if p > x:
        raise ValueError("p must not exceed x")
    if gap % p == 0:
        raise ValueError("p divides gap: the A and B branches overlap, "
                         "no verdict is issued (S-line convention)")
    if (x + gap) // p > z:
        raise ValueError("p is not in the sparse tail: floor((x+g)/p) = %d > z"
                         % ((x + gap) // p))
    if rough is None or omega is None:
        small = small if small is not None else _small_primes(z)
        rough = z_rough_mask(x + gap + 2, small)
        omega = omega_table(x + gap + 2)

    mg = p - gap
    a_side = bool(rough[p + gap])
    b_side = bool(mg >= 1 and rough[mg])
    n_A = 1 if a_side else 0
    n_B = 1 if b_side else 0
    n_total = n_A + n_B
    om_mg = int(omega[mg]) if mg >= 1 else None

    if n_total == 0:
        kind = "inactive"
        reason = "neither p+g nor p-g is z-rough: the modulus sees nothing"
    elif n_total == 1:
        kind = "trivial"
        reason = "exactly one branch is non-empty (n_total = 1)"
    elif om_mg % 2 == 0:
        kind = "flat"
        reason = "Delta_A = -1 and Delta_B = +1 (Omega(p-g) even) cancel"
    else:
        kind = "separating"
        reason = "Delta_A = Delta_B = -1 do not cancel (Omega(p-g) odd)"
    return {
        "p": p, "x": x, "z": z, "gap": gap,
        "kind": kind, "reason": reason,
        "n_A": n_A, "n_B": n_B, "n_total": n_total,
        "a_side": a_side, "b_side": b_side,
        "omega_p_minus_g": om_mg,
    }


def tail_flat_density(z, gap):
    """Closed product for the density of "both branches non-empty" tail primes.

    **U3 (residue-class density of the tail).**  Let ``p`` run over the
    primes of the sparse tail.  Both branches are non-empty iff ``p+g`` and
    ``p-g`` are both z-rough.  For a prime ``q <= z`` with ``q not | p``
    (automatic, since ``p > z``) the condition ``q does not divide p+g``
    and ``q does not divide p-g`` says ``p mod q not in {g, -g}``.

      * ``q = 2``: never binds -- ``p`` and ``g`` are of different parity, so
        ``p +- g`` is odd.
      * ``q = 3``: if ``3 not | g`` then ``{g, -g} = {1, 2} mod 3`` and every
        prime ``p > 3`` has ``p mod 3 in {1, 2}``, so one of the two sides
        is always divisible by 3 -> the density is exactly 0 (this is U2).
        If ``3 | g`` then ``{g, -g} = {0} mod 3`` and no prime is excluded
        -> factor 1.
      * ``q >= 5``: the excluded residues ``g`` and ``-g`` are distinct and
        non-zero (as ``q not | g``), so among the ``q-1`` invertible
        residue classes exactly ``q-3`` are admissible -> factor
        ``(q-3)/(q-1)``.  If ``q | g`` the condition is vacuous -> factor 1.

    Multiplying the local factors gives the product below.  The primes are
    equidistributed in the invertible classes modulo ``q`` (PNT in
    arithmetic progressions), so this is an **asymptotic density**, i.e. a
    prediction for the limit over the tail, not an exact finite count.
    """
    z = int(z)
    gap = int(gap)
    if gap % 2 != 0:
        raise ValueError("gap must be even")
    if gap % 3 != 0:          # 3 does not divide gap -> density exactly 0 (U2)
        return 0.0
    dens = 1.0
    for q in _small_primes(z):
        if q < 5:
            continue
        if gap % q == 0:
            continue
        dens *= (q - 3.0) / (q - 1.0)
    return dens


def flat_prime_band_upper(x, z, gap):
    """Upper bound for flat primes when ``3 not | gap`` (U4), else None.

    **U4 (band confinement).**  If ``3 not | gap`` then by U2 no sparse-tail
    modulus is flat, so every flat prime ``p`` (with ``p not | g``) satisfies
    ``floor((x+g)/p) >= z+1``, i.e.

        z < p <= (x + g) // (z + 1).

    The flat moduli of such a gap are therefore confined to a band of width
    ~ ``x/z`` instead of the whole range ``(z, x]``: the search space for
    flat moduli shrinks by a factor of about ``z``.
    """
    x = int(x)
    z = int(z)
    gap = int(gap)
    if gap % 2 != 0:
        raise ValueError("gap must be even")
    if gap % 3 == 0:
        return None
    return (x + gap) // (z + 1)


def sparse_tail_classify(x, z, gap):
    """Closed-form classification of the whole sparse tail.

    Returns counts of the four kinds, the observed density of "both
    branches non-empty", the U3 prediction, and (for ``3 not | gap``) the
    U4 band bound together with the number of flat primes that violate it
    (which must be 0).
    """
    x = int(x)
    z = int(z)
    gap = int(gap)
    small, rough, om = _tables(x, z, gap)
    tail = sparse_tail_primes(x, z, gap)
    kinds = {"inactive": 0, "trivial": 0, "flat": 0, "separating": 0}
    both = 0
    flat_outside_band = 0
    band = flat_prime_band_upper(x, z, gap)
    flat_list = []
    for p in tail:
        v = sparse_tail_verdict(int(p), x, z, gap, rough=rough, omega=om,
                                small=small)
        kinds[v["kind"]] += 1
        if v["n_total"] == 2:
            both += 1
        if v["kind"] == "flat":
            flat_list.append(int(p))
            if band is not None and int(p) > band:
                flat_outside_band += 1
    total = int(tail.size)
    return {
        "x": x, "z": z, "gap": gap,
        "tail_size": total,
        "kinds": kinds,
        "both_nonempty": both,
        "observed_both_density": (both / total) if total else 0.0,
        "predicted_both_density": tail_flat_density(z, gap),
        "flat_band_upper": band,
        "flat_outside_band": flat_outside_band,
        "flat_examples": flat_list[:12],
    }


def brute_sparse_tail_classify(x, z, gap):
    """Independent check of the closed form, by the S-line measurement.

    This side uses the *global* Omega labelling of the survivors (trial
    division) and the branch split of ``cofactor.branch_split``; it shares
    no code path with :func:`sparse_tail_classify`.  It is O(x) plus one
    branch split per tail modulus.
    """
    x = int(x)
    z = int(z)
    gap = int(gap)
    surv = z_rough_survivors(x, z, gap=gap)
    ps = _small_primes(max(z, int(math.isqrt(x + gap)) + 2))
    om_u = omega_values(surv, ps)
    surv_lookup = np.zeros(x + 1, dtype=bool)
    surv_lookup[surv] = True
    par_lookup = np.full(x + 1, -1, dtype=np.int64)
    par_lookup[surv] = om_u % 2
    tail = sparse_tail_primes(x, z, gap)
    kinds = {"inactive": 0, "trivial": 0, "flat": 0, "separating": 0}
    both = 0
    for p in tail:
        br = branch_split(x, surv_lookup, par_lookup, int(p), gap)
        n_total = br["n_total"]
        delta = br["even_total"] - br["odd_total"]
        if n_total == 0:
            kinds["inactive"] += 1
        elif n_total == 1:
            kinds["trivial"] += 1
        elif delta == 0:
            kinds["flat"] += 1
            both += 1
        else:
            kinds["separating"] += 1
            both += 1
    total = int(tail.size)
    return {
        "x": x, "z": z, "gap": gap,
        "tail_size": total,
        "kinds": kinds,
        "both_nonempty": both,
        "observed_both_density": (both / total) if total else 0.0,
    }
