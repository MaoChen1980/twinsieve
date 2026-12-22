# -*- coding: utf-8 -*-
"""Production line S -- the *cofactor closure* of the resolvability spectrum.

Why this module exists
-----------------------
Production line R made one thing precise: above the sieve level ``z`` the
resolvability spectrum is **not** a step function.  There are primes
``p > z`` that are *flat* -- the sieve data ``A_p`` on the two halves of the
Omega-parity labelling are equal -- so "enlarge the modulus range" does not
leave the parity blind spot.  R3 measured that such flat primes occur at the
same rate as a random fair-coin null.  But a *rate* is not a *mechanism*:
nothing in R says **why** a given prime is flat.

This module supplies the mechanism, and it does so by a change of
coordinate rather than by more statistics.

The cofactor map
----------------
Let ``S_z(x, g) = { u <= x : gcd(u(u+g), P(z)) = 1 }`` be the survivor set
(the same set as in ``resolvability``), and let ``p > z`` be prime.  The
survivors *hit* by ``p`` (i.e. ``p | u(u+g)``) fall into three classes:

    A :  p | u          (so u = p*a)                -- "inherited"
    B :  p | u + g      (so u + g = p*a)            -- "free"
    C :  p | u and p | u + g                        -- "overlapping"

Class C can only be non-empty when ``p | g``.  Note that ``g`` being *even*
does **not** imply ``p \nmid g`` for odd primes ``p > z``: with ``g = 10`` and
``z = 3`` the prime ``p = 5`` divides ``g``.  The three classes are
therefore kept separate, and the ``S2`` cancellation statement is asserted
only for primes with ``p \nmid g`` (where ``C`` is empty and the classes are
disjoint).

Both class A and class B are *cofactor problems*, i.e. problems of size
``~ x/p`` rather than ``x``:

    A_p(x, z, g)  = { a <= x/p     : a z-rough, p*a + g z-rough }   (class A)
    B_p(x, z, g)  = { a <= (x+g)/p : a z-rough, p*a - g z-rough }   (class B)

The Omega-parity content of class A is **inherited**: for ``u = p*a`` with
``u`` a survivor, ``a`` is z-rough and ``Omega`` counts prime factors *with
multiplicity*, so

    Omega(u) = Omega(p*a) = 1 + Omega(a)          (exactly, always)

Hence

    Omega(u) even   <=>   Omega(a) odd
    Omega(u) odd    <=>   Omega(a) even

so the class-A imbalance is the **mirror image** of the cofactor imbalance.
The class-B imbalance is *not* inherited: ``u = p*a - g`` has no
multiplicative relation to ``a``, so ``Omega(u)`` is genuinely new
information.

Consequences
------------
  S1  (cofactor mirror identity, exact)

           A_p^{A,even} = #{ a in A_p : Omega(a) odd }
           A_p^{A,odd}  = #{ a in A_p : Omega(a) even }

      i.e. the class-A imbalance is the *negative* of the cofactor
      imbalance.  An exact identity, not a fit; it holds for every prime
      ``p > z`` (independent of ``p | g``).

  S2  (flatness is a cancellation, not an absence)

      Write the imbalance of the hit set as ``Delta_p = Delta_A + Delta_B
      + Delta_C``.  For a flat prime (``Delta_p = 0``) and ``p \nmid g``
      (so ``Delta_C = 0``) the two disjoint classes must cancel exactly:

           Delta_p = Delta_A + Delta_B = 0   =>   Delta_B = -Delta_A.

      So a flat prime is not "the sieve sees nothing"; it is "the inherited
      part (class A) and the free part (class B) happen to have equal and
      opposite imbalance".  The inherited part is computable *before*
      looking at class B.

  S3  (two one-sided blind-spot certificates)

      Both certificates use only *cofactor-scale* data (problems of size
      ``~ x/p``) plus the hit counts -- no global Omega labelling is
      needed.

      (C1) magnitude certificate.  ``|Delta_B| <= n_B`` trivially, so

           |Delta_A| > n_B   =>   p is NOT flat.

      (C2) parity certificate.  ``Delta_A = even_A - odd_A`` and
      ``n_A = even_A + odd_A`` give ``Delta_A = n_A (mod 2)``, and likewise
      ``Delta_B = n_B (mod 2)``.  Hence

           Delta_p = Delta_A + Delta_B = n_A + n_B (mod 2),

      and a flat prime has ``Delta_p = 0``, so

           n_A + n_B odd   =>   p is NOT flat.

      C2 is remarkable because it uses *no parity information at all* -- only
      the number of survivors hit in each class.

  S4  (the mechanism of flatness, and the recursion law)

      Measured mechanism: the inherited class is **systematically biased**,
      not balanced.  Because the cofactor set is rich in primes, most
      cofactors ``a`` have ``Omega(a) = 1`` (odd), hence most class-A
      survivors have ``Omega(u) = 2`` (even): the class-A even rate is far
      above 1/2 and ``Delta_A > 0`` for essentially every prime.  The free
      class B, by contrast, is close to a fair coin.

      Consequently the flat primes are exactly the rare events in which the
      inherited bias is *small enough* for the free fluctuation to cancel it
      exactly.  The flat rate falls monotonically with ``|Delta_A|``.

      The recursion law: the whole sieve datum of a modulus ``p > z`` is
      determined by two problems of size ``~ x/p``:

        * ``n_A``, ``Delta_A`` come from the cofactor set ``A_p``;
        * ``n_B`` comes from the shifted cofactor set ``B_p``;
        * only ``Delta_B`` needs the global Omega labelling.

      So the coordinate of a modulus above ``z`` is governed by the
      spectrum at scale ``x/p``.  This is the structural reason behind R4's
      degeneration law (most moduli above ``z`` hit a single survivor).

Scope: x <= 10^7, gap even, single process.

Independent expectations
------------------------
Three independent paths are used, so that the identity checks are genuine
cross-checks rather than a program agreeing with itself:

  * the *observation* side computes ``Omega(u)`` on the survivors with the
    production tool ``leftover.omega_values`` (trial division);
  * the *prediction* side computes ``Omega(a)`` on the cofactor set with
    this module's independent implementation ``omega_table`` (a
    smallest-prime-factor table);
  * ``Omega(p*a) = 1 + Omega(a)`` is checked directly against
    ``omega_table`` evaluated at ``p*a``.

In addition the class counts are cross-checked against the cofactor-scale
recursion: ``n_A`` must equal ``|A_p|`` and ``n_B`` must equal ``|B_p|``,
computed by a different enumeration than the survivor-side branch split.

The two Omega implementations are cross-checked against each other in the
permanent test suite.
"""
import math

