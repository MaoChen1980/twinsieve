"""Admissible-residue uniformity for twin pairs (production line I).

First-principles question this module answers
---------------------------------------------
A twin pair ``(n, n+gap)`` can only start in a residue class ``r (mod q)``
that is **admissible** for the pair, i.e. ``gcd(r*(r+gap), q) == 1``.  All
admissible classes are *arithmetically equivalent*: for every prime ``p | q``
the local factor of the Hardy--Littlewood singular series is ``(1 - 2/p)``
regardless of which admissible class ``r`` is chosen.  Hence the HL density
predicts **equal counts in every admissible class**.

That is the prediction to be tested.  This module measures the per-class
counts exactly (integer arithmetic, no sampling) and reports dispersion
statistics against the Poisson null implied by the uniform prediction.

Two extra structures are exposed because they carry more power than the raw
chi-square:

* **Symmetry orbits.**  The offset ``(n, n+gap)`` is invariant under
  ``n -> -n-gap``, i.e. under ``r -> -r-gap (mod q)``.  Admissible classes are
  permuted by this involution, so admissible classes fall into 2-cycles and
  fixed points ("self-partner" classes).  For ``gap = 2`` and even ``q`` the
  fixed-point equation ``2r = -2 (mod q)`` has exactly the two candidates
  ``r = q/2 - 1`` and ``r = q - 1``; only those that are themselves
  admissible survive, so the number of self-partner classes is 1 when
  ``q = 2 (mod 4)`` and 2 when ``q = 0 (mod 4)`` (both candidates admissible).
* **Prime control.**  The same statistic computed for single primes over the
  coprime residue classes mod ``q`` calibrates how large the dispersion of a
  genuinely uniform set looks like at this sample size.  Comparing the twin
  statistic with the prime control is the project's usual negative-control
  pattern.

Counting conventions
--------------------
``x`` bounds the **start** of the pair: a twin pair is counted iff
``n <= x`` and both ``n`` and ``n+gap`` are prime.  With ``x = 10**7`` this
gives 58,980 pairs including the exceptional ``(3, 5)`` -- the OEIS A007508
decade value.  Pairs that are *not* admissible for a given ``q`` (e.g. the
exceptional ``(3, 5)`` and ``(5, 7)`` for every ``q`` divisible by 5) are
excluded from that modulus's class counts and reported separately.

Nothing here proves or disproves the twin prime conjecture; it is a
falsifiable measurement of a *predicted* equality of class counts.
"""

from __future__ import annotations

import math
from typing import Dict, Iterable, List, Sequence, Tuple

import numpy as np

from .hlcount import primality_sieve

__all__ = [
    "prime_factors",
    "prime_power_factors",
    "admissible_start_classes",
    "admissible_class_count_closed_form",
    "coprime_classes",
    "twin_pair_starts",
    "counts_by_class",
    "dispersion",
    "symmetry_orbits",
    "self_partner_classes",
    "prime_class_counts",
    "non_admissible_starts",
    "orbit_asymmetry",
    "uniform_report",
]


# --------------------------------------------------------------------------
# number theory helpers
# --------------------------------------------------------------------------
def prime_factors(n: int) -> List[int]:
    """Distinct prime factors of ``n`` in increasing order (trial division).

    Used as an *independent* path: the admissible-class set is otherwise
    enumerated by brute force ``math.gcd``, so the two can be cross-checked.
    """
    if n < 1:
        raise ValueError("n must be >= 1 (got %r)" % (n,))
    out: List[int] = []
    m = n
    p = 2
    while p * p <= m:
        if m % p == 0:
            out.append(p)
            while m % p == 0:
                m //= p
        p += 1 if p == 2 else 2
    if m > 1:
        out.append(m)
    return out


def prime_power_factors(n: int) -> List[Tuple[int, int]]:
    """Prime factorisation of ``n`` as a list of ``(p, exponent)`` pairs.

    Independent of :func:`prime_factors` in the same way the gcd enumeration
    is independent of the closed form: one path factors, the other checks.
    """
    if n < 1:
        raise ValueError("n must be >= 1 (got %r)" % (n,))
    out: List[Tuple[int, int]] = []
    m = n
    p = 2
    while p * p <= m:
        if m % p == 0:
            a = 0
            while m % p == 0:
                m //= p
                a += 1
            out.append((p, a))
        p += 1 if p == 2 else 2
    if m > 1:
        out.append((m, 1))
    return out


