"""M2.9 / M2.10: a cross-``k`` comparable *normalised* obstruction margin.

First principles
----------------
The M2 margin ``m_q = q - nu_q`` is an **absolute** count of the residue
classes left free at the prime ``q``.  It answers "how many classes are
still free" but not "how close to being blocked", because the two questions
are answered on different scales: ``m_q = 1`` at ``q = 3`` is a *near
block* (2 of 3 classes used), while ``m_q = 1`` at ``q = 11`` is a very
comfortable shape (1 of 11 classes used).  Absolute margins therefore
cannot be compared across primes, let alone across sizes ``k``.

The dimensionless quantity that *can* be compared is the **free-class
fraction**

    rho_q(H) = (q - nu_q(H)) / q = 1 - nu_q(H)/q   in (0, 1].

Two facts make ``rho`` more than a rescaling:

1. It is exactly the local factor of the singular series,
   ``prod_q (1 - nu_q/q) = prod_q rho_q``, so the normalised spectrum is the
   *shape-dependent* part of the density written in comparable units.

2. It has a **provable floor**.  For a shape of size ``k``:

   * if ``q <= k`` then ``nu_q <= k`` and admissibility (``nu_q < q``) gives
     ``nu_q <= q - 1``, hence ``rho_q >= 1/q``; the smallest such bound over
     all primes ``q <= k`` is ``1/P(k)`` with ``P(k)`` the largest prime
     ``<= k``;
   * if ``q > k`` then ``nu_q <= k``, hence ``rho_q >= (q - k)/q = 1 - k/q``,
     which is *increasing* in ``q``, so the smallest bound is attained at
     ``P+(k)``, the smallest prime ``> k``: ``1 - k/P+(k)``.

   Therefore, for every admissible shape,

       rho_min(H) = min_q rho_q(H)  >=  B(k)
       B(k) = min( 1/P(k),  1 - k/P+(k) )

   with the first branch dropped when no odd prime is ``<= k`` (``k = 2``).
   The bound is **tight**: for every ``k`` tested there is an admissible
   shape attaining ``rho_min = B(k)``.

   This is the cross-``k`` comparable coordinate the M2 line was missing:
   ``B(k)`` says how small the free-class fraction of *any* shape of size
   ``k`` can possibly get, and the residue of ``rho_min - B(k)`` measures
   how far a given shape is from the worst possible obstruction.

3. The *bottleneck prime* ``q* = argmin_q rho_q`` says **which** prime
   does the blocking.  This is strictly finer than the M2 "tight set"
   (which minimised the absolute margin): the tight set of M2 was almost
   always ``{3}`` because absolute margins are dominated by the smallest
   prime, whereas the bottleneck prime migrates as ``k`` grows.

What is *not* claimed
---------------------
Nothing here is a new sieve principle and nothing here proves or disproves
the twin-prime conjecture.  The module re-expresses the admissibility
criterion in a dimensionless coordinate, proves the floor ``B(k)`` by
elementary counting, and measures the resulting finite-range spectra.  All
enumerations are **finite-range observations**.
"""

from __future__ import annotations

from fractions import Fraction

from . import clusters, margin

__all__ = [
    "primes_upto",
    "rho_profile",
    "bottleneck",
    "floor_bound",
    "spectrum_normalised",
    "sweep_spans",
    "find_floor_witness",
]


# ---------------------------------------------------------------------------
# primes
# ---------------------------------------------------------------------------


def primes_upto(n: int) -> list[int]:
    """All primes ``<= n`` (trial division; small ranges only)."""
    n = int(n)
    return [q for q in range(2, n + 1) if margin._is_prime(q)]


# ---------------------------------------------------------------------------
# normalised margin of one shape
# ---------------------------------------------------------------------------


