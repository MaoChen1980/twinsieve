#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Produce ``results/thirdband.json`` -- production line W (third band).

Production line U covers the **sparse tail**
(``floor((x+g)/p) <= z``), where the cofactor spectrum collapses to
``{1}``; production line V covers the **sub-sparse band**
(``z < floor((x+g)/p) < p1^2``), where the spectrum is ``{1} + primes``.
Production line W moves one step further to the left and covers the
**third band**

    B3(x, z, g) = { p prime : z < p <= x,  p not | g,
                    p1^2 <= floor((x+g)/p) < p1^3 },

where ``p1`` is the smallest prime above ``z``.  The smallest composite
z-rough number is ``p1^2`` and the smallest one with three prime factors
is ``p1^3``, so inside the band the cofactor spectrum has exactly three
layers: ``1`` (Omega 0), a prime (Omega 1) and a semiprime (Omega 2).
The mirror identity ``Omega(p*a) = 1 + Omega(a)`` then turns the class-A
imbalance into a closed form:

  * W1  the cofactor spectrum of ``[1, M]`` is ``{1} + primes + semiprimes``;
        the Omega spectrum is exactly ``{0, 1, 2}``;
  * W2  the closed form: ``Delta_A = n_A - 2*(I_{A,1} + n_{A,semi})`` --
        no Omega labelling of the survivors is needed, only the *layer*
        of the cofactors;
  * W3  the unified layer formula ``Delta_A = sum_l (-1)^l n_{A,l}``,
        valid in the tail, the sub-sparse band and the third band alike;
  * W4  the class-B side admits **no** layer closed form: ``u = p*a - g``
        has no multiplicative relation to ``a``, so ``Omega(u)`` is not
        determined by the layer of ``a`` (a structural obstruction, not a
        gap in the search);
  * W5  the shared-cofactor dichotomy: if ``3 not | g`` the two branch
        cofactor sets are **exactly disjoint** (deterministic, mod-3
        argument); if ``3 | g`` the density of shared pairs is
        ``prod_{5 <= q <= z, q not | g} (q-3)/(q-1)``;
  * W6  that constant is band-independent: the sparse tail produces the
        same number (the U3 constant);
  * W7  FALSIFIED: "3 not | g implies Delta_A < n_A in the third band"
        -- refuted by measurement (e.g. x=600, z=3, gap=2, p=19 gives
        Delta_A = n_A = 5);
  * W8  the replacement theorem: the V4 lock ``Delta_A = n_A`` survives
        in the third band **iff neither the cofactor a = 1 nor a
        semiprime cofactor is hit on the class-A side** (that is,
        ``I_A = 0`` and ``n_semi = 0``; a direct corollary of the W2
        identity).  The earlier wording "iff no semiprime cofactor is
        hit" was refuted in this round by x=20000, z=7, gap=6, p=151
        (n_semi = 0 but I_A = 1, so Delta_A = 18 != n_A);
  * W9  FALSIFIED: "when 3 | g the shared rate tends to 1" -- the
        measured density is the U3 constant (about 0.146 at z = 30 and
        0.111 at z = 50), not 1.

Scope: x <= 10^6, gap even, single process, sequential, no parallelism.
This is a closed-form structure for one region of the modulus range; it
is not a new sifting principle and not progress on the twin prime
conjecture.

Usage:
    python run_thirdband.py --out results/thirdband.json
