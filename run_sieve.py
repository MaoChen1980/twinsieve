"""Run a full twin-prime sieve and write machine-readable results.

Usage:
    python run_sieve.py --max-n 1000000000000 --out results/sieve_1e12.json
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve.sieve import count_twins  # noqa: E402

# OEIS A007508: number of twin prime pairs below 10^n (published values).
OEIS_A007508 = {
    10: 2,
    100: 8,
    1000: 35,
    10000: 205,
    100000: 1224,
    1000000: 8169,
    10000000: 58980,
    100000000: 440312,
    1000000000: 3424506,
    10000000000: 27412679,
    100000000000: 224376048,
    1000000000000: 1870585220,
    10000000000000: 15834664872,
    100000000000000: 135780321665,
    1000000000000000: 1177209242304,
    10000000000000000: 10304195697298,
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-n", type=int, required=True)
    ap.add_argument("--out", type=str, required=True)
    ap.add_argument("--block", type=int, default=200_000_000)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--checkpoint", type=str, default="")
    ap.add_argument("--resume", type=str, default="",
                    help="continue from a checkpoint written by a previous run")
    args = ap.parse_args()

    # Deliberately modest default: this machine is shared, and a full-width
    # pool (workers = cpu_count) starves everything else.  Raise it only when
    # the machine is idle.
    workers = args.workers if args.workers > 0 else min(2, os.cpu_count() or 1)
    t0 = time.time()
    stats = count_twins(
        args.max_n,
        block_ints=args.block,
        workers=workers,
        verbose=True,
        progress_every=10,
        checkpoint_path=args.checkpoint,
        resume_from=args.resume,
    )

    payload = stats.to_json()
    payload["workers"] = workers
    payload["total_wall_time_s"] = round(time.time() - t0, 2)

    # cross-check every decade we computed against the published OEIS values
    checks = []
    for k, (pi2, pi) in sorted(stats.counts_at.items()):
        ref = OEIS_A007508.get(k)
        checks.append({
            "x": k,
            "computed_pi2": pi2,
            "oeis_pi2": ref,
            "match": (ref is None or ref == pi2),
            "computed_pi": pi,
        })
    payload["oeis_checks"] = checks
    payload["all_oeis_match"] = all(c["match"] for c in checks)

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)

    print(f"[run] wrote {args.out}")
    for c in checks:
        flag = "OK " if c["match"] else "MISMATCH"
        ref = c["oeis_pi2"]
        print(f"  {flag} pi2(10^{len(str(c['x']))-1}) computed={c['computed_pi2']} "
              f"oeis={ref} match={c['match']}")
    print(f"[run] all_oeis_match={payload['all_oeis_match']}")
    return 0 if payload["all_oeis_match"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
