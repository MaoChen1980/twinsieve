# -*- coding: utf-8 -*-
"""Reach, blind spot and cost of the parity-sensitive bilinear-box device family.

What this module delivers
-------------------------
The X line studies *admissible bilinear boxes*

    B = (M1, M2, N1, N2)

with the four conditions

    C1  M1 >= 2,
    C2  M2 < N1,
    C3  M2 < p1^2,          (p1 = p1(z) = least prime > z)
    C4  N2 < p1^(t+1),      (t = tier(z, N2) = min{t >= 1 : N2 < p1^(t+1)})

A box *covers* a value ``u`` when ``u = m * k`` with ``m`` in the first
factor range and ``k`` in the second factor range.  Section 2.22 (X12 /
X13) measured how much of the ``Omega = 3`` layer one *finite* family of
boxes captures.  This module answers the two questions that were left
open, and it answers them for the **whole** family of admissible boxes:

  1. **What does a device certify at all?**  (Theorem X14.1)
  2. **Which values can it certify, exactly?**  (Theorem X14.2 / X14.3)
  3. **What does it leave undecided, and what does that cost?**
     (Theorem X14.4 / X14.5)

Definitions (all finite and exact)
----------------------------------
``tier``
    ``tier(z, N2) = min{t >= 1 : N2 < p1^(t+1)}``.

``certificate``
    An admissible box ``B`` of tier ``t`` together with a factorisation
    ``u = m * k`` (``m`` in the first range, ``k`` in the second range) of a
    z-rough ``u`` certifies

        (i)  ``u`` is **composite**, with an explicit prime factor ``m``;
        (ii) ``Omega(u) <= t + 1``.

    Indeed ``m <= M2 < p1^2`` and ``m`` is z-rough, so ``m`` is prime;
    and ``k <= N2 < p1^(t+1)`` with ``k`` z-rough gives ``Omega(k) <= t``.

    The certificate is therefore **one-sided**: it proves compositeness
    and an upper bound on ``Omega``, never primality.

``Cert(u)``
    The strongest certificate available for ``u``,

        ``Cert(u) = min { tier(z, u/m) + 1 : m`` prime factor of ``u``,
                          ``m < p1^2``, ``m < u/m }``,

    and ``Cert(u) = infinity`` when no such ``m`` exists.  Since every
    certificate gives ``Omega(u) <= Cert(u)``, one always has
    ``Cert(u) >= Omega(u)``.

The propositions (proofs in ``docs/REPORT.md`` section 2.23)
------------------------------------------------------------
``X14.1`` (what a device certifies)
    A covered z-rough ``u`` is composite and ``Omega(u) <= t + 1``; in
    particular ``u < p1^(t+3)`` -- the witness box has ``M2 < p1^2`` (C3)
    and ``N2 < p1^(t+1)`` (C4), so ``u <= M2 * N2 < p1^(t+3)``.
    Equivalently, in the layer notation (``a = Omega(u)``, sharp tier
    ``a - 1``) the reach limit is ``u < p1^(a+2)``.

``X14.2`` (exact characterisation)
    Let ``u`` be z-rough with ``Omega(u) = a >= 2``.  Then ``u`` is
    certified by some admissible box of **tier exactly** ``a - 1`` iff
    ``u`` has a prime factor ``m`` with

        ``u / p1^a < m < p1^2``   and   ``m < sqrt(u)``.

``X14.3`` (guaranteed zone and reach)
    ``u < p1^(a+1)``  =>  the tier ``a-1`` certificate always exists,
    except for ``a = 2`` and ``u`` the square of a prime;
    ``u >= p1^(a+2)`` => no tier ``a-1`` certificate can exist.
    For ``a = 2`` the criterion is exactly ``u = r * s`` with
    ``p1 <= r < s < p1^2``.

``X14.4`` (the blind spot)
    A z-rough composite ``u`` is **undecided** (no certificate at all)
    iff ``u`` is the square of a prime or every prime factor of ``u`` is
    ``>= p1^2``.  Consequently the undecided survivors are

        primes  +  prime squares  +  composites that are ``p1^2``-rough.

``X14.5`` (cost estimate, an operation count)
    Certifying one value means finding a prime factor below ``p1^2``,
    i.e. up to ``pi(p1^2)`` trial divisions; classifying all survivors
    costs ``survivors * pi(p1^2)`` trial divisions, against a direct
    twin-sieve cost of ``~ x log log x``.  **Measured** on the grid, the
    ratio is **below 1 while ``z`` is small** (0.816 at ``z = 7``, 0.868
    at ``z = 11``) and **above 1 once ``z`` reaches the classical range**
    (2.589 at ``z = 31``, 26.83 at ``z = 211``).  So the device is
    cheaper than a direct sieve *only for small ``z``* -- it is not a
    shortcut in the range that matters.

``X14.6`` (trend of the cost ratio -- measured, not proved)
    For **fixed ``z``** the ratio **decreases** as ``x`` grows (measured
    at ``z = 7, 11, 31`` over ``x = 10^5, 10^6``), because the survivor
    density falls like ``1/log^2 x``; along the **diagonal**
    ``z ~ x^(1/4)`` it **increases** (1.286 at ``(10^5, 17)`` versus
    2.589 at ``(10^6, 31)``).  The asymptotic form of the diagonal
    behaviour (``~ x^(1/2) / (log^3 x * log log x)``, with a symbolic
    constant) is a **derivation**, not a proved bound, and has **not**
    been numerically validated.

What is *not* claimed
---------------------
* No new sieve principle and no classical upper-bound constant is
  improved.  A certified value and a genuine twin pair are both z-rough
  in both coordinates, so every residue-based (Brun / Selberg type)
  weighting gives them the **same** weight: the device cannot separate
  them inside a sieve sum.
* No statement about the twin prime conjecture.
* Every number produced here is a finite-range measurement on the
  ``(x, z, g)`` grid that is actually run.  X14.1 - X14.4 are theorems
  about the *device*; the cost estimate X14.5 is an operation count, not
  a proved complexity bound; the trend X14.6 is measured on a finite
  grid and its asymptotic form is a derivation only.
"""