def rho_profile(offsets, primes) -> dict[int, Fraction]:
    """``rho_q = (q - nu_q)/q`` for every odd prime ``q`` in ``primes``.

    Exact rationals: the values are compared and minimised, so floating
    point must not decide whether two primes are tied.
    """
    prof: dict[int, Fraction] = {}
    for q in primes:
        q = int(q)
        if q < 3:
            continue
        m = q - clusters.nu_p(offsets, q)
        prof[q] = Fraction(m, q)
    return prof


def bottleneck(offsets, primes) -> dict:
    """The minimum free-class fraction and the primes attaining it.

    ``q = 2`` is excluded on purpose: all project offsets are even, hence
    ``nu_2 = 1`` and ``rho_2 = 1/2`` for *every* shape, which would make
    the bottleneck degenerate (and would be a constant, not a coordinate).
    """
    prof = rho_profile(offsets, primes)
    if not prof:
        return {"rho_min": None, "bottleneck_primes": [], "profile": prof}
    lo = min(prof.values())
    qs = sorted(q for q, v in prof.items() if v == lo)
    return {"rho_min": lo, "bottleneck_primes": qs, "profile": prof}


# ---------------------------------------------------------------------------
# the floor  B(k)
# ---------------------------------------------------------------------------


def floor_bound(k: int) -> dict:
    """The provable lower bound ``B(k)`` for ``rho_min`` at size ``k``.

    Branch 1 (``q <= k``):  ``rho_q >= 1/q``; the tightest such bound is at
    the largest prime ``P(k) <= k``.  Branch 2 (``q > k``):  ``rho_q >=
    1 - k/q``, increasing in ``q``, so the tightest is at the smallest prime
    ``P+(k) > k``.  ``B(k)`` is the smaller of the two branches.

    The branch-1 term is dropped when no odd prime is ``<= k`` (that is,
    for ``k = 2``), because then branch 1 has no prime to range over.
    """
    k = int(k)
    if k < 1:
        raise ValueError("k must be >= 1")
    p_le = None
    for q in range(k, 2, -1):
        if margin._is_prime(q):
            p_le = q
            break
    p_gt = None
    q = k + 1
    while not margin._is_prime(q):
        q += 1
    p_gt = q

    branches = []
    if p_le is not None and p_le >= 3:
        branches.append({"branch": "q<=k", "prime": p_le,
                         "value": Fraction(1, p_le),
                         "reason": "rho_q >= 1/q; tightest at largest prime <= k"})
    branches.append({"branch": "q>k", "prime": p_gt,
                     "value": Fraction(p_gt - k, p_gt),
                     "reason": "rho_q >= 1 - k/q, increasing in q; tightest at smallest prime > k"})
    best = min(branches, key=lambda b: b["value"])
    return {
        "k": k,
        "B": best["value"],
        "B_branch": best["branch"],
        "B_prime": best["prime"],
        "largest_prime_le_k": p_le,
        "smallest_prime_gt_k": p_gt,
        "branches": branches,
    }


# ---------------------------------------------------------------------------
# finite spectra
# ---------------------------------------------------------------------------


def _closure_q(k: int, span_max: int) -> int:
    """A prime bound beyond which no smaller ``rho`` can hide.

    For ``q > span`` the offsets are pairwise distinct mod ``q``, so
    ``nu_q = k`` and ``rho_q = 1 - k/q``, which grows with ``q``.  Hence it
    suffices to consider primes ``q <= Q`` with ``Q`` large enough that
    ``1 - k/(Q+1)`` cannot beat the minimum already found.  The caller
    checks that condition explicitly (see :func:`spectrum_normalised`).
    """
    return int(max(int(span_max) + 2, 3 * int(k) + 3))


