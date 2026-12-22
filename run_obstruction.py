"""M2: run the graded obstruction strength spectrum (margin spectrum).

Single process, single thread (this machine is shared).

    python run_obstruction.py --out results/obstruction.json

What this produces
------------------
The admissibility criterion is a *binary* verdict: a shift set ``H`` is
admissible iff ``nu_q(H) < q`` for every prime ``q``.  M2 replaces that
verdict by the graded obstruction margin

    m_q(H) = q - nu_q(H)      (odd primes q)

so that ``m_q = 0`` means "obstructed at ``q``", ``m_q = 1`` means
"covers all but one residue class" (a near-blocking layer), and the
singular series becomes the *product of the margins*:

    delta_Q = prod_q (m_q / q) / (1 - 1/q)^k .

The output is therefore a **graded obstruction atlas**: for every size
``k`` the distribution of tightness (minimum margin) and of the tight
set, the best and worst shapes in singular-series terms, a
fixed-span sweep (so that different ``k`` are compared at equal span),
the seven project patterns positioned in the same coordinates, and a
cross-check of the margin formulation against the independent ``nu_q``
formulation of the truncated singular series.

Scope note (also written into the JSON): all ``delta`` values are
**project-truncated** at ``q_limit``; they are not the textbook
``C_k`` and must not be compared with published singular series.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve import margin, sievestate  # noqa: E402


#: The seven project patterns (production line M0's pattern family).
PATTERN_NAMES = ("twin", "gap4", "gap6", "gap8", "triplet", "quadruplet",
                 "sextuplet")


def _primes_upto(n: int) -> list[int]:
    """Primes up to ``n`` (trial division; small ranges only)."""
    out = []
    for q in range(2, n + 1):
        if margin._is_prime(q):
            out.append(q)
    return out


def _summarise_shapes(rows: list[dict], keep: int = 20) -> dict:
    """Keep the head and tail of the sorted shape list, drop the middle."""
    head = rows[:keep]
    tail = rows[-keep:] if len(rows) > keep else []
    return {"head": head, "tail": tail,
            "n_kept_head": len(head), "n_kept_tail": len(tail)}


def _spectrum_summary(spec: dict) -> dict:
    """Compact per-k summary of :func:`margin.spectrum`."""
    return {
        "k": spec["k"],
        "span_max": spec["span_max"],
        "q_limit": spec["q_limit"],
        "n_shapes": spec["n_shapes"],
        "n_admissible": spec["n_admissible"],
        "admissible_fraction": spec["admissible_fraction"],
        "min_margin_histogram": spec["min_margin_histogram"],
        "tight_set_histogram": spec["tight_set_histogram"],
        "delta_Q_best": spec["delta_Q_best"],
        "delta_Q_worst": spec["delta_Q_worst"],
        "delta_Q_spread_ratio": spec["delta_Q_spread_ratio"],
    }


def _fixed_span_sweep(span: int, ks, primes) -> list[dict]:
    """Admissible fraction versus ``k`` at a *fixed* span.

    Comparing different ``k`` while letting the span grow silently
    confounds "more members" with "wider search"; fixing the span
    removes that confound.
    """
    out = []
    for k in ks:
        shapes = list(margin.enumerate_tuples(k, span))
        adm = margin.admissible_tuples(k, span)
        out.append({
            "k": int(k),
            "span": int(span),
            "n_shapes": len(shapes),
            "n_admissible": len(adm),
            "admissible_fraction": (len(adm) / len(shapes)) if shapes else None,
        })
    return out


def _pattern_block(primes) -> dict:
    """The seven patterns positioned in margin coordinates."""
    out = {}
    for name in PATTERN_NAMES:
        pat = sievestate.PATTERNS[name]
        t = margin.tightness(pat, primes)
        direct = margin.singular_series_from_margins(pat, primes)
        nu_form = sievestate.truncated_singular_series(pat, primes)
        rel = abs(direct - nu_form) / abs(nu_form) if nu_form else None
        out[name] = {
            "offsets": list(pat),
            "k": len(pat),
            "min_margin_odd": t["min_margin"],
            "tight_primes_odd": t["tight_primes"],
            "admissible": t["admissible"],
            "margin_profile_odd": {
                str(q): m for q, m in t["margin_profile"].items() if q > 2},
            "delta_Q_direct": direct,
            "delta_Q_nu_form": nu_form,
            "rel_deviation_margin_vs_nu": rel,
        }
    return out


def _cross_check(ks, span_max: int, primes) -> dict:
    """Margin formulation vs ``nu`` formulation of the truncated series.

    Two independent implementations of the same number; the agreement
    is a check of the *identity* ``delta_Q = prod_q (m_q/q)(1-1/q)^-k``.
    """
    worst = 0.0
    worst_shape = None
    n = 0
    for k in ks:
        for offs in margin.admissible_tuples(k, span_max):
            a = margin.singular_series_from_margins(offs, primes)
            b = sievestate.truncated_singular_series(offs, primes)
            rel = abs(a - b) / abs(b) if b else None
            if rel is not None and rel > worst:
                worst = rel
                worst_shape = list(offs)
            n += 1
    return {
        "n_shapes_checked": n,
        "max_rel_deviation": worst,
        "worst_shape": worst_shape,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ks", type=int, nargs="*", default=[2, 3, 4, 5, 6])
    ap.add_argument("--span-max", type=int, default=36)
    ap.add_argument("--fixed-span", type=int, default=24)
    ap.add_argument("--q-limit", type=int, default=1000)
    ap.add_argument("--pattern-q-limit", type=int, default=200)
    ap.add_argument("--out", default="results/obstruction.json")
    args = ap.parse_args()

    t0 = time.time()
    primes = _primes_upto(int(args.q_limit))
    pattern_primes = _primes_upto(int(args.pattern_q_limit))

    per_k = []
    details = {}
    for k in args.ks:
        spec = margin.spectrum(k, int(args.span_max), primes=primes,
                               q_limit=int(args.q_limit))
        per_k.append(_spectrum_summary(spec))
        details[f"k{k}"] = _summarise_shapes(spec["shapes"])

    sweep = _fixed_span_sweep(int(args.fixed_span), args.ks, primes)
    patterns = _pattern_block(pattern_primes)
    cross = _cross_check([k for k in args.ks if k <= 5], int(args.span_max),
                          primes)

    payload = {
        "meta": {
            "production_line": "M2 -- graded obstruction strength (margin spectrum)",
            "delta_scale": ("project-truncated singular series at q_limit="
                            f"{args.q_limit}; NOT the textbook C_k and not "
                            "comparable with published singular series"),
            "q_limit": int(args.q_limit),
            "pattern_q_limit": int(args.pattern_q_limit),
            "span_max": int(args.span_max),
            "fixed_span": int(args.fixed_span),
            "ks": [int(k) for k in args.ks],
            "margin_definition": "m_q = q - nu_q (odd primes); m_q = 0 <=> obstructed",
            "identity": "delta_Q = prod_q (m_q/q) / (1 - 1/q)^k",
            "scope": ("finite-range enumeration; the twin-prime conjecture "
                      "remains open and nothing here proves or disproves it"),
        },
        "per_k": per_k,
        "per_k_shape_samples": details,
        "fixed_span_sweep": sweep,
        "patterns": patterns,
        "cross_check": cross,
        "elapsed_seconds": time.time() - t0,
    }

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)

    print(json.dumps({
        "out": args.out,
        "per_k": [{"k": s["k"], "n_shapes": s["n_shapes"],
                   "n_admissible": s["n_admissible"],
                   "admissible_fraction": s["admissible_fraction"],
                   "min_margin_histogram": s["min_margin_histogram"],
                   "delta_Q_spread_ratio": s["delta_Q_spread_ratio"]}
                  for s in per_k],
        "fixed_span_sweep": sweep,
        "patterns": {k: {"min_margin_odd": v["min_margin_odd"],
                         "tight_primes_odd": v["tight_primes_odd"],
                         "delta_Q_direct": v["delta_Q_direct"],
                         "rel_deviation_margin_vs_nu":
                             v["rel_deviation_margin_vs_nu"]}
                     for k, v in patterns.items()},
        "cross_check": cross,
        "elapsed_seconds": payload["elapsed_seconds"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
