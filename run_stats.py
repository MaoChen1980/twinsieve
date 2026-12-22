"""Run the statistical probes around the twin prime conjecture.

Usage::

    python run_stats.py --sieve-json results/sieve_1e12.json \
                        --collect-max 100000000 --out results/stats.json

Probes:

* exact twin counts vs the Hardy-Littlewood prediction (decade by decade);
* the twin prime constant C_2 recomputed from an explicit prime list;
* Kolmogorov-Smirnov test of the twin gap distribution against the
  Poissonian (exponential) model;
* Brun's constant partial sum with the predicted tail.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve.analysis import (  # noqa: E402
    BRUN_REFERENCE,
    C2_REFERENCE,
    brun_partial_sum,
    brun_tail_estimate,
    gap_ks_by_decade,
    gap_ks_test,
    gap_mean,
    hl_report,
    ks_negative_control,
    twin_prime_constant,
)
from twinsieve.collect import collect_twins  # noqa: E402
from twinsieve.sieve import base_primes  # noqa: E402


def _load(path: str) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sieve-json", default="results/sieve_1e6.json")
    ap.add_argument("--collect-max", type=int, default=100_000_000)
    ap.add_argument("--c2-limit", type=int, default=20_000_000)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--out", default="results/stats.json")
    args = ap.parse_args(argv)

    sieve = _load(args.sieve_json)
    counts_at = {int(k): tuple(v) for k, v in sieve.get("counts_at", {}).items()}

    primes = base_primes(args.c2_limit)
    c2 = twin_prime_constant(primes)
    # tail error of the truncated Euler product is ~ 1/(z log z)
    c2_error = 1.0 / (args.c2_limit * math.log(args.c2_limit))

    rows = hl_report(counts_at, c2)

    print(f"[stats] C_2 recomputed from primes <= {args.c2_limit}: "
          f"{c2:.16f} (reference {C2_REFERENCE:.16f}, "
          f"diff {c2 - C2_REFERENCE:+.3e}, truncation error ~{c2_error:.1e})")
    print("[stats] Hardy-Littlewood comparison (exact counts vs prediction):")
    print(f"        {'x':>16} {'pi2 exact':>14} {'HL predicted':>16} "
          f"{'rel dev':>10} {'ratio':>7}")
    for r in rows:
        print(f"        {r['x']:>16,} {r['pi2_computed']:>14,} "
              f"{r['pi2_hl_predicted']:>16,.0f} "
              f"{r['rel_deviation']:>+10.4%} {r['ratio']:>7.4f}")

    twins = collect_twins(args.collect_max, workers=args.workers)
    brun = brun_partial_sum(twins)
    tail = brun_tail_estimate(args.collect_max, c2)
    ks = gap_ks_test(twins, c2)

    print(f"[stats] collected {twins.size:,} twin pairs below "
          f"{args.collect_max:,}")
    print(f"[stats] Brun partial sum = {brun:.12f}  predicted tail "
          f"~ {tail:.6f}  -> total ~ {brun + tail:.9f}  "
          f"(reference {BRUN_REFERENCE:.9f})")
    print(f"[stats] twin gap KS test vs exponential model (pooled): "
          f"n={ks['n']:,} D={ks['statistic']:.5f} p={ks['pvalue']:.4f} "
          f"mean_z={ks.get('mean_z', float('nan')):.4f}")
    print("[stats] twin gap KS test vs exponential model (per decade):")
    for r in gap_ks_by_decade(twins, c2):
        if r.get("note"):
            print(f"        {r['decade']:>16,} n={r['n']:>10,}  {r['note']}")
        else:
            print(f"        {r['decade']:>16,} n={r['n']:>10,} "
                  f"D={r['statistic']:.5f} p={r['pvalue']:.4f} "
                  f"mean_z={r['mean_z']:.4f}")
    ctrl = ks_negative_control(ks["n"])
    ks_decades = gap_ks_by_decade(twins, c2)
    print(f"[stats] KS negative control (exactly exponential data, "
          f"n={ctrl['n']:,}): D={ctrl['statistic']:.5f} "
          f"p={ctrl['pvalue']:.4f}  <- the test itself is not the culprit")
    print(f"[stats] mean gap at x={args.collect_max:,} predicted "
          f"{gap_mean(args.collect_max, c2):.1f}")

    payload = {
        "sieve_json": args.sieve_json,
        "c2": {
            "recomputed": c2,
            "reference": C2_REFERENCE,
            "abs_error": abs(c2 - C2_REFERENCE),
            "truncation_error_estimate": c2_error,
            "prime_cutoff": args.c2_limit,
        },
        "hardy_littlewood": rows,
        "collection": {
            "max_n": args.collect_max,
            "twin_pairs": int(twins.size),
            "first_twin": int(twins[0]) if twins.size else None,
            "last_twin": int(twins[-1]) if twins.size else None,
        },
        "brun": {
            "partial_sum": brun,
            "predicted_tail": tail,
            "partial_plus_tail": brun + tail,
            "reference": BRUN_REFERENCE,
            "abs_error": abs(brun + tail - BRUN_REFERENCE),
        },
        "gap_test": ks,
        "gap_test_by_decade": ks_decades,
        "gap_test_negative_control": ctrl,
    }
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)
    print(f"[run] wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
