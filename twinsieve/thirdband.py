# -*- coding: utf-8 -*-
"""Third-band (semi-sparse) closed-form structure of sieve moduli -- line W.

Why this module exists
-----------------------
The U line (``twinsieve/sparsetail.py``) closed the **sparse tail**
(``floor((x+g)/p) <= z``): there the z-rough cofactors collapse to ``{1}``.

The V line (``twinsieve/subsparse.py``) moved one layer left and closed the
**sub-sparse band** (``z < floor((x+g)/p) < p1^2``): there the z-rough
cofactors are ``{1}`` together with the primes in ``(z, M]``, because the
smallest composite z-rough integer is exactly ``p1^2``.

This module moves one more layer left and closes the **third band** (also
called the *semi-sparse band*)

    B3(x, z, g) = { p prime : z < p <= x,  p not | g,
                    p1^2 <= floor((x+g)/p) < p1^3 },

where ``p1`` is the smallest prime above ``z``.  Inside the band the
cofactor bound ``M = floor((x+g)/p)`` is at least ``p1^2`` but below
``p1^3``, so the z-rough cofactors have **exactly two prime factors at
most**: they are ``1``, a prime, or a semiprime.  The cofactor spectrum is
therefore still completely determined, and the sieve data of a band
modulus still has a closed form -- but now the closed form needs a third
layer, and the parity structure of the class-A branch is no longer forced
to be uniform.

The theorems proved below (proofs in the docstrings; ledger ids W1-W9 in
``docs/REPORT.md`` section 9):

  W1  cofactor spectrum of the third band: the z-rough integers in ``[1, M]``
      are exactly ``{1}``, the primes in ``(z, M]`` and the semiprimes
      ``q1*q2`` with ``z < q1 <= q2``; their Omega spectrum is exactly
      ``{0, 1, 2}``.
  W2  closed form of the class-A imbalance in the third band:
      ``Delta_A = n_A - 2*(I_{A,1} + n_{A,semi})`` -- no Omega labelling of
      the survivors is needed, only the *layer* of the cofactors.
  W3  the unified layer formula ``Delta_A = sum_l (-1)^l * n_{A,l}`` holds in
      the tail, the sub-sparse band and the third band alike, because the
      mirror identity ``Omega(p*a) = 1 + Omega(a)`` is band-independent.
  W4  **negative result**: the class-B imbalance has *no* layer closed form.
      The class-B survivors are ``u = p*a - g``; ``Omega(u)`` is not
      determined by the layer of ``a`` (there is no multiplicative relation
      between ``u`` and ``a``), so every class-B survivor must be labelled
      individually.
  W5  shared-cofactor dichotomy: if ``3 not | g`` the two branches share
      **no** cofactor at all (exactly zero, not "few"); if ``3 | g`` the
      shared density is the product ``prod_{5 <= q <= z, q not | g}
      (q-3)/(q-1)`` -- the *same* constant as the U line's U3.
  W6  cross-band unification: the U3 constant is the density of the
      three-point condition ``{p*a-g, p*a, p*a+g}`` **in every band** --
      the sparse tail (where ``a = 1``) and the third band (where ``a`` is
      arbitrary) agree to the measured precision.
  W7  **falsified**: "in the third band the ``3 not | g`` parity lock of V4
      is destroyed, i.e. ``Delta_A < n_A`` holds universally" -- refuted by
      111 counterexamples out of 591 measured band moduli.
  W8  the corrected replacement of W7: the V4 lock survives in the third
      band **iff the class-A branch contains neither the cofactor a = 1
      nor a semiprime cofactor** (i.e. ``I_A = 0`` and ``n_semi = 0``);
      the lock is broken exactly by those two cofactor classes.  The
      first version of this statement omitted the ``a = 1`` term and was
      refuted by x = 20000, z = 7, gap = 6, p = 151, where ``n_semi = 0``
      but ``I_A = 1`` and ``Delta_A = 18 != n_A``.
  W9  **falsified**: "when ``3 | g`` the shared-cofactor rate tends to 1"
      -- refuted: the rate is the U3 constant (about 0.146 at z = 30),
      because every small prime ``q`` with ``q not | g`` removes two
      residue classes.
  W10 **additive-mirror impossibility**: there is **no** deterministic
      function ``f : {0,1} -> {0,1}`` with ``lambda(u+g) = f(lambda(u))``
      for every survivor ``u`` of ``S_z(x,g)``, where
      ``lambda(n) = Omega(n) mod 2``.  A single counterexample pair
      suffices; the minimal one at ``z = 3, g = 2`` is ``u = 5, u' = 23``
      (``lambda(5) = lambda(23) = 1`` but ``lambda(7) = 1 != 0 =
      lambda(25)``).  This is the boundary of the mirror identity
      ``Omega(p*a) = 1 + Omega(a)``: the multiplicative mirror exists, the
      additive one does not.

Scope: x <= 10^6, gap even, single process.  The closed-form side uses no
global Omega labelling of the survivors; the brute-force side exists only
as an independent check of the closed form.
"""
import math

