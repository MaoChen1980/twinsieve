"""Interface 1 -- the Buchstab side of the disjoint bilinear box (Y1).

What this module delivers
-------------------------
The disjoint bilinear box theorem of the X line (see
:mod:`twinsieve.operators`) says: for a box ``B = [M1,M2] x [N1,N2]``
with

    M1 >= 2,   M2 < N1,   M2 < p1(z)^2,   N2 < p1(z)^(t+1)

every z-rough ``u`` with **at least two representations** ``u = m*n`` inside
``B`` satisfies ``3 <= Omega(u) <= t+1``; for ``t = 2`` this pins
``Omega(u) = 3`` exactly.  The point of this module is to turn that
statement into the currency of the classical sieve: how much of the
``Omega = 3`` layer (the "three-prime products" that a *multiplicative*
sieve weight cannot separate from the primes) can a **family** of such
disjoint boxes actually capture, and what does that do to the parity
contamination of the twin-sieved set?

Definitions used here (all finite and exact -- no asymptotics are
assumed anywhere in the code path)

    z-rough          : no prime ``q <= z`` divides ``n``
    twin-sifted set  : ``T(x, z, g) = {n <= x : n and n+g are z-rough}``
    Omega layer      : ``L_j = {n in T : Omega(n) = j}``
    box coverage    : ``nu_B(n) = #{(m,n') in B : m*n' = n}``
    odd contamination: ``C(T) = #{n in T : Omega(n) odd and Omega(n+g) odd}``

The **conditional** step (explicitly flagged in every report)
---------------------------------------------------------------
The classical twin-prime upper bound is *not* re-derived here.  What is
computed is the exact quantity that a Buchstab-type iteration would
have to remove: the part of the parity contamination carried by the
``Omega = 3`` layer.  If (and only if) one assumes that the sieve error
term of the upper bound is proportional to the ``Omega = 3``
contamination, then removing a fraction ``alpha`` of that layer multiplies
the error constant by ``(1 - alpha)``.  **That proportionality is an
assumption of this module, not a theorem**, and every number produced
here is labelled accordingly (``constant_impact_is_conditional``).

What is *not* claimed
---------------------
* No new sieve principle; this is a bookkeeping interface.
* No statement about the twin-prime conjecture, and no value of any
  classical upper-bound constant is claimed to have been improved.
* The coverage numbers are finite-range observations for the ``(x, z, g)``
  grid that is actually run.
"""

from __future__ import annotations

__all__ = [
    "smallest_prime_factors",
    "omega_table",
    "z_rough_mask",
    "z_rough_omega3_layer",
    "twin_sifted_set",
    "parity_signed_sum",
    "box_representation_index",
    "family_coverage",
    "coverage_integral_bound",
    "buchstab_deduction",
]


# ---------------------------------------------------------------------------
# elementary tables (self-contained: no dependency on the rest of the project)
# ---------------------------------------------------------------------------

