#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Production line G runner: exact sieve-leftover / parity-leakage profile.

Usage
-----
    python run_leftover.py --x 10000000 \
                           --thetas 0.2,0.25,0.3,1/3,0.4,0.45,0.5 \
                           --gaps 2,4 \
                           --out results/leftover_profile.json

gap 2 = twin primes (main line); gap 4 = cousin primes (negative control:
same singular series, so the two must behave alike).

Single process, no multiprocessing (project resource discipline).
"""
import argparse
import io
import json
import math
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve.leftover import leftover_profile  # noqa: E402
from twinsieve.sieve import base_primes  # noqa: E402


def _parse_thetas(text):
    out = []
    for part in text.split(","):
        part = part.strip()
        if not part:
            continue
        if "/" in part:
            a, b = part.split("/")
            out.append(float(a) / float(b))
        else:
            out.append(float(part))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--x", type=int, default=10_000_000,
                    help="sifting range: n in [1, x]")
    ap.add_argument("--thetas", type=str, default="0.2,0.25,0.3,1/3,0.4,0.45,0.5",
                    help="comma separated sifting exponents theta (z = x**theta)")
    ap.add_argument("--gaps", type=str, default="2,4",
                    help="comma separated even gaps (2 = twin, 4 = cousin)")
    ap.add_argument("--out", type=str, default="results/leftover_profile.json")
    args = ap.parse_args()

    thetas = _parse_thetas(args.thetas)
    gaps = [int(g) for g in args.gaps.split(",") if g.strip()]
    t0 = time.time()
    bps = base_primes(int(math.isqrt(args.x + 2)) + 2)

    by_gap = {}
    for gap in gaps:
        by_gap[str(gap)] = leftover_profile(args.x, thetas, primes=bps, gap=gap)
    elapsed = time.time() - t0

    main_rows = by_gap[str(gaps[0])]
    payload = {
        "x": args.x,
        "thetas": thetas,
        "gaps": gaps,
        "rows_by_gap": by_gap,
        "verdict": {
            "leak_monotone_decreasing": _monotone(main_rows, "leak"),
            "leak_zero_at_threshold": _leak_zero(main_rows),
            "max_abs_excess_correlation": max(abs(r["excess_correlation"])
                                              for r in main_rows),
            "max_abs_excess_correlation_by_gap": {
                g: max(abs(r["excess_correlation"]) for r in rows)
                for g, rows in by_gap.items()
            },
            "brun_ratio_min": min(r["brun_ratio_finite"] for r in main_rows),
            "brun_ratio_max": max(r["brun_ratio_finite"] for r in main_rows),
        },
        "notes": [
            "all counts are exact integers (no sampling, no heuristic)",
            "z-rough survivor set: gcd(n*(n+gap), P(z)) = 1",
            "leak = 1 - M[1][1]/|S|; M[a][b] counts Omega(n)=a, Omega(n+gap)=b",
            "excess_correlation = P11 - P1^2 (P1 = prime fraction among "
            "z-rough integers <= x)",
            "gap 4 (cousin primes) is the negative control: same singular "
            "series, so the leak curve must look the same",
        ],
        "elapsed_s": elapsed,
    }
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), args.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with io.open(out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=2)

    for gap in gaps:
        rows = by_gap[str(gap)]
        print("=== gap = %d ===" % gap)
        print("%8s %8s %10s %8s %10s %10s %10s %10s %9s" % (
            "theta", "z", "survivors", "M11", "leak", "P1", "P11", "excess", "brun_ratio"))
        for r in rows:
            print("%8.4f %8d %10d %8d %10.6f %10.6f %10.6f %10.6f %9.4f" % (
                r["theta"], r["z"], r["survivors"], r["m11"], r["leak"],
                r["p1_single"], r["p11"], r["excess_correlation"],
                r["brun_ratio_finite"]))
    print("x = %d   elapsed %.1f s" % (args.x, elapsed))
    print("wrote", out)


def _monotone(rows, key):
    vals = [r[key] for r in sorted(rows, key=lambda r: r["theta"])]
    return all(vals[i + 1] <= vals[i] + 1e-12 for i in range(len(vals) - 1))


def _leak_zero(rows):
    """The threshold row (largest z) must have zero leak (fact F1)."""
    last = max(rows, key=lambda r: r["z"])
    return last["leak"] == 0.0 and last["m11"] == last["survivors"]


if __name__ == "__main__":
    main()