import numpy as np

from .leftover import omega_values, z_rough_survivors
from .sieve import base_primes


# ---------------------------------------------------------------------------
# primitives
# ---------------------------------------------------------------------------

def _primes_upto(z, extra=None):
    """Primes <= z (plus an optional extra upper bound)."""
    lim = int(z)
    if extra is not None:
        lim = max(lim, int(extra))
    return [int(p) for p in base_primes(lim)]


def smallest_prime_factors(limit):
    """Smallest prime factor of every integer in ``[2, limit]``.

    Independent of :func:`leftover.omega_values` (which uses trial
    division); used to build :func:`omega_table`.
    """
    limit = int(limit)
    if limit < 2:
        return np.zeros(limit + 1, dtype=np.int64)
    spf = np.arange(limit + 1, dtype=np.int64)
    for p in base_primes(int(math.isqrt(limit)) + 1):
        p = int(p)
        start = p * p
        if start > limit:
            break
        block = spf[start:limit + 1:p]
        np.minimum(block, p, out=block)
    return spf


def omega_table(limit):
    """``omega[n]`` = number of prime factors of ``n``, with multiplicity.

    Computed from :func:`smallest_prime_factors` by the recurrence
    ``omega(n) = 1 + omega(n / spf(n))``.  An implementation independent of
    the trial-division routine used on the survivor side.
    """
    limit = int(limit)
    spf = smallest_prime_factors(limit)
    om = np.zeros(limit + 1, dtype=np.int64)
    for n in range(2, limit + 1):
        om[n] = om[n // spf[n]] + 1
    return om


def z_rough_mask(limit, primes):
    """Boolean array ``ok[n]`` = True iff ``n`` has no prime factor <= z."""
    limit = int(limit)
    if limit < 1:
        return np.zeros(limit + 1, dtype=bool)
    ok = np.ones(limit + 1, dtype=bool)
    ok[0] = False
    for p in primes:
        p = int(p)
        if p < 2:
            continue
        if p <= limit:
            ok[p::p] = False
    return ok


def _sifted_candidates(lim, small, rough):
    """z-rough ``a`` in ``[1, lim]`` such that ``p*a + shift`` is z-rough."""
    ok = z_rough_mask(lim, small) if rough is None else rough[:lim + 1]
    cand = np.nonzero(ok)[0].astype(np.int64)
    return cand


def cofactor_set(x, z, p, gap=2, primes=None, rough=None):
    """The class-A cofactor set ``A_p(x, z, gap)`` (see the module docstring).

    ``a`` is in the set iff ``u = p*a`` is a survivor of the sieve by
    ``P(z)``: ``a`` is z-rough and ``p*a + gap`` is z-rough.  (The factor
    ``p`` itself is above ``z``, so ``u`` is z-rough iff ``a`` is.)

    Returned sorted, as a numpy int64 array.
    """
    x = int(x)
    z = int(z)
    p = int(p)
    gap = int(gap)
    if p <= z:
        raise ValueError("p must be above the sieve level z")
    lim = x // p
    if lim < 1:
        return np.zeros(0, dtype=np.int64)
    small = ([q for q in _primes_upto(z) if q <= z] if primes is None
             else [int(q) for q in primes])
    cand = _sifted_candidates(lim, small, rough)
    if cand.size == 0:
        return cand
    vals = p * cand + gap
    keep = np.ones(cand.size, dtype=bool)
    for q in small:
        q = int(q)
        if q < 2:
            continue
        keep &= (vals % q) != 0
    return cand[keep]


def shifted_cofactor_set(x, z, p, gap=2, primes=None, rough=None):
    """The class-B cofactor set ``B_p(x, z, gap)``.

    ``a`` is in the set iff ``u = p*a - gap`` is a survivor of the sieve by
    ``P(z)`` and ``u >= 1``: ``a`` is z-rough, ``p*a - gap`` is z-rough.
    (The other member ``u + gap = p*a`` is z-rough iff ``a`` is, because
    ``p > z``.)
    """
    x = int(x)
    z = int(z)
    p = int(p)
    gap = int(gap)
    if p <= z:
        raise ValueError("p must be above the sieve level z")
    lim = (x + gap) // p
    if lim < 1:
        return np.zeros(0, dtype=np.int64)
    small = ([q for q in _primes_upto(z) if q <= z] if primes is None
             else [int(q) for q in primes])
    cand = _sifted_candidates(lim, small, rough)
    if cand.size == 0:
        return cand
    vals = p * cand - gap
    vals = vals[vals >= 1]
    if vals.size == 0:
        return np.zeros(0, dtype=np.int64)
    keep = np.ones(vals.size, dtype=bool)
    for q in small:
        q = int(q)
        if q < 2:
            continue
        keep &= (vals % q) != 0
    vals = vals[keep]
    if vals.size == 0:
        return np.zeros(0, dtype=np.int64)
    # recover the cofactor index a for the surviving values
    a_idx = (vals + gap) // p
    return np.unique(a_idx).astype(np.int64)


def branch_split(x, surv_lookup, par_lookup, p, gap=2):
    """Split the survivors hit by ``p`` into the classes A / B / C.

    ``surv_lookup`` is a boolean array over ``[0, x]`` marking survivors;
    ``par_lookup`` is an int array over ``[0, x]`` holding the parity label
    of each survivor (``0`` even, ``1`` odd) and ``-1`` elsewhere.

    Class A: ``p | u``;  class B: ``p | u + gap``;  class C: both (only
    possible when ``p | gap``).  The three classes are counted separately
    and the overlap is reported explicitly.
    """
    x = int(x)
    p = int(p)
    gap = int(gap)
    par_lookup = np.asarray(par_lookup)

    ka = np.arange(1, x // p + 1, dtype=np.int64)
    ua = p * ka
    ua = ua[ua <= x]
    va = par_lookup[ua]

    kb = np.arange(1, (x + gap) // p + 1, dtype=np.int64)
    ub = p * kb - gap
    ub = ub[(ub >= 1) & (ub <= x)]
    vb = par_lookup[ub]

    out = {}
    for name, vals in (("A", va), ("B", vb)):
        n = int(np.count_nonzero(vals >= 0))
        e = int(np.count_nonzero(vals == 0))
        out["n_%s" % name] = n
        out["even_%s" % name] = e
        out["odd_%s" % name] = n - e
    set_a = set(int(u) for u in ua[va >= 0])
    set_b = set(int(u) for u in ub[vb >= 0])
    overlap = set_a & set_b
    out["overlap"] = len(overlap)
    out["n_C"] = len(overlap)
    if overlap:
        ov = np.array(sorted(overlap), dtype=np.int64)
        vo = par_lookup[ov]
        e = int(np.count_nonzero(vo == 0))
        out["even_C"] = e
        out["odd_C"] = len(overlap) - e
    else:
        out["even_C"] = 0
        out["odd_C"] = 0
    out["n_total"] = out["n_A"] + out["n_B"] - out["n_C"]
    out["even_total"] = out["even_A"] + out["even_B"] - out["even_C"]
    out["odd_total"] = out["odd_A"] + out["odd_B"] - out["odd_C"]
    return out


def blind_spot_certificate(x, z, p, gap=2, delta_A=None, n_A=None,
                            n_B=None, primes=None, rough=None):
    """The S3 certificate for one modulus ``p > z``.

    Returns a dict with the verdict

        "not-flat"  -- certified flat-impossible by C1 or C2
        "undetermined" -- neither certificate fires

    and the underlying numbers.  All inputs are of cofactor scale
    (``~ x/p``); no global Omega labelling is used.  ``delta_A``, ``n_A``
    and ``n_B`` may be supplied by the caller (e.g. from a previous
    computation); otherwise they are computed here from the cofactor sets.
    """
    x = int(x)
    z = int(z)
    p = int(p)
    gap = int(gap)
    if p <= z:
        raise ValueError("p must be above the sieve level z")
    small = ([q for q in _primes_upto(z) if q <= z] if primes is None
             else [int(q) for q in primes])
    if n_A is None or delta_A is None:
        cof = cofactor_set(x, z, p, gap, primes=small, rough=rough)
        om = omega_table(max(1, x // p))
        om_a = om[cof]
        n_A = int(cof.size)
        delta_A = int(np.count_nonzero(om_a % 2 == 0)
                      - np.count_nonzero(om_a % 2 == 1))
    if n_B is None:
        n_B = int(shifted_cofactor_set(x, z, p, gap, primes=small,
                                        rough=rough).size)
    c1 = abs(int(delta_A)) > int(n_B)
    c2 = (int(n_A) + int(n_B)) % 2 == 1
    # The cancellation argument behind C1/C2 needs the two branches to be
    # disjoint.  When p divides the gap the class-C overlap is non-empty and
    # delta_total is NOT delta_A + delta_B, so neither certificate may fire.
    overlaps = (gap % p) == 0
    return {
        "p": p, "x": x, "z": z, "gap": gap,
        "n_A": int(n_A), "n_B": int(n_B), "delta_A": int(delta_A),
        "p_divides_gap": bool(overlaps),
        "certificate_magnitude": bool(c1) and not overlaps,
        "certificate_parity": bool(c2) and not overlaps,
        "verdict": ("not-flat" if ((c1 or c2) and not overlaps)
                    else "undetermined"),
        "note": ("" if not overlaps else
                 "p divides the gap: the class-A / class-B branches overlap, "
                 "the cancellation argument does not apply and no verdict is "
                 "issued"),
    }


# ---------------------------------------------------------------------------
# the closure scan
# ---------------------------------------------------------------------------

def cofactor_closure(x, z, p_max=None, gap=2, label="omega"):
    """Scan the primes above ``z`` and measure the cofactor closure.

    For every prime ``p`` with ``z < p <= p_max`` the scan records

      * the observed class split of the sieve datum ``A_p`` (from the
        survivor set and the labelling),
      * the cofactor set ``A_p(x, z, gap)`` and its own Omega-parity split
        (computed independently of the survivor-side enumeration),
      * the exact identity check of S1,
      * the cancellation condition of S2 for the flat primes,
      * the two certificates of S3 and their precision/lift,
      * the recursion bookkeeping and the flat-rate-versus-``|Delta_A|``
        profile of S4.

    ``label`` is "omega" (Omega(u) mod 2) or "pair"
    (Omega(u)+Omega(u+gap) mod 2).  For "pair" the cofactor law applies to
    the *first* member only, so the identity is reported for "omega" and
    marked as not-applicable for "pair" -- the module does not silently
    pretend otherwise.

    Scope: x <= 10^7, single process.
    """
    x = int(x)
    z = int(z)
    gap = int(gap)
    surv = z_rough_survivors(x, z, gap=gap)
    ps = _primes_upto(z, int(math.isqrt(x + gap)) + 2)
    om_u = omega_values(surv, ps)
    if label == "omega":
        par = om_u % 2
    elif label == "pair":
        om_p = omega_values(surv + gap, ps)
        par = (om_u + om_p) % 2
    else:
        raise ValueError("label must be 'omega' or 'pair'")

    surv_lookup = np.zeros(x + 1, dtype=bool)
    surv_lookup[surv] = True
    par_lookup = np.full(x + 1, -1, dtype=np.int64)
    par_lookup[surv] = par

    om_tab = omega_table(x)

    lim = x if p_max is None else min(int(p_max), x)
    primes = [int(p) for p in base_primes(lim) if z < int(p) <= x]
    small = [q for q in ps if q <= z]
    # the coarsest cofactor problem is the one for the *smallest* prime above
    # z, so the z-rough mask must cover (x + gap) // primes[0].
    rough = z_rough_mask((x + gap) // primes[0] if primes else 1, small)

    records = []
    identity_violations = []
    multiplicativity_violations = []
    recursion_violations = []
    flat_checked = 0
    flat_cancellation_holds = 0
    flat_cancellation_violations = []
    sign_agreement = 0
    sign_compared = 0
    ratios = []
    overlapping = 0
    class_a_max_p = 0
    class_a_survivors = 0
    total_survivors_hit = 0
    a_even = a_odd = b_even = b_odd = 0
    c1_fires = 0
    c2_fires = 0
    either_fires = 0
    nontrivial = 0
    undet = 0
    undet_flat = 0

    for p in primes:
        br = branch_split(x, surv_lookup, par_lookup, p, gap)
        if br["n_total"] == 0:
            continue
        cof = cofactor_set(x, z, p, gap, primes=small, rough=rough)
        shifted = shifted_cofactor_set(x, z, p, gap, primes=small, rough=rough)
        rec = {"p": p, "n_total": br["n_total"],
               "n_A": br["n_A"], "even_A": br["even_A"], "odd_A": br["odd_A"],
               "n_B": br["n_B"], "even_B": br["even_B"], "odd_B": br["odd_B"],
               "n_C": br["n_C"], "even_C": br["even_C"], "odd_C": br["odd_C"],
               "even_total": br["even_total"], "odd_total": br["odd_total"],
               "p_divides_gap": (gap % p == 0)}
        rec["delta_A"] = rec["even_A"] - rec["odd_A"]
        rec["delta_B"] = rec["even_B"] - rec["odd_B"]
        rec["delta_C"] = rec["even_C"] - rec["odd_C"]
        rec["delta_total"] = rec["even_total"] - rec["odd_total"]
        rec["n_cofactors"] = int(cof.size)
        rec["n_shifted_cofactors"] = int(shifted.size)
        rec["overlap"] = br["overlap"]

        # recursion check: the class counts must agree with the
        # cofactor-scale problems.
        rec_ok = (rec["n_cofactors"] == rec["n_A"]
                  and rec["n_shifted_cofactors"] == rec["n_B"])
        rec["recursion_ok"] = bool(rec_ok)
        if not rec_ok:
            recursion_violations.append(rec)

        if label == "omega":
            om_a = om_tab[cof]
            pred_even_A = int(np.count_nonzero(om_a % 2 == 1))
            pred_odd_A = int(np.count_nonzero(om_a % 2 == 0))
            rec["cofactor_even"] = pred_odd_A
            rec["cofactor_odd"] = pred_even_A
            rec["pred_even_A"] = pred_even_A
            rec["pred_odd_A"] = pred_odd_A
            rec["cofactor_delta"] = pred_odd_A - pred_even_A
            ok = (pred_even_A == rec["even_A"] and pred_odd_A == rec["odd_A"])
            rec["identity_S1_holds"] = bool(ok)
            if not ok:
                identity_violations.append(rec)
            if cof.size:
                om_u_a = om_tab[p * cof]
                if not np.array_equal(om_u_a, om_a + 1):
                    multiplicativity_violations.append(p)
        else:
            rec["identity_S1_holds"] = None
            rec["note"] = "the cofactor law constrains Omega(u) = 1 + Omega(a); " \
                          "the 'pair' labelling mixes both members, so S1 is " \
                          "not applicable and is not asserted"

        if rec["overlap"]:
            overlapping += 1
            rec["kind"] = "overlapping"
        elif rec["n_total"] == 1:
            rec["kind"] = "trivial"
        elif rec["delta_total"] == 0:
            rec["kind"] = "flat"
            flat_checked += 1
            if rec["delta_B"] == -rec["delta_A"]:
                flat_cancellation_holds += 1
            else:
                flat_cancellation_violations.append({"p": p,
                                                      "delta_A": rec["delta_A"],
                                                      "delta_B": rec["delta_B"]})
        else:
            rec["kind"] = "separating"
            if rec["delta_A"] != 0 and rec["delta_total"] != 0:
                sign_compared += 1
                if (rec["delta_A"] > 0) == (rec["delta_total"] > 0):
                    sign_agreement += 1

        # S3 certificates.  The cancellation argument needs disjoint
        # branches, so a modulus dividing the gap never gets a verdict.
        c1 = abs(rec["delta_A"]) > rec["n_B"]
        c2 = (rec["n_A"] + rec["n_B"]) % 2 == 1
        if rec["overlap"]:
            c1 = False
            c2 = False
        rec["certificate_magnitude"] = bool(c1)
        rec["certificate_parity"] = bool(c2)
        rec["certificate_verdict"] = "not-flat" if (c1 or c2) else "undetermined"
        if rec["kind"] != "trivial":
            nontrivial += 1
            if c1:
                c1_fires += 1
            if c2:
                c2_fires += 1
            if c1 or c2:
                either_fires += 1
            else:
                undet += 1
                if rec["kind"] == "flat":
                    undet_flat += 1

        if rec["delta_total"] != 0 and rec["delta_A"] != 0:
            ratios.append(abs(rec["delta_A"]) / abs(rec["delta_total"]))

        if rec["n_A"] >= 2:
            class_a_max_p = p
        class_a_survivors += rec["n_A"]
        total_survivors_hit += rec["n_total"]
        a_even += rec["even_A"]
        a_odd += rec["odd_A"]
        b_even += rec["even_B"]
        b_odd += rec["odd_B"]
        records.append(rec)

    active = len(records)
    flat = sum(1 for r in records if r["kind"] == "flat")
    separating = sum(1 for r in records if r["kind"] == "separating")
    trivial = sum(1 for r in records if r["kind"] == "trivial")
    ratios_arr = np.array(ratios, dtype=float) if ratios else np.zeros(0)

    # S4: flat rate as a function of the inherited imbalance magnitude.
    dA = np.array([r["delta_A"] for r in records], dtype=float)
    is_flat = np.array([r["kind"] == "flat" for r in records], dtype=bool)
    is_nontriv = np.array([r["kind"] != "trivial" for r in records], dtype=bool)
    profile = []
    if active:
        qs = np.quantile(np.abs(dA), [1.0 / 3.0, 2.0 / 3.0])
        buckets = [("small", np.abs(dA) <= qs[0]),
                   ("mid", (np.abs(dA) > qs[0]) & (np.abs(dA) <= qs[1])),
                   ("large", np.abs(dA) > qs[1])]
        for name, m in buckets:
            n = int(m.sum())
            profile.append({
                "bucket": name, "n": n,
                "flat": int((m & is_flat).sum()),
                "flat_rate": (int((m & is_flat).sum()) / n) if n else 0.0,
                "mean_abs_delta_A": float(np.abs(dA[m]).mean()) if n else 0.0,
            })

    flat_nontriv = int((is_flat & is_nontriv).sum())
    baseline_rate = (flat_nontriv / nontrivial) if nontrivial else 0.0
    undet_rate = (undet_flat / undet) if undet else 0.0

    return {
        "x": x, "z": z, "gap": gap, "label": label,
        "survivors": int(surv.size),
        "primes_scanned": len(primes),
        "active_primes": active,
        "trivial": trivial, "separating": separating, "flat": flat,
        "overlapping": overlapping,
        "flat_rate": flat / active if active else 0.0,
        # S1 is only meaningful for the "omega" labelling: it constrains
        # Omega(u) = 1 + Omega(a) for a single member.  The "pair" labelling
        # mixes both members, so S1 is *not applicable* and must not be
        # reported as "checked".
        "identity_S1_checked": (len(identity_violations) == 0
                                if label == "omega" else None),
        "identity_S1_violations": identity_violations[:10],
        "identity_S1_note": ("" if label == "omega" else
                             "S1 constrains Omega(u) = 1 + Omega(a); the "
                             "'pair' labelling mixes both members, so S1 is "
                             "not applicable and is not asserted"),
        "multiplicativity_ok": len(multiplicativity_violations) == 0,
        "multiplicativity_violations": multiplicativity_violations[:10],
        "recursion_ok": len(recursion_violations) == 0,
        "recursion_violations": recursion_violations[:10],
        "flat_cancellation_checked": flat_checked,
        "flat_cancellation_holds": flat_cancellation_holds,
        "flat_cancellation_violations": flat_cancellation_violations[:10],
        "sign_agreement": sign_agreement,
        "sign_compared": sign_compared,
        "sign_agreement_rate": (sign_agreement / sign_compared)
        if sign_compared else 0.0,
        "inherited_ratio_median": float(np.median(ratios_arr)) if ratios_arr.size else 0.0,
        "inherited_ratio_mean": float(ratios_arr.mean()) if ratios_arr.size else 0.0,
        "inherited_ratio_n": int(ratios_arr.size),
        "class_a_even_rate": (a_even / (a_even + a_odd)) if (a_even + a_odd) else 0.0,
        "class_b_even_rate": (b_even / (b_even + b_odd)) if (b_even + b_odd) else 0.0,
        "certificate_C1_fires": c1_fires,
        "certificate_C2_fires": c2_fires,
        "certificate_either_fires": either_fires,
        "certificate_nontrivial": nontrivial,
        "certificate_undetermined": undet,
        "certificate_undetermined_flat": undet_flat,
        "certificate_undetermined_flat_rate": undet_rate,
        "certificate_baseline_flat_rate": baseline_rate,
        "certificate_lift": (undet_rate / baseline_rate) if baseline_rate else 0.0,
        "flat_rate_profile": profile,
        "class_a_max_p": class_a_max_p,
        "class_a_share": (class_a_survivors / total_survivors_hit)
        if total_survivors_hit else 0.0,
        "per_prime": records,
        "conclusion": "the parity content of class A is inherited from the "
                      "cofactor set at scale x/p (identity S1); flatness is an "
                      "exact cancellation between the inherited part and the "
                      "free part (S2); the inherited imbalance and the hit "
                      "counts give two one-sided certificates excluding "
                      "flatness (S3); the inherited class is systematically "
                      "even-biased, so flat primes are the rare events where "
                      "the free part cancels that bias exactly (S4)",
    }


def closure_summary(scan):
    """Condense a :func:`cofactor_closure` scan into the reported cells."""
    recs = scan["per_prime"]
    by_kind = {}
    for r in recs:
        by_kind.setdefault(r["kind"], []).append(r)
    flat = by_kind.get("flat", [])
    return {
        "x": scan["x"], "z": scan["z"], "gap": scan["gap"],
        "label": scan["label"],
        "survivors": scan["survivors"],
        "active_primes": scan["active_primes"],
        "trivial": scan["trivial"], "separating": scan["separating"],
        "flat": scan["flat"], "overlapping": scan["overlapping"],
        "flat_rate": scan["flat_rate"],
        "identity_S1_checked": scan["identity_S1_checked"],
        "multiplicativity_ok": scan["multiplicativity_ok"],
        "recursion_ok": scan["recursion_ok"],
        "flat_cancellation_checked": scan["flat_cancellation_checked"],
        "flat_cancellation_holds": scan["flat_cancellation_holds"],
        "sign_agreement_rate": scan["sign_agreement_rate"],
        "inherited_ratio_median": scan["inherited_ratio_median"],
        "inherited_ratio_mean": scan["inherited_ratio_mean"],
        "inherited_ratio_n": scan["inherited_ratio_n"],
        "class_a_even_rate": scan["class_a_even_rate"],
        "class_b_even_rate": scan["class_b_even_rate"],
        "certificate_C1_fires": scan["certificate_C1_fires"],
        "certificate_C2_fires": scan["certificate_C2_fires"],
        "certificate_either_fires": scan["certificate_either_fires"],
        "certificate_nontrivial": scan["certificate_nontrivial"],
        "certificate_undetermined": scan["certificate_undetermined"],
        "certificate_undetermined_flat_rate": scan["certificate_undetermined_flat_rate"],
        "certificate_baseline_flat_rate": scan["certificate_baseline_flat_rate"],
        "certificate_lift": scan["certificate_lift"],
        "flat_rate_profile": scan["flat_rate_profile"],
        "class_a_max_p": scan["class_a_max_p"],
        "class_a_share": scan["class_a_share"],
        "flat_examples": [
            {"p": r["p"], "n_total": r["n_total"], "delta_A": r["delta_A"],
             "delta_B": r["delta_B"], "n_B": r["n_B"],
             "n_cofactors": r["n_cofactors"]}
            for r in flat[:12]
        ],
    }
