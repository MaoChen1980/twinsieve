#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Produce ``results/cofactor.json`` -- production line S.

Production line S is the *mechanism* behind production line R.  R measured
that above the sieve level ``z`` the resolvability spectrum is not a step
function: a measurable share of the primes ``p > z`` are *flat*, i.e. the
sieve data ``A_p`` on the two halves of the Omega-parity labelling are
equal.  A rate is not a mechanism.

S supplies the mechanism by a change of coordinate: the survivors hit by
``p`` split into an *inherited* class (class A, ``u = p*a``) and a *free*
class (class B, ``u + g = p*a``), and both are cofactor problems of size
``~ x/p``.  The Omega-parity content of class A is *inherited* -- it is the
mirror image of the cofactor imbalance -- so the whole sieve datum of a
modulus above ``z`` is governed by the spectrum at scale ``x/p``.  The two
one-sided certificates C1 (magnitude) and C2 (count parity, which uses no
parity information at all) then certify a large share of the moduli above
``z`` as non-flat without ever computing a global Omega labelling.

Scope: x <= 10^7, gap even, single process, sequential, no parallelism.

Usage:
    python run_cofactor.py --out results/cofactor.json
"""
import argparse
import json
import os
import platform
import sys
import time
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve import cofactor  # noqa: E402

# (x, z, gap) -- the standard grid of the line
DEFAULT_GRID = [
    (10 ** 6, 30, 2),
    (10 ** 6, 30, 4),
    (10 ** 6, 100, 2),
    (10 ** 5, 30, 2),
]

# The point at which the "p | gap" boundary branch actually fires: with
# z = 3 the sieve is coarse, and p = 5 > z divides g = 10, so the three
# cofactor classes coincide and no certificate may fire.
OVERLAP_PROBE = {"x": 1000000, "z": 3, "gap": 10, "p": 5}

# The fields of the per-modulus table that the S-line claims actually use.
# The table is stored column-wise ("fields" + "rows") rather than as a list
# of dicts: it is a table, and the table form keeps the artefact small
# enough to be read and diffed while losing no field.
PER_PRIME_DIGEST_FIELDS = (
    "p", "kind", "n_total", "n_A", "n_B", "n_C",
    "delta_A", "delta_B", "delta_total",
    "n_cofactors", "n_shifted_cofactors",
    "overlap", "p_divides_gap",
    "certificate_magnitude", "certificate_parity", "certificate_verdict",
)


def _stamp():
    return datetime.now(timezone.utc).isoformat()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--grid", nargs="*", default=None,
                    help="grid entries as x:z:gap (default: the four "
                         "standard points)")
    ap.add_argument("--quick", action="store_true",
                    help="only the first grid point")
    ap.add_argument("--p-max", type=int, default=20000,
                    help="largest modulus p > z to scan (default 20000)")
    ap.add_argument("--label", default="omega", choices=["omega", "pair"],
                    help="labelling: Omega(u) mod 2, or the pair labelling")
    ap.add_argument("--out", default=os.path.join("results", "cofactor.json"))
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
            "production_line": "S (cofactor closure -- mechanism of the "
                               "resolvability spectrum)",
            "mode": "single process, sequential",
            "p_max": args.p_max,
            "label": args.label,
            "sources": {
                "S1": "own proof (exact identity Omega(p*a) = 1 + Omega(a); "
                      "module docstring of twinsieve/cofactor.py); "
                      "machine-checked by tests/test_cofactor.py",
                "S2": "own proof (flatness = exact cancellation between the "
                      "inherited and the free class, for p not dividing g)",
                "S3": "own construction (two one-sided certificates C1/C2, "
                      "both computed from cofactor-scale data and hit counts)",
                "S4": "own measurement (the inherited class is systematically "
                      "even-biased; the flat rate falls monotonically with "
                      "|Delta_A|)",
                "expectations": "the Omega-parity side is computed twice by "
                                "independent implementations (trial division "
                                "in twinsieve/leftover.py versus the "
                                "smallest-prime-factor table omega_table); "
                                "the class counts are cross-checked against "
                                "the cofactor-scale recursion n_A = |A_p|, "
                                "n_B = |B_p|",
            },
        },
        "claims": {
            "S1": "the class-A imbalance is the mirror image of the "
                  "cofactor imbalance (exact identity, valid for every "
                  "prime p > z)",
            "S2": "a flat prime is an exact cancellation between the "
                  "inherited part and the free part, not an absence of "
                  "information",
            "S3": "the magnitude certificate C1 and the parity certificate "
                  "C2 exclude a large share of the moduli above z from "
                  "being flat, using no global Omega labelling",
            "S4": "the inherited class is systematically even-biased, so the "
                  "flat primes are the rare events in which the free "
                  "fluctuation cancels the inherited bias exactly",
        },
        "scope": "the S line is a mechanism upgrade of the R line; it is "
                 "not a new sifting principle and it is not progress on the "
                 "twin prime conjecture",
    }

    scans = []
    main_scan = None
    for x, z, gap in grid:
        scan = cofactor.cofactor_closure(x, z, p_max=args.p_max, gap=gap,
                                         label=args.label)
        summary = cofactor.closure_summary(scan)
        per_prime = scan.pop("per_prime", None)
        if main_scan is None:
            main_scan = (x, z, gap)
            # Keep a digest of the per-modulus table of the leading point:
            # it is the raw evidence behind the S4 profile.  Only the fields
            # the claims actually use are kept, so the artefact stays small
            # enough to be read and diffed.
            summary["per_prime_digest"] = {
                "fields": list(PER_PRIME_DIGEST_FIELDS),
                "rows": [[r.get(k) for k in PER_PRIME_DIGEST_FIELDS]
                         for r in (per_prime or [])],
            }
        scans.append(summary)
        print("scan x=%d z=%d gap=%d: active=%d trivial=%d separating=%d "
              "flat=%d flat_rate=%.6f" %
              (x, z, gap, summary["active_primes"], summary["trivial"],
               summary["separating"], summary["flat"],
               summary["flat_rate"]))
        print("      S1=%s S2=%d/%d C1=%d C2=%d either=%d undetermined=%d "
              "lift=%.4f" %
              (summary["identity_S1_checked"],
               summary["flat_cancellation_holds"],
               summary["flat_cancellation_checked"],
               summary["certificate_C1_fires"],
               summary["certificate_C2_fires"],
               summary["certificate_either_fires"],
               summary["certificate_undetermined"],
               summary["certificate_lift"]))
        print("      class A even rate=%.6f  class B even rate=%.6f  "
              "flat-rate profile=%s" %
              (summary["class_a_even_rate"], summary["class_b_even_rate"],
               [(r["bucket"], round(r["flat_rate"], 6))
                for r in summary["flat_rate_profile"]]))
    out["scans"] = scans

    # --- the p | gap boundary branch -------------------------------------
    pr = OVERLAP_PROBE
    cert = cofactor.blind_spot_certificate(pr["x"], pr["z"], pr["p"],
                                            gap=pr["gap"])
    # The scan-level record of the same modulus: here the class-C overlap
    # is visible as a non-empty n_C and the record is classified
    # "overlapping" instead of flat/separating.
    ovl_scan = cofactor.cofactor_closure(pr["x"], pr["z"], p_max=pr["p"],
                                          gap=pr["gap"], label=args.label)
    ovl_rec = None
    for r in ovl_scan["per_prime"]:
        if r["p"] == pr["p"]:
            ovl_rec = r
            break
    out["overlap_probe"] = {
        "description": "a prime p above the sieve level that divides the "
                       "gap: the three cofactor classes coincide, the "
                       "cancellation statement of S2 is not applicable and "
                       "neither certificate may fire",
        "parameters": pr,
        "certificate": cert,
        "scan_record": ({k: ovl_rec[k] for k in PER_PRIME_DIGEST_FIELDS
                         if k in ovl_rec} if ovl_rec else None),
    }
    print("overlap probe z=%d gap=%d p=%d: p_divides_gap=%s verdict=%s "
          "kind=%s n_C=%s" %
          (pr["z"], pr["gap"], pr["p"], cert.get("p_divides_gap"),
           cert.get("verdict"),
           (ovl_rec or {}).get("kind"), (ovl_rec or {}).get("n_C")))

    out["meta"]["elapsed_s"] = round(time.time() - t0, 3)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")
    print("wrote %s (%d bytes)" % (args.out, os.path.getsize(args.out)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
