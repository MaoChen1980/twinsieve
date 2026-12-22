"""Twin-cluster admissibility hierarchy and the constellation counting law.

Produces ``results/cluster_law.json`` with three blocks:

1. **P1 -- density decomposition.**  ``li_n(x) = li_n_asympt(x) + K_n + o(1)``:
   the small-``t`` region of the Hardy--Littlewood counting integral is a
   constant contamination ``K_n`` that does not shrink with ``x`` but explodes
   relative to the integral itself as ``n`` grows (0.02 % at ``n = 2``,
   313 % at ``n = 6``, 80240 % at ``n = 8`` at ``x = 1e7``).

2. **P3 -- obstruction hierarchy.**  Twin clusters with ``r`` interior twin
   pairs have ``N = 2r + 4`` members; ``q = 2, 3`` never obstruct and every
   obstruction prime satisfies ``q <= N``.  Hence ``r = 1`` is decided by
   ``q = 5`` alone and ``r = 2`` admits the second layer ``q = 7``.

3. **P5 -- closed-form obstruction criterion (*).**  A cluster is obstructed
   at a prime ``q >= 5`` iff ``|C| + runs_q(C) == q`` with ``C = {6b mod q}``
   (the block residues) and ``runs_q(C)`` the number of maximal runs of ``C``
   in the cycle ``x -> x + 2 (mod q)``.  The runner cross-checks the closed
   form against the brute-force test on every shape of several layers and
   records the mismatch count (expected: 0).

4. **P2/P4 -- counting law.**  Measured counts of admissible clusters are
   compared, decade by decade, with ``S * (li_n_asympt(x1) - li_n_asympt(x0))``.

Usage::

    python run_clusters.py --out results/cluster_law.json --k-max 12 --x 10000000
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve.clusters import (block_offsets, enumerate_block_patterns,
                                obstruction_primes,
                                obstruction_primes_closed,
                                possible_obstruction_primes)
from twinsieve.hlcount import li_n_asympt, li_n_exact, primality_sieve
from twinsieve.sextuplet import count_shape_direct, exceptional_instances, series_detail

DECADES = [(10 ** j, 10 ** (j + 1)) for j in range(2, 8)]


def instance_positions(offsets, primality: np.ndarray, x: int) -> np.ndarray:
    """Start positions ``p <= x`` with ``p + o`` prime for every offset ``o``."""
    off = tuple(sorted({int(o) for o in offsets}))
    mask = primality[: x + 1].copy()
    for o in off:
        mask &= primality[o: o + x + 1]
    return np.flatnonzero(mask)


def density_block() -> dict:
    out = {}
    for n in (2, 3, 4, 5, 6, 7, 8):
        row = {}
        for x in (10 ** 6, 10 ** 7, 10 ** 8, 10 ** 9, 10 ** 10):
            e = li_n_exact(x, n)
            a = li_n_asympt(x, n)
            row["x=%d" % x] = {
                "exact": e,
                "asympt": a,
                "contamination": e - a,
                "contamination_relative": (e - a) / a if a else None,
            }
        out["n=%d" % n] = row
    return out


def cluster_block(r: int, k_max: int, x: int) -> dict:
    # r interior twin pairs + 2 endpoint pairs = r + 2 pairs = 2r + 4 members
    n_members = 2 * r + 4
    shapes = list(enumerate_block_patterns(r=r, k_max=k_max))
    pr = primality_sieve(x + 6 * k_max + 2)

    split = {"admissible": 0, "only_5": 0, "only_7": 0, "only_11": 0,
             "both_5_and_7": 0, "other": 0}
    rows = []
    per_decade_meas = np.zeros(len(DECADES))
    per_decade_pred = np.zeros(len(DECADES))
    total = 0
    for sh in shapes:
        obs = sh.obstruction_primes
        if not obs:
            split["admissible"] += 1
        elif obs == [5]:
            split["only_5"] += 1
        elif obs == [7]:
            split["only_7"] += 1
        elif obs == [11]:
            split["only_11"] += 1
        elif obs == [5, 7]:
            split["both_5_and_7"] += 1
        else:
            split["other"] += 1

        det = series_detail(sh.offsets)
        s = det.singular
        pos = instance_positions(sh.offsets, pr, x)
        total += int(pos.size)
        exc = []
        for q in obs:
            exc.extend(exceptional_instances(sh.offsets, q, max_n=x))
        for i, (x0, x1) in enumerate(DECADES):
            if x1 > x:
                continue
            per_decade_meas[i] += int(((pos >= x0) & (pos < x1)).sum())
            per_decade_pred[i] += s * (li_n_asympt(x1, n_members) - li_n_asympt(x0, n_members))
        rows.append({
            "blocks": list(sh.blocks),
            "offsets": list(sh.offsets),
            "obstruction_primes": obs,
            "admissible": sh.admissible,
            "S": s,
            "count": int(pos.size),
            "exceptions": exc,
        })

    decades = []
    for i, (x0, x1) in enumerate(DECADES):
        if x1 > x:
            break
        m = float(per_decade_meas[i])
        p = float(per_decade_pred[i])
        decades.append({
            "decade": "[%d,%d)" % (x0, x1),
            "measured": m,
            "predicted": p,
            "ratio": (m / p) if p > 0 else None,
        })

    adm_rows = [r for r in rows if r["admissible"]]
    adm_meas = sum(r["count"] for r in adm_rows)
    adm_pred_asympt = sum(r["S"] * li_n_asympt(x, n_members) for r in adm_rows)
    adm_pred_exact = sum(r["S"] * li_n_exact(x, n_members) for r in adm_rows)

    blocked = [r for r in rows if not r["admissible"]]
    return {
        "r": r,
        "n_members": n_members,
        "x": x,
        "n_shapes": len(shapes),
        "obstruction_split": split,
        "total_instances_all_shapes": total,
        "admissible_aggregate": {
            "measured": adm_meas,
            "predicted_asympt": adm_pred_asympt,
            "predicted_exact": adm_pred_exact,
            "ratio_asympt": (adm_meas / adm_pred_asympt) if adm_pred_asympt else None,
            "ratio_exact": (adm_meas / adm_pred_exact) if adm_pred_exact else None,
        },
        "decades": decades,
        "blocked_total_instances": sum(r["count"] for r in blocked),
        "blocked_exception_instances": sum(len(r["exceptions"]) for r in blocked),
        "rows": rows,
    }


def _mod7_rule(blocks) -> bool:
    """Independent mod-7 rule for 4-block clusters (see tests/test_clusters.py).

    Derived from (*) by hand: |C| <= 4 and runs_q(C) <= |C|, so |C| + runs = 7
    forces |C| = 4 (blocks pairwise distinct mod 7) and runs = 3, i.e. exactly
    one unordered pair of blocks differing by +-2 (mod 7).
    """
    bl = sorted({int(b) for b in blocks})
    if len(bl) != 4:
        raise ValueError("mod-7 rule derived for P = 4 blocks")
    if len({b % 7 for b in bl}) != 4:
        return False
    adj = sum(1 for i in range(4) for j in range(i + 1, 4)
              if (bl[i] - bl[j]) % 7 in (2, 5))
    return adj == 1


def closed_form_block(k_max_list=(8, 12, 16), mod7_k_max=(12, 20, 24),
                      q11_k_max=14) -> dict:
    """P5: closed-form criterion (*) vs. brute force, mod-7 rule, q = 11 layer."""
    out = {"layers": [], "total_shapes": 0, "total_mismatch": 0}

    for r in (1, 2, 3, 4):
        for k_max in k_max_list:
            n = 0
            mismatch = 0
            hist = {}
            for sh in enumerate_block_patterns(r=r, k_max=k_max):
                n += 1
                closed = obstruction_primes_closed(sh.blocks)
                brute = obstruction_primes(block_offsets(sh.blocks))
                if closed != brute:
                    mismatch += 1
                key = ",".join(str(q) for q in closed) if closed else "-"
                hist[key] = hist.get(key, 0) + 1
            out["layers"].append({
                "r": r, "n_members": 2 * r + 4, "k_max": k_max,
                "n_shapes": n, "mismatch": mismatch,
                "obstruction_histogram": hist,
            })
            out["total_shapes"] += n
            out["total_mismatch"] += mismatch

    out["mod7_rule"] = []
    for k_max in mod7_k_max:
        n = agree = 0
        for sh in enumerate_block_patterns(r=2, k_max=k_max):
            n += 1
            if _mod7_rule(sh.blocks) == (7 in sh.obstruction_primes):
                agree += 1
        out["mod7_rule"].append({"k_max": k_max, "n_shapes": n,
                                  "rule_agree": agree, "mismatch": n - agree})

    out["candidate_primes"] = {
        "P=%d (N=%d)" % (p, 2 * p): possible_obstruction_primes(p)
        for p in range(3, 9)
    }

    out["q11_layer"] = {}
    for r in (3, 4):
        n = 0
        hits = []
        for sh in enumerate_block_patterns(r=r, k_max=q11_k_max):
            n += 1
            if 11 in obstruction_primes_closed(sh.blocks):
                hits.append(list(sh.blocks))
        out["q11_layer"]["r=%d (N=%d) k_max=%d" % (r, 2 * r + 4, q11_k_max)] = {
            "n_shapes": n, "obstructed_mod11": len(hits),
            "examples": hits[:5],
        }

    out["hand_example_blocks_0_2_3_5_6_8"] = {
        "closed_form": obstruction_primes_closed((0, 2, 3, 5, 6, 8)),
        "brute_force": obstruction_primes(block_offsets((0, 2, 3, 5, 6, 8))),
    }
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default="results/cluster_law.json")
    ap.add_argument("--k-max", type=int, default=12)
    ap.add_argument("--x", type=int, default=10 ** 7)
    ap.add_argument("--no-closed-form", action="store_true",
                    help="skip the P5 closed-form cross-check block")
    args = ap.parse_args(argv)

    t0 = time.time()
    out = {
        "generated": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "k_max": args.k_max,
        "x": args.x,
        "P1_density_decomposition": density_block(),
    }
    print("P1 density decomposition done (%.1fs)" % (time.time() - t0), flush=True)
    for r in (1, 2):
        out["clusters_r=%d" % r] = cluster_block(r, args.k_max, args.x)
        print("clusters r=%d done (%.1fs)" % (r, time.time() - t0), flush=True)
    if not args.no_closed_form:
        out["P5_closed_form"] = closed_form_block()
        print("P5 closed form done (%.1fs)" % (time.time() - t0), flush=True)
    out["seconds"] = time.time() - t0

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("written %s in %.1fs" % (args.out, out["seconds"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
