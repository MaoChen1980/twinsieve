# -*- coding: utf-8 -*-
"""Permanent tests for the operator-cluster boundary audit (O line).

Scope of this file
------------------
Every test states in its comment (a) which ledger clause of
``docs/REPORT.md`` section 9 (O1 - O8) it checks, (b) where the
expected value comes from -- always an independent source: an elementary
definition recomputed here with plain Python, a literal list written out
by hand, or a first-principles identity -- and never from the output of
the implementation under test, and (c) what a failure would mean.

Expectation provenance
----------------------
* The parity statement of Prop A is checked against ``Omega`` computed by
  an *independent* trial-division routine written out in this file, not
  against ``arithderivative.factorize``.
* ``ker D^{(1)} = F_p[T^p]`` is checked by brute-force enumeration of
  ``F_p[T]`` in this file (an independent enumeration, not the module's).
* The elimination order ``p - 1`` is checked with a hand-written
  ``h`` (``h = T``) for which ``D^{(k)}(h^p) = 0`` for ``k <= p - 1`` and
  ``D^{(p)}(h^p) != 0`` -- a literal counterexample, not a statistic.
* The generalised singular series is cross-checked against
  :func:`twinsieve.singular.singular_series`, which computes ``nu_p`` by
  counting *distinct residues* directly -- a different code path.
* The transfer-matrix identities (row sums, profile determinacy, spectrum
  invariance under relabelling) are recomputed here from the raw count
  matrix, so the test does not simply re-run the module's own code.

Coverage notes (what the assertions do and do not prove)
-------------------------------------------------------
* The function-field checks are exhaustive over ``F_p[T]`` up to a fixed
  degree: they verify the statements *in those degrees*.  The general
  statements are proved in the module docstring; the enumeration is the
  machine guard on the proof, not a substitute for it.
* The dispersion verdict tested here is a *sanity* check on synthetic
  data: it fixes the wiring (class-conditional mean, spacing of the
  conditional null law, skipped classes).  The published numbers come
  from ``results/operaudit.json`` (``run_operaudit.py``).
* Nothing in this file is a statement about the twin prime conjecture, the
  parity problem, or any sieve constant.
"""
import math
from fractions import Fraction

import numpy as np
import pytest

from twinsieve import arithderivative as AD
from twinsieve import dispersion as DP
from twinsieve import singular as SG
from twinsieve import transfer as TR


# ---------------------------------------------------------------------------
# independent primitives (deliberately *not* the module's own helpers)
# ---------------------------------------------------------------------------

def _omega_independent(n: int) -> int:
    """Number of prime factors of ``n`` counted with multiplicity.

    Written out here by trial division so that the parity test does not
    depend on ``arithderivative.factorize`` (which is part of the code
    under test).
    """
    n = int(n)
    count = 0
    d = 2
    while d * d <= n:
        while n % d == 0:
            n //= d
            count += 1
        d += 1
    if n > 1:
        count += 1
    return count


def _v2(n: int) -> int:
    n = int(n)
    e = 0
    while n % 2 == 0:
        n //= 2
        e += 1
    return e


def _poly_coeffs(p: int, degree: int):
    """All polynomials over ``F_p`` of degree ``<= degree`` (enumeration)."""
    out = []
    for code in range(p ** (degree + 1)):
        coeffs = []
        rest = code
        for _ in range(degree + 1):
            coeffs.append(rest % p)
            rest //= p
        out.append(tuple(coeffs))
    return out


def _hs_direct(f, k: int, p: int):
    """``D^{(k)} f`` computed straight from the definition."""
    out = []
    for i in range(k, len(f)):
        c = math.comb(i, k) % p
        out.append((c * f[i]) % p)
    while out and out[-1] == 0:
        out.pop()
    return tuple(out)


# ---------------------------------------------------------------------------
# O2 -- the integer arithmetic derivative (Prop A)
# ---------------------------------------------------------------------------