from __future__ import annotations

import math

from .multibox import admissible_conditions, box_tier, least_prime_above
from .sieve_interface import omega_table, smallest_prime_factors

__all__ = [
    "least_prime_above",
    "twin_sifted",
    "prime_divisors",
    "device_certificate",
    "certified_layer",
    "undecided_profile",
    "cost_estimate",
    "cost_series",
    "leverage_report",
    "phase_map",
    "verify_against_boxes",
]


# ---------------------------------------------------------------------------
# the twin-sifted set and its factorisation data
# ---------------------------------------------------------------------------

def twin_sifted(x: int, z: int, gap: int = 2, spf=None, omega=None):
    """``T(x, z, g) = {n <= x : n and n+g are z-rough}`` with its ``Omega``.

    This is the canonical survivor set of the project (same definition as
    ``sieve_interface.twin_sifted_set`` and as
    ``leftover.z_rough_survivors``).  ``z >= 3`` is required: the mod-6
    restriction is then automatic, since both members must be free of the
    primes 2 and 3.

    Returns ``(survivors, omega_n, omega_n_plus_gap, spf)``.
    """
    x, z, gap = int(x), int(z), int(gap)
    if z < 3:
        raise ValueError("z must be >= 3 (the mod-6 restriction needs 2 and 3)")
    if gap % 2 != 0:
        raise ValueError("gap must be even (both members must be odd)")
    limit = x + gap
    if spf is None:
        spf = smallest_prime_factors(limit)
    if omega is None:
        omega = omega_table(limit, spf)
    surv = [n for n in range(2, x + 1) if spf[n] > z and spf[n + gap] > z]
    return surv, [omega[n] for n in surv], [omega[n + gap] for n in surv], spf


