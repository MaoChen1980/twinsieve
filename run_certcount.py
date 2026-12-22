# -*- coding: utf-8 -*-
"""Runner for production line H: certified twin-prime counting.

Single process by design (no multiprocessing): the whole run is a handful of
Eratosthenes / numpy passes over x <= 10^7.

    python run_certcount.py --x 10000000 --out results/certcount.json
"""
import argparse
import json
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve.certcount import (C2, certified_curve, twin_pairs_start_leq,
                                 twin_pairs_upto)
from twinsieve.hlcount import primality_sieve

DEFAULT_ZS = [5, 7, 11, 13, 17, 19, 23, 25, 30, 50, 100, 200, 500, 1000, 2000, 3162]


def p2_asymptotic(limit: int, is_prime=None):
    """P2(z) versus the HL local density 2*C2*z/log^2 z, for a ladder of z."""
    limit = int(limit)
    if is_prime is None:
        is_prime = primality_sieve(limit + 2)
    n = np.arange(1, limit + 1, dtype=np.int64)
    tw = is_prime[n] & is_prime[n + 2]
    pref = np.concatenate(([0], np.cumsum(tw)))
    zs = [z for z in (100, 300, 1000, 3000, 10000, 30000, 100000, 300000,
                      1000000, 3000000, 10000000) if z <= limit]
    rows = []
    for z in zs:
        p2 = int(pref[z])
        lz = math.log(z)
        pred = 2.0 * C2 * z / (lz * lz)
        rows.append({"z": z, "p2": p2, "hl_local": pred, "ratio": p2 / pred,
                     "rel_diff": (p2 - pred) / pred})
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description="Certified twin-prime counting (line H)")
    ap.add_argument("--x", type=int, default=10000000, help="counting limit")
    ap.add_argument("--out", default="results/certcount.json")
    ap.add_argument("--zs", type=int, nargs="*", default=None)
    ap.add_argument("--asymptotic-limit", type=int, default=None,
                    help="limit for the P2(z) vs HL-local ladder "
                         "(default: same as --x)")
    args = ap.parse_args(argv)

    zs = args.zs if args.zs else [z for z in DEFAULT_ZS if z <= args.x]
    alim = args.asymptotic_limit if args.asymptotic_limit else args.x

    t0 = time.time()
    is_prime = primality_sieve(args.x + 2)
    rows = certified_curve(args.x, zs)
    total = twin_pairs_upto(args.x, is_prime)
    asc = p2_asymptotic(alim, primality_sieve(alim + 2) if alim != args.x else is_prime)
    elapsed = time.time() - t0

    best = min(rows, key=lambda r: (abs(r["error"]), r["survivors"]))
    payload = {
        "x": args.x,
        "z_grid": zs,
        "truth_total_twin_pairs": total,
        "constants": {"C2": C2, "survivor_constant_c_fit": 0.39,
                      "survivor_constant_c_note": "empirical fit of |S| ~ c*x/log^2 z; "
                                                 "measured c_eff per row is in "
                                                 "certified_curve[*].survivor_c_eff"},
        "certified_curve": rows,
        "p2_asymptotic": asc,
        "asymptotic_limit": alim,
        "best_row": {"z": best["z"], "error": best["error"],
                     "survivors": best["survivors"]},
        "elapsed_s": elapsed,
        "provenance": "production line H (certified counting); "
                      "see docs/REPORT.md section 2.8 and ledger group H",
    }
    out = args.out
    d = os.path.dirname(os.path.abspath(out))
    if d:
        os.makedirs(d, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

    print("x =", args.x, " total twin pairs =", total, " elapsed %.1fs" % elapsed)
    print("%6s %10s %8s %6s %11s %9s" % ("z", "survivors", "certified", "P2",
                                         "rel_error", "cert_frac"))
    for r in rows:
        print("%6d %10d %8d %6d %11.3e %9.5f" % (
            r["z"], r["survivors"], r["certified"], r["small_start_twins_p2"],
            r["rel_error"], r["certified_fraction_of_survivors"]))
    print("identity M11 = A - P2 holds on all %d rows: %s" % (
        len(rows), all(r["identity_holds"] for r in rows)))
    print("wrote", out)


if __name__ == "__main__":
    main()
