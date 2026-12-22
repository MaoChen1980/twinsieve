#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Produce ``results/resolvability.json`` -- production line R.

Production line R is the *meta-structure*: the resolvability spectrum.
It puts the J line (sieve data vs. the Omega-parity labelling), the C
line (sifting functional vs. parity-like weights) and the E/M2 line
(residue cover vs. admissibility) into one shared coordinate

    (observation family F, labelling lambda)  ->  resolvability R(F, lambda)

and computes the two things the shared coordinate makes possible:

  1. the zero theorem -- for every reachable modulus d | P(z) the sieve
     data vanish on the survivors, so R = 0 for *every* labelling, not
     only for the Omega-parity one (this is the J1 certificate
     generalised from one labelling to all of them);

  2. the grey zone -- beyond z the resolvability is not all-or-nothing:
     a measurable share of the primes above z still fails to separate
     the labelling, which refutes the converse half of the J-line
     boundary law and makes "just widen the modulus range" an unsound
     recipe for leaving the parity blind spot.

Single process, sequential, no parallelism.

Usage:
    python run_resolvability.py --out results/resolvability.json
"""
import argparse
import json
import os
import platform
import sys
import time
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve import resolvability  # noqa: E402

DEFAULT_GRID = [
    # (x, z, gap)
    (10 ** 6, 30, 2),
    (10 ** 6, 30, 4),
    (10 ** 6, 100, 2),
    (10 ** 6, 300, 2),
    (10 ** 7, 30, 2),
    (10 ** 7, 100, 2),
]


def _stamp():
    return datetime.now(timezone.utc).isoformat()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--grid", nargs="*", default=None,
                    help="grid entries as x:z:gap (default: the six "
                         "standard points)")
    ap.add_argument("--quick", action="store_true",
                    help="only the smallest grid point")
    ap.add_argument("--audit-x", type=int, default=100000,
                    help="x for the zero-theorem machine check")
    ap.add_argument("--audit-z", type=int, default=30)
    ap.add_argument("--audit-D", type=int, default=10000)
    ap.add_argument("--out", default=os.path.join("results",
                                                   "resolvability.json"))
    args = ap.parse_args(argv)

    if args.quick:
        grid = [DEFAULT_GRID[0]]
    elif args.grid:
        grid = []
        for item in args.grid:
            parts = item.split(":")
            grid.append((int(parts[0]), int(parts[1]),
                         int(parts[2]) if len(parts) > 2 else 2))
    else:
        grid = list(DEFAULT_GRID)

    t0 = time.time()
    out = {
        "meta": {
            "generated_at": _stamp(),
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "production_line": "R (resolvability spectrum -- meta-structure)",
            "mode": "single process, sequential",
            "sources": {
                "zero_theorem": "own proof (module docstring of "
                                "twinsieve/resolvability.py); machine-checked "
                                "by tests/test_resolvability.py",
                "grey_zone": "own measurement (J3.1); the random-parity "
                             "null is an exact combinatorial quantity "
                             "C(n, n/2)/2^n, not a fitted model",
                "coordinates": "cross-line map J / C / E-M2 into the shared "
                               "coordinate; the C-line beta_2 constants are "
                               "external (Booker-Browning 2016, doi:10.19086/"
                               "da.732; Franze, arXiv:1012.3809v1)",
            },
        },
        "coordinates": resolvability.LINE_COORDINATES,
    }

    zero = resolvability.zero_theorem_check(args.audit_x, args.audit_z,
                                             args.audit_D)
    out["zero_theorem"] = zero
    print("zero theorem: x=%d z=%d D=%d moduli=%d all_zero=%s" %
          (zero["x"], zero["z"], zero["D"], zero["moduli_count"],
           zero["survivor_data_all_zero"]))

    scans = []
    for x, z, gap in grid:
        row = resolvability.grey_zone_scan(x, z, gap=gap)
        row.pop("per_prime", None)
        acc = resolvability.parity_breaking_acceptance(
            row["separating"], row["flat"],
            row["null_random_parity_expectation"], active=row["active_primes"],
            trivial=row["trivial"])
        row["acceptance"] = acc
        scans.append(row)
        print("scan x=%d z=%d gap=%d: active=%d trivial=%d separating=%d "
              "flat=%d (null %.1f) verdict=%s" %
              (x, z, gap, row["active_primes"], row["trivial"],
               row["separating"], row["flat"],
               row["null_random_parity_expectation"], acc["verdict"]))
    out["grey_zone_scans"] = scans

    prof = resolvability.resolvability_profile(args.audit_x, args.audit_z,
                                                args.audit_D)
    prof["rows"] = {k: {kk: vv for kk, vv in v.items()}
                    for k, v in prof["rows"].items()}
    out["profile"] = prof
    for lab, row in prof["rows"].items():
        print("profile label=%s: level index=%.3f extended index=%.3f "
              "flat_beyond_z=%d" % (lab, row["level"]["index"],
                                    row["extended"]["index"],
                                    len(row["extended_flat_primes"])))

    out["meta"]["elapsed_s"] = round(time.time() - t0, 3)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")
    print("wrote %s (%d bytes)" % (args.out, os.path.getsize(args.out)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