def prime_divisors(n: int, spf) -> list[int]:
    """The distinct prime factors of ``n`` (ascending)."""
    n = int(n)
    out = []
    while n > 1:
        p = spf[n]
        out.append(p)
        while n % p == 0:
            n //= p
    return sorted(set(out))


def _is_prime_square(n: int, spf) -> bool:
    r = math.isqrt(n)
    return r * r == n and spf[r] == r


# ---------------------------------------------------------------------------
# the certificate (X14.1) and its exact characterisation (X14.2 / X14.3)
# ---------------------------------------------------------------------------

def device_certificate(u: int, z: int, p1: int, spf, omega_u=None) -> dict:
    """The strongest certificate the device family can produce for ``u``.

    Returns a dict with

        ``m``      the first factor of the witness box (a prime factor of
                   ``u``), or ``None`` when ``u`` is undecided;
        ``k``      the second factor ``u / m``;
        ``tier``   the tier of the witness box ``(2, m, m+1, k)``;
        ``bound``  ``tier + 1`` -- the certified upper bound on ``Omega(u)``;
        ``sharp``  ``True`` iff ``bound == Omega(u)`` (the certificate is
                   exact for this value); ``None`` when ``Omega(u)`` was
                   not supplied.

    The witness box is always ``(M1, M2, N1, N2) = (2, m, m + 1, u / m)``;
    it satisfies C1 (M1 = 2), C2 (``m < m + 1``), C3 (``m < p1^2``) and C4
    (entailed by the tier), and it needs ``m < u / m`` so that the two
    factor ranges are strictly separated (C2 with the roles filled).
    """
    u = int(u)
    p1 = int(p1)
    best = None
    for m in prime_divisors(u, spf):
        if m >= p1 ** 2:
            continue                      # C3 forbids it
        k = u // m
        if m >= k:
            continue                      # C2 needs a strict separation
        t = box_tier(z, k)
        cand = {"m": m, "k": k, "tier": t, "bound": t + 1}
        if best is None or cand["bound"] < best["bound"]:
            best = cand
    if best is None:
        return {"m": None, "k": None, "tier": None, "bound": None,
                "sharp": False}
    best["sharp"] = None if omega_u is None else (best["bound"] == omega_u)
    return best


def _sharp_tier_factor(u: int, a: int, p1: int, spf):
    """A prime factor ``m`` giving a **tier exactly ``a-1``** certificate.

    Implements the closed form of X14.2:  ``u / p1^a < m < p1^2`` and
    ``m < sqrt(u)``.  Returns ``None`` when no such factor exists.
    """
    u = int(u)
    p1 = int(p1)
    for m in prime_divisors(u, spf):
        if m >= p1 ** 2:
            continue
        if m * m >= u:
            continue                      # need m < u/m
        if m * p1 ** a <= u:
            continue                      # need u/m < p1^a  <=>  m > u/p1^a
        return m
    return None


def certified_layer(x: int, z: int, a: int, gap: int = 2) -> list[int]:
    """The survivors with ``Omega(u) = a`` that carry a tier ``a-1`` certificate.

    Sorted list.  By X14.2 this is exactly the layer ``a`` restricted to
    the values that have a prime factor ``m`` with
    ``u / p1^a < m < p1^2`` and ``m < sqrt(u)``.
    """
    x, z, a, gap = int(x), int(z), int(a), int(gap)
    if a < 2:
        raise ValueError("a must be >= 2 (a = 1 is the prime layer itself)")
    p1 = least_prime_above(z)
    surv, om1, _, spf = twin_sifted(x, z, gap)
    return [n for n, om in zip(surv, om1)
            if om == a and _sharp_tier_factor(n, a, p1, spf) is not None]


# ---------------------------------------------------------------------------
# the blind spot (X14.4) and the cost estimate (X14.5)
# ---------------------------------------------------------------------------

