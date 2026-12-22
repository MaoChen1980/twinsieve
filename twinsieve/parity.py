# -*- coding: utf-8 -*-
"""Parity-barrier layer (production line J).

First-principles restatement
----------------------------
The classical parity barrier says: a sieve cannot tell whether a surviving
number is a prime (Omega = 1, odd) or a product of two primes (Omega = 2,
even).  This module turns that sentence into a *machine-checkable* statement
and quantifies the surviving parity structure.

(S1) Sieve blindness (formal).  Fix an even gap g, a candidate set U (the
     integers not divisible by 2 or 3), a sieving prime set P(z) and a level
     D.  The sieve's data are the counts

         A_d = #{ u in U : d | u(u+g) },   d | P(z),  d <= D.

     For every such d, every survivor s in
     S = { u in U : gcd(u(u+g), P(z)) = 1 }  satisfies  d | s(s+g);
     hence A_d(S) = 0 and A_d(U) = A_d(U \\ S).  The data therefore encode only
     the *removed* elements.  The parity labelling of the survivors is free:
     label every survivor "even Omega" in one world and "odd Omega" in
     another -- the data vectors are identical.  Consequently no function of
     the sieve data determines the parity of Omega over the survivors.
     This holds for every z and every D: blindness is a property of the
     *shape* of the data, not of its size.

(S2) Level invariance.  Enlarging D while staying inside the reachable
     moduli {d : d | P(z), d <= D} leaves (S1) untouched.  So "raise the level
     of distribution" cannot remove the parity blind spot.  This is the
     structural companion of the numeric barrier table in REPORT section 3.2.

(S3) The parity split of the survivors (exact, model-free).  The survivors
     split into an odd-Omega part (which contains every prime) and an
     even-Omega part (semiprimes and above).  By (S1) the sieve data cannot
     tell the two apart, so the even-Omega share -- the *size of the blind
     spot* -- is a first-class quantity:

         parity_leak(z) = #{ survivors with even Omega } / |S|.

     A Poisson model for z-rough integers (standard Sathe-Selberg type
     model -- an external fact) predicts a parity imbalance exp(-2*lambda)
     with lambda = log(log x / log z).  This project uses that model as a
     *reference* whose parity fidelity is measured, never as an oracle: the
     comparison is differential (single z-rough integers vs the
     twin-conditioned survivor set).  See ledger group J for the measured
     deviation and its scope.

(S4) The 2/theta law (external, primary source).  Lichtman, *A modification of
     the linear sieve, and the count of twin primes*, ANT 19:1 (2025),
     arXiv:2109.02851v2, section 1.1: "if one proves level of distribution
     x^{theta-eps} then one immediately obtains pi_2(x)/Pi(x) <= 2/theta".
     Since theta <= 1 always, the pure level-of-distribution route yields a
     constant >= 2, while HL predicts the constant 1.  The module carries the
     historical pi_2/Pi constants published in the same paper and checks
     constant <= 2/theta for every entry whose level is documented.

Provenance: ledger group J (docs/REPORT.md).
"""
import hashlib
import math

import numpy as np

from .leftover import (_base_residue, _ensure_primes, omega_values,
                        z_rough_survivors)
from .sieve import base_primes

__all__ = [
    "rough_poisson_mean",
    "poisson_parity_imbalance",
    "poisson_parity_imbalance_series",
    "pair_parity_prediction",
    "rough_numbers",
    "rough_parity_split",
    "parity_split",
    "mask_divisible",
    "reachable_moduli",
    "sieve_blindness_audit",
    "blindness_invariance",
    "theta_law_rows",
    "theta_law_bound",
    "LIGHTMAN_P2_CHRONOLOGY",
]

