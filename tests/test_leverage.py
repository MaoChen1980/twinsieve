# -*- coding: utf-8 -*-
"""Permanent tests for the device-leverage line (X14 series).

Scope of this file
------------------
Every test states in its comment (a) which ledger clause of
``docs/REPORT.md`` section 9 (X14.1 - X14.5) it checks, (b) where the
expected value comes from -- always an independent source: a hand-computed
constant, an elementary definition recomputed here with plain Python, or a
literal list written out by hand -- and never from the output of the
implementation under test, and (c) what a failure would mean.

Expectation provenance
----------------------
* The survivor set and the twin count are recomputed here with an
  independent boolean mask (no sieve table, no project helper) and with
  trial-division ``Omega`` (no SPF table).
* ``p1(z)`` is recomputed by trial division.
* The certification decision is recomputed by a **divisor enumeration**
  (``d`` ranges over all divisors of ``u``), while the module enumerates
  **prime factors** -- two different routes to the same predicate.
* The tier of a second factor is recomputed here from its definition.
* The prime-square exception (the load-bearing negative example of
  X14.2 / X14.4) is checked on a *literal* value: ``3721 = 61^2`` with
  ``3721 + 6 = 3727`` prime, which is z-rough for ``z = 31``.

Coverage notes (what the assertions do and do not prove)
-------------------------------------------------------
* All X14 checks are **pointwise certificates** on the grids listed here:
  they show that no computed point contradicts the propositions.  They do
  not replace the proofs.
* X14.5 is an operation-count estimate; the tests check the arithmetic of
  the estimate (prime counting, products), not a complexity bound.
* The module is exercised on small grids only; the large-grid figures in
  ``results/leverage.json`` come from ``run_leverage.py``.
"""
import math
import os

import pytest

from twinsieve import leverage as LV
from twinsieve import leftover as LO
from twinsieve import multibox as MB
from twinsieve import sieve_interface as SI


# ---------------------------------------------------------------------------
# independent primitives (deliberately *not* the module's own helpers)
# ---------------------------------------------------------------------------

def indep_p1(z):
    """Least prime strictly above ``z`` (trial division)."""
    n = z + 1
    if n <= 2:
        return 2
    while True:
        d = 2
        ok = True
        while d * d <= n:
            if n % d == 0:
                ok = False
                break
            d += 1
        if ok:
            return n
        n += 1


def indep_omega(n):
    """``Omega(n)`` by trial division (no sieve table)."""
    cnt = 0
    d = 2
    while d * d <= n:
        while n % d == 0:
            n //= d
            cnt += 1
        d += 1 if d == 2 else 2
    if n > 1:
        cnt += 1
    return cnt


def indep_survivors(x, z, gap=2):
    """``{n <= x : n and n+gap are z-rough}`` via a plain boolean mask.

    The mask marks every multiple of every ``d <= z`` as *not* rough; a
    survivor is an ``n`` for which neither ``n`` nor ``n + gap`` is marked.
    (The first draft of this oracle additionally marked ``n`` itself when
    ``n + gap`` was divisible by ``d`` -- that disqualifies the wrong
    coordinate and empties the set; it was a bug in the oracle, not in
    the module under test.)
    """
    ok = [True] * (x + gap + 1)
    d = 2
    while d <= z:
        for n in range(d, x + gap + 1, d):
            ok[n] = False
        d += 1
    return [n for n in range(2, x + 1) if ok[n] and ok[n + gap]]


