"""Recompute the dimension-2 sifting limit and quantify the proof obstruction.

Usage::

    python run_sifting.py --out results/sifting.json

Outputs (JSON + stdout):

* the Selberg Lambda^2 Lambda^- sifting limit ``beta_2`` for kappa = 2,
  recomputed from the delay differential equation of Franze (2010) and checked
  against the published value 4.516;
* the barrier report: how deep the known sieves can sift versus how deep a
  twin prime proof has to sift.
"""

from __future__ import annotations

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve.barrier import barrier_report  # noqa: E402
from twinsieve.sifting import FRANZE_KAPPA2, sifting_limit  # noqa: E402


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="results/sifting.json")
    ap.add_argument("--u-hi", type=float, default=1.95)
    ap.add_argument("--u-steps", type=int, default=40)
    ap.add_argument("--skip-recompute", action="store_true",
                    help="only emit the barrier report")
    args = ap.parse_args(argv)

    payload = {"barrier": barrier_report()}

    if not args.skip_recompute:
        res = sifting_limit(u_hi=args.u_hi, u_steps=args.u_steps)
        payload["selberg_sifting_limit"] = {
            "kappa": 2,
            "beta_recomputed": res.beta,
            "u_recomputed": res.u_max,
            "a_recomputed": res.a_opt,
            "I_at_u": res.I_at_max,
            "published_reference": FRANZE_KAPPA2,
            "abs_beta_error": abs(res.beta - FRANZE_KAPPA2["beta"]),
            "matches_published": abs(res.beta - FRANZE_KAPPA2["beta"]) < 5e-3,
        }

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)

    sl = payload.get("selberg_sifting_limit")
    if sl:
        print(f"[sifting] Selberg Lambda^2 Lambda^- (kappa=2): "
              f"beta={sl['beta_recomputed']:.5f} "
              f"(published {sl['published_reference']['beta']}) "
              f"u={sl['u_recomputed']:.5f} "
              f"(published {sl['published_reference']['u']}) "
              f"a={sl['a_recomputed']:.6f} "
              f"(published {sl['published_reference']['a']})")
        print(f"[sifting] match_published={sl['matches_published']}")

    b = payload["barrier"]
    print(f"[barrier] twin prime proof needs z = x^{b['sifting_depth_needed']} "
          f"(beta = {b['beta_needed']})")
    print(f"[barrier] best known sifting limit beta_2 = {b['beta_known_dhr']} "
          f"-> can only sift to z = x^{b['sifting_depth_known']:.4f}")
    print(f"[barrier] level of distribution required at that depth: "
          f"D > {b['required_level']}")
    print("[barrier] s = log D / log z by available level:")
    for row in b["levels"]:
        print(f"           {row['name']:<42} D = x^{row['theta']:.4f}  "
              f"s = {row['s_logD_over_logz']:.4f}  "
              f"max depth x^{row['max_sifting_depth']:.4f}  "
              f"sufficient={row['sufficient']}")
    print(f"[barrier] {b['verdict']}")
    print(f"[run] wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