def spectrum_normalised(k: int, span_max: int, primes=None) -> dict:
    """Normalised (dimensionless) obstruction spectrum at size ``k``.

    Reports the distribution of ``rho_min``, the bottleneck primes, the
    fraction of shapes attaining the floor ``B(k)``, and the scaled
    coordinate ``Lambda = rho_min * P(k)`` that is comparable across ``k``.
    """
    k = int(k)
    span_max = int(span_max)
    if primes is None:
        primes = primes_upto(_closure_q(k, span_max))
    primes = [int(q) for q in primes if int(q) >= 3]

    fb = floor_bound(k)
    bk = fb["B"]
    p_le = fb["largest_prime_le_k"]

    adm = margin.admissible_tuples(k, span_max)
    n_all = len(list(margin.enumerate_tuples(k, span_max)))

    rho_hist: dict[str, int] = {}
    bn_hist: dict[str, int] = {}
    at_floor = 0
    rho_vals = []
    lam_vals = []
    worst = None
    witness = None
    for offs in adm:
        bn = bottleneck(offs, primes)
        rho = bn["rho_min"]
        key = f"{rho.numerator}/{rho.denominator}"
        rho_hist[key] = rho_hist.get(key, 0) + 1
        for q in bn["bottleneck_primes"]:
            bk_key = str(q)
            bn_hist[bk_key] = bn_hist.get(bk_key, 0) + 1
        if rho == bk:
            at_floor += 1
            # Prefer the floor-attaining shape of *smallest diameter*: that
            # is the one the bounded-gap literature minimises, so it makes
            # the artefact directly comparable with the published optimal
            # sets.  Enumeration order is lexicographic on the offsets and
            # is unrelated to the diameter.
            cand = list(offs)
            if witness is None or (max(cand) - min(cand)) < (max(witness) - min(witness)):
                witness = cand
        rho_vals.append(float(rho))
        if p_le:
            lam_vals.append(float(rho) * p_le)
        if worst is None or rho < worst["rho_min"]:
            worst = {"offsets": list(offs), "rho_min": rho,
                     "bottleneck_primes": bn["bottleneck_primes"]}

    # Closure check.  For ``q > span_max`` the offsets are pairwise
    # distinct mod ``q``, so ``nu_q = k`` and ``rho_q = 1 - k/q``; that is
    # increasing in ``q``, hence the smallest such value is at the smallest
    # prime above ``span_max``.  If even that is not below the observed
    # minimum, no omitted prime can beat it.
    q_next = _next_prime(span_max)
    tail_bound = 1.0 - k / float(q_next)
    closure_ok = (tail_bound >= min(rho_vals)) if rho_vals else True

    n = len(adm)
    return {
        "k": k,
        "span_max": span_max,
        "n_shapes": n_all,
        "n_admissible": n,
        "admissible_fraction": (n / n_all) if n_all else None,
        "floor_B": bk,
        "floor_B_float": float(bk),
        "floor_B_branch": fb["B_branch"],
        "floor_B_prime": fb["B_prime"],
        "largest_prime_le_k": p_le,
        "rho_min_histogram": dict(sorted(rho_hist.items(),
                                         key=lambda kv: -int(kv[0].split("/")[0]))),
        "bottleneck_prime_histogram": dict(sorted(bn_hist.items(),
                                                  key=lambda kv: int(kv[0]))),
        "n_at_floor": at_floor,
        "fraction_at_floor": (at_floor / n) if n else None,
        "mean_rho_min": (sum(rho_vals) / len(rho_vals)) if rho_vals else None,
        "lambda_scale": (("rho_min * P(k)", p_le) if p_le else None),
        "mean_lambda": (sum(lam_vals) / len(lam_vals)) if lam_vals else None,
        "worst_shape": worst,
        "floor_witness": witness,
        "closure_ok": bool(closure_ok),
        "primes_used_max": (primes[-1] if primes else None),
        "next_prime_beyond": q_next,
    }


def _next_prime(p: int) -> int:
    q = int(p) + 1
    while not margin._is_prime(q):
        q += 1
    return q


