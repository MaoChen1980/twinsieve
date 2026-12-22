"""M1: dispersion of twin-pair gaps under a family of lattice-aware nulls.

Single process, single thread: this machine is shared.

    python run_dispersion.py --collect-max 10000000 --workers 1 \
        --n-boot 2000 --seeds 20 --out results/dispersion.json
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve import dispersion  # noqa: E402
from twinsieve.collect import collect_twins  # noqa: E402
from twinsieve.singular import quadruplet_singular_series_many  # noqa: E402


def _exp1_sampler(mu, rng):
    """Continuous Exp(1) null scaled to the local means (the old yardstick)."""
    mu = np.asarray(mu, dtype=np.float64)
    return rng.exponential(size=int(mu.size)) * mu


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--collect-max", type=int, default=10_000_000)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--n-boot", type=int, default=2000)
    ap.add_argument("--n-boot-control", type=int, default=200)
    ap.add_argument("--seeds", type=int, default=20)
    ap.add_argument("--seed", type=int, default=20261223)
    ap.add_argument("--k-max", type=int, default=1000,
                    help="hard-core null: largest k, i.e. maximum gap 6*k_max")
    ap.add_argument("--out", default="results/dispersion.json")
    args = ap.parse_args()

    t0 = time.time()
    twins = collect_twins(args.collect_max, workers=args.workers)
    collect_s = time.time() - t0
    t = np.asarray(twins, dtype=np.int64)

    census = dispersion.gap_lattice_census(t)
    mu = dispersion.local_means(t)
    z_real = np.diff(t) / mu

    # The three bootstrap nulls keep the order and the seeds of the previous
    # release (index 0/1/2 -> seed + 101*idx); the hard-core null is a
    # separate block below so that it cannot shift their seeds.
    nulls = {
        "exp1": _exp1_sampler,
        "geometric6": lambda mu, rng: dispersion.geometric_null(mu, rng, 6),
        "eligible_lattice": dispersion.eligible_lattice_null,
    }

    comparison = dispersion.compare_nulls(
        t, nulls, n_boot=args.n_boot, n_boot_control=args.n_boot_control,
        seeds=args.seeds, seed=args.seed)

    # --- hard-core (HL second order) null ---------------------------------
    # Two variants are reported:
    #   * uncalibrated  -- rate rho = 1/mu (the raw HL second-order model);
    #   * calibrated    -- rate rho_i chosen by Newton so that the null's
    #                      mean gap equals mu_i.
    # The calibrated variant is the fair yardstick for a *variance*
    # comparison; the uncalibrated one is kept so the change is auditable.
    s_vals = quadruplet_singular_series_many(args.k_max)
    mom_raw = dispersion.hl_second_order_moments(mu, k_max=args.k_max,
                                                 s_values=s_vals)
    cal = dispersion.hl_calibrated_rates(mu, k_max=args.k_max,
                                         s_values=s_vals)
    logr = cal["logr"]
    mom = dispersion.hl_second_order_moments(mu, k_max=args.k_max,
                                             s_values=s_vals, logr=logr)
    rng_hc = np.random.default_rng(args.seed + 909)
    sim_hc = dispersion.hl_second_order_null(mu, rng_hc, k_max=args.k_max,
                                              s_values=s_vals, logr=logr)
    z_hc = sim_hc / mu
    from scipy import stats as _stats
    ks_hc = float(_stats.ks_2samp(z_real, z_hc).statistic)
    profile_hc = dispersion.quantile_tail_profile(z_real, z_hc)

    # negative control: genuinely exponential data judged by the hard-core
    # null (the null variance is known exactly, so a normal approximation
    # on the sample variance is used instead of a bootstrap p-value)
    n_ctrl = int(z_real.size)
    se_ctrl = float(np.sqrt(2.0) * mom["pooled_var"] / np.sqrt(n_ctrl))
    false_rejects = 0
    for s in range(args.seeds):
        r = np.random.default_rng(args.seed + 5000 + s)
        zz = r.exponential(size=n_ctrl)
        v = float(zz.var(ddof=1))
        if abs(v - mom["pooled_var"]) > 1.96 * se_ctrl:
            false_rejects += 1

    hard_core = {
        "name": "hl_second_order",
        "k_max": int(args.k_max),
        "null_pooled_var": mom["pooled_var"],
        "null_pooled_std_z": mom["pooled_std_z"],
        "mean_of_conditional_mean_z": mom["mean_of_conditional_mean_z"],
        "max_discarded_tail_mass": mom["max_tail_mass"],
        "calibration": {
            "method": "Newton on the rate r (exact derivative "
                      "dE/dr = -Var(gap), since E[gap]=6E[k] and "
                      "Var[gap]=36Var[k]); step r += (E-mu)/Var(gap) "
                      "with backtracking line search; log-space weights",
            "mean_ratio_max_dev": cal["mean_ratio_max_dev"],
            "iterations": cal["iterations"],
            "clipped_below_6": cal["clipped_below_6"],
        },
        "uncalibrated": {
            "null_pooled_var": mom_raw["pooled_var"],
            "null_pooled_std_z": mom_raw["pooled_std_z"],
            "mean_of_conditional_mean_z":
                mom_raw["mean_of_conditional_mean_z"],
            "std_z_ratio_real_over_null": float(comparison["real_std_z"]
                                                / mom_raw["pooled_std_z"]),
            "variance_ratio_real_over_null": float(comparison["real_var_z"]
                                                   / mom_raw["pooled_var"]),
        },
        "real_std_z": comparison["real_std_z"],
        "real_var_z": comparison["real_var_z"],
        "std_z_ratio_real_over_null": float(comparison["real_std_z"]
                                            / mom["pooled_std_z"]),
        "variance_ratio_real_over_null": float(comparison["real_var_z"]
                                               / mom["pooled_var"]),
        "ks_two_sample_real_vs_null": ks_hc,
        "exp_control_false_rejects": int(false_rejects),
        "exp_control_seeds": int(args.seeds),
        "exp_control_false_reject_rate": float(false_rejects) / float(args.seeds),
        "profile": profile_hc,
    }

    by_decade = dispersion.dispersion_by_decade(
        t, nulls, seed=args.seed + 1,
        exact_nulls={
            "hl_second_order": lambda mu_d: dispersion.hl_second_order_moments(
                mu_d, k_max=args.k_max, s_values=s_vals,
                logr=dispersion.hl_calibrated_rates(
                    mu_d, k_max=args.k_max, s_values=s_vals)["logr"]),
        })

    # sanity: the eligible-lattice null reproduces the residue law
    rng = np.random.default_rng(args.seed + 4242)
    sim = dispersion.eligible_lattice_null(mu, rng).astype(np.int64)
    sim_res = {int(k): int(v) for k, v in
               zip(*np.unique(sim % 30, return_counts=True))}
    real_gaps = np.diff(t)
    real_res = {int(k): int(v) for k, v in
                zip(*np.unique(real_gaps % 30, return_counts=True))}

    payload = {
        "collect_max": args.collect_max,
        "workers": args.workers,
        "seed": args.seed,
        "n_boot": args.n_boot,
        "n_boot_control": args.n_boot_control,
        "seeds": args.seeds,
        "twin_pairs": int(t.size),
        "collect_seconds": collect_s,
        "census": census,
        "comparison": comparison,
        "hard_core": hard_core,
        "by_decade": by_decade,
        "residue_check": {
            "real_gap_residues_mod30": real_res,
            "simulated_gap_residues_mod30": sim_res,
            "simulated_residues_within_law": bool(
                set(sim_res).issubset(set(dispersion.GAP_RESIDUES_MOD30))),
        },
        "elapsed_seconds": time.time() - t0,
    }

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)

    print(json.dumps({
        "out": args.out,
        "twin_pairs": payload["twin_pairs"],
        "start_residues_mod30": census["start_residues_mod30"],
        "gap_residues_mod30": census["gap_residues_mod30"],
        "gap_exceptions": census["gap_exception_count"],
        "real_mean_z": comparison["real_mean_z"],
        "real_std_z": comparison["real_std_z"],
        "nulls": {
            name: {
                "null_std_z": blk["null_std_z_mean"],
                "std_z_ratio": blk["std_z_ratio_real_over_null"],
                "var_ratio": blk["variance_ratio_real_over_null"],
                "ks_real_vs_null": blk["ks_two_sample_real_vs_null"],
                "ks_null_vs_null": blk["ks_two_sample_null_vs_null"],
                "exp_false_reject_rate": blk["exp_control_false_reject_rate"],
                "tail_ratio_z_gt_3": blk["profile"]["tail_ratio"]["3"],
                "ks_excess_location_z": blk["profile"]["ks_excess_location_z"],
            }
            for name, blk in comparison["nulls"].items()
        },
        "hard_core": {
            "null_pooled_std_z": hard_core["null_pooled_std_z"],
            "std_z_ratio": hard_core["std_z_ratio_real_over_null"],
            "var_ratio": hard_core["variance_ratio_real_over_null"],
            "ks_real_vs_null": hard_core["ks_two_sample_real_vs_null"],
            "exp_false_reject_rate": hard_core["exp_control_false_reject_rate"],
            "tail_ratio_z_gt_3": hard_core["profile"]["tail_ratio"]["3"],
            "ks_excess_location_z": hard_core["profile"]["ks_excess_location_z"],
            "max_discarded_tail_mass": hard_core["max_discarded_tail_mass"],
        },
        "simulated_residues_within_law": payload["residue_check"][
            "simulated_residues_within_law"],
        "elapsed_seconds": payload["elapsed_seconds"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