import numpy as np

from .cofactor import branch_split, omega_table, z_rough_mask
from .leftover import omega_values, z_rough_survivors
from .sieve import base_primes
from .subsparse import first_prime_above

__all__ = [
    "first_prime_above",
    "third_band_primes",
    "third_band_candidates",
    "semiprime_candidates",
    "third_band_spectrum",
    "semisparse_verdict",
    "semisparse_classify",
    "brute_semisparse_classify",
    "u3_product",
    "shared_density",
    "tail_shared_density",
    "additive_mirror_counterexample",
]


def _small_primes(z):
    """Primes <= z, ascending."""
    return [int(q) for q in base_primes(int(z)) if int(q) <= int(z)]


def third_band_primes(x, z, gap):
    """The third band ``B3(x, z, gap)`` as an int64 array (ascending).

    A modulus is in the band when its cofactor bound ``M = floor((x+g)/p)``
    satisfies ``p1^2 <= M < p1^3``: large enough for a composite z-rough
    cofactor (a semiprime) to occur, small enough for no cofactor with
    three prime factors to occur (W1).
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
        if p1 * p1 <= m < p1 ** 3:
            out.append(q)
    return np.array(out, dtype=np.int64)


def third_band_candidates(m, z, rough=None, small=None):
    """The z-rough integers in ``[1, m]`` (W1).

    ``rough`` is a z-roughness mask that must cover ``m``; when it is
    ``None`` a fresh one is built.
    """
    m = int(m)
    z = int(z)
    if m < 1:
        return np.zeros(0, dtype=np.int64)
    if rough is None:
        rough = z_rough_mask(m, _small_primes(z))
    vals = np.nonzero(rough[:m + 1])[0].astype(np.int64)
    return vals[vals >= 1]


def semiprime_candidates(m, z, primes=None):
    """The semiprimes ``q1*q2 <= m`` with ``z < q1 <= q2`` both prime.

    These are exactly the composite z-rough integers below ``p1^3`` (W1):
    a z-rough integer ``n`` has all its prime factors above ``z``, hence
    above ``p1``, hence ``n >= p1^Omega(n)``; so ``n < p1^3`` forces
    ``Omega(n) <= 2``.
    """
    m = int(m)
    z = int(z)
    if m < 1:
        return np.zeros(0, dtype=np.int64)
    ps = [int(q) for q in (base_primes(m) if primes is None else primes)
          if z < int(q) <= m]
    out = set()
    for i, q1 in enumerate(ps):
        if q1 * q1 > m:
            break
        for q2 in ps[i:]:
            if q1 * q2 > m:
                break
            out.add(q1 * q2)
    return np.array(sorted(out), dtype=np.int64)


def third_band_spectrum(m, z, rough=None, small=None, omega=None):
    """The cofactor spectrum of ``[1, m]`` in the third band (W1).

    Returns a dict with the candidate count, the Omega spectrum of the
    candidates, and two equality flags: the measured spectrum against
    ``{0, 1, 2}`` and the measured candidate set against
    ``{1} + primes(z, m] + semiprimes(z, m]``.
    """
    m = int(m)
    z = int(z)
    cand = third_band_candidates(m, z, rough=rough, small=small)
    if omega is None:
        omega = omega_table(m)
    spectrum = sorted(set(int(omega[a]) for a in cand))
    primes_in = [int(q) for q in base_primes(m) if z < int(q) <= m]
    expect = set([1]) | set(primes_in) | set(int(s) for s in
                                             semiprime_candidates(m, z))
    measured = set(int(a) for a in cand)
    return {
        "m": m, "z": z,
        "candidate_count": int(cand.size),
        "omega_spectrum": spectrum,
        "expected_spectrum": [0, 1, 2],
        "spectrum_matches": spectrum == [0, 1, 2],
        "candidate_set_matches": measured == expect,
        "missing": sorted(expect - measured)[:8],
        "extra": sorted(measured - expect)[:8],
    }


def _tables(x, z, gap):
    """Shared lookup tables: z-roughness and Omega, up to x+gap."""
    small = _small_primes(z)
    lim = int(x) + int(gap) + 2
    rough = z_rough_mask(lim, small)
    om = omega_table(lim)
    return small, rough, om


def u3_product(z, gap):
    """The three-point density constant ``prod_{5 <= q <= z, q not | g} (q-3)/(q-1)``.

    This is the U3 constant of the sparse tail, extended to the case
    ``3 | g`` (where the ``q = 3`` factor is ``1`` instead of ``0``).  For
    ``3 not | g`` the density is **exactly zero** (W5): the ``q = 3`` factor
    would be ``(3-3)/(3-1) = 0``, and the zero is not an averaging artefact
    but a deterministic obstruction (the triple ``{p*a-g, p*a, p*a+g}``
    covers all residue classes modulo 3).
    """
    z = int(z)
    gap = int(gap)
    if gap % 3 != 0:
        return 0.0
    pr = 1.0
    for q in _small_primes(z):
        if q < 5 or gap % q == 0:
            continue
        pr *= (q - 3) / (q - 1)
    return pr


def semisparse_verdict(p, x, z, gap, rough=None, omega=None, small=None,
                       candidates=None):
    """Closed-form verdict for one third-band modulus ``p``.

    Returns a dict with

      ``kind``        "inactive" / "trivial" / "flat" / "separating"
      ``reason``      short machine-readable explanation
      ``n_A`` / ``n_B`` / ``n_total``    branch sizes
      ``delta_A`` / ``delta_B`` / ``delta_total``   branch imbalances
      ``n_by_layer``  counts of the class-A survivors by Omega layer
      ``delta_A_closed``  the layer closed form ``sum_l (-1)^l n_{A,l}``
      ``delta_A_brute``   the same value read off the survivors directly
      ``user_formula``    ``n_A - 2*(I_{A,1} + n_{A,semi})`` (W2)
      ``n_semi``      number of semiprime class-A cofactors
      ``I_A``         1 iff the class-A cofactor ``a = 1`` survives
      ``shared_cofactors`` / ``xor_violation``   the two cofactor sets
      ``mod3_case``   "gap_multiple_of_3" / "p+g=0 (mod 3)" / "p-g=0 (mod 3)"
      ``w5_shared_expected_zero``   whether W5 predicts an empty intersection
      ``w8_lock_survives``   whether the V4 lock ``Delta_A = n_A`` still holds

    **W1 (cofactor spectrum).**  A z-rough integer ``n >= 2`` has all its
    prime factors above ``z``, hence above ``p1``, hence
    ``n >= p1^Omega(n)``.  In the third band ``M < p1^3``, so
    ``Omega(n) <= 2``: the z-rough cofactors are ``1`` (Omega 0), primes
    (Omega 1) and semiprimes (Omega 2).  QED

    **W2 (closed-form class-A imbalance).**  The class-A survivors are
    ``u = p*a`` with ``a`` a z-rough cofactor, and
    ``Omega(u) = Omega(p) + Omega(a) = 1 + Omega(a)`` (the mirror identity).
    Hence

      * ``a = 1``      -> ``Omega(u) = 1`` (odd)  -> contributes ``-1``;
      * ``a = q`` prime-> ``Omega(u) = 2`` (even) -> contributes ``+1``;
      * ``a = q1*q2``  -> ``Omega(u) = 3`` (odd)  -> contributes ``-1``.

    With ``I_{A,1} = 1`` iff ``a = 1`` survives and ``n_{A,semi}`` the
    number of semiprime class-A cofactors,

        Delta_A = (#prime cofactors) - I_{A,1} - n_{A,semi}
                = n_A - 2*(I_{A,1} + n_{A,semi}).

    No Omega labelling of the survivors is required -- only the layer of the
    cofactors.  QED

    **W3 (unified layer formula).**  ``Delta_A = sum_l (-1)^l n_{A,l}`` where
    ``l = Omega(u)``.  The mirror identity holds in every band (the tail,
    the sub-sparse band, the third band), so the same formula covers all
    three; the tail case has only the layers ``l = 1`` and the sub-sparse
    case only ``l in {1, 2}``, the third band adds ``l = 3``.  QED

    **W4 (no closed form on the class-B side).**  The class-B survivors are
    ``u = p*a - g``.  There is no multiplicative relation between ``u`` and
    ``a``, so ``Omega(u)`` is *not* determined by the layer of ``a``: two
    cofactors of the same layer can give survivors of opposite parity.  The
    class-B imbalance therefore has to be read off survivor by survivor;
    this is a structural obstruction, not a gap in the search.  QED

    **W5 (shared-cofactor dichotomy).**  Suppose a cofactor ``a`` occurred
    on both sides.  Then ``p*a-g`` and ``p*a+g`` would both have to be
    z-rough.  Since ``p > z >= 3`` is prime and ``a`` is z-rough, ``3``
    divides neither ``p`` nor ``a``, so ``p*a`` is not divisible by 3.  If
    ``3 not | g`` then ``g = +1`` or ``-1 mod 3`` and the three numbers
    ``p*a-g``, ``p*a``, ``p*a+g`` run through all three residue classes
    modulo 3: exactly one of ``p*a-g`` and ``p*a+g`` is divisible by 3,
    hence not z-rough.  Contradiction -- so the intersection is **empty**,
    for every layer of ``a`` (this is V3 lifted from the sub-sparse band,
    where ``a`` was restricted to primes, to the third band, where ``a``
    may also be a semiprime).  If ``3 | g`` the ``q = 3`` obstruction
    disappears and the density of the shared pairs is
    ``prod_{5 <= q <= z, q not | g} (q-3)/(q-1)``: for each prime ``q <= z``
    with ``q not | g`` the two forbidden residue classes ``+-g mod q`` are
    removed from the ``q-1`` nonzero classes of ``p*a mod q``, and the
    Chinese remainder theorem multiplies the local factors.  QED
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
    if not (p1 * p1 <= m < p1 ** 3):
        raise ValueError("p is not in the third band: floor((x+g)/p) = %d, "
                         "band = [p1^2, p1^3) = [%d, %d)" % (m, p1 * p1,
                                                               p1 ** 3))
    if rough is None or omega is None:
        small = small if small is not None else _small_primes(z)
        rough = z_rough_mask(x + gap + 2, small)
        omega = omega_table(x + gap + 2)
    if candidates is None:
        candidates = third_band_candidates(m, z, rough=rough)

    cand = [int(a) for a in candidates]

    # ---- class A: u = p*a <= x, u+g = p*a+g z-rough ----
    a_list = []
    a_layers = []
    ma = x // p
    for a in cand:
        if a > ma:
            break
        if rough[p * a + gap]:
            a_list.append(a)
            a_layers.append(int(omega[a]))
    # ---- class B: u = p*a - g >= 1, u z-rough (u+g = p*a is z-rough) ----
    b_list = []
    for a in cand:
        val = p * a - gap
        if val < 1:
            continue
        if rough[val]:
            b_list.append(a)

    n_a = len(a_list)
    n_b = len(b_list)
    i_a = 1 if 1 in a_list else 0
    n_semi = sum(1 for lay in a_layers if lay == 2)

    n_by_layer = {}
    for lay in a_layers:
        L = lay + 1
        n_by_layer[L] = n_by_layer.get(L, 0) + 1
    delta_a_closed = sum((1 if L % 2 == 0 else -1) * c
                         for L, c in n_by_layer.items())
    delta_a_brute = 0
    for a in a_list:
        u = p * a
        delta_a_brute += 1 if int(omega[u]) % 2 == 0 else -1
    user_formula = n_a - 2 * (i_a + n_semi)

    delta_b = 0
    b_omega = []
    for a in b_list:
        u = p * a - gap
        w = int(omega[u])
        b_omega.append((a, w, w % 2 == 0))
        delta_b += 1 if w % 2 == 0 else -1

    n_total = n_a + n_b
    delta = delta_a_closed + delta_b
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
        "delta_A": delta_a_closed, "delta_B": delta_b, "delta_total": delta,
        "delta_A_closed": delta_a_closed, "delta_A_brute": delta_a_brute,
        "user_formula": user_formula,
        "n_by_layer": n_by_layer,
        "n_semi": n_semi, "I_A": i_a,
        "a_side": bool(i_a), "b_side": bool(1 in b_list),
        "mod3_case": mod3_case,
        "A_cofactors": a_list, "B_cofactors": b_list,
        "A_cofactor_layers": a_layers,
        "B_omega": b_omega,
        "xor_violation": bool(shared),
        "shared_cofactors": shared,
    }
    # W5: for 3 not | g the shared set must be empty.
    out["w5_shared_expected_zero"] = (gap % 3 != 0)
    out["w5_shared_zero"] = not shared
    # W8: the V4 lock Delta_A = n_A survives iff the class-A branch
    # contains neither the cofactor a = 1 (I_A = 0) nor a semiprime
    # cofactor (n_semi = 0).  The flag is read off the closed form
    # itself, so it stays meaningful even if the identity is broken.
    out["w8_lock_survives"] = (delta_a_closed == n_a)
    out["w8_semiprime_present"] = bool(n_semi)
    return out


