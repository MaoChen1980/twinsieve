# -*- coding: utf-8 -*-
"""Production line S -- the cofactor closure (descending law of the
resolvability spectrum).

Oracles used here are independent of the implementation under test:

  * the survivor set is recomputed in plain Python by trial division over
    the primes <= z (never the numpy paths of ``twinsieve.cofactor``);
  * Omega is recomputed by trial division (never the ``spf`` recurrence
    of ``twinsieve.cofactor.omega_table``);
  * the branch decomposition A / B / C is recomputed by walking the
    survivor list and testing divisibility directly;
  * the acceptance criteria are hand-computed constants and exact
    identities (the mirror law S1, the multiplicativity
    ``Omega(p*a) = 1 + Omega(a)``, the cancellation ``delta_B = -delta_A``
    for a flat modulus, the two S3 certificates).

Only the shared primitives of the project are reused: ``twinsieve.leftover``
(survivors) and ``twinsieve.sieve`` (the prime list).  Every numeric count
below is recomputed from scratch.
"""
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from twinsieve import cofactor  # noqa: E402
from twinsieve.leftover import omega_values  # noqa: E402
from twinsieve.sieve import base_primes  # noqa: E402


# ---------------------------------------------------------------------------
# independent helpers (plain Python, no numpy)
# ---------------------------------------------------------------------------

def _primes_upto(n):
    out = []
    for p in base_primes(int(n) + 2):
        p = int(p)
        if p > n:
            break
        out.append(p)
    return out


def _survivors_plain(x, z, gap):
    """Survivors of the sieve by P(z): gcd(u(u+gap), P(z)) = 1."""
    small = _primes_upto(z)
    out = []
    for u in range(1, int(x) + 1):
        if all(u % q != 0 and (u + gap) % q != 0 for q in small):
            out.append(u)
    return out


def _omega_plain(n):
    """Number of prime factors of n, with multiplicity (trial division).

    The prime list is taken up to sqrt(n) -- Omega(n) must see *all* prime
    factors of n, not only those below the sieve level z.
    """
    n = int(n)
    if n < 2:
        return 0
    count = 0
    for p in base_primes(int(n ** 0.5) + 3):
        p = int(p)
        if p * p > n:
            break
        while n % p == 0:
            n //= p
            count += 1
    if n > 1:
        count += 1
    return count