# Historical pi_2(x)/Pi(x) upper-bound constants, primary source:
#   Jared Duker Lichtman, "A modification of the linear sieve, and the count
#   of twin primes", Algebra & Number Theory 19:1 (2025), doi:10.2140/ant.2025.19.1
#   (arXiv:2109.02851v2), chronology table in section 1.1.
# `level_theta` is filled ONLY where that paper documents the level used;
# otherwise None (gap: the level of those entries is not established here).
LIGHTMAN_P2_CHRONOLOGY = [
    {"year": 1919, "author": "Brun", "bound": None, "level_theta": None,
     "note": "O(1)"},
    {"year": 1947, "author": "Selberg", "bound": 8.0, "level_theta": None,
     "note": ""},
    {"year": 1964, "author": "Pan", "bound": 6.0, "level_theta": None,
     "note": ""},
    {"year": 1966, "author": "Bombieri-Davenport", "bound": 4.0,
     "level_theta": 0.5, "note": "BV + standard sieve, level x^(1/2-eps)"},
    {"year": 1978, "author": "Chen", "bound": 3.9171, "level_theta": None,
     "note": "switching principle"},
    {"year": 1983, "author": "Fouvry-Iwaniec", "bound": 3.7777,
     "level_theta": None, "note": "= 34/9"},
    {"year": 1984, "author": "Fouvry", "bound": 3.7647, "level_theta": None,
     "note": "= 64/17"},
    {"year": 1986, "author": "Bombieri-Friedlander-Iwaniec", "bound": 3.5,
     "level_theta": 4.0 / 7.0, "note": "level x^(4/7-eps)"},
    {"year": 1986, "author": "Fouvry-Grupp", "bound": 3.454, "level_theta": None,
     "note": ""},
    {"year": 1990, "author": "Wu", "bound": 3.418, "level_theta": None,
     "note": ""},
    {"year": 2003, "author": "Cai-Lu", "bound": 3.406, "level_theta": None,
     "note": ""},
    {"year": 2004, "author": "Wu", "bound": 3.39951, "level_theta": None,
     "note": "previous record before Lichtman 2025"},
    {"year": 2025, "author": "Lichtman", "bound": 3.29956,
     "level_theta": 10.0 / 17.0,
     "note": "level x^(10/17-eps); Theorem 1.2 of the paper"},
]

# HL constant of the conjectural asymptotic: pi_2(x) ~ 1 * Pi(x).
HL_CONSTANT = 1.0


def rough_poisson_mean(x: int, z: int) -> float:
    """Mean of the Poisson reference model for Omega of a z-rough integer.

    lambda = log(log x / log z).  For x = 10^7, z = 100 this is exactly
    log(3.5) because log(10^7)/log(100) = 7/2.
    """
    x = int(x)
    z = int(z)
    if x < 3 or z < 3:
        raise ValueError("x and z must be >= 3")
    if z > x:
        raise ValueError("z must not exceed x")
    ratio = math.log(x) / math.log(z)
    if ratio <= 1.0:
        raise ValueError("need z < x")
    return math.log(ratio)


def poisson_parity_imbalance(mu: float) -> float:
    """P(even) - P(odd) for a Poisson(mu) variable == exp(-2*mu)."""
    mu = float(mu)
    if mu < 0.0:
        raise ValueError("mu must be >= 0")
    return math.exp(-2.0 * mu)


def poisson_parity_imbalance_series(mu: float, terms: int = 200) -> float:
    """Direct alternating-series evaluation of P(even) - P(odd).

    Independent of the closed form; used as an oracle for the closed form.
    """
    mu = float(mu)
    if mu < 0.0:
        raise ValueError("mu must be >= 0")
    term = math.exp(-mu)
    total = term
    for k in range(1, int(terms)):
        term *= mu / k
        total += term * ((-1.0) ** k)
    return total


def pair_parity_prediction(x: int, z: int, gap: int = 2) -> dict:
    """Poisson reference model for the parity split.

    Reference only: every value here comes from the standard model, not from
    a measurement.  The model is used as a yardstick whose fidelity this
    project measures, never as an oracle.
    """
    lam = rough_poisson_mean(x, z)
    return {
        "x": int(x),
        "z": int(z),
        "gap": int(gap),
        "lam": lam,
        "mu_single": lam,
        "mu_pair_sum": 2.0 * lam,
        "single_imbalance": poisson_parity_imbalance(lam),
        "pair_imbalance": poisson_parity_imbalance(2.0 * lam),
        "model": "Poisson(Sathe-Selberg type) reference for z-rough "
                 "integers (external standard result); a pair is treated as "
                 "two independent rough numbers",
    }


def rough_numbers(x: int, z: int, primes=None) -> np.ndarray:
    """All z-rough integers in [1, x], i.e. gcd(m, P(z)) = 1 (1 included)."""
    x = int(x)
    z = int(z)
    if x < 1:
        return np.zeros(0, dtype=np.int64)
    if z < 3:
        raise ValueError("z must be >= 3")
    primes = _ensure_primes(primes, z)
    ok = np.ones(x + 1, dtype=bool)
    for q in primes:
        if q > z:
            break
        ok[q::q] = False
    ok[0] = False
    return np.nonzero(ok)[0].astype(np.int64)


