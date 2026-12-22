"""Lattice structure of twin pairs, and a lattice-aware null model.

Why this module exists
----------------------
Every twin pair ``(p, p+2)`` with ``p > 3`` satisfies ``p == 5 (mod 6)``:
neither ``p``, ``p+2`` nor ``p-1`` may be divisible by 2 or 3.  Hence the
*spacing between consecutive twin pairs* is always a multiple of 6 -- with
exactly one exception, the transition ``(3,5) -> (5,7)`` whose spacing is 2.

That is a hard arithmetic fact, not a statistical regularity, and it has a
direct consequence for the statistics: the standardisation

    z_i = gap_i / mu(x_i),     mu(x) = log(x)^2 / (2 C_2)

divides a **lattice-valued** variable (gaps live on ``6 * Z``) by a
continuous local mean.  The continuous ``Exp(1)`` null used by
:mod:`twinsieve.analysis` is therefore not obviously the correct
yardstick: on a lattice of spacing ``s`` the analogue of an exponential
gap law is a **geometric** gap law (the number of lattice steps between
consecutive events of a homogeneous Poisson process).

This module supplies both halves:

* the arithmetic census (:func:`twin_pair_residues`,
  :func:`gap_residues`, :func:`quadruplet_starts`);
* the lattice-aware null (:func:`lattice_gap_null`,
  :func:`lattice_moment_null`) used to re-calibrate the dispersion test.

All statements produced here are *measurements*; whether the real twin
gaps are consistent with the lattice-aware null is decided by the
caller (see ``run_lattice.py`` and ``docs/REPORT.md``).
"""

from __future__ import annotations

import numpy as np

__all__ = [
    "SPACING",
    "twin_pair_residues",
    "gap_residues",
    "quadruplet_starts",
    "quadruplet_residues",
    "lattice_gap_null",
    "lattice_moment_null",
]

#: Lattice spacing of twin pairs (all twin pairs above 3 are 5 mod 6).
SPACING = 6


def twin_pair_residues(twin_starts) -> dict:
    """Residue census of the smaller member of every twin pair.

    Returns a dict with the histogram of ``p % 6`` and the list of
    exceptions (pairs whose smaller member is not ``5 mod 6``).  The only
    expected exception is ``p = 3`` (the pair ``(3, 5)``).
    """
    p = np.asarray(twin_starts, dtype=np.int64)
    if p.size == 0:
        return {"n": 0, "residues": {}, "exceptions": [], "exception_count": 0}
    res = p % SPACING
    vals, counts = np.unique(res, return_counts=True)
    exceptions = p[res != SPACING - 1]
    return {
        "n": int(p.size),
        "residues": {int(v): int(c) for v, c in zip(vals, counts)},
        "exceptions": [int(v) for v in exceptions],
        "exception_count": int(exceptions.size),
    }


def gap_residues(twin_starts) -> dict:
    """Residue census of the spacings between consecutive twin pairs.

    Returns the histogram of ``gap % 6`` plus the exceptions (spacings
    that are not multiples of 6), each with the pair of twin starts that
    produced it.
    """
    t = np.asarray(twin_starts, dtype=np.int64)
    if t.size < 2:
        return {"n": 0, "residues": {}, "exceptions": [], "exception_count": 0}
    g = np.diff(t)
    res = g % SPACING
    vals, counts = np.unique(res, return_counts=True)
    bad = np.flatnonzero(res != 0)
    exceptions = [
        {"index": int(i), "from": int(t[i]), "to": int(t[i + 1]),
         "gap": int(g[i])}
        for i in bad
    ]
    return {
        "n": int(g.size),
        "residues": {int(v): int(c) for v, c in zip(vals, counts)},
        "exceptions": exceptions,
        "exception_count": int(bad.size),
        "min_gap": int(g.min()),
        "max_gap": int(g.max()),
    }


