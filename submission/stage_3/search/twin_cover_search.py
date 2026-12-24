"""Bounded covering-system search for twin-prime refutation certificates.

Object searched: a system S = nonempty set of odd moduli m in [3, M_max].
For odd n > max(S), modulus m kills n iff m | n or m | (n+2) (then n or
n+2 is composite, so (n, n+2) is not a twin pair).

Space: all nonempty subsets S of the pool with lcm(S) <= L_max.
For each S the program finds the least odd n >= N0 not killed by any m in S:
  - found  -> verdict WITNESS (S fails to cover)
  - none in a full period -> verdict COVERING (S covers all odd n >= N0)

A COVERING output is a globally valid refutation certificate (see README).
A run with zero COVERING certifies only that the bounded space contains no
covering system; it says nothing about the conjecture itself.

Deterministic: identical arguments produce a byte-identical manifest
(chain_sha256 covers every enumeration decision).

Exit codes: 0 = clean run, 3 = at least one covering found, 2 = bad args.
"""

import argparse
import hashlib
import json
import math
import os
import sys
import time


def next_odd_ge(x: int) -> int:
    return x if x % 2 == 1 else x + 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--m-max", type=int, default=43, help="odd moduli pool upper bound")
    ap.add_argument("--n0", type=int, default=0, help="odd search start; default m_max+2")
    ap.add_argument("--l-max", type=int, default=1_000_000, help="lcm cap defining the space")
    ap.add_argument("--prefix", type=int, default=500_000, help="odd n values pre-scanned")
    ap.add_argument("--out", default="manifest.json", help="output manifest path")
    args = ap.parse_args()

    m_max, l_max, p_ref = args.m_max, args.l_max, args.prefix
    if m_max < 3:
        print("error: --m-max must be >= 3", file=sys.stderr)
        return 2
    n0 = args.n0 if args.n0 else next_odd_ge(m_max + 2)
    if n0 % 2 == 0 or n0 <= m_max:
        print("error: --n0 must be odd and > --m-max (validity: killed n must exceed m)", file=sys.stderr)
        return 2
    max_odd_l = l_max if l_max % 2 == 1 else l_max - 1
    if p_ref < (max_odd_l + 1) // 2:
        print("error: --prefix too small to cover a full lcm period", file=sys.stderr)
        return 2

    pool = list(range(3, m_max + 1, 2))
    k = len(pool)

    t0 = time.time()
    # kill masks: masks[i] = bits of moduli killing odd n = n0 + 2*i
    masks = [0] * p_ref
    for i in range(p_ref):
        n = n0 + 2 * i
        mbit = 0
        for j, m in enumerate(pool):
            if n % m == 0 or (n + 2) % m == 0:
                mbit |= 1 << j
        masks[i] = mbit

    subsets_total = (1 << k) - 1
    lcm_arr = [0] * (1 << k)
    lcm_arr[0] = 1
    enumerated = 0
    lcm_pruned = 0
    checked = 0
    n_witness = 0
    coverings = []
    first_witnesses = []
    chain = hashlib.sha256()

    for mask in range(1, 1 << k):
        enumerated += 1
        lb = mask & -mask
        j = lb.bit_length() - 1
        prev = lcm_arr[mask ^ lb]
        lcm_val = prev // math.gcd(prev, pool[j]) * pool[j]
        lcm_arr[mask] = lcm_val
        if lcm_val > l_max:
            lcm_pruned += 1
            chain.update(f"{mask}:PRUNED\n".encode())
            continue
        checked += 1
        i = 0
        while i < p_ref and (masks[i] & mask):
            i += 1
        if i < p_ref:
            witness = n0 + 2 * i
            n_witness += 1
            if len(first_witnesses) < 10:
                first_witnesses.append(
                    {
                        "mask": mask,
                        "moduli": [m for jj, m in enumerate(pool) if mask >> jj & 1],
                        "first_uncovered_odd_n": witness,
                    }
                )
            chain.update(f"{mask}:WITNESS:{witness}\n".encode())
        else:
            coverings.append(
                {
                    "mask": mask,
                    "moduli": [m for jj, m in enumerate(pool) if mask >> jj & 1],
                    "lcm": lcm_val,
                }
            )
            chain.update(f"{mask}:COVERING:{lcm_val}\n".encode())

    runtime = time.time() - t0
    manifest = {
        "schema": "twin-cover-search/1",
        "params": {"m_max": m_max, "n0": n0, "l_max": l_max, "prefix": p_ref},
        "pool": pool,
        "space": {
            "subsets_total": subsets_total,
            "enumerated": enumerated,
            "lcm_pruned": lcm_pruned,
            "checked": checked,
            "completeness_ok": enumerated == subsets_total,
        },
        "verdicts": {"WITNESS": n_witness, "COVERING": len(coverings)},
        "coverings": coverings,
        "first_witnesses": first_witnesses,
        "chain_sha256": chain.hexdigest(),
    }

    out_dir = os.path.dirname(args.out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, indent=2, sort_keys=True)
        f.write("\n")

    print(f"pool={pool}")
    print(f"subsets_total={subsets_total} enumerated={enumerated} "
          f"lcm_pruned={lcm_pruned} checked={checked}")
    print(f"WITNESS={n_witness} COVERING={len(coverings)}")
    print(f"chain_sha256={manifest['chain_sha256']}")
    print(f"runtime_s={runtime:.1f}")
    print(f"manifest={args.out}")
    return 3 if coverings else 0


if __name__ == "__main__":
    sys.exit(main())