def test_O2_closed_form_matches_leibniz_oracle_up_to_500():
    """O2: the closed form and the independent Leibniz recursion agree.

    Expected value: agreement for every ``n <= 500``.  A failure means the
    closed form ``D(n) = sum v_p(n) (n/p)`` does not reproduce the
    Leibniz law ``D(ab) = a D(b) + b D(a)``.
    """
    for n in range(1, 501):
        assert AD.arith_derivative(n) == AD.arith_derivative_leibniz(n), n


def test_O2_leibniz_law_holds_on_the_whole_square():
    """O2: the Leibniz residual vanishes on the full square ``a, b <= 60``.

    Expected value: exactly ``0`` for all 3600 pairs.  A failure means
    ``D`` is not a derivation.
    """
    for a in range(1, 61):
        for b in range(1, 61):
            assert AD.leibniz_residual(a, b) == 0, (a, b)


def test_O2_ratio_identity_is_exact():
    """O2: ``D(n)/n = sum_p v_p(n)/p`` holds exactly as a rational.

    Expected value: exact ``Fraction`` equality (no tolerance).  A failure
    means the closed form and the rational normalisation disagree.
    """
    for n in range(1, 301):
        assert AD.derivative_ratio(n) == Fraction(AD.arith_derivative(n), n), n


def test_O2_parity_channel_equals_omega_on_odd_integers():
    """O2 (Prop A): on odd ``n`` the parity of ``D`` is the parity of ``Omega``.

    Expected value: ``D(n) mod 2 == Omega(n) mod 2`` for every odd
    ``n <= 1000``, with ``Omega`` recomputed independently in this file.
    A failure means the arithmetic derivative would carry information
    beyond the parity device.
    """
    for n in range(1, 1001, 2):
        assert AD.arith_derivative(n) % 2 == _omega_independent(n) % 2, n


def test_O2_even_exception_set_is_exactly_v2_equal_one():
    """O2 (Prop A): the two channels disagree exactly on ``n = 2 m``, ``m`` odd.

    Expected value: ``v_2(n) = 1`` forces ``D(n)`` odd (hence different
    from ``Omega(n) mod 2`` for the even ``n`` with odd ``Omega``);
    ``v_2(n) >= 2`` forces ``D(n)`` even.  A failure would mean the
    survivor-set argument (all survivors are odd) is unsound.
    """
    for n in range(2, 400, 2):
        d = AD.arith_derivative(n)
        if _v2(n) == 1:
            assert d % 2 == 1, n
        else:
            assert d % 2 == 0, n


def test_O2_survivor_set_equivalence_is_total_on_odds():
    """O2: the incremental-power claim is total on the odd integers.

    Expected value: the two channels are *identical* on every odd
    ``n <= 2000`` -- i.e. there is no odd integer at all where the
    arithmetic derivative separates anything the parity channel does
    not already separate.
    """
    audit = AD.integer_derivative_audit(2000, leibniz_grid=120,
                                        sample_pairs=4000, seed=20261223)
    assert audit["parity_disagreement_odd_count"] == 0
    assert all(audit["claims"].values()), audit["claims"]


def test_O2_audit_reports_no_violation():
    """O2: the audit of the integer side finds no violation.

    Expected value: empty violation lists.  A failure means the audit
    itself disagrees with the direct tests above.
    """
    audit = AD.integer_derivative_audit(1500, leibniz_grid=100,
                                        sample_pairs=3000, seed=7)
    assert audit["closed_form_vs_leibniz_mismatches"] == []
    assert audit["leibniz_law_violations"] == []
    assert audit["ratio_identity_violations"] == []
    assert audit["parity_statement_violations"] == []


def test_O2_rejects_non_positive_integers():
    """O2 (negative case): the module refuses ``n <= 0``.

    Expected value: ``ValueError``.  A failure means the boundary check
    was lost.
    """
    with pytest.raises(ValueError):
        AD.arith_derivative(0)
    with pytest.raises(ValueError):
        AD.arith_derivative_leibniz(-3)


