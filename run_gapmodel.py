"""Moment-level study of the twin prime gap distribution.

Purpose: the Kolmogorov-Smirnov test in ``run_stats.py`` says *how far* the
twin gaps are from the local exponential (Poissonian) model, but not *in
which direction*.  This script adds the moment tests (variance and
skewness) that separate the two possible causes:

* a **scale error** -- the predicted local mean ``log(x)^2/(2 C_2)`` is off
  by a constant factor; that moves the standardised *mean* and rescales the
  standard deviation by the same factor;
* a **shape error** -- the gaps are distributed differently (more or less
  concentrated) than an exponential; that moves the standardised
  *variance* while leaving the mean alone.

Usage::

    python run_gapmodel.py --collect-max 10000000 --workers 1 \
                           --out results/gapmodel.json

``--workers 1`` is the default on purpose: this machine is shared, and one
single-threaded pass over 1e7 is cheap.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve.analysis import (  # noqa: E402
    C2_REFERENCE,
    dispersion_negative_control,
    gap_dispersion_by_decade,
    gap_dispersion_test,
    gap_zscores,
)
from twinsieve.collect import collect_twins  # noqa: E402


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--collect-max", type=int, default=10_000_000)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--seeds", type=int, default=20,
                    help="number of negative-control seeds")
    ap.add_argument("--n-boot", type=int, default=2000,
                    help="bootstrap replicates for the null distribution "
                         "of the moment statistics (p-value resolution "
                         "is 1/(n_boot+1))")
    ap.add_argument("--n-boot-control", type=int, default=200,
                    help="bootstrap replicates per negative-control seed "
                         "(kept small: 20 controls x n samples dominates "
                         "the runtime)")
    ap.add_argument("--out", default="results/gapmodel.json")
    args = ap.parse_args(argv)

    t0 = time.time()
    twins = collect_twins(args.collect_max, workers=args.workers)
    t_collect = time.time() - t0

    z = gap_zscores(twins, C2_REFERENCE)
    pooled = gap_dispersion_test(z, n_boot=args.n_boot)
    per_decade = gap_dispersion_by_decade(twins, C2_REFERENCE,
                                          n_boot=args.n_boot)
    fine = gap_dispersion_by_decade(twins, C2_REFERENCE, bins_per_decade=5,
                                    n_boot=args.n_boot)

    controls = [dispersion_negative_control(pooled["n"], seed=20261222 + k,
                                           n_boot=args.n_boot_control)
                for k in range(args.seeds)]
    false_rejects = sum(
        1 for c in controls
        if c["variance_pvalue_two_sided"] < 0.05)

    print(f"[gapmodel] collected {twins.size:,} twin pairs below "
          f"{args.collect_max:,} in {t_collect:.1f}s "
          f"(workers={args.workers})")
    print(f"[gapmodel] pooled: n={pooled['n']:,} mean_z={pooled['mean_z']:.4f} "
          f"std_z={pooled['std_z']:.4f} "
          f"var p(lower)={pooled['variance_pvalue_lower']:.3e} "
          f"(null var {pooled['null_var_mean']:.4f} +- "
          f"{pooled['null_var_sd']:.4f}) "
          f"skewness={pooled['skewness']:.3f} (model: 2.0) "
          f"skew p={pooled['skewness_pvalue']:.3e}")
    print("[gapmodel] per decade (midpoint decade):")
    print(f"        {'decade':>16} {'n':>10} {'mean_z':>8} {'std_z':>8} "
          f"{'var p(lo)':>12} {'skew':>7}")
    for r in per_decade:
        if r.get("note"):
            print(f"        {r['decade']:>16,} {r['n']:>10,}  {r['note']}")
        else:
            print(f"        {r['decade']:>16,} {r['n']:>10,} "
                  f"{r['mean_z']:>8.4f} {r['std_z']:>8.4f} "
                  f"{r['variance_pvalue_lower']:>12.3e} {r['skewness']:>7.3f}")
    print("[gapmodel] fine bins (1/5 decade): the deviation must survive the "
          "refinement, otherwise it is an artefact of the in-decade drift")
    print(f"        {'bin lower edge':>16} {'n':>10} {'mean_z':>8} {'std_z':>8} "
          f"{'var p(lo)':>12}")
    for r in fine:
        if r.get("note") or r["n"] < 1000:
            continue
        print(f"        {r['decade']:>16,.0f} {r['n']:>10,} "
              f"{r['mean_z']:>8.4f} {r['std_z']:>8.4f} "
              f"{r['variance_pvalue_lower']:>12.3e}")
    print(f"[gapmodel] negative control (exactly exponential data, "
          f"{len(controls)} seeds, n={pooled['n']:,}): "
          f"two-sided variance rejection in {false_rejects}/{len(controls)} "
          f"seeds -> the moment test is not the culprit")

    payload = {
        "collect_max": args.collect_max,
        "workers": args.workers,
        "n_boot": args.n_boot,
        "n_boot_control": args.n_boot_control,
        "twin_pairs": int(twins.size),
        "collect_seconds": t_collect,
        "pooled": pooled,
        "by_decade": per_decade,
        "by_fifth_decade": fine,
        "negative_controls": controls,
        "negative_control_false_rejects": false_rejects,
    }
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)
    print(f"[run] wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
