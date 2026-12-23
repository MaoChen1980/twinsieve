#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Produce ``results/sparsetail.json`` -- production line U.

Production line S *measures* flatness: for a modulus ``p > z`` it splits
the survivors hit by ``p`` into the class A / B branches and calls ``p``
flat when the even/odd sieve data coincide.  That measurement needs the
global Omega labelling of every survivor, so it costs O(x) per modulus and
gives no *reason*.

Production line U supplies the reason for one whole region of moduli --
the **sparse tail**

    T(x, z, g) = { p prime : z < p <= x,  p not | g,  floor((x+g)/p) <= z }

-- in closed form, with no global labelling at all.  Inside the tail the
cofactor problems collapse to singletons (``a <= z`` and z-rough forces
``a = 1``), so the flatness of every tail modulus is decided by the parity
of ``Omega(p - g)`` alone:

  * U1  closed-form flat criterion on the sparse tail;
  * U2  mod-3 obstruction: if 3 does not divide g, the tail carries no
        parity information at all;
  * U3  the tail is a residue-class phenomenon: the density of tail primes
        with both branches non-empty is a closed product over small primes;
  * U4  band confinement: if 3 does not divide g, every flat prime lies in
        the band ``(z, (x+g)//(z+1)]``;
  * U5  complete trichotomy of the sparse tail (inactive / trivial / flat /
        separating) with an explicit reason for each verdict.

Scope: x <= 10^6, gap even, single process, sequential, no parallelism.

Usage:
    python run_sparsetail.py --out results/sparsetail.json
"""
import argparse
import json
import os
import platform
import sys
import time
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve import sparsetail  # noqa: E402

# The closed-form side is cheap (no global labelling), so it runs on the
# full grid.
CLOSED_GRID = [
    (10 ** 6, 30, 2),
    (10 ** 6, 30, 4),
    (10 ** 6, 30, 6),
    (10 ** 6, 30, 8),
    (10 ** 6, 30, 10),
    (10 ** 6, 30, 12),
    (10 ** 6, 100, 6),
    (10 ** 5, 30, 12),
]

# The brute-force cross-check needs the global Omega labelling, so it is
# restricted to the smaller points.
BRUTE_GRID = [
    (20000, 30, 6),
    (20000, 30, 2),
    (20000, 11, 12),
    (200000, 30, 6),
]

# The hand-computed anchor: x = 100, z = 3.  There the tail primes are
# 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97, and for gap = 6 the
# six primes 31 41 61 71 83 97 are flat (Omega(p-6) even) while the other
# ten are separating; for gap = 2 every tail modulus is trivial, because
# exactly one of p-2, p+2 is divisible by 3.
HAND_CASES = [
    {"x": 100, "z": 3, "gap": 6,
     "tail": [29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83,
              89, 97],
     "kinds": {"inactive": 0, "trivial": 0, "flat": 6, "separating": 10}},
    {"x": 100, "z": 3, "gap": 2,
     "tail": [29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83,
              89, 97],
     "kinds": {"inactive": 0, "trivial": 16, "flat": 0, "separating": 0}},
]


def _stamp():
    return datetime.now(timezone.utc).isoformat()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default=os.path.join("results", "sparsetail.json"))
    ap.add_argument("--quick", action="store_true",
                    help="only the first closed-form point and no brute check")
    args = ap.parse_args(argv)

    t0 = time.time()
    out = {
        "meta": {
            "generated_at": _stamp(),
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "production_line": "U (sparse-tail closed-form classification)",
            "mode": "single process, sequential",
            "sources": {
                "U1": "own proof (tail condition forces every cofactor to be "
                      "1, so the flatness of a tail modulus is decided by "
                      "the parity of Omega(p-g); proof in the docstring of "
                      "twinsieve/sparsetail.py)",
                "U2": "own proof (mod-3 obstruction: for 3 not dividing g one "
                      "of p-g, p+g is divisible by 3, hence not z-rough)",
                "U3": "own derivation (local factors of the admissible "
                      "residue classes modulo the primes <= z; relies on "
                      "equidistribution of primes in AP, so it is an "
                      "asymptotic density, not a finite identity)",
                "U4": "own deduction from U2 (no flat tail modulus, hence "
                      "every flat prime satisfies floor((x+g)/p) >= z+1)",
                "U5": "own enumeration of the four exhaustive cases",
                "expectations": "the hand-computed cases of x = 100, z = 3 "
                                "are literal constants in the source; the "
                                "brute-force side recomputes the survivors "
                                "and the Omega parity by a different code "
                                "path (global labelling + branch split) and "
                                "is compared element-wise with the closed "
                                "form",
            },
        },
        "claims": {
            "U1": "inside the sparse tail the cofactor sets collapse to "
                  "singletons, so a tail modulus is flat exactly when "
                  "Omega(p-g) is even -- no global labelling is needed",
            "U2": "if 3 does not divide the gap, the sparse tail carries no "
                  "parity information at all: every tail modulus is "
                  "inactive or trivial",
            "U3": "the density of tail primes whose two branches are both "
                  "non-empty is the closed product over the primes q >= 5 "
                  "with q not dividing g of (q-3)/(q-1)",
            "U4": "if 3 does not divide the gap, every flat prime lies in "
                  "the band (z, (x+g)//(z+1)] -- the search space for flat "
                  "moduli shrinks by a factor of about z",
            "U5": "the tail splits exhaustively into inactive / trivial / "
                  "flat / separating, each with an explicit reason",
        },
        "scope": "the U line is a closed-form classification of one region "
                 "of the modulus range; it is not a new sifting principle, "
                 "not progress on the twin prime conjecture, and it does not "
                 "remove the parity barrier",
    }

    closed = []
    for x, z, gap in CLOSED_GRID:
        res = sparsetail.sparse_tail_classify(x, z, gap)
        closed.append(res)
        print("closed x=%d z=%d gap=%d: tail=%d kinds=%s density=%.6f "
              "(predicted %.6f) band=%s" %
              (x, z, gap, res["tail_size"], res["kinds"],
               res["observed_both_density"], res["predicted_both_density"],
               res["flat_band_upper"]))
    out["closed_form"] = closed

    hand = []
    for case in HAND_CASES:
        res = sparsetail.sparse_tail_classify(case["x"], case["z"],
                                              case["gap"])
        tail = [int(p) for p in sparsetail.sparse_tail_primes(case["x"],
                                                               case["z"],
                                                               case["gap"])]
        ok = (res["kinds"] == case["kinds"] and tail == case["tail"])
        hand.append({
            "case": {k: case[k] for k in ("x", "z", "gap")},
            "expected_tail": case["tail"],
            "expected_kinds": case["kinds"],
            "observed_tail": tail,
            "observed_kinds": res["kinds"],
            "matches": ok,
        })
        print("hand x=%d z=%d gap=%d: matches=%s kinds=%s" %
              (case["x"], case["z"], case["gap"], ok, res["kinds"]))
    out["hand_computed_cases"] = hand

    brute = []
    if not args.quick:
        for x, z, gap in BRUTE_GRID:
            cf = sparsetail.sparse_tail_classify(x, z, gap)
            bf = sparsetail.brute_sparse_tail_classify(x, z, gap)
            agree = (cf["kinds"] == bf["kinds"] and
                     cf["tail_size"] == bf["tail_size"])
            brute.append({
                "x": x, "z": z, "gap": gap,
                "closed_form_kinds": cf["kinds"],
                "brute_force_kinds": bf["kinds"],
                "tail_size": cf["tail_size"],
                "kinds_agree": agree,
                "observed_both_density": bf["observed_both_density"],
            })
            print("brute x=%d z=%d gap=%d: agree=%s closed=%s brute=%s" %
                  (x, z, gap, agree, cf["kinds"], bf["kinds"]))
    out["brute_force_check"] = brute

    out["meta"]["elapsed_s"] = round(time.time() - t0, 3)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")
    print("wrote %s (%d bytes)" % (args.out, os.path.getsize(args.out)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