def admissible_start_classes(q: int, gap: int = 2) -> List[int]:
    """Residues ``r in [0, q)`` with ``gcd(r*(r+gap), q) == 1``.

    Computed by brute force with :func:`math.gcd` -- deliberately *not* by a
    factorisation formula, so the result is an independent reference for the
    closed-form class count used in the report.
    """
    if q < 1:
        raise ValueError("q must be >= 1 (got %r)" % (q,))
    return [r for r in range(q) if math.gcd(r * (r + gap), q) == 1]


def admissible_class_count_closed_form(q: int, gap: int = 2) -> int:
    """Closed-form count of admissible start classes for ``gap = 2``.

    For each odd prime power ``p**a | q`` the forbidden residues of ``r`` are
    those with ``r = 0 (mod p)`` or ``r = -2 (mod p)``; those are two disjoint
    sets of ``p**(a-1)`` residues each, so the odd part contributes
    ``p**(a-1) * (p - 2)``.  The 2-part contributes ``2**(a-1)`` with
    ``a = v2(q)``: ``r`` must be odd (``r + 2`` is then odd too, so
    ``r*(r+2)`` is automatically coprime to every power of 2), and there are
    ``2**(a-1)`` odd residues modulo ``2**a``.

    Only valid for ``gap = 2`` (for other gaps the two forbidden residues
    may coincide).
    """
    if gap != 2:
        raise ValueError("closed form is only valid for gap = 2 (got %r)" % (gap,))
    total = 1
    for p, a in prime_power_factors(q):
        if p == 2:
            total *= (1 << (a - 1)) if a >= 1 else 1
        else:
            total *= (p ** (a - 1)) * (p - 2)
    return total


def coprime_classes(q: int) -> List[int]:
    """Residues ``r in [0, q)`` with ``gcd(r, q) == 1`` (single-prime control)."""
    if q < 1:
        raise ValueError("q must be >= 1 (got %r)" % (q,))
    return [r for r in range(q) if math.gcd(r, q) == 1]


# --------------------------------------------------------------------------
# twin pair starts
# --------------------------------------------------------------------------
def twin_pair_starts(x: int, gap: int = 2,
                      is_prime: np.ndarray | None = None) -> np.ndarray:
    """Sorted starts ``n`` with ``n <= x`` and both ``n``, ``n+gap`` prime.

    The exceptional pair ``(3, 5)`` (gap = 2) *is* included here; it starts in
    a non-admissible class for every ``q`` divisible by 3 or 5 and is excluded
    per modulus by :func:`non_admissible_starts`.
    """
    if x < 1:
        return np.zeros(0, dtype=np.int64)
    if is_prime is None:
        is_prime = primality_sieve(x + gap)
    if is_prime.size < x + gap + 1:
        raise ValueError("is_prime array too short for x + gap")
    left = is_prime[: x + 1]
    right = is_prime[gap : x + gap + 1]
    return np.nonzero(left & right)[0].astype(np.int64)


def non_admissible_starts(starts: np.ndarray, q: int, gap: int = 2) -> np.ndarray:
    """Subset of ``starts`` that is *not* admissible modulo ``q``.

    A start ``n`` is admissible mod ``q`` iff ``gcd(n*(n+gap), q) == 1``; it is
    non-admissible iff some prime ``p | q`` divides ``n`` or ``n+gap``.
    """
    s = np.asarray(starts, dtype=np.int64)
    if s.size == 0:
        return s
    mask = np.zeros(s.size, dtype=bool)
    for p in prime_factors(q):
        mask |= (s % p == 0) | ((s + gap) % p == 0)
    return s[mask]


