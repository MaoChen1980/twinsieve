"""Run the lattice-structure and lattice-aware null analysis (B11 group).

Single process, single thread by default: this machine is shared.

    python run_lattice.py --collect-max 10000000 --workers 1 \
        --n-boot 2000 --seeds 20 --out results/lattice.json
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve import lattice  # noqa: E402
from twinsieve.analysis import (  # noqa: E402
    C2_REFERENCE,
    _exp1_moment_null,
    gap_dispersion_test,
    gap_ks_test,
    gap_zscores,
)
from twinsieve.collect import collect_twins  # noqa: E402

# Reference values taken from OEIS (independent of this implementation):
#   A007530 (prime quadruplets p, p+2, p+6, p+8), b-file
#   https://oeis.org/A007530/b007530.txt
OEIS_QUADRUPLET_FIRST = [5, 11, 101, 191, 821, 1481, 1871, 2081, 3251, 3461]


def _local_means(twin_starts: np.ndarray) -> np.ndarray:
    """Local mean gap ``log(x)^2 / (2 C_2)`` at each gap midpoint."""
    t = np.asarray(twin_starts, dtype=np.float64)
    loc = (t[:-1] + t[1:]) / 2.0
    return np.log(loc) ** 2 / (2.0 * C2_REFERENCE)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--collect-max", type=int, default=10_000_000)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--n-boot", type=int, default=2000)
    ap.add_argument("--n-boot-control", type=int, default=200)
    ap.add_argument("--seeds", type=int, default=20)
    ap.add_argument("--seed", type=int, default=20261222)
    ap.add_argument("--out", default="results/lattice.json")
    args = ap.parse_args()

    t0 = time.time()
    twins = collect_twins(args.collect_max, workers=args.workers)
    collect_s = time.time() - t0
    t = np.asarray(twins, dtype=np.int64)

    pair_res = lattice.twin_pair_residues(t)
    gap_res = lattice.gap_residues(t)
    quads = lattice.quadruplet_starts(t, max_n=args.collect_max)
    quad_res = lattice.quadruplet_residues(quads)

    z = gap_zscores(t)
    mu = _local_means(t)

    # --- continuous Exp(1) null (the current yardstick) ---------------
    cont = gap_dispersion_test(z, n_boot=args.n_boot, seed=args.seed)
    ks_cont = gap_ks_test(t)

    # --- lattice-aware null --------------------------------------------
    rng = np.random.default_rng(args.seed)
    lat = lattice.lattice_moment_null(mu, args.n_boot, rng)
    var_real = float(z.var(ddof=1))
    var_null = lat["vars"]
    p_lower = float((np.sum(var_null <= var_real) + 1) / (args.n_boot + 1))
    p_upper = float((np.sum(var_null >= var_real) + 1) / (args.n_boot + 1))
    skew_real = float(((z - z.mean()) ** 3).mean() / z.std(ddof=1) ** 3)
    skew_null = lat["skews"]
    skew_p = float((np.sum(np.abs(skew_null - 2.0) >= abs(skew_real - 2.0)) + 1)
                   / (args.n_boot + 1))

    # one simulated lattice dataset: its own std_z and KS statistic
    sim_gap = lattice.lattice_gap_null(mu, rng)
    z_sim = sim_gap / mu
    ks_lat = None
    try:
        from scipy import stats
        ks_lat = float(stats.kstest(z_sim, "expon").statistic)
    except Exception:  # pragma: no cover - scipy always present here
        ks_lat = float("nan")

    # --- negative control: lattice data judged by the continuous null ---
    # One continuous-null bootstrap is enough for every control seed: the
    # null distribution of the statistic does not depend on the data.
    rng_cont = np.random.default_rng(args.seed + 7777)
    cont_null_vars, _ = _exp1_moment_null(int(z.size), args.n_boot_control,
                                          rng_cont)

    rejects = 0
    lat_rejects = 0
    std_zs = []
    ks_stats = []
    for s in range(args.seeds):
        r = np.random.default_rng(args.seed + 1000 + s)
        g = lattice.lattice_gap_null(mu, r)
        zz = g / mu
        std_zs.append(float(zz.std(ddof=1)))
        v = float(zz.var(ddof=1))
        # judged by the *continuous* Exp(1) null
        lo = float((np.sum(cont_null_vars <= v) + 1) / (args.n_boot_control + 1))
        hi = float((np.sum(cont_null_vars >= v) + 1) / (args.n_boot_control + 1))
        if min(1.0, 2.0 * min(lo, hi)) < 0.05:
            rejects += 1
        # judged by the *lattice* null
        lo = float((np.sum(var_null <= v) + 1) / (args.n_boot + 1))
        hi = float((np.sum(var_null >= v) + 1) / (args.n_boot + 1))
        if min(1.0, 2.0 * min(lo, hi)) < 0.05:
            lat_rejects += 1
        try:
            from scipy import stats
            ks_stats.append(float(stats.kstest(zz, "expon").statistic))
        except Exception:  # pragma: no cover
            pass

    # --- control: genuinely exponential data judged by both nulls ---------
    exp_rej_cont = 0
    exp_rej_lat = 0
    for s in range(args.seeds):
        r = np.random.default_rng(args.seed + 3000 + s)
        zz = r.exponential(size=int(z.size))
        v = float(zz.var(ddof=1))
        lo = float((np.sum(cont_null_vars <= v) + 1) / (args.n_boot_control + 1))
        hi = float((np.sum(cont_null_vars >= v) + 1) / (args.n_boot_control + 1))
        if min(1.0, 2.0 * min(lo, hi)) < 0.05:
            exp_rej_cont += 1
        lo = float((np.sum(var_null <= v) + 1) / (args.n_boot + 1))
        hi = float((np.sum(var_null >= v) + 1) / (args.n_boot + 1))
        if min(1.0, 2.0 * min(lo, hi)) < 0.05:
            exp_rej_lat += 1

    # --- calibrated two-sample KS: real gaps vs the lattice model --------
    # Under the lattice model the two samples come from the same law, so the
    # two-sample KS statistic is O(1/sqrt(n)); the lattice-vs-lattice control
    # measures that reference scale.
    from scipy import stats as _stats
    rng_ks = np.random.default_rng(args.seed + 4242)
    sim_a = lattice.lattice_gap_null(mu, rng_ks) / mu
    sim_b = lattice.lattice_gap_null(mu, rng_ks) / mu
    ks_real_vs_lat = float(_stats.ks_2samp(z, sim_a).statistic)
    ks_lat_vs_lat = float(_stats.ks_2samp(sim_a, sim_b).statistic)
    ks_real_p = float(_stats.ks_2samp(z, sim_a).pvalue)

    payload = {
        "collect_max": args.collect_max,
        "workers": args.workers,
        "seed": args.seed,
        "n_boot": args.n_boot,
        "n_boot_control": args.n_boot_control,
        "seeds": args.seeds,
        "twin_pairs": int(t.size),
        "collect_seconds": collect_s,
        "arithmetic": {
            "pair_residues": pair_res,
            "gap_residues": gap_res,
            "quadruplets": {
                "count": int(quads.size),
                "first": [int(v) for v in quads[:10]],
                "residues": quad_res,
                "oeis_first": OEIS_QUADRUPLET_FIRST,
                "matches_oeis_prefix": bool(
                    list(quads[:len(OEIS_QUADRUPLET_FIRST)])
                    == OEIS_QUADRUPLET_FIRST
                ),
            },
        },
        "continuous_null": {
            "dispersion": cont,
            "ks_statistic": ks_cont["statistic"],
            "ks_pvalue": ks_cont["pvalue"],
        },
        "lattice_null": {
            "null_var_mean": float(var_null.mean()),
            "null_var_sd": float(var_null.std(ddof=1)),
            "null_std_z_mean": float(np.sqrt(var_null.mean())),
            "clamped_observations": lat["clamped_observations"],
            "variance_pvalue_lower": p_lower,
            "variance_pvalue_upper": p_upper,
            "variance_pvalue_two_sided": float(min(1.0, 2.0 * min(p_lower, p_upper))),
            "skewness_pvalue": skew_p,
            "simulated_std_z": float(z_sim.std(ddof=1)),
            "simulated_mean_z": float(z_sim.mean()),
            "simulated_ks_statistic": ks_lat,
        },
        "negative_control_lattice_under_continuous_null": {
            "seeds": args.seeds,
            "false_rejects": int(rejects),
            "false_reject_rate": float(rejects) / float(args.seeds),
            "std_z_mean": float(np.mean(std_zs)) if std_zs else float("nan"),
            "std_z_sd": float(np.std(std_zs, ddof=1)) if len(std_zs) > 1 else float("nan"),
            "ks_statistic_mean": float(np.mean(ks_stats)) if ks_stats else float("nan"),
        },
        "negative_control_lattice_under_lattice_null": {
            "seeds": args.seeds,
            "false_rejects": int(lat_rejects),
            "false_reject_rate": float(lat_rejects) / float(args.seeds),
        },
        "negative_control_exponential_under_both_nulls": {
            "seeds": args.seeds,
            "rejected_by_continuous_null": int(exp_rej_cont),
            "rejected_by_lattice_null": int(exp_rej_lat),
        },
        "real_vs_lattice_null": {
            "real_var_z": var_real,
            "real_std_z": float(z.std(ddof=1)),
            "lattice_null_var_mean": float(var_null.mean()),
            "lattice_null_var_sd": float(var_null.std(ddof=1)),
            "var_z_bootstrap_sd": float((var_real - float(var_null.mean()))
                                       / float(var_null.std(ddof=1))),
            "variance_ratio_real": var_real / float(var_null.mean()),
            "std_z_ratio_real": float(z.std(ddof=1)) / float(np.sqrt(var_null.mean())),
            "ks_two_sample_real_vs_lattice": ks_real_vs_lat,
            "ks_two_sample_lattice_vs_lattice": ks_lat_vs_lat,
            "ks_two_sample_pvalue": ks_real_p,
        },
        "elapsed_seconds": time.time() - t0,
    }

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)

    print(json.dumps({
        "out": args.out,
        "twin_pairs": payload["twin_pairs"],
        "pair_exception_count": pair_res["exception_count"],
        "gap_exception_count": gap_res["exception_count"],
        "quadruplets": int(quads.size),
        "quadruplets_match_oeis_prefix": payload["arithmetic"]["quadruplets"]["matches_oeis_prefix"],
        "real_std_z": payload["real_vs_lattice_null"]["real_std_z"],
        "lattice_null_std_z": payload["lattice_null"]["null_std_z_mean"],
        "continuous_null_p_lower": cont.get("variance_pvalue_lower"),
        "lattice_null_p_lower": p_lower,
        "lattice_false_reject_rate": payload["negative_control_lattice_under_continuous_null"]["false_reject_rate"],
        "lattice_calibration_rate": payload["negative_control_lattice_under_lattice_null"]["false_reject_rate"],
        "exp_control_rej_continuous": payload["negative_control_exponential_under_both_nulls"]["rejected_by_continuous_null"],
        "exp_control_rej_lattice": payload["negative_control_exponential_under_both_nulls"]["rejected_by_lattice_null"],
        "real_var_z": payload["real_vs_lattice_null"]["real_var_z"],
        "lattice_null_var_mean": payload["lattice_null"]["null_var_mean"],
        "elapsed_seconds": payload["elapsed_seconds"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