def smallest_prime_factors(limit: int) -> list[int]:
    """``spf[i]`` = smallest prime factor of ``i`` (``spf[1] = 1``).

    Independent implementation (plain sieve), so that the numbers in this
    module can be cross-checked against the project library elsewhere.
    """
    limit = int(limit)
    spf = list(range(limit + 1))
    if limit >= 1:
        spf[1] = 1
    for i in range(2, int(limit ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


def omega_table(limit: int, spf=None) -> list[int]:
    """``omega[i] = Omega(i)`` (prime factors with multiplicity)."""
    limit = int(limit)
    if spf is None:
        spf = smallest_prime_factors(limit)
    omega = [0] * (limit + 1)
    for i in range(2, limit + 1):
        omega[i] = omega[i // spf[i]] + 1
    return omega


def z_rough_mask(limit: int, z: int, spf=None) -> list[bool]:
    """``True`` for the z-rough integers ``<= limit`` (``spf > z``)."""
    limit, z = int(limit), int(z)
    if spf is None:
        spf = smallest_prime_factors(limit)
    return [i >= 2 and spf[i] > z for i in range(limit + 1)]


# ---------------------------------------------------------------------------
# layers
# ---------------------------------------------------------------------------

def z_rough_omega3_layer(x: int, z: int, omega=None, rough=None) -> list[int]:
    """The z-rough integers ``<= x`` with ``Omega = 3`` exactly."""
    x, z = int(x), int(z)
    if omega is None:
        omega = omega_table(x)
    if rough is None:
        rough = z_rough_mask(x, z)
    return [n for n in range(2, x + 1) if rough[n] and omega[n] == 3]


def twin_sifted_set(x: int, z: int, gap: int, omega=None, rough=None) -> list[int]:
    """``T(x, z, g) = {n <= x : n and n+g are z-rough}``."""
    x, z, gap = int(x), int(z), int(gap)
    if rough is None:
        rough = z_rough_mask(x + gap, z)
    return [n for n in range(2, x + 1) if rough[n] and rough[n + gap]]


def parity_signed_sum(values, omega) -> int:
    """``S = sum (-1)^Omega(n)`` over the given values (the parity sum)."""
    total = 0
    for n in values:
        total += -1 if omega[int(n)] % 2 else 1
    return int(total)


# ---------------------------------------------------------------------------
# box coverage
# ---------------------------------------------------------------------------

def box_representation_index(values, box, spf=None) -> dict:
    """``u -> [(m, n), ...]`` for the representations ``u = m*n`` in ``box``.

    The box is ``(M1, M2, N1, N2)``.  Only the *first* factor range is
    scanned; the second factor is then determined by the product.
    """
    M1, M2, N1, N2 = (int(v) for v in box)
    values = list(values)
    if not values:
        return {}
    limit = max(values)
    if spf is None:
        spf = smallest_prime_factors(limit)
    wanted = set(values)
    out: dict[int, list[tuple[int, int]]] = {}
    for m in range(M1, M2 + 1):
        if m < 2:
            continue
        for n in range(N1, N2 + 1):
            u = m * n
            if u > limit or u not in wanted:
                continue
            out.setdefault(u, []).append((m, n))
    return out


def family_coverage(values, boxes) -> dict:
    """Union coverage of ``values`` by a family of disjoint boxes.

    Returns the covered set, the coverage fraction, the *pair* count
    (which over-counts a value covered by several boxes) and the overlap
    factor ``pair_count / n_covered`` -- the price paid by the naive
    "one count per representation" bookkeeping that a Buchstab-type
    iteration would do.
    """
    values = list(values)
    covered: set[int] = set()
    per_box: dict[int, int] = {}
    pair_count = 0
    for idx, box in enumerate(boxes):
        idx_map = box_representation_index(values, box)
        per_box[idx] = len(idx_map)
        pair_count += sum(len(v) for v in idx_map.values())
        covered.update(idx_map)
    n = len(values)
    return {
        "n_values": n,
        "n_covered": len(covered),
        "coverage_fraction": (len(covered) / n) if n else None,
        "pair_count": pair_count,
        "overlap_factor": (pair_count / len(covered)) if covered else None,
        "per_box_covered": per_box,
        "covered": sorted(covered),
    }


def coverage_integral_bound(x: int, z: int, boxes, omega=None, rough=None) -> dict:
    """The *integral* (pair-count) upper bound of the coverage.

    For one box ``B`` and one value ``u`` with ``Omega(u) = 3``, every
    representation has a **prime** first factor ``m`` (because
    ``M2 < p1(z)^2``), hence ``Omega(u/m) = 2``.  Therefore

        #{u in L3 with nu_B(u) >= 1}
            <= sum_{m prime in [M1,M2]} #{n : N1 <= n <= min(N2, x/m),
                                          n z-rough, Omega(n) = 2}

    which is the discrete version of the integral

        int_{M1}^{M2} d(pi(t)) * S(N1, min(N2, x/t)),

    with ``S(a, b)`` the count of z-rough semiprimes in ``[a, b]``.
    The bound over-counts values covered by several representations, so
    it is an upper bound for the union coverage.
    """
    x, z = int(x), int(z)
    if omega is None:
        omega = omega_table(x)
    if rough is None:
        rough = z_rough_mask(x, z)
    semiprime = {n: omega[n] for n in range(2, x + 1) if rough[n] and omega[n] == 2}
    per_box = {}
    total_pairs = 0
    for idx, (M1, M2, N1, N2) in enumerate(boxes):
        M1, M2, N1, N2 = int(M1), int(M2), int(N1), int(N2)
        pairs = 0
        for m in range(M1, M2 + 1):
            if m < 2:
                continue
            hi = min(N2, x // m)
            if hi < N1:
                continue
            pairs += sum(1 for n in range(N1, hi + 1) if n in semiprime)
        per_box[idx] = pairs
        total_pairs += pairs
    return {
        "x": x,
        "z": z,
        "n_zrough_semiprimes": len(semiprime),
        "pair_bound_per_box": per_box,
        "pair_bound_total": total_pairs,
    }


# ---------------------------------------------------------------------------
# the Buchstab-side bookkeeping
# ---------------------------------------------------------------------------

def buchstab_deduction(x: int, z: int, gap: int, boxes) -> dict:
    """The exact bookkeeping of what a family of boxes removes.

    Reported quantities (all exact for the given finite grid):

    ``n_twin_sifted``          size of ``T(x, z, g)``
    ``n_omega3``               size of the ``Omega = 3`` layer of ``T``
    ``n_covered``              how many of them a box representation hits
    ``alpha``                  ``n_covered / n_omega3``
    ``odd_contamination_before``/``_after``  the odd-odd contamination
    ``constant_impact_factor`` ``1 - alpha`` **under the stated
                                proportionality assumption**
    """
    x, z, gap = int(x), int(z), int(gap)
    omega = omega_table(x + gap)
    rough = z_rough_mask(x + gap, z)
    T = twin_sifted_set(x, z, gap, omega=omega, rough=rough)

    om = {n: omega[n] for n in T}
    om_shift = {n: omega[n + gap] for n in T}

    layer3 = [n for n in T if om[n] == 3]
    layer3_both = [n for n in T if om[n] == 3 and om_shift[n] == 3]

    odd_before = sum(1 for n in T if om[n] % 2 == 1 and om_shift[n] % 2 == 1)

    covered = set()
    for box in boxes:
        covered.update(box_representation_index(T, box).keys())

    covered3 = covered & set(layer3)
    covered3_both = covered & set(layer3_both)
    odd_removed = sum(1 for n in covered
                      if om[n] % 2 == 1 and om_shift[n] % 2 == 1)
    odd_after = odd_before - odd_removed

    n3 = len(layer3)
    alpha = (len(covered3) / n3) if n3 else None

    return {
        "x": x,
        "z": z,
        "gap": gap,
        "n_twin_sifted": len(T),
        "n_omega3": n3,
        "n_omega3_both_sides": len(layer3_both),
        "n_covered": len(covered),
        "n_covered_omega3": len(covered3),
        "n_covered_omega3_both_sides": len(covered3_both),
        "alpha_omega3_coverage": alpha,
        "odd_contamination_before": odd_before,
        "odd_contamination_after": odd_after,
        "odd_contamination_removed": odd_removed,
        "parity_sum_before": parity_signed_sum(T, omega),
        "constant_impact_factor": (1.0 - alpha) if alpha is not None else None,
        "constant_impact_is_conditional": True,
        "conditionality_note": (
            "The factor (1 - alpha) multiplies the error constant ONLY "
            "under the assumption that the sieve error term is proportional "
            "to the Omega = 3 contamination of the twin-sifted set. "
            "That proportionality is assumed, not proved here."
        ),
        "sample_covered_omega3": sorted(covered3)[:10],
    }
