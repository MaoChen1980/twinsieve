#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Produce ``results/interfaces.json`` -- production line Y (three interfaces).

The X line (see ``run_operators.py``) built the *machinery*: the
disjoint bilinear box theorem (X6) and the first operator that escapes the
multiplicative closure (X4, the representation count ``nu_B(u)``).  This
script runs the three **external** interfaces that were built on top of
it, so that people outside this repository can pick the results up in
their own language:

  * **Y1 -- Buchstab side** (``twinsieve.sieve_interface``)
    How much of the ``Omega = 3`` layer of the twin-sifted set does a
    family of disjoint bilinear boxes capture?  The coverage has the
    explicit integral form

        #{u in L3 : nu_B(u) >= 1}
            <= sum_{m prime in [M1,M2]} #{n : N1 <= n <= min(N2, x/m),
                                          n z-rough, Omega(n) = 2}

    i.e. the discrete form of ``int_{M1}^{M2} d(pi(t)) S(N1, min(N2, x/t))``,
    and the parity contamination removed from the twin-sifted set is
    reported next to it.

    **The impact on an upper-bound constant is conditional**: the factor
    ``1 - alpha`` multiplies the error constant only under the assumption
    that the sieve error term is proportional to the ``Omega = 3``
    contamination.  That proportionality is assumed, not proved, and the
    JSON flags it (``constant_impact_is_conditional``).

  * **Y2 -- Maynard--Tao shape generator** (``twinsieve.tuplegen``)
    A local search that maximises the singular series of an admissible
    ``k``-tuple, against the classical greedy-narrow baseline and two
    controls (a span-matched search and randomised narrow shapes).  The
    dense/greedy ratio is a **width effect**: the span-matched control
    stays at ratio 1 and the randomised narrow search finds nothing.  The
    dense shapes are **lower bounds**, never optima.

  * **Y3 -- Sieve-Trap benchmark** (``twinsieve.trapbench``)
    50 items (25 true statements, 25 traps), each judged by a recomputable
    checker.  This is a *self-contained* item set for testing the
    falsification behaviour of automated mathematical reasoners.

Usage:
    python run_interfaces.py --out results/interfaces.json
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import sys
import time
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve import sieve_interface as SI   # noqa: E402
from twinsieve import trapbench as TB         # noqa: E402
from twinsieve import tuplegen as TL          # noqa: E402


# ---------------------------------------------------------------------------
# Y1 grids
# ---------------------------------------------------------------------------
# Each box family is chosen to satisfy the four conditions of the
# disjoint bilinear box theorem X6 whenever the grid allows it:
#   M1 >= 2, M2 < N1, M2 < p1(z)^2, N2 < p1(z)^(t+1)
# (p1 = least prime above z).  The grid label records the tier.
Y1_GRIDS = [
    # (x, z, gap, boxes, tier)
    (20000, 3, 2, [(6, 24, 30, 120)], 2),
    (20000, 3, 6, [(6, 24, 30, 120)], 2),
    (20000, 7, 2, [(30, 99, 300, 999)], 2),
    (20000, 7, 6, [(30, 99, 300, 999)], 2),
    (50000, 11, 2, [(32, 120, 1000, 2000)], 2),
    (50000, 30, 2, [(32, 120, 1000, 9000)], 2),
    (50000, 30, 6, [(32, 120, 1000, 9000)], 2),
]


def run_y1() -> dict:
    """Run the Buchstab-side bookkeeping on the fixed grid."""
    grids = []
    for x, z, gap, boxes, tier in Y1_GRIDS:
        rep = SI.buchstab_deduction(x, z, gap, boxes)
        bound = SI.coverage_integral_bound(x, z, boxes)
        grids.append({
            "x": x,
            "z": z,
            "gap": gap,
            "boxes": [list(b) for b in boxes],
            "x6_tier": tier,
            "n_twin_sifted": rep["n_twin_sifted"],
            "n_omega3": rep["n_omega3"],
            "n_omega3_both_sides": rep["n_omega3_both_sides"],
            "n_covered": rep["n_covered"],
            "n_covered_omega3": rep["n_covered_omega3"],
            "alpha_omega3_coverage": rep["alpha_omega3_coverage"],
            "odd_contamination_before": rep["odd_contamination_before"],
            "odd_contamination_after": rep["odd_contamination_after"],
            "odd_contamination_removed": rep["odd_contamination_removed"],
            "parity_sum_before": rep["parity_sum_before"],
            "constant_impact_factor": rep["constant_impact_factor"],
            "constant_impact_is_conditional": rep["constant_impact_is_conditional"],
            "conditionality_note": rep["conditionality_note"],
            "integral_pair_bound_total": bound["pair_bound_total"],
            "integral_bound_dominates_coverage": (
                bound["pair_bound_total"] >= rep["n_covered_omega3"]),
            "n_zrough_semiprimes": bound["n_zrough_semiprimes"],
        })
    alphas = [g["alpha_omega3_coverage"] for g in grids
              if g["alpha_omega3_coverage"] is not None]
    return {
        "grids": grids,
        "summary": {
            "n_grids": len(grids),
            "alpha_min": min(alphas) if alphas else None,
            "alpha_max": max(alphas) if alphas else None,
            "n_grids_with_empty_omega3_layer": sum(
                1 for g in grids if g["alpha_omega3_coverage"] is None),
            "all_integral_bounds_dominate": all(
                g["integral_bound_dominates_coverage"] for g in grids),
            "all_impacts_marked_conditional": all(
                g["constant_impact_is_conditional"] for g in grids),
        },
    }