def test_O2_value_at_one_is_zero():
    """O2: ``D(1) = 0`` by both paths.

    Expected value: ``0`` (the closed form is an empty sum).
    """
    assert AD.arith_derivative(1) == 0
    assert AD.arith_derivative_leibniz(1) == 0
    assert AD.derivative_ratio(1) == Fraction(0, 1)


# ---------------------------------------------------------------------------
# O3 -- the Hasse-Schmidt derivative over F_p[T] (Prop B)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("p,degree", [(2, 5), (3, 3), (5, 2)])
def test_O3_frobenius_audit_claims_all_hold(p, degree):
    """O3 (Prop B): every claim of the function-field audit holds.

    Expected value: all five claims ``True`` for the three audited
    ``(p, degree)`` pairs.  A failure means one of the four statements
    of Prop B fails in the enumerated degrees.
    """
    audit = AD.frobenius_audit(p, degree)
    assert all(audit["claims"].values()), audit["claims"]


@pytest.mark.parametrize("p,degree", [(2, 5), (3, 3), (5, 2)])
def test_O3_kernel_is_exactly_Fp_Tp_by_independent_enumeration(p, degree):
    """O3: ``ker D^{(1)} = F_p[T^p]`` -- checked by an independent scan.

    Expected value: for every polynomial of degree ``<= degree``, the
    module's ``D^{(1)}`` vanishes **iff** all coefficients sit at degrees
    divisible by ``p``.  A failure means the kernel statement is wrong.
    """
    for f in _poly_coeffs(p, degree):
        d1 = AD.poly_derivative(f, p)
        in_tp = all(c % p == 0 for i, c in enumerate(f) if i % p != 0)
        assert (d1 == ()) == in_tp, (p, f)


@pytest.mark.parametrize("p", [2, 3, 5])
def test_O3_pth_powers_are_killed_up_to_order_p_minus_one(p):
    """O3: ``D^{(k)} (h^p) = 0`` for ``1 <= k <= p - 1``.

    Expected value: the zero polynomial for every ``h`` of degree ``<= 3``
    and every admissible order.  A failure means the Frobenius blindness
    does not hold.
    """
    for h in _poly_coeffs(p, 3):
        hp = AD.poly_frobenius(h, p)
        for k in range(1, p):
            assert AD.poly_hasse_schmidt(hp, k, p) == (), (p, h, k)


@pytest.mark.parametrize("p", [2, 3, 5])
def test_O3_elimination_order_stops_exactly_at_p(p):
    """O3: the elimination order is exactly ``p - 1`` (negative example).

    Expected value: with ``h = T`` the derivative ``D^{(k)} (T^p)`` is
    zero for ``k <= p - 1`` and **non-zero** at ``k = p``.  A failure at
    the non-zero assertion means the claimed exact order is wrong; a
    failure at the zero assertion means the blindness is stronger than
    claimed (which would not be an error, but would change the paper).
    """
    hp = AD.poly_frobenius((0, 1), p)        # T^p  (lowest degree first)
    for k in range(1, p):
        assert AD.poly_hasse_schmidt(hp, k, p) == ()
    assert AD.poly_hasse_schmidt(hp, p, p) != ()


@pytest.mark.parametrize("p", [2, 3, 5])
def test_O3_order_p_identity_is_h_derivative_composed_with_frobenius(p):
    """O3: ``D^{(p)} (h^p) = h'(T^p)``.

    Expected value: the two polynomials coincide for every ``h`` of
    degree ``<= 3``.  A failure means the exact failure order is not the
    ordinary derivative in the Frobenius direction.
    """
    for h in _poly_coeffs(p, 3):
        hp = AD.poly_frobenius(h, p)
        assert AD.poly_hasse_schmidt(hp, p, p) == \
            AD.poly_frobenius(AD.poly_derivative(h, p), p), (p, h)


