# -*- coding: utf-8 -*-
"""Sub-sparse band closed-form structure of sieve moduli (production line V).

Why this module exists
-----------------------
The U line (``twinsieve/sparsetail.py``) closed the **sparse tail** of the
modulus range, i.e. the moduli ``p`` with ``floor((x+g)/p) <= z``: there the
cofactor problem is smaller than the sieve level, the z-rough cofactors
collapse to the singleton ``{1}``, and the flat/separating verdict follows
from the parity of ``Omega(p-g)`` alone.

This module moves **one layer up**: the **sub-sparse band**

    B2(x, z, g) = { p prime : z < p <= x,  p not | g,
                    z < floor((x+g)/p) < p1^2 },

where ``p1`` is the smallest prime above ``z``.  In this band the cofactor
problem is *just* above the sieve level, and the cofactor spectrum is still
completely determined: the smallest **composite** z-rough integer is ``p1^2``,
so below ``p1^2`` the z-rough integers are exactly

    {1}  union  { primes q : z < q <= floor((x+g)/p) }.

This is the structural step that makes the band tractable in closed form,
and it is the direct analogue of the U-line collapse -- one step further
out, with one more layer of structure instead of none.

The theorems proved below (proofs in the docstrings; ledger ids V1-V6 in
``docs/REPORT.md`` section 9):

  V1  cofactor spectrum of the band: z-rough integers in ``[1, M]`` are
      exactly ``{1}`` together with the primes in ``(z, M]``.
  V2  closed form of the branch imbalance: ``Delta_A = n_A - 2*I_A`` needs no
      Omega labelling at all; ``Delta_B`` is a sum over the (few) surviving
      band cofactors.
  V3  branch disjointness: when ``3 not | g`` the class-A and class-B
      cofactor sets are disjoint (per-q XOR), because ``{pq-g, pq, pq+g}``
      covers all residue classes modulo 3.
  V4  the mod-3 case split: when ``3 not | g`` exactly one of ``p+g`` and
      ``p-g`` is divisible by 3, and the two cases give different closed
      forms for ``Delta_A``.  In the case ``3 | (p+g)`` the class-A branch
      contains no ``Omega = 1`` element, so ``Delta_A = n_A`` and a flat
      modulus forces ``n_A <= n_B``.
  V5  **falsified**: "when ``3 not | g`` the band carries no flat modulus"
      -- falsified by explicit counterexamples (the band *does* carry flat
      moduli, so the flat-prime upper bound cannot be tightened to
      ``(x+g)//p1^2``).
  V6  closed-form coverage: for ``3 not | g`` the flat moduli split into
      "inside the band" (closed form) and "dense region" (composite
      cofactors, outside the closed form).

Two claims that were proposed for this line did **not** survive the
counterexample test and are therefore recorded as **falsified**, not as
theorems:

  * V5a: "``3 not | g`` implies ``Delta_A = n_A`` for every band modulus"
      (falsified: the mod-3 exclusion may fall on the class-B side, in
      which case the class-A cofactor ``a = 1`` survives and contributes an
      ``Omega = 1`` element; counterexample ``x=20000, z=30, g=2, p=101``).
  * V5b: "``3 not | g`` implies no flat modulus in the band" (falsified:
      298 counterexamples on the grid ``x=20000, z=30, g=2``).

Scope: x <= 10^6, gap even, single process.  The closed-form side uses no
global Omega labelling; the brute-force side exists only as an independent
check of the closed form.
"""
import math

import numpy as np

from .cofactor import branch_split, omega_table, z_rough_mask
from .leftover import omega_values, z_rough_survivors
from .sieve import base_primes

__all__ = [
    "first_prime_above",
    "subsparse_band_primes",
    "band_cofactor_spectrum",
    "subsparse_verdict",
    "subsparse_classify",
    "brute_subsparse_classify",
]


def _small_primes(z):
    """Primes <= z, ascending."""
    return [int(q) for q in base_primes(int(z)) if int(q) <= int(z)]


def first_prime_above(z):
    """The smallest prime strictly above ``z`` (called ``p1`` below).

    ``p1`` is the key constant of this line: the smallest **composite**
    z-rough integer is ``p1^2``, so the cofactor spectrum is completely
    determined below that bound.
    """
    z = int(z)
    lim = max(2 * z + 10, 64)
    while True:
        cand = [int(q) for q in base_primes(lim) if int(q) > z]
        if cand:
            return cand[0]
        lim *= 2