def rough_parity_split(x: int, z: int, primes=None) -> dict:
    """Parity split of the *single* z-rough integers (unconditioned).

    This is the reference population of the Poisson model; the twin
    survivor set (see :func:`parity_split`) is the conditioned one.  The
    difference between the two is what the differential measurement in the
    J ledger compares.
    """
    x = int(x)
    z = int(z)
    vals = rough_numbers(x, z, primes)
    n = int(vals.size)
    if n == 0:
        return {"x": x, "z": z, "survivors": 0}
    ps = base_primes(int(math.isqrt(x)) + 2)
    om = omega_values(vals, ps)
    even = int(np.count_nonzero(om % 2 == 0))
    odd = n - even
    pred = pair_parity_prediction(x, z)
    imb = (even - odd) / n
    se = 1.0 / math.sqrt(n)
    return {
        "x": x,
        "z": z,
        "population": "single z-rough integers",
        "count": n,
        "omega_even": even,
        "omega_odd": odd,
        "measured_imbalance": imb,
        "predicted_imbalance": pred["single_imbalance"],
        "lam": pred["lam"],
        "model_valid": bool(int(z) * int(z) < x),
        "null_se": se,
        "null_z": imb / se,
        "model_z": ((imb - pred["single_imbalance"]) / se
                    if int(z) * int(z) < x else None),
        "omega_class_counts": {
            str(a): int(np.count_nonzero(om == a)) for a in range(0, 7)
        },
    }


def parity_split(x: int, z: int, gap: int = 2, primes=None) -> dict:
    """Measure the parity split of the z-rough twin survivors.

    Exact integer arithmetic only; the Poisson reference appears as a
    yardstick (see module docstring S3), never as the definition of the
    expected value.
    """
    x = int(x)
    z = int(z)
    gap = int(gap)
    surv = z_rough_survivors(x, z, primes=primes, gap=gap)
    n = int(surv.size)
    if n == 0:
        return {"x": x, "z": z, "gap": gap, "survivors": 0}
    ps = base_primes(int(math.isqrt(x + gap)) + 2)
    om1 = omega_values(surv, ps)
    om2 = omega_values(surv + gap, ps)
    s1 = om1 + om2
    n_even1 = int(np.count_nonzero(om1 % 2 == 0))
    n_odd1 = n - n_even1
    n_even_sum = int(np.count_nonzero(s1 % 2 == 0))
    n_odd_sum = n - n_even_sum
    pred = pair_parity_prediction(x, z, gap)
    # The Poisson reference model is a Sathe-Selberg type approximation,
    # valid while z < sqrt(x).  For z >= sqrt(x) every survivor is prime,
    # so the model is structurally wrong there (not merely inaccurate) and
    # the model comparison is reported as not applicable.
    model_valid = bool(int(z) * int(z) < x)
    se = 1.0 / math.sqrt(n)
    imb1 = (n_even1 - n_odd1) / n
    imbs = (n_even_sum - n_odd_sum) / n
    return {
        "x": x,
        "z": z,
        "gap": gap,
        "survivors": n,
        "omega_n_even": n_even1,
        "omega_n_odd": n_odd1,
        "omega_sum_even": n_even_sum,
        "omega_sum_odd": n_odd_sum,
        "measured_single_imbalance": imb1,
        "measured_pair_imbalance": imbs,
        "predicted_single_imbalance": pred["single_imbalance"],
        "predicted_pair_imbalance": pred["pair_imbalance"],
        "lam": pred["lam"],
        "model_valid": model_valid,
        "parity_leak_even": n_even1 / n,
        "prime_share": int(np.count_nonzero(om1 == 1)) / n,
        "null_se": se,
        "null_z_single": imb1 / se,
        "null_z_pair": imbs / se,
        "model_z_single": ((imb1 - pred["single_imbalance"]) / se
                           if model_valid else None),
        "model_z_pair": ((imbs - pred["pair_imbalance"]) / se
                         if model_valid else None),
        "omega_class_counts": {
            str(a): int(np.count_nonzero(om1 == a)) for a in range(1, 7)
        },
        "prime_pairs_omega11": int(np.count_nonzero((om1 == 1) & (om2 == 1))),
    }


def mask_divisible(values, d: int, gap: int, primes_of_d=None) -> np.ndarray:
    """Boolean mask: does d | u*(u+gap) hold for each u?

    The rule is per prime: for every p | d we need
    (u = 0 mod p) or (u = -gap mod p).  This is an AND over the primes of d.
    It is NOT the same as "u = 0 or -gap mod d" (that shortcut is wrong for
    composite d) and it is NOT "d | u or d | u+gap" (also wrong).
    """
    values = np.asarray(values, dtype=np.int64)
    d = int(d)
    gap = int(gap)
    if d <= 0:
        raise ValueError("d must be positive")
    if primes_of_d is None:
        primes_of_d = [p for p in base_primes(d) if d % p == 0]
    mask = np.ones(values.size, dtype=bool)
    for p in primes_of_d:
        p = int(p)
        if p < 2:
            continue
        r = values % p
        mask &= (r == 0) | (r == ((p - gap) % p))
    return mask