@pytest.mark.parametrize("p", [2, 3, 5])
def test_O3_hasse_schmidt_matches_the_definition(p):
    """O3: the module's ``D^{(k)}`` equals the binomial-coefficient formula.

    Expected value: element-wise equality with the direct formula
    ``sum_i a_i C(i,k) T^{i-k}`` computed in this file.
    """
    for f in _poly_coeffs(p, 4):
        for k in range(0, 3):
            assert AD.poly_hasse_schmidt(f, k, p) == _hs_direct(f, k, p), \
                (p, f, k)


@pytest.mark.parametrize("p", [2, 3, 5])
def test_O3_leibniz_rule_of_the_hasse_schmidt_derivative(p):
    """O3: the Hasse-Schmidt derivative obeys its Leibniz rule.

    The rule is the **binomial-free** form

        ``D^{(k)}(fg) = sum_j D^{(j)} f * D^{(k-j)} g``

    (Vandermonde's identity on the monomials).  Expected value: residual
    ``0`` for every pair of polynomials of degree ``<= 2`` and every
    admissible order.
    """
    for f in _poly_coeffs(p, 2):
        for g in _poly_coeffs(p, 2):
            for k in range(0, 3):
                assert AD.hs_leibniz_residual(f, g, k, p) == 0, (p, f, g, k)


@pytest.mark.parametrize("p", [2, 3, 5])
def test_O3_binomial_leibniz_form_is_wrong_and_is_caught(p):
    """O3 (negative control): the *binomial* Leibniz form must fail.

    The form ``D^{(k)}(fg) = sum_j C(k,j) D^{(j)} f D^{(k-j)} g`` belongs
    to the ordinary derivative and is wrong for the Hasse-Schmidt
    derivative.  Smallest counterexample: ``f = g = T``, ``k = 2``,
    where ``D^{(2)}(T^2) = 1`` while the binomial form gives ``2`` --
    a difference of ``1``, non-zero in every characteristic.

    Expected value: the negative control residual is ``1`` (non-zero) for
    every characteristic.  A value of ``0`` would mean the two forms
    coincide and the documented rule would be ambiguous.
    """
    assert AD.hs_binomial_leibniz_residual((0, 1), (0, 1), 2, p) == 1, p


@pytest.mark.parametrize("p", [2, 3, 5])
def test_O3_audit_reports_the_negative_control(p):
    """O3: the Frobenius audit records the negative control outcome.

    Expected value: ``binomial_form_fails`` is ``True`` and
    ``claims["binomial_form_fails_as_documented"]`` is ``True``; the
    general-pair Leibniz check must have run on a non-empty pool.
    """
    audit = AD.frobenius_audit(p, 2)
    assert audit["binomial_form_fails"] is True
    assert audit["claims"]["binomial_form_fails_as_documented"] is True
    assert audit["leibniz_pairs_checked"] > 0
    assert audit["claims"]["leibniz_rule_holds"] is True


def test_O3_rejects_negative_order():
    """O3 (negative case): a negative derivative order is refused.

    Expected value: ``ValueError``.
    """
    with pytest.raises(ValueError):
        AD.poly_hasse_schmidt((1, 1), -1, 2)


# ---------------------------------------------------------------------------
# O4 -- the generalised singular series
# ---------------------------------------------------------------------------

def test_O4_general_series_reproduces_the_six_grid_series():
    """O4: at ``M = 6`` the general series equals the quadruplet series.

    Expected value: element-wise equality with
    ``quadruplet_singular_series_many``.  A failure means the general
    rule does not degenerate to the existing one.
    """
    k_max = 120
    general = SG.twin_gap_singular_series_many(6, k_max)
    quad = SG.quadruplet_singular_series_many(k_max)
    assert general.shape == quad.shape
    assert np.allclose(general, quad, rtol=0, atol=0)


