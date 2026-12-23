#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Produce ``results/operators.json`` -- production line X (orthogonal operators).

Production lines R--W use **multiplicative** observables only: divisibility
``d | u(u+g)``, the cofactor spectrum of a single modulus, the Omega parity
of one integer.  The R line showed that such observables degenerate (above
the sieve level the flat rate reaches 92%-98%, R4) -- they cannot separate
the two halves of the parity labelling.

Line X changes the *action space*: it injects observables that are **not**
built from divisibility, and it records honestly which of them fail.

  * X1  **proved**: the Kloosterman difference phase
          K_q(u;g) = exp(2*pi*i*(u^-1 - (u+g)^-1)/q)
      collapses onto the product residue,
          u^-1 - (u+g)^-1 = g*(u(u+g))^-1  (mod q),
      so ``K_q(u;g) = exp(2*pi*i*g*(u(u+g))^-1/q)``: the additive phase
      carries **no information beyond the multiplicative closure**.
  * X2  **proved**: a fixed modulus ``q`` cannot determine ``Omega(u) mod 2``
      on survivors -- every occupied residue class contains survivors of
      both parities.
  * X3  **proved (mechanism) + quantitative observation**: the whole parity
      content of the residue partition sits in the **zero class**
      ``u = 0 (mod q)``; deleting it puts the partition back at the
      fair-coin null level.
  * X4  **proved**: the Type-II factorisation weight
          nu_B(u) = #{(m,n) in B : m*n = u},  B = [M1,M2] x [N1,N2]
      is a genuine new observable, and the exact integer identity
          sum_{mn in S} lam(m)*lam(n) = sum_{u in S} lam(u)*nu_B(u)
      holds for ``lam(u) = (-1)^Omega(u)``.
  * X5  **FALSIFIED**: "an additive / Kloosterman phase breaks the parity
      barrier" -- falsified by X1 and X3 together.
  * X6  **proved (main theorem)**: the general disjoint bilinear box
      theorem.  With ``p1`` the least prime above ``z`` and
      ``B = [M1,M2] x [N1,N2]`` such that
          M1 >= 2,  M2 < N1,  M2 < p1^2,  N2 < p1^(t+1)   (t >= 1),
      every z-rough ``u`` with ``nu_B(u) >= 1`` satisfies
          (i)   every first factor ``m`` is prime, hence
                ``Omega(u) = 1 + Omega(n)``;
          (ii)  ``Omega(u) <= t + 1``;
          (iii) ``nu_B(u) >= 2`` implies ``3 <= Omega(u) <= t + 1``;
          (iv)  ``nu_B(u) <= t + 1``.
      The theorem is gap independent and x independent.
  * X7  **proved (corollary)**: in a tier-2 box (``N2 < p1^3``) every
      survivor with ``nu_B(u) >= 2`` has ``Omega(u) = 3`` exactly, hence
      ``lam(u) = -1``: the ``nu >= 2`` layer is entirely odd-Omega.
  * X8  **proved (sharpness, with a scope refinement)**: three of the four
      hypotheses of X6 are *non-definitional* and each is necessary --
      ``C1`` (``M1 >= 2``), ``C2`` (``M2 < N1``), ``C3`` (``M2 < p1^2``),
      each with an explicit witness.  The fourth, ``C4``
      (``N2 < p1^(t+1)``), is **entailed** by the theorem's own
      parameterisation (the tier ``t`` is by definition the smallest
      integer with ``N2 < p1^(t+1)``), so it cannot be violated there;
      its necessity is a statement about a *fixed* tier and is witnessed
      separately (``W_d``), with the sharpness measured.
  * X9  **proved (multiplicity bound)**: under X6, ``nu_B(u) <= t + 1`` and
      ``nu_B(u) >= r`` forces ``Omega(u) >= r``.

Scope: x <= 10^5, gap even, single process, sequential.
This line does **not** prove (or refute) the twin prime conjecture: the
parity lock is one-sided, it says nothing about ``u + g``.

Usage:
    python run_operators.py --out results/operators.json
