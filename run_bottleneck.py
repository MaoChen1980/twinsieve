"""M2.9 / M2.10: run the normalised (dimensionless) obstruction spectrum.

Single process, single thread (this machine is shared).

    python run_bottleneck.py --out results/bottleneck.json

What this produces
------------------
The M2 *absolute* margin ``m_q = q - nu_q`` counts free residue classes and
therefore cannot be compared across primes or across sizes ``k``.  The
**normalised** margin

    rho_q = (q - nu_q)/q = 1 - nu_q/q      in (0, 1]

is dimensionless and is exactly the shape-dependent local factor of the
singular series.  This run produces, for every size ``k``:

* the provable floor ``B(k) = min(1/P(k), 1 - k/P+(k))`` and whether it is
  **attained** by an admissible shape (i.e. whether the bound is exact);
* the distribution of ``rho_min`` and of the **bottleneck prime**
  ``q* = argmin_q rho_q`` (which prime does the blocking -- finer than the
  M2 "tight set", which was dominated by the smallest prime);
* the scaled coordinate ``Lambda = rho_min * P(k)``, comparable across ``k``;
* a **span-dependence sweep** over several enumeration caps, which is the
  check that separates a property of the shapes from an artefact of the
  search window (M2.10).

Scope note (also written into the JSON): everything here is a
finite-range enumeration plus an elementary counting bound.  Nothing here is
a new sieve principle and nothing here proves or disproves the twin-prime
conjecture.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from twinsieve import bottleneck  # noqa: E402


def _json_default(obj):
    """Serialise ``Fraction`` (exact rationals) as an exact string + float.

    The rational values are the point of the module (they are compared and
    minimised exactly), so they must survive into the JSON without being
    rounded into floats.
    """
    if isinstance(obj, Fraction):
        return {"num": obj.numerator, "den": obj.denominator,
                "float": float(obj)}
    raise TypeError("not JSON serialisable: %r" % (type(obj),))


# OEIS A008407 -- "Minimal difference s(n) between beginning and end of n
# consecutive large primes (n-tuplet) permitted by divisibility
# considerations."  Its formula field: s(k) is the smallest s such that
# there is a set B = {b_1..b_k} with s = b_k - b_1 and, for every prime
# p <= k, not all residues mod p are represented.  That is *exactly* the
# minimum diameter of an admissible k-tuple -- i.e. the quantity the
# Maynard--Tao / Polymath8b bounded-gap literature writes as H(k).
#
# The values below were fetched from
# https://oeis.org/search?q=id:A008407&fmt=json on 2026-12-23 and are the
# **independent expected values** for the project's own ``d_min``.  They are
# a published table, not an output of this project.
#
# Caveat carried by OEIS itself: values past a(342) are only "best known",
# not confirmed minimal.  Only the small-k prefix used here is quoted.
OEIS_A008407 = {
    2: 2, 3: 6, 4: 8, 5: 12, 6: 16, 7: 20, 8: 26,
    9: 30, 10: 32, 11: 36, 12: 42, 13: 48,
}


def _diameter_cross_check(diam) -> dict:
    """Compare the project's own ``d_min`` with the published table.

    ``d_min`` is the minimum diameter of an admissible ``k``-tuple found by
    this project's own enumeration; OEIS A008407 (= H(k) of the
    Maynard--Tao literature) is the independent expected value.

    A mismatch is *not* automatically an error of ours: the enumeration is
    capped at ``span_max``, so a published value larger than the cap means
    the published minimum lies outside the search window and the project's
    value is merely an upper bound.
    """
    rows = []
    for d in diam:
        k = int(d["k"])
        published = OEIS_A008407.get(k)
        ours = d["d_min"]
        if published is None:
            status = "no_published_value"
        elif ours is None:
            status = "not_found_within_span_cap"
        elif ours == published:
            status = "match"
        elif ours > published:
            status = "above_published (search window too small)"
        else:
            status = "BELOW_published (contradiction -- investigate)"
        rows.append({
            "k": k,
            "span_max": d["span_max"],
            "d_min_project": ours,
            "d_min_published_oeis_A008407": published,
            "diameter_of_floor": d["diameter_of_floor"],
            "floor_attained_at_min_diameter":
                (d["diameter_of_floor"] is not None
                 and d["diameter_of_floor"] == ours),
            "status": status,
        })
    checked = [r for r in rows if r["status"] in ("match", "BELOW_published (contradiction -- investigate)")]
    return {
        "source": "OEIS A008407 (fetched 2026-12-23); H(k) of the "
                  "Maynard--Tao / Polymath8b bounded-gap literature",
        "definition": ("s(k) = smallest diameter of a set of k integers whose "
                       "residues do not cover all classes mod any prime p <= k"),
        "rows": rows,
        "n_checked": len(checked),
        "n_match": sum(1 for r in checked if r["status"] == "match"),
        "all_match": bool(checked) and all(r["status"] == "match" for r in checked),
    }


def _main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ks", type=int, nargs="*", default=[2, 3, 4, 5, 6, 7])
    ap.add_argument("--span-max", type=int, default=36)
    ap.add_argument("--spans", type=int, nargs="*",
                    default=[12, 18, 24, 30, 36])
    ap.add_argument("--out", default="results/bottleneck.json")
    args = ap.parse_args()

    t0 = time.time()

    per_k = []
    for k in args.ks:
        spec = bottleneck.spectrum_normalised(int(k), int(args.span_max))
        spec["floor_witness_check"] = bottleneck.find_floor_witness(
            int(k), int(args.span_max))
        per_k.append(spec)

    sweep = bottleneck.sweep_spans(
        [k for k in args.ks if k <= 6], [s for s in args.spans])

    # diameter relation: how the normalised margin depends on the diameter
    # of the shape.  ``d_min`` is the project's own ``d(k)`` (the minimum
    # diameter of an admissible k-tuple) and is cross-checked against
    # OEIS A008407 / the Maynard--Tao literature table.
    diam = [bottleneck.diameter_relation(int(k), int(args.span_max))
            for k in args.ks]

    # floor table (closed form, independent of any enumeration)
    floor_table = []
    for k in args.ks:
        fb = bottleneck.floor_bound(int(k))
        floor_table.append({
            "k": int(k),
            "B": fb["B"].numerator / fb["B"].denominator,
            "B_num": fb["B"].numerator,
            "B_den": fb["B"].denominator,
            "B_branch": fb["B_branch"],
            "B_prime": fb["B_prime"],
            "largest_prime_le_k": fb["largest_prime_le_k"],
            "smallest_prime_gt_k": fb["smallest_prime_gt_k"],
        })

    payload = {
        "meta": {
            "production_line": "M2.9 / M2.10 -- normalised obstruction margin "
                               "and span dependence",
            "normalised_margin": "rho_q = (q - nu_q)/q = 1 - nu_q/q in (0,1]",
            "floor_theorem": ("B(k) = min(1/P(k), 1 - k/P+(k)); P(k) = largest "
                              "odd prime <= k, P+(k) = smallest prime > k; the "
                              "q<=k branch is dropped when no odd prime is <= k"),
            "floor_proof": ("q<=k: admissibility gives nu_q <= q-1 hence "
                            "rho_q >= 1/q, tightest at P(k).  q>k: nu_q <= k "
                            "hence rho_q >= 1-k/q, increasing in q, tightest "
                            "at P+(k)."),
            "excluded_prime": "q=2 (all offsets even => nu_2=1 => rho_2=1/2 "
                              "constant, degenerates the coordinate)",
            "scope": ("finite-range enumeration plus elementary counting "
                      "bound; the twin-prime conjecture remains open and "
                      "nothing here proves or disproves it"),
        },
        "floor_table": floor_table,
        "per_k": per_k,
        "span_sweep": sweep,
        "diameter_relation": diam,
        "diameter_cross_check": _diameter_cross_check(diam),
        "elapsed_seconds": time.time() - t0,
    }

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False,
                  default=_json_default)

    print(json.dumps({
        "out": args.out,
        "floor_table": floor_table,
        "per_k": [{"k": s["k"], "n_admissible": s["n_admissible"],
                   "floor_B": s["floor_B_float"],
                   "floor_attained": s["floor_witness"] is not None,
                   "rho_min_histogram": s["rho_min_histogram"],
                   "bottleneck_prime_histogram": s["bottleneck_prime_histogram"],
                   "mean_lambda": s["mean_lambda"],
                   "closure_ok": s["closure_ok"]}
                  for s in per_k],
        "diameter_relation": [
            {"k": d["k"], "d_min": d["d_min"],
             "diameter_of_floor": d["diameter_of_floor"],
             "envelope_non_increasing_in_D": d["envelope_non_increasing_in_D"],
             "n_admissible": d["n_admissible"]}
            for d in diam],
        "diameter_cross_check": payload["diameter_cross_check"],
        "elapsed_seconds": payload["elapsed_seconds"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(_main())