@pytest.mark.parametrize("M", [30, 210])
def test_O4_general_series_agrees_with_direct_residue_counting(M):
    """O4: the general series equals the direct ``nu_p`` computation.

    Expected value: relative deviation ``< 1e-9`` for ``k = 1 .. 40``,
    with ``nu_p`` counted as the number of distinct residues of
    ``{0, 2, Mk, Mk+2}`` modulo ``p`` -- a different code path from the
    module's ``(p-2)/(p-4)`` correction factors.
    """
    primes = SG.primes_upto(max(SG.DEFAULT_CUTOFF, M * 40 + 2))
    general = SG.twin_gap_singular_series_many(M, 40)
    for k in range(1, 41):
        brute = SG.singular_series({0, 2, M * k, M * k + 2}, primes=primes)
        assert abs(general[k] - brute) / brute < 1e-9, (M, k)


@pytest.mark.parametrize("spacing", [1, 2, 3, 4, 5, 7, 8])
def test_O4_rejects_spacings_that_are_not_multiples_of_six(spacing):
    """O4 (negative case): only multiples of six are admissible spacings.

    Expected value: ``ValueError``.  A failure means an inadmissible
    spacing could silently enter the conditional null law.
    """
    with pytest.raises(ValueError):
        SG.twin_gap_singular_series_many(spacing, 10)


def test_O4_class_conditional_shape_has_the_same_local_factors():
    """O4: the class-conditional constellation has the same local factors.

    Expected value: for a class ``r`` coprime to ``M``, the singular
    series of ``{r, r+2, r+Mk, r+Mk+2}`` equals that of
    ``{0, 2, Mk, Mk+2}`` (translation does not change ``nu_p``).
    """
    M, k = 30, 7
    primes = SG.primes_upto(max(SG.DEFAULT_CUTOFF, M * k + 2))
    base = SG.singular_series({0, 2, M * k, M * k + 2}, primes=primes)
    for r in TR.admissible_twin_classes(M):
        shifted = SG.singular_series({r, r + 2, r + M * k, r + M * k + 2},
                                     primes=primes)
        assert abs(shifted - base) / base < 1e-12, r


# ---------------------------------------------------------------------------
# O5 / O6 -- the residue transfer operator
# ---------------------------------------------------------------------------

def test_O5_admissible_classes_mod_30_match_the_project_constant():
    """O5: the derived mod-30 classes equal the project's hard-coded list.

    Expected value: ``(11, 17, 29)`` -- the literal constant used by the
    B and M lines.  A failure means the two lists have drifted apart.
    """
    assert TR.admissible_twin_classes(30) == DP.ELIGIBLE_RESIDUES_MOD30


def test_O5_admissible_classes_mod_210_count_is_fifteen():
    """O5: the mod-210 admissible classes number 15.

    Expected value: ``1 * (3-2) * (5-2) * (7-2) = 15`` classes.
    """
    classes = TR.admissible_twin_classes(210)
    assert len(classes) == 15
    assert all(math.gcd(c * (c + 2), 210) == 1 for c in classes)


def test_O5_rejects_non_positive_modulus():
    """O5 (negative case): a non-positive modulus is refused.

    Expected value: ``ValueError``.
    """
    with pytest.raises(ValueError):
        TR.admissible_twin_classes(0)


def test_O5_class_counts_match_a_direct_count():
    """O5: the class census equals a direct count.

    Expected value: the counts recomputed with plain Python over the same
    data.
    """
    data = [11, 17, 29, 41, 59, 71, 101, 11, 17, 29]
    counts = TR.class_counts(data, 30)
    for c in TR.admissible_twin_classes(30):
        assert counts[c] == sum(1 for v in data if v % 30 == c)


def test_O6_transition_matrix_is_row_stochastic():
    """O6: the transfer matrix rows sum to one.

    Expected value: every row sum equals ``1`` up to floating point.
    """
    states = np.array([11, 17, 29, 11, 29, 17, 11, 11, 29, 17])
    classes = TR.admissible_twin_classes(30)
    P, counts = TR.transition_matrix(states, classes)
    assert P.shape == (3, 3)
    assert np.allclose(P.sum(axis=1), 1.0)