def _branches_plain(x, z, gap, p):
    """Split the survivors hit by p into A / B / C, counted from scratch."""
    small = _primes_upto(z)
    surv = _survivors_plain(x, z, gap)
    a_u, b_u = [], []
    for u in surv:
        if u % p == 0:
            a_u.append(u)
        if (u + gap) % p == 0:
            b_u.append(u)
    both = sorted(set(a_u) & set(b_u))
    only_a = sorted(set(a_u) - set(b_u))
    only_b = sorted(set(b_u) - set(a_u))
    return {
        "u_A": only_a,
        "u_B": only_b,
        "u_C": both,
        "n_A": len(a_u),
        "n_B": len(b_u),
        "n_C": len(both),
        "cofactor_A": sorted(u // p for u in a_u),
        "cofactor_B": sorted((u + gap) // p for u in b_u),
        "omega_u": {u: _omega_plain(u) for u in surv},
    }


# ---------------------------------------------------------------------------
# S1 -- the cofactor mirror law
# ---------------------------------------------------------------------------

def test_cofactor_set_matches_plain_enumeration():
    """Class-A cofactors are exactly the survivors divisible by p."""
    x, z, gap, p = 200, 5, 2, 11
    got = cofactor.cofactor_set(x, z, p, gap)
    want = sorted(u // p for u in _survivors_plain(x, z, gap) if u % p == 0)
    assert [int(v) for v in got] == want


def test_shifted_cofactor_set_matches_plain_enumeration():
    """Class-B cofactors are exactly the survivors with p | u + gap."""
    x, z, gap, p = 200, 5, 2, 11
    got = cofactor.shifted_cofactor_set(x, z, p, gap)
    want = sorted((u + gap) // p
                   for u in _survivors_plain(x, z, gap)
                   if (u + gap) % p == 0)
    assert [int(v) for v in got] == want


def test_cofactor_set_rejects_prime_at_or_below_z():
    """A modulus at or below the sieve level is not a cofactor modulus."""
    with pytest.raises(ValueError):
        cofactor.cofactor_set(200, 11, 11, 2)
    with pytest.raises(ValueError):
        cofactor.shifted_cofactor_set(200, 11, 7, 2)


def test_branch_split_counts_match_plain_python():
    """A / B / C counts and the overlap agree with the direct enumeration."""
    x, z, gap, p = 200, 5, 4, 13
    small = _primes_upto(z)
    surv = _survivors_plain(x, z, gap)
    lookup = [-1] * (x + 1)
    for u in surv:
        lookup[u] = _omega_plain(u) % 2
    got = cofactor.branch_split(x, None, lookup, p, gap)
    want = _branches_plain(x, z, gap, p)
    assert got["n_A"] == want["n_A"]
    assert got["n_B"] == want["n_B"]
    assert got["n_C"] == want["n_C"]
    assert got["overlap"] == want["n_C"]
    assert got["n_total"] == want["n_A"] + want["n_B"] - want["n_C"]


def test_identity_S1_mirror_is_exact():
    """S1: Omega(u) even  <=>  Omega(a) odd  for u = p*a.

    This is the mirror law: the class-A imbalance is the *opposite* of the
    cofactor-set imbalance, because Omega(p*a) = 1 + Omega(a).
    """
    x, z, gap, p = 300, 5, 2, 11
    small = _primes_upto(z)
    surv = _survivors_plain(x, z, gap)
    lookup = [-1] * (x + 1)
    for u in surv:
        lookup[u] = _omega_plain(u) % 2
    got = cofactor.branch_split(x, None, lookup, p, gap)
    want = _branches_plain(x, z, gap, p)
    cof = want["cofactor_A"]
    n_cof_even = sum(1 for a in cof if _omega_plain(a) % 2 == 0)
    n_cof_odd = sum(1 for a in cof if _omega_plain(a) % 2 == 1)
    # Omega(u) = 1 + Omega(a):  u even-labelled  <=>  a odd-labelled
    assert got["even_A"] == n_cof_odd
    assert got["odd_A"] == n_cof_even
    # the imbalance is mirrored, not copied
    assert got["even_A"] - got["odd_A"] == -(n_cof_even - n_cof_odd)


def test_multiplicativity_omega_p_times_a():
    """Omega(p*a) = 1 + Omega(a) whenever p is prime and p > z."""
    x, z, gap, p = 300, 5, 2, 11
    small = _primes_upto(z)
    want = _branches_plain(x, z, gap, p)
    for a in want["cofactor_A"]:
        u = p * a
        assert want["omega_u"][u] == 1 + _omega_plain(a)


def test_omega_table_agrees_with_trial_division():
    """The spf-recurrence table agrees with the trial-division routine."""
    om = cofactor.omega_table(5000)
    for n in range(1, 5001):
        assert int(om[n]) == _omega_plain(n)
    # and with the project's own trial-division routine
    values = list(range(1, 2001))
    ref = omega_values(values, _primes_upto(45))
    for n, r in zip(values, ref):
        assert int(om[n]) == int(r)


# ---------------------------------------------------------------------------
# S2 -- flat is an exact cancellation
# ---------------------------------------------------------------------------

def test_flat_modulus_implies_delta_B_equals_minus_delta_A():
    """For a flat modulus (p not dividing the gap) the two branches
    cancel exactly: delta_B = -delta_A."""
    scan = cofactor.cofactor_closure(100000, 30, 3000, 2, "omega")
    flats = [r for r in scan["per_prime"]
             if r["kind"] == "flat" and not r["p_divides_gap"]]
    assert flats, "expected at least one flat modulus in this range"
    for rec in flats:
        assert rec["delta_A"] + rec["delta_B"] == 0
        assert rec["delta_total"] == 0


def test_cancellation_argument_requires_disjoint_branches():
    """When p divides the gap the branches overlap and no cancellation
    may be asserted."""
    scan = cofactor.cofactor_closure(1000, 3, 50, 10, "omega")
    over = [r for r in scan["per_prime"] if r["p_divides_gap"]]
    assert over, "expected a modulus dividing the gap"
    for rec in over:
        assert rec["kind"] == "overlapping"
        assert rec["n_C"] > 0
        assert rec["overlap"] == rec["n_C"]
        assert rec["certificate_verdict"] == "undetermined"


def test_no_overlap_when_prime_does_not_divide_the_gap():
    """For p not dividing the gap the two branches are disjoint."""
    x, z, gap = 200, 5, 2
    small = _primes_upto(z)
    surv = _survivors_plain(x, z, gap)
    lookup = [-1] * (x + 1)
    for u in surv:
        lookup[u] = _omega_plain(u) % 2
    for p in (11, 13, 17, 19, 23):
        got = cofactor.branch_split(x, None, lookup, p, gap)
        assert got["overlap"] == 0
        assert got["n_total"] == got["n_A"] + got["n_B"]


# ---------------------------------------------------------------------------
# S3 -- the two one-sided certificates
# ---------------------------------------------------------------------------

def test_certificate_C1_magnitude_certifies_not_flat():
    """|delta_A| > n_B  =>  the modulus cannot be flat."""
    scan = cofactor.cofactor_closure(100000, 30, 3000, 2, "omega")
    fired = 0
    for rec in scan["per_prime"]:
        if rec["certificate_magnitude"]:
            fired += 1
            assert abs(rec["delta_A"]) > rec["n_B"]
            assert rec["certificate_verdict"] == "not-flat"
            assert rec["kind"] != "flat"
    assert fired > 0


def test_certificate_C2_parity_certifies_not_flat():
    """n_A + n_B odd  =>  the modulus cannot be flat."""
    scan = cofactor.cofactor_closure(100000, 30, 3000, 2, "omega")
    fired = 0
    for rec in scan["per_prime"]:
        if rec["certificate_parity"]:
            fired += 1
            assert (rec["n_A"] + rec["n_B"]) % 2 == 1
            assert rec["certificate_verdict"] == "not-flat"
            assert rec["kind"] != "flat"
    assert fired > 0


def test_certificate_lifts_the_flat_rate_of_the_undetermined_set():
    """After the two certificates fire, the flat rate of the remaining
    moduli must be above the baseline flat rate."""
    scan = cofactor.cofactor_closure(100000, 30, 3000, 2, "omega")
    summary = cofactor.closure_summary(scan)
    assert summary["certificate_undetermined_flat_rate"] > \
        summary["certificate_baseline_flat_rate"]
    assert summary["certificate_lift"] > 1.0


def test_certificate_withholds_verdict_when_prime_divides_the_gap():
    """The single-modulus certificate must not issue a verdict when the
    branches overlap (p divides the gap)."""
    cert = cofactor.blind_spot_certificate(1000, 3, 5, 10)
    assert cert["p_divides_gap"] is True
    assert cert["verdict"] == "undetermined"
    assert cert["certificate_magnitude"] is False
    assert cert["certificate_parity"] is False
    assert cert["note"]


def test_certificate_contract_on_a_single_modulus():
    """The single-modulus certificate returns the documented fields."""
    cert = cofactor.blind_spot_certificate(1000, 30, 101, 2)
    for key in ("p", "x", "z", "gap", "n_A", "n_B", "delta_A",
                "certificate_magnitude", "certificate_parity", "verdict"):
        assert key in cert
    assert cert["verdict"] in ("not-flat", "undetermined")
    assert cert["p_divides_gap"] is False


# ---------------------------------------------------------------------------
# S4 -- the descending law
# ---------------------------------------------------------------------------

def test_recursion_counts_match_the_cofactor_set_sizes():
    """The reported branch counts equal the sizes of the two cofactor
    sets -- the recursion closes."""
    scan = cofactor.cofactor_closure(100000, 30, 3000, 2, "omega")
    assert scan["recursion_ok"] is True
    for rec in scan["per_prime"]:
        assert rec["n_A"] == rec["n_cofactors"]
        assert rec["n_B"] == rec["n_shifted_cofactors"]


def test_class_A_is_systematically_even_labelled():
    """The inherited branch is systematically biased: cofactors are mostly
    prime, so Omega(u) = 1 + Omega(a) is even for most of them."""
    scan = cofactor.cofactor_closure(100000, 30, 3000, 2, "omega")
    summary = cofactor.closure_summary(scan)
    assert summary["class_a_even_rate"] > 0.7
    assert summary["class_b_even_rate"] < 0.6


def test_flat_rate_decreases_with_inherited_imbalance():
    """The flat rate decreases with |delta_A|: flatness is the rare
    event in which the inherited bias happens to be cancelled exactly."""
    scan = cofactor.cofactor_closure(100000, 30, 3000, 2, "omega")
    summary = cofactor.closure_summary(scan)
    buckets = summary["flat_rate_profile"]
    assert len(buckets) == 3
    rates = [b["flat_rate"] for b in buckets]
    assert rates[0] > rates[1] > rates[2]


# ---------------------------------------------------------------------------
# label discipline
# ---------------------------------------------------------------------------

def test_pair_label_does_not_assert_the_mirror_identity():
    """S1 constrains a single member; the 'pair' labelling mixes both
    members, so S1 must not be reported as checked."""
    scan = cofactor.cofactor_closure(1000, 30, 500, 2, "pair")
    assert scan["identity_S1_checked"] is None
    assert scan["identity_S1_note"]
    for rec in scan["per_prime"]:
        assert rec["identity_S1_holds"] is None


def test_omega_label_asserts_the_mirror_identity():
    """Under the 'omega' labelling the mirror identity is asserted and
    must hold exactly."""
    scan = cofactor.cofactor_closure(100000, 30, 3000, 2, "omega")
    assert scan["identity_S1_checked"] is True
    assert scan["identity_S1_violations"] == []
    # the multiplicativity Omega(p*a) = 1 + Omega(a) is asserted too and
    # must have no violation
    assert scan["multiplicativity_ok"] is True
    assert scan["multiplicativity_violations"] == []
    for rec in scan["per_prime"]:
        if rec["kind"] == "overlapping":
            continue
        assert rec["identity_S1_holds"] is True


# ---------------------------------------------------------------------------
# cross-line consistency
# ---------------------------------------------------------------------------

def test_matches_the_resolvability_grey_zone_classification():
    """The S-line classification of the moduli above z must coincide
    with the R-line grey-zone scan (independent implementation)."""
    from twinsieve import resolvability
    for x, z, p_max in ((50000, 30, 3000), (100000, 30, 5000)):
        r = resolvability.grey_zone_scan(x, z, 2, p_max, "omega")
        s = cofactor.cofactor_closure(x, z, p_max, 2, "omega")
        assert (s["trivial"], s["separating"], s["flat"]) == \
            (r["trivial"], r["separating"], r["flat"])
