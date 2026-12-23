#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Produce ``results/multibox.json`` -- production line X, multi-box side (X12 / X13).

The X line proved the general disjoint bilinear box theorem (X6), its
sharpness (X8) and its multiplicity bound (X9), and it *observed* how much
of the ``Omega = 3`` layer a family of boxes captures (X11).  That
observation was a **pair count**: a value with several representations was
counted several times, and the single-box coverage collapsed to zero on the
larger ``z`` values of the grid without anyone knowing whether the layer was
empty there at all.

This script produces the missing accounting and the missing tool:

  * **X12.0 (vacuity bound)** -- every z-rough ``u`` with ``Omega(u) = 3``
    satisfies ``u >= p1(z)^3``.  Hence the ``Omega = 3`` layer of the
    twin-sifted set is *empty* when ``x < p1(z)^3``: the Buchstab-side
    interface is vacuous for ``z > x^(1/3)``.  The grid below reports the
    bound next to every coverage figure, so that a zero coverage is read as
    "the layer is empty", not as "the packing failed".
  * **X12.1** -- a value covered by two boxes carries at least three prime
    factors (the ``Omega = 2`` case is impossible).
  * **X12.2** -- with pairwise disjoint first-factor ranges every value is
    covered by at most three boxes and the inclusion-exclusion truncates:

        |union| = sum_i c_i - sum_{i<j} d_ij + sum_{i<j<k} t_ijk

    exactly.  The pairwise overlaps are also characterised explicitly by
    prime triples (``u = m_i * m_j * p``), which the script verifies against
    the brute-force intersection.
  * **X13 (optimiser)** -- for each configuration the script returns the
    greedy box family that maximises the captured ``Omega = 3`` layer under
    the disjointness constraint, the gain over the best single box, and
    (when the candidate pool is small enough) the gap to the exhaustive
    optimum.

The conditional Buchstab bookkeeping (``1 - alpha``) is carried over
unchanged from interface Y1: it multiplies the error constant **only**
under an assumed proportionality, and the output says so in every record.

Scope: x <= 10^5, gap even, single process, sequential.
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve import multibox as MB   # noqa: E402


# The (x, z) grid.  The last point is deliberately *vacuous* (x < p1(z)^3):
# it is the machine-checked witness of X12.0.
GRID = [
    {"x": 20000, "z": 3, "gap": 2},
    {"x": 50000, "z": 7, "gap": 2},
    {"x": 50000, "z": 11, "gap": 2},
    {"x": 100000, "z": 30, "gap": 2},
    {"x": 100000, "z": 50, "gap": 2},
]

EXHAUSTIVE_MAX = 12


def _stamp():
    return datetime.now(timezone.utc).isoformat()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default=os.path.join("results", "multibox.json"))
    ap.add_argument("--quick", action="store_true",
                    help="only the first two grid points")
    args = ap.parse_args(argv)

    grid = GRID[:2] if args.quick else GRID
    records = []
    for cfg in grid:
        rec = MB.optimize_multibox(
            cfg["x"], cfg["z"], cfg["gap"],
            exhaustive_max=EXHAUSTIVE_MAX,
        )
        # the explicit prime-triple characterisation of the pairwise
        # overlaps of the selected family (X12.2 (a)), checked against the
        # brute-force intersection computed inside joint_coverage
        overlap_checks = []
        layer3 = None
        from twinsieve import sieve_interface as SI
        omega = SI.omega_table(cfg["x"] + cfg["gap"])
        rough = SI.z_rough_mask(cfg["x"] + cfg["gap"], cfg["z"])
        T = SI.twin_sifted_set(cfg["x"], cfg["z"], cfg["gap"],
                                omega=omega, rough=rough)
        layer3 = [n for n in T if omega[n] == 3]
        fam = rec["greedy_family"]
        for i in range(len(fam)):
            for j in range(i + 1, len(fam)):
                explicit = MB.overlap_prime_triples(
                    layer3, fam[i], fam[j], cfg["z"], cfg["x"])
                brute = (MB._representation_index(layer3, fam[i]).keys()
                         & MB._representation_index(layer3, fam[j]).keys())
                overlap_checks.append({
                    "pair": [i, j],
                    "boxes": [fam[i], fam[j]],
                    "n_brute": len(brute),
                    "n_prime_triple": len(explicit),
                    "identical": set(brute) == explicit,
                })
        rec["overlap_characterisation_checks"] = overlap_checks
        rec["overlap_characterisation_all_identical"] = all(
            c["identical"] for c in overlap_checks)
        records.append(rec)
        print("x=%-7d z=%-3d layer3=%-6d family=%d union=%-6d best_single=%-6d "
              "restricted_opt=%-6s gap=%s" % (
                  cfg["x"], cfg["z"],
                  rec["nonemptiness"]["n_omega3"],
                  len(fam),
                  rec["coverage"]["union_size"],
                  rec["best_single_coverage"],
                  rec["restricted_optimum"].get("union_size"),
                  rec["gap_to_restricted_optimum"]))

    out = {
        "meta": {
            "production_line": "X (multi-box side of the disjoint bilinear box)",
            "generated_at": _stamp(),
            "python": platform.python_version(),
            "platform": platform.platform(),
            "mode": "single process, sequential",
            "elapsed_s": None,
        },
        "grid": records,
        "totals": {
            "n_grid_points": len(records),
            "n_vacuous_points": sum(1 for r in records
                                    if r["nonemptiness"]["vacuous"]),
            "all_identity_residuals_zero": all(
                r["coverage"]["identity_residual"] == 0 for r in records),
            "all_overlap_characterisations_identical": all(
                r["overlap_characterisation_all_identical"] for r in records),
            "all_greedy_dominate_best_single": all(
                r["claims"]["X13_greedy_dominates_best_single"] for r in records),
        },
        "claims": {
            "X12.0": "every z-rough u with Omega(u)=3 satisfies u >= p1(z)^3; "
                     "the Omega=3 layer of the twin-sifted set is empty when "
                     "x < p1(z)^3, so the Buchstab-side interface is vacuous "
                     "for z > x^(1/3)",
            "X12.1": "a value covered by two boxes (M2 < N1 in both) has at "
                     "least three prime factors; the Omega=2 case is "
                     "impossible",
            "X12.2": "with pairwise disjoint first-factor ranges every value "
                     "is covered by at most three boxes, so the "
                     "inclusion-exclusion truncates exactly at order three: "
                     "|union| = sum c_i - sum d_ij + sum t_ijk; the pairwise "
                     "overlap is characterised by prime triples "
                     "u = m_i*m_j*p",
            "X13": "the greedy family maximises the captured Omega=3 layer "
                    "among the candidates it may take (marginal gain), "
                    "dominates the best single box on every grid point, and "
                    "is compared with the exhaustive optimum where the pool "
                    "allows it",
        },
        "scope": {
            "x": "x <= 10^5",
            "gap": "even",
            "candidates": "built from the default factor-range grids of "
                          "twinsieve.multibox.default_grids(z, x); a box is "
                          "admissible iff C1, C2, C3 hold (C4 is entailed by "
                          "the tier)",
            "general": "no new sieve principle; the factor 1 - alpha is "
                       "conditional bookkeeping; nothing here improves a "
                       "classical twin-prime upper-bound constant, and "
                       "nothing here bears on the twin prime conjecture",
        },
    }

    path = args.out
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print("wrote %s" % path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