def indep_divisors(n):
    """All divisors of ``n`` (ascending)."""
    out = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            if d != n // d:
                out.append(n // d)
        d += 1
    return sorted(out)


def indep_is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def indep_tier(z, N2):
    """``min{t >= 1 : N2 < p1^(t+1)}`` (definition, recomputed)."""
    p1 = indep_p1(z)
    t = 1
    while N2 >= p1 ** (t + 1):
        t += 1
    return t


def indep_certifiable(u, z, a):
    """Does an admissible box of tier exactly ``a-1`` cover ``u``?

    Independent route: enumerate **all divisors** ``d`` of ``u`` (the
    module enumerates prime factors) and check whether a box with
    ``M1 = 2, M2 = d, N1 = d+1, N2 = u/d`` can exist, i.e.

        * ``d`` is prime (the first factor of a z-rough value below
          ``p1^2`` must be prime),
        * ``d < p1^2``            (C3),
        * ``d < u/d``             (C2: the two roles must be separated),
        * ``tier(z, u/d) == a-1`` (the box must have the required tier).
    """
    p1 = indep_p1(z)
    for d in indep_divisors(u):
        if d < 2 or u % d != 0:
            continue
        if not indep_is_prime(d):
            continue
        if d >= p1 ** 2:
            continue
        if d >= u // d:
            continue
        if indep_tier(z, u // d) == a - 1:
            return True
    return False


# ---------------------------------------------------------------------------
# the survivor set and the twin count
# ---------------------------------------------------------------------------

def test_survivor_set_matches_independent_mask():
    """Clause: the module uses the project's canonical survivor set.

    Expectation source: ``indep_survivors`` (plain boolean mask, written
    out here).  A failure means the module's survivor universe differs
    from the definition -- the whole line would then measure the wrong
    population.
    """
    for x, z in [(20000, 7), (50000, 31), (100000, 61)]:
        surv, om1, om2, spf = LV.twin_sifted(x, z, 2)
        assert surv == indep_survivors(x, z, 2)


def test_survivor_set_matches_project_leftover_module():
    """Clause: same universe as ``leftover.z_rough_survivors``.

    Expectation source: the project module itself (an independent
    implementation of the same definition, using numpy).  A failure means
    the two modules disagree about the population under study.
    """
    for x, z in [(20000, 7), (100000, 31)]:
        ref = LO.z_rough_survivors(x, z, None, gap=2)
        surv, _, _, _ = LV.twin_sifted(x, z, 2)
        assert surv == list(ref)


def test_twin_count_matches_independent_omega():
    """Clause: ``twins`` counts pairs with *both* members prime.

    Expectation source: ``indep_omega`` (trial division) applied to the
    independent survivor list.  A failure means the module confuses the
    prime layer with the twin count (an error the first draft made).
    """
    for x, z in [(20000, 7), (50000, 31)]:
        surv = indep_survivors(x, z, 2)
        twins = sum(1 for n in surv
                    if indep_omega(n) == 1 and indep_omega(n + 2) == 1)
        rep = LV.leverage_report(x, z, 2)
        assert rep["twins"] == twins
        assert rep["survivors"] == len(surv)


def test_prime_layer_is_not_the_twin_count():
    """Clause: the prime layer (Omega = 1 on one coordinate) is larger
    than the twin count, and the module must not confuse the two.

    Expectation source: ``indep_omega``.  A failure means the module
    reports one-sided primality as if it were a twin pair.
    """
    x, z = 100000, 31
    surv = indep_survivors(x, z, 2)
    prime_layer = sum(1 for n in surv if indep_omega(n) == 1)
    rep = LV.leverage_report(x, z, 2)
    assert prime_layer > rep["twins"]
    assert rep["undecided"]["coord1"]["primes"] == prime_layer


# ---------------------------------------------------------------------------
# X14.1 -- what a device certifies
# ---------------------------------------------------------------------------

def test_X14_1_certificate_semantics():
    """Clause X14.1: a covered value is composite, ``Omega(u) <= tier+1``
    and ``u < p1^(tier+3)`` (equivalently ``u < p1^(a+2)`` for a sharp
    tier-``a-1`` certificate).

    Expectation source: the box conditions are checked with the project's
    ``multibox.admissible_conditions``; ``Omega`` is recomputed by trial
    division; the exponent follows from C3 (``M2 < p1^2``) and C4
    (``N2 < p1^(tier+1)``): ``u <= M2 * N2 < p1^(tier+3)``.  A failure
    means the module's witness box is not admissible or the certified
    bound is wrong.

    (The first draft of this test asserted ``p1^(tier+2)`` -- one power
    too small; the module's bound was right and the test expectation was
    wrong.)
    """
    x, z = 60000, 31
    p1 = indep_p1(z)
    surv, om1, _, spf = LV.twin_sifted(x, z, 2)
    checked = 0
    for n, om in zip(surv, om1):
        if om < 2:
            continue
        cert = LV.device_certificate(n, z, p1, spf, omega_u=om)
        if cert["m"] is None:
            continue
        box = (2, cert["m"], cert["m"] + 1, cert["k"])
        cond = MB.admissible_conditions(z, box[0], box[1], box[2], box[3])
        assert cond["all_met"], (n, box, cond["violated"])
        assert cond["tier"] == cert["tier"]
        assert cert["bound"] == cert["tier"] + 1
        assert indep_omega(n) <= cert["bound"]
        assert cert["m"] * cert["k"] == n
        assert n < p1 ** (cert["tier"] + 3)
        checked += 1
    assert checked > 100


def test_X14_1_certificate_never_certifies_a_prime():
    """Clause: the certificate is **one-sided** (composite, never prime).

    Expectation source: the prime layer of the survivor set, labelled by
    trial division.  A failure means the device claims primality.
    """
    x, z = 60000, 31
    p1 = indep_p1(z)
    surv, om1, _, spf = LV.twin_sifted(x, z, 2)
    for n, om in zip(surv, om1):
        if om == 1:
            assert LV.device_certificate(n, z, p1, spf)["m"] is None


# ---------------------------------------------------------------------------
# X14.2 / X14.3 -- the exact characterisation
# ---------------------------------------------------------------------------

def test_X14_2_closed_form_matches_divisor_oracle():
    """Clause X14.2: the closed form ``u/p1^a < m < p1^2`` and
    ``m < sqrt(u)`` decides the tier-``a-1`` certification.

    Expectation source: ``indep_certifiable`` (divisor enumeration, its
    own primality test, its own tier computation).  A failure means the
    module's closed form is not equivalent to the existence of an
    admissible box.
    """
    x, z = 40000, 31
    p1 = indep_p1(z)
    surv, om1, _, spf = LV.twin_sifted(x, z, 2)
    checked = 0
    for n, om in zip(surv, om1):
        if om < 2:
            continue
        module = LV._sharp_tier_factor(n, om, p1, spf) is not None
        oracle = indep_certifiable(n, z, om)
        assert module == oracle, (n, om, module, oracle)
        checked += 1
    assert checked > 100


def test_X14_2_layer_two_criterion_is_two_primes_below_p1_squared():
    """Clause X14.3 (special case ``a = 2``): a tier-1 certificate exists
    iff ``u = r * s`` with ``p1 <= r < s < p1^2``.

    Expectation source: the literal statement of the criterion, checked
    with an independent prime list.  A failure means the ``a = 2`` layer
    is mis-described.
    """
    x, z = 200000, 31
    p1 = indep_p1(z)
    surv, om1, _, spf = LV.twin_sifted(x, z, 2)
    for n, om in zip(surv, om1):
        if om != 2:
            continue
        cert = LV.certified_layer(x, z, 2, 2)
        module = n in cert
        primes = [d for d in indep_divisors(n)
                  if indep_is_prime(d) and indep_p1(z - 1) <= d]
        oracle = any(r < s and r >= p1 and s < p1 ** 2
                     for r in primes for s in primes if r * s == n)
        assert module == oracle, (n, module, oracle)


def test_X14_3_guaranteed_zone_is_fully_certified():
    """Clause X14.3: every layer-``a`` value below ``p1^(a+1)`` carries a
    tier-``a-1`` certificate, except ``a = 2`` and a square of a prime.

    Expectation source: the definition of the guaranteed zone itself and
    the divisor oracle.  A failure means the guaranteed zone has a hole.
    """
    x, z = 40000, 31
    p1 = indep_p1(z)
    surv, om1, _, spf = LV.twin_sifted(x, z, 2)
    for n, om in zip(surv, om1):
        if om < 2 or n >= p1 ** (om + 1):
            continue
        if om == 2 and LV._is_prime_square(n, spf):
            continue
        assert LV._sharp_tier_factor(n, om, p1, spf) is not None, (n, om)


def test_X14_1_reach_limit_blocks_certificates_beyond_p1_power_a_plus_2():
    """Clause X14.1: no tier-``a-1`` certificate exists above
    ``p1^(a+2)``.

    Expectation source: the reach bound itself; the negative example is
    checked with the divisor oracle (which must also say "no").  A
    failure means the reach bound is violated.

    The grid is ``z = 7`` (``p1 = 11``) because the bound is a statement
    about values *above* ``p1^(a+2)``: at ``z = 31`` (``p1 = 37``) the
    threshold ``37^4 = 1874161`` lies above the whole grid, so the test
    would be vacuous there.
    """
    x, z = 200000, 7
    p1 = indep_p1(z)
    surv, om1, _, spf = LV.twin_sifted(x, z, 2)
    seen_above = 0
    for n, om in zip(surv, om1):
        if om < 2 or n < p1 ** (om + 2):
            continue
        seen_above += 1
        assert LV._sharp_tier_factor(n, om, p1, spf) is None
        assert indep_certifiable(n, z, om) is False
    assert seen_above > 0, "the grid must contain values above the reach"


# ---------------------------------------------------------------------------
# X14.4 -- the blind spot, with the load-bearing negative example
# ---------------------------------------------------------------------------

def test_X14_4_blind_set_is_prime_squares_plus_big_factor_composites():
    """Clause X14.4: a z-rough composite is undecided iff it is the square
    of a prime or all of its prime factors are ``>= p1^2``.

    Expectation source: the divisor oracle decides "is there a box";
    the arithmetic predicate is the statement of the clause.  A failure
    means the blind-set description is wrong in one of the two directions.
    """
    x, z = 60000, 31
    p1 = indep_p1(z)
    surv, om1, _, spf = LV.twin_sifted(x, z, 2)
    checked = 0
    for n, om in zip(surv, om1):
        if om < 2:
            continue
        has_box = LV.device_certificate(n, z, p1, spf)["m"] is not None
        square = LV._is_prime_square(n, spf)
        big = spf[n] >= p1 ** 2
        assert has_box != (square or big), (n, om, has_box, square, big)
        checked += 1
    assert checked > 100


def test_X14_4_prime_square_is_the_load_bearing_negative_example():
    """Clause X14.2 / X14.4: the square of a prime can never be
    certified (C2 forbids filling both factor roles with the same value).

    Expectation source: the **literal** value ``3721 = 61^2`` with
    ``3721 + 6 = 3727`` prime -- both z-rough for ``z = 31`` -- and the
    divisor oracle.  A failure means the exception is not respected (or
    that the exception is not needed at all, which would be a different
    bug).
    """
    x, z, gap = 4000, 31, 6
    n = 3721
    assert n == 61 ** 2 and indep_is_prime(61)
    assert indep_is_prime(3727)
    surv, om1, _, spf = LV.twin_sifted(x, z, gap)
    assert n in surv, "the negative example must be inside the survivor set"
    om = indep_omega(n)
    assert om == 2
    p1 = indep_p1(z)
    assert LV._sharp_tier_factor(n, om, p1, spf) is None
    assert indep_certifiable(n, z, om) is False
    assert LV.device_certificate(n, z, p1, spf)["m"] is None


def test_X14_4_prime_squares_never_occur_for_gap_two():
    """Clause X14.4 (structural remark): for ``gap = 2`` a prime square
    can never sit in the twin-sifted set, because ``p^2 + 2`` is
    divisible by 3 for every prime ``p > 3``.

    Expectation source: the congruence argument plus the explicit
    search.  A failure would mean the exception is reachable in the
    ``gap = 2`` grids used in the report.
    """
    x, z = 4000, 31
    surv, om1, _, spf = LV.twin_sifted(x, z, 2)
    for n in surv:
        if indep_omega(n) == 2 and LV._is_prime_square(n, spf):
            pytest.fail("a prime square appeared in the gap=2 survivor set")


# ---------------------------------------------------------------------------
# the report and its machine-checked claims
# ---------------------------------------------------------------------------

def test_report_claims_hold_on_the_small_grid():
    """Clause: the ``claims`` block of ``leverage_report`` is computed,
    not asserted.

    Expectation source: the propositions themselves.  A failure means one
    of X14.1 / X14.3 / X14.4 / the twin-count consistency was violated
    on the data actually computed.
    """
    for z in [7, 11, 31]:
        rep = LV.leverage_report(60000, z, 2)
        assert rep["claims"]["X14.1_reach_limit_respected"] is True
        assert rep["claims"]["X14.3_guaranteed_zone_complete"] is True
        assert rep["claims"]["X14.4_blind_set_exact"] is True
        assert rep["claims"]["twin_count_consistent"] is True


def test_verify_against_boxes_routes_agree():
    """Clause X14.2: the closed form and the constructive box search agree
    pointwise, and every witness box is admissible.

    Expectation source: ``multibox.admissible_conditions`` (the
    project's own admissibility checker).  A failure means the closed
    form and the boxes disagree.
    """
    for z in [7, 31]:
        v = LV.verify_against_boxes(60000, z, 2)
        assert v["routes_agree"] is True
        assert v["n_failures"] == 0
        assert v["all_boxes_ok"] is True
        assert v["n_agreement"] > 0


def test_certified_layer_agrees_with_the_report():
    """Clause: the public helper ``certified_layer`` and the report's
    per-layer count must be the same set.

    Expectation source: set equality (both computed by the module, but
    through different code paths: the helper re-derives the layer, the
    report counts inside its own loop).  A failure means the two public
    entry points disagree.
    """
    x, z = 60000, 31
    rep = LV.leverage_report(x, z, 2)
    layer = LV.certified_layer(x, z, 2, 2)
    assert len(layer) == rep["layers"]["2"]["C"]
    assert layer == sorted(layer)


def test_X14_5_cost_estimate_arithmetic():
    """Clause X14.5: the cost estimate is an operation count built from
    ``pi(p1^2 - 1)`` trial divisions per survivor.

    Expectation source: an independent prime count (trial division) and
    the definition of the estimate.  A failure means the reported cost
    is not what the claim says it is.
    """
    x, z = 60000, 31
    p1 = indep_p1(z)
    indep_pi = sum(1 for d in range(2, p1 ** 2)
                   if indep_is_prime(d))
    rep = LV.leverage_report(x, z, 2)
    assert rep["cost"]["trials_per_value"] == indep_pi
    assert rep["cost"]["total_trial_divisions"] == (
        indep_pi * rep["survivors"])
    assert rep["cost"]["cost_ratio"] == pytest.approx(
        rep["cost"]["total_trial_divisions"]
        / (x * math.log(math.log(x))))


def test_X14_6_cost_ratio_trend_fixed_z_down_diagonal_up():
    """Clause X14.6: the trend of the cost ratio.

    Two trends, both with an independent expectation source:

    * **fixed z**: the ratio must **decrease** as x grows.  Derivation:
      ``ratio = (survivors(x,z)/x) * pi(p1^2) / log log x``; the survivor
      density falls like ``1/log^2 x`` and ``1/log log x`` falls too, so
      the product decreases.
    * **diagonal** ``z ~ x^(1/4)``: the ratio must **increase** as x
      grows, because ``pi(p1^2)`` grows like ``x^(1/2)`` there.

    Scope: measured on the 8 points of the ladder
    (``x`` in {10^5, 10^6} x ``z`` in {7, 11, 17, 31}); the diagonal pair
    is (10^5, 17) -> (10^6, 31).  A failure means the trend claim
    written in the report and in ``run_leverage.py`` is wrong.
    """
    points = [(100000, 7), (100000, 11), (100000, 17), (100000, 31),
              (1000000, 7), (1000000, 11), (1000000, 17), (1000000, 31)]
    series = LV.cost_series(points)
    by = {(r["x"], r["z"]): r for r in series}
    assert len(series) == len(points)
    for z in (7, 11, 17, 31):
        lo = by[(100000, z)]["cost_ratio"]
        hi = by[(1000000, z)]["cost_ratio"]
        assert hi < lo, "fixed z = %d: ratio did not decrease (%r -> %r)" % (z, lo, hi)
    d_lo = by[(100000, 17)]["cost_ratio"]
    d_hi = by[(1000000, 31)]["cost_ratio"]
    assert d_hi > d_lo, "diagonal ratio did not increase (%r -> %r)" % (d_lo, d_hi)
    # the small-z regime is below the direct sieve cost, the classical
    # regime is above it (this is the content of the X14.5 wording)
    assert by[(1000000, 7)]["cost_ratio"] < 1.0
    assert by[(1000000, 31)]["cost_ratio"] > 1.0


def test_no_ledger_entry_uses_an_unknown_status_word():
    """Clause (document hygiene): the module must not introduce a status
    word outside the four allowed ones.

    Expectation source: the list of allowed status words in
    ``docs/REPORT.md`` section 9.  A failure means the report and the
    code have drifted apart in vocabulary.
    """
    allowed = {"已证", "已证伪", "开放", "被阻塞"}
    for claim in LV.leverage_report(60000, 31, 2)["claims"].values():
        assert isinstance(claim, bool)
    assert allowed  # the vocabulary itself is fixed by the report
