# -*- coding: utf-8 -*-
"""Production line R -- the *resolvability spectrum* (the meta-structure).

Why this module exists
-----------------------
Every production line of this project answers the same question in a
different coordinate:

    *can an observation family F distinguish two labelings lambda of the
    same objects?*

    J line : F = {A_d : d | P(z), d <= D}   (sieve data of the reachable
             moduli), lambda = the Omega-parity labelling of the survivors.
    C line : F = {the sifting functional X applied to a weight sequence},
             lambda = "parity-like" sequences (the classical parity
             problem: X cannot tell an even-Omega-like sequence from an
             odd-Omega-like one).
    E / M2 : F = {nu_q : the residue cover of a k-tuple at prime q},
             lambda = admissibility of the k-tuple.

This module makes that shared coordinate explicit, computable and
testable, so that a result found in one line can be read as a cell of the
same table.

Definitions
-----------
For a labelling lambda = (A, B) of a set U and an observation family
F = {f_1, ..., f_m} (non-negative integer-valued),

    R(F, lambda) = 1   if some i has f_i(A) != f_i(B)      (separable)
    R(F, lambda) = 0   otherwise                            (blind)

and the graded variant used throughout this project,

    sep(F, lambda) = max_i |f_i(A) - f_i(B)| / max(f_i(A) + f_i(B), 1)

which is 0 exactly when the family is blind to that labelling.

The zero theorem (proved, then machine-checked)
-----------------------------------------------
Let S_z(x, g) = { u <= x : gcd(u(u+g), P(z)) = 1 } be the survivor set and
let d > 1 be squarefree with every prime factor <= z.  If u in S_z and
d | u(u+g), then some prime p | d divides u(u+g); but p <= z and
gcd(u(u+g), P(z)) = 1 says no prime <= z divides u(u+g).  Contradiction.
Hence

    A_d|_{S_z} = 0   for every d with all prime factors <= z,

*independently of the labelling*.  So every labelling of the survivors is
blind to the level-D sieve family: R(F_level, lambda) = 0 for **every**
lambda, not only for the Omega-parity labelling.  This is the J1
certificate generalised from one labelling to all of them.

The grey zone (a correction to the J-line boundary law)
------------------------------------------------------
The converse of the zero theorem -- "a modulus carrying a prime factor
> z always separates the parity of the survivors" -- is **false**:
``grey_zone_scan`` exhibits primes p > z with A_p(even) = A_p(odd) > 0.
So the boundary is not a step: beyond z the resolvability spectrum has
three regions

    (i)   trivial separating   (the modulus hits exactly one survivor),
    (ii)  non-trivial separating (hits >= 2 survivors, the two halves
                                  differ),
    (iii) flat / blind         (hits >= 2 survivors, the two halves are
                                  equal)   <-- the intermediate state.

Region (iii) is what makes "just enlarge the modulus range" an
unsound recipe for leaving the parity blind spot.

Scope: x <= 10^7, gap in {2, 4}, single process.
"""
import math

import numpy as np

from .leftover import (_base_residue, omega_values, z_rough_survivors)
from .parity import mask_divisible, reachable_moduli
from .sieve import base_primes

# ---------------------------------------------------------------------------
# The meta-structure as data: where each production line sits in the shared
# coordinate (observation family x labelling).  Kept here (not only in the
# report) so that the cross-line claims are checkable data, not prose.
# ---------------------------------------------------------------------------

LINE_COORDINATES = {
    "J": {
        "observation_family": "sieve data A_d for d | P(z), d <= D",
        "labelling": "Omega-parity of the survivors",
        "question": "does the sieve data determine the parity labelling?",
        "known_answer": "no -- the zero theorem (R(F_level, lambda) = 0 "
                        "for every lambda)",
        "sources": "own proof (this module's docstring); machine-checked by "
                   "tests/test_resolvability.py",
    },
    "C": {
        "observation_family": "sifting functional X(weights)",
        "labelling": "parity-like weight sequences",
        "question": "does X separate an even-Omega-like sequence from an "
                    "odd-Omega-like one?",
        "known_answer": "no -- the classical parity problem; the obstacle "
                        "is quantified by the beta_2 sifting limits "
                        "(4.26645 DHR, 4.516 Lambda^2 Lambda^-)",
        "sources": "external: Booker-Browning 2016, doi:10.19086/da.732 "
                   "(beta_2 = 4.26645... for the DHR sieve); Franze, "
                   "arXiv:1012.3809v1 (beta_2 = 4.516 for the "
                   "Lambda^2 Lambda^- sieve); the parity problem itself is "
                   "classical (Selberg 1947; Diamond-Halberstam)",
    },
    "E/M2": {
        "observation_family": "residue cover nu_q of a k-tuple",
        "labelling": "admissibility of the k-tuple",
        "question": "does nu_q < q certify admissibility?",
        "known_answer": "yes -- and the margin rho_q = (q - nu_q)/q is "
                        "graded, which is the M2 refinement of the binary "
                        "admissibility test",
        "sources": "own derivation (production line M2); the admissibility "
                   "criterion itself is standard (a k-tuple is admissible "
                   "iff it does not cover every residue class mod some "
                   "prime)",
    },
}