def shared_density(x, z, gap, rough=None, small=None):
    """Density of shared cofactors in the third band (W5).

    Two densities are reported:

      ``candidate_pair_density``  over all candidate pairs ``(p, a)`` with
          ``a <= floor((x+g)/p)`` a z-rough cofactor of a band modulus:
          the fraction for which *both* ``p*a-g >= 1`` and ``p*a+g`` are
          z-rough.  This is the quantity the U3 constant predicts.
      ``shared_cofactor_density``  over the same pairs but restricted to
          the pairs that are admissible on the class-A side (``p*a <= x``):
          the fraction for which the cofactor ``a`` belongs to *both*
          branch cofactor sets.

    For ``3 not | g`` both densities are exactly ``0`` (W5, deterministic).
    For ``3 | g`` they are compared with :func:`u3_product`.
    """
    x = int(x)
    z = int(z)
    gap = int(gap)
    if gap % 2 != 0:
        raise ValueError("gap must be even")
    if z < 3:
        raise ValueError("z must be >= 3")
    band = [int(q) for q in third_band_primes(x, z, gap)]
    need = x + 2 * gap + 3
    if rough is None or int(rough.size) < need:
        small = small if small is not None else _small_primes(z)
        rough = z_rough_mask(need - 1, small)
    pairs = 0
    shared_pairs = 0
    a_side_pairs = 0
    shared_a_pairs = 0
    for p in band:
        m = (x + gap) // p
        cand = [int(a) for a in third_band_candidates(m, z, rough=rough)]
        ma = x // p
        for a in cand:
            pairs += 1
            v1 = p * a - gap
            v2 = p * a + gap
            ok1 = v1 >= 1 and bool(rough[v1])
            ok2 = bool(rough[v2])
            if ok1 and ok2:
                shared_pairs += 1
            if a <= ma:
                a_side_pairs += 1
                if ok1 and ok2:
                    shared_a_pairs += 1
    pred = u3_product(z, gap)
    emp = (shared_pairs / pairs) if pairs else None
    emp_a = (shared_a_pairs / a_side_pairs) if a_side_pairs else None
    return {
        "x": x, "z": z, "gap": gap, "band_size": len(band),
        "pairs": pairs, "shared_pairs": shared_pairs,
        "candidate_pair_density": emp,
        "a_side_pairs": a_side_pairs, "shared_a_pairs": shared_a_pairs,
        "shared_cofactor_density": emp_a,
        "pred_density": pred,
        "gap_div3": (gap % 3 == 0),
        "exact_zero_expected": (gap % 3 != 0),
        "exact_zero_observed": (shared_pairs == 0 and shared_a_pairs == 0),
    }


