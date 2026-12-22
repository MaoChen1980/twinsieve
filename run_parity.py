#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Produce ``results/parity.json`` -- production line J (parity barrier).

Single process, sequential, no parallelism: this script is meant to be run on
a machine that is already busy.

Usage:
    python run_parity.py --out results/parity.json
"""
import argparse
import json
import os
import platform
import sys
import time
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve import parity  # noqa: E402

DEFAULT_Z = [5, 7, 11, 13, 17, 19, 23, 25, 30, 50, 100, 200, 500, 1000, 2000,
             3162]


def _stamp():
    return datetime.now(timezone.utc).isoformat()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--x", type=int, default=10 ** 6,
                    help="x for the z-grid sweep")
    ap.add_argument("--anchor-x", type=int, default=10 ** 7,
                    help="x for the large anchor points")
    ap.add_argument("--anchor-z", type=int, nargs="*", default=[100, 3162],
                    help="z values used at --anchor-x")
    ap.add_argument("--gaps", type=int, nargs="*", default=[2, 4],
                    help="gaps to measure (gap=4 is the negative control)")
    ap.add_argument("--audit-x", type=int, default=100000,
                    help="x for the sieve-blindness audit")
    ap.add_argument("--audit-z", type=int, default=30)
    ap.add_argument("--audit-D", type=int, nargs="*",
                    default=[10, 100, 1000, 10000],
                    help="levels used for the level-invariance check")
    ap.add_argument("--out", default=os.path.join("results", "parity.json"))
    args = ap.parse_args(argv)

    t0 = time.time()
    out = {
        "meta": {
            "generated_at": _stamp(),
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "production_line": "J (parity barrier)",
            "mode": "single process, sequential",
            "sources": {
                "S1_S2_blindness": "own formalisation (see twinsieve/parity.py "
                                   "docstring); machine-checked by "
                                   "tests/test_parity.py",
                "S3_poisson_reference": "standard Sathe-Selberg type model "
                                        "for z-rough integers (external fact); "
                                        "used as a yardstick whose parity "
                                        "fidelity is measured differentially, "
                                        "never as an oracle",
                "S4_two_over_theta": "Lichtman, ANT 19:1 (2025) "
                                     "doi:10.2140/ant.2025.19.1 "
                                     "(arXiv:2109.02851v2), section 1.1",
            },
        },
    }

    out["law"] = {
        "statement": "level of distribution x^(theta-eps) forces "
                     "pi_2(x)/Pi(x) <= 2/theta (Lichtman 2025, sec. 1.1)",
        "hl_constant": parity.HL_CONSTANT,
        "min_possible_constant": parity.theta_law_bound(1.0),
        "structural_note": "theta <= 1 always, hence the pure level route "
                           "cannot force a constant below 2 while HL "
                           "predicts 1",
        "rows": parity.theta_law_rows(),
    }

    splits = []
    rough_splits = []
    differential = []
    for z in DEFAULT_Z:
        for gap in args.gaps:
            row = parity.parity_split(args.x, z, gap=gap)
            splits.append(row)
            print("split x=%d z=%d gap=%d survivors=%d" %
                  (args.x, z, gap, row.get("survivors", -1)))
        rough = parity.rough_parity_split(args.x, z)
        rough_splits.append(rough)
        surv = next(s for s in splits if s["z"] == z and s["gap"] == 2)
        differential.append({
            "z": z,
            "predicted_imbalance": rough["predicted_imbalance"],
            "rough_count": rough["count"],
            "rough_measured_imbalance": rough["measured_imbalance"],
            "rough_model_z": rough["model_z"],
            "survivor_count": surv["survivors"],
            "survivor_measured_imbalance": surv["measured_single_imbalance"],
            "survivor_model_z": surv["model_z_single"],
            "survivor_parity_leak_even": surv["parity_leak_even"],
            "survivor_prime_share": surv["prime_share"],
        })
    out["splits"] = splits
    out["rough_splits"] = rough_splits
    out["differential"] = differential

    anchors = []
    for z in args.anchor_z:
        for gap in args.gaps:
            row = parity.parity_split(args.anchor_x, z, gap=gap)
            anchors.append(row)
            print("anchor x=%d z=%d gap=%d survivors=%d" %
                  (args.anchor_x, z, gap, row.get("survivors", -1)))
    out["anchors"] = anchors

    audit = parity.sieve_blindness_audit(args.audit_x, args.audit_z,
                                         max(args.audit_D))
    out["audit"] = audit
    out["level_invariance"] = parity.blindness_invariance(
        args.audit_x, args.audit_z, args.audit_D)
    print("audit: moduli=%d parity_determined=%s" %
          (audit["moduli_count"], audit["parity_determined"]))

    out["meta"]["elapsed_s"] = round(time.time() - t0, 3)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")
    print("wrote %s (%d bytes)" % (args.out, os.path.getsize(args.out)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