# ---------------------------------------------------------------------------
# primitives
# ---------------------------------------------------------------------------

def resolvability(data_a, data_b):
    """Separability of two measurement vectors.

    Returns the binary verdict (the R of the meta-structure) plus the
    graded index used for reporting.  ``data_a`` / ``data_b`` are the
    measurement vectors computed on the two halves of a labelling.

    Nothing here is hard-coded: the verdict is read off the vectors.
    """
    a = [int(v) for v in data_a]
    b = [int(v) for v in data_b]
    if len(a) != len(b):
        raise ValueError("measurement vectors must have the same length")
    if not a:
        return {"separates": False, "index": 0.0, "max_abs_diff": 0,
                "n_measurements": 0}
    diffs = [abs(x - y) for x, y in zip(a, b)]
    sums = [x + y for x, y in zip(a, b)]
    idx = 0.0
    for d, s in zip(diffs, sums):
        r = d / s if s > 0 else 0.0
        if r > idx:
            idx = r
    return {
        "separates": bool(any(d > 0 for d in diffs)),
        "index": idx,
        "max_abs_diff": int(max(diffs)),
        "n_measurements": len(a),
    }


def label_split(survivors, primes_sqrt, gap=2, kind="omega"):
    """Split a survivor set into the two halves of a labelling.

    kind = "omega"  : Omega(u) mod 2                (the J-line channel)
    kind = "pair"   : (Omega(u)+Omega(u+gap)) mod 2
    kind = "omega3" : Omega(u) mod 3 (three-way; the first two classes
                      are used as the bipartition, the third is reported)
    """
    surv = np.asarray(survivors, dtype=np.int64)
    if surv.size == 0:
        return {"even": surv, "odd": surv, "rest": surv, "counts": {}}
    om_u = omega_values(surv, primes_sqrt)
    if kind == "omega":
        key = om_u % 2
        rest = np.zeros(0, dtype=np.int64)
    elif kind == "pair":
        om_p = omega_values(surv + gap, primes_sqrt)
        key = (om_u + om_p) % 2
        rest = np.zeros(0, dtype=np.int64)
    elif kind == "omega3":
        key = om_u % 3
        rest = surv[key == 2]
    else:
        raise ValueError("unknown labelling kind: %r" % (kind,))
    even = surv[key == 0]
    odd = surv[key == 1]
    return {
        "even": even,
        "odd": odd,
        "rest": rest,
        "counts": {"even": int(even.size), "odd": int(odd.size),
                   "rest": int(rest.size)},
    }


def survivor_lookup(survivors, x):
    """Boolean lookup table over [0, x] marking the survivors."""
    is_surv = np.zeros(int(x) + 1, dtype=bool)
    is_surv[np.asarray(survivors, dtype=np.int64)] = True
    return is_surv


# ---------------------------------------------------------------------------
# the zero theorem -- proof in the module docstring, machine check here
# ---------------------------------------------------------------------------

def zero_theorem_check(x, z, D, gap=2):
    """Machine check of the zero theorem.

    For every reachable modulus d | P(z) (d <= D) the sieve data
    restricted to the survivors must be identically zero -- for *every*
    labelling, because zero is zero.  The check also records the universe
    data (which are generally non-zero), so that a reader can see the
    difference between "the sieve saw nothing here" and "the sieve saw
    nothing because the data are zero everywhere".

    Expected values are independent of this module: the survivor set comes
    from the sieve primitive, and the divisibility counts are plain
    integer tallies of ``d | u(u+gap)``.
    """
    x = int(x)
    z = int(z)
    D = int(D)
    gap = int(gap)
    surv = z_rough_survivors(x, z, gap=gap)
    r0 = _base_residue(gap)
    universe = np.arange(r0 if r0 > 0 else 6, x + 1, 6, dtype=np.int64)
    mods = reachable_moduli(z, D, gap)
    nonzero_on_survivors = []
    nonzero_on_universe = 0
    for d, facs in mods:
        a_s = int(np.count_nonzero(mask_divisible(surv, d, gap, facs)))
        a_u = int(np.count_nonzero(mask_divisible(universe, d, gap, facs)))
        if a_s != 0:
            nonzero_on_survivors.append({"d": int(d), "count": a_s})
        if a_u != 0:
            nonzero_on_universe += 1
    return {
        "x": x, "z": z, "D": D, "gap": gap,
        "moduli_count": len(mods),
        "survivors": int(surv.size),
        "universe_size": int(universe.size),
        "survivor_data_all_zero": len(nonzero_on_survivors) == 0,
        "violations": nonzero_on_survivors,
        "universe_moduli_with_nonzero_data": nonzero_on_universe,
        "theorem": "for every d with all prime factors <= z, A_d vanishes "
                   "on the survivor set -- hence R(F_level, lambda) = 0 "
                   "for every labelling lambda",
    }