def subsparse_band_primes(x, z, gap):
    """The sub-sparse band ``B2(x, z, gap)`` as an int64 array (ascending).

    A modulus is in the band when its cofactor bound
    ``M = floor((x+g)/p)`` lies strictly above the sieve level (``M > z``,
    so the U-line collapse does not apply) but below ``p1^2`` (so no
    composite z-rough cofactor can occur, by V1).
    """
    x = int(x)
    z = int(z)
    gap = int(gap)
    if gap % 2 != 0:
        raise ValueError("gap must be even")
    if z < 3:
        raise ValueError("z must be >= 3")
    p1 = first_prime_above(z)
    out = []
    for q in base_primes(x):
        q = int(q)
        if q <= z:
            continue
        if q > x:
            break
        if gap % q == 0:
            continue
        m = (x + gap) // q
        if z < m < p1 * p1:
            out.append(q)
    return np.array(out, dtype=np.int64)


def band_cofactor_spectrum(m, z, p1=None, rough=None):
    """The z-rough integers in ``[1, m]`` (V1).

    Returns a sorted int64 array.  When ``m < p1^2`` the result is exactly
    ``{1}`` together with the primes in ``(z, m]``.

    **V1 (cofactor spectrum).**  A z-rough integer ``n >= 2`` has all its
    prime factors above ``z``, so ``n >= p1^2`` (the smallest such integer is
    the square of the smallest prime above ``z``).  Hence for ``m < p1^2``
    every z-rough integer in ``[1, m]`` is either ``1`` or a prime above
    ``z``; conversely every prime ``q`` with ``z < q <= m`` is z-rough.
    QED
    """
    m = int(m)
    z = int(z)
    if m < 1:
        return np.zeros(0, dtype=np.int64)
    if rough is None:
        rough = z_rough_mask(m, _small_primes(z))
    vals = np.nonzero(rough[:m + 1])[0].astype(np.int64)
    vals = vals[vals >= 1]
    if p1 is not None and m >= int(p1) ** 2:
        # outside the band the spectrum is NOT determined by V1; the caller
        # gets the raw z-rough integers (composites included).
        return vals
    return vals


def _tables(x, z, gap):
    """Shared lookup tables: z-roughness and Omega, up to x+gap."""
    small = _small_primes(z)
    lim = int(x) + int(gap) + 2
    rough = z_rough_mask(lim, small)
    om = omega_table(lim)
    return small, rough, om


