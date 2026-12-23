# Width, tight primes and the arithmetic budget of admissible k-tuples

**Twinsieve Working Group** (software project: <https://github.com/MaoChen1980/twinsieve>)

*Unreviewed preprint, submitted to a computational-number-theory / experimental-mathematics venue. No DOI, no peer review, no release tag. The software archive referenced here is a Git repository; GitHub does not mint DOIs, and none is claimed.*

---

## Abstract

Classical practice in sieve-theoretic shape selection asks for the **smallest diameter** that carries an admissible `k`-tuple, and treats the diameter as a cost. This paper studies the opposite question: what is *bought* by paying diameter?

Fix an admissible `k`-tuple `H` (a set of `k` even offsets) and let

```
rho_q(H) = 1 - nu_q(H)/q,      nu_q(H) = #{ H mod q },
rho_min(H) = min_q rho_q(H),
```

be the normalised margin. Admissibility says `nu_q(H) <= q - 1` for every prime `q`, so `rho_min(H) >= 1/P(k)` where `P(k)` is the largest prime `<= k`; this is the *floor margin*. The classical greedy construction attains a small diameter but is **pinned** at several small primes (`nu_q = q - 1`), i.e. its margin is decided by a single prime. Our measurements show that widening the diameter lets the same `k` offsets escape that pinning: the tight prime is pushed **down** from `P(k)` to a much smaller prime, the margin widens (`1/p > 1/P(k)`), and the singular series of the wide shape exceeds the narrow one by up to `8.76e7`.

The paper gives the arithmetic account of that gain.

* **(M2c.1)** The singular-series ratio of two shapes of equal size splits *exactly* into a **core** part (`q <= D(H0)`) and a **tail** part, and every tail factor is `>= 1`: **the tail never costs**. The tail is a product over *collision primes* — primes at which two offsets of the wide shape become congruent.
* **(M2c.2)** `nu_q(H) = 1` if and only if `q` divides the offset gcd `g(H)`. Since the offsets are even, `g(H) >= 2`, so the "one free class" phenomenon is invisible for odd-prime-only shapes and the maximal tail factor `(q-1)/(q-k)` is never attained in the shapes we measure.
* **(M2c.3)** A computable **collision budget**: `|Q(H)| <= sum_{i<j} omega_odd(|o_i - o_j|) <= C(k,2) ceil(log_3(D/2))`; a one-class factor can only occur at `q <= D/(2(k-1))`; and the **diameter-pigeonhole lemma** `nu_q(H) >= k q/(D+q)` says a wide shape cannot collapse into few classes at a large prime. The core part is *computed, not bounded*: for a pair of known shapes it is an exact rational, and any uniform bound on it is vacuous (measured slack `~1e22`).
* **(M2c.4)** **Tight-prime compression.** If the tight prime `p` of `H` satisfies `p <= k`, then `rho_min = 1/p` forces `nu_p = p - 1` and `D(H) >= p`. Measured at four sizes, the widest shape compresses the tight prime to `7 / 13 / 17 / 61` for `k = 20 / 50 / 100 / 200`, against `P(k) = 19 / 47 / 97 / 199`; its margin is therefore strictly wider than the floor margin.
* **(M2c.5)** The gain is a **width effect**, not a search artefact. The span-matched control (search restricted to the greedy diameter) gains exactly `1.0x` at `k = 50, 100, 200` and `1.1x` at `k = 20`; randomised narrow shapes produce an admissible candidate in `0` of `60` trials per size; the unrestricted wide search gains `1.3e3 / 5.6e5 / 3.6e7 / 8.8e7`. The `k = 20` outlier is a **genuine small-`k` search effect** and is reported, not smoothed away.
* **(M2c.6)** **Extension-density theorem.** For an *admissible* shape `H`, an even offset `t` extends `H` admissibly if and only if `t mod q != c_q` for every **tight** prime `q` (`nu_q = q - 1`, free class `c_q`). The Chinese remainder theorem then gives extension density `prod_{q in T}(1 - 1/q)` with counting error `O(prod_{q in T} q)`. The theorem is refused for obstructed shapes rather than answered with a meaningless density.
* **(M2c.7)** **Where the gain sits.** The **core** region carries `95.0% - 100%` of the gain; the tail ratio stays at `1` or close to it. The mechanism is **near-obstruction pinning** of the narrow shape at small primes, *not* a tail phenomenon — this reverses an earlier hypothesis of ours, which is corrected here (§6).

The paper is explicit about what it does **not** show: local search returns lower bounds, the budget bound is not claimed to be sharp, no asymptotic statement is made, no classical sieve constant is improved, and nothing here bears on the twin prime conjecture.

---

## 1. Introduction

### 1.1 The setting

Let `H` be a *shape*: a finite set of `k` distinct integer offsets, all even, with `0 in H`. Write

* `nu_q(H)` — the number of residue classes occupied by `H` modulo the prime `q`;
* `D(H) = max(H) - min(H)` — the **diameter**;
* `g(H) = gcd{ o - o_0 : o in H, o != o_0 }` — the **offset gcd**;
* `rho_q(H) = 1 - nu_q(H)/q` — the normalised margin at `q`;
* `rho_min(H) = min_q rho_q(H)`.

`H` is **admissible** if `nu_q(H) < q` for every prime `q`. The singular series at a truncation `Q` is

```
S(H) = prod_{q <= Q} (1 - nu_q(H)/q) (1 - 1/q)^{-k}
     * prod_{Q < q <= Q_tail} (1 - k/q) (1 - 1/q)^{-k}.
```

For two shapes `H`, `H0` of the **same size** `k`, the second line and the factor `prod_{q<=Q}(1-1/q)^{-k}` are shape-independent, so

```
S(H) / S(H0) = prod_{q <= Q} (1 - nu_q(H)/q) / (1 - nu_q(H0)/q).      (*)
```

This is the whole reason a shape can be "better" than another: not through the prime distribution but through the *occupancy pattern* of the offsets modulo small primes.

### 1.2 What the literature-style practice optimises, and what it ignores

The classical recipe (greedy, or the "minimum diameter" heuristics) asks for the smallest `D` that supports `k` admissible offsets. The diameter is treated as a cost: smaller is better, because the shape must be realised inside an interval.

This paper treats the diameter as a **purchase**. Concretely:

* A **narrow** shape (the greedy one) is *pinned*: at several small primes it occupies `q - 1` of the `q` classes, i.e. one more offset would make it inadmissible. Its margin `rho_min` is decided by one prime, and the shape has very little room to move.
* A **wide** shape, obtained by relaxing the diameter, is *not* pinned at those primes. Its tight prime is pushed down to a smaller prime, its margin widens, and its singular series jumps by five to eight orders of magnitude.

The question this paper answers is: **what exactly is the arithmetic content of that purchase, and what does it cost?**

### 1.3 The three questions, and how they map to the propositions

1. *Where does the gain come from?* -> **M2c.1**, **M2c.7**. The gain is an exact rational identity; the measurement localises it in the **core** region.
2. *What bounds the gain, and can the bound be computed?* -> **M2c.2**, **M2c.3**. A collision budget plus an exact core.
3. *Is the mechanism really the width, and what does the wider shape buy in terms of extendability?* -> **M2c.4**, **M2c.5**, **M2c.6**. A control experiment rules out the search artefact; the CRT theorem gives the price of the wide shape in terms of admissible extensions.

### 1.4 Relation to our earlier work

The M2b line (`twinsieve/floorattain.py`) gives the floor-attainment condition and the density optimum at a given diameter; the M2/Y2 line (`twinsieve/tuplegen.py`) compares narrow and wide shapes empirically. This paper adds the *arithmetic* layer: an exact decomposition of the gain, a computable bound, an extension theorem, and the control experiment that separates "width" from "search".

---

## 2. Notation and conventions

* `P(k)` — the largest prime `<= k`.
* `omega_odd(n)` — the number of **distinct odd** prime divisors of `n`.
* `Q = 2000` (`Q_SERIES`), `Q_tail = 200000` (`Q_TAIL`).
* A **collision prime** of `H` relative to `H0` is a prime `q` with `s0 < q <= D(H)`, where `s0 = D(H0)`, at which `nu_q(H) < k`.
* A prime `q` is **tight** for `H` (in the sense of M2c.6) when `nu_q(H) = q - 1`; the single unoccupied class `c_q` is its **free class**. We write `T(H)` for the set of tight primes.
* A prime `p` is the **tight prime of the margin** when `rho_min(H) = 1/p`. (Distinct from `T(H)`: the margin is decided by the *largest* tight prime, since `1/q` decreases with `q`.)

---

## 3. The propositions

### 3.1 (M2c.1) Exact gain decomposition; the tail never costs

**Proposition M2c.1.** Let `H0` be a shape of size `k` with diameter `s0`, let `H` be a shape of the same size, and let `Q >= D(H0)`. Then

```
S(H)/S(H0) = C * T,
C = prod_{q <= s0} (q - nu_q(H)) / (q - nu_q(H0)),
T = prod_{s0 < q <= Q} (q - nu_q(H)) / (q - k),
```

and every factor of `T` is `>= 1`. Writing `delta_q(H) = k - nu_q(H)` and

```
mathcal{Q}(H) = { q prime : s0 < q <= D(H), delta_q(H) >= 1 },
```

one has `T = prod_{q in mathcal{Q}(H)} (q - nu_q(H))/(q - k)`, and `T = 1` iff `mathcal{Q}(H)` is empty.

Moreover, every `q in mathcal{Q}(H)` is paid for by an actual collision: `q` divides a nonzero difference `o_i - o_j` with `|o_i - o_j| <= D(H)`.

**Proof.** For `q > s0 = D(H0)`, two offsets of `H0` differ by at most `s0 < q`, so they are distinct modulo `q` and `nu_q(H0) = k`; substituting `nu_q(H0) = k` in (*) gives the displayed split. Since `nu_q(H) <= k`, each factor of `T` is `(q - nu_q(H))/(q - k) >= 1`.

A factor differs from `1` exactly when `delta_q(H) >= 1`, i.e. when `nu_q(H) <= k - 1`. By the pigeonhole principle `nu_q(H) <= k - 1` holds exactly when two offsets of `H` are congruent modulo `q`; that congruence says `q` divides `o_i - o_j` for some pair, and `|o_i - o_j| <= D(H)`. Conversely, if `q` divides such a difference then `nu_q(H) <= k - 1`. ∎

**Consequence.** The tail is a *product of gains*, never a penalty: a wide shape can only lose in the **core** (`q <= s0`), where the narrow shape is pinned.

### 3.2 (M2c.2) One-class residues

**Proposition M2c.2.** For a prime `q`, `nu_q(H) = 1` if and only if `q` divides `g(H)`.

**Proof.** `nu_q(H) = 1` means all offsets lie in one residue class modulo `q`, i.e. `q` divides every difference `o - o_0`, i.e. `q | g(H)`. The converse is immediate. ∎

**Consequence.** The maximal possible tail factor `(q - 1)/(q - k)` is attained only at a prime divisor of `g(H)`. Since all our offsets are even, `g(H) >= 2`; for `g(H) = 2` no odd prime divides `g(H)`, so the one-class phenomenon never occurs and the maximal tail factor is never reached. Measured on the four greedy shapes (`k = 20, 50, 100, 200`): `offset_gcd = 2`, and the set of primes `q <= Q` with `nu_q(H) = 1` is **empty** in all four cases (verified independently and by the module, §4.3).

### 3.3 (M2c.3) The collision budget

**Proposition M2c.3.** Let `D = D(H)` and `g = g(H)`.

*(a) Counting.* `|mathcal{Q}(H)| <= sum_{i<j} omega_odd(|o_i - o_j|) <= C(k,2) ceil(log_3(D/2))`.

*(b) Localisation of the one-class part.* If an odd prime `q` divides `g(H)`, then `q <= D / (2(k - 1))`.

*(c) Diameter-pigeonhole lemma.* `nu_q(H) >= k q / (D + q)` for every prime `q`.

**Proof.**

*(a)* Every collision prime divides some difference `|o_i - o_j|`, which is a positive even integer `<= D`. Write `|o_i - o_j| = 2^a u` with `u` odd; then `u | (|o_i - o_j|/2)`, hence `u <= D/2`, and `u` is the product of the distinct odd prime divisors of the difference. If it has `r` of them then `3^r <= u <= D/2`, so `r <= log_3(D/2)`. Summing over the `C(k,2)` pairs gives the bound.

*(b)* If `q | g(H)` then all offsets are congruent modulo `q`, and all differences are multiples of `g`. The `k` offsets are distinct multiples of `g` relative to `o_0`, so `D >= (k-1) g`. All offsets are even, so `g` is even; if an odd prime `q` divides `g` then `g >= 2q`. Hence `D >= 2q(k-1)`, i.e. `q <= D/(2(k-1))`.

*(c)* A single residue class modulo `q` contains at most `floor(D/q) + 1` of the offsets (they differ by multiples of `q`, and the whole set has diameter `D`). Distributing `k` offsets over `nu_q` classes gives `k <= nu_q (floor(D/q) + 1) <= nu_q (D+q)/q`, hence `nu_q >= k q/(D+q)`. ∎

**The computable bound.** Combining (a), (b), (c) with the factor-wise estimate of M2c.1 gives an explicit upper bound for the tail. For each candidate prime `q` with `s0 < q <= min(D, Q)`, the factor is at most

```
(q - nu_lo(q)) / (q - k),     nu_lo(q) = 1                    if q | g(H),
                                          max(2, ceil(k q/(D+q)))  otherwise,
```

and at most `m = min(#candidates, C(k,2) ceil(log_3(D/2)))` primes can contribute at all. Since every factor is `>= 1`, the largest admissible product uses the `m` largest factors. The **core** `C` is *not* bounded: for a pair of known shapes it is an exact rational number, and any uniform bound on it is vacuous (at a prime where the narrow shape is one class short the denominator `q - nu_q(H0)` equals `1`, so the product over small primes is astronomically large — the measured slack of such a uniform bound is `~1e22`). The composite bound used in the code is therefore

```
total_bound = (exact core ratio) * (tail bound),      slack = total_bound / total_ratio.
```

The tail bound is **valid**; it is **not claimed to be sharp** (measured slacks range from `1` to `1.8e3`, §4.2).

### 3.4 (M2c.4) Tight-prime compression

**Proposition M2c.4.** Suppose `rho_min(H) = 1/p` for a prime `p <= k`. Then `nu_p = p - 1` and `D(H) >= p`.

**Proof.** `rho_min(H) = 1/p` means `rho_p = 1/p` for some prime `p`, i.e. `1 - nu_p/p = 1/p`, i.e. `nu_p = p - 1`. (The identity `rho_q = 1/p` for a prime `q != p` would force `p | q`, hence `q = p`.) Since `p <= k` we have `p - 1 <= k - 1 < k`, so two of the `k` offsets are congruent modulo `p`; that congruence gives `p | o_i - o_j` with `o_i != o_j`, hence `D(H) >= |o_i - o_j| >= p`. ∎

**Reading.** Admissibility alone gives `rho_q >= 1/q >= 1/P(k)` for `q <= k`, so `rho_min >= 1/P(k)` for every admissible shape — the **floor margin**. A shape whose tight prime is `p < P(k)` has `rho_min = 1/p > 1/P(k)`: its margin is *strictly wider* than the floor, and Proposition M2c.4 says the price is span: `D >= p`.

**Measurement (finite range, not a theorem).** At the four scanned sizes the widest shape compresses the tight prime of the margin strictly below `P(k)`:

| `k` | `P(k)` | tight prime of the widest shape | `rho_min` of the widest shape |
|---|---|---|---|
| 20 | 19 | 7 | `1/7` |
| 50 | 47 | 13 | `1/13` |
| 100 | 97 | 17 | `1/17` |
| 200 | 199 | 61 | `1/61` |

Whether such compression *always* exists at every `k`, and with what span, is **not** proved here; this is a measurement on four sizes and is registered as such.

### 3.5 (M2c.5) The gain is a width effect (with a small-`k` caveat)

**Measurement.** Three shapes of the same size are compared:

* the **greedy** narrow shape (the reference);
* the local search **restricted to the greedy diameter** (span-matched);
* randomised narrow shapes at the same diameter budget.

| `k` | span-matched ratio | unrestricted wide ratio | randomised narrow successes |
|---|---|---|---|
| 20 | `1.100000` | `1.314e3` | `0 / 60` |
| 50 | `1.000000` | `5.628e5` | `0 / 60` |
| 100 | `1.000000` | `3.566e7` | `0 / 60` |
| 200 | `1.000000` | `8.765e7` | `0 / 60` |

(The randomised ratio is *undefined*, not zero: the randomised search never produced an admissible candidate, so there is no ratio to form.)

**Reading.** At `k >= 50` the span-matched search gains **nothing** (ratio exactly `1.0`) while the unrestricted search gains five to eight orders of magnitude; the width effect therefore cannot be a search artefact. At `k = 20` the span-matched search gains `1.1x` — a **real** small-`k` search effect, i.e. the greedy construction is not optimal even at its own diameter. We report this rather than smoothing it away: the width effect at `k = 20` is `1.3e3`, three orders of magnitude larger than the `1.1x` search effect, but the two are not the same phenomenon and the `k = 20` case should not be quoted as "pure width".

### 3.6 (M2c.6) Extension-density theorem

**Proposition M2c.6.** Let `H` be an **admissible** shape of size `k`, and let `T(H) = { q prime : nu_q(H) = q - 1 }` be its tight primes, with free class `c_q` for `q in T(H)` (for `q = 2` this is the odd class, since all offsets are even). An even integer `t` with `t not in H` extends `H` to an admissible shape `H ∪ {t}` **if and only if**

```
t mod q != c_q        for every q in T(H).
```

Consequently the admissible even extensions of `H` have density `prod_{q in T(H)} (1 - 1/q)`, with counting error `O(prod_{q in T(H)} q)`; more precisely, in any interval of length `L` the number of admissible even extensions is `L * prod_{q in T(H)} (1 - 1/q) + O(prod_{q in T(H)} q)`.

**Proof.** `H ∪ {t}` is admissible iff `nu_q(H ∪ {t}) <= q - 1` for every prime `q`. Adding one offset increases `nu_q` by at most `1`. If `nu_q(H) <= q - 2`, the constraint remains satisfied whatever `t` is. If `nu_q(H) = q - 1` (tight), the constraint is violated exactly when `t` falls into the single free class `c_q`. Hence admissibility of the extension is equivalent to the displayed conditions, and the tight primes are the only constraints. The admissible residue classes modulo `M = prod_{q in T(H)} q` are, by the Chinese remainder theorem, exactly the `prod_{q in T(H)} (q - 1)` classes with `t mod q != c_q` for all `q`; their density is `prod (q-1)/q`. Counting residues in an interval of length `L` differs from `L * density` by at most one period, i.e. `O(M)`. ∎

**Scope.** The hypothesis "`H` admissible" is essential: it is what guarantees `nu_q <= q - 1` and hence the dichotomy above. The implementation therefore **refuses** obstructed shapes with a `ValueError` instead of returning a density that would be meaningless. Measured counter-example: the shape `(0, 2, 4, 6)` has `nu_3 = 3` (fully obstructed at `q = 3`) and `nu_5 = 4`; applying the formula to the tight primes `{5}` alone predicts density `1 - 1/5 = 4/5`, whereas the true number of admissible extensions is `0` — an extension of an obstructed shape stays obstructed.

**Scan completeness.** To enumerate the tight primes of an extended shape one only needs primes `q <= max(D, k+1)`: an extended shape of diameter `D' >= D` and size `k+1` occupies at most `k+1` classes, so for `q > k+1` it occupies at most `k+1 < q` classes and cannot be tight.

### 3.7 (M2c.7) Where the gain sits: near-obstruction pinning

**Measurement (occupancy profile).** For each pair (narrow `H0`, wide `H`) the module reports the **core share** `C / (C*T)` of the gain and the per-prime occupancy comparison. Over all scanned pairs with a gain:

```
min core share  = 0.9503621786689935
max core share  = 1.000000
```

The tail ratio stays at `1` or close to it. The mechanism is visible in the occupancy comparison: the **narrow** shape is pinned at `nu_q = q - 1` (tight) at several small primes and at `nu_q = q - 2, q - 3` (near obstruction) at others, while the wide shape has strictly smaller `nu_q` at the same primes. For instance at `k = 20` the narrow shape has `6` tight primes and `6` near-obstruction primes, the wide shape has `3`; at `k = 200` the narrow has `19` tight primes and the wide has `15`, and the wide shape's bottleneck prime is `61` against the narrow shape's `83`.

**Reading.** The width gain is produced by *near-obstruction pinning of the narrow shape in the core region*, i.e. by the small primes, not by the tail. This **corrects** an earlier hypothesis of ours, which located the width effect in the tail; the correction is stated explicitly in §6.

---

## 4. Machine verification

Everything below is reproduced by

```
python run_widthgain.py --out results/widthgain.json
```

(single process, foreground; wall time `124.4 s` on the machine described in §7; `Q = 2000`, `Q_tail = 200000`, `iterations = 800`, `seed = 20261223`).

The output file `results/widthgain.json` has SHA-256

```
eadd6d3bf361298a4b175bf2c645ba1fabd99a163637fe42df505e993b5ac315
```

and carries seven claim flags, all `true` on the run above:

| claim | value |
|---|---|
| `M2c.1_gain_decomposition_exact_and_tail_never_costs` | true |
| `M2c.2_one_class_residues_iff_gcd` | true |
| `M2c.3_arithmetic_budget_bound_holds` | true |
| `M2c.4_tight_prime_compression` | true |
| `M2c.5_gain_is_a_width_effect` | true |
| `M2c.6_extension_density_matches_brute_force` | true |
| `M2c.7_gain_sits_in_the_core_region` | true |

### 4.1 The width scan

`ratio` is `S(wide) / S(greedy)`; `core share` is the fraction of that ratio carried by `q <= D(greedy)`; `tight` is the margin-tightening prime of the wide shape; `slack` is `total_bound / total_ratio`.

| `k` | width cap | span | ratio vs greedy | core share | tight | `rho_min` | slack |
|---|---|---|---|---|---|---|---|
| 20 | 86 | 86 | 1.100 | 1.000000 | 17 | `1/17` | 1.00 |
| 20 | 107 | 102 | 19.195 | 1.000000 | 7 | `1/7` | 1.45 |
| 20 | 129 | 128 | 63.877 | 1.000000 | 7 | `1/7` | 2.56 |
| 20 | 160 | 158 | 177.09 | 1.000000 | 7 | `1/7` | 4.44 |
| 20 | 172 | 168 | 401.54 | 1.000000 | 5 | `1/5` | 5.33 |
| 20 | 258 | 252 | 898.57 | 0.976678 | 7 | `1/7` | 15.11 |
| 50 | 246 | 246 | 1.000 | 1.000000 | 31 | `1/31` | 1.00 |
| 50 | 307 | 278 | 31.478 | 1.000000 | 23 | `1/23` | 1.95 |
| 50 | 340 | 336 | 120.20 | 1.000000 | 23 | `1/23` | 4.48 |
| 50 | 369 | 364 | 537.66 | 1.000000 | 17 | `1/17` | 7.06 |
| 50 | 492 | 490 | 30010.4 | 1.000000 | 13 | `1/13` | 37.87 |
| 50 | 738 | 676 | 562828 | 0.950362 | 13 | `1/13` | 230.82 |
| 100 | 582 | 582 | 1.000 | 1.000000 | 47 | `1/47` | 1.00 |
| 100 | 640 | 630 | 24.783 | 1.000000 | 47 | `1/47` | 2.15 |
| 100 | 727 | 708 | 192.00 | 1.000000 | 37 | `1/37` | 6.37 |
| 100 | 873 | 870 | 19025.5 | 1.000000 | 31 | `1/31` | 43.70 |
| 100 | 1164 | 1150 | 8.842e6 | 1.000000 | 29 | `1/29` | 634.03 |
| 100 | 1746 | 1280 | 3.566e7 | 0.986123 | 17 | `1/17` | 1829.49 |
| 200 | 1240 | 1308 | 1.000 | 1.000000 | 83 | `1/83` | 1.00 |
| 200 | 1308 | 1308 | 1.000 | 1.000000 | 83 | `1/83` | 1.00 |
| 200 | 1635 | 1608 | 7.697 | 1.000000 | 73 | `1/73` | 21.61 |
| 200 | 1962 | 1946 | 3667.8 | 1.000000 | 73 | `1/73` | 428.00 |
| 200 | 2616 | 2450 | 8.765e7 | 1.000000 | 61 | `1/61` | 1254.08 |
| 200 | 3924 | 2450 | 8.765e7 | 1.000000 | 61 | `1/61` | 1254.08 |

The maxima are

```
max ratio vs greedy            = 87646596.69571254   at (k = 200, width cap = 2616)
min core share over gaining rows = 0.9503621786689935
max core share                 = 1.0
max span-matched ratio         = 1.1000000000000012   (k = 20 only; 1.0 elsewhere)
max randomised successes        = 0
```

Note that the ratio saturates at `k = 200`: a larger width cap (`3924`) yields the same span (`2450`) and the same ratio, because the search stops at the span it can realise.

### 4.2 Exact enumeration at small diameter

For small `k` the optimum at a fixed diameter can be enumerated exhaustively; the module's independent enumerator is compared against the independent M2b enumerator (`floorattain.density_optimum_at_diameter`) and they agree in all five cases:

| `k` | diameter | shapes at diameter | admissible at diameter | best numerator | best `rho_min` | agrees with M2b |
|---|---|---|---|---|---|---|
| 4 | 8 | 3 | 1 | `1/35` | `1/5` | yes |
| 5 | 12 | 10 | 2 | `4/385` | `1/5` | yes |
| 6 | 16 | 35 | 1 | `1/429` | `1/7` | yes |
| 7 | 20 | 126 | 2 | `192/323323` | `1/7` | yes |
| 8 | 26 | 924 | 3 | `432/676039` | `1/5` | yes |

(The exact numerators are identical to the M2b values, including the optimising offset sets, e.g. `k = 8`: `[0, 2, 6, 12, 14, 20, 24, 26]`.)

### 4.3 The extension-density theorem against brute force

For each shape we enumerate the even candidates in a window and compare the count of admissible extensions with the CRT prediction of M2c.6:

| `k` | shape | tight primes | CRT modulus | predicted | observed | deviation | error bound | within bound |
|---|---|---|---|---|---|---|---|---|
| 20 | greedy | 6 | 255255 | 72.21 | 73 | 0.79 | 255255 | yes |
| 20 | widest | 3 | 105 | 91.43 | 91 | -0.43 | 105 | yes |
| 50 | greedy | 9 | 3457939485 | 63.32 | 64 | 0.68 | 3457939485 | yes |
| 50 | widest | 5 | 15015 | 76.72 | 75 | -1.72 | 15015 | yes |
| 100 | greedy | 14 | 307444891294245705 | 55.48 | 54 | -1.48 | 3.07e17 | yes |
| 100 | widest | 6 | 255255 | 72.21 | 71 | -1.21 | 255255 | yes |
| 200 | greedy | 19 | 3.90e23 | 51.36 | 48 | -3.36 | 3.90e23 | yes |
| 200 | widest | 15 | 1.88e19 | 54.57 | 54 | -0.57 | 1.88e19 | yes |

**Honesty note.** The `O(prod q)` error bound is *effective* only in the small cases: at `k = 200` the modulus is `3.9e23` while the deviation is `3.4`, so the bound carries no information there. The meaningful confirmation of M2c.6 is the `k = 20` rows (bounds `105` and `255255` against deviations below `1`), plus the exact brute-force agreement of the *predicate* (not the density) at every size, checked separately in the test suite.

### 4.4 One-class check (M2c.2)

| `k` | offset gcd | primes `q <= Q` with `nu_q(H) = 1` (direct) | claimed by the module | agrees |
|---|---|---|---|---|
| 20 | 2 | empty | empty | yes |
| 50 | 2 | empty | empty | yes |
| 100 | 2 | empty | empty | yes |
| 200 | 2 | empty | empty | yes |

---

## 5. What this paper does not do

* **No asymptotic claim.** All numbers are finite-range measurements at `k = 20, 50, 100, 200` and diameters `<= 3924`. The existence of tight-prime compression at *every* `k`, and the growth of the ratio with `k`, are open.
* **No optimality claim.** The wide shapes are produced by a local search; they are **lower bounds** for the optimum at each width, never optima.
* **No sharpness claim.** The tail bound of M2c.3 is valid but loose (measured slack up to `1.8e3`); the core is computed exactly for the given pair, not bounded.
* **No new sieve principle.** Nothing here changes how a sieve is run, and no classical sieve constant (including Lichtman's `3.29956`) is improved.
* **No bearing on the twin prime conjecture.** The paper studies the shape-selection side of the theory; it neither proves nor disproves any statement about twin primes.
* **No priority claim.** We have not checked the primary literature for the concepts named here ("width effect", "tight-prime compression"); the terms are ours and are used descriptively.
* **The `k = 20` caveat stands.** The `1.1x` span-matched gain at `k = 20` is a genuine search effect and is not a width effect; any reader quoting "the gain is always width" must carry the caveat.

---

## 6. A correction to an earlier hypothesis of ours

An earlier version of our own code and notes asserted that the width effect "lives in the tail", the tail being what the budget bound controls, and quoted a slack of `~1e22` for the core. Measurement refuted this:

* the core ratio of a *pair* of known shapes is an **exact rational number**, so it never needed a bound;
* the gain is carried by the core: `95.0% - 100%` of it, with the tail ratio at `1` or close to `1`.

The `~1e22` figure is still meaningful, but for a different statement: it is the slack of any **uniform** bound on the core (a bound that must work for all shape pairs, not for the given pair). The uniform bound is vacuous; the per-pair core is exact. The old sentence has been removed from the module documentation and the ledger entry updated.

---

## 7. Implementation and reproduction

| artefact | role |
|---|---|
| `twinsieve/widthgain.py` | the module: exact rational gain decomposition, collision accounting, budget bound, tight primes, extension density, occupancy profile, width scan, span-matched control, exact enumeration |
| `run_widthgain.py` | the CLI: `python run_widthgain.py --out results/widthgain.json` (`--quick` for a smoke test, `--iterations`, `--seed`) |
| `tests/test_widthgain.py` | 22 tests, including an **independent** re-implementation of `nu_q`, the ratio and the odd-divisor count used as an oracle |
| `results/widthgain.json` | the machine-verified output quoted in §4 |

Environment of the quoted run: Windows 10 (build 26300), Python 3.13.13, 8 logical cores, single process, foreground.

---

## 8. References to our own artefacts

* `twinsieve/widthgain.py` — module implementing M2c.1 - M2c.7.
* `run_widthgain.py` — CLI producing `results/widthgain.json`.
* `tests/test_widthgain.py` — test suite (22 tests) with independent oracles.
* `results/widthgain.json` — machine-verified output (SHA-256 `eadd6d3bf361298a4b175bf2c645ba1fabd99a163637fe42df505e993b5ac315`).
* `twinsieve/tuplegen.py` — the greedy / dense / random shape generators (`Y2` line).
* `twinsieve/floorattain.py` — the M2b floor-attainment and density-optimum enumerator used as an independent cross-check in §4.2.
* `twinsieve/bottleneck.py` — the floor bound `B(k)` used for the "floor margin" of §3.4.
* `twinsieve/margin.py`, `twinsieve/clusters.py` — margin enumeration and occupancy helpers.
* Project report and ledger: `docs/REPORT.md` (§2.24, ledger group M2c).