def reachable_moduli(z: int, D: int, gap: int = 2) -> list:
    """All squarefree d | P(z) with d <= D (the moduli the sieve can reach).

    d is squarefree by construction (P(z) is a product of distinct primes).
    """
    z = int(z)
    D = int(D)
    if z < 2 or D < 1:
        return []
    primes = [int(p) for p in base_primes(z)]
    out = []

    def _rec(idx, val, facs):
        # increasing prime order => every prime appears at most once, so d
        # is squarefree by construction
        for i in range(idx, len(primes)):
            nv = val * primes[i]
            if nv > D:
                break
            facs2 = facs + (primes[i],)
            out.append((nv, facs2))
            _rec(i + 1, nv, facs2)

    _rec(0, 1, ())
    out.sort()
    return out


def _digest(values) -> str:
    """sha256 over a sequence of ints -- a compact witness for long vectors."""
    h = hashlib.sha256()
    for v in values:
        h.update(b"%d," % int(v))
    return h.hexdigest()


def parity_flag(data_even, data_odd) -> bool:
    """Does the sieve data separate the two parity labellings?

    Computed from the two data vectors -- never hard-coded.  The positive
    control lives in tests/test_parity.py: equal vectors give False,
    different vectors give True.  Without such a control a hard-coded
    ``False`` would be observationally equivalent inside the sieve (for
    d | P(z) the survivor data is identically zero), so the certificate
    could not tell a real computation from a constant.
    """
    return bool(list(data_even) != list(data_odd))