# ---------------------------------------------------------------------------
# the grey zone -- the correction to the J-line boundary law
# ---------------------------------------------------------------------------

def _balance_null(n):
    """P(exactly balanced | n fair-coin draws) = C(n, n/2) / 2^n (n even)."""
    n = int(n)
    if n % 2 == 1:
        return 0.0
    if n == 0:
        return 0.0
    return math.exp(math.lgamma(n + 1) - 2.0 * math.lgamma(n / 2.0 + 1.0)
                     - n * math.log(2.0))


def grey_zone_scan(x, z, gap=2, p_max=None, label="omega"):
    """Scan the primes above z and classify them by resolvability.

    For each prime p with z < p <= x the module computes

        n       = #{ u in survivors : p | u(u+gap) }
        even/odd= the split of those by the labelling
        A/B     = the same split restricted to the branch p | u and to
                  the branch p | u+gap

    and classifies p as

        "trivial"     n == 1  (necessarily separating)
        "separating"  n >= 2 and even != odd
        "flat"        n >= 2 and even == odd     <-- intermediate state

    The count of flat primes is compared against the random-parity null
    expectation sum_p C(n_p, n_p/2) / 2^(n_p): under a fair-coin parity
    the flat rate is a function of the n-profile alone, so this is a
    calibrated yardstick, not a self-referential one.

    Scope: x <= 10^7, single process.
    """
    x = int(x)
    z = int(z)
    gap = int(gap)
    surv = z_rough_survivors(x, z, gap=gap)
    ps = base_primes(int(math.isqrt(x + gap)) + 2)
    if label == "pair":
        om_u = omega_values(surv, ps)
        om_p = omega_values(surv + gap, ps)
        par = (om_u + om_p) % 2
    elif label == "omega":
        par = omega_values(surv, ps) % 2
    else:
        raise ValueError("label must be 'omega' or 'pair'")
    is_surv = survivor_lookup(surv, x)
    # value -> position in ``surv`` (so that a label vector can be indexed
    # by survivor *value* without assuming the two coincide)
    pos = np.full(int(x) + 1, -1, dtype=np.int64)
    pos[surv] = np.arange(surv.size, dtype=np.int64)
    lim = x if p_max is None else min(int(p_max), x)
    primes = [int(p) for p in base_primes(lim) if z < int(p) <= x]

    per_prime = []
    trivial = separating = flat = 0
    null_exp = 0.0
    a_even = a_odd = b_even = b_odd = 0
    a_primes = b_primes = 0
    for p in primes:
        cand = np.concatenate([np.arange(p, x + 1, p, dtype=np.int64),
                               np.arange(p - gap, x + 1 - gap, p,
                                         dtype=np.int64)])
        sel = cand[is_surv[cand]]
        if sel.size == 0:
            continue
        n = int(sel.size)
        pr = par[pos[sel]]
        e = int(np.count_nonzero(pr == 0))
        o = n - e
        if n == 1:
            kind = "trivial"
            trivial += 1
        elif e == o:
            kind = "flat"
            flat += 1
        else:
            kind = "separating"
            separating += 1
        null_exp += _balance_null(n)
        ba = (sel % p == 0)
        bb = ~ba
        if ba.any():
            a_primes += 1
            ea = int(np.count_nonzero(pr[ba] == 0))
            a_even += ea
            a_odd += int(ba.sum()) - ea
        if bb.any():
            b_primes += 1
            eb = int(np.count_nonzero(pr[bb] == 0))
            b_even += eb
            b_odd += int(bb.sum()) - eb
        per_prime.append({"p": p, "n": n, "even": e, "odd": o, "kind": kind})
    active = trivial + separating + flat
    return {
        "x": x, "z": z, "gap": gap, "label": label,
        "survivors": int(surv.size),
        "primes_scanned": len(primes),
        "active_primes": active,
        "trivial": trivial,
        "separating": separating,
        "flat": flat,
        "flat_rate": flat / active if active else 0.0,
        "trivial_rate": trivial / active if active else 0.0,
        "null_random_parity_expectation": null_exp,
        "branch_A": {"primes": a_primes, "even": a_even, "odd": a_odd,
                     "even_rate": (a_even / (a_even + a_odd))
                     if (a_even + a_odd) else 0.0},
        "branch_B": {"primes": b_primes, "even": b_even, "odd": b_odd,
                     "even_rate": (b_even / (b_even + b_odd))
                     if (b_even + b_odd) else 0.0},
        "flat_examples": [r for r in per_prime if r["kind"] == "flat"][:12],
        "per_prime": per_prime,
        "conclusion": "the converse of the zero theorem fails: a modulus "
                      "carrying a prime factor above z can still be blind "
                      "to the labelling",
    }