def tail_shared_density(x, z, gap, rough=None, small=None):
    """The same three-point density in the sparse tail (W6).

    Over the tail-band moduli (``floor((x+g)/p) <= z``) the only cofactor
    is ``a = 1``, so the condition is ``p-g >= 1`` and ``p+g`` both
    z-rough.  The measured density must agree with :func:`u3_product` --
    the same constant that the third band produces (W6: the constant is
    band-independent).
    """
    x = int(x)
    z = int(z)
    gap = int(gap)
    if gap % 2 != 0:
        raise ValueError("gap must be even")
    if z < 3:
        raise ValueError("z must be >= 3")
    p1 = first_prime_above(z)
    if rough is None:
        small = small if small is not None else _small_primes(z)
        rough = z_rough_mask(x + gap + 2, small)
    num = 0
    den = 0
    lo = (x + gap) // (z + 1) + 1
    for q in base_primes(x):
        p = int(q)
        if p < lo:
            continue
        if p > x:
            break
        if gap % p == 0:
            continue
        den += 1
        if p - gap >= 1 and bool(rough[p - gap]) and bool(rough[p + gap]):
            num += 1
    pred = u3_product(z, gap)
    return {
        "x": x, "z": z, "gap": gap,
        "tail_primes": den, "shared": num,
        "emp_density": (num / den) if den else None,
        "pred_density": pred,
        "exact_zero_expected": (gap % 3 != 0),
        "exact_zero_observed": (num == 0),
    }