# ---------------------------------------------------------------------------
# Y2 table
# ---------------------------------------------------------------------------
Y2_KS = [50, 75, 100, 125, 150, 175, 200]


def run_y2(iterations: int = 800, seed: int = 20261223,
           rand_trials: int = 60) -> dict:
    """Run the greedy / dense / matched / randomised comparison table."""
    table = []
    for k in Y2_KS:
        r = TL.compare_k(k, iterations=iterations, seed=seed,
                         rand_trials=rand_trials)
        table.append({
            "k": r["k"],
            "greedy_offsets": r["greedy_offsets"],
            "greedy_span": r["greedy_span"],
            "greedy_singular_series": r["greedy_singular_series"],
            "greedy_rho_min": r["greedy_rho_min"],
            "greedy_tight_primes": r["greedy_tight_primes"],
            "dense_offsets": r["dense_offsets"],
            "dense_span": r["dense_span"],
            "dense_singular_series": r["dense_singular_series"],
            "dense_rho_min": r["dense_rho_min"],
            "dense_tight_primes": r["dense_tight_primes"],
            "matched_offsets": r["matched_offsets"],
            "matched_span": r["matched_span"],
            "matched_singular_series": r["matched_singular_series"],
            "matched_rho_min": r["matched_rho_min"],
            "density_ratio_dense_over_greedy": r["density_ratio_dense_over_greedy"],
            "density_ratio_matched_over_greedy": r["density_ratio_matched_over_greedy"],
            "density_ratio_randgreedy_over_greedy": r["density_ratio_randgreedy_over_greedy"],
            "span_ratio_dense_over_greedy": r["span_ratio_dense_over_greedy"],
            "randgreedy_trials": r["randgreedy_trials"],
            "randgreedy_successes": r["randgreedy_successes"],
            "B_k": r["B_k"],
            "dense_attains_floor": r["dense_attains_floor"],
            "greedy_attains_floor": r["greedy_attains_floor"],
            "is_lower_bound": True,
        })
    return {
        "table": table,
        "summary": {
            "ks": Y2_KS,
            "iterations": iterations,
            "seed": seed,
            "rand_trials": rand_trials,
            "Q_SERIES": TL.Q_SERIES,
            "Q_TAIL": TL.Q_TAIL,
            "density_ratio_dense_over_greedy_max": max(
                t["density_ratio_dense_over_greedy"] for t in table),
            "all_span_matched_controls_equal_greedy": all(
                t["density_ratio_matched_over_greedy"] is not None
                and abs(t["density_ratio_matched_over_greedy"] - 1.0) < 1e-9
                for t in table),
            "all_random_narrow_controls_failed": all(
                t["randgreedy_successes"] == 0 for t in table),
            "interpretation": (
                "The dense/greedy ratio is a WIDTH effect: the span-matched "
                "control stays at ratio 1 and the randomised narrow search "
                "finds no admissible shape at all.  The dense shapes are "
                "LOWER BOUNDS for the optimum density, not optima, and no "
                "bounded-gap theorem follows."),
        },
    }


# ---------------------------------------------------------------------------
# Y3 benchmark
# ---------------------------------------------------------------------------