def subsparse_verdict(p, x, z, gap, rough=None, omega=None, small=None,
                      cofactor_primes=None):
    """Closed-form verdict for one band modulus ``p``.

    Returns a dict with

      ``kind``        "inactive" / "trivial" / "flat" / "separating"
      ``reason``      short machine-readable explanation
      ``n_A`` / ``n_B`` / ``n_total``    branch sizes
      ``delta_A`` / ``delta_B`` / ``delta_total``   branch imbalances
      ``a_side`` / ``b_side``    whether ``p+g`` / ``p-g`` is z-rough
      ``mod3_case``   "gap_multiple_of_3" / "p+g=0 (mod 3)" / "p-g=0 (mod 3)"
      ``A_cofactors`` / ``B_cofactors``   the cofactor sets themselves
      ``xor_violation``  whether the two cofactor sets intersect
      ``m``            the cofactor bound ``floor((x+g)/p)``

    **V2 (closed-form imbalance).**  In the band every cofactor is either
    ``a = 1`` or a prime ``q > z`` (V1).  For the class-A branch the
    survivor is ``u = p*a`` and ``Omega(u) = Omega(p) + Omega(a) = 1 + Omega(a)``:

      * ``a = 1`` gives ``Omega(u) = 1`` (odd) and contributes ``-1``;
      * ``a = q`` (prime) gives ``Omega(u) = 2`` (even) and contributes ``+1``.

    Therefore ``Delta_A = n_A - 2*I_A`` with ``I_A = 1`` iff the cofactor
    ``a = 1`` survives, i.e. iff ``p+g`` is z-rough.  No Omega labelling is
    needed for the class-A branch at all -- only for the class-B branch,
    whose survivors are ``u = p*a - g`` and whose Omega parity has to be
    read off.  QED

    **V3 (branch disjointness, 3 not | g).**  Let ``q`` be a band cofactor
    and suppose ``q`` occurred on both sides.  Then ``p*q + g`` (class A)
    and ``p*q - g`` (class B) would both have to be z-rough.  But ``p`` and
    ``q`` are primes above ``z >= 3``, so ``p*q`` is not divisible by 3, and
    ``3 not | g`` gives ``g = +1`` or ``-1 mod 3``.  The three numbers
    ``p*q-g``, ``p*q``, ``p*q+g`` therefore run through all three residue
    classes modulo 3, so exactly one of ``p*q-g`` and ``p*q+g`` is
    divisible by 3 -- and a multiple of 3 is not z-rough.  Contradiction.
    The same argument with ``q = 1`` shows that the cofactor ``a = 1``
    cannot occur on both sides either.  Hence ``A_p`` and ``B_p`` are
    disjoint whenever ``3 not | g``.  QED

    **V4 (the mod-3 case split).**  Assume ``3 not | g``.  Then exactly one
    of ``p+g`` and ``p-g`` is divisible by 3 (same argument as V3 with
    ``q = 1``).  Two cases:

      * ``3 | (p+g)``: then ``p+g`` is not z-rough, so the class-A cofactor
        ``a = 1`` is excluded.  Every class-A survivor is ``u = p*q`` with
        ``q`` prime, hence ``Omega(u) = 2`` (even), so ``Delta_A = n_A``.
        A flat modulus has ``Delta_B = -n_A``, and ``|Delta_B| <= n_B``, so
        a flat modulus in this case **must** satisfy ``n_A <= n_B``.
      * ``3 | (p-g)``: then ``p-g`` is not z-rough, so the class-B cofactor
        ``a = 1`` is excluded, while the class-A cofactor ``a = 1`` may
        survive.  Then ``Delta_A = n_A - 2*I_A`` with ``I_A = 1`` possible.

    This is why the unconditional form "``3 not | g`` implies ``Delta_A = n_A``"
    is **falsified** (see V5a): the mod-3 exclusion may fall on the class-B
    side, in which case ``I_A = 1`` and ``Delta_A = n_A - 2``.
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
    m = (x + gap) // p
    p1 = first_prime_above(z)
    if not (z < m < p1 * p1):
        raise ValueError("p is not in the sub-sparse band: floor((x+g)/p) = %d, "
                         "band = (z, p1^2) = (%d, %d)" % (m, z, p1 * p1))
    if rough is None or omega is None:
        small = small if small is not None else _small_primes(z)
        rough = z_rough_mask(x + gap + 2, small)
        omega = omega_table(x + gap + 2)
    if cofactor_primes is None:
        cofactor_primes = [int(q) for q in base_primes(m) if z < int(q) <= m]

    # ---- class A: u = p*a <= x, a z-rough, u+g = p*a+g z-rough ----
    a_list = []
    if rough[p + gap]:
        a_list.append(1)
    ma = x // p
    for q in cofactor_primes:
        if q > ma:
            break
        if rough[p * q + gap]:
            a_list.append(q)

    # ---- class B: u = p*a - g >= 1, u z-rough (u+g = p*a is z-rough) ----
    b_list = []
    mg = p - gap
    if mg >= 1 and rough[mg]:
        b_list.append(1)
    for q in cofactor_primes:
        if q > m:
            break
        val = p * q - gap
        if val >= 1 and rough[val]:
            b_list.append(q)

    n_a = len(a_list)
    n_b = len(b_list)
    i_a = 1 if 1 in a_list else 0
    delta_a = n_a - 2 * i_a
    delta_b = 0
    for a in b_list:
        u = p * a - gap
        delta_b += 1 if int(omega[u]) % 2 == 0 else -1

    n_total = n_a + n_b
    delta = delta_a + delta_b
    if n_total == 0:
        kind = "inactive"
        reason = "no survivor is hit by p: the modulus sees nothing"
    elif n_total == 1:
        kind = "trivial"
        reason = "exactly one branch is non-empty (n_total = 1)"
    elif delta == 0:
        kind = "flat"
        reason = "Delta_A + Delta_B = 0 with n_total >= 2"
    else:
        kind = "separating"
        reason = "Delta_A + Delta_B = %d != 0 with n_total >= 2" % delta

    if gap % 3 == 0:
        mod3_case = "gap_multiple_of_3"
    elif (p + gap) % 3 == 0:
        mod3_case = "p+g=0 (mod 3)"
    elif (p - gap) % 3 == 0:
        mod3_case = "p-g=0 (mod 3)"
    else:
        mod3_case = "none"

    shared = sorted(set(a_list) & set(b_list))
    out = {
        "p": p, "x": x, "z": z, "gap": gap, "m": m, "p1": p1,
        "kind": kind, "reason": reason,
        "n_A": n_a, "n_B": n_b, "n_total": n_total,
        "delta_A": delta_a, "delta_B": delta_b, "delta_total": delta,
        "a_side": bool(i_a), "b_side": bool(1 in b_list),
        "I_A": i_a,
        "mod3_case": mod3_case,
        "A_cofactors": a_list, "B_cofactors": b_list,
        "xor_violation": bool(shared),
        "shared_cofactors": shared,
    }
    # V4 consequences that are checkable without any Omega labelling
    if mod3_case == "p+g=0 (mod 3)":
        out["v4_delta_A_is_n_A"] = (delta_a == n_a)
        out["v4_flat_needs_n_A_le_n_B"] = (n_a <= n_b) if kind == "flat" else None
    else:
        out["v4_delta_A_is_n_A"] = None
        out["v4_flat_needs_n_A_le_n_B"] = None
    return out


def _survivor_tables(x, z, gap):
    """Brute-force side tables: survivor lookup and Omega parity lookup."""
    surv = z_rough_survivors(x, z, gap=gap)
    ps = _small_primes(max(z, int(math.isqrt(x + gap)) + 2))
    om_u = omega_values(surv, ps)
    surv_lookup = np.zeros(x + 1, dtype=bool)
    surv_lookup[surv] = True
    par_lookup = np.full(x + 1, -1, dtype=np.int64)
    par_lookup[surv] = om_u % 2
    return surv_lookup, par_lookup


def _region(m, z, p1):
    """Region of a modulus: sparse tail / sub-sparse band / dense region."""
    if m <= z:
        return "tail"
    if m < p1 * p1:
        return "band"
    return "dense"


def _region_flat_scan(x, z, gap, region, p1, surv_lookup, par_lookup):
    """Flat moduli in one region, by measurement.

    ``region`` is ``"tail"`` (``floor((x+g)/p) <= z``, the U-line sparse
    tail) or ``"dense"`` (``floor((x+g)/p) >= p1^2``, where composite
    cofactors occur and the closed form of V2 does **not** apply).

    Both regions are short compared with the band, so measuring them
    directly is cheap and keeps the V6 coverage statement honest.
    """
    if region == "dense":
        lim = (x + gap) // (p1 * p1)
    elif region == "tail":
        lim = x
    else:
        raise ValueError("unknown region %r" % (region,))
    out = []
    for q in base_primes(lim):
        q = int(q)
        if q <= z:
            continue
        if gap % q == 0:
            continue
        m = (x + gap) // q
        if region == "dense" and m < p1 * p1:
            continue
        if region == "tail" and m > z:
            continue
        br = branch_split(x, surv_lookup, par_lookup, q, gap)
        if br["n_total"] >= 2 and br["even_total"] == br["odd_total"]:
            out.append(q)
    return out


def subsparse_classify(x, z, gap, brute_check=True, dense_scan=True):
    """Closed-form classification of the whole sub-sparse band.

    Returns a dict with

      ``band_size``       number of band moduli
      ``kinds``           counts of inactive / trivial / flat / separating
      ``flat_examples``   up to 12 flat band moduli with full detail
      ``xor_violations``  number of moduli whose A/B cofactor sets intersect
                         (must be 0 when ``3 not | gap``; V3)
      ``closed_mismatches``  closed form vs. brute-force mismatches (must be 0)
      ``v1_mismatches``   cofactor-spectrum mismatches (must be 0; V1)
      ``v4_violations``   flat moduli violating ``n_A <= n_B`` in the
                         ``3 | (p+g)`` case (must be 0; V4)
      ``coverage``        the V6 closed-form coverage of the flat moduli
    """
    x = int(x)
    z = int(z)
    gap = int(gap)
    if gap % 2 != 0:
        raise ValueError("gap must be even")
    if z < 3:
        raise ValueError("z must be >= 3")
    small, rough, om = _tables(x, z, gap)
    p1 = first_prime_above(z)
    band = [int(q) for q in subsparse_band_primes(x, z, gap)]
    max_m = (x + gap) // band[0] if band else z + 1
    cand = [int(q) for q in base_primes(max_m) if z < int(q) <= max_m]

    kinds = {"inactive": 0, "trivial": 0, "flat": 0, "separating": 0}
    flat_examples = []
    xor_violations = 0
    xor_examples = []
    v1_mismatches = 0
    v4_violations = 0
    closed_mismatches = 0

    surv_lookup = par_lookup = None
    if brute_check or dense_scan:
        surv_lookup, par_lookup = _survivor_tables(x, z, gap)

    for p in band:
        v = subsparse_verdict(p, x, z, gap, rough=rough, omega=om, small=small,
                               cofactor_primes=cand)
        kinds[v["kind"]] += 1
        if v["xor_violation"]:
            xor_violations += 1
            if len(xor_examples) < 6:
                xor_examples.append({"p": p, "shared": v["shared_cofactors"]})
        if v["v4_flat_needs_n_A_le_n_B"] is False:
            v4_violations += 1
        # V1: the cofactor spectrum of [1, m] must be {1} + primes in (z, m]
        spec = band_cofactor_spectrum(v["m"], z, p1=p1, rough=rough)
        expect = np.array(sorted([1] + [q for q in cand if q <= v["m"]]),
                          dtype=np.int64)
        if not np.array_equal(spec, expect):
            v1_mismatches += 1
        if brute_check:
            br = branch_split(x, surv_lookup, par_lookup, p, gap)
            bdelta = br["even_total"] - br["odd_total"]
            if (v["n_A"], v["n_B"], v["delta_total"]) != (br["n_A"], br["n_B"],
                                                           bdelta):
                closed_mismatches += 1
        if v["kind"] == "flat" and len(flat_examples) < 12:
            flat_examples.append({
                "p": p, "n_A": v["n_A"], "n_B": v["n_B"],
                "delta_A": v["delta_A"], "delta_B": v["delta_B"],
                "mod3_case": v["mod3_case"],
                "A_cofactors": v["A_cofactors"], "B_cofactors": v["B_cofactors"],
            })

    coverage = None
    if dense_scan:
        dense_flat = _region_flat_scan(x, z, gap, "dense", p1, surv_lookup,
                                       par_lookup)
        tail_flat = _region_flat_scan(x, z, gap, "tail", p1, surv_lookup,
                                      par_lookup)
        band_flat = kinds["flat"]
        total = band_flat + len(dense_flat) + len(tail_flat)
        coverage = {
            "band_flat": band_flat,
            "dense_flat": len(dense_flat),
            "dense_flat_primes": dense_flat[:12],
            "tail_flat": len(tail_flat),
            "tail_flat_primes": tail_flat[:12],
            "total_flat_measured": total,
            "closed_form_coverage": (band_flat / total) if total else None,
        }

    return {
        "x": x, "z": z, "gap": gap, "p1": p1,
        "band_size": len(band),
        "band_primes": band[:24],
        "kinds": kinds,
        "flat_examples": flat_examples,
        "xor_violations": xor_violations,
        "xor_examples": xor_examples,
        "closed_mismatches": closed_mismatches,
        "v1_mismatches": v1_mismatches,
        "v4_violations": v4_violations,
        "coverage": coverage,
    }


def brute_subsparse_classify(x, z, gap):
    """Independent check of the closed form, by the S-line measurement.

    This side uses the *global* Omega labelling of the survivors (trial
    division) and the branch split of ``cofactor.branch_split``; it shares
    no code path with :func:`subsparse_classify` beyond the shared tables
    ``z_rough_mask`` / ``omega_table``.
    """
    x = int(x)
    z = int(z)
    gap = int(gap)
    surv_lookup, par_lookup = _survivor_tables(x, z, gap)
    band = [int(q) for q in subsparse_band_primes(x, z, gap)]
    kinds = {"inactive": 0, "trivial": 0, "flat": 0, "separating": 0}
    flat_primes = []
    for p in band:
        br = branch_split(x, surv_lookup, par_lookup, p, gap)
        n_total = br["n_total"]
        delta = br["even_total"] - br["odd_total"]
        if n_total == 0:
            kinds["inactive"] += 1
        elif n_total == 1:
            kinds["trivial"] += 1
        elif delta == 0:
            kinds["flat"] += 1
            flat_primes.append(p)
        else:
            kinds["separating"] += 1
    return {
        "x": x, "z": z, "gap": gap,
        "band_size": len(band),
        "kinds": kinds,
        "flat_primes": flat_primes[:24],
    }