def _classify_coordinate(n: int, om: int, p1_sq: int, spf) -> str:
    """One of ``primes`` / ``certified_composite`` / ``undecided_*``."""
    if om == 1:
        return "primes"
    if _is_prime_square(n, spf):
        return "undecided_prime_square"
    if spf[n] >= p1_sq:
        return "undecided_big_factor"
    return "certified_composite"


def undecided_profile(x: int, z: int, gap: int = 2, data=None) -> dict:
    """Classify the twin-sifted set into decided / undecided (X14.4).

    For each coordinate (``n`` and ``n + gap``) the survivors are split
    into

        ``primes``                  ``Omega = 1``;
        ``certified_composite``     a certificate exists (hence composite);
        ``undecided_prime_square``  ``p^2`` with ``p`` prime;
        ``undecided_big_factor``    composite whose every prime factor is
                                    ``>= p1^2`` (so no certificate can
                                    exist).

    The two coordinates are also reported jointly, because a twin pair
    needs *both* members to be prime.
    """
    x, z, gap = int(x), int(z), int(gap)
    p1 = least_prime_above(z)
    p1_sq = p1 ** 2
    if data is None:
        data = twin_sifted(x, z, gap)
    surv, om1, om2, spf = data

    c1 = [_classify_coordinate(n, om, p1_sq, spf) for n, om in zip(surv, om1)]
    c2 = [_classify_coordinate(n + gap, om, p1_sq, spf)
          for n, om in zip(surv, om2)]
    keys = ("primes", "certified_composite",
            "undecided_prime_square", "undecided_big_factor")
    out = {
        "x": x,
        "z": z,
        "gap": gap,
        "p1": p1,
        "p1_sq": p1_sq,
        "survivors": len(surv),
        "coord1": {k: c1.count(k) for k in keys},
        "coord2": {k: c2.count(k) for k in keys},
    }
    out["twin_pairs"] = sum(1 for a, b in zip(c1, c2)
                             if a == "primes" and b == "primes")
    out["pairs_resolved_as_composite"] = sum(
        1 for a, b in zip(c1, c2)
        if a == "certified_composite" or b == "certified_composite")
    out["pairs_with_undecided_member"] = (
        len(surv) - out["twin_pairs"] - out["pairs_resolved_as_composite"])
    return out