def run_y3() -> dict:
    """Recompute the whole Sieve-Trap benchmark."""
    rep = TB.benchmark_report()
    per_family: dict[str, dict] = {}
    for res in rep["results"]:
        fam = per_family.setdefault(res["family"], {"n": 0, "n_ok": 0})
        fam["n"] += 1
        fam["n_ok"] += 1 if res["ok"] else 0
    return {
        "n_items": rep["n_items"],
        "n_true": rep["n_true"],
        "n_false": rep["n_false"],
        "n_ok": rep["n_ok"],
        "n_failed": rep["n_failed"],
        "families": rep["families"],
        "per_family": per_family,
        "items": [
            {"id": r["id"], "family": r["family"], "truth": r["truth"],
             "verdict": r["verdict"], "ok": r["ok"]}
            for r in rep["results"]
        ],
        "scope_note": (
            "Self-contained item set with recomputable checkers.  It has "
            "been validated against this repository's own recomputation; "
            "it is NOT yet validated against third-party reasoners, so it "
            "is a benchmark seed, not a finished blind protocol."),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default="results/interfaces.json")
    ap.add_argument("--iterations", type=int, default=800)
    ap.add_argument("--seed", type=int, default=20261223)
    ap.add_argument("--rand-trials", type=int, default=60)
    args = ap.parse_args()

    t0 = time.time()
    y1 = run_y1()
    y2 = run_y2(iterations=args.iterations, seed=args.seed,
                rand_trials=args.rand_trials)
    y3 = run_y3()
    elapsed = time.time() - t0

    payload = {
        "meta": {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "elapsed_s": round(elapsed, 3),
            "platform": platform.platform(),
            "python": platform.python_version(),
            "production_line": "Y (three external interfaces: Buchstab side / "
                               "Maynard-Tao shapes / Sieve-Trap benchmark)",
            "mode": "single process, sequential",
            "sources": {
                "Y1": "own measurement on the stated finite grid; the "
                      "coverage bound is the discrete form of the integral "
                      "int_{M1}^{M2} d(pi(t)) S(N1, min(N2, x/t)) stated in "
                      "twinsieve.sieve_interface",
                "Y1_conditionality": "the factor (1 - alpha) on an upper "
                                     "bound constant is CONDITIONAL: the "
                                     "proportionality between the sieve error "
                                     "term and the Omega=3 contamination is "
                                     "an assumption of this module, not a "
                                     "theorem",
                "Y2": "own measurement: the singular series is the truncated "
                      "product at a fixed truncation Q = 2000 with a "
                      "shape-independent tail up to 200000; the greedy / "
                      "dense / matched / randomised shapes are all "
                      "recomputed and re-verified for admissibility",
                "Y2_interpretation": "the dense/greedy ratio is a WIDTH "
                                     "effect (span-matched control = 1, "
                                     "randomised narrow control = 0 hits); "
                                     "the dense shapes are LOWER BOUNDS",
                "Y3": "own recomputation of 50 items (25 true statements, 25 "
                      "traps), each with a recomputable checker",
                "expectations": "the interface numbers are measurements on "
                                "the stated grids; the theorems they build "
                                "on (X6, X7) are proved in "
                                "twinsieve.operators and are not re-proved "
                                "here",
            },
            "claims": {
                "Y1_claim": "a family of disjoint bilinear boxes captures a "
                            "measurable fraction of the Omega=3 layer of the "
                            "twin-sifted set, and the integral form of the "
                            "capture rate is an explicit upper bound",
                "Y1_not_claimed": "no classical upper-bound constant "
                                  "(3.29956 or any other) is claimed to have "
                                  "been improved; the impact is conditional",
                "Y2_claim": "for k = 50..200 the classical greedy-narrow "
                            "shape is beaten by a wider admissible shape; the "
                            "gain is attributable to the width, not to the "
                            "search heuristic",
                "Y2_not_claimed": "no bounded-gap theorem; the dense shapes "
                                  "are lower bounds only",
                "Y3_claim": "a 50-item trap set with recomputable checkers "
                            "for testing falsification behaviour of "
                            "automated mathematical reasoners",
                "Y3_not_claimed": "not yet a validated third-party "
                                  "benchmark (no external reasoner has been "
                                  "run against it)",
            },
            "scope": {
                "Y1_grids": "x <= 50000, z in {3,7,11,30}, gap in {2,6}, one "
                            "box family per grid; finite-range coverage "
                            "measurements",
                "Y2_ks": "k in {50,75,100,125,150,175,200}, seed 20261223, "
                         "800 iterations, 60 randomised narrow trials",
                "Y3": "50 items, all re-verified in this run",
                "general": "none of the three interfaces proves or refutes "
                           "the twin prime conjecture; all numbers are "
                           "finite-range measurements with their grids "
                           "recorded next to them",
            },
        },
        "interfaces": {"Y1_buchstab": y1, "Y2_tuplegen": y2, "Y3_trapbench": y3},
    }

    out = args.out
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")
    print("wrote %s" % out)
    print("Y1 grids: %d  alpha range: %s .. %s" % (
        y1["summary"]["n_grids"], y1["summary"]["alpha_min"],
        y1["summary"]["alpha_max"]))
    print("Y2 ks: %s" % (y2["summary"]["ks"],))
    print("Y3 items: %d ok: %d failed: %d" % (
        y3["n_items"], y3["n_ok"], y3["n_failed"]))
    print("elapsed_s: %.1f" % elapsed)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