def counts_by_class(values: np.ndarray, q: int, classes: Sequence[int]) -> np.ndarray:
    """Count ``values`` per residue class, in the order given by ``classes``."""
    if q < 1:
        raise ValueError("q must be >= 1 (got %r)" % (q,))
    hist = np.bincount(np.asarray(values, dtype=np.int64) % q, minlength=q)
    return hist[np.asarray(classes, dtype=np.int64)]


# --------------------------------------------------------------------------
# dispersion statistics
# --------------------------------------------------------------------------
def dispersion(counts: np.ndarray) -> Dict[str, float]:
    """Chi-square dispersion of ``counts`` against the uniform null.

    Returns ``chi2``, ``df``, ``chi2_per_df``, ``expected`` per class,
    ``rel_dev`` per class (signed) and ``max_abs_rel_dev``.
    """
    c = np.asarray(counts, dtype=np.float64)
    n = int(c.size)
    if n < 2:
        raise ValueError("need at least 2 classes (got %d)" % n)
    total = float(c.sum())
    expected = total / n
    if expected <= 0:
        raise ValueError("empty counts")
    rel = (c - expected) / expected
    chi2 = float(((c - expected) ** 2 / expected).sum())
    return {
        "n_classes": n,
        "total": total,
        "expected_per_class": expected,
        "chi2": chi2,
        "df": n - 1,
        "chi2_per_df": chi2 / (n - 1),
        "rel_dev": rel.tolist(),
        "max_abs_rel_dev": float(np.abs(rel).max()),
    }


def poisson_band(n_classes: int, total: float) -> Dict[str, float]:
    """Poisson-null bands used as the pass/fail yardstick.

    * per class: ``|rel dev| <= 3 / sqrt(N_class)``
    * chi-square: ``chi2/df`` within ``1 +- 3*sqrt(2/df)``
    """
    df = max(n_classes - 1, 1)
    exp = total / n_classes if n_classes else 0.0
    rel_band = 3.0 / math.sqrt(exp) if exp > 0 else float("inf")
    chi_lo = 1.0 - 3.0 * math.sqrt(2.0 / df)
    chi_hi = 1.0 + 3.0 * math.sqrt(2.0 / df)
    return {
        "rel_dev_3sigma": rel_band,
        "chi2_per_df_lo": chi_lo,
        "chi2_per_df_hi": chi_hi,
    }


# --------------------------------------------------------------------------
# symmetry orbits
# --------------------------------------------------------------------------
def symmetry_orbits(q: int, gap: int = 2,
                     classes: Sequence[int] | None = None) -> List[List[int]]:
    """Orbits of the involution ``r -> -r-gap (mod q)`` on the admissible set.

    Each orbit is a list of one (fixed point) or two residues.
    """
    if classes is None:
        classes = admissible_start_classes(q, gap)
    orbits: List[List[int]] = []
    seen = set()
    for r in list(classes):
        if r in seen:
            continue
        s = (-r - gap) % q
        seen.add(r)
        if s == r:
            orbits.append([r])
        else:
            seen.add(s)
            orbits.append([r, s])
    return orbits


def self_partner_classes(q: int, gap: int = 2,
                         classes: Sequence[int] | None = None) -> List[int]:
    """Fixed points of the involution ``r -> -r-gap (mod q)`` among admissible
    classes.

    For even ``q`` and ``gap = 2`` the only candidates are ``q/2 - 1`` and
    ``q - 1``; for ``q = 2 (mod 4)`` exactly one of them (``q - 1``) is
    admissible, so there is exactly one self-partner class.
    """
    if classes is None:
        classes = admissible_start_classes(q, gap)
    out = []
    for orb in symmetry_orbits(q, gap, classes):
        if len(orb) == 1:
            out.append(orb[0])
    return out