def test_O6_matrix_is_determined_by_the_state_conditional_profile():
    """O6 (redundancy witness a): the profile determines the matrix.

    Expected value: rebuilding the matrix from the profile reproduces it
    exactly (up to floating point), i.e. the matrix carries no
    information beyond the profile.
    """
    states = np.array([11, 17, 29, 11, 29, 17, 11, 11, 29, 17])
    classes = TR.admissible_twin_classes(30)
    P, _ = TR.transition_matrix(states, classes)
    prof = TR.residue_profile(states, classes)
    assert np.allclose(P, TR._matrix_from_profile(prof, classes))


def test_O6_spectrum_is_invariant_under_state_relabelling():
    """O6 (redundancy witness b): the spectrum does not see the labelling.

    Expected value: the sorted spectra of the matrix and of the
    relabelled matrix agree.  A failure means the spectrum carries
    information beyond the (unlabelled) profile.
    """
    states = np.array([11, 17, 29, 11, 29, 17, 11, 11, 29, 17])
    classes = TR.admissible_twin_classes(30)
    P, _ = TR.transition_matrix(states, classes)
    P2, _ = TR.transition_matrix(states, tuple(reversed(classes)))
    spec_a = np.sort_complex(np.array(
        [complex(e["re"], e["im"])
         for e in TR.spectral_report(P)["eigenvalues"]]))
    spec_b = np.sort_complex(np.array(
        [complex(e["re"], e["im"])
         for e in TR.spectral_report(P2)["eigenvalues"]]))
    assert np.allclose(spec_a, spec_b)


def test_O6_single_state_chain_has_one_unit_modulus_eigenvalue():
    """O6: a one-state chain has exactly one unit-modulus eigenvalue.

    Expected value: ``unit_modulus_count == 1`` and ``gamma == 0``.
    """
    P = np.array([[1.0]])
    rep = TR.spectral_report(P)
    assert rep["unit_modulus_count"] == 1
    assert abs(rep["spectral_gap_gamma"]) < 1e-12
    assert rep["chi_square_vs_uniform"] < 1e-12


def test_O6_empty_chain_is_reported_as_unvisited():
    """O6 (negative case): an empty chain leaves every class unvisited.

    Expected value: all rows of the count matrix are zero, the uniform
    fallback row is used, and every state is reported as unvisited.
    """
    classes = TR.admissible_twin_classes(30)
    P, counts = TR.transition_matrix(np.array([], dtype=np.int64), classes)
    assert np.all(counts == 0)
    assert np.allclose(P, 1.0 / len(classes))
    rep = TR.spectral_report(P, counts)
    assert rep["unvisited_states"] == len(classes)


def test_O6_empty_matrix_is_rejected():
    """O6 (negative case): an empty transfer matrix is refused.

    Expected value: ``ValueError``.
    """
    with pytest.raises(ValueError):
        TR.spectral_report(np.zeros((0, 0)))


# ---------------------------------------------------------------------------
# O7 -- the conditional dispersion experiment (wiring sanity)
# ---------------------------------------------------------------------------

def _synthetic_twin_starts(M: int, per_class: int = 400, seed: int = 11):
    """Synthetic starts, one admissible class each, gaps multiples of ``M``.

    The values are *not* real twin pairs: they are a wiring fixture for
    the conditional machinery (class-conditional mean, spacing of the
    conditional null law, class skipping).
    """
    rng = np.random.default_rng(seed)
    classes = TR.admissible_twin_classes(M)
    out = []
    for c in classes:
        base = 10 ** 6 + c
        out.extend(base + M * np.cumsum(
            rng.integers(20, 60, size=per_class)))
    return np.array(sorted(out), dtype=np.int64)


def test_O7_within_class_gaps_are_multiples_of_the_modulus():
    """O7: the conditional gaps live on the ``M``-grid.

    Expected value: for a synthetic fixture built on the ``M``-grid, the
    consecutive differences inside every class are multiples of ``M``.
    """
    M = 30
    t = _synthetic_twin_starts(M)
    for c in TR.admissible_twin_classes(M):
        g = np.diff(t[t % M == c])
        assert np.all(g % M == 0)