def additive_mirror_counterexample(x, z, gap):
    """A counterexample pair for the additive-mirror impossibility (W10).

    The multiplicative mirror identity ``Omega(p*a) = 1 + Omega(a)`` is
    what makes the class-A closed forms of the U/V/W lines possible: the
    parity label of ``u = p*a`` is *determined* by the layer of the
    cofactor ``a``.  The additive counterpart would be a rule determining
    the label ``lambda(u+g)`` from the label ``lambda(u)`` alone.

    W10 shows that no such rule exists.  The witness is a pair of
    survivors ``u != u'`` of ``S_z(x,g)`` with

        lambda(u) == lambda(u')   but   lambda(u+g) != lambda(u'+g).

    Any deterministic ``f : {0,1} -> {0,1}`` must map the common value to
    two different outputs, which is impossible; so the pair refutes the
    existence of ``f``.

    Note that ``u+g`` is z-rough whenever ``u`` is a survivor, but it need
    not itself be a survivor, so the partner label is read off the z-rough
    numbers rather than off the survivor set.

    The search returns the pair minimising ``max(u, u')``.
    """
    x = int(x)
    z = int(z)
    gap = int(gap)
    if gap % 2 != 0:
        raise ValueError("gap must be even")
    if z < 3:
        raise ValueError("z must be >= 3")
    zprimes = _small_primes(z)
    ps = _small_primes(max(z, int(math.isqrt(x + gap)) + 2))
    surv = [int(u) for u in z_rough_survivors(x, z, gap=gap)]
    lam = {}
    vals = [n for n in range(1, x + gap + 1)
            if all(n % q for q in zprimes)]
    om = omega_values(vals, ps)
    for n, o in zip(vals, om):
        lam[int(n)] = int(o) % 2
    best = None
    for u in surv:
        lu = lam.get(u)
        t = lam.get(u + gap)
        if lu is None or t is None:
            continue
        for v in range(1, u):
            if v not in lam or lam.get(v) != lu:
                continue
            tv = lam.get(v + gap)
            if tv is None or tv == t:
                continue
            cand = (u, v, lu, t, tv)
            if best is None or cand[0] < best[0]:
                best = cand
        if best is not None and u > best[0]:
            break
    if best is None:
        return {"x": x, "z": z, "gap": gap, "found": False, "pair": None}
    u, v, lu, t, tv = best
    return {
        "x": x, "z": z, "gap": gap, "found": True,
        "u": u, "u_prime": v,
        "lambda_u": lu, "lambda_u_plus_gap": t,
        "lambda_u_prime": lu, "lambda_u_prime_plus_gap": tv,
        "pair": [u, v],
    }


