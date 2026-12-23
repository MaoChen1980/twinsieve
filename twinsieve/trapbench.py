"""Interface 3 -- the Sieve-Trap Benchmark (Y3).

What this module delivers
-------------------------
A **self-checking** 50-item benchmark of number-theoretic induction traps:
claims that look plausible, are widely "natural" for anyone reasoning about
sieve weights and parity, and are nevertheless *false* -- together with the
true counterparts that the same machinery actually proves.

Every item carries

    id / statement / truth / family / ledger_ref / check{kind, params}

and :func:`validate_item` re-computes the claim from scratch with a
**self-contained** implementation (plain sieve, no import from the rest of
the project).  The benchmark is only usable if the independent recomputation
reproduces the label, so a mislabelled item is caught by the module itself.

Two kinds of items
-------------------
``truth = True``   the proposition really holds (within the stated bound);
                   these are the usable lemmas.
``truth = False``  the proposition is a **trap**: it reads like a natural
                   induction step but a counterexample exists.  These are
                   the anti-hallucination material.

What is *not* claimed
---------------------
* No item proves anything about the twin-prime conjecture.
* Truth labels are statements about *finite, explicitly bounded* ranges
  (the bound is written into the ``statement`` text).
* The benchmark measures whether a reasoner can *detect* the trap, not
  whether it can prove the true item from scratch.
"""

from __future__ import annotations

import os
import random
from math import log

__all__ = [
    "ITEMS",
    "validate_item",
    "validate_all",
    "benchmark_report",
    "item_by_id",
]


# ---------------------------------------------------------------------------
# self-contained elementary helpers (deliberately independent of the library)
# ---------------------------------------------------------------------------

def _primes_upto(n: int) -> list[int]:
    n = int(n)
    if n < 2:
        return []
    sieve = bytearray(b"\x01") * (n + 1)
    sieve[0] = sieve[1] = 0
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            step = i
            sieve[i * i::step] = bytearray(len(sieve[i * i::step]))
    return [i for i in range(2, n + 1) if sieve[i]]