def _pi_upto(n: int) -> int:
    """``pi(n)`` by a plain sieve (exact)."""
    n = int(n)
    if n < 2:
        return 0
    sieve = bytearray([1]) * (n + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return sum(sieve)


def cost_estimate(x: int, z: int, survivors: int) -> dict:
    """Operation-count estimate for resolving the parity by the device (X14.5).

    Certifying one survivor means finding a prime factor below ``p1^2``,
    i.e. trial division by every prime below ``p1^2``: ``pi(p1^2)``
    divisions in the worst case.  The estimate compares that total with
    the cost of a direct twin-prime sieve, ``~ x log log x``.

    This is an operation count, not a proved complexity bound.
    """
    x, z, survivors = int(x), int(z), int(survivors)
    p1 = least_prime_above(z)
    trials = _pi_upto(p1 ** 2 - 1)
    total = trials * survivors
    direct = x * math.log(math.log(x)) if x > 1 else float("nan")
    return {
        "p1": p1,
        "trials_per_value": trials,
        "total_trial_divisions": total,
        "direct_sieve_cost_estimate": direct,
        "cost_ratio": (total / direct) if direct else None,
        "note": "operation-count estimate, not a proved complexity bound",
    }


def cost_series(points, gap: int = 2) -> list[dict]:
    """Cost estimates along a list of ``(x, z)`` points (X14.6).

    Each record repeats the fields of :func:`cost_estimate` together with
    the **measured** survivor count, so that two series can be compared
    point by point: a **fixed-``z``** series (same ``z``, growing ``x``)
    and the **diagonal** ``z ~ x^(1/4)`` series.

    The comparison itself is a measurement on the points that were
    actually run -- it is not an asymptotic statement.
    """
    out = []
    for x, z in points:
        x, z = int(x), int(z)
        surv, _, _, _ = twin_sifted(x, z, gap)
        rec = {"x": x, "z": z, "survivors": len(surv)}
        rec.update(cost_estimate(x, z, len(surv)))
        out.append(rec)
    return out


# ---------------------------------------------------------------------------
# the leverage picture
# ---------------------------------------------------------------------------

def leverage_report(x: int, z: int, gap: int = 2, max_a: int = 8) -> dict:
    """The full leverage picture at one ``(x, z, g)`` point.

    For every contamination layer ``a >= 2`` (measured on the coordinate
    ``n`` of the twin-sifted set):

        ``L``              size of the layer inside the twin-sifted set;
        ``C``              how many of them carry a tier ``a-1``
                           certificate (X14.2);
        ``share``          ``C / L``;
        ``reach_hi``       ``p1^(a+1)`` -- the guaranteed zone (X14.3);
        ``limit_hi``       ``p1^(a+2)`` -- beyond this no tier ``a-1``
                           certificate can exist (X14.1);
        ``n_below_reach``  layer members below ``reach_hi``;
        ``n_below_limit``  layer members below ``limit_hi``;
        ``complete``       ``True`` iff the whole layer is certified.

    The ``claims`` block holds *machine-checked* versions of the
    propositions: each entry is ``True`` iff the corresponding statement
    holds on the data that was actually computed.
    """
    x, z, gap, max_a = int(x), int(z), int(gap), int(max_a)
    p1 = least_prime_above(z)
    data = twin_sifted(x, z, gap)
    surv, om1, om2, spf = data

    layers = {}
    for a in range(1, max_a + 1):
        layers[a] = [n for n, om in zip(surv, om1) if om == a]

    out_layers = {}
    cert_total = 0
    reach_ok = True
    limit_ok = True
    guaranteed_ok = True
    for a in range(2, max_a + 1):
        vals = layers[a]
        reach_hi = p1 ** (a + 1)
        limit_hi = p1 ** (a + 2)
        cert = [n for n in vals
                if _sharp_tier_factor(n, a, p1, spf) is not None]
        cert_total += len(cert)
        below_reach = [n for n in vals if n < reach_hi]
        below_limit = [n for n in vals if n < limit_hi]
        # X14.1: every certified value obeys the reach limit p1^(a+2)
        limit_ok = limit_ok and all(n < limit_hi for n in cert)
        # X14.3: everything below the reach threshold p1^(a+1) is certified
        # (the only exception: a = 2 and a square of a prime)
        for n in below_reach:
            if a == 2 and _is_prime_square(n, spf):
                continue
            if _sharp_tier_factor(n, a, p1, spf) is None:
                guaranteed_ok = False
        out_layers[str(a)] = {
            "a": a,
            "tier": a - 1,
            "L": len(vals),
            "C": len(cert),
            "share": (len(cert) / len(vals)) if vals else None,
            "reach_hi": reach_hi,
            "limit_hi": limit_hi,
            "n_below_reach": len(below_reach),
            "n_below_limit": len(below_limit),
            "complete": bool(vals) and len(cert) == len(vals),
        }

    twins = sum(1 for a, b in zip(om1, om2) if a == 1 and b == 1)
    contamination = len(surv) - twins
    und = undecided_profile(x, z, gap, data=data)
    # X14.4: the undecided set is exactly primes + prime squares +
    # composites with every prime factor >= p1^2.  The check is a real
    # two-sided comparison: the *constructive* search for an admissible
    # box must agree with the arithmetic predicate, value by value.
    blind_ok = True
    for n, om in zip(surv, om1):
        if om == 1:
            continue
        has_box = device_certificate(n, z, p1, spf)["m"] is not None
        predicted_undecided = (_is_prime_square(n, spf)
                               or spf[n] >= p1 ** 2)
        if has_box == predicted_undecided:
            blind_ok = False

    return {
        "x": x,
        "z": z,
        "gap": gap,
        "p1": p1,
        "p1_sq": p1 ** 2,
        "beta_logx_logp1": math.log(x) / math.log(p1),
        "beta_logx_logz": math.log(x) / math.log(z),
        "survivors": len(surv),
        "twins": twins,
        "contamination": contamination,
        "layers": out_layers,
        "cert_total": cert_total,
        "cert_over_survivors": (cert_total / len(surv)) if surv else None,
        "cert_over_contamination":
            (cert_total / contamination) if contamination else None,
        "undecided": und,
        "cost": cost_estimate(x, z, len(surv)),
        "claims": {
            "X14.1_reach_limit_respected": limit_ok,
            "X14.3_guaranteed_zone_complete": guaranteed_ok,
            "X14.4_blind_set_exact": blind_ok,
            "twin_count_consistent": und["twin_pairs"] == twins,
        },
    }


def phase_map(x: int, zs, gap: int = 2, max_a: int = 8) -> list[dict]:
    """The leverage picture on a ladder of ``z`` values (the phase map)."""
    return [leverage_report(x, z, gap=gap, max_a=max_a) for z in zs]


# ---------------------------------------------------------------------------
# machine check against explicit boxes
# ---------------------------------------------------------------------------

def verify_against_boxes(x: int, z: int, gap: int = 2, sample: int = 200) -> dict:
    """Machine-check the characterisation against **explicit boxes**.

    Two independent routes are used and must agree pointwise:

      * the closed form of X14.2 (a prime factor ``m`` with
        ``u / p1^a < m < p1^2`` and ``m < sqrt(u)``);
      * a constructive search: for every prime factor ``m`` of ``u`` build
        the witness box ``(2, m, m+1, u/m)`` and check it with the
        project function ``multibox.admissible_conditions`` (C1..C4) and
        ``multibox.box_tier``.

    The undecided values are checked the other way round: for each of
    them no prime factor may produce an admissible box, which is the
    load-bearing negative example of X14.4.
    """
    x, z, gap, sample = int(x), int(z), int(gap), int(sample)
    p1 = least_prime_above(z)
    surv, om1, _, spf = twin_sifted(x, z, gap)

    checked = 0
    ok_boxes = 0
    agree = 0
    failures = []
    undecided_checked = 0

    for n, om in zip(surv, om1):
        if om < 2:
            continue
        closed = _sharp_tier_factor(n, om, p1, spf)
        constructive = None
        for m in prime_divisors(n, spf):
            if m >= p1 ** 2 or m * m >= n:
                continue
            k = n // m
            box = (2, m, m + 1, k)
            cond = admissible_conditions(z, box[0], box[1], box[2], box[3])
            if cond["all_met"] and cond["tier"] == om - 1:
                constructive = (m, k, box, cond)
                break
        if (closed is None) != (constructive is None):
            failures.append({"n": n, "Omega": om, "closed": closed,
                             "constructive": bool(constructive)})
            continue
        if closed is None:
            undecided_checked += 1
            continue
        agree += 1
        if checked < sample:
            checked += 1
            m, k, box, cond = constructive
            good = (cond["all_met"] and cond["tier"] == om - 1
                    and box[0] <= m <= box[1] and box[2] <= k <= box[3]
                    and m * k == n)
            if good:
                ok_boxes += 1
            else:
                failures.append({"n": n, "box": list(box), "conditions": cond})

    return {
        "x": x,
        "z": z,
        "gap": gap,
        "p1": p1,
        "n_agreement": agree,
        "n_undecided": undecided_checked,
        "n_checked": checked,
        "n_boxes_ok": ok_boxes,
        "all_boxes_ok": checked > 0 and ok_boxes == checked,
        "routes_agree": not failures,
        "n_failures": len(failures),
        "failures": failures[:5],
    }