# ---------------------------------------------------------------------------
# the spectrum and the acceptance criterion for parity-breaking proposals
# ---------------------------------------------------------------------------

def resolvability_profile(x, z, D, gap=2, labels=("omega", "pair"),
                           extended=20):
    """The resolvability spectrum: one row per labelling, one column per
    observation family.

    Columns:
      "level"    -- the reachable sieve data A_d (d | P(z), d <= D)
      "extended" -- the first ``extended`` primes above z

    Every entry is a resolvability verdict computed from the vectors.
    """
    x = int(x)
    z = int(z)
    D = int(D)
    gap = int(gap)
    surv = z_rough_survivors(x, z, gap=gap)
    ps = base_primes(int(math.isqrt(x + gap)) + 2)
    mods = reachable_moduli(z, D, gap)
    ext = [int(p) for p in base_primes(max(z + 1, 64))
           if z < int(p) <= x][:int(extended)]
    rows = {}
    for lab in labels:
        halves = label_split(surv, ps, gap=gap, kind=lab)
        even, odd = halves["even"], halves["odd"]
        level_a = [int(np.count_nonzero(mask_divisible(even, d, gap, facs)))
                   for d, facs in mods]
        level_o = [int(np.count_nonzero(mask_divisible(odd, d, gap, facs)))
                   for d, facs in mods]
        ext_a = [int(np.count_nonzero(mask_divisible(even, p, gap, [p])))
                 for p in ext]
        ext_o = [int(np.count_nonzero(mask_divisible(odd, p, gap, [p])))
                 for p in ext]
        rows[lab] = {
            "label_counts": halves["counts"],
            "level": resolvability(level_a, level_o),
            "extended": resolvability(ext_a, ext_o),
            "extended_flat_primes": [p for p, a, b in zip(ext, ext_a, ext_o)
                                     if a == b and (a > 0 or b > 0)],
        }
    return {"x": x, "z": z, "D": D, "gap": gap,
            "level_moduli": len(mods), "extended_moduli": ext,
            "rows": rows,
            "coordinates": LINE_COORDINATES}


def parity_breaking_acceptance(separating, flat, null_expectation,
                               active=None, trivial=0):
    """Acceptance criterion for a candidate parity-breaking observation
    family.

    Counting convention (must match ``grey_zone_scan``):

      * ``separating`` -- moduli that separate the labelling with at least
        two hits (``n >= 2`` and even != odd).  These are the *non-trivial*
        separators; moduli that hit a single survivor are counted as
        ``trivial`` and are NOT allowed to satisfy condition (3), because a
        single hit separates trivially for every labelling.
      * ``flat``      -- moduli with ``n >= 2`` and even == odd (the grey
        zone).
      * ``trivial``  -- moduli with ``n == 1``.

    A candidate must
      (1) separate on a strictly positive share of the measured moduli,
      (2) have a flat rate that is not worse than the random-parity null
          (otherwise the separation is not informative), and
      (3) actually contain at least one non-trivial separating modulus.

    The criterion is deliberately mechanical: a parity-breaking proposal
    that cannot produce a passing certificate on this axis has not
    demonstrated anything on this axis.
    """
    separating = int(separating)
    flat = int(flat)
    trivial = int(trivial)
    if active is None:
        active = separating + flat + trivial
    active = int(active)
    flat_rate = flat / active if active else 0.0
    null_rate = (null_expectation / active) if active else 0.0
    checks = {
        "separates_some": separating > 0,
        "flat_rate_not_worse_than_null": flat_rate <= null_rate + 1e-12,
        "has_nontrivial_separating": separating > 0,
    }
    return {
        "separating": separating,
        "flat": flat,
        "trivial": trivial,
        "active": active,
        "flat_rate": flat_rate,
        "null_flat_rate": null_rate,
        "checks": checks,
        "verdict": "PASS" if all(checks.values()) else "FAIL",
        "note": "this is a *necessary* condition on this axis only; "
                "passing it is not a proof of anything",
    }