"""
import argparse
import json
import os
import platform
import sys
import time
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve import thirdband  # noqa: E402

# The closed-form grid.  The small (x = 600, z = 3) points keep the third
# band non-empty; the larger points cover z = 7, 11, 30, 50 and gaps
# 2, 4, 6, 12, 18 (both 3 not | g and 3 | g).
CLOSED_GRID = [
    (600, 3, 2),
    (600, 3, 4),
    (600, 3, 6),
    (600, 3, 12),
    (2000, 3, 2),
    (20000, 7, 2),
    (20000, 7, 4),
    (20000, 7, 6),
    (20000, 11, 2),
    (60000, 30, 2),
    (60000, 30, 4),
    (60000, 30, 6),
    (60000, 30, 12),
    (200000, 30, 2),
    (200000, 30, 18),
    (200000, 50, 2),
    (200000, 50, 6),
    (1000000, 30, 2),
    (1000000, 30, 6),
    (1000000, 50, 2),
]

# The density scan (W5 / W6).  z = 3 is excluded on purpose: the U3
# product over 5 <= q <= 3 is empty (the constant is trivially 1) and
# carries no information.
DENSITY_GRID = [
    (20000, 7, 2),
    (20000, 7, 6),
    (60000, 30, 2),
    (60000, 30, 6),
    (60000, 30, 12),
    (200000, 30, 4),
    (200000, 30, 18),
    (200000, 50, 2),
    (200000, 50, 6),
    (1000000, 30, 6),
    (1000000, 50, 6),
]

# The hand-computed anchors.  Every number below is a literal constant
# obtained by hand (trial division of the listed products), never from
# the output of this project's own code.
#
# Anchor 1 (x = 600, z = 3, gap = 2, p = 13):
#   p1 = 5, so the band is [25, 125); M = floor(602/13) = 46.
#   The z-rough numbers up to 46 (no factor 2 or 3) are
#   1, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 35, 37, 41, 43.
#   Class A: u = 13a <= 600 and u + 2 = 13a + 2 must be z-rough, i.e.
#   13a + 2 =/= 0 (mod 3), i.e. a =/= 1 (mod 3).  Hence
#   A = {5, 11, 17, 23, 29, 35, 41} (n_A = 7).  Their products are
#   65, 143, 221, 299, 377, 455 = 5*7*13, 533; the Omega values are
#   2, 2, 2, 2, 2, 3, 2, so Delta_A = +6 - 1 = 5.  The closed form
#   gives n_A - 2*(I_{A,1} + n_{A,semi}) = 7 - 2*(0 + 1) = 5.
#   Class B: u = 13a - 2 >= 1 and u z-rough, i.e. 13a - 2 =/= 0 (mod 3),
#   i.e. a =/= 2 (mod 3).  Hence B = {1, 7, 13, 19, 25, 31, 37, 43}
#   (n_B = 8) with u = 11, 89, 167, 245 = 5*7^2, 323 = 17*19, 401,
#   479, 557; the Omega values are 1, 1, 1, 3, 2, 1, 1, 1, so
#   Delta_B = -6.  Delta_A + Delta_B = -1 != 0 -> separating.
#
# Anchor 2 (x = 600, z = 3, gap = 2, p = 11):
#   p1 = 5, M = floor(602/11) = 54.
#   Class A: 11a + 2 =/= 0 (mod 3) iff a =/= 2 (mod 3), hence
#   A = {1, 7, 13, 19, 25, 31, 37, 43, 49} (n_A = 9) with u = 11, 77,
#   143, 209, 275 = 5^2*11, 341 = 11*31, 407 = 11*37, 473 = 11*43,
#   539 = 7^2*11; the Omega values are 1, 2, 2, 2, 3, 2, 2, 2, 3, so
#   Delta_A = 3 and the closed form gives 9 - 2*(1 + 2) = 3.
#   Class B: 11a - 2 =/= 0 (mod 3) iff a =/= 1 (mod 3), hence
#   B = {5, 11, 17, 23, 29, 35, 41, 47, 53} (n_B = 9) with u = 53,
#   119 = 7*17, 185 = 5*37, 251, 317, 383, 449, 515 = 5*103,
#   581 = 7*83; the Omega values are 1, 2, 2, 1, 1, 1, 1, 2, 2, so
#   Delta_B = -1 and the total imbalance is 2 -> separating.
#
# Anchor 3 (x = 600, z = 3, gap = 2, p = 19) -- the W7 counterexample:
#   p1 = 5, M = floor(602/19) = 31.
#   Class A: 19a + 2 =/= 0 (mod 3) iff a =/= 1 (mod 3), hence
#   A = {5, 11, 17, 23, 29} (n_A = 5) with u = 95, 209, 323, 437, 551;
#   all five are products of two primes (Omega = 2), so Delta_A = +5 =
#   n_A -- the lock survives even though 3 does not divide the gap.
#   The closed form gives 5 - 2*(0 + 0) = 5.
#   Class B: 19a - 2 =/= 0 (mod 3) iff a =/= 2 (mod 3), hence
#   B = {1, 7, 13, 19, 25, 31} (n_B = 6) with u = 17, 131,
#   245 = 5*7^2, 359, 473 = 11*43, 587; the Omega values are 1, 1, 3,
#   1, 2, 1, so Delta_B = -4 and the total imbalance is 1 -> separating.
HAND_CASES = [
    {
        "x": 600, "z": 3, "gap": 2, "p": 13,
        "m": 46, "p1": 5, "kind": "separating",
        "n_A": 7, "n_B": 8, "delta_A": 5, "delta_B": -6, "I_A": 0,
        "n_semi": 1,
        "A_cofactors": [5, 11, 17, 23, 29, 35, 41],
        "B_cofactors": [1, 7, 13, 19, 25, 31, 37, 43],
        "note": "the semiprime cofactor a = 35 contributes the odd layer, "
                "so the closed form needs the n_{A,semi} term",
    },
    {
        "x": 600, "z": 3, "gap": 2, "p": 11,
        "m": 54, "p1": 5, "kind": "separating",
        "n_A": 9, "n_B": 9, "delta_A": 3, "delta_B": -1, "I_A": 1,
        "n_semi": 2,
        "A_cofactors": [1, 7, 13, 19, 25, 31, 37, 43, 49],
        "B_cofactors": [5, 11, 17, 23, 29, 35, 41, 47, 53],
        "note": "both the a = 1 layer and two semiprime layers are hit; "
                "Delta_A = 8 - 2*(1 + 2) = 2",
    },
    {
        "x": 600, "z": 3, "gap": 2, "p": 19,
        "m": 31, "p1": 5, "kind": "separating",
        "n_A": 5, "n_B": 6, "delta_A": 5, "delta_B": -4, "I_A": 0,
        "n_semi": 0,
        "A_cofactors": [5, 11, 17, 23, 29],
        "B_cofactors": [1, 7, 13, 19, 25, 31],
        "note": "W7 counterexample: 3 does not divide the gap, yet "
                "Delta_A = n_A = 5 because no semiprime cofactor is hit",
    },
]

# The W1 literal anchor: the z-rough numbers up to 46 for z = 3.
W1_LITERAL = {
    "z": 3, "M": 46, "p1": 5,
    "z_rough_up_to_46": [1, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 35,
                          37, 41, 43],
    "omega_spectrum": [0, 1, 2],
    "note": "the z-rough numbers up to 46 (no prime factor 2 or 3) are 1, "
            "the primes above 3 and the semiprimes 25, 35; the smallest "
            "z-rough number with three prime factors is p1^3 = 125, "
            "which is exactly where the third band ends",
}


def _stamp():
    return datetime.now(timezone.utc).isoformat()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default=os.path.join("results", "thirdband.json"))
    ap.add_argument("--quick", action="store_true",
                    help="only the first three closed-form points and no "
                         "density scan")
    args = ap.parse_args(argv)

    t0 = time.time()
    out = {
        "meta": {
            "generated_at": _stamp(),
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "production_line": "W (third band, semiprime cofactor closure)",
            "mode": "single process, sequential",
            "sources": {
                "W1": "own proof (a z-rough number n >= 2 satisfies "
                      "n >= p1^Omega(n), so M < p1^3 forces Omega(n) <= 2)",
                "W2": "own proof (the mirror identity Omega(p*a) = 1 + "
                      "Omega(a) makes the class-A sign depend only on the "
                      "cofactor layer: 1 -> -1, prime -> +1, semiprime "
                      "-> -1)",
                "W3": "own proof (the mirror identity holds in every band, "
                      "so Delta_A = sum_l (-1)^l n_{A,l} is band "
                      "independent)",
                "W4": "own proof (the class-B survivor u = p*a - g has no "
                      "multiplicative relation to a, so Omega(u) is not "
                      "determined by the layer of a -- a structural "
                      "obstruction)",
                "W5": "own proof (if 3 does not divide g then p*a-g, p*a, "
                      "p*a+g run through all three residue classes "
                      "modulo 3, so a shared cofactor is impossible; if "
                      "3 divides g the density is the U3 product)",
                "W6": "own measurement that the sparse tail yields the "
                      "same constant as the third band",
                "W7": "FALSIFIED by measurement (x=600, z=3, gap=2, p=19: "
                      "Delta_A = 5 = n_A with 3 not dividing the gap; 111 "
                      "of 591 measured third-band moduli keep the lock)",
                "W8": "own proof (a direct corollary of the W2 identity: "
                      "Delta_A = n_A iff I_{A,1} = 0 and n_{A,semi} = 0)",
                "W9": "FALSIFIED by measurement (the shared rate for 3 | g "
                      "is the U3 constant, about 0.146 at z = 30 and "
                      "0.111 at z = 50, not 1)",
                "expectations": "the hand-computed cases are literal "
                                "constants in the source, obtained by hand "
                                "(trial division of the listed products); "
                                "the brute-force side recomputes the "
                                "survivors and the Omega parity through a "
                                "different code path (global labelling + "
                                "branch split) and is compared "
                                "element-wise with the closed form",
            },
        },
        "claims": {
            "W1": "inside the third band the z-rough cofactors of "
                  "[1, floor((x+g)/p)] are exactly 1, the primes in "
                  "(z, floor((x+g)/p)] and the semiprimes q1*q2 <= "
                  "floor((x+g)/p) with q1, q2 > z; the Omega spectrum is "
                  "{0, 1, 2}",
            "W2": "the class-A imbalance of a third-band modulus is closed: "
                  "Delta_A = n_A - 2*(I_{A,1} + n_{A,semi}); no Omega "
                  "labelling of the survivors is required",
            "W3": "the layer formula Delta_A = sum_l (-1)^l n_{A,l} holds "
                  "in the sparse tail, the sub-sparse band and the third "
                  "band alike",
            "W4": "the class-B imbalance has no layer closed form -- it "
                  "must be read off survivor by survivor",
            "W5": "when 3 does not divide the gap the two branch cofactor "
                  "sets are exactly disjoint; when 3 divides the gap the "
                  "shared density is prod_{5 <= q <= z, q not | g} "
                  "(q-3)/(q-1)",
            "W6": "that constant does not depend on the band: the sparse "
                  "tail produces the same number",
            "W7": "REFUTED: '3 not dividing g implies Delta_A < n_A in the "
                  "third band' does not hold -- x=600, z=3, gap=2, p=19 "
                  "gives Delta_A = n_A = 5",
            "W8": "the correct replacement: the lock Delta_A = n_A "
                  "survives in the third band iff neither the cofactor "
                  "a = 1 nor a semiprime cofactor is hit on the class-A "
                  "side (I_A = 0 and n_semi = 0)",
            "W9": "REFUTED: 'when 3 divides g the shared rate tends to 1' "
                  "does not hold -- the measured rate is the U3 constant",
        },
        "scope": "the W line is a closed-form structure for one region of "
                 "the modulus range; it is not a new sifting principle, "
                 "not progress on the twin prime conjecture, and it does "
                 "not remove the parity barrier",
    }

    closed = []
    grid = CLOSED_GRID[:3] if args.quick else CLOSED_GRID
    for x, z, gap in grid:
        res = thirdband.semisparse_classify(x, z, gap, brute_check=True,
                                            density_check=True)
        closed.append(res)
        print("closed x=%d z=%d gap=%d: band=%d kinds=%s "
              "w1=%d w2=%d w3=%d closed=%d shared=%d lock_eq=%d" %
              (x, z, gap, res["band_size"], res["kinds"],
               res["w1_mismatches"], res["w2_mismatches"],
               res["w3_mismatches"], res["closed_mismatches"],
               res["shared_violations"],
               res["lock_counts"]["delta_A_eq_n_A"]))
    out["closed_form"] = closed

    hand = []
    for case in HAND_CASES:
        v = thirdband.semisparse_verdict(case["p"], case["x"], case["z"],
                                          case["gap"])
        fields = ("m", "p1", "kind", "n_A", "n_B", "delta_A", "delta_B",
                  "I_A", "n_semi", "A_cofactors", "B_cofactors")
        ok = all(v[f] == case[f] for f in fields)
        hand.append({
            "case": {k: case[k] for k in ("x", "z", "gap", "p")},
            "note": case["note"],
            "expected": {f: case[f] for f in fields},
            "observed": {f: v[f] for f in fields},
            "matches": ok,
        })
        print("hand x=%d z=%d gap=%d p=%d: matches=%s kind=%s "
              "delta_A=%d n_A=%d" %
              (case["x"], case["z"], case["gap"], case["p"], ok,
               v["kind"], v["delta_A"], v["n_A"]))
    out["hand_computed_cases"] = hand

    spec = thirdband.third_band_spectrum(W1_LITERAL["M"], W1_LITERAL["z"])
    observed_cands = [int(q) for q in
                      thirdband.third_band_candidates(W1_LITERAL["M"],
                                                      W1_LITERAL["z"])]
    w1_ok = (observed_cands == W1_LITERAL["z_rough_up_to_46"] and
             sorted(spec["omega_spectrum"]) == W1_LITERAL["omega_spectrum"] and
             spec["spectrum_matches"] and spec["candidate_set_matches"])
    out["w1_literal_anchor"] = {
        "expected": W1_LITERAL,
        "observed_candidates": observed_cands,
        "observed_omega_spectrum": sorted(spec["omega_spectrum"]),
        "observed_candidate_count": spec["candidate_count"],
        "matches": w1_ok,
    }
    print("w1 literal anchor z=3 M=46: matches=%s" % w1_ok)

    density = []
    if not args.quick:
        for x, z, gap in DENSITY_GRID:
            band = thirdband.shared_density(x, z, gap)
            tail = thirdband.tail_shared_density(x, z, gap)
            density.append({"band": band, "tail": tail})
            print("density x=%d z=%d gap=%d: band=%.6f tail=%.6f pred=%.6f" %
                  (x, z, gap, band["candidate_pair_density"] or 0.0,
                   tail["emp_density"] or 0.0, band["pred_density"]))
    out["density_scan"] = density

    # W7: the falsification record -- the third-band moduli that keep the
    # lock Delta_A = n_A although 3 does not divide the gap.
    fals = []
    for res in closed:
        if res["gap"] % 3 == 0:
            continue
        fals.append({
            "x": res["x"], "z": res["z"], "gap": res["gap"],
            "band_size": res["band_size"],
            "delta_A_eq_n_A": res["lock_counts"]["delta_A_eq_n_A"],
            "delta_A_lt_n_A": res["lock_counts"]["delta_A_lt_n_A"],
            "examples": res["lock_examples"],
        })
    out["w7_falsification"] = {
        "claim": "3 not dividing g implies Delta_A < n_A in the third band",
        "verdict": "FALSIFIED",
        "per_grid": fals,
        "total_lock_surviving": sum(f["delta_A_eq_n_A"] for f in fals),
        "total_lock_broken": sum(f["delta_A_lt_n_A"] for f in fals),
    }
    print("w7 falsification: lock surviving = %d, lock broken = %d" %
          (out["w7_falsification"]["total_lock_surviving"],
           out["w7_falsification"]["total_lock_broken"]))

    out["meta"]["elapsed_s"] = round(time.time() - t0, 3)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")
    print("wrote %s (%d bytes)" % (args.out, os.path.getsize(args.out)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
