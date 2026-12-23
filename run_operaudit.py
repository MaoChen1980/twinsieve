"""O line: boundary audit of operator clusters 3 and 4.

Single process, single thread: this machine is shared.

    python run_operaudit.py --collect-max 10000000 --workers 1 \
        --k-max 1000 --out results/operaudit.json

The audit answers one question for each of the two candidate operator
clusters proposed in ``docs/REPORT.md`` section 12.1.2: does the candidate
carry any *incremental discriminative power* over the channels the project
already has?  Both answers are negative, and the decisive experiment for
the residual dispersion deficit (conditioning on the residue class) is
reported alongside.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve import transfer  # noqa: E402
from twinsieve.collect import collect_twins  # noqa: E402
from twinsieve.singular import (quadruplet_singular_series_many,  # noqa: E402
                                singular_series, twin_gap_singular_series_many)


def _series_consistency(k_max: int) -> dict:
    """Cross-validate the general twin-gap series.

    * at ``M = 6`` it must reproduce the quadruplet series *exactly*;
    * at ``M = 30`` and ``M = 210`` it must agree with the brute-force
      product :func:`twinsieve.singular.singular_series` evaluated on the
      constellation ``{0, 2, M k, M k + 2}``.
    """
    out: dict = {}
    s6a = quadruplet_singular_series_many(int(k_max))
    s6b = twin_gap_singular_series_many(6, int(k_max))
    same = bool(np.array_equal(s6a, s6b))
    out["mod6"] = {
        "identical_to_quadruplet_series": same,
        "max_abs_difference": float(np.max(np.abs(s6a - s6b)))
        if s6a.shape == s6b.shape else None,
    }
    for M in (30, 210):
        s = twin_gap_singular_series_many(M, int(k_max))
        worst = 0.0
        checked = []
        for k in (1, 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
            if k >= k_max:
                continue
            ref = singular_series({0, 2, M * k, M * k + 2})
            rel = abs(s[k] - ref) / abs(ref) if ref else abs(s[k] - ref)
            worst = max(worst, float(rel))
            checked.append({"k": int(k), "value": float(s[k]),
                            "brute_force": float(ref),
                            "rel_error": float(rel)})
        out["mod%d" % M] = {
            "max_rel_error_vs_brute_force": worst,
            "n_k_checked": len(checked),
            "samples": checked,
            "agrees": bool(worst < 1e-9),
        }
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--collect-max", type=int, default=10_000_000)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--k-max", type=int, default=1000)
    ap.add_argument("--out", default="results/operaudit.json")
    args = ap.parse_args()

    t0 = time.time()
    twins = collect_twins(args.collect_max, workers=args.workers)
    collect_s = time.time() - t0
    t = np.asarray(twins, dtype=np.int64)

    audit = transfer.operator_cluster_boundary_audit(
        t, k_max=int(args.k_max))

    consistency = _series_consistency(int(args.k_max))

    # --- admissible class census (independent of the hard-coded list) -----
    from twinsieve.dispersion import ELIGIBLE_RESIDUES_MOD30
    classes30 = transfer.admissible_twin_classes(30)
    classes210 = transfer.admissible_twin_classes(210)
    census = {
        "mod30_derived": list(classes30),
        "mod30_matches_project_constant": bool(
            tuple(classes30) == tuple(ELIGIBLE_RESIDUES_MOD30)),
        "mod210_derived": list(classes210),
        "mod210_n_classes": len(classes210),
        "mod30_class_counts": transfer.class_counts(t, 30),
        "mod210_class_counts": transfer.class_counts(t, 210),
    }

    claims = {
        "cluster3_integer_closed_form_verified": bool(all(
            audit["cluster3_integer"]["claims"].values())),
        "cluster3_integer_no_incremental_channel": bool(
            audit["cluster3_integer"]["parity_disagreement_odd_count"] == 0),
        "cluster3_function_field_verified": bool(all(
            all(block["claims"].values())
            for block in audit["cluster3_function_field"].values())),
        "cluster4_matrix_determined_by_profile": bool(all(
            block["redundancy_witness"]["same_profile_same_matrix"]
            for block in audit["cluster4_transfer"].values())),
        "cluster4_spectrum_relabel_invariant": bool(all(
            block["redundancy_witness"][
                "spectrum_invariant_under_state_relabelling"]
            for block in audit["cluster4_transfer"].values())),
        "mod30_classes_match_project_constant":
            census["mod30_matches_project_constant"],
        "mod210_has_15_classes": bool(len(classes210) == 15),
        "general_series_reproduces_mod6_series":
            consistency["mod6"]["identical_to_quadruplet_series"],
        "general_series_agrees_with_brute_force":
            bool(consistency["mod30"]["agrees"]
                 and consistency["mod210"]["agrees"]),
    }

    payload = {
        "meta": {
            "collect_max": int(args.collect_max),
            "workers": int(args.workers),
            "k_max": int(args.k_max),
            "twin_pairs": int(t.size),
            "collect_seconds": collect_s,
            "python": sys.version.split()[0],
            "numpy": np.__version__,
        },
        "claims": claims,
        "admissible_class_census": census,
        "singular_series_consistency": consistency,
        "cluster3_integer": audit["cluster3_integer"],
        "cluster3_function_field": audit["cluster3_function_field"],
        "cluster4_transfer": audit["cluster4_transfer"],
        "cluster4_conditional_dispersion":
            audit["cluster4_conditional_dispersion"],
        "verdict": {
            "cluster3": "no incremental discriminative power: on the "
                        "z-rough survivor set (odd integers) D(n) mod 2 "
                        "coincides with Omega(n) mod 2, and over F_p[T] the "
                        "Hasse-Schmidt derivative is blind in the "
                        "Frobenius direction with exact elimination order "
                        "p - 1",
            "cluster4": "no incremental information: the residue transfer "
                        "matrix is a deterministic function of the "
                        "state-conditional gap-residue profile, so its "
                        "spectrum cannot be an independent explanation of "
                        "the dispersion deficit",
            "deficit_attribution": {
                key: audit["cluster4_conditional_dispersion"][key]["verdict"]
                for key in audit["cluster4_conditional_dispersion"]
            },
        },
        "scope": [
            "measurements and exact finite computations only",
            "no proof or disproof of the twin prime conjecture",
            "no sieve constant is improved",
            "no claim of literature novelty",
        ],
        "elapsed_seconds": time.time() - t0,
    }

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)

    print(json.dumps({
        "out": args.out,
        "twin_pairs": int(t.size),
        "claims": claims,
        "mod30_classes": census["mod30_derived"],
        "mod210_n_classes": census["mod210_n_classes"],
        "transfer": {
            key: {
                "spectral_gap_gamma": block["spectral_gap_gamma"],
                "spectral_gap_gamma2": block["spectral_gap_gamma2"],
                "unit_modulus_count": block["unit_modulus_count"],
                "chi_square_vs_uniform": block["chi_square_vs_uniform"],
            }
            for key, block in audit["cluster4_transfer"].items()
        },
        "conditional_dispersion": {
            key: {
                "global_deficit":
                    block["global"]["variance_deficit"],
                "mean_conditional_deficit":
                    block["mean_conditional_deficit"],
                "deficit_ratio": block["deficit_ratio_conditional_over_global"],
                "verdict": block["verdict"],
            }
            for key, block in audit["cluster4_conditional_dispersion"].items()
        },
        "elapsed_seconds": payload["elapsed_seconds"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
