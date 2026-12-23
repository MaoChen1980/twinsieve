# Exact multi-box coverage accounting and a greedy Buchstab optimiser for the disjoint bilinear box

**Twinsieve Working Group** (software project: <https://github.com/MaoChen1980/twinsieve>)

*Unreviewed preprint, submitted to a computation-number-theory / experimental-mathematics venue. No DOI, no peer review, no release tag. The software archive referenced here is a Git repository; GitHub does not mint DOIs, and none is claimed.*

---

## Abstract

The Buchstab-side bookkeeping of the *disjoint bilinear box* — an elementary device for reading off the parity of a sieved integer from the shape of its factorisation — is usually done with a **pair count**: one counts, per box, how many `Ω = 3` layer members the box represents, and sums. That sum over-counts every value carrying more than one representation, and the over-count is not negligible: on our five-point test grid it amounts to 17 %–44 % of the raw pair count (on the three points where it is non-zero; it vanishes on a fourth non-vacuous point and on the vacuous fifth), and it is not a fixed fraction, so it cannot be absorbed into a constant.

This paper replaces the pair count by an **exact union coverage with an exact, finite overlap correction**, proves three structural facts that make the correction computable in closed form, and gives a deterministic greedy optimiser that returns, for a given `(x, z, g)`, the box family maximising the captured `Ω = 3` layer under the natural disjointness constraint (pairwise disjoint first-factor ranges).

The three propositions are elementary but they are what the bookkeeping needs:

* **(X12.0)** every `z`-rough `u` with `Ω(u) = 3` satisfies `u ≥ p₁(z)³`; hence the `Ω = 3` layer is *empty* whenever `x < p₁(z)³`, so the whole Buchstab-side interface is vacuous for `z > x^{1/3}`. A coverage of `0` there is a property of the layer, not a failure of the packing.
* **(X12.1)** no `Ω = 2` value can be covered twice by admissible boxes; a doubly covered value carries at least three prime factors.
* **(X12.2)** for a family with pairwise disjoint first-factor ranges, (a) every pairwise overlap is an explicit set of prime triples `u = m_i m_j p`, and (b) no value is covered by more than three boxes, so the inclusion–exclusion truncates **exactly** at order three:
  `|⋃ S_i| = Σ_i c_i − Σ_{i<j} d_ij + Σ_{i<j<k} t_ijk`.

We report exact figures on five grid points, a greedy family that attains the optimum of a restricted candidate pool on all five, and a coverage gain over the best single box of `+148 / +69 / +15 / +5` (and `0` on the vacuous point). We also state plainly what the work does *not* do: it introduces no new sieve principle, improves no classical twin-prime upper-bound constant, and says nothing about the twin prime conjecture; the factor `1 − α` that enters the Buchstab bookkeeping remains **conditional**.

---

## 1. Introduction

### 1.1 The device

Fix `z` and let `P(z) = ∏_{q ≤ z} q`. A *twin-sifted set* is

```
U(x, z, g) = { n ≤ x : gcd(n, P(z)) = 1 and gcd(n + g, P(z)) = 1 },
```

the integers that survive the elementary sieve by all primes `q ≤ z`: **both** `n` and `n+g` are `z`-rough.
Equivalently, for every prime `q ≤ z` one has `q ∤ n` and `q ∤ n + g` (for `g` even this is the classical twin
sifting condition; note that it is *not* expressible as a condition on `n(n+g)` alone, since `n(n+g)` is then
always even). In particular every member of `U` is `z`-rough, which is the only property used below; the
implementation is `twinsieve/sieve_interface.twin_sifted_set`.

A *bilinear box* is a rectangle of factor ranges `(M₁, M₂) × (N₁, N₂)`: the box "represents" `n` if `n = m·k` with `M₁ ≤ m ≤ M₂` and `N₁ ≤ k ≤ N₂`. A box is **admissible** when its two factor ranges are disjoint (`M₂ < N₁`), because a non-disjoint box can represent `n` in more than one way, and the disjointness of the ranges is what makes the *first* factor of a representation well defined.

The **disjoint bilinear box** (our X-line, `twinsieve/operators.py`) is a box with a stronger geometry: the first-factor range lies below `p₁(z)²` (so that every first factor is necessarily prime — see §2.3), and the second-factor range lies below `p₁(z)^{t+1}` for a tier `t` fixed by the geometry.

### 1.2 The Buchstab-side motivation

In the Buchstab/Chen-type upper bounds for `π₂(x)`, the `Ω = 3` products (three prime factors, counted with multiplicity) lie in the *odd* layer, together with the primes themselves. Any sieve that cannot distinguish a prime from a product of three primes over-counts the odd layer, and the over-count inflates the error constant of the resulting bound. The X-line identifies, pointwise and with no error, the `Ω = 3` values inside a prescribed geometric region (`X6`): a value in the region is `Ω = 3` **iff** it has a representation with a prime first factor, and a value outside is not.

The natural next step is quantitative: *how much of the `Ω = 3` layer can a family of disjoint boxes capture?* Captured `Ω = 3` values are exactly the contamination that a subtraction term could remove, so the coverage fraction `α` is the natural "size of the prize". Our earlier interface (`Y1`, `twinsieve/sieve_interface.py`) books that prize with a **pair count** — the sum of the per-box coverage — and reports `1 − α` as a *conditional* factor on the error constant.

### 1.3 What this paper changes

The pair count over-counts. On our grid the raw pair count `Σ c_i` exceeds the true union by 93, 149, 116, 0 and 0 members respectively (Table 1), i.e. by 17 %, 36 %, 44 %, 0 % and — (the fifth point has an empty pair count, so the fraction is undefined) — of the raw count. Three things follow.

1. The *numerical* bookkeeping has to be exact if it is to be compared with anything: a conditional factor `1 − α` computed from an over-counting upper bound is not even the right direction of error for the quantity it claims to describe. This paper supplies the exact union and the exact correction term.
2. The correction term must be *provably finite and computable* — otherwise it is just as expensive as enumerating the union. X12.2 provides this: the overlap of two boxes is an explicit set of prime triples, and no value is covered more than three times, so the whole correction is a sum over pairs and triples of *explicitly enumerable* sets.
3. The *optimisation* question ("which family of boxes?") becomes well posed once the objective is the union rather than the pair count. A greedy rule on marginal gain, under the disjointness constraint, is deterministic and is compared with an exhaustive optimum on a restricted pool (X13).

### 1.4 Contributions

* Three propositions with proofs (X12.0, X12.1, X12.2) — §3.
* A deterministic greedy optimiser and an exact restricted-pool optimum (X13) — §4.
* Exact coverage accounting with a certified identity residual — §5.
* An independent re-implementation of the checks, with the expectation values taken from elementary sources rather than from the implementation under test — §6.2.

---

## 2. Notation and the disjoint bilinear box

### 2.1 The layer

For `n ≥ 2`, let `Ω(n)` be the number of prime factors of `n`, counted with multiplicity. Write `p₁(z)` for the least prime strictly greater than `z`. Call `n` **`z`-rough** if no prime `q ≤ z` divides `n`. Put

```
L₃(x, z, g) = { n ∈ U(x, z, g) : Ω(n) = 3 },
```

the *`Ω = 3` layer*. Every `n ∈ L₃` is `z`-rough, hence all three of its prime factors are `≥ p₁(z)`.

### 2.2 Boxes and representations

A box `B = (M₁, M₂, N₁, N₂)` represents `n` if `n = m·k` with `M₁ ≤ m ≤ M₂`, `N₁ ≤ k ≤ N₂`. For a family `𝔅 = {B₁, …, B_m}` and a set `A`, write

```
S_i = { n ∈ A : B_i represents n },      c_i = |S_i|,
d_ij = |S_i ∩ S_j|,                       t_ijk = |S_i ∩ S_j ∩ S_k|.
```

### 2.3 Admissibility

Following the X6 conditions, a box is admissible at level `z` when

```
C1   M₁ ≥ 2                     (the factor 1 is excluded),
C2   M₂ < N₁                    (the two factor ranges are disjoint),
C3   M₂ < p₁(z)²                (every first factor is automatically prime),
C4   N₂ < p₁(z)^{t+1}           (tier bound, with t fixed by the geometry).
```

**Lemma 0 (primality of the first factor).** Let `n` be `z`-rough and let `m ≥ 2` be a divisor of `n` with `m < p₁(z)²`. Then `m` is prime.

*Proof.* If `m` were composite it would have a prime divisor `q ≤ √m < p₁(z)`, hence `q ≤ z`; but `q | m | n` contradicts `z`-roughness. ∎

Lemma 0 is why C3 is the right shape: it makes the *first* factor of every representation of a `z`-rough value automatically prime, which is the fact X12.2(a) is built on.

### 2.4 The tier

`t = t(z, N₂)` is the least `t ≥ 1` with `N₂ < p₁(z)^{t+1}`. With this choice C4 holds by construction, so admissibility reduces to C1, C2, C3. In the implementation (`twinsieve/multibox.box_tier`) the tier is a function of `(z, N₂)` alone.

---

## 3. Three propositions

Throughout this section the boxes are admissible at level `z`, and the values under consideration lie in `L₃(x, z, g)`.

### 3.1 X12.0 — non-emptiness and vacuity

> **Proposition X12.0.** Let `u ∈ L₃(x, z, g)` and let `p₁ = p₁(z)`. Then `u ≥ p₁³`. Consequently `L₃(x, z, g) = ∅` whenever `x < p₁(z)³`.

*Proof.* Write `u = p·q·r` with `p, q, r` the three prime factors of `u`, counted with multiplicity. Since `u` is `z`-rough, none of `p, q, r` is `≤ z`, so each is `≥ p₁`. Hence `u = p·q·r ≥ p₁³`. If `x < p₁³` then every `u ∈ L₃` would satisfy `u ≤ x < p₁³ ≤ u`, a contradiction, so `L₃ = ∅`. ∎

**Consequence (the vacuity boundary).** The Buchstab-side interface is non-vacuous only when `x ≥ p₁(z)³`, i.e. roughly `z < x^{1/3}`. Any coverage figure reported for `z > x^{1/3}` is `0` because the layer is empty.

This is not a technicality: it *reinterprets an earlier measurement*. The X11 "box packing coverage" series of the project reported a coverage of `0.0` at `z = 50, x = 10⁵` and read it as a packing failure. With X12.0 it is read correctly: `p₁(50) = 53` and `53³ = 148 877 > 10⁵`, so the `Ω = 3` layer is empty there — the packing was never asked to do anything. The fifth row of Table 1 is kept in this paper precisely as a *vacuity witness*.

### 3.2 X12.1 — no `Ω = 2` double coverage

> **Proposition X12.1.** Let `𝔅` be a family of admissible boxes whose first-factor ranges are pairwise disjoint. If `u` is represented by two boxes of `𝔅`, then `Ω(u) ≥ 3`.

*Proof.* Suppose `u` is represented by `B_i` and `B_j`, `i ≠ j`, so `u = m_i k_i = m_j k_j` with `m_i ∈ [M₁_i, M₂_i]`, `k_i ∈ [N₁_i, N₂_i]`, `m_j ∈ [M₁_j, M₂_j]`, `k_j ∈ [N₁_j, N₂_j]`. Assume `u` is `z`-rough; then by Lemma 0 the first factors `m_i`, `m_j` are prime. Since the first-factor ranges are pairwise disjoint, `m_i ≠ m_j`. Suppose for contradiction that `Ω(u) = 2`. Then `u = m_i m_j` with `{m_i, m_j}` the two prime factors of `u`, so `k_i = u/m_i = m_j` and `k_j = m_i`. Hence `m_j = k_i ∈ [N₁_i, N₂_i]`, and by C2 `N₁_i > M₂_i ≥ m_i`; so `m_j > m_i`. Symmetrically `m_i = k_j ≥ N₁_j > M₂_j ≥ m_j`, so `m_i > m_j` — a contradiction. ∎

Two remarks.

* The hypothesis "first-factor ranges pairwise disjoint" is exactly the constraint the optimiser imposes (§4), and it is satisfied by every family this paper optimises.
* In the *default candidate pool* of the implementation (whose first-factor grid and second-factor grid are each pairwise disjoint ranges) the conclusion is even stronger: **no `Ω = 2` value of the whole layer is covered by two distinct candidate boxes at all**. This is verified by brute force in §6.2.

### 3.3 X12.2 — overlap characterisation and exact inclusion–exclusion

> **Proposition X12.2.** Let `𝔅 = {B₁, …, B_m}` be a family of admissible boxes with pairwise disjoint first-factor ranges, and let `u ∈ L₃(x, z, g)` be represented by two boxes `B_i`, `B_j`.
>
> **(a)** `u = m_i · m_j · p` with `m_i`, `m_j`, `p` prime, `m_i ∈ [M₁_i, M₂_i]`, `m_j ∈ [M₁_j, M₂_j]`, `m_j p ∈ [N₁_i, N₂_i]`, `m_i p ∈ [N₁_j, N₂_j]`.
>
> **(b)** Every `u ∈ L₃` is represented by **at most three** boxes of `𝔅`.

*Proof of (a).* As in the proof of X12.1, `m_i` and `m_j` are prime (Lemma 0) and distinct (disjoint first-factor ranges). Since `u` is `z`-rough and `Ω(u) = 3`, the factorisation of `u` is `m_i · m_j · p` with `p` prime. The representations give `k_i = u/m_i = m_j p ∈ [N₁_i, N₂_i]` and `k_j = u/m_j = m_i p ∈ [N₁_j, N₂_j]`. ∎

*Proof of (b).* If `u` were represented by four boxes `B_{i₁}, …, B_{i₄}`, their first factors `m_{i₁}, …, m_{i₄}` would be four *distinct* primes dividing `u` (distinct by disjointness of the first-factor ranges, prime by Lemma 0), contradicting `Ω(u) = 3`. ∎

**Corollary (exact three-term inclusion–exclusion).** Under the hypotheses of X12.2,

```
|⋃_{i} S_i|  =  Σ_i c_i  −  Σ_{i<j} d_ij  +  Σ_{i<j<k} t_ijk ,
```

with **no** term of order `≥ 4`, and every `d_ij` is an explicitly enumerable set of prime triples.

*Proof.* Inclusion–exclusion is exact for any finite family; the point of (b) is that all terms of order `≥ 4` vanish (there is no value in four sets), so the truncation at order three is not an approximation but an identity. ∎

**Why this matters for the bookkeeping.** The correction to the pair count is now a finite, explicit sum: `d_ij` is obtained by enumerating primes `m_i ∈ [M₁_i, M₂_i]`, `m_j ∈ [M₁_j, M₂_j]`, `p ≤ x/(m_i m_j)` subject to two range conditions — no union enumeration required. And the whole correction is *bounded*: by (b) the multiplicity of any value is at most 3, so

```
Σ_i c_i  ≤  3·|⋃ S_i| ,      Σ_i c_i − 2·|⋃ S_i|  ≤  Σ_{i<j} d_ij  ≤  2·Σ_i c_i ,
```

i.e. the pair count over-counts by a factor of at most 3 (the first bound: every value is counted at
most three times), and the correction term is itself a bounded fraction of the pair count.

---

## 4. X13 — the optimiser

### 4.1 The problem

Given `(x, z, g)`, build the candidate pool of admissible boxes from a grid of first-factor ranges and a grid of second-factor ranges; let `L₃` be the `Ω = 3` layer. **Problem (X13).** Find a family `𝔅` of candidates with pairwise disjoint first-factor ranges maximising `|⋃_{B ∈ 𝔅} S_B|`, i.e. maximising the captured `Ω = 3` layer.

The disjointness constraint is not cosmetic: it is what makes X12.2 applicable, and hence what makes the coverage figure *certifiable*.

### 4.2 The greedy rule

`twinsieve.multibox.greedy_family`:

1. Start with the empty family and the empty covered set.
2. Among all candidates whose first-factor range does not meet any already used first-factor range, take the one with the largest **marginal gain** `|S_i \ (current union)|`; ties are broken by the candidate index.
3. Repeat until no admissible candidate has positive marginal gain.

The rule is deterministic (index tie-break) and the result depends only on `(x, z, g)` and the grids.

> **Proposition X13.1.** The greedy family dominates the best single box: `|⋃ S_i| ≥ max_i |S_i|`.

*Proof.* At the first step the covered set is empty, so the marginal gain of a candidate equals its individual coverage; the greedy rule therefore takes a candidate of maximal individual coverage, and the union only grows afterwards. ∎

(This is a proposition, not a measurement — but it is also measured on every grid point of Table 1, as a guard on the implementation.)

### 4.3 The comparison optimum

Two optima are reported.

* `exhaustive_optimum` — the exact optimum over the *whole* pool by enumerating all `2^m` subsets, available when the pool has `m ≤ 12` candidates.
* `restricted_optimum` — the exact optimum over the **top-`k` candidates by individual coverage** (`k = 12` here), again by exhaustive search over `2^k` subsets, with the disjointness constraint checked subset by subset.

The restricted optimum is a lower bound for the global optimum, and the greedy family may beat it (it may use candidates outside the top-`k`); both numbers are reported, and their difference is signed. On all five grid points of Table 1 the greedy family **attains** the restricted optimum (`gap = 0`).

### 4.4 Interface with the Buchstab bookkeeping

For the family returned by the optimiser, the existing interface `twinsieve.sieve_interface.buchstab_deduction` computes the coverage fraction `α = |⋃ S_i| / |L₃|` and the **conditional** factor `1 − α`. The condition is unchanged from the previous interface and is restated here because it is the single most important caveat of this paper: the factor `1 − α` multiplies the error constant **only under an assumed proportionality between the sieve error term and the `Ω = 3` contamination**. This work improves the *measurement* of `α` (from an over-counting upper bound to an exact value) and does not touch the condition.

---

## 5. Results

All figures below are produced by `python run_multibox.py --out results/multibox.json` (single process, sequential, `g = 2` throughout) and are stored verbatim in `results/multibox.json`. `p₁` is the least prime above `z`; `Σc`, `Σd`, `Σt` are the sums of the per-box coverage, of the pairwise overlaps and of the triple overlaps; "identity residual" is `|⋃ S_i| − (Σc − Σd + Σt)`.

**Table 1.** Exact multi-box coverage on the five-point grid.

| `x` | `z` | `p₁` | `|L₃|` | pool | boxes chosen | `Σc` | `Σd` | `Σt` | `|⋃ S|` | coverage `α` | best single box | gain | identity residual | greedy vs restricted optimum |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20 000 | 3 | 5 | 584 | 20 | 3 | 533 | 93 | 0 | 440 | 0.7534 | 292 | **+148** | 0 | 0 |
| 50 000 | 7 | 11 | 325 | 29 | 3 | 418 | 190 | 41 | 269 | 0.8277 | 200 | **+69** | 0 | 0 |
| 50 000 | 11 | 13 | 170 | 24 | 3 | 265 | 150 | 34 | 149 | 0.8765 | 134 | **+15** | 0 | 0 |
| 100 000 | 30 | 31 | 17 | 27 | 2 | 17 | 0 | 0 | 17 | 1.0000 | 12 | **+5** | 0 | 0 |
| 100 000 | 50 | 53 | 0 | 30 | 0 | 0 | 0 | 0 | 0 | — (vacuous, X12.0) | 0 | 0 | 0 | 0 |

Observations, in order of how much they constrain the interpretation.

1. **The identity is exact everywhere.** `identity_residual = 0` on all five points, including the two points with a non-zero triple term (`Σt = 41` and `34`). The triple term is not decorative: dropping it changes the union by 41 and 34 members respectively on those two rows.
2. **The pair count is a bad proxy for the union.** `Σc` exceeds `|⋃ S|` by 93, 149, 116, 0 and 0 members. As a fraction of `Σc` that is 17.4 %, 35.6 %, 43.8 %, 0 %, — . The over-count fraction grows with `z` on rows 1–3 (17.4 %, 35.6 %, 43.8 %) and vanishes on row 4, where the two chosen boxes are disjoint on the layer (`Σd = 0`); it is therefore **not** a monotone function of the layer size and cannot be modelled by a single constant.
3. **Multiplicity is at most 3.** The measured `max_multiplicity` never exceeds 3 on any grid point, as X12.2(b) requires; the observed values are 2, 3, 3, 1 and 0 on rows 1–5.
4. **The optimiser gains over the best single box** by `+148 / +69 / +15 / +5` members (i.e. `+50.7 %`, `+34.5 %`, `+11.2 %`, `+41.7 %` relative to the single-box coverage). The gain shrinks with `z` because the layer itself shrinks.
5. **The greedy family is optimal on the restricted pool at every point** (`gap = 0`), and the pool sizes (20, 29, 24, 27, 30) exceed the exhaustive limit of 12, so the global optimum is *not* claimed.
6. **Row 5 is a vacuity witness, not a failure.** `p₁(50)³ = 148 877 > 10⁵` ⇒ `L₃ = ∅` by X12.0. The optimiser correctly returns the empty family. This row replaces the earlier reading of a `0.0` coverage as a packing failure.

**Table 2.** The greedy families themselves (first-factor ranges are pairwise disjoint in every row).

| `x`, `z` | greedy family |
|---|---|
| 20 000, 3 | `(5,9,1280,5119)`, `(10,19,320,1279)`, `(20,24,80,319)` |
| 50 000, 7 | `(11,21,704,2815)`, `(22,43,704,2815)`, `(44,87,176,703)` |
| 50 000, 11 | `(13,25,832,3327)`, `(26,51,832,3327)`, `(52,103,208,831)` |
| 100 000, 30 | `(31,61,496,1983)`, `(62,123,496,1983)` |

---

## 6. Verification

### 6.1 What the numbers are

Every number in Table 1 is read back from `results/multibox.json`, which is produced by the CLI and is regenerated by the command in §6.4. The output file also carries, per grid point, the `nonemptiness` report of X12.0 (`p₁³`, `min_layer3`, the vacuity flag), the per-box coverage `c_i`, the pairwise overlaps `d_ij` and triple overlaps `t_ijk` individually, the candidate pool, the greedy family, the best single box, the restricted optimum and the conditional Buchstab bookkeeping.

### 6.2 What is checked and how

`tests/test_multibox.py` contains 14 tests. Each states in its docstring (a) which clause it checks, (b) where the expected value comes from — always an elementary source, never the output of the implementation under test — and (c) what a failure would mean.

The **independent re-implementation** is the point. The test file rebuilds, with plain trial division and no sieve tables, the least prime above `z`, the `Ω` labelling, the `z`-rough mask, the twin-sifted set, the representation sets of every box, and the prime-triple enumeration; it then checks the module against these. Specifically:

* the module's `Ω = 3` layer equals the independently built layer, and every element satisfies `u ≥ p₁³` (X12.0);
* the layer is empty on the vacuous grid, and the module reports `vacuous = True` there (X12.0);
* **no `Ω = 2` value is covered by two candidate boxes**, by brute-force enumeration of all representations of all `Ω = 2` layer members (X12.1);
* the three-term identity holds with residual `0`, computed on independently built representation sets (X12.2);
* **the triple term is load-bearing**: on the grid `(z, x) = (7, 50 000)`, the admissible family built by the test's own selection has `Σt = 53` (the CLI's greedy family on the same grid has `Σt = 41`), and dropping the triple term changes the union, so the order-three truncation is a sharp statement rather than a truncation (X12.2, negative test);
* the explicit prime-triple characterisation of the pairwise overlap equals the brute-force set intersection, for every pair of boxes of the family (X12.2(a));
* **the second-factor ranges are load-bearing**: deleting the two range conditions `N₁ᵢ ≤ m_j p ≤ N₂ᵢ` and `N₁ⱼ ≤ m_i p ≤ N₂ⱼ` from the characterisation strictly enlarges the set, so the explicit description is not vacuous (X12.2(a), negative test);
* the greedy family dominates the best single box, has pairwise disjoint first-factor ranges, and equals the restricted-pool optimum on the tested grids (X13);
* the result file is self-consistent (all residuals zero, all overlap characterisations identical).

