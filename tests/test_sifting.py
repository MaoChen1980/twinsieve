"""Tests for the sifting-limit computation and the barrier report.

The reference values are the published ones of
    C. S. Franze, arXiv:1012.3809v1 (2010), Tables 1 and 2
    kappa = 2 : beta = 4.516, u = 1.7581, a = 0.267671, I ~ 2.9e-5
They are used to *check* the recomputation, never to produce it.
"""

from __future__ import annotations

import math

from twinsieve.barrier import BETA2_DHR, barrier_report
from twinsieve.sifting import (
    FRANZE_KAPPA2,
    j_kappa2,
    j_prime_kappa2,
    sieve_integrals,
    sieve_integrals_nested,
    sifting_limit,
)


def test_closed_form_j2_satisfies_delay_differential_equation():
    """u j'(u) = 2 (j(u) - j(u-1)), with j' taken by numerical differentiation."""
    h = 1e-6
    for u in (1.2, 1.5, 1.7581, 1.9):
        num = (j_kappa2(u + h) - j_kappa2(u - h)) / (2 * h)
        rhs = (2.0 / u) * (j_kappa2(u) - j_kappa2(u - 1.0))
        assert abs(num - rhs) < 1e-6


def test_j_prime_is_continuous_at_u_1():
    assert abs(j_prime_kappa2(1.0) - j_prime_kappa2(1.0 - 1e-9)) < 1e-6
    assert abs(j_prime_kappa2(1.0) - j_prime_kappa2(1.0 + 1e-9)) < 1e-6


def test_integrals_reproduce_published_value():
    """At Franze's (u, a) the main term must be the published 2.9e-5."""
    val = sieve_integrals(FRANZE_KAPPA2["u"], FRANZE_KAPPA2["a"])["I"]
    assert 0 < val < 1e-4
    assert abs(val - FRANZE_KAPPA2["I"]) / FRANZE_KAPPA2["I"] < 0.05


def test_fast_and_nested_integrals_agree():
    fast = sieve_integrals(1.7581, 0.267671)
    nested = sieve_integrals_nested(1.7581, 0.267671)
    for key in ("I1", "I2", "I3", "I4"):
        assert abs(fast[key] - nested[key]) < 1e-9 * max(1.0, abs(fast[key]))
    assert abs(fast["I"] - nested["I"]) < 1e-12


def test_main_term_is_negative_below_the_sifting_limit():
    """u < 1.7581 admits no positive lower bound (the whole point of beta)."""
    assert sieve_integrals(1.2, 0.267671)["I"] < 0
    assert sieve_integrals(1.6, 0.267671)["I"] < 0


def test_sifting_limit_reproduces_published_beta():
    res = sifting_limit(u_hi=1.95, u_steps=30)
    assert abs(res.beta - FRANZE_KAPPA2["beta"]) < 5e-3
    assert abs(res.u_max - FRANZE_KAPPA2["u"]) < 5e-3
    assert abs(res.a_opt - FRANZE_KAPPA2["a"]) < 5e-3


def test_barrier_numbers():
    rep = barrier_report()
    # twin primes need z = x^(1/2)
    assert abs(rep["sifting_depth_needed"] - 0.5) < 1e-12
    # the known sifting limit only reaches x^(1/4.266)
    assert abs(rep["sifting_depth_known"] - 1.0 / BETA2_DHR) < 1e-12
    assert rep["sifting_depth_known"] < rep["sifting_depth_needed"]
    # even perfect equidistribution cannot bridge the gap
    perfect = [r for r in rep["levels"]
               if r["name"].startswith("perfect")][0]
    assert perfect["sufficient"] is False
    assert perfect["max_sifting_depth"] < rep["sifting_depth_needed"]
    # the level of distribution that would be needed at z = x^(1/2)
    assert abs(rep["required_level_theta"] - BETA2_DHR / 2.0) < 1e-12
    assert rep["required_level_theta"] > 1.0


def test_dhr_beta_matches_booker_browning_ancillary_value():
    """The DHR sifting limit constant must be the value printed in the
    ancillary data of Booker & Browning, Discrete Analysis 2016:8
    (file ``https://arxiv.org/src/1511.00601v2/anc/dhr.html``), which lists
    beta = 4.26645028414864191641 for kappa = 2 ("correctly truncated at the
    20th decimal place").  Franze's Table 1 gives the same number rounded to
    three decimals, so the two independent sources must agree.

    Scope: this pins a *quoted external constant* -- it does not re-derive
    the DHR sieve limit (that derivation is not implemented here).
    """
    from twinsieve.barrier import BETA2_DHR_ROUNDED

    assert BETA2_DHR == 4.26645028414864191641
    # Franze (arXiv:1012.3809v1, Table 1) prints the same number to 3 dp.
    assert round(BETA2_DHR, 3) == BETA2_DHR_ROUNDED == 4.266
    # The classically quoted Jurkat-Richert value is a 4-dp rounding.
    assert abs(BETA2_DHR - 4.2664) < 1e-4
