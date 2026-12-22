#!/usr/bin/env python
"""Production line G2 runner: the sieve horizon and the last exceptions.

What this measures
------------------
The sieve-leftover layer (production line G) shows that a sieve cannot
certify a prime pair as long as some survivor has a composite member.
Line G quantifies *how much* of the survivor set is uncertified; this
runner answers the sharper question:

    at which sifting level z does the blind spot disappear, and what
    exactly are the last few survivors it fails on?

Two facts frame the answer:

* F1 (already established): if ``z >= isqrt(x+2)`` every z-rough
  ``m <= x+2`` is prime, so the leak is exactly 0.
* The smallest composite whose prime factors all exceed ``z`` is
  ``p(z)^2`` with ``p(z)`` the smallest prime ``> z``.  So the "naive
  horizon" is ``L(x) = largest prime p with p^2 <= x+2``.

But a composite only creates a blind spot if it can be *paired*: it has
to appear inside a pair ``(n, n+2)`` of z-rough numbers.  Hence the real
horizon ``z0(x)`` can sit below ``L(x)``, and the last uncertified
survivors have a very rigid shape.

Usage
-----
    python run_horizon.py --xs 100000,300000,1000000,3000000,10000000 \
                           --out results/leftover_horizon.json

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

from twinsieve.leftover import omega_values, z_rough_survivors  # noqa: E402
from twinsieve.sieve import base_primes  # noqa: E402


def _factorise(n, ps):
    """Prime factorisation of n (list, with multiplicity)."""
    out = []
    m = int(n)
    for p in ps:
        p = int(p)
        if p * p > m:
            break
        while m % p == 0:
            out.append(p)
            m //= p
    if m > 1:
        out.append(m)
    return out


def _largest_prime_at_most(n, ps):
    cands = ps[ps <= n]
    return int(cands[-1]) if cands.size else None


def _smallest_prime_at_most(n, ps):
    cands = ps[ps <= n]
    return int(cands[-1]) if cands.size else None


def scan_horizon(x, depth=20, gap=2):
    """Scan the sifting levels just below the naive horizon L(x).

    Returns a dict with every scanned level and the structure of the
    survivors the sieve fails to certify.
    """
    x = int(x)
    isq = int(math.isqrt(x + 2))
    ps = base_primes(isq + 2)
    L = _largest_prime_at_most(isq, ps)
    rows = []
    for z in range(L - depth, L + 1):
        if z < 3:
            continue
        surv = z_rough_survivors(x, z, ps, gap=gap)
        if surv.size == 0:
            rows.append({"z": z, "survivors": 0, "m11": 0, "uncertified": 0,
                         "leak": 0.0, "exceptions": []})
            continue
        om1 = omega_values(surv, ps)
        om2 = omega_values(surv + gap, ps)
        badmask = (om1 > 1) | (om2 > 1)
        bad = surv[badmask]
        exceptions = []
        for n in bad:
            n = int(n)
            f1 = _factorise(n, ps)
            f2 = _factorise(n + gap, ps)
            comp_is_first = len(f1) > 1
            comp = f1 if comp_is_first else f2
            partner = f2 if comp_is_first else f1
            exceptions.append({
                "n": n,
                "composite_member": "n" if comp_is_first else "n+%d" % gap,
                "composite_factors": comp,
                "partner_factors": partner,
                "partner_is_prime": len(partner) == 1,
                "composite_is_semiprime": len(comp) == 2,
            })
        n_bad = int(bad.size)
        rows.append({
            "z": z,
            "survivors": int(surv.size),
            "m11": int(surv.size) - n_bad,
            "uncertified": n_bad,
            "leak": n_bad / float(surv.size),
            "exceptions": exceptions,
        })
    last_bad = None
    for r in rows:
        if r["uncertified"] > 0:
            last_bad = r
    return {
        "x": x,
        "gap": gap,
        "isqrt_x_plus_2": isq,
        "L_naive_horizon": L,
        "z0_last_leaking_level": (last_bad["z"] if last_bad else None),
        "rows": rows,
        "last_bad": last_bad,
    }


def _claims(block):
    """Check the structural claims on one scanned block."""
    L = block["L_naive_horizon"]
    rows = {r["z"]: r for r in block["rows"]}
    leak_at_L = rows.get(L, {}).get("leak")
    last = block["last_bad"]
    exc = last["exceptions"] if last else []
    return {
        "leak_zero_at_L": leak_at_L == 0.0,
        "last_level_uncertified": (last["uncertified"] if last else 0),
        "last_level_leak": (last["leak"] if last else 0.0),
        "all_exceptions_semiprime": all(e["composite_is_semiprime"]
                                         for e in exc),
        "all_partners_prime": all(e["partner_is_prime"] for e in exc),
        "z0_below_L": (block["z0_last_leaking_level"] is None
                       or block["z0_last_leaking_level"] < L),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--xs", type=str,
                    default="100000,300000,1000000,3000000,10000000",
                    help="comma separated sifting ranges x")
    ap.add_argument("--depth", type=int, default=20,
                    help="how many levels below the naive horizon to scan")
    ap.add_argument("--gap", type=int, default=2,
                    help="even gap (2 = twin primes)")
    ap.add_argument("--out", type=str, default="results/leftover_horizon.json")
    args = ap.parse_args()

    xs = [int(v) for v in args.xs.split(",") if v.strip()]
    t0 = time.time()
    blocks = []
    for x in xs:
        blk = scan_horizon(x, depth=args.depth, gap=args.gap)
        blk["claims"] = _claims(blk)
        blocks.append(blk)
    elapsed = time.time() - t0

    payload = {
        "gap": args.gap,
        "xs": xs,
        "depth": args.depth,
        "blocks": blocks,
        "verdict": {
            "leak_zero_at_L_all": all(b["claims"]["leak_zero_at_L"]
                                      for b in blocks),
            "max_last_level_uncertified": max(
                b["claims"]["last_level_uncertified"] for b in blocks),
            "max_last_level_leak": max(b["claims"]["last_level_leak"]
                                       for b in blocks),
            "all_exceptions_semiprime": all(
                b["claims"]["all_exceptions_semiprime"] for b in blocks),
            "all_partners_prime": all(b["claims"]["all_partners_prime"]
                                       for b in blocks),
            "z0_below_L_all": all(b["claims"]["z0_below_L"] for b in blocks),
        },
        "notes": [
            "naive horizon L(x) = largest prime p with p^2 <= x+2: above it "
            "no z-rough composite m <= x+2 exists at all",
            "the real horizon z0(x) can be lower: a composite creates a "
            "blind spot only if it can be paired with a z-rough neighbour",
            "at the last leaking level every uncertified survivor has "
            "exactly one composite member, that member is a semiprime, "
            "and the partner is prime",
        ],
        "elapsed_s": elapsed,
    }
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), args.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with io.open(out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=2)

    print("%10s %6s %8s %8s %10s %10s %8s %s" % (
        "x", "L(x)", "z0", "|S|", "leak", "leak@L", "uncert", "shapes"))
    for b in blocks:
        last = b["last_bad"]
        rows = {r["z"]: r for r in b["rows"]}
        shapes = []
        if last:
            for e in last["exceptions"]:
                shapes.append("%s=%sx%s/%s" % (
                    e["composite_member"],
                    e["composite_factors"][0], e["composite_factors"][1],
                    "prime" if e["partner_is_prime"] else "comp"))
        print("%10d %6d %8s %8s %10s %10s %8s %s" % (
            b["x"], b["L_naive_horizon"], b["z0_last_leaking_level"],
            last["survivors"] if last else "-",
            "%.8f" % last["leak"] if last else "-",
            "%.8f" % rows[b["L_naive_horizon"]]["leak"],
            last["uncertified"] if last else 0, "; ".join(shapes)))
    print("elapsed %.1f s" % elapsed)
    print("wrote", out)


if __name__ == "__main__":
    main()
