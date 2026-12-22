"""E18: the *interior* structure of distance-``6k`` twin pairs.

Background
----------
A twin pair at distance ``6k`` is the 4-tuple ``{0, 2, 6k, 6k+2}``.  Such a
pair may carry *interior* twin pairs, i.e. twin pairs at distance ``6m``
with ``1 <= m < k``.  The measured quantity is

    P_obs(k) = 1 - interior_union[k] / B_k,

the fraction of distance-``6k`` twin pairs that carry **no** interior twin
pair.  ``B_k`` counts *all* twin pairs at distance ``6k`` (consecutive or
not), ``interior_union[k]`` counts those carrying at least one interior
twin pair.

Three models are compared against the measurement:

``arith_independence``
    the HL conditional ("conditional gap factor") model
    ``prod_m (1 - q_m(t))`` with the *arithmetic* rate
    ``q_m(t) = (S_ext(k,m)/S_k) / log(t)^2`` -- the rate at position ``m``
    carries the singular-series ratio of the 6-tuple ``H(k,m)``;

``arith_poisson``
    the same arithmetic rates, but combined as ``exp(-sum_m q_m(t))``;

``const_independence`` / ``const_poisson``
    the same two combination rules but with an *m-independent* rate
    ``12 C_2 / log(t)^2`` (the twin-pair rate ``2 C_2 / log^2 t`` times the
    6 blocks per step), i.e. the model that ignores the arithmetic
    dependence of the interior positions.

The difference between the ``arith_*`` and ``const_*`` families is a
*prediction of arithmetic structure*: positions ``m`` whose 6-tuple
``H(k,m)`` is obstructed (mod 5) must have rate exactly ``0`` and must
therefore never occur in the data.  That prediction is checked directly
against the measured ``interior[(k,m)]`` counts.

Everything is single process, single thread.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve.collect import collect_twins  # noqa: E402
from twinsieve.sextuplet import (  # noqa: E402
    exceptional_instances,
    four_tuple_series_many,
    obstruction_rule,
    shape_offsets,
    six_tuple_series_many,
    twin_gap_structure,
)

C2 = 0.6601618158468695          # OEIS A005597
TWO_C2 = 2.0 * C2
#: rate of one interior twin position under the "no arithmetic structure"
#: model: the twin-pair rate 2 C_2 / log^2 t, times 6 blocks per step.
CONST_RATE_FACTOR = 6.0 * TWO_C2


def decade_grid(x: float, t0: float = 5.0, npts: int = 4001) -> np.ndarray:
    """Grid of ``t`` values, dense per decade, from ``t0`` to ``x``."""
    xs: list[np.ndarray] = []
    a = float(t0)
    while a < x:
        b = min(a * 10.0, x)
        xs.append(np.linspace(a, b, npts))
        if b >= x:
            break
        a = b
    return np.concatenate(xs)


def constant_rate_fractions(k: int, x: float, t0: float = 5.0,
                            npts: int = 4001) -> dict:
    """Model fractions for the *m-independent* rate ``12 C_2 / log^2 t``.

    Mirrors :func:`twinsieve.sextuplet.model_fractions` but with a constant
    per-position rate, so that the two families differ only in whether the
    arithmetic (singular-series) dependence of the interior positions is
    kept.
    """
    k = int(k)
    if k <= 1:
        return {"independence": 1.0, "poisson_rate": 1.0}
    grid = decade_grid(x, t0, npts)
    l2 = np.log(grid) ** 2
    w = 1.0 / (l2 ** 2)
    q = np.clip(CONST_RATE_FACTOR / l2, 0.0, 1.0)
    f_indep = (1.0 - q) ** (k - 1)
    f_pois = np.exp(-(k - 1) * q)
    den = float(np.trapezoid(w, grid))
    return {
        "independence": float(np.trapezoid(f_indep * w, grid) / den),
        "poisson_rate": float(np.trapezoid(f_pois * w, grid) / den),
    }


def observed_interior_starts(twins: np.ndarray, m: int, k: int) -> np.ndarray:
    """Twin starts ``t`` with ``t``, ``t+6m`` and ``t+6k`` all twin starts.

    ``m`` is the interior position, ``k`` the outer distance (``1 <= m < k``).
    """
    S = np.asarray(twins, dtype=np.int64)
    if S.size == 0:
        return np.zeros(0, dtype=np.int64)
    both = np.intersect1d(S, S - 6 * m, assume_unique=True)
    if both.size == 0:
        return np.zeros(0, dtype=np.int64)
    return np.intersect1d(both, S - 6 * k, assume_unique=True)


def z_two_prop(obs: float, n: int, p: float) -> float | None:
    """z-score of an observed proportion against a binomial prediction."""
    if n <= 0 or not (0.0 < p < 1.0):
        return None
    sd = math.sqrt(p * (1.0 - p) / n)
    if sd <= 0:
        return None
    return (obs - p) / sd


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--collect-max", type=int, default=10_000_000)
    ap.add_argument("--k-max", type=int, default=40)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--out", default="results/interior_model.json")
    args = ap.parse_args()

    t0 = time.time()
    x_max = float(args.collect_max)
    k_max = int(args.k_max)

    twins = collect_twins(int(x_max), workers=args.workers)
    struct = twin_gap_structure(twins, k_max)

    S4 = four_tuple_series_many(k_max)
    S6, info = six_tuple_series_many(k_max)

    rows = []
    mismatches = []
    for k in range(1, k_max + 1):
        n_pairs = int(struct.b_k.get(k, 0))
        n_interior = int(struct.interior_union.get(k, 0))
        n_clean = n_pairs - n_interior
        p_obs = (n_clean / n_pairs) if n_pairs else None

        s_k = float(S4[k]) if k < len(S4) else 0.0
        s_ext_row = S6[k] if k < S6.shape[0] else np.zeros(k_max + 1)

        from twinsieve.sextuplet import model_fractions
        if k >= 2 and s_k > 0:
            mf = model_fractions(k, s_k, s_ext_row, x_max)
            arith_ind = float(mf["independence"])
            arith_pois = float(mf["poisson_rate"])
        else:
            arith_ind = 1.0
            arith_pois = 1.0
        cm = constant_rate_fractions(k, x_max)
        const_ind = float(cm["independence"])
        const_pois = float(cm["poisson_rate"])

        # arithmetic prediction: obstructed positions must never occur
        # (except for the exceptional instances where a member equals the
        # obstruction prime itself -- those are enumerated explicitly).
        obstructed = []
        admissible = []
        for m in range(1, k):
            q = obstruction_rule(k, m)
            starts = observed_interior_starts(twins, m, k)
            obs = int(len(starts))
            cross = int(struct.interior.get((k, m), 0))
            if cross != obs:
                mismatches.append({"k": k, "m": m, "structure_count": cross,
                                    "recomputed_count": obs})
            if q is not None:
                exc = exceptional_instances(shape_offsets(k, m), int(q),
                                            max_n=int(x_max))
                exc_p = {rec["p"] for rec in exc}
                unexplained = [int(t) for t in starts if int(t) not in exc_p]
                obstructed.append({
                    "m": m, "obstruction_prime": int(q),
                    "observed_interior": obs,
                    "observed_starts": [int(t) for t in starts],
                    "exceptional_starts": sorted(exc_p),
                    "unexplained_starts": unexplained,
                })
            else:
                admissible.append({"m": m, "observed_interior": obs})

        rows.append({
            "k": k,
            "n_pairs": n_pairs,
            "n_with_interior": n_interior,
            "n_clean": n_clean,
            "p_observed": p_obs,
            "model_arith_independence": arith_ind,
            "model_arith_poisson": arith_pois,
            "model_const_independence": const_ind,
            "model_const_poisson": const_pois,
            "z_arith_independence": (z_two_prop(p_obs, n_pairs, arith_ind)
                                     if p_obs is not None else None),
            "z_arith_poisson": (z_two_prop(p_obs, n_pairs, arith_pois)
                                 if p_obs is not None else None),
            "z_const_independence": (z_two_prop(p_obs, n_pairs, const_ind)
                                     if p_obs is not None else None),
            "z_const_poisson": (z_two_prop(p_obs, n_pairs, const_pois)
                                 if p_obs is not None else None),
            "obstructed_positions": obstructed,
            "admissible_positions": admissible,
        })

    # --- direct arithmetic prediction check ---------------------------------
    violations = []
    for row in rows:
        for rec in row["obstructed_positions"]:
            if rec["unexplained_starts"]:
                violations.append({"k": row["k"], **rec})

    # how much does the arithmetic structure matter at all?
    ratio_spread = []
    for k in range(2, k_max + 1):
        s_k = float(S4[k])
        if s_k <= 0:
            continue
        vals = [float(S6[k][m]) / s_k for m in range(1, k)
                if obstruction_rule(k, m) is None]
        if vals:
            ratio_spread.append({
                "k": k,
                "n_admissible": len(vals),
                "min": min(vals), "max": max(vals),
                "mean": float(np.mean(vals)),
                "const_reference": CONST_RATE_FACTOR,
                "rel_spread": (max(vals) - min(vals)) / float(np.mean(vals)),
            })

    out = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "collect_max": x_max,
        "k_max": k_max,
        "c2": C2,
        "const_rate_factor": CONST_RATE_FACTOR,
        "data": {
            "twin_pairs": int(twins.size),
            "total_distance_pairs": int(sum(struct.b_k.values())),
        },
        "series": {
            "S_k": [float(v) for v in S4[:k_max + 1]],
            "S6_blocked_count": int(len(info.get("obstruction", {}))),
        },
        "per_k": rows,
        "admissibility_prediction": {
            "obstructed_positions": int(sum(len(r["obstructed_positions"])
                                            for r in rows)),
            "violations": violations,
            "note": ("an obstructed 6-tuple shape H(k,m) cannot occur except "
                     "for exceptional instances where one member equals the "
                     "obstruction prime itself"),
        },
        "count_cross_check": {
            "mismatches": mismatches,
            "note": ("recomputed interior counts (run_interior) vs "
                     "twinsieve.sextuplet.twin_gap_structure"),
        },
        "arithmetic_spread": ratio_spread,
    }
    out["verdict"] = verdict(out)

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2, ensure_ascii=False)

    print(json.dumps(out["verdict"], indent=2, ensure_ascii=False))
    print(f"wrote {args.out}  ({time.time() - t0:.1f}s)")
    return 0


def verdict(out: dict) -> dict:
    """Machine-readable verdict."""
    rows = [r for r in out["per_k"] if r["n_pairs"] >= 30]
    v: dict = {}

    def worst(key: str):
        vals = [(abs(r[key]), r["k"]) for r in rows if r.get(key) is not None]
        if not vals:
            return {"max_abs_z": None, "worst_k": None, "n_rows": 0}
        m, k = max(vals)
        return {"max_abs_z": float(m), "worst_k": int(k), "n_rows": len(vals)}

    v["model_arith_independence"] = worst("z_arith_independence")
    v["model_arith_poisson"] = worst("z_arith_poisson")
    v["model_const_independence"] = worst("z_const_independence")
    v["model_const_poisson"] = worst("z_const_poisson")

    viol = out["admissibility_prediction"]["violations"]
    v["admissibility_prediction"] = {
        "status": "violated" if viol else "confirmed",
        "n_obstructed_positions": out["admissibility_prediction"]
        ["obstructed_positions"],
        "n_violations": len(viol),
        "violations": viol[:20],
    }

    spread = out["arithmetic_spread"]
    v["arithmetic_spread"] = {
        "max_rel_spread": max((s["rel_spread"] for s in spread), default=None),
        "median_rel_spread": (float(np.median([s["rel_spread"] for s in spread]))
                               if spread else None),
        "note": ("relative spread of S_ext(k,m)/S_k over the admissible "
                 "interior positions m; 0 would mean the arithmetic "
                 "structure of the interior positions is invisible"),
    }
    return v


if __name__ == "__main__":
    raise SystemExit(main())