"""
import argparse
import json
import os
import platform
import sys
import time
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve import operators  # noqa: E402

# (x, z, gap) and the boxes that are *admissible* for that z.
#
# A box is admissible when all four X6 conditions hold:
#   M1 >= 2,  M2 < N1,  M2 < p1^2,  N2 < p1^(t+1).
# For z = 3 (p1 = 5) the prime window is tiny (p1^2 = 25), so the box
# has to be small; for z >= 7 the generic box (30,99,300,999) is a
# tier-2 box (N2 < p1^3) for every z in {7, 11, 30, 50}.
GRID = [
    {"x": 20000, "z": 3, "gap": 2,
     "boxes": [(6, 24, 25, 124), (2, 4, 5, 24)],
     "grids": [{"q": 5}, {"q": 7}]},
    {"x": 20000, "z": 7, "gap": 2,
     "boxes": [(30, 99, 300, 999), (2, 10, 11, 120)],
     "grids": [{"q": 5}, {"q": 7}, {"q": 11}]},
    {"x": 20000, "z": 7, "gap": 6,
     "boxes": [(30, 99, 300, 999)],
     "grids": [{"q": 7}, {"q": 11}]},
    {"x": 50000, "z": 11, "gap": 2,
     "boxes": [(30, 99, 300, 999), (2, 10, 11, 120)],
     "grids": [{"q": 11}, {"q": 13}]},
    {"x": 100000, "z": 30, "gap": 2,
     "boxes": [(30, 99, 300, 999), (31, 120, 121, 2000), (31, 200, 961, 5000)],
     "grids": [{"q": 7}, {"q": 11}, {"q": 31}]},
    {"x": 200000, "z": 30, "gap": 2,
     "boxes": [(31, 200, 961, 5000)],
     "grids": [{"q": 31}]},
    {"x": 100000, "z": 50, "gap": 6,
     "boxes": [(30, 99, 300, 999), (31, 200, 961, 5000)],
     "grids": [{"q": 7}, {"q": 11}]},
]

# The box family used for the Omega = 3 coverage observation (X11).
# Only the *first* box satisfies the X6 conditions; the others are
# deliberately included to show how much of the Omega = 3 layer a single
# admissible box catches.
COVERAGE_BOXES = [
    (30, 99, 300, 999),
    (31, 120, 121, 2000),
    (31, 200, 961, 5000),
]


def _stamp():
    return datetime.now(timezone.utc).isoformat()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default=os.path.join("results", "operators.json"))
    ap.add_argument("--quick", action="store_true",
                    help="only the first two grid points")
    args = ap.parse_args(argv)

    t0 = time.time()
    out = {
        "meta": {
            "generated_at": _stamp(),
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "production_line": "X (orthogonal operator cluster: additive "
                               "phase / bilinear Type-II)",
            "mode": "single process, sequential",
            "sources": {
                "X1": "own proof (u^-1 - (u+g)^-1 = g*(u(u+g))^-1 mod q; "
                      "verified numerically on every survivor of every grid "
                      "point)",
                "X2": "own proof (CRT + Dirichlet: every residue class that is "
                      "occupied contains survivors of both parities) plus a "
                      "finite witness search",
                "X3": "own measurement (the parity content of the residue "
                      "partition is concentrated in the zero class; removing "
                      "it returns the partition to the fair-coin null)",
                "X4": "own proof (the identity sum lam(m)lam(n) = sum "
                      "lam(u)nu(u) is an exact integer identity; the "
                      "residual is 0)",
                "X5": "FALSIFIED by X1 + X3",
                "X6": "own proof (the only z-rough integers below p1^2 are 1 "
                      "and the primes; see the docstring of "
                      "twinsieve.operators.omega_lock_certificate)",
                "X7": "corollary of X6 (tier 2 gives Omega(u) = 3 exactly)",
                "X8": "own proof with four explicit witnesses, each "
                      "dropping exactly one hypothesis: W_a, W_b, W_c drop "
                      "the non-definitional conditions C1, C2, C3; W_d drops "
                      "C4 with the tier held fixed.  C4 is entailed by the "
                      "minimality of the tier inside the theorem's own "
                      "parameterisation (verified numerically in x8_tier), "
                      "so its necessity is witnessed with the tier pinned "
                      "and its sharpness is measured in x8_tier_sharpness",
                "X9": "own proof (r representations give r distinct prime "
                      "divisors of u)",
                "expectations": "the theorem statements are proved in the "
                                "module docstrings; the numerical layer only "
                                "checks that no computed point contradicts "
                                "them and that the three witnesses do "
                                "contradict them",
            },
        },
        "claims": {
            "X1": "the Kloosterman difference phase is a function of the "
                  "product residue u(u+g) only -- it stays inside the "
                  "multiplicative closure",
            "X2": "a fixed modulus q cannot determine Omega(u) mod 2 on the "
                  "survivors",
            "X3": "the parity information of the residue partition sits "
                  "entirely in the zero class (the divisibility observation "
                  "q | u); the remaining classes are at the null level",
            "X4": "the Type-II factorisation weight is a new observable "
                  "carrying parity information; the exact identity "
                  "sum lam(m)lam(n) = sum lam(u)nu(u) holds",
            "X5": "REFUTED: 'an additive/Kloosterman phase breaks the parity "
                  "barrier' does not hold",
            "X6": "the general disjoint bilinear box theorem: with M1 >= 2, "
                  "M2 < N1, M2 < p1^2 and N2 < p1^(t+1), every z-rough u "
                  "satisfies (i) all first factors are prime, (ii) "
                  "Omega(u) <= t+1, (iii) nu >= 2 implies 3 <= Omega(u) <= "
                  "t+1, (iv) nu <= t+1",
            "X7": "in a tier-2 box every survivor with nu >= 2 has "
                  "Omega(u) = 3 exactly (lam(u) = -1)",
            "X8": "three of the four hypotheses of X6 are non-definitional "
                  "and each is necessary, with one witness each (C1, C2, "
                  "C3); the fourth (C4, N2 < p1^(t+1)) is entailed by the "
                  "minimality of the tier and cannot be violated inside "
                  "the theorem's parameterisation -- its necessity is "
                  "witnessed with the tier held fixed (W_d) and its "
                  "sharpness is measured",
            "X9": "under X6, nu >= r forces Omega(u) >= r and nu <= t+1",
        },
        "scope": "the X line adds one observable outside the multiplicative "
                 "closure (the Type-II factorisation weight) and proves a "
                 "closed-form lock for it; the lock is one-sided, so it is "
                 "not a new sifting principle and not progress on the twin "
                 "prime conjecture",
    }

    per_grid = []
    grid = GRID[:2] if args.quick else GRID
    for cfg in grid:
        x, z, gap = cfg["x"], cfg["z"], cfg["gap"]
        scan = operators.operator_cluster_scan(
            x, z, gap=gap, grids=cfg["grids"], boxes=cfg["boxes"],
            coverage_boxes=COVERAGE_BOXES)
        rec = {
            "config": scan["config"],
            "x1": scan["x1"],
            "x2": scan["x2"],
            "x3": scan["x3"],
            "x4": scan["x4"],
            "x6": scan["x6"],
            "x8": scan["x8"],
            "x8_tier": scan["x8_tier"],
            "x8_tier_sharpness": scan["x8_tier_sharpness"],
            "x10": scan["x10"],
            "x11": scan["x11"],
        }
        # the aggregate invariants the theorems predict
        rec["x6_summary"] = {
            "n_violations_total": sum(c["n_violations"] for c in scan["x6"]),
            "n_locked_total": sum(c["n_locked"] for c in scan["x6"]),
            "locked_odd_frac": [
                c["locked_odd_frac"] for c in scan["x6"]],
            "tiers": [c["conditions"]["tier"] for c in scan["x6"]],
        }
        rec["x8_summary"] = {
            "all_ok": all(w["counterexample_ok"]
                          for w in scan["x8"]["witnesses"]),
            "each_drops_exactly_one": all(
                len(w["violated_conditions"]) == 1
                for w in scan["x8"]["witnesses"]),
            "witnesses": [
                {"name": w["name"], "u": w["u"], "nu": w["nu"],
                 "omega_u": w["omega_u"],
                 "violated": w["violated_conditions"]}
                for w in scan["x8"]["witnesses"]],
        }
        per_grid.append(rec)
        print("x=%d z=%d gap=%d: x6_violations=%d locked=%d "
              "x4_residual=%s x8_ok=%s" %
              (x, z, gap, rec["x6_summary"]["n_violations_total"],
               rec["x6_summary"]["n_locked_total"],
               [c["identity_residual"] for c in scan["x4"]],
               rec["x8_summary"]["all_ok"]))
    out["grid"] = per_grid

    out["totals"] = {
        "n_grid_points": len(per_grid),
        "x6_violations": sum(g["x6_summary"]["n_violations_total"]
                              for g in per_grid),
        "x4_identity_residuals": [c["identity_residual"]
                                  for g in per_grid for c in g["x4"]],
        "x1_phase_mismatches": [r["phase_mismatches"]
                                 for g in per_grid for r in g["x1"]],
        "x8_all_ok": all(g["x8_summary"]["all_ok"] for g in per_grid),
    }

    out["meta"]["elapsed_s"] = round(time.time() - t0, 3)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")
    print("wrote %s (%d bytes)" % (args.out, os.path.getsize(args.out)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