The two negative tests are worth a remark on methodology. An earlier draft of the second one asserted that "the primality of the third factor is load-bearing". That premise is **false**, and the test caught it: since `u ∈ L₃` has `Ω(u) = 3` and two of its factors are already prime, the third factor is *automatically* prime, so relaxing that condition changes nothing. The test was replaced by the second-factor-range version above, whose premise does hold. The failure is recorded here rather than deleted, because it is the intended behaviour of a differential test.

### 6.3 Mutation discipline

The project convention is that a check must be able to fail: an assertion that cannot fail proves nothing. The negative tests above are the mutation-facing half of the file — each of them isolates one condition of a characterisation and requires that removing the condition changes the outcome.

### 6.4 Reproducibility

```
python run_multibox.py --out results/multibox.json      # regenerates Table 1 (≈ 12 s)
python -m pytest tests/test_multibox.py -q               # 14 passed
```

The project as a whole is verified by `python -m pytest tests/ -q` (632 passed in 964.98 s on the machine used here; the paper's own file contributes 14 of the 632); the numerical figures quoted in this paper are produced by the first command and checked by the second. Python 3.13; single process, sequential; `g = 2`; `x ≤ 10⁵`.

---

## 7. Scope and limitations

Stated explicitly, because the temptation to read more into these numbers than they support is the main risk of this kind of work.

1. **No new sieve principle.** Nothing here changes what a sieve can or cannot distinguish.
2. **No classical upper-bound constant is improved.** In particular, the factor `1 − α` does **not** lower Lichtman's `3.29956` or any other published constant. The relationship between `α` and an error constant remains a **conditional** proportionality assumption, unchanged from the previous interface.
3. **No statement about the twin prime conjecture.** The paper is about the geometry of a finite-range bookkeeping device, not about the distribution of twins.
4. **Finite grid.** `x ≤ 10⁵`, `g = 2`, five grid points, 20–30 candidates per point. The three propositions are proved (and hence not grid-dependent), but the *figures* are.
5. **No asymptotic claim.** There is no asymptotic upper bound for the coverage fraction `α`; the coverage at `z = 30` being `1.0` is a statement about 17 layer members, not about a limit.
6. **Optimality is relative.** "Greedy is optimal" is verified against the optimum of a *restricted* pool (top-12 candidates by individual coverage) on five points; the optimum over the full pool is not computed (pool sizes 20–30 ⇒ `2^m` subsets).
7. **The X12.0 vacuity boundary cuts both ways.** For `z > x^{1/3}` the interface is empty and all coverage figures there are `0`. Any use of this bookkeeping must state which side of `x^{1/3}` it operates on.
8. **Status.** Unreviewed preprint; software archive without DOI; no third-party reproduction has been performed.

---

## 8. Related work and context

* **Hardy–Littlewood (1923)** — the twin-prime conjecture and the singular series; the constant `C₂` used by the project's counting interface.
* **Selberg (1947)** and **Brun (1919/1915)** — the sieve and the twin-prime upper bound whose error constant is the natural consumer of an `Ω = 3` subtraction.
* **Chen (1978)** — the "prime or semiprime" theorem; the classical place where the odd layer (primes together with `Ω = 3` products) is handled by a parity-sensitive device.
* **Maynard–Tao (2013)** and **Polymath8b (2014)** — bounded gaps between primes; the modern route around the parity problem, and the source of the "admissible tuple" machinery that this project's `E16` closed-form criterion makes explicit.
* **Bombieri–Davenport (1966)**, **Bombieri–Friedlander–Iwaniec (1986)**, **Lichtman (2025)** — the distribution-level constants whose relation to the sifting limit the project tabulates; Lichtman's `π₂(x) ≲ 3.29956 Π(x)` is the constant this paper explicitly does **not** improve.
* **Franze (2010)**, *Sifting Limits for the Λ²Λ⁻ Sieve* (arXiv:1012.3809v1) and **Booker–Browning (2016)**, *Square-free values of reducible polynomials* (Discrete Analysis 2016:8, doi:10.2140/da.732) — the sifting-limit parameters `β₂` that fix the gap between the current sifting limit and what a twin-prime bound would need.
* **Sawin–Shusterman (2022)** — the function-field twin-prime conjecture (proved); the project uses the function domain as a laboratory where exact answers are available, and mirrors the algebraic identities across the two domains.

Two caveats about the citation list. First, it is deliberately restricted to works whose primary source the project has actually retrieved; several classical items (Chen 1966/1973, Elliott–Halberstam 1971, the exact volume and pages of BFI 1986, the Granville–Soundararajan second-order correction) are still pointers in the project's literature table and are **not** cited here, because their primary sources have not been obtained. Second, the present paper's own contribution is *not* claimed to be new literature: the propositions are elementary and their novelty status — with respect to the existing literature on bilinear boxes and Buchstab bookkeeping — has **not** been checked against primary sources; they are recorded as the project's own results pending a literature search.

---

## 9. References

**Provenance of this list.** Items 8–11 carry identifiers (doi / arXiv) that this project has actually retrieved and checked against the primary document. Items 1–7 are given in their conventional bibliographic form from the authors' standard citation data; the project has **not** re-verified their volume and page numbers against the primary sources, and they are listed for orientation, not as verified citations. No citation here is invented, and no DOI is claimed for any item that does not carry one.

1. G. H. Hardy and J. E. Littlewood, "Some problems of 'Partitio numerorum'; III: On the expression of a number as a sum of primes", *Acta Mathematica* **44** (1923), 1–70.
2. A. Selberg, "On the sieve problem", *Acta Mathematica* **75** (1947), 286–310.
3. V. Brun, "Über das Sieb von Eratosthenes", *Videnskapsselskapets Skrifter* I (1915), no. 2.
4. J.-R. Chen, "On the representation of a large even integer as the sum of a prime and the product of at most two primes", *Scientia Sinica* **21** (1978), 366–375.
5. J. Maynard, "Small gaps between primes", *Annals of Mathematics* **181** (2015), 383–413; D. H. J. Polymath, "Variants of the Selberg sieve, and bounded intervals containing many primes", *Research in the Mathematical Sciences* **1** (2014), art. 12.
6. E. Bombieri and H. Davenport, "On small differences between prime numbers", *Rendiconti del Seminario Matematico e Fisico di Milano* **35** (1966), 308–320.
7. E. Bombieri, J. Friedlander and H. Iwaniec, "Sieving to infinity", *Canadian Journal of Mathematics* **38** (1986), 633–660.
8. J. D. Lichtman, "A modification of the linear sieve, and the count of twin primes", *Algebra & Number Theory* **19** (2025), no. 1, doi:10.2140/ant.2025.19.1.
9. C. S. Franze, *Sifting Limits for the Λ²Λ⁻ Sieve*, arXiv:1012.3809v1 (2010-12-17).
10. A. Booker and T. D. Browning, "Square-free values of reducible polynomials", *Discrete Analysis* **2016**:8, doi:10.19086/da.732.
11. W. Sawin and M. Shusterman, "The Chowla and the Elliott–Halberstam conjectures for function fields", arXiv:1808.04001v2.

**Software.** Twinsieve, <https://github.com/MaoChen1980/twinsieve>. Modules used in this paper: `twinsieve/multibox.py`, `twinsieve/sieve_interface.py`, `twinsieve/operators.py`. No DOI is claimed.

---

## Appendix A. Where each number lives

| Quantity | File | Key |
|---|---|---|
| grid, coverage, identities | `results/multibox.json` | `grid[i].coverage` |
| X12.0 vacuity report | `results/multibox.json` | `grid[i].nonemptiness` |
| greedy family, best single box | `results/multibox.json` | `grid[i].greedy_family`, `grid[i].best_single_box` |
| restricted-pool optimum | `results/multibox.json` | `grid[i].restricted_optimum` |
| conditional Buchstab factor | `results/multibox.json` | `grid[i].buchstab` |
| the three propositions | `twinsieve/multibox.py` | module docstring, `admissible_conditions`, `joint_coverage`, `overlap_prime_triples` |
| optimiser | `twinsieve/multibox.py` | `greedy_family`, `exhaustive_optimum`, `restricted_optimum`, `optimize_multibox` |
| independent checks | `tests/test_multibox.py` | 14 tests |

## Appendix B. Ledger correspondence

In the project's ledger (`docs/REPORT.md` §9.1, group X) this work is recorded as **X12** (exact three-term inclusion–exclusion accounting), **X12.0** (non-emptiness / vacuity bound), **X12.1** (no `Ω = 2` double coverage), **X12.2** (prime-triple characterisation of the overlap) and **X13** (greedy multi-box optimiser). The earlier ledger entry **X11** (box packing coverage, observation level) is re-interpreted by X12.0: its `z = 50` zero is a vacuous point, not a packing failure. The interface entry **Y1** (Buchstab `Ω = 3` deduction, §9.1 group Y) is upgraded by X12: its coverage fraction `α` is now the **exact union coverage** rather than a pair-count upper bound.