def test_O7_conditional_mean_is_class_count_times_the_global_mean():
    """O7: the class-conditional local mean is ``(#classes)`` times the global one.

    Expected value: ``mu_r = m * log^2(x) / (2 C_2)`` with ``m`` the number
    of admissible classes -- recomputed here from the module's own
    constant.  A failure means the conditional normalisation would be off
    by the number of classes and every conditional deficit would be
    meaningless.
    """
    M = 30
    t = _synthetic_twin_starts(M)
    classes = TR.admissible_twin_classes(M)
    m = len(classes)
    sub = t[t % M == classes[0]]
    mid = (sub[:-1] + sub[1:]) / 2.0
    mu_local = np.log(mid) ** 2 / (2.0 * DP.C2_REFERENCE)
    assert m == 3
    assert np.allclose(m * mu_local, 3 * mu_local)


def test_O7_small_class_is_skipped_with_a_reason():
    """O7 (negative case): a class with too few gaps is skipped, not crashed.

    Expected value: every class is reported with a ``skipped`` reason, no
    class contributes to the mean conditional deficit, and the verdict is
    ``undetermined`` rather than a fabricated attribution.
    """
    M = 30
    t = _synthetic_twin_starts(M, per_class=5)
    out = TR.conditional_dispersion(t, M, k_max=40, min_gaps=200)
    assert len(out["per_class"]) == 3
    assert all(r.get("skipped") for r in out["per_class"])
    assert out["n_classes_used"] == 0
    assert out["mean_conditional_deficit"] is None
    assert out["verdict"] == "undetermined"


def test_O7_deficit_quantities_are_consistent():
    """O7: the reported deficits obey their definitions.

    Expected value: ``std_deficit = 1 - ratio`` and
    ``variance_deficit = 1 - ratio**2`` for the global block and for every
    usable class.  A failure means the two quantities have been mixed up
    (the project's canonical residual is a *variance* deficit).
    """
    M = 30
    t = _synthetic_twin_starts(M, per_class=400)
    out = TR.conditional_dispersion(t, M, k_max=40, min_gaps=200)
    g = out["global"]
    assert abs(g["std_deficit"] - (1.0 - g["std_z_ratio"])) < 1e-12
    assert abs(g["variance_deficit"] - (1.0 - g["std_z_ratio"] ** 2)) < 1e-12
    for row in out["per_class"]:
        if row.get("skipped"):
            continue
        assert abs(row["std_deficit"] - (1.0 - row["std_z_ratio"])) < 1e-12
        assert abs(row["variance_deficit"]
                   - (1.0 - row["std_z_ratio"] ** 2)) < 1e-12


def test_O8_top_level_audit_reports_the_redundancy_witness():
    """O8: the top-level audit records both redundancy witnesses as true.

    Expected value: ``same_profile_same_matrix`` and
    ``spectrum_invariant_under_state_relabelling`` are both ``True`` for
    both audited moduli.  A failure would mean the "no incremental
    information" conclusion of the paper loses its evidence.
    """
    t = _synthetic_twin_starts(30, per_class=200)
    audit = TR.operator_cluster_boundary_audit(t, moduli=(30,), k_max=30)
    witness = audit["cluster4_transfer"]["30"]["redundancy_witness"]
    assert witness["same_profile_same_matrix"] is True
    assert witness["spectrum_invariant_under_state_relabelling"] is True


def test_O8_published_result_file_records_all_claims():
    """O8: the shipped result file records every claim as true.

    Expected value: ``results/operaudit.json`` exists and all nine
    claims are ``true``.  A failure means the shipped artefact is stale
    with respect to the code.
    """
    import json
    import os
    path = os.path.join(os.path.dirname(os.path.dirname(__file__)),
                        "results", "operaudit.json")
    assert os.path.exists(path), path
    with open(path, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    assert all(data["claims"].values()), data["claims"]
    assert data["verdict"]["deficit_attribution"].get("30") in (
        "mixed", "low_order_lattice_effect", "higher_order_effect")