def sweep_spans(ks, spans) -> list[dict]:
    """Span-dependence sweep: the same quantities at several span caps.

    A quantity that depends on the enumeration cap is an artefact of the
    search window, not a property of the shapes; this sweep is the check
    that separates the two.
    """
    out = []
    for span in spans:
        for k in ks:
            spec = spectrum_normalised(int(k), int(span))
            out.append({
                "span_max": int(span),
                "k": int(k),
                "n_shapes": spec["n_shapes"],
                "n_admissible": spec["n_admissible"],
                "admissible_fraction": spec["admissible_fraction"],
                "floor_B": spec["floor_B_float"],
                "rho_min_histogram": spec["rho_min_histogram"],
                "bottleneck_prime_histogram": spec["bottleneck_prime_histogram"],
                "n_at_floor": spec["n_at_floor"],
                "fraction_at_floor": spec["fraction_at_floor"],
                "mean_rho_min": spec["mean_rho_min"],
                "mean_lambda": spec["mean_lambda"],
                "closure_ok": spec["closure_ok"],
            })
    return out


def diameter_relation(k: int, span_max: int) -> dict:
    """How the normalised margin depends on the **diameter** of the shape.

    The diameter ``D = max(H) - min(H)`` is the quantity the bounded-gap
    literature minimises (``d(k)``: the smallest diameter of an admissible
    ``k``-tuple).  This function measures the joint distribution of
    ``(D, rho_min)`` over all admissible shapes of size ``k`` and reports

    * ``min_rho_by_diameter`` -- the smallest ``rho_min`` seen at each
      diameter.  If that map is non-increasing in ``D`` then "wider shape"
      implies "closer to a block", which is the cleanest possible link
      between the diameter literature and the margin spectrum;
    * ``diameter_of_floor`` -- the **smallest** diameter at which the floor
      ``B(k)`` is attained.  This is the diameter of the *tightest* shape
      that still reaches the theoretical worst case;
    * ``d_min`` -- the smallest diameter at which *any* admissible shape
      exists (the project's own ``d(k)``, i.e. the bounded-gap quantity).
    """
    k = int(k)
    span_max = int(span_max)
    fb = floor_bound(k)
    bk = fb["B"]
    primes = primes_upto(_closure_q(k, span_max))

    adm = margin.admissible_tuples(k, span_max)
    min_rho_by_d: dict[int, Fraction] = {}
    first_floor_d = None
    for offs in adm:
        rho = bottleneck(offs, primes)["rho_min"]
        d = max(offs) - min(offs)
        if d not in min_rho_by_d or rho < min_rho_by_d[d]:
            min_rho_by_d[d] = rho
        if rho == bk:
            # the *smallest* diameter attaining the floor, not the first
            # one encountered: enumeration order is lexicographic on the
            # offsets, which is unrelated to the diameter.
            first_floor_d = d if first_floor_d is None else min(first_floor_d, d)
    d_min = min(min_rho_by_d) if min_rho_by_d else None

    # monotonicity of the lower envelope in D
    diameters = sorted(min_rho_by_d)
    non_increasing = True
    for d1, d2 in zip(diameters, diameters[1:]):
        if min_rho_by_d[d2] > min_rho_by_d[d1]:
            non_increasing = False
            break

    return {
        "k": k,
        "span_max": span_max,
        "floor_B": bk,
        "floor_B_float": float(bk),
        "d_min": d_min,
        "diameter_of_floor": first_floor_d,
        "min_rho_by_diameter": {str(d): (min_rho_by_d[d].numerator,
                                         min_rho_by_d[d].denominator)
                                for d in diameters},
        "min_rho_by_diameter_float": {str(d): float(min_rho_by_d[d])
                                      for d in diameters},
        "envelope_non_increasing_in_D": non_increasing,
        "n_admissible": len(adm),
    }


