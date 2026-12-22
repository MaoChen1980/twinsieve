"""E18 -- interior twin structure of distance-6k twin pairs.

Task clause (ledger E18): the Hardy--Littlewood *conditional* gap-factor
model keeps the arithmetic (singular-series) dependence of the interior
positions; the "constant rate" model does not.  The two differ only in
whether the arithmetic structure is retained, so a data set that can tell
them apart must show a systematic deviation of the constant-rate model and
none for the arithmetic model.

Scope of these tests (read before changing any assertion):

* The live computation uses twin pairs below 1e6 (fast, single process).
  The large-scale numbers (x <= 1e7, k <= 40) are checked as a *recorded
  artefact* (``results/interior_model.json``), not recomputed.
* Expectations come from outside the implementation:
  - admissibility: a 6-tuple shape H(k,m) obstructed at q can only occur
    when one of its members equals the obstruction prime itself (standard
    admissibility definition);
  - the z-score is the standard binomial-normal score.
* The z-scores of different k rows are NOT independent (same data set), so
  the tests assert per-row behaviour, never a chi-square total.
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from run_interior import (constant_rate_fractions, observed_interior_starts,  # noqa: E402
                          z_two_prop)
from twinsieve.collect import collect_twins  # noqa: E402
from twinsieve.sextuplet import (exceptional_instances, four_tuple_series_many,  # noqa: E402
                                 model_fractions, obstruction_rule,
                                 shape_offsets, six_tuple_series_many,
                                 twin_gap_structure)

MAX_N = 1_000_000
K_MAX = 20
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARTIFACT = os.path.join(REPO, "results", "interior_model.json")


@pytest.fixture(scope="module")
def twins():
    return collect_twins(MAX_N, workers=1)


@pytest.fixture(scope="module")
def struct(twins):
    return twin_gap_structure(twins, K_MAX)


# --- structural: admissibility prediction -----------------------------------

def test_obstructed_positions_never_observed(twins, struct):
    """A mod-5 obstructed 6-tuple shape must not occur in the data.

    Exception (definition of admissibility): if one member of the shape
    equals the obstruction prime itself, the shape can occur even though it
    is inadmissible -- e.g. the shape {0,2,6,8,102,104} shifted to start at
    5 contains the prime 5.  Those are enumerated explicitly and must
    account for every observation.
    """
    unexplained = []
    for k in range(1, K_MAX + 1):
        for m in range(1, k):
            q = obstruction_rule(k, m)
            if q is None:
                continue
            starts = observed_interior_starts(twins, m, k)
            if starts.size == 0:
                continue
            exc = {rec["p"] for rec in exceptional_instances(
                shape_offsets(k, m), int(q), max_n=MAX_N)}
            for t in starts:
                if int(t) not in exc:
                    unexplained.append((k, m, int(t)))
    assert not unexplained, unexplained


def test_cross_check_with_gap_structure(twins, struct):
    """Recomputed interior counts must equal ``twin_gap_structure``.

    This is a consistency check between two independent code paths (the
    runner's set intersection vs the library's counting routine).
    """
    mismatches = []
    for k in range(1, K_MAX + 1):
        for m in range(1, k):
            obs = int(len(observed_interior_starts(twins, m, k)))
            lib = int(struct.interior.get((k, m), 0))
            if obs != lib:
                mismatches.append((k, m, obs, lib))
    assert not mismatches, mismatches


# --- model discrimination ----------------------------------------------------

def _rows(x_max, k_max, twins):
    """Recompute the per-k rows of the E18 comparison at small scale."""
    struct = twin_gap_structure(twins, k_max)
    S4 = four_tuple_series_many(k_max)
    S6, _info = six_tuple_series_many(k_max)
    rows = []
    for k in range(1, k_max + 1):
        n_pairs = int(struct.b_k.get(k, 0))
        n_interior = int(struct.interior_union.get(k, 0))
        if n_pairs == 0:
            continue
        p_obs = (n_pairs - n_interior) / n_pairs
        s_k = float(S4[k]) if k < len(S4) else 0.0
        s_ext_row = S6[k] if k < S6.shape[0] else np.zeros(k_max + 1)
        if k >= 2 and s_k > 0:
            mf = model_fractions(k, s_k, s_ext_row, x_max)
            arith = float(mf["independence"])
        else:
            arith = 1.0
        const = float(constant_rate_fractions(k, x_max)["independence"])
        rows.append({
            "k": k, "n_pairs": n_pairs, "p_obs": p_obs,
            "arith": arith, "const": const,
            "z_arith": z_two_prop(p_obs, n_pairs, arith),
            "z_const": z_two_prop(p_obs, n_pairs, const),
        })
    return rows


def test_constant_rate_model_is_rejected(twins):
    """The m-independent (constant rate) model must deviate systematically.

    Expectation source: the two models differ only by the arithmetic
    dependence of the interior positions.  If the data carried no such
    structure the two would agree; a large |z| on the constant-rate model
    is therefore the positive signal that the arithmetic structure is
    detectable in the data.

    At x = 1e6 the worst constant-rate row is k = 2 with |z| ~ 5.7
    (measured by ``run_interior.py --collect-max 1000000``).
    """
    rows = _rows(MAX_N, K_MAX, twins)
    assert rows, "no rows computed"
    worst_const = max(abs(r["z_const"]) for r in rows if r["z_const"] is not None)
    assert worst_const > 5.0, [(r["k"], r["z_const"]) for r in rows]


def test_arithmetic_model_is_not_systematically_deviating(twins):
    """The arithmetic (conditional) model must not show systematic deviation.

    Scope: per-row |z| only.  The rows are not independent (same data set),
    so no aggregate chi-square is asserted here; the aggregate figure is
    recorded in the artefact and reported with that caveat.
    """
    rows = _rows(MAX_N, K_MAX, twins)
    worst_arith = max(abs(r["z_arith"]) for r in rows if r["z_arith"] is not None)
    assert worst_arith < 3.0, [(r["k"], r["z_arith"]) for r in rows]


def test_arithmetic_and_constant_models_differ_where_they_should(twins):
    """Sanity: the constant-rate model is not accidentally identical.

    If the two models were numerically the same the comparison above would
    be vacuous.  The arithmetic model keeps S_ext(k,m)/S_k per position, so
    the two must differ on at least some k.
    """
    rows = _rows(MAX_N, K_MAX, twins)
    diffs = [abs(r["arith"] - r["const"]) for r in rows if r["k"] >= 2]
    assert diffs and max(diffs) > 1e-3, diffs


# --- recorded large-scale artefact ------------------------------------------

def test_large_scale_artifact_is_present_and_consistent():
    """The shipped x <= 1e7 result must contain the recorded verdict.

    This does not recompute the large run (CPU); it checks that the
    artefact on disk states the numbers quoted in the report, so that a
    silent change of the runner would be caught by the mismatch below.
    """
    assert os.path.exists(ARTIFACT), ARTIFACT
    with open(ARTIFACT, encoding="utf-8") as fh:
        out = json.load(fh)
    assert out["collect_max"] == 10 ** 7
    assert out["k_max"] == 40
    assert out["data"]["twin_pairs"] == 58980
    assert out["admissibility_prediction"]["violations"] == []
    assert out["count_cross_check"]["mismatches"] == []
    worst = max(abs(r["z_arith_independence"]) for r in out["per_k"]
                 if r["z_arith_independence"] is not None)
    worst_const = max(abs(r["z_const_independence"]) for r in out["per_k"]
                       if r["z_const_independence"] is not None)
    assert 2.5 < worst < 3.0, worst
    assert worst_const > 10.0, worst_const
