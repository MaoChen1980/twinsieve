# -*- coding: utf-8 -*-
"""Tests for the parity-barrier layer (production line J).

Oracles used here are independent of the implementation:
  * exact arithmetic  (v*(v+gap)) % d == 0 for the divisibility mask;
  * closed-form constants (log 3.5, log 3, log 6, exp(-2*mu)) and an
    independent alternating-series evaluation of the Poisson parity
    imbalance;
  * the 2/theta law of Lichtman (ANT 19:1 (2025), arXiv:2109.02851v2) for the
    historical constants;
  * structural identities (counts add up, survivors are removed by every
    reachable modulus, the two parity labellings give identical sieve data).

Scope: x <= 10^7, gap in {2, 4}, single process.
"""
import json
import math
import os

import numpy as np
import pytest

from twinsieve import parity
from twinsieve.leftover import z_rough_survivors

RESULTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "results", "parity.json")


# ---------------------------------------------------------------- constants

def test_rough_poisson_mean_exact_values():
    # log(10^7)/log(100) = 7/2 exactly -> lambda = log(3.5)
    assert parity.rough_poisson_mean(10 ** 7, 100) == pytest.approx(
        math.log(3.5), abs=1e-12)
    # log(10^6)/log(100) = 3 -> lambda = log(3)
    assert parity.rough_poisson_mean(10 ** 6, 100) == pytest.approx(
        math.log(3.0), abs=1e-12)
    # log(10^6)/log(10) = 6 -> lambda = log(6)
    assert parity.rough_poisson_mean(10 ** 6, 10) == pytest.approx(
        math.log(6.0), abs=1e-12)


def test_poisson_imbalance_matches_direct_series():
    for mu in (0.0, 0.5, 1.137878952840772, 2.275757905681544, 3.0):
        closed = parity.poisson_parity_imbalance(mu)
        series = parity.poisson_parity_imbalance_series(mu, terms=400)
        assert closed == pytest.approx(series, abs=1e-10)
        assert 0.0 < closed <= 1.0


def test_pair_prediction_consistency():
    p = parity.pair_parity_prediction(10 ** 6, 100)
    assert p["lam"] == pytest.approx(math.log(3.0), abs=1e-12)
    assert p["single_imbalance"] == pytest.approx(math.exp(-2 * p["lam"]),
                                                  abs=1e-12)
    assert p["pair_imbalance"] == pytest.approx(math.exp(-4 * p["lam"]),
                                                 abs=1e-12)


# ------------------------------------------------------- divisibility rule

@pytest.mark.parametrize("d", [3, 5, 15, 30, 105])
def test_mask_divisible_matches_exact_arithmetic(d):
    gap = 2
    vals = np.arange(1, 501, dtype=np.int64)
    got = parity.mask_divisible(vals, d, gap)
    want = ((vals * (vals + gap)) % d) == 0
    assert np.array_equal(got, want)


def test_mask_divisible_rejects_naive_shortcut():
    # 15 | 10 * 12 = 120, but "10 = 0 or -2 (mod 15)" is false.
    assert bool(parity.mask_divisible(np.array([10]), 15, 2)[0]) is True
    assert (10 % 15 == 0 or 10 % 15 == (15 - 2) % 15) is False


# ----------------------------------------------------------- sieve blindness

def test_audit_certifies_blindness():
    a = parity.sieve_blindness_audit(20000, 30, 1000, gap=2)
    assert a["moduli_count"] > 0
    assert a["violations"] == []
    assert a["survivor_data_all_zero"] is True
    assert a["parity_determined"] is False
    assert a["witness"]["data_vectors_identical"] is True
    # the witness is computed, not copied: the two labellings are compared
    # as separate digests of independently computed vectors
    assert a["witness"]["H_even"]["data_digest"] == \
        a["witness"]["H_odd"]["data_digest"]
    assert a["witness"]["H_even"]["data_sum"] == 0
    assert a["witness"]["H_odd"]["data_sum"] == 0
    assert a["witness"]["H_even"]["data_len"] == a["moduli_count"]


def test_audit_parity_split_is_nontrivial():
    # a certificate in which the two parity parts are empty would be vacuous
    a = parity.sieve_blindness_audit(20000, 30, 1000, gap=2)
    assert a["survivors_even_omega"] > 0
    assert a["survivors_odd_omega"] > 0
    assert (a["survivors_even_omega"] + a["survivors_odd_omega"]
            == a["survivors"])


def test_blindness_boundary_is_exactly_z():
    # Sharpness law: moduli built only from primes <= z are parity-blind;
    # a modulus carrying a prime > z separates the parity of the survivors.
    a = parity.sieve_blindness_audit(100000, 30, 10000, gap=2)
    assert a["parity_determined"] is False          # blind inside the sieve
    sh = a["sharpness"]
    assert sh["parity_determined_beyond_z"] is True   # visible outside it
    assert sh["parity_separating_count"] > 0
    assert all(p > 30 for p in sh["extended_moduli"])
    # the separating modulus must really differ on the two parity parts
    for p, e, o in zip(sh["extended_moduli"], sh["extended_even"],
                       sh["extended_odd"]):
        if p in sh["parity_separating_moduli"]:
            assert e != o


def test_parity_flag_is_computed_not_hardcoded():
    # Positive control for the certificate.  Inside the sieve the flag is
    # always False (for d | P(z) the survivor data is identically zero), so
    # without this unit test a hard-coded False would be indistinguishable
    # from a real computation -- the mutation M5b of the mutation script
    # survived exactly because of that.
    assert parity.parity_flag([0, 0, 0], [0, 0, 0]) is False
    assert parity.parity_flag([1, 0, 0], [0, 0, 0]) is True
    assert parity.parity_flag([0, 0, 0], [0, 2, 0]) is True
    assert parity.parity_flag([], []) is False
    assert parity.parity_flag([], [1]) is True