def _admissible_within(k: int, half_cap: int, primes) -> list[int] | None:
    """Half-offsets of an admissible ``k``-tuple with all ``a_i <= half_cap``.

    Returns the half-offset list (so the offsets are ``2*a_i``) or ``None``.
    The search is a pruned depth-first enumeration; it returns *some*
    solution, not necessarily the narrowest one -- minimality is obtained
    by the caller through iterative deepening on ``half_cap``.
    """
    counts = [dict() for _ in primes]        # residue -> multiplicity, per prime
    chosen: list[int] = []

    def rec(start: int, depth: int):
        if depth == k:
            return list(chosen)
        remaining = k - depth
        # room check: we still need ``remaining`` distinct half-offsets
        last_start = half_cap - (remaining - 1)
        for a in range(start, last_start + 1):
            added = []
            ok = True
            for i, p in enumerate(primes):
                r = (2 * a) % p
                c = counts[i]
                new = c.get(r, 0) + 1
                c[r] = new
                added.append((i, r, new))
                if len(c) >= p:              # all classes covered -> prune
                    ok = False
                    break
            if ok:
                chosen.append(a)
                res = rec(a + 1, depth + 1)
                if res is not None:
                    return res
                chosen.pop()
            for i, r, new in reversed(added):
                c = counts[i]
                if new == 1:
                    del c[r]
                else:
                    c[r] = new - 1
        return None

    return rec(0, 0)


def min_diameter(k: int, max_half: int = 64) -> dict:
    """The project's own ``d(k)``: the minimum diameter of an admissible
    ``k``-tuple, found by **iterative deepening** over the half-span.

    Why the search is complete
    -------------------------
    Admissibility requires that no prime ``p <= k`` sees all residue
    classes.  For ``p = 2`` that forces all offsets to share one parity,
    so after a translation every admissible set may be taken to have
    **even** offsets.  Write the offsets as ``2*a_0 < 2*a_1 < ... <
    2*a_{k-1}`` with ``a_0 = 0``.  The diameter is then ``2*a_{k-1}``, so
    minimising the diameter is exactly minimising the largest half-offset.

    The search therefore deepens the half-span cap ``h`` from its smallest
    possible value upwards and stops at the first ``h`` for which an
    admissible set exists.  That first ``h`` *is* the minimum, so the
    result is a true minimum over all admissible sets -- not a lower bound
    imposed by a search window.

    Pruning inside one level: as soon as some prime ``p <= k`` has all
    ``p`` residue classes represented by the chosen prefix, no completion
    can be admissible and the branch is cut.

    Scope: ``max_half`` is a safety cap on the half-span.  If the search
    exhausts it without a solution, ``found`` is ``False`` and the caller
    must treat the result as "no admissible tuple within the cap".
    """
    k = int(k)
    if k < 1:
        raise ValueError("k must be >= 1")
    if k == 1:
        return {"k": 1, "d_min": 0, "witness": [0], "found": True,
                "max_half": int(max_half)}
    max_half = int(max_half)
    primes = [q for q in primes_upto(k) if q >= 3]

    # smallest possible half-span: k distinct half-offsets 0..k-1
    for h in range(k - 1, max_half + 1):
        sol = _admissible_within(k, h, primes)
        if sol is not None:
            offsets = [2 * a for a in sol]
            return {"k": k, "d_min": offsets[-1] - offsets[0],
                    "witness": offsets, "found": True, "max_half": max_half,
                    "half_cap_at_hit": h}
    return {"k": k, "d_min": None, "witness": None, "found": False,
            "max_half": max_half}


def find_floor_witness(k: int, span_max: int) -> dict:
    """Search for an admissible shape with ``rho_min = B(k)``.

    The floor ``B(k)`` is a bound on *every* shape; a witness shows the
    bound is attained, hence exact for that ``k``.
    """
    spec = spectrum_normalised(int(k), int(span_max))
    return {
        "k": int(k),
        "span_max": int(span_max),
        "floor_B": spec["floor_B_float"],
        "witness": spec["floor_witness"],
        "n_at_floor": spec["n_at_floor"],
        "n_admissible": spec["n_admissible"],
        "attained": spec["floor_witness"] is not None,
    }