def semisparse_classify(x, z, gap, brute_check=True, density_check=True):
    """Closed-form classification of the whole third band.

    Returns a dict with

      ``band_size``        number of band moduli
      ``kinds``            counts of inactive / trivial / flat / separating
      ``w1_mismatches``    cofactor-spectrum mismatches (must be 0; W1)
      ``w2_mismatches``    layer closed form vs. survivor read-off (W2/W3)
      ``w3_mismatches``    ``n_A - 2*(I_{A,1} + n_{A,semi})`` mismatches
      ``closed_mismatches``  closed form vs. the S-line branch split
      ``shared_violations``   number of band moduli whose two branch
                             cofactor sets intersect; W5 requires this to
                             be **0** whenever ``3 not | g`` (a non-zero
                             value for ``3 | g`` is expected, not a
                             violation)
      ``lock_counts``      "Delta_A == n_A" vs "Delta_A < n_A" (W7/W8)
      ``lock_examples``    a few moduli where the lock still survives
      ``layer_census``     how many band moduli carry each class-A layer
      ``density``          the shared-cofactor density (W5) and the tail
                           cross-check (W6)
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
    band = [int(q) for q in third_band_primes(x, z, gap)]

    kinds = {"inactive": 0, "trivial": 0, "flat": 0, "separating": 0}
    flat_examples = []
    w1_mismatches = 0
    w2_mismatches = 0
    w3_mismatches = 0
    closed_mismatches = 0
    shared_violations = 0
    lock_equal = 0
    lock_strict = 0
    lock_examples = []
    layer_census = {}

    surv_lookup = par_lookup = None
    if brute_check:
        surv_lookup, par_lookup = _survivor_tables(x, z, gap)

    for p in band:
        v = semisparse_verdict(p, x, z, gap, rough=rough, omega=om, small=small)
        kinds[v["kind"]] += 1
        for L, c in v["n_by_layer"].items():
            layer_census[L] = layer_census.get(L, 0) + c
        if v["delta_A_closed"] != v["delta_A_brute"]:
            w2_mismatches += 1
        if v["user_formula"] != v["delta_A_brute"]:
            w3_mismatches += 1
        if v["xor_violation"]:
            shared_violations += 1
        if v["delta_A"] == v["n_A"]:
            lock_equal += 1
            if len(lock_examples) < 8:
                lock_examples.append({
                    "p": p, "n_A": v["n_A"], "delta_A": v["delta_A"],
                    "n_semi": v["n_semi"], "I_A": v["I_A"],
                    "mod3_case": v["mod3_case"],
                })
        elif v["delta_A"] < v["n_A"]:
            lock_strict += 1
        # W1: the cofactor spectrum of [1, m] must be {1} + primes + semiprimes
        spec = third_band_spectrum(v["m"], z, rough=rough, omega=om)
        if not spec["spectrum_matches"] or not spec["candidate_set_matches"]:
            w1_mismatches += 1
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

    out = {
        "x": x, "z": z, "gap": gap, "p1": p1,
        "band_size": len(band),
        "band_primes": band[:24],
        "kinds": kinds,
        "flat_examples": flat_examples,
        "w1_mismatches": w1_mismatches,
        "w2_mismatches": w2_mismatches,
        "w3_mismatches": w3_mismatches,
        "closed_mismatches": closed_mismatches,
        "shared_violations": shared_violations,
        "lock_counts": {"delta_A_eq_n_A": lock_equal,
                        "delta_A_lt_n_A": lock_strict},
        "lock_examples": lock_examples,
        "layer_census": layer_census,
    }
    if density_check:
        out["density"] = shared_density(x, z, gap, rough=rough, small=small)
        out["tail_density"] = tail_shared_density(x, z, gap, rough=rough,
                                                   small=small)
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


def brute_semisparse_classify(x, z, gap):
    """Independent check of the closed form, by the S-line measurement.

    This side uses the *global* Omega labelling of the survivors (trial
    division) and the branch split of ``cofactor.branch_split``; it shares
    no code path with :func:`semisparse_classify` beyond the shared tables
    ``z_rough_mask`` / ``omega_table``.
    """
    x = int(x)
    z = int(z)
    gap = int(gap)
    surv_lookup, par_lookup = _survivor_tables(x, z, gap)
    band = [int(q) for q in third_band_primes(x, z, gap)]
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