def orbit_asymmetry(orbits: Sequence[Sequence[int]],
                    counts: Sequence[int],
                    classes: Sequence[int]) -> List[Dict[str, object]]:
    """Standardised asymmetry of each two-element orbit.

    Under the uniform null the two counts are independent Poisson with mean
    ``mu``, so ``z = (c1 - c2) / sqrt(2*mu)`` is standard normal.  A
    systematic preference between paired classes would show up as a
    consistent sign of ``z`` across moduli and cutoffs.
    """
    idx = {c: i for i, c in enumerate(classes)}
    rows: List[Dict[str, object]] = []
    for orb in orbits:
        if len(orb) != 2:
            continue
        c1 = int(counts[idx[orb[0]]])
        c2 = int(counts[idx[orb[1]]])
        mu = (c1 + c2) / 2.0
        z = (c1 - c2) / math.sqrt(2.0 * mu) if mu > 0 else 0.0
        rows.append({"classes": list(orb), "counts": [c1, c2], "z": z})
    return rows


# --------------------------------------------------------------------------
# prime control
# --------------------------------------------------------------------------
def prime_class_counts(x: int, q: int,
                       is_prime: np.ndarray | None = None) -> Tuple[List[int], np.ndarray]:
    """Counts of primes ``<= x`` per coprime residue class mod ``q``."""
    if is_prime is None:
        is_prime = primality_sieve(x)
    idx = np.nonzero(is_prime[: x + 1])[0].astype(np.int64)
    classes = coprime_classes(q)
    return classes, counts_by_class(idx, q, classes)


# --------------------------------------------------------------------------
# report
# --------------------------------------------------------------------------
def uniform_report(x: int, moduli: Iterable[int] = (30, 210, 2310),
                   gap: int = 2) -> Dict[str, object]:
    """Uniformity report for twin pairs at one cutoff ``x``.

    For every modulus ``q``:

    * ``admissible_classes`` / ``n_classes``
    * ``twin_counts`` per admissible class and its dispersion
    * ``orbits`` (symmetry orbits of the admissible set) and orbit z-scores
    * ``prime_control`` dispersion over the coprime classes
    * ``twin_total`` (admissible only) and ``non_admissible_pairs``
    """
    is_prime = primality_sieve(x + gap)
    starts = twin_pair_starts(x, gap=gap, is_prime=is_prime)

    rows: List[Dict[str, object]] = []
    for q in moduli:
        classes = admissible_start_classes(q, gap)
        counts = counts_by_class(starts, q, classes)
        disp = dispersion(counts)
        band = poisson_band(len(classes), float(counts.sum()))
        orbits = symmetry_orbits(q, gap, classes)
        orbit_rows = []
        for orb in orbits:
            oc = [int(counts[classes.index(r)]) for r in orb]
            orbit_rows.append({"classes": orb, "counts": oc, "total": int(sum(oc))})
        excluded = non_admissible_starts(starts, q, gap)
        pclasses, pcounts = prime_class_counts(x, q, is_prime=is_prime)
        pdisp = dispersion(pcounts)
        asym = orbit_asymmetry(orbits, counts, classes)
        zs = [float(a["z"]) for a in asym]
        rows.append({
            "q": int(q),
            "admissible_classes": classes,
            "n_classes": len(classes),
            "admissible_class_count_closed_form": admissible_class_count_closed_form(q, gap),
            "twin_counts": [int(c) for c in counts],
            "twin_total": int(counts.sum()),
            "twin_dispersion": disp,
            "poisson_band": band,
            "within_poisson_band": bool(
                disp["max_abs_rel_dev"] <= band["rel_dev_3sigma"]
                and band["chi2_per_df_lo"] <= disp["chi2_per_df"] <= band["chi2_per_df_hi"]
            ),
            "orbits": orbit_rows,
            "n_orbits": len(orbits),
            "self_partner_classes": [o["classes"][0] for o in orbit_rows if len(o["classes"]) == 1],
            "orbit_asymmetry": asym,
            "orbit_z_sum": float(sum(zs)),
            "orbit_z_max_abs": float(max((abs(z) for z in zs), default=0.0)),
            "non_admissible_pairs": int(excluded.size),
            "non_admissible_starts": [int(v) for v in excluded.tolist()],
            "prime_control_classes": pclasses,
            "prime_control_counts": [int(c) for c in pcounts],
            "prime_control_total": int(pcounts.sum()),
            "prime_control_dispersion": pdisp,
        })
    return {
        "x": int(x),
        "gap": int(gap),
        "twin_pairs_total": int(starts.size),
        "rows": rows,
    }
