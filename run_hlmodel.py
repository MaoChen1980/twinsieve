"""B9.4: does the Hardy-Littlewood second-order model explain twin spacings?

Six separable propositions, each with its own evidence:

  A.  Quadruplet-constant cross-check.  ``prod_{p>=5} p^3(p-4)/(p-1)^4`` must
      equal the literature ``C_4 = 0.30749487875832709312...`` and
      ``S({0,2,6,8}) = (27/2) * C_4``.  Three independent evaluation paths
      are compared.

  B.  Absolute count test.  ``A_m`` -- the number of twin pairs at *exact*
      distance ``6m``, i.e. the number of 4-tuples ``{n, n+2, n+6m, n+6m+2}``
      below ``x`` -- is exactly countable from the data; the HL k-tuple
      conjecture predicts ``S(A_m) * (li_4(hi) - li_4(lo))``.  Reported
      globally and per decade with Poisson z-scores.

  C.  Consecutive-spacing count test (absolute).  ``G_m`` -- the number of
      *consecutive* twin pairs at spacing ``6m`` -- is counted from the data.
      The model predicts the density of such spacings at location ``t`` as
      ``S_m exp(-6 m rho(t)) / log(t)^4`` (4-tuple density times the Poisson
      probability of no intermediate twin pair); integrating over a decade
      gives the expected count.  This tests shape *and* magnitude together.

  D.  Consecutive-spacing shape test (normalised).  The same counts compared
      against the *normalised* model shape ``p_m ~ S_m exp(-6 m rho)`` and
      against the lattice geometric null, so that a shape failure is not
      confused with a magnitude failure.

  E.  Normalisation identity.  The model implies
      ``sum_m S_m exp(-6 m rho(x)) == 2 C_2 log^2 x``.  Measured at several
      ``x``; the deficit is the model's own internal inconsistency.

  F.  Arithmetic growth of the singular series.  The mean of ``S_m`` over
      ``m <= K`` is a pure-arithmetic quantity with no data involved.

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
from scipy import stats

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve.collect import collect_twins  # noqa: E402
from twinsieve.singular import (  # noqa: E402
    PRIME_ZETA_2,
    li4,
    primes_upto,
    quadruplet_singular_series_many,
    singular_series,
)

C2 = 0.6601618158468695          # OEIS A005597
TWO_C2 = 2.0 * C2
C4_LIT = 0.307494878758327093123354486071076853
A007530_QUADRUPLETS_BELOW_1E7 = 899

#: bin edges for the spacing histogram, in units of 6 (i.e. blocks)
BINS = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 20, 30, 50]
N_GRID = 4000


def bin_labels() -> list[str]:
    labels = []
    for i, lo in enumerate(BINS):
        hi = BINS[i + 1] - 1 if i + 1 < len(BINS) else None
        labels.append(f"{lo}-{hi}" if hi is not None else f"{lo}+")
    return labels


def c4_paths(primes: np.ndarray) -> dict:
    """Three independent evaluations of the prime quadruplet constant."""
    terms = []
    s2 = 0.25 + 1.0 / 9.0  # p = 2, 3 contribute to sum_p 1/p^2
    for p in primes:
        p = int(p)
        if p < 5:
            continue
        terms.append(math.log1p(-4.0 / p) - 4.0 * math.log1p(-1.0 / p))
        s2 += 1.0 / (p * p)
    log_c4 = math.fsum(terms) + (-6.0) * (PRIME_ZETA_2 - s2)
    c4_analytic = math.exp(log_c4)

    primes_big = primes_upto(10_000_000)
    tail = 0.0
    cutoff = int(primes[-1])
    for p in primes_big:
        p = int(p)
        if p <= cutoff:
            continue
        tail += math.log1p(-4.0 / p) - 4.0 * math.log1p(-1.0 / p)
    c4_numeric = math.exp(log_c4 - (-6.0) * (PRIME_ZETA_2 - s2) + tail)

    s1_module = singular_series([0, 2, 6, 8], primes=primes)
    c4_module = s1_module / 13.5
    return {
        "c4_analytic_tail": c4_analytic,
        "c4_numeric_tail": c4_numeric,
        "c4_from_module_s1": c4_module,
        "c4_literature": C4_LIT,
        "s1_module": s1_module,
        "s1_from_literature_c4": 13.5 * C4_LIT,
        "rel_err_analytic": abs(c4_analytic - C4_LIT) / C4_LIT,
        "rel_err_numeric": abs(c4_numeric - C4_LIT) / C4_LIT,
        "rel_err_module": abs(c4_module - C4_LIT) / C4_LIT,
    }


def decade_spans(x_max: float) -> list[tuple[float, float]]:
    spans = []
    lo = 10.0
    while lo < x_max:
        hi = min(lo * 10.0, x_max)
        spans.append((lo, hi))
        lo = hi
    return spans


def model_expectations(spans, Sv, k_max: int):
    """Absolute expected counts of consecutive spacings, per decade and bin.

    Density of consecutive spacings of block-size ``k`` at location ``t``:
        S_k * exp(-6 k rho(t)) / log(t)^4,      rho(t) = 2 C_2 / log(t)^2
    The first factor is the HL 4-tuple density for the pattern
    ``{0, 2, 6k, 6k+2}``; the exponential is the Poisson probability that no
    twin pair occurs strictly inside the spacing.

    The lattice geometric null has density ``rho(t)`` of twin pairs and
    geometric spacings on the 6-lattice with parameter ``6 rho(t)``:
        rho(t) * (1 - 6 rho) (6 rho)^(k-1)
    """
    per_decade = []
    for (lo, hi) in spans:
        t = np.linspace(lo, hi, N_GRID)
        logt = np.log(t)
        rho = TWO_C2 / logt ** 2
        k = np.arange(1, k_max + 1, dtype=np.float64)
        dt = (hi - lo) / (N_GRID - 1)
        # model: shape over k, evaluated locally
        w = Sv[1:][None, :] * np.exp(-6.0 * rho[:, None] * k[None, :])
        dens_model = w / logt[:, None] ** 4
        # null: local geometric on the 6-lattice
        geom = (1.0 - 6.0 * rho)[:, None] * (6.0 * rho[:, None]) ** k[None, :]
        dens_null = rho[:, None] * geom
        # integrate (trapezoid over the grid)
        exp_model_k = np.trapezoid(dens_model, t, axis=0)
        exp_null_k = np.trapezoid(dens_null, t, axis=0)
        per_decade.append({
            "lo": lo, "hi": hi,
            "exp_model_k": exp_model_k,
            "exp_null_k": exp_null_k,
            "rho_mean": float(rho.mean()),
        })
    return per_decade


def bin_sum(per_k: np.ndarray, k_max: int) -> np.ndarray:
    out = np.zeros(len(BINS))
    for bi, lo_k in enumerate(BINS):
        hi_k = BINS[bi + 1] if bi + 1 < len(BINS) else k_max + 1
        idx = np.arange(lo_k, min(hi_k, k_max + 1)) - 1
        out[bi] = per_k[idx].sum()
    return out


def chi2(obs: np.ndarray, exp: np.ndarray):
    mask = exp >= 5.0
    if not np.any(mask):
        return None, 0, None
    stat = float(((obs[mask] - exp[mask]) ** 2 / exp[mask]).sum())
    dof = int(mask.sum()) - 1
    return stat, dof, float(stats.chi2.sf(stat, dof))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--collect-max", type=int, default=10_000_000)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--k-max", type=int, default=200)
    ap.add_argument("--out", default="results/hl_gapmodel.json")
    args = ap.parse_args()

    t0 = time.time()
    x_max = float(args.collect_max)
    cutoff = 1_000_000
    primes = primes_upto(cutoff)
    Sv = quadruplet_singular_series_many(args.k_max, primes=primes)
    out: dict = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "collect_max": x_max,
        "k_max": args.k_max,
        "c2": C2,
        "bin_labels": bin_labels(),
    }

    out["part_a_c4"] = c4_paths(primes)

    twins = collect_twins(int(x_max), workers=args.workers)
    gaps = np.diff(twins)
    blocks = (gaps // 6).astype(np.int64)
    non_multiple = int(np.sum(gaps % 6 != 0))
    spans = decade_spans(x_max)

    # ---- B: absolute counts A_m -------------------------------------------
    m_max = 30
    a_total = np.zeros(m_max + 1, dtype=np.int64)
    for m in range(1, m_max + 1):
        a_total[m] = int(np.sum(np.isin(twins + 6 * m, twins, assume_unique=True)))
    li4_top = li4(x_max)
    pred_a = Sv[1:m_max + 1] * li4_top
    rows = []
    for m in range(1, m_max + 1):
        obs = int(a_total[m])
        pr = float(pred_a[m - 1])
        rows.append({
            "m": m, "observed": obs, "predicted": pr,
            "ratio": obs / pr if pr > 0 else None,
            "z": (obs - pr) / math.sqrt(pr) if pr > 0 else None,
        })
    out["part_b_absolute_counts"] = {
        "li4_top": li4_top,
        "a1_observed": int(a_total[1]),
        "a1_oeis_a007530": A007530_QUADRUPLETS_BELOW_1E7,
        "rows": rows,
    }
    decades_b = []
    for (lo, hi) in spans:
        sel = (twins[:-1] >= lo) & (twins[:-1] < hi)
        sub = twins[:-1][sel]
        dl = li4(hi) - li4(lo)
        drow = []
        for m in range(1, 6):
            obs = int(np.sum(np.isin(sub + 6 * m, twins, assume_unique=True)))
            pr = float(Sv[m] * dl)
            drow.append({
                "m": m, "observed": obs, "predicted": pr,
                "ratio": obs / pr if pr > 0 else None,
                "z": (obs - pr) / math.sqrt(pr) if pr > 0 else None,
            })
        decades_b.append({"lo": lo, "hi": hi, "dli4": dl, "rows": drow})
    out["part_b_absolute_counts"]["per_decade"] = decades_b

    # ---- C/D: consecutive spacings ----------------------------------------
    model = model_expectations(spans, Sv, args.k_max)
    shape_rows = []
    g_obs_all = np.zeros(len(BINS))
    g_model_all = np.zeros(len(BINS))
    g_null_all = np.zeros(len(BINS))
    for (lo, hi), mod in zip(spans, model):
        sel = (twins[:-1] >= lo) & (twins[:-1] < hi)
        g = blocks[sel]
        n = g.size
        if n < 100:
            continue
        obs_counts, _ = np.histogram(g, bins=np.array(BINS + [10 ** 9]))
        exp_model_bin = bin_sum(mod["exp_model_k"], args.k_max)
        exp_null_bin = bin_sum(mod["exp_null_k"], args.k_max)
        # normalised shape comparison (magnitude removed)
        pm = mod["exp_model_k"] / mod["exp_model_k"].sum()
        pn = mod["exp_null_k"] / mod["exp_null_k"].sum()
        shape_model_bin = np.zeros(len(BINS))
        shape_null_bin = np.zeros(len(BINS))
        for bi, lo_k in enumerate(BINS):
            hi_k = BINS[bi + 1] if bi + 1 < len(BINS) else args.k_max + 1
            idx = np.arange(lo_k, min(hi_k, args.k_max + 1)) - 1
            shape_model_bin[bi] = pm[idx].sum() * n
            shape_null_bin[bi] = pn[idx].sum() * n
        chi_m, dof_m, p_m = chi2(obs_counts, exp_model_bin)
        chi_n, dof_n, p_n = chi2(obs_counts, exp_null_bin)
        chi_sm, dof_sm, p_sm = chi2(obs_counts, shape_model_bin)
        chi_sn, dof_sn, p_sn = chi2(obs_counts, shape_null_bin)
        g_obs_all += obs_counts
        g_model_all += exp_model_bin
        g_null_all += exp_null_bin
        shape_rows.append({
            "lo": lo, "hi": hi, "n": int(n), "rho_mean": mod["rho_mean"],
            "observed": obs_counts.tolist(),
            "exp_model_absolute": [round(float(v), 3) for v in exp_model_bin],
            "exp_null_absolute": [round(float(v), 3) for v in exp_null_bin],
            "exp_model_shape": [round(float(v), 3) for v in shape_model_bin],
            "exp_null_shape": [round(float(v), 3) for v in shape_null_bin],
            "chi2_model_absolute": chi_m, "dof_model_absolute": dof_m, "p_model_absolute": p_m,
            "chi2_null_absolute": chi_n, "dof_null_absolute": dof_n, "p_null_absolute": p_n,
            "chi2_model_shape": chi_sm, "dof_model_shape": dof_sm, "p_model_shape": p_sm,
            "chi2_null_shape": chi_sn, "dof_null_shape": dof_sn, "p_null_shape": p_sn,
            "observed_total": int(obs_counts.sum()),
            "model_total": float(exp_model_bin.sum()),
            "null_total": float(exp_null_bin.sum()),
        })
    out["part_c_absolute_spacings"] = {"rows": shape_rows}

    chi_m, dof_m, p_m = chi2(g_obs_all, g_model_all)
    chi_n, dof_n, p_n = chi2(g_obs_all, g_null_all)
    # normalised global shape
    shape_model_all = g_model_all / g_model_all.sum() * g_obs_all.sum()
    shape_null_all = g_null_all / g_null_all.sum() * g_obs_all.sum()
    chi_sm, dof_sm, p_sm = chi2(g_obs_all, shape_model_all)
    chi_sn, dof_sn, p_sn = chi2(g_obs_all, shape_null_all)
    out["part_d_shape_global"] = {
        "observed": g_obs_all.tolist(),
        "expected_model_absolute": [round(float(v), 3) for v in g_model_all],
        "expected_null_absolute": [round(float(v), 3) for v in g_null_all],
        "expected_model_shape": [round(float(v), 3) for v in shape_model_all],
        "expected_null_shape": [round(float(v), 3) for v in shape_null_all],
        "chi2_model_absolute": chi_m, "dof_model_absolute": dof_m, "p_model_absolute": p_m,
        "chi2_null_absolute": chi_n, "dof_null_absolute": dof_n, "p_null_absolute": p_n,
        "chi2_model_shape": chi_sm, "dof_model_shape": dof_sm, "p_model_shape": p_sm,
        "chi2_null_shape": chi_sn, "dof_null_shape": dof_sn, "p_null_shape": p_sn,
    }

    # ---- E: normalisation identity ----------------------------------------
    norm = []
    for x in (1e6, 1e7, 1e8, 1e9):
        rho_x = TWO_C2 / math.log(x) ** 2
        kk = np.arange(1, args.k_max + 1, dtype=np.float64)
        lhs = float((Sv[1:] * np.exp(-6.0 * rho_x * kk)).sum())
        rhs = TWO_C2 * math.log(x) ** 2
        norm.append({
            "x": x, "rho": rho_x, "lhs_sum_S_exp": lhs,
            "rhs_2C2_log2": rhs, "ratio": lhs / rhs,
            "required_mean_S": rhs / (1.0 / (6.0 * rho_x)),
        })
    out["part_e_normalisation"] = norm

    # ---- F: arithmetic growth of the singular series -----------------------
    growth = []
    for K in (10, 100, 1000, 10000, 100000):
        Sk = quadruplet_singular_series_many(K, primes=primes_upto(max(cutoff, 6 * K + 2)))
        mean_s = float(Sk[1:].mean())
        growth.append({"K": K, "mean_S": mean_s, "sum_S": float(Sk[1:].sum())})
    out["part_f_singular_series_growth"] = {
        "rows": growth,
        "note": "mean of S_m over m<=K; pure arithmetic, no data involved",
    }

    out["data"] = {
        "twin_pairs": int(twins.size),
        "gaps": int(gaps.size),
        "unique_gap_values": int(len(np.unique(gaps))),
        "gaps_not_multiple_of_6": non_multiple,
        "mean_gap_blocks": float(blocks.mean()),
    }
    out["verdict"] = verdict(out)

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2, ensure_ascii=False)

    print(json.dumps(out["verdict"], indent=2, ensure_ascii=False))
    print(f"wrote {args.out}  ({time.time() - t0:.1f}s)")
    return 0


def verdict(out: dict) -> dict:
    """Machine-readable verdict per proposition."""
    a = out["part_a_c4"]
    b = out["part_b_absolute_counts"]
    d = out["part_d_shape_global"]
    e = out["part_e_normalisation"]
    v = {}
    v["A_c4_constant"] = {
        "status": "verified" if max(a["rel_err_analytic"], a["rel_err_module"]) < 1e-9 else "failed",
        "rel_err": max(a["rel_err_analytic"], a["rel_err_module"]),
    }
    zs = [abs(r["z"]) for r in b["rows"] if r["z"] is not None]
    v["B_absolute_counts"] = {
        "status": "consistent_with_HL" if max(zs) < 3.0 else "deviates",
        "max_abs_z": max(zs),
        "n_rows": len(zs),
        "a1_matches_oeis": b["a1_observed"] == b["a1_oeis_a007530"],
    }
    v["C_absolute_spacings"] = {
        "status": "model_rejected" if d["p_model_absolute"] < 0.001 else "model_not_rejected",
        "p_model_absolute": d["p_model_absolute"],
        "chi2_model_absolute": d["chi2_model_absolute"],
        "dof_model_absolute": d["dof_model_absolute"],
        "p_null_absolute": d["p_null_absolute"],
    }
    v["D_shape_normalised"] = {
        "status": "model_rejected" if d["p_model_shape"] < 0.001 else "model_not_rejected",
        "p_model_shape": d["p_model_shape"],
        "chi2_model_shape": d["chi2_model_shape"],
        "dof_model_shape": d["dof_model_shape"],
        "p_null_shape": d["p_null_shape"],
        "chi2_null_shape": d["chi2_null_shape"],
    }
    ratios = [n["ratio"] for n in e]
    v["E_normalisation"] = {
        "status": "model_internally_inconsistent" if min(ratios) < 0.98 or max(ratios) > 1.02 else "consistent",
        "ratios": ratios,
        "note": "sum_m S_m exp(-6m rho) vs 2 C_2 log^2 x",
    }
    return v


if __name__ == "__main__":
    raise SystemExit(main())