def sieve_blindness_audit(x: int, z: int, D: int, gap: int = 2,
                          extended_primes: int = 10) -> dict:
    """Machine-checkable certificate of the sieve's parity blindness.

    Sieve data -- the only thing a sieve of level D observes:

        A_d = #{ u in U : d | u(u+gap) },   d | P(z),  d <= D.

    Three facts are *computed* here (nothing is asserted):

    (a) Survivor blindness.  A survivor s satisfies
        gcd(s(s+gap), P(z)) = 1, so no reachable modulus d | P(z) divides any
        survivor: the sieve data restricted to the survivors are identically
        zero.  The data encode only the *removed* elements.

    (b) Parity blindness inside the reachable moduli.  Split the survivors
        into their even-Omega part and their odd-Omega part (exact, by trial
        division) and compute the sieve data separately on each part.  The two
        vectors are identical -- both zero -- so no function of the sieve data
        tells the even-Omega survivors from the odd-Omega ones: the parity
        labelling of the survivors is free.  ``parity_determined`` is
        *computed* from that comparison, never hard-coded.

    (c) Sharpness -- the barrier is exactly the sieving limit.  Repeat (b)
        with moduli that carry a prime above z (the primes in (z, x]).  Such a
        modulus does divide survivors, and the even/odd vectors then differ:
        as soon as a modulus has a prime factor above z, the parity of the
        survivors becomes visible.  This is the boundary law of the J line:
        sieve blindness holds exactly for moduli built from primes <= z.

    Scope: x <= 10^7, gap in {2, 4}, single process.
    """
    x = int(x)
    z = int(z)
    D = int(D)
    gap = int(gap)
    r0 = _base_residue(gap)
    universe = np.arange(r0 if r0 > 0 else 6, x + 1, 6, dtype=np.int64)
    survivors = z_rough_survivors(x, z, gap=gap)
    if survivors.size:
        ps = base_primes(int(math.isqrt(x + gap)) + 2)
        om = omega_values(survivors, ps)
    else:
        om = np.zeros(0, dtype=np.int32)
    even_mask = (om % 2 == 0)
    surv_even = survivors[even_mask]
    surv_odd = survivors[~even_mask]

    mods = reachable_moduli(z, D, gap)
    data_u = []
    data_s = []
    data_even = []
    data_odd = []
    violations = []
    for d, facs in mods:
        mask_u = mask_divisible(universe, d, gap, facs)
        mask_s = mask_divisible(survivors, d, gap, facs)
        au = int(np.count_nonzero(mask_u))
        as_ = int(np.count_nonzero(mask_s))
        data_u.append(au)
        data_s.append(as_)
        if as_ != 0:
            violations.append({"d": int(d), "count": as_})
        data_even.append(int(np.count_nonzero(
            mask_divisible(surv_even, d, gap, facs))))
        data_odd.append(int(np.count_nonzero(
            mask_divisible(surv_odd, d, gap, facs))))

    # (c) extended moduli: primes above z -- outside the sieve's reach.
    ext = []
    if extended_primes > 0:
        # primes strictly above z, up to x: grow the sieve range until enough
        # primes above z are available (the first bound is a guess, not a cap)
        bound = max(int(z) + 1, 64)
        while True:
            cand = [int(p) for p in base_primes(bound)
                    if int(p) > z and int(p) <= x]
            if len(cand) >= int(extended_primes) or bound > int(x):
                ext = cand[:int(extended_primes)]
                break
            bound = min(int(x), bound * 4)
    ext_even = []
    ext_odd = []
    for p in ext:
        facs = [p]
        ext_even.append(int(np.count_nonzero(
            mask_divisible(surv_even, p, gap, facs))))
        ext_odd.append(int(np.count_nonzero(
            mask_divisible(surv_odd, p, gap, facs))))
    separating = [int(p) for p, a, b in zip(ext, ext_even, ext_odd) if a != b]

    parity_determined = parity_flag(data_even, data_odd)
    return {
        "x": x,
        "z": z,
        "D": D,
        "gap": gap,
        "universe_size": int(universe.size),
        "survivors": int(survivors.size),
        "survivors_even_omega": int(surv_even.size),
        "survivors_odd_omega": int(surv_odd.size),
        "moduli_count": len(mods),
        "max_modulus": mods[-1][0] if mods else 0,
        "survivor_data_all_zero": len(violations) == 0,
        "violations": violations,
        "parity_determined": bool(parity_determined),
        "witness": {
            "H_even": {"label": "even-Omega survivors carry the sieve data",
                       "data_digest": _digest(data_even),
                       "data_len": len(data_even),
                       "data_sum": int(sum(data_even)),
                       "data_head": data_even[:16]},
            "H_odd": {"label": "odd-Omega survivors carry the sieve data",
                      "data_digest": _digest(data_odd),
                      "data_len": len(data_odd),
                      "data_sum": int(sum(data_odd)),
                      "data_head": data_odd[:16]},
            "data_vectors_identical": data_even == data_odd,
            "universe_data_digest": _digest(data_u),
            "survivor_data_digest": _digest(data_s),
        },
        "sharpness": {
            "extended_moduli": ext,
            "extended_even": ext_even,
            "extended_odd": ext_odd,
            "parity_separating_moduli": separating,
            "parity_separating_count": len(separating),
            "parity_determined_beyond_z": parity_flag(ext_even, ext_odd),
            "law": "sieve blindness holds exactly for moduli whose prime "
                   "factors are all <= z; a modulus with a prime factor > z "
                   "separates the parity of the survivors",
        },
        "statement": "the sieve data (A_d for d | P(z), d <= D) cannot "
                     "determine the parity of Omega over the survivors",
    }


def blindness_invariance(x: int, z: int, D_list, gap: int = 2) -> dict:
    """Run the audit over several levels D; the verdict must not change."""
    rows = []
    for D in D_list:
        a = sieve_blindness_audit(x, z, D, gap)
        rows.append({
            "D": int(D),
            "moduli_count": a["moduli_count"],
            "max_modulus": a["max_modulus"],
            "survivor_data_all_zero": a["survivor_data_all_zero"],
            "parity_determined": a["parity_determined"],
            "data_vectors_identical": a["witness"]["data_vectors_identical"],
        })
    return {
        "x": int(x),
        "z": int(z),
        "gap": int(gap),
        "rows": rows,
        "level_invariant": all(r["parity_determined"] is False for r in rows),
    }


def theta_law_bound(theta: float) -> float:
    """2/theta -- the constant forced by a level of distribution x^theta."""
    theta = float(theta)
    if theta <= 0.0 or theta > 1.0:
        raise ValueError("theta must lie in (0, 1]")
    return 2.0 / theta


def theta_law_rows() -> list:
    """Cross-check the historical pi_2/Pi constants against the 2/theta law."""
    rows = []
    for e in LIGHTMAN_P2_CHRONOLOGY:
        theta = e["level_theta"]
        bound = e["bound"]
        pred = theta_law_bound(theta) if theta else None
        holds = None
        if pred is not None and bound is not None:
            holds = bool(bound <= pred + 1e-12)
        rows.append({
            "year": e["year"],
            "author": e["author"],
            "bound": bound,
            "level_theta": theta,
            "law_predicted_constant": pred,
            "holds": holds,
            "note": e["note"],
        })
    return rows
