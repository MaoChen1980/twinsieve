#!/usr/bin/env python3
"""产线 I runner：可容许剩余类均匀性（LEH 风格）检验。

用法:
    python run_uniform.py --x 10000000 --out results/uniform.json
    python run_uniform.py --x 1000000 10000000 --out results/uniform.json

单进程前台执行，不使用 multiprocessing。
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve.uniform import uniform_report  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description="可容许剩余类均匀性检验")
    ap.add_argument("--x", type=int, nargs="+", default=[100000, 1000000, 10000000],
                    help="一个或多个 x 上界（默认 1e5 1e6 1e7）")
    ap.add_argument("--moduli", type=int, nargs="+", default=[30, 210, 2310],
                    help="模数 q 列表（默认 30 210 2310）")
    ap.add_argument("--gap", type=int, default=2, help="间隙（默认 2）")
    ap.add_argument("--out", type=str, default="results/uniform.json", help="输出 JSON 路径")
    args = ap.parse_args()

    payload = {
        "producer": "run_uniform.py",
        "gap": args.gap,
        "moduli": list(args.moduli),
        "runs": [],
    }
    for x in args.x:
        t0 = time.time()
        rep = uniform_report(x, moduli=tuple(args.moduli), gap=args.gap)
        rep["elapsed_s"] = round(time.time() - t0, 3)
        payload["runs"].append(rep)
        print(f"[uniform] x={x} q={args.moduli} elapsed={rep['elapsed_s']}s "
              f"twins={rep['twin_pairs_total']}", flush=True)

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2, sort_keys=True)
    print(f"[uniform] wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