def quadruplet_starts(twin_starts, max_n: int | None = None) -> np.ndarray:
    """Starts ``p`` of prime quadruplets ``(p, p+2, p+6, p+8)``.

    A spacing of exactly 6 between two consecutive twin pairs is
    equivalent to the quadruplet pattern ``p, p+2, p+6, p+8``.  When
    ``max_n`` is given, only quadruplets whose *largest* member
    ``p + 8`` satisfies ``p + 8 <= max_n`` are returned -- the same
    convention the sieve uses for twin pairs (``p + 2 <= max_n``).
    """
    t = np.asarray(twin_starts, dtype=np.int64)
    if t.size < 2:
        return np.zeros(0, dtype=np.int64)
    g = np.diff(t)
    starts = t[:-1][g == SPACING]
    if max_n is not None:
        starts = starts[starts + SPACING + 2 <= max_n]
    return starts


def quadruplet_residues(starts) -> dict:
    """Residue census of quadruplet starts modulo 30.

    For ``p > 5`` the pattern ``p, p+2, p+6, p+8`` forces
    ``p == 11 (mod 30)``; the pair ``p = 5`` is the only exception.
    (OEIS A007530 states the same thing in its ``%C`` comment.)
    """
    s = np.asarray(starts, dtype=np.int64)
    if s.size == 0:
        return {"n": 0, "residues": {}, "exceptions": [], "exception_count": 0}
    res = s % 30
    vals, counts = np.unique(res, return_counts=True)
    exceptions = s[res != 11]
    return {
        "n": int(s.size),
        "residues": {int(v): int(c) for v, c in zip(vals, counts)},
        "exceptions": [int(v) for v in exceptions],
        "exception_count": int(exceptions.size),
    }


def lattice_gap_null(mu, rng: np.random.Generator, spacing: int = SPACING) -> np.ndarray:
    """Lattice-aware null: geometric gaps with the requested local means.

    ``mu`` is the array of local mean gaps (same length as the observed
    gap array).  For each observation the number of lattice steps between
    two consecutive events of a homogeneous Poisson process of rate
    ``1/mu`` on the lattice is geometric with mean ``m = mu / spacing``;
    the corresponding gap is ``spacing * Geometric(p = 1/m)``.

    Observations with ``mu < spacing`` (i.e. below ``x ~ 17``) would need
    a rate above one event per lattice step; they are clamped to
    ``m = 1`` (one step).  The number of clamped observations is tiny
    (a handful of the very first gaps) and is reported by
    :func:`lattice_moment_null`.
    """
    mu = np.asarray(mu, dtype=np.float64)
    if mu.size == 0:
        return np.zeros(0, dtype=np.float64)
    m = mu / float(spacing)
    clamped = m < 1.0
    m = np.where(clamped, 1.0, m)
    p = 1.0 / m
    draws = rng.geometric(p)
    return draws.astype(np.float64) * float(spacing)


def lattice_moment_null(mu, n_boot: int, rng: np.random.Generator,
                         spacing: int = SPACING) -> dict:
    """Null distribution of (variance, skewness) under the lattice null.

    The lattice null keeps the *observed* local means ``mu`` and replaces
    only the gap draws, so the null carries the same "gap size grows like
    log^2 x" structure as the data.  Standardisation uses the same ``mu``.

    Returns a dict with the simulated variance and skewness arrays plus
    the number of clamped observations.
    """
    mu = np.asarray(mu, dtype=np.float64)
    n = int(mu.size)
    vars_ = np.empty(n_boot, dtype=np.float64)
    skews = np.empty(n_boot, dtype=np.float64)
    chunk = max(1, min(20, n_boot))
    done = 0
    while done < n_boot:
        m = min(chunk, n_boot - done)
        block = lattice_gap_null(mu, rng, spacing=spacing)
        mu_b = mu
        z = block / mu_b
        muz = z.mean()
        sdz = z.std(ddof=1)
        vars_[done:done + m] = sdz ** 2
        skews[done:done + m] = ((z - muz) ** 3).mean() / sdz ** 3
        done += m
    clamped = int(np.sum(mu / float(spacing) < 1.0))
    return {
        "vars": vars_,
        "skews": skews,
        "n": n,
        "n_boot": int(n_boot),
        "clamped_observations": clamped,
    }
