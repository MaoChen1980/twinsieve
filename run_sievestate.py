"""M0: run the unified sieve state over the project's pattern family.

Single process, single thread (this machine is shared).

    python run_sievestate.py --x 1000000 --out results/sievestate.json

The output is the *navigation matrix*: for every pattern family, every
layer of the unified state at every level.  It is the artifact that lets
the project's open propositions (which live in different production
lines) be compared on a single object.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve import sievestate  # noqa: E402
from twinsieve.hlcount import primality_sieve  # noqa: E402
from twinsieve.sieve import base_primes  # noqa: E402
from twinsieve.singular import singular_series  # noqa: E402


#: Which production line owns which layer of the unified state.
LAYER_OWNERS = {
    "L1 obstruction": "E line (admissibility / closed-form criterion (*))",
    "L2 density": "H7 / I line (local density, singular series)",
    "L3 class structure": "I line (admissible class counts)",
    "L4 survivors / leak": "G line (leftover profile, leak)",
    "L5 certification": "H line (certified count identity H1)",
    "L6 parity blindness": "J line (blindness certificate J1 / J3)",
    "L7 horizon": "G2 line (last leaking level z0)",
}


def _density_convergence(pattern, primes, full: float) -> dict:
    """How fast the truncated singular series approaches its limit."""
    rows = sievestate.density_profile(pattern, primes)
    rows = [r for r in rows if r["delta_Q"] > 0.0]
    hit = None
    for r in rows:
        if abs(r["delta_Q"] - full) / abs(full) < 0.01:
            hit = r["Q"]
            break
    return {
        "delta_full_truncated": rows[-1]["delta_Q"] if rows else None,
        "Q_within_1pct_of_full": hit,
        "profile_sample": [
            {"Q": r["Q"], "delta_Q": r["delta_Q"], "nu_q": r["nu_q"]}
            for r in rows if r["Q"] in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31,
                                        97, 997, 9973)
        ],
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--x", type=int, default=1_000_000)
    ap.add_argument("--levels", type=int, nargs="*",
                    default=[30, 100, 1000])
    ap.add_argument("--horizon-x", type=int, default=200_000,
                    help="x used for the horizon scan (small: it factorises)")
    ap.add_argument("--out", default="results/sievestate.json")
    args = ap.parse_args()

    t0 = time.time()
    x = int(args.x)
    is_prime = primality_sieve(x + 32)
    primes_all = base_primes(max(max(args.levels), 100_000))

    states = {}
    densities = {}
    for name, pattern in sievestate.PATTERNS.items():
        gap = (pattern[1] - pattern[0]) if sievestate.is_two_member(pattern) \
            else None
        rows = []
        for z in args.levels:
            st = sievestate.sieve_state(pattern, x, int(z), is_prime,
                                         gap=gap)
            rows.append(st)
        states[name] = {
            "pattern": list(pattern),
            "admissible": rows[0]["admissible"],
            "obstruction_primes": rows[0]["obstruction_primes"],
            "min_nu_surplus": rows[0]["min_nu_surplus"],
            "critical_prime": rows[0]["critical_prime"],
            "levels": rows,
        }
        try:
            full = singular_series(list(pattern))
        except Exception:  # pragma: no cover - defensive
            full = None
        densities[name] = {
            "singular_series_project": full,
            **_density_convergence(pattern, primes_all, full
                                   if full else 1.0),
        }

    # horizon layer (gap only): where does the sieve stop hiding
    horizons = {}
    try:
        import run_horizon
        for gap in (2, 4, 6, 8):
            h = run_horizon.scan_horizon(int(args.horizon_x), depth=20,
                                         gap=gap)
            last_bad = h.get("last_bad") or {}
            horizons[f"gap{gap}"] = {
                "x": int(args.horizon_x),
                "L_naive_horizon": h.get("L_naive_horizon"),
                "z0_last_leaking_level": h.get("z0_last_leaking_level"),
                "z0_below_L": (None if h.get("L_naive_horizon") is None
                               or h.get("z0_last_leaking_level") is None
                               else int(h["L_naive_horizon"])
                               - int(h["z0_last_leaking_level"])),
                "last_bad_leak": last_bad.get("leak"),
                "last_bad_uncertified": last_bad.get("uncertified"),
                "exceptions_all_semiprime": all(
                    e.get("composite_is_semiprime")
                    for e in (last_bad.get("exceptions") or []))
                if last_bad.get("exceptions") else None,
                "exceptions_all_partners_prime": all(
                    e.get("partner_is_prime")
                    for e in (last_bad.get("exceptions") or []))
                if last_bad.get("exceptions") else None,
            }
    except Exception as exc:  # pragma: no cover - defensive
        horizons = {"error": repr(exc)}

    # cross-layer regularity: the density layer is a function of the
    # obstruction layer (the covering-number profile).  Patterns with the
    # same nu-profile must have the same truncated singular series.
    groups: dict[str, list[str]] = {}
    for name, pattern in sievestate.PATTERNS.items():
        prof = tuple(sievestate.nu_vector(pattern, primes_all[:25]).values())
        groups.setdefault(repr(prof), []).append(name)
    cross_layer = []
    for prof, names in groups.items():
        deltas = {n: states[n]["levels"][0]["delta_Q"] for n in names}
        cross_layer.append({
            "patterns": names,
            "same_delta_Q": len(set(round(v, 12) for v in deltas.values())) == 1,
            "delta_Q": deltas,
        })

    payload = {
        "x": x,
        "levels": [int(z) for z in args.levels],
        "layer_owners": LAYER_OWNERS,
        "patterns": states,
        "density": densities,
        "cross_layer": cross_layer,
        "horizon": horizons,
        "elapsed_seconds": time.time() - t0,
    }

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)

    summary = {}
    for name, blk in states.items():
        lv = blk["levels"][0]
        summary[name] = {
            "admissible": blk["admissible"],
            "delta_Q": lv["delta_Q"],
            "survivors": lv["survivors"],
            "certified": lv["certified"],
            "residual": lv["certified_residual"],
            "leak": round(lv["leak_fraction"], 6),
        }
    print(json.dumps({
        "out": args.out,
        "x": x,
        "levels": payload["levels"],
        "summary": summary,
        "horizon": horizons,
        "elapsed_seconds": payload["elapsed_seconds"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