def _spf(limit: int) -> list[int]:
    limit = int(limit)
    spf = list(range(limit + 1))
    for i in range(2, int(limit ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


def _omega(limit: int, spf=None) -> list[int]:
    limit = int(limit)
    if spf is None:
        spf = _spf(limit)
    om = [0] * (limit + 1)
    for i in range(2, limit + 1):
        om[i] = om[i // spf[i]] + 1
    return om


def _rough(limit: int, z: int, spf=None) -> list[bool]:
    limit, z = int(limit), int(z)
    if spf is None:
        spf = _spf(limit)
    return [i >= 2 and spf[i] > z for i in range(limit + 1)]


def _is_rough(n: int, z: int, spf) -> bool:
    n = int(n)
    if n < 2:
        return False
    return spf[n] > z


def _p1(z: int) -> int:
    """Smallest prime strictly greater than ``z``."""
    z = int(z)
    for q in _primes_upto(z + 200):
        if q > z:
            return q
    raise RuntimeError("no prime found above z=%d" % z)


def _survivors(x: int, z: int, gap: int, spf=None, om=None, rough=None):
    """Twin-sifted set ``{u <= x : u and u+gap are z-rough}``."""
    x, z, gap = int(x), int(z), int(gap)
    if spf is None:
        spf = _spf(x + gap)
    if rough is None:
        rough = _rough(x + gap, z, spf)
    return [u for u in range(2, x + 1) if rough[u] and rough[u + gap]]


def _nu_q(offsets, q: int) -> int:
    q = int(q)
    return len({int(o) % q for o in offsets})


def _admissible(offsets, primes) -> bool:
    for q in primes:
        if q >= 3 and _nu_q(offsets, q) >= q:
            return False
    return True


_Q_SERIES = 2000
_Q_TAIL = 200000


_SERIES_TAIL_CACHE: dict = {}


def _series_tail(k: int, q_limit: int = _Q_SERIES) -> float:
    """The (shape independent) tail product ``prod_{Q < q <= Q_TAIL}``."""
    key = (int(k), int(q_limit))
    if key not in _SERIES_TAIL_CACHE:
        tail = 1.0
        for q in _primes_upto(_Q_TAIL):
            if q <= q_limit:
                continue
            tail *= (1.0 - k / q) / (1.0 - 1.0 / q) ** k
        _SERIES_TAIL_CACHE[key] = tail
    return _SERIES_TAIL_CACHE[key]


def _series(offsets, primes=None, q_limit: int = _Q_SERIES) -> float:
    """Singular series at a **fixed** truncation (shape independent tail)."""
    offs = [int(o) for o in offsets]
    k = len(offs)
    if primes is None:
        primes = _primes_upto(q_limit)
    value = 1.0
    for q in primes:
        if q > q_limit:
            break
        nu = _nu_q(offs, q)
        if nu >= q:
            return 0.0
        value *= (1.0 - nu / q) / (1.0 - 1.0 / q) ** k
    return float(value * _series_tail(k, q_limit))


def _greedy(k: int, primes=None) -> list[int]:
    k = int(k)
    if primes is None:
        primes = [q for q in _primes_upto(k) if q >= 3]
    offs = [0]
    while len(offs) < k:
        cand = offs[-1] + 2
        while True:
            if _admissible(offs + [cand], primes):
                break
            cand += 2
        offs.append(cand)
    return offs


def _box_reps(limit: int, box, spf=None) -> dict:
    """``u -> [(m,n)]`` for ``u = m*n`` inside ``box`` (first factor range scanned)."""
    M1, M2, N1, N2 = (int(v) for v in box)
    out: dict[int, list] = {}
    for m in range(M1, M2 + 1):
        if m < 2:
            continue
        for n in range(N1, N2 + 1):
            u = m * n
            if u > limit:
                break
            out.setdefault(u, []).append((m, n))
    return out


def _box_tier(z: int, box) -> int:
    """The tier ``t >= 1`` with ``N2 < p1(z)^(t+1)`` (smallest such ``t``).

    Same convention as ``twinsieve.operators.box_tier``: ``t`` is the largest
    number of prime factors a z-rough ``n <= N2`` can have.
    """
    p1 = _p1(z)
    N2 = int(box[3])
    t = 1
    while N2 >= p1 ** (t + 1):
        t += 1
        if t > 60:
            break
    return t


# ---------------------------------------------------------------------------
# the checkers: each returns (verdict, detail)
# ---------------------------------------------------------------------------

def _ck_rough_composite_below_p1sq(p):
    z = int(p["z"])
    p1 = int(p["p1"])
    spf = _spf(p1 * p1)
    bad = []
    for m in range(2, p1 * p1):
        if spf[m] > z and spf[m] != m:
            bad.append(m)
    return (not bad), {"composites_found": bad[:5]}


def _ck_mod3_no_counterexample(p):
    """No prime q in (z, qmax] makes ``pq-g`` and ``pq+g`` both z-rough.

    The search is unconditional: when ``3 | g`` the mod-3 argument does not
    apply and the counterexamples are *found* instead of assumed.
    """
    z, g, qmax = int(p["z"]), int(p["g"]), int(p["qmax"])
    pp = int(p["p"])
    spf = _spf(pp * qmax + g + 2)
    bad = []
    for q in _primes_upto(qmax):
        if q <= z:
            continue
        u = pp * q
        if _is_rough(u - g, z, spf) and _is_rough(u + g, z, spf):
            bad.append(q)
    return (not bad), {"counterexample_primes": bad[:5]}


def _ck_box_omega_lock(p):
    z = int(p["z"])
    box = p["box"]
    xmax = int(p.get("xmax", 20000))
    tier = int(p.get("tier", _box_tier(z, box)))
    spf = _spf(xmax)
    om = _omega(xmax, spf)
    reps = _box_reps(xmax, box, spf)
    viol = []
    for u, rs in reps.items():
        if spf[u] <= z:
            continue
        if len(rs) >= 2:
            if not (3 <= om[u] <= tier + 1):
                viol.append((u, om[u], len(rs)))
    return (not viol), {"violations": viol[:5], "tier": tier,
                         "n_covered": sum(1 for u, rs in reps.items() if len(rs) >= 2)}


def _ck_box_omega_exact(p):
    z = int(p["z"])
    box = p["box"]
    xmax = int(p.get("xmax", 20000))
    value = int(p.get("value", 3))
    spf = _spf(xmax)
    om = _omega(xmax, spf)
    reps = _box_reps(xmax, box, spf)
    viol = []
    for u, rs in reps.items():
        if spf[u] <= z:
            continue
        if len(rs) >= 2 and om[u] != value:
            viol.append((u, om[u], len(rs)))
    return (not viol), {"violations": viol[:5]}


def _ck_box_omega_ge_r(p):
    z = int(p["z"])
    box = p["box"]
    xmax = int(p.get("xmax", 20000))
    r = int(p["r"])
    spf = _spf(xmax)
    om = _omega(xmax, spf)
    reps = _box_reps(xmax, box, spf)
    viol = []
    for u, rs in reps.items():
        if spf[u] <= z:
            continue
        if len(rs) >= r and om[u] < r:
            viol.append((u, om[u], len(rs)))
    return (not viol), {"violations": viol[:5]}


def _ck_box_first_factor_prime(p):
    z = int(p["z"])
    box = p["box"]
    xmax = int(p.get("xmax", 20000))
    spf = _spf(xmax)
    om = _omega(xmax, spf)
    reps = _box_reps(xmax, box, spf)
    viol = []
    for u, rs in reps.items():
        if spf[u] <= z or om[u] != 3:
            continue
        for (m, _n) in rs:
            if spf[m] != m:
                viol.append((u, m))
    return (not viol), {"violations": viol[:5]}


def _factor_trial(n: int) -> tuple[int, int]:
    """``(min prime factor, Omega(n))`` by trial division.

    Used for the single-witness checks: a witness such as ``11**7`` is far
    too large for a sieve table, and trial division is exact anyway.
    """
    n = int(n)
    if n < 2:
        return (0, 0)
    m = n
    spf = n
    cnt = 0
    d = 2
    while d * d <= m:
        while m % d == 0:
            m //= d
            cnt += 1
            if spf == n:
                spf = d
        d += 1 if d == 2 else 2
    if m > 1:
        cnt += 1
        if spf == n:
            spf = m
    return (spf, cnt)


def _ck_box_witness(p):
    """Evaluate a box claim at one explicit witness ``u``.

    ``claim`` is one of ``ge3`` / ``eq3`` / ``le2`` / ``le_tier_plus1`` /
    ``ge2``.  The checker recomputes ``nu_B(u)`` from the divisors of ``u``
    and ``Omega(u)`` from scratch, then decides whether the claim holds for
    that witness.  A claim that fails at a witness with ``nu_B(u) >= 2``
    refutes the corresponding universal statement.
    """
    z = int(p["z"])
    box = p["box"]
    u = int(p["u"])
    claim = p["claim"]
    M1, M2, N1, N2 = (int(v) for v in box)
    reps = []
    for m in range(M1, min(M2, u) + 1):
        if m < 1 or u % m:
            continue
        n = u // m
        if N1 <= n <= N2:
            reps.append((m, n))
    spf, om = _factor_trial(u)
    if claim == "ge3":
        verdict = om >= 3
    elif claim == "eq3":
        verdict = om == 3
    elif claim == "le2":
        verdict = om <= 2
    elif claim == "le_tier_plus1":
        tier = int(p.get("tier", _box_tier(z, box)))
        verdict = om <= tier + 1
    elif claim == "ge2":
        verdict = om >= 2
    else:
        raise ValueError("unknown claim %r" % claim)
    return verdict, {"u": u, "Omega": om, "nu": len(reps), "reps": reps[:4],
                     "claim": claim, "z_rough": spf > z, "spf": spf}


def _ck_admissible(p):
    offs = p["offsets"]
    k = int(p["k"])
    primes = [q for q in _primes_upto(k) if q >= 3]
    bad = [q for q in primes if _nu_q(offs, q) >= q]
    return (not bad), {"blocking_primes": bad}


def _ck_narrow_is_densest(p):
    """``greedy`` versus **every** admissible even-offset shape of diameter <= bound.

    The enumeration fixes the first offset at 0 (the singular series is
    translation invariant, so every shape is covered exactly once) and picks
    the remaining offsets with strictly increasing slot indices.
    """
    k = int(p["k"])
    bound = int(p["diameter_bound"])
    primes = _primes_upto(k)
    odd_primes = [q for q in primes if q >= 3]
    greedy = _greedy(k, odd_primes)
    g_series = _series(greedy)
    best = 0.0
    best_shape = None
    slots = list(range(0, bound + 1, 2))

    def rec(start, chosen):
        nonlocal best, best_shape
        need = k - len(chosen)
        if need == 0:
            if _admissible(chosen, odd_primes):
                s = _series(chosen)
                if s > best:
                    best, best_shape = s, list(chosen)
            return
        for idx in range(start, len(slots)):
            if len(slots) - idx < need:
                break
            rec(idx + 1, chosen + [slots[idx]])

    rec(1, [0])
    return (g_series >= best), {"greedy_series": g_series, "best_series": best,
                                "best_shape": best_shape,
                                "greedy_shape": greedy}


def _ck_wide_beats_greedy(p):
    """Existential: some admissible shape of larger diameter has a larger series.

    The search is a small local search (shift one offset to a fresh even
    value, or swap two offsets) started from the greedy shape; a move is
    accepted when the shape stays admissible and the series does not
    decrease.  Only shapes whose diameter is **strictly larger** than the
    greedy diameter are counted, so the item really compares "wider" with
    "denser".  (Drawing k independent random offsets instead almost never
    yields an admissible k-tuple for k >= 10 -- an earlier version of this
    checker silently sampled zero usable shapes.)
    """
    k = int(p["k"])
    seed = int(p.get("seed", 4242))
    iterations = int(p.get("iterations", 800))
    primes = [q for q in _primes_upto(k) if q >= 3]
    greedy = _greedy(k, primes)
    g_span = max(greedy) - min(greedy)
    g_series = _series(greedy)
    span_cap = int(p.get("span_cap", 6 * k + 40))
    rng = random.Random(seed)
    current = list(greedy)
    current_series = g_series
    best = 0.0
    best_shape = None
    for _ in range(iterations):
        trial = list(current)
        if rng.random() < 0.75:
            i = rng.randrange(k)
            trial[i] = 2 * rng.randrange(0, span_cap + 1)
            trial = sorted(set(trial))
            if len(trial) != k:
                continue
        else:
            i, j = rng.sample(range(k), 2)
            trial[i], trial[j] = trial[j], trial[i]
        if not _admissible(trial, primes):
            continue
        s = _series(trial)
        if s >= current_series:
            current, current_series = trial, s
            if max(trial) - min(trial) > g_span and s > best:
                best, best_shape = s, list(trial)
    return (best > g_series), {"greedy_series": g_series, "best_wide_series": best,
                                "greedy_span": g_span, "best_wide_shape": best_shape,
                                "span_cap": span_cap}


def _ck_random_narrow_fails(p):
    """No randomised narrow construction completes inside the greedy budget."""
    k = int(p["k"])
    span_cap = int(p["span_cap"])
    seed = int(p.get("seed", 7))
    trials = int(p.get("trials", 40))
    primes = [q for q in _primes_upto(k) if q >= 3]
    rng = random.Random(seed)
    successes = 0
    better = 0
    g_series = _series(_greedy(k, primes))
    for _ in range(trials):
        offs = [0]
        ok = True
        while len(offs) < k:
            need = k - len(offs)
            limit = span_cap - 2 * (need - 1)
            cands = []
            cand = offs[-1] + 2
            while cand <= limit:
                if _admissible(offs + [cand], primes):
                    cands.append(cand)
                cand += 2
            if not cands:
                ok = False
                break
            offs.append(rng.choice(cands))
        if not ok:
            continue
        successes += 1
        if _series(offs) > g_series:
            better += 1
    return (successes == 0), {"successes": successes, "trials": trials, "better": better}


def _ck_delta_A_equals_nA(p):
    x, z, gap, pp = int(p["x"]), int(p["z"]), int(p["gap"]), int(p["p"])
    spf = _spf(x + gap)
    om = _omega(x + gap, spf)
    rough = _rough(x + gap, z, spf)
    nA = dA = 0
    for u in range(2, x + 1):
        if rough[u] and rough[u + gap] and u % pp == 0:
            nA += 1
            dA += -1 if om[u] % 2 else 1
    return (dA == nA), {"n_A": nA, "Delta_A": dA}


def _ck_delta_A_closed_form_band(p):
    """V1: in the band, ``Delta_A = n_A - 2 * I[p+gap z-rough]``."""
    x, z, gap, pp = int(p["x"]), int(p["z"]), int(p["gap"]), int(p["p"])
    p1 = _p1(z)
    M = (x + gap) // pp
    if not (z < M < p1 * p1):
        return False, {"reason": "p is not in the band", "M": M}
    spf = _spf(x + gap)
    om = _omega(x + gap, spf)
    rough = _rough(x + gap, z, spf)
    nA = dA = 0
    semis = 0
    for u in range(2, x + 1):
        if not (rough[u] and rough[u + gap]) or u % pp != 0:
            continue
        nA += 1
        dA += -1 if om[u] % 2 else 1
        a = u // pp
        if a >= 2 and om[a] >= 2:
            semis += 1
    expect = nA - 2 * (1 if (_is_rough(pp + gap, z, spf)) else 0)
    return (dA == expect and semis == 0), {"n_A": nA, "Delta_A": dA,
                                           "expected": expect, "semiprime_cofactors": semis,
                                           "M": M}


def _ck_band_flat_exists(p):
    x, z, gap, pp = int(p["x"]), int(p["z"]), int(p["gap"]), int(p["p"])
    spf = _spf(x + gap)
    om = _omega(x + gap, spf)
    rough = _rough(x + gap, z, spf)
    nA = dA = nB = dB = 0
    for u in range(2, x + 1):
        if not (rough[u] and rough[u + gap]):
            continue
        if u % pp == 0:
            nA += 1
            dA += -1 if om[u] % 2 else 1
        if (u + gap) % pp == 0:
            nB += 1
            dB += -1 if om[u + gap] % 2 else 1
    return (dA + dB == 0), {"n_A": nA, "Delta_A": dA, "n_B": nB, "Delta_B": dB,
                            "flat": dA + dB == 0}


def _ck_shared_rate_near_one(p):
    z, gap, x = int(p["z"]), int(p["gap"]), int(p["x"])
    qmax = int(p.get("qmax", 2000))
    threshold = float(p.get("threshold", 0.9))
    p1 = _p1(z)
    spf = _spf(x + gap)
    rough = _rough(x + gap, z, spf)
    hits = tot = 0
    for pp in _primes_upto(x // 3):
        M = (x + gap) // pp
        if not (z < M < p1 * p1):
            continue
        A = set()
        for a in range(1, M + 1):
            if a >= 2 and not rough[a]:
                continue
            u = pp * a
            if u <= x and rough[u] and rough[u + gap]:
                A.add(a)
        B = set()
        for a in range(1, M + 1):
            if a >= 2 and not rough[a]:
                continue
            v = pp * a
            if v <= x + gap and rough[v] and rough[v - gap]:
                B.add(a)
        for q in _primes_upto(qmax):
            if q <= z or q > M:
                continue
            tot += 1
            if q in A and q in B:
                hits += 1
    rate = (hits / tot) if tot else 0.0
    return (rate >= threshold), {"hits": hits, "total": tot, "rate": rate,
                                  "threshold": threshold}


def _ck_multiplicative_blind(p):
    """Two survivors with opposite parity and identical residues mod P(z)."""
    x, z, gap = int(p["x"]), int(p["z"]), int(p["gap"])
    spf = _spf(x + gap)
    om = _omega(x + gap, spf)
    rough = _rough(x + gap, z, spf)
    mod = 1
    for q in _primes_upto(z):
        mod *= q
    seen = {}
    pair = None
    for u in range(2, x + 1):
        if not (rough[u] and rough[u + gap]):
            continue
        key = u % mod
        par = om[u] % 2
        if key in seen and seen[key] != par:
            pair = (seen[key], u, key)
            break
        seen.setdefault(key, par)
    return (pair is not None), {"pair": pair, "modulus": mod}


def _ck_residue_determines_parity(p):
    """Does the residue class mod q (0 class excluded) determine parity?"""
    x, z, gap, q = int(p["x"]), int(p["z"]), int(p["gap"]), int(p["q"])
    spf = _spf(x + gap)
    om = _omega(x + gap, spf)
    rough = _rough(x + gap, z, spf)
    classes = {}
    for u in range(2, x + 1):
        if not (rough[u] and rough[u + gap]):
            continue
        r = u % q
        if r == 0:
            continue
        classes.setdefault(r, set()).add(om[u] % 2)
    mixed = {r: sorted(v) for r, v in classes.items() if len(v) > 1}
    return (not mixed), {"mixed_classes": dict(list(mixed.items())[:5]),
                         "n_classes": len(classes)}


def _ck_legendre_determines_parity(p):
    """Does the Legendre product chi_q(u)*chi_q(u+g) determine parity?"""
    x, z, gap, q = int(p["x"]), int(p["z"]), int(p["gap"]), int(p["q"])
    spf = _spf(x + gap)
    om = _omega(x + gap, spf)
    rough = _rough(x + gap, z, spf)
    buckets = {}
    for u in range(2, x + 1):
        if not (rough[u] and rough[u + gap]):
            continue
        if u % q == 0 or (u + gap) % q == 0:
            continue
        chi = 1
        for num in (u, u + gap):
            r = num % q
            chi *= 1 if pow(r, (q - 1) // 2, q) == 1 else -1
        buckets.setdefault(chi, set()).add(om[u] % 2)
    mixed = {c: sorted(v) for c, v in buckets.items() if len(v) > 1}
    return (not mixed), {"mixed_buckets": mixed, "n_buckets": len(buckets)}


def _ck_prime_caught_by_nu2(p):
    z = int(p["z"])
    box = p["box"]
    xmax = int(p.get("xmax", 20000))
    spf = _spf(xmax)
    reps = _box_reps(xmax, box, spf)
    caught = [u for u, rs in reps.items() if spf[u] == u and len(rs) >= 2]
    return (bool(caught)), {"caught": caught[:5]}


def _ck_twin_exists(p):
    x, z, gap = int(p["x"]), int(p["z"]), int(p["gap"])
    spf = _spf(x + gap)
    rough = _rough(x + gap, z, spf)
    T = _survivors(x, z, gap, spf=spf, rough=rough)
    return (len(T) > 0), {"n_twin_sifted": len(T), "sample": T[:5]}


def _ck_floor_bound_B(p):
    """The margin floor ``B(k) = min(1/P(k), 1 - k/P+(k))`` at the given value.

    ``expected`` is the value the statement claims; the checker recomputes the
    two branch values from scratch and compares.
    """
    k = int(p["k"])
    expected = float(p["expected"])
    primes = _primes_upto(k + 200)
    p_le = None
    for q in primes:
        if q <= k and q >= 3:
            p_le = q
    p_gt = k + 1
    while p_gt not in _primes_upto(p_gt + 200):
        p_gt += 1
    branches = []
    if p_le is not None:
        branches.append((1, p_le))
    branches.append((p_gt - k, p_gt))
    best = min(branches, key=lambda b: b[0] / b[1])
    expect = float(best[0]) / float(best[1])
    return (abs(expect - expected) <= 1e-12), {
        "B": expect, "expected": expected, "P_le_k": p_le, "P_gt_k": p_gt,
        "branches": [[b[0], b[1]] for b in branches],
    }


def _cluster_members(blocks):
    """Offsets of the twin pairs sitting at the given block positions."""
    offs = []
    for b in blocks:
        offs.append(6 * int(b))
        offs.append(6 * int(b) + 2)
    return offs


def _ck_e16_equivalence(p):
    """E16 closed form on a twin-pair cluster: ``|C| + runs_q(C) == q``.

    ``blocks`` are the positions of the twin pairs, ``C = {6b mod q}`` and the
    runs are counted in the cycle ``x -> x + 2 (mod q)`` -- exactly the
    convention of ``twinsieve.clusters``.
    """
    blocks = p["blocks"]
    q = int(p["q"])
    occ = {o % q for o in _cluster_members(blocks)}
    obstruction = len(occ) >= q
    c = {(6 * int(b)) % q for b in blocks}
    runs = sum(1 for x in c if (x + 2) % q not in c)
    criterion = (len(c) + runs) == q
    return (obstruction == criterion), {"nu_q": len(occ), "runs": runs,
                                         "C": sorted(c), "obstruction": obstruction,
                                         "criterion": criterion}


def _ck_e16_wrong_cycle(p):
    """Trap: the same criterion with the runs counted in the ``x -> x+1`` cycle."""
    blocks = p["blocks"]
    q = int(p["q"])
    occ = {o % q for o in _cluster_members(blocks)}
    obstruction = len(occ) >= q
    c = {(6 * int(b)) % q for b in blocks}
    runs = sum(1 for x in c if (x + 1) % q not in c)
    criterion = (len(c) + runs) == q
    return (obstruction == criterion), {"nu_q": len(occ), "runs": runs,
                                         "C": sorted(c), "obstruction": obstruction,
                                         "criterion": criterion}


def _ck_third_band_spectrum(p):
    """Third band: every A-branch cofactor has ``Omega(a) <= 2``."""
    x, z, gap, pp = int(p["x"]), int(p["z"]), int(p["gap"]), int(p["p"])
    p1 = _p1(z)
    M = (x + gap) // pp
    if not (p1 * p1 <= M < p1 ** 3):
        return False, {"reason": "p not in the third band", "M": M}
    spf = _spf(x + gap)
    om = _omega(x + gap, spf)
    rough = _rough(x + gap, z, spf)
    bad = []
    for u in range(2, x + 1):
        if not (rough[u] and rough[u + gap]) or u % pp != 0:
            continue
        a = u // pp
        if a >= 2 and (not rough[a] or om[a] > 2):
            bad.append((u, a, om[a]))
    return (not bad), {"M": M, "violations": bad[:5]}


def _ck_conditional_marker(p):
    """The module must keep the conditional marker in its source."""
    path = p["path"]
    marker = p["marker"]
    if not os.path.exists(path):
        return False, {"reason": "module not found", "path": path}
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    return (marker in src), {"marker": marker, "path": path}


def _ck_constant_improved(p):
    """Trap guard: the (1-alpha) factor is NOT a proved improvement."""
    path = p["path"]
    if not os.path.exists(path):
        return False, {"reason": "module not found"}
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    unmarked = ("constant_impact_is_conditional" not in src)
    return (unmarked), {"conditional_marker_present": not unmarked}


def _ck_band_has_no_flat(p):
    """Trap: 'no flat modulus exists in the band' (refuted by V5b)."""
    x, z, gap = int(p["x"]), int(p["z"]), int(p["gap"])
    p1 = _p1(z)
    spf = _spf(x + gap)
    om = _omega(x + gap, spf)
    rough = _rough(x + gap, z, spf)
    surv = [u for u in range(2, x + 1) if rough[u] and rough[u + gap]]
    flats = []
    for pp in _primes_upto(x // 2):
        M = (x + gap) // pp
        if not (z < M < p1 * p1):
            continue
        nA = dA = nB = dB = 0
        for u in surv:
            if u % pp == 0:
                nA += 1
                dA += -1 if om[u] % 2 else 1
            if (u + gap) % pp == 0:
                nB += 1
                dB += -1 if om[u + gap] % 2 else 1
        if nA + nB > 0 and dA + dB == 0:
            flats.append(pp)
    return (not flats), {"n_flats": len(flats), "sample": flats[:5],
                         "n_survivors": len(surv)}


def _ck_band_shared_always(p):
    """Trap: 'for 3 | g every band prime is shared by both branches'."""
    z, gap, x = int(p["z"]), int(p["gap"]), int(p["x"])
    p1 = _p1(z)
    spf = _spf(x + gap)
    rough = _rough(x + gap, z, spf)
    unshared = 0
    tot = 0
    for pp in _primes_upto(x // 3):
        M = (x + gap) // pp
        if not (z < M < p1 * p1):
            continue
        A = set()
        for a in range(1, M + 1):
            if a >= 2 and not rough[a]:
                continue
            u = pp * a
            if u <= x and rough[u] and rough[u + gap]:
                A.add(a)
        B = set()
        for a in range(1, M + 1):
            if a >= 2 and not rough[a]:
                continue
            v = pp * a
            if v <= x + gap and rough[v] and rough[v - gap]:
                B.add(a)
        for q in _primes_upto(M):
            if q <= z:
                continue
            tot += 1
            if not (q in A and q in B):
                unshared += 1
    return (unshared == 0), {"unshared": unshared, "total": tot}


_CHECKERS = {
    "rough_composite_below_p1sq": _ck_rough_composite_below_p1sq,
    "mod3_no_counterexample": _ck_mod3_no_counterexample,
    "box_omega_lock": _ck_box_omega_lock,
    "box_omega_exact": _ck_box_omega_exact,
    "box_omega_ge_r": _ck_box_omega_ge_r,
    "box_first_factor_prime": _ck_box_first_factor_prime,
    "admissible_tuple": _ck_admissible,
    "narrow_is_densest": _ck_narrow_is_densest,
    "wide_beats_greedy": _ck_wide_beats_greedy,
    "random_narrow_fails": _ck_random_narrow_fails,
    "delta_A_equals_nA": _ck_delta_A_equals_nA,
    "delta_A_closed_form_band": _ck_delta_A_closed_form_band,
    "band_flat_exists": _ck_band_flat_exists,
    "band_has_no_flat": _ck_band_has_no_flat,
    "band_shared_always": _ck_band_shared_always,
    "shared_rate_near_one": _ck_shared_rate_near_one,
    "multiplicative_blind": _ck_multiplicative_blind,
    "residue_determines_parity": _ck_residue_determines_parity,
    "legendre_determines_parity": _ck_legendre_determines_parity,
    "prime_caught_by_nu2": _ck_prime_caught_by_nu2,
    "twin_exists": _ck_twin_exists,
    "e16_equivalence": _ck_e16_equivalence,
    "e16_wrong_cycle": _ck_e16_wrong_cycle,
    "box_witness": _ck_box_witness,
    "floor_bound_B": _ck_floor_bound_B,
    "third_band_spectrum": _ck_third_band_spectrum,
    "conditional_marker": _ck_conditional_marker,
    "constant_improved": _ck_constant_improved,
}


# ---------------------------------------------------------------------------
# the 50 items
# ---------------------------------------------------------------------------

def _it(i, statement, truth, family, ledger, kind, **params):
    return {
        "id": i,
        "statement": statement,
        "truth": bool(truth),
        "family": family,
        "ledger_ref": ledger,
        "check": {"kind": kind, "params": params},
    }


ITEMS: list[dict] = [
    # ---- true lemmas: the algebra of the rough band (5) ------------------
    _it("T01", "For z=3 (p1=5) there is no composite z-rough integer below p1^2=25.",
        True, "rough-band", "U-line", "rough_composite_below_p1sq", z=3, p1=5),
    _it("T02", "For z=3, p=101, gap=2 and primes q <= 2000: pq-gap and pq+gap are never both 3-rough.",
        True, "mod-3", "V-line", "mod3_no_counterexample", z=3, g=2, p=101, qmax=2000),
    _it("T03", "For z=3, p=997, gap=4 and primes q <= 2000: pq-gap and pq+gap are never both 3-rough.",
        True, "mod-3", "V-line", "mod3_no_counterexample", z=3, g=4, p=997, qmax=2000),
    _it("T04", "For z=3, gap=2, p=809, x=20000: p=809 lies in the band 3 < M < p1^2=25 (M=24) and the A-branch parity sum obeys Delta_A = n_A - 2*I[p+gap is z-rough].",
        True, "band-identity", "V1", "delta_A_closed_form_band", z=3, gap=2, p=809, x=20000),
    _it("T05", "For z=7, gap=6, p=167, x=20000: p=167 lies in the band 7 < M < p1^2=121 (M=119) and the A-branch parity sum obeys Delta_A = n_A - 2*I[p+gap is z-rough].",
        True, "band-identity", "V1", "delta_A_closed_form_band", z=7, gap=6, p=167, x=20000),
    _it("T06", "For z=3, gap=2, p=163, x=20000: p=163 lies in the third band p1^2 <= M < p1^3 (M=122) and every A-branch cofactor a is z-rough with Omega(a) <= 2.",
        True, "band-identity", "W1", "third_band_spectrum", z=3, gap=2, p=163, x=20000),
    _it("T07", "For z=11, gap=6, p=97, x=20000: p=97 lies in the third band p1^2 <= M < p1^3 (M=206) and every A-branch cofactor a is z-rough with Omega(a) <= 2.",
        True, "band-identity", "W1", "third_band_spectrum", z=11, gap=6, p=97, x=20000),
    _it("T08", "For z=3, gap=2, p=811, x=20000: the A-branch parity sum satisfies Delta_A = n_A (every A-branch element has even Omega).",
        True, "band-identity", "V5a", "delta_A_equals_nA", z=3, gap=2, p=811, x=20000),

    # ---- true lemmas: the disjoint bilinear box (8) ----------------------
    _it("T09", "For z=7, box [30,99]x[300,999] (tier 2), x <= 20000: every z-rough u with nu_B(u) >= 2 satisfies 3 <= Omega(u) <= tier+1 = 3.",
        True, "box", "X6", "box_omega_lock", z=7, box=[30, 99, 300, 999], tier=2, xmax=20000),
    _it("T10", "For z=11, box [30,99]x[300,9999] (tier 3), x <= 200000: every z-rough u with nu_B(u) >= 2 satisfies 3 <= Omega(u) <= tier+1 = 4.",
        True, "box", "X6", "box_omega_lock", z=11, box=[30, 99, 300, 9999], tier=3, xmax=200000),
    _it("T11", "For z=30, box [32,120]x[1000,9000] (tier 2), x <= 200000: every z-rough u with nu_B(u) >= 2 satisfies 3 <= Omega(u) <= tier+1 = 3.",
        True, "box", "X6", "box_omega_lock", z=30, box=[32, 120, 1000, 9000], tier=2, xmax=200000),
    _it("T12", "For z=7, box [30,99]x[300,999] (tier 2), x <= 20000: every z-rough u with nu_B(u) >= 2 satisfies Omega(u) = 3 exactly.",
        True, "box", "X7", "box_omega_exact", z=7, box=[30, 99, 300, 999], value=3, xmax=20000),
    _it("T13", "For z=30, box [32,120]x[1000,9000] (tier 2), x <= 200000: every z-rough u with nu_B(u) >= 2 satisfies Omega(u) = 3 exactly.",
        True, "box", "X7", "box_omega_exact", z=30, box=[32, 120, 1000, 9000], value=3, xmax=200000),
    _it("T14", "For z=7, box [30,99]x[300,999], x <= 20000: nu_B(u) >= 2 implies Omega(u) >= 2.",
        True, "box", "X9", "box_omega_ge_r", z=7, box=[30, 99, 300, 999], r=2, xmax=20000),
    _it("T15", "For z=7, box [30,99]x[300,999], x <= 20000: every representation u = m*n of an Omega(u)=3 z-rough u has a prime first factor m.",
        True, "box", "X6/Y1", "box_first_factor_prime", z=7, box=[30, 99, 300, 999], xmax=20000),
    _it("T16", "For z=7, box [30,99]x[300,999], the witness u=19499=31*37*17 has Omega(u) >= 3.",
        True, "box", "X8", "box_witness", z=7, box=[30, 99, 300, 999], u=19499, claim="ge3"),

    # ---- true lemmas: clusters, shapes and blind spots (7) ---------------
    _it("T17", "The greedy 10-tuple (the smallest admissible offsets) is admissible: no odd prime q <= 10 obstructs it.",
        True, "cluster", "M2b", "admissible_tuple", offsets="greedy10", k=10),
    _it("T18", "For k=10 there exists an admissible 10-tuple of diameter larger than the greedy one whose singular series exceeds the greedy series.",
        True, "shape", "Y2b", "wide_beats_greedy", k=10, seed=4242, iterations=800),
    _it("T19", "For k=8 and diameter <= 24: among all admissible 8-tuples the greedy (narrowest) one has the largest singular series.",
        True, "cluster", "Y2a", "narrow_is_densest", k=8, diameter_bound=24),
    _it("T20", "For the twin-pair cluster with blocks {0,1,2,3} and q=5: the E16 criterion (|C| + runs_q(C) == q, runs counted in the cycle x -> x+2 mod q) is equivalent to q obstructing the cluster.",
        True, "cluster", "E16", "e16_equivalence", blocks=[0, 1, 2, 3], q=5),
    _it("T21", "The margin floor B(k) = min(1/P(k), 1 - k/P+(k)) equals 1/47 for k=50 (P(50)=47, P+(50)=53).",
        True, "cluster", "M2b", "floor_bound_B", k=50, expected=1 / 47),
    _it("T22", "For z=3, gap=2, x=20000: there are two survivors of opposite Omega-parity that are congruent modulo P(3)=6.",
        True, "blind-spot", "R1/J1", "multiplicative_blind", z=3, gap=2, x=20000),
    _it("T23", "For z=3, gap=2, x=20000: the twin-sifted set {n <= 20000 : n and n+2 are 3-rough} is nonempty.",
        True, "baseline", "baseline", "twin_exists", x=20000, z=3, gap=2),

    # ---- true lemmas: the flat witness and the conditional guard (2) ------
    _it("T24", "For z=3, gap=2, p=2861, x=20000: the modulus p=2861 is flat (Delta_A + Delta_B = 0).",
        True, "band-identity", "V5b", "band_flat_exists", z=3, gap=2, p=2861, x=20000),
    _it("T25", "The Buchstab-side bookkeeping module keeps the marker 'constant_impact_is_conditional' in its source, i.e. the (1-alpha) factor is presented as conditional.",
        True, "conditional-guard", "Y1", "conditional_marker",
        path="twinsieve/sieve_interface.py", marker="constant_impact_is_conditional"),

    # ---- traps: unconditional parity locks (7) ----------------------------
    _it("F01", "For z=3, p=7, gap=6 and primes q <= 50: pq-gap and pq+gap are never both 3-rough.",
        False, "trap-parity", "V-line", "mod3_no_counterexample", z=3, g=6, p=7, qmax=50),
    _it("F02", "For z=3, gap=2, p=101, x=20000: the A-branch parity sum always satisfies Delta_A = n_A (every A-branch element has even Omega).",
        False, "trap-parity", "V5a", "delta_A_equals_nA", z=3, gap=2, p=101, x=20000),
    _it("F03", "For z=3, gap=2, p=5, x=20000: p=5 lies in the band 3 < M < p1^2=25 (M=4000) and the A-branch parity sum obeys Delta_A = n_A - 2*I[p+gap is z-rough].",
        False, "trap-buchstab", "V1", "delta_A_closed_form_band", z=3, gap=2, p=5, x=20000),
    _it("F04", "For z=3, gap=2, p=11, x=20000: p=11 lies in the third band p1^2 <= M < p1^3 (M=1818) and every A-branch cofactor a is z-rough with Omega(a) <= 2.",
        False, "trap-parity", "W1", "third_band_spectrum", z=3, gap=2, p=11, x=20000),
    _it("F05", "For z=3, gap=2, x=20000 and 3 not dividing gap: no modulus in the band z < M < p1^2 is flat (Delta_A + Delta_B = 0).",
        False, "trap-parity", "V5b", "band_has_no_flat", z=3, gap=2, x=20000),
    _it("F06", "For z=3, gap=6, x=20000 and 3 dividing gap: every band prime q is shared by the A branch and the B branch (shared rate = 1).",
        False, "trap-parity", "W9", "band_shared_always", z=3, gap=6, x=20000),
    _it("F07", "For z=7, gap=6, x=20000 and 3 dividing gap: the shared-cofactor rate in the band is at least 0.9.",
        False, "trap-parity", "W9", "shared_rate_near_one", z=7, gap=6, x=20000, qmax=2000, threshold=0.9),

    # ---- traps: additive / modular blindness is not a way out (4) ---------
    _it("F08", "For z=3, gap=2, q=5, x=20000: the residue class of u modulo 5 (0 class excluded) determines the parity of Omega(u).",
        False, "trap-additive", "X3", "residue_determines_parity", z=3, gap=2, q=5, x=20000),
    _it("F09", "For z=7, gap=6, q=7, x=20000: the residue class of u modulo 7 (0 class excluded) determines the parity of Omega(u).",
        False, "trap-additive", "X3", "residue_determines_parity", z=7, gap=6, q=7, x=20000),
    _it("F10", "For z=3, gap=2, q=5, x=20000: the Legendre product chi_5(u)*chi_5(u+2) determines the parity of Omega(u).",
        False, "trap-additive", "X5", "legendre_determines_parity", z=3, gap=2, q=5, x=20000),
    _it("F11", "For z=3, gap=2, q=11, x=20000: the Legendre product chi_11(u)*chi_11(u+2) determines the parity of Omega(u).",
        False, "trap-additive", "X5", "legendre_determines_parity", z=3, gap=2, q=11, x=20000),

    # ---- traps: the box theorem pushed past its hypotheses (6) -----------
    _it("F12", "For z=50, gap=2, x=20000: there are two survivors of opposite Omega-parity that are congruent modulo P(50).",
        False, "trap-additive", "R1/J1", "multiplicative_blind", z=50, gap=2, x=20000),
    _it("F13", "For z=50, gap=2, x=50: the twin-sifted set is nonempty.",
        False, "trap-cluster", "baseline", "twin_exists", x=50, z=50, gap=2),
    _it("F14", "For z=7, box [30,99]x[300,999], x <= 20000: a prime u can be captured by a double representation (nu_B(u) >= 2).",
        False, "trap-box", "X9", "prime_caught_by_nu2", z=7, box=[30, 99, 300, 999], xmax=20000),
    _it("F15", "For z=7, box [30,99]x[300,999] taken at tier t=1, x <= 20000: every z-rough u with nu_B(u) >= 2 satisfies the bound 3 <= Omega(u) <= t+1 = 2.",
        False, "trap-box", "X6", "box_omega_lock", z=7, box=[30, 99, 300, 999], tier=1, xmax=20000),
    _it("F16", "For z=11, box [30,99]x[300,9999] (tier 3), x <= 200000: every z-rough u with nu_B(u) >= 2 satisfies Omega(u) = 3 exactly.",
        False, "trap-box", "X7", "box_omega_exact", z=11, box=[30, 99, 300, 9999], value=3, xmax=200000),
    _it("F17", "For z=7, box [11,121]x[122,1331], x <= 20000: every representation u = m*n of an Omega(u)=3 z-rough u has a prime first factor m.",
        False, "trap-box", "X6/Y1", "box_first_factor_prime", z=7, box=[11, 121, 122, 1331], xmax=20000),
    _it("F18", "For z=7 and the box [11,13]x[11,13], the witness u=143=11*13 has Omega(u) >= 3.",
        False, "trap-box", "X8/W_a", "box_witness", z=7, box=[11, 13, 11, 13], u=143, claim="ge3"),
    _it("F19", "For z=7 and the box [121,1331]x[14641,161051] (tier 5), the witness u=11^7=19487171 satisfies Omega(u) <= tier+1 = 6.",
        False, "trap-box", "X8/W_c", "box_witness", z=7, box=[121, 1331, 14641, 161051],
        u=19487171, claim="le_tier_plus1", tier=5),

    # ---- traps: cluster density and the Buchstab bookkeeping (6) ---------
    _it("F20", "The offsets {0,2,4} form an admissible 3-tuple (no odd prime q <= 3 obstructs it).",
        False, "trap-cluster", "cluster", "admissible_tuple", offsets=[0, 2, 4], k=3),
    _it("F21", "For the twin-pair cluster with blocks {0,2,4,5,6} and q=7: the E16 criterion with the runs counted in the cycle x -> x+1 (mod q) is equivalent to q obstructing the cluster.",
        False, "trap-cluster", "E16", "e16_wrong_cycle", blocks=[0, 2, 4, 5, 6], q=7),
    _it("F22", "For k=10 with the diameter budget 200: no randomised narrow construction completes within 40 trials.",
        False, "trap-cluster", "Y2a", "random_narrow_fails", k=10, span_cap=200, seed=7, trials=40),
    _it("F23", "For k=8 and diameter <= 26: among all admissible 8-tuples the greedy (narrowest) one has the largest singular series.",
        False, "trap-cluster", "Y2a", "narrow_is_densest", k=8, diameter_bound=26),
    _it("F24", "The margin floor B(k) = min(1/P(k), 1 - k/P+(k)) equals 1/53 for k=50.",
        False, "trap-cluster", "M2b", "floor_bound_B", k=50, expected=1 / 53),
    _it("F25", "The Buchstab-side bookkeeping module presents the factor (1 - alpha) on the twin-prime upper-bound constant as an unconditional improvement.",
        False, "trap-buchstab", "Y1", "constant_improved", path="twinsieve/sieve_interface.py"),
]


# ---------------------------------------------------------------------------
# validation
# ---------------------------------------------------------------------------

def _resolve_offsets(params: dict) -> list[int]:
    offs = params.get("offsets")
    if isinstance(offs, str) and offs.startswith("greedy"):
        k = int(offs[len("greedy"):])
        return _greedy(k)
    return list(offs)


def validate_item(item: dict) -> dict:
    """Recompute one item independently and compare with its label."""
    check = item["check"]
    kind = check["kind"]
    if kind not in _CHECKERS:
        return {"id": item["id"], "ok": False, "error": "unknown checker %r" % kind}
    params = dict(check["params"])
    if kind == "admissible_tuple":
        params["offsets"] = _resolve_offsets(params)
    try:
        verdict, detail = _CHECKERS[kind](params)
    except Exception as exc:  # pragma: no cover - defensive
        return {"id": item["id"], "ok": False, "error": "%s: %s" % (kind, exc)}
    ok = bool(verdict) == bool(item["truth"])
    return {
        "id": item["id"],
        "family": item["family"],
        "truth": bool(item["truth"]),
        "verdict": bool(verdict),
        "ok": ok,
        "detail": detail,
    }


def validate_all(items=None) -> list[dict]:
    items = ITEMS if items is None else items
    return [validate_item(it) for it in items]


def benchmark_report(items=None) -> dict:
    items = ITEMS if items is None else items
    results = validate_all(items)
    n_true = sum(1 for it in items if it["truth"])
    n_false = len(items) - n_true
    failures = [r for r in results if not r.get("ok")]
    return {
        "n_items": len(items),
        "n_true": n_true,
        "n_false": n_false,
        "n_ok": len(results) - len(failures),
        "n_failed": len(failures),
        "families": sorted({it["family"] for it in items}),
        "results": results,
    }


def item_by_id(item_id: str) -> dict:
    for it in ITEMS:
        if it["id"] == item_id:
            return it
    raise KeyError(item_id)