def test_audit_survivors_match_module():
    a = parity.sieve_blindness_audit(20000, 30, 1000, gap=2)
    s = z_rough_survivors(20000, 30, gap=2)
    assert a["survivors"] == int(s.size)


def test_audit_is_gap_independent():
    # gap = 4 (negative control): the blindness is not a twin-specific
    # artefact, it is a property of the sieve data.
    a = parity.sieve_blindness_audit(20000, 30, 1000, gap=4)
    assert a["parity_determined"] is False
    assert a["survivor_data_all_zero"] is True


def test_level_invariance_of_blindness():
    inv = parity.blindness_invariance(20000, 30, [10, 100, 1000, 10000])
    assert inv["level_invariant"] is True
    counts = [r["moduli_count"] for r in inv["rows"]]
    assert counts == sorted(counts)
    for r in inv["rows"]:
        assert r["parity_determined"] is False
        assert r["data_vectors_identical"] is True
        assert r["survivor_data_all_zero"] is True


def test_reachable_moduli_are_squarefree_and_bounded():
    mods = parity.reachable_moduli(30, 1000)
    assert mods
    for d, facs in mods:
        assert d <= 1000
        assert len(set(facs)) == len(facs)  # squarefree
        assert all(p <= 30 for p in facs)
        for p in facs:
            assert d % p == 0


# --------------------------------------------------------------- 2/theta law

def test_theta_law_rows_match_published_constants():
    rows = parity.theta_law_rows()
    by = {(r["year"], r["author"]): r for r in rows}
    bd = by[(1966, "Bombieri-Davenport")]
    assert bd["law_predicted_constant"] == pytest.approx(4.0)
    assert bd["bound"] == pytest.approx(4.0)
    assert bd["holds"] is True
    bfi = by[(1986, "Bombieri-Friedlander-Iwaniec")]
    assert bfi["law_predicted_constant"] == pytest.approx(3.5)
    assert bfi["holds"] is True
    lic = by[(2025, "Lichtman")]
    assert lic["law_predicted_constant"] == pytest.approx(17.0 / 5.0)
    assert lic["bound"] == pytest.approx(3.29956)
    assert lic["holds"] is True
    # entries whose level is not documented must not claim a verdict
    for r in rows:
        if r["level_theta"] is None:
            assert r["holds"] is None
            assert r["law_predicted_constant"] is None


def test_theta_law_cannot_reach_hl_constant():
    # theta <= 1 always, so the level route forces a constant >= 2 while HL
    # predicts 1.  This is the structural statement behind the barrier.
    assert parity.theta_law_bound(1.0) == pytest.approx(2.0)
    assert parity.theta_law_bound(1.0) > parity.HL_CONSTANT
    for theta in (0.5, 4 / 7, 7 / 12, 10 / 17, 2 / 3, 1.0):
        assert parity.theta_law_bound(theta) >= 2.0


# ------------------------------------------------------------ parity splits

def test_parity_split_counting_identities():
    row = parity.parity_split(200000, 50, gap=2)
    assert row["survivors"] > 0
    assert row["omega_n_even"] + row["omega_n_odd"] == row["survivors"]
    assert row["omega_sum_even"] + row["omega_sum_odd"] == row["survivors"]
    assert row["parity_leak_even"] == pytest.approx(
        row["omega_n_even"] / row["survivors"])
    assert row["prime_share"] == pytest.approx(
        row["omega_class_counts"]["1"] / row["survivors"])
    assert 0.0 <= row["parity_leak_even"] <= 1.0
    assert sum(row["omega_class_counts"].values()) == row["survivors"]


def test_parity_split_gap_control():
    a = parity.parity_split(200000, 50, gap=2)
    b = parity.parity_split(200000, 50, gap=4)
    assert a["survivors"] != b["survivors"]
    assert b["omega_n_even"] + b["omega_n_odd"] == b["survivors"]


def test_rough_parity_split_identities():
    row = parity.rough_parity_split(100000, 30)
    assert row["count"] > 0
    assert row["omega_even"] + row["omega_odd"] == row["count"]
    assert sum(row["omega_class_counts"].values()) == row["count"]
    assert -1.0 <= row["measured_imbalance"] <= 1.0


def test_model_validity_flag():
    ok = parity.parity_split(200000, 50, gap=2)
    assert ok["model_valid"] is True
    bad = parity.parity_split(10000, 200, gap=2)
    assert bad["model_valid"] is False
    assert bad["model_z_single"] is None
    assert bad["model_z_pair"] is None


def test_differential_populations_differ():
    # the twin-conditioned survivor set is a strict, much smaller population
    # than the single z-rough set
    surv = parity.parity_split(200000, 50, gap=2)
    rough = parity.rough_parity_split(200000, 50)
    assert surv["survivors"] < rough["count"]


# ------------------------------------------------------------------- output

@pytest.mark.skipif(not os.path.exists(RESULTS),
                    reason="results/parity.json not generated yet")
def test_results_json_self_consistent():
    with open(RESULTS, encoding="utf-8") as fh:
        data = json.load(fh)
    assert data["audit"]["parity_determined"] is False
    assert data["audit"]["witness"]["data_vectors_identical"] is True
    assert data["level_invariance"]["level_invariant"] is True
    assert data["law"]["min_possible_constant"] == pytest.approx(2.0)
    rows = {(r["year"], r["author"]): r for r in data["law"]["rows"]}
    assert rows[(2025, "Lichtman")]["bound"] == pytest.approx(3.29956)
    assert data["splits"]
    for s in data["splits"]:
        assert s["omega_n_even"] + s["omega_n_odd"] == s["survivors"]
