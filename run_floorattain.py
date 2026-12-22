"""M2.13 - M2.16: run the floor-attainment / diameter-gap / density tables.

Single process, single thread (this machine is shared).

    python run_floorattain.py --out results/floorattain.json

What this produces
------------------
Three questions about the normalised margin ``rho_q = (q - nu_q)/q`` and
the provable floor ``B(k)`` (see :mod:`twinsieve.bottleneck`):

* **M2.13** -- does the *narrowest* admissible cluster attain the floor?
  (Answer: not always; ``k = 10, 12`` are counter-examples.)
* **M2.14** -- the **diameter gap** ``d_floor(k) - d_min(k)``, where
  ``d_floor(k)`` is the smallest diameter of a floor-attaining cluster.
* **M2.15** -- the **density ratio** between the densest cluster of the
  minimum diameter and the canonical (min-diameter) witness.
* **M2.16** -- the exact **attainment criterion** and its agreement with
  the definition of ``rho_min`` for every ``k`` in the run.

All comparisons are exact rational arithmetic; the only floats in the JSON
are redundant views of the exact values.

Scope note (also written into the JSON): this is finite-range enumeration
plus elementary counting.  It is **not** a new sieve principle, it does not
prove or disprove the twin-prime conjecture, and the "first observation" of
M2.13-M2.15 has not been checked against the primary literature.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve import bottleneck, floorattain  # noqa: E402


def _json_default(obj):
    """Serialise ``Fraction`` as an exact pair plus a redundant float."""
    if isinstance(obj, Fraction):
        return {"num": obj.numerator, "den": obj.denominator,
                "float": float(obj)}
    raise TypeError("not JSON serialisable: %r" % (type(obj),))


# OEIS A008407 -- "Minimal difference s(n) between beginning and end of n
# consecutive large primes (n-tuplet) permitted by divisibility
# considerations."  s(k) is the minimum diameter of an admissible k-tuple,
# i.e. the H(k) of the Maynard--Tao / Polymath8b bounded-gap literature.
# Fetched from https://oeis.org/search?q=id:A008407&fmt=json on 2026-12-23;
# these are *published* expected values, not outputs of this project.
# OEIS caveat: values past a(342) are only "best known", not confirmed
# minimal -- only the small-k prefix is quoted here.
OEIS_A008407 = {
    2: 2, 3: 6, 4: 8, 5: 12, 6: 16, 7: 20, 8: 26,
    9: 30, 10: 32, 11: 36, 12: 42, 13: 48, 14: 50,
}


def _main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ks", type=int, nargs="*",
                    default=[2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
    ap.add_argument("--max-half", type=int, default=64)
    ap.add_argument("--out", default="results/floorattain.json")
    args = ap.parse_args()

    t0 = time.time()
    ks = [int(k) for k in args.ks]

    floor_tab = floorattain.floor_attainment_table(ks, max_half=args.max_half)
    gap_tab = floorattain.diameter_gap_table(ks, max_half=args.max_half)
    diameters = [OEIS_A008407.get(k) or (gap_tab[i]["d_min"] or 0)
                 for i, k in enumerate(ks)]
    dens_tab = floorattain.density_ratio_table(ks, diameters)

    # M2.16: the criterion must agree with the definition for every shape
    # that appears in the run (canonical witness and floor witness).
    crit_rows = []
    for row in floor_tab:
        for tag in ("d_min_witness", "d_floor_witness"):
            w = row.get(tag)
            if not w:
                continue
            c = floorattain.floor_attainment_condition(row["k"], w)
            crit_rows.append({
                "k": row["k"],
                "witness_kind": tag,
                "offsets": list(w),
                "branch": c["B_branch"],
                "condition": c["condition"],
                "condition_holds": c["condition_holds"],
                "admissible": c["admissible"],
                "rho_min": c["rho_min"],
                "rho_min_equals_B": c["rho_min_equals_B"],
                "criterion_agrees_with_definition":
                    c["criterion_agrees_with_definition"],
            })

    payload = {
        "meta": {
            "production_line": "M2.13 - M2.16 -- floor attainment, diameter "
                               "gap, density vs diameter",
            "normalised_margin": "rho_q = (q - nu_q)/q = 1 - nu_q/q in (0,1]",
            "floor": "B(k) = min(1/P(k), 1 - k/P+(k)); the q<=k branch is "
                     "dropped when no odd prime is <= k (k=2)",
            "attainment_criterion_M2_16": (
                "branch q<=k: nu_{P(k)} == P(k)-1; branch q>k: the offsets "
                "are pairwise distinct modulo P+(k)"),
            "comparison_rule_M2_15": (
                "for fixed k and fixed diameter D the singular-series "
                "denominator (1-1/q)^k and all factors q>D are common to "
                "every tuple of that D, so ordering by "
                "prod_{q<=D}(1-nu_q/q) is equivalent to ordering by the "
                "singular series"),
            "external_expected_values": (
                "OEIS A008407 (fetched 2026-12-23) for the published "
                "minimum diameters; B(k) is derived here by element counting"),
            "scope": ("finite-range enumeration plus elementary counting; "
                      "not a new sieve principle; the twin-prime conjecture "
                      "remains open and nothing here proves or disproves it; "
                      "'first observation' of M2.13-M2.15 is a project-"
                      "internal measurement, not checked against the primary "
                      "literature"),
            "n_criterion_rows": len(crit_rows),
            "criterion_disagreements": sum(
                1 for r in crit_rows
                if not r["criterion_agrees_with_definition"]),
        },
        "floor_attainment": floor_tab,
        "diameter_gap": gap_tab,
        "density": dens_tab,
        "criterion_check": crit_rows,
        "elapsed_seconds": time.time() - t0,
    }

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False,
                  default=_json_default)

    print(json.dumps({
        "out": args.out,
        "floor_attainment": [
            {"k": r["k"], "B": r["B"], "branch": r["B_branch"],
             "d_min": r["d_min"], "d_min_attains_floor": r["d_min_attains_floor"],
             "d_floor": r["d_floor"], "gap": r["diameter_gap"]}
            for r in floor_tab],
        "density": [
            {"k": r["k"], "D": r["diameter"],
             "ratio": r["ratio_densest_over_canonical"], "same": r["same_tuple"],
             "canon": r["canonical_offsets"], "best": r["densest_offsets"]}
            for r in dens_tab],
        "criterion_disagreements": payload["meta"]["criterion_disagreements"],
        "elapsed_seconds": payload["elapsed_seconds"],
    }, indent=2, default=_json_default))
    return 0


if __name__ == "__main__":
    raise SystemExit(_main())
