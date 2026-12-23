# The reach, the blind spot and the cost of parity-sensitive bilinear-box devices

**Twinsieve Working Group** (software project: <https://github.com/MaoChen1980/twinsieve>)

*Unreviewed preprint, submitted to a computation-number-theory / experimental-mathematics venue. No DOI, no peer review, no release tag. The software archive referenced here is a Git repository; GitHub does not mint DOIs, and none is claimed.*

---

## Abstract

The *disjoint bilinear box* is an elementary device for reading off information about the factorisation of a sieved integer: if a box `B = (M₁, M₂, N₁, N₂)` "represents" a value `u`, then `u = m·k` with `m` in the first-factor range and `k` in the second, and the shape of the box certifies a great deal about `u` — in particular, that `u` is composite and that its number of prime factors `Ω(u)` is bounded.

What has never been written down is the *semantics* of that certificate: which values can a family of admissible boxes certify at all, which values are permanently beyond reach, and what it costs to produce the certificates. This paper gives closed answers to all three, for the **entire family** of admissible boxes (not for any particular finite family).

Four propositions do the mathematical work.

* **(X14.1)** If a box of tier `t` represents a `z`-rough value `u`, then `u` is composite with an explicit prime factor `m`, `Ω(u) ≤ t+1`, and `u < p₁(z)^{t+3}`. Equivalently, in layer notation `a = Ω(u)`, the reach bound is `u < p₁(z)^{a+2}`.
* **(X14.2)** For `z`-rough `u` with `Ω(u) = a ≥ 2`, `u` is representable by a box of tier **exactly** `a−1` if and only if `u` has a prime factor `m` with `u/p₁^a < m < p₁²` and `m < √u`.
* **(X14.3)** *Guarantee zone:* `u < p₁^{a+1}` always admits a tier-`(a−1)` certificate, with the single exception of `a = 2` and `u` a prime square. *Reach bound:* `u ≥ p₁^{a+2}` never admits one. For `a = 2` the criterion is exactly `u = r·s` with `p₁ ≤ r < s < p₁²`.
* **(X14.4)** A `z`-rough value admits **no** certificate at all (it is *undecided*) if and only if it is a prime, a prime square, or a composite all of whose prime factors are `≥ p₁²`. Equivalently: `u` is reachable iff it has a prime factor `m < p₁²` with `m < √u`.

The certificate is therefore **one-sided**: the device proves compositeness and an upper bound on `Ω`, and *never* proves primality. We make this into a negative result with a precise scope (§5): a certified value and a genuine twin pair are `z`-rough in **both** coordinates, so every Brun/Selberg-type weight that depends on residue-class information alone assigns them the **same** weight — the device cannot separate them *inside* such a sieve. This is not a statement about all methods; it is a statement about weights that see only residue-class data.

We also price the device. Producing a certificate means finding a prime factor below `p₁²`; the worst case costs `π(p₁²−1)` trial divisions per survivor. The resulting operation-count ratio against a direct twin sieve run, `survivors · π(p₁²−1) / (x log log x)`, is **below 1 only for small `z`** (0.816 at `z = 7`, 0.868 at `z = 11`) and **above 1 once one enters the classical sieve region** (2.589 at `z = 31`, 5.329 at `z = 61`, 9.315 at `z = 101`, 26.829 at `z = 211`; `x = 10⁶`, `g = 2`). We also correct an earlier statement of our own: at fixed `z` the ratio **decreases** with `x`, and only along the diagonal `z ≈ x^{1/4}` does it increase. The corresponding asymptotic form `~ x^{1/2}/(log³x · log log x)` is **derived but not numerically validated** (it overestimates the measured value by a factor of ≈ 2.4 at `x = 10⁶`), so we register that statement as open and observation-level, not as a theorem.

Nothing here improves a classical upper-bound constant (including Lichtman's 3.29956), and nothing here bears on the twin prime conjecture. What the paper delivers is a precise characterisation of what the device can and cannot do, plus a reproducible implementation and test suite.

---

## 1. Introduction

### 1.1 The device

Fix `z` and let `P(z) = ∏_{q ≤ z} q`. A *twin-sifted set* is

```
U(x, z, g) = { n ≤ x : gcd(n, P(z)) = 1 and gcd(n + g, P(z)) = 1 },
```

the integers surviving the elementary sieve by all primes `q ≤ z`: **both** `n` and `n+g` are `z`-rough. (For `g` even this is the classical twin sifting condition; it is *not* expressible as a condition on `n(n+g)` alone, since `n(n+g)` is then always even.) The implementation is `twinsieve/sieve_interface.twin_sifted_set`.

A *bilinear box* is a rectangle of factor ranges `(M₁, M₂) × (N₁, N₂)`: the box **represents** `u` if `u = m·k` with `M₁ ≤ m ≤ M₂` and `N₁ ≤ k ≤ N₂`.

The **disjoint bilinear box** (our X-line, `twinsieve/operators.py`) is a box with a stronger geometry, given in terms of `p₁ = p₁(z)`, the least prime exceeding `z`:

| condition | statement |
|---|---|
| `C1` | `M₁ ≥ 2` |
| `C2` | `M₂ < N₁` (the factor ranges are disjoint, so the first factor of a representation is well defined) |
| `C3` | `M₂ < p₁²` (every first factor is necessarily prime) |
| `C4` | `N₂ < p₁^{t+1}`, where `t = tier(z, N₂) := min{ t ≥ 1 : N₂ < p₁^{t+1} }` |

The **tier** `t` is the geometric scale of the box: a box of tier `t` represents values whose second factor is below the `p₁^{t+1}` level, i.e. values with at most `t` prime factors in the second factor.

### 1.2 Three questions that were left open

The X-line already delivers a multiplicity-layer theorem (`X6`/`X7`: a value represented by two disjoint boxes has `3 ≤ Ω(u) ≤ t+1`). But three questions were never answered, and they are the questions a practitioner actually has:

1. **What does a single certificate mean?** Representing `u` by a box yields a *factorisation certificate* for `u`. Its semantic content — what is certified, what is not — was never written down.
2. **Which values are reachable?** The set of certifiable values is the union over the whole admissible family; without a closed characterisation one cannot use the device for anything.
3. **What does it cost?** Producing a certificate requires finding a prime factor below `p₁²`. Is that cheaper or more expensive than simply running the sieve? Unanswered.

This paper answers all three for the entire admissible family, and adds a fourth conclusion that the earlier literature of the device (our own included) had left implicit.

### 1.3 The fourth question: can the device help a sieve?

A device that certifies compositeness is useful only if it separates what the sieve over-counts from what it must keep. Our own motivation was Buchstab/Chen-type bookkeeping: the `Ω = 3` products contaminate the odd layer, and a subtraction term removes them.

But there is a structural obstruction, and it is worth stating precisely because it is easy to believe the opposite. A certified value `u` and a genuine twin pair `(p, p+2)` are `z`-rough **in both coordinates**. Any weight that depends only on residue-class information — which is what a Brun/Selberg-type upper-bound sieve uses — gives them the same weight. Hence the device cannot separate them inside such a sieve, **no matter how many boxes are used and no matter how the family is optimised**. This is a limitation of the *weight class*, not of the device's cleverness; it is stated with that scope in §5.

### 1.4 Contributions

* Four propositions with proofs: the certificate semantics (X14.1), the exact characterisation of certifiable values (X14.2), the guarantee zone and reach bound (X14.3), and the exact characterisation of the blind spot (X14.4) — §3.
* A scoped negative result: no residue-class-only sieve weight can use the device to separate certified composites from twin pairs — §5.
* A cost model (X14.5, an operation-count estimate, explicitly **not** a complexity theorem) and a measured cost trend (X14.6, **observation level**, with its asymptotic form derived but not validated) — §6.
* A reproducible implementation (`twinsieve/leverage.py`, `run_leverage.py`, `tests/test_leverage.py`, 19 tests) with an independent trial-division oracle and machine-checked propositions — §7–§8.
* An explicit statement of what the paper does **not** do — §9.

---

## 2. Notation

* `p₁ = p₁(z)`: the least prime exceeding `z`.
* `tier(z, N₂) = min{ t ≥ 1 : N₂ < p₁^{t+1} }`.
* `Ω(u)`: number of prime factors of `u`, counted with multiplicity.
* `z`-rough: no prime `≤ z` divides `u`.
* **Admissible box** `B = (M₁, M₂, N₁, N₂)`: satisfies `C1`–`C4` above.
* `B` **represents** `u` if `u = m·k` with `m ∈ [M₁, M₂]`, `k ∈ [N₁, N₂]`.
* **Layer notation** `a = Ω(u)`; a *tier-`(a−1)`* box is one whose tier is exactly `a−1`.
* `√x` denotes the real square root; `π(y)` the prime-counting function.

Throughout, `u` is assumed `z`-rough and `Ω(u) ≥ 2` unless stated otherwise; a `z`-rough value with `Ω(u) = 1` is a prime and is handled separately in X14.4.

---

## 3. Propositions

### 3.1 Certificate semantics (X14.1)

**Proposition X14.1.** Let `B` be an admissible box of tier `t` that represents a `z`-rough value `u = m·k`, with `m` in the first-factor range and `k` in the second-factor range. Then

* **(i)** `u` is composite and `m` is an explicit prime factor of `u`;
* **(ii)** `Ω(u) ≤ t+1`;
* **(iii)** `u < p₁^{t+3}`; equivalently, in layer notation (`t = a−1`) the reach bound is `u < p₁^{a+2}`.

**Proof.** (i) By `C3`, `m ≤ M₂ < p₁²`. Since `m` is `z`-rough, it cannot have two distinct prime factors (the smaller would be `< p₁`). Hence `m` is prime. As `u = m·k` with `k ≥ 2`, `u` is composite.

(ii) By `C4`, `k ≤ N₂ < p₁^{t+1}`. Every prime factor of `k` is `≥ p₁` (`k` is `z`-rough), so `Ω(k) ≤ t`. Therefore `Ω(u) = 1 + Ω(k) ≤ t+1`.

(iii) `u = m·k ≤ M₂·N₂ < p₁²·p₁^{t+1} = p₁^{t+3}`. Substituting `t = a−1` gives `u < p₁^{a+2}`. ∎

**The certificate is one-sided.** The device proves compositeness and an *upper* bound on `Ω`; it never proves primality. This is not a defect of the proof but a structural property, and it is the source of the limitation in §5.

### 3.2 Which values are certifiable (X14.2)

**Proposition X14.2.** Let `u` be `z`-rough with `Ω(u) = a ≥ 2`. Then `u` is represented by some admissible box of tier **exactly** `a−1` if and only if `u` has a prime factor `m` with

```
u / p₁^a  <  m  <  p₁²      and      m  <  √u .
```

**Proof (⇐).** Let `m` be such a prime factor and put `k = u/m`. Take the box `B = (2, m, m+1, k)`.

* `C1`: `M₁ = 2 ≥ 2`. ✓
* `C3`: `M₂ = m < p₁²`. ✓
* `C2`: `M₂ = m < N₁ = m+1`. ✓
* `C4`: from `m > u/p₁^a` we get `k = u/m < p₁^a = p₁^{t+1}` with `t = a−1`. ✓
* **Representation**: `m ∈ [2, m]` ✓; and `k ≥ N₁ = m+1` follows from `m < √u`, i.e. `m < u/m = k`. ✓
* **Tier is exactly `a−1`**: `Ω(k) = a−1`, and `k` is `z`-rough so `k ≥ p₁^{a−1}`; combined with `k < p₁^a` this gives `tier(z, k) = a−1`. ✓

**Proof (⇒).** Let an admissible box of tier `t = a−1` represent `u = m·k`.

* `m ≤ M₂ < p₁²` by `C3`. ✓
* `C2` gives `M₂ < N₁ ≤ k`, and `m ≤ M₂`, hence `m < k = u/m`, i.e. `m < √u`. ✓
* `C4` gives `k ≤ N₂ < p₁^{t+1} = p₁^a`, hence `u/m < p₁^a`, i.e. `m > u/p₁^a`. ✓

∎

### 3.3 Guarantee zone and reach bound (X14.3)

**Proposition X14.3.** Let `u` be `z`-rough with `Ω(u) = a ≥ 2`.

* **(i) Guarantee zone.** If `u < p₁^{a+1}`, then `u` **always** admits a tier-`(a−1)` certificate, with the **single exception** of `a = 2` and `u` a prime square.
* **(ii) Reach bound.** If `u ≥ p₁^{a+2}`, then `u` **never** admits a tier-`(a−1)` certificate.
* For `a = 2` the criterion is exactly: `u = r·s` with `r, s` prime and `p₁ ≤ r < s < p₁²`.

**Proof (i).** Let `m` be the least prime factor of `u`. Since `Ω(u) = a`, we have `m^a ≤ u < p₁^{a+1}`, so `m < p₁^{(a+1)/a} ≤ p₁^{3/2} < p₁²`. ✓ (And `m ≥ p₁` because `u` is `z`-rough.) From `u < p₁^{a+1}` we get `u/p₁^a < p₁ ≤ m`, so `m > u/p₁^a`. ✓ Finally `m ≤ u^{1/a} ≤ u^{1/2}`, with equality only when `a = 2` and `u = m²` — **exactly the exception**; otherwise `m < √u`. ✓ All three conditions of X14.2 hold.

**Proof (ii).** If `u ≥ p₁^{a+2}` and a tier-`(a−1)` certificate existed, then by X14.2 some prime factor `m` would satisfy `m > u/p₁^a ≥ p₁²` and `m < p₁²`, a contradiction. ∎

**A remark on the `a = 2` criterion.** It is *not* "`u < p₁³`". By X14.2 the layer-2 condition is `r > u/p₁² = rs/p₁²`, i.e. `s < p₁²`: the **large** prime factor must itself lie below `p₁²`. This is exactly why the measured certification share in layer 2 is far below 1 (§7.3) — a property of the arithmetic, not a failure of the search.

### 3.4 The blind spot (X14.4)

**Proposition X14.4.** A `z`-rough value `u` is admitted by **no** admissible box whatsoever (we call such a value *undecided*) if and only if

```
u is a prime   or   u is a prime square   or   every prime factor of u is ≥ p₁²
```

(the third alternative is only meaningful for composites; primes and prime squares are listed separately).

Equivalently: `u` is reachable if and only if it has a prime factor `m` with `m < p₁²` **and** `m < √u`.

**Proof.** First, the reachability criterion. (⇒) A representing box gives `m ≤ M₂ < p₁²` (`C3`) and `m < k = u/m` (`C2`), i.e. `m < √u`. (⇐) Given such an `m`, let `k = u/m` and take `B = (2, m, m+1, k)`. `C1`, `C2`, `C3` hold as in X14.2; `C4` holds automatically with `t = tier(z, k)` by the definition of tier; and `k ≥ m+1` follows from `m < √u`. ✓

Now classify `z`-rough `u`:

* `u` prime: its only prime factor is `u` itself, and `u ≮ √u` ⇒ unreachable. ✓
* `u = r²` with `r` prime: its only prime factor is `r = √u`, which fails the strict inequality ⇒ unreachable. ✓
* `u` composite, not a prime square, every prime factor `≥ p₁²`: fails `m < p₁²` ⇒ unreachable. ✓
* Conversely, `u` composite, not a prime square, with a prime factor `r < p₁²`: take the least prime factor `r`; then `r ≤ u^{1/a} ≤ √u`, with equality only when `a = 2` and `u = r²` (excluded) ⇒ `r < √u` ⇒ **reachable**. ✓

∎

**A structural simplification at `g = 2`, and why it is not universal.** For `p > 3` one has `p² + 2 ≡ 0 (mod 3)`, so `p²` never enters the twin-sifted set at `z ≥ 3`; it can only occur on the `n+2` side. This is an effect of the fixed gap, not a general property: at `g = 6` the numbers `3721 = 61²` and `3727` are both prime and `3727` has no prime factor `≤ 31`, so `3721` is a genuine, uncertifiable prime square sitting in a twin pair. This load-bearing negative example is machine-checked (`tests/test_leverage.py::test_X14_4_prime_square_is_the_load_bearing_negative_example`).

### 3.5 The blind spot is where the odd layer lives

For a twin sieve, the *odd* layer consists of values with an odd number of prime factors. By X14.4 the device certifies a value only when it is composite with a small prime factor; the values it can never certify are primes, prime squares, and composites all of whose prime factors are `≥ p₁²`. In the range relevant to a twin sieve the unreachable composite values are essentially `Ω = 2` values whose large prime factor is `≥ p₁²` — precisely the semiprimes that the Buchstab/Chen bookkeeping is about. So the device's blind spot is not an incidental gap; it coincides with the region the device was hoped to help with. §5 turns this into a precise statement.

---

## 4. Summary of the reach picture

| statement | content | status |
|---|---|---|
| X14.1 | certificate semantics: composite + explicit prime factor + `Ω(u) ≤ t+1` + `u < p₁^{t+3}` (`u < p₁^{a+2}`); one-sided | theorem |
| X14.2 | tier-`(a−1)` certificate ⟺ ∃ prime factor `m` with `u/p₁^a < m < p₁²` and `m < √u` | theorem |
| X14.3 | guarantee zone `u < p₁^{a+1}` (except `a = 2` prime squares); reach bound `u ≥ p₁^{a+2}` | theorem |
| X14.4 | blind spot = primes ∪ prime squares ∪ composites with all prime factors `≥ p₁²` | theorem |
| X14.5 | cost model `ratio = survivors · π(p₁²−1) / (x log log x)`; below 1 only for small `z` | operation-count estimate |
| X14.6 | fixed `z`: ratio decreasing in `x`; diagonal `z ≈ x^{1/4}`: increasing | **observation level** |

---

## 5. A scoped negative result: the device cannot separate inside a residue-class sieve

This is the paper's central negative conclusion and the direct answer to "can this help a sieve?".

Let `u` be a certified value and let `(p, p+2)` be a genuine twin pair. Then `u` and `p` are `z`-rough, and `u` and `p+2` are `z`-rough as well, because the certification is applied inside the twin-sifted set. Hence:

> **Any weight that depends only on residue-class information assigns the same weight to a certified value and to a genuine twin pair. The device cannot separate them inside such a sieve — no matter how many boxes are used, nor how the box family is optimised.**

**Scope of the statement.** This is a statement about the *weight class*, not about all methods. Any device that injects information beyond residue-class data — a genuine primality test, or an extra multiplicative-structural operator — falls outside it. Our own X4 operator (the representation multiplicity `ν_B(u)`) is such a device, and its theorems are likewise one-sided (they lock `Ω`, never primality).

---

## 6. Cost

### 6.1 The model (X14.5)

Producing a certificate for one value means finding a prime factor below `p₁²`; in the worst case this costs `π(p₁²−1)` trial divisions. Classifying all survivors once therefore has the operation-count estimate

```
total   = survivors · π(p₁² − 1)
direct  = x · log log x        (the classical order of magnitude for one twin-sieve run)
ratio   = total / direct
```

**This is an operation count, not a complexity theorem**: it counts trial divisions only, ignoring the sieve's own bookkeeping, parallelism, and segmented optimisation.

### 6.2 Measured ratios

`x = 10⁶`, `g = 2`, single process; `results/leverage.json`.

| z | p₁ | β = log x / log p₁ | survivors | twin pairs | contamination | certified | cert/surv | π(p₁²−1) | total | direct | **ratio** |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 11 | 5.762 | 71,427 | 8,167 | 63,260 | 1,337 | 0.018718 | 30 | 2,142,810 | 2,625,792 | **0.816062** |
| 11 | 13 | 5.386 | 58,439 | 8,166 | 50,273 | 1,393 | 0.023837 | 39 | 2,279,121 | 2,625,792 | **0.867975** |
| 31 | 37 | 3.826 | 31,047 | 8,164 | 22,883 | 4,932 | 0.158856 | 219 | 6,799,293 | 2,625,792 | **2.589426** |
| 61 | 67 | 3.286 | 22,975 | 8,162 | 14,813 | 7,175 | 0.312296 | 609 | 13,991,775 | 2,625,792 | **5.328592** |
| 101 | 103 | 2.981 | 18,902 | 8,160 | 10,742 | 6,549 | 0.346471 | 1,294 | 24,459,188 | 2,625,792 | **9.314976** |
| 211 | 223 | 2.555 | 13,797 | 8,154 | 5,643 | 3,229 | 0.234036 | 5,106 | 70,447,482 | 2,625,792 | **26.829042** |

The ratio is **below 1 only for small `z`** (0.816 at `z = 7`, 0.868 at `z = 11`) and **above 1 once one enters the classical sieve region** (2.589 at `z = 31` up to 26.829 at `z = 211`). The device is cheaper than a direct sieve run only in a regime where it certifies very little (1.9 % of survivors at `z = 7`). It is not a shortcut in any sense.

### 6.3 Cost trend (X14.6, observation level)

Eight-point ladder, `x ∈ {10⁵, 10⁶}` × `z ∈ {7, 11, 17, 31}`:

| z | p₁ | survivors @10⁵ | survivors @10⁶ | ratio @10⁵ | ratio @10⁶ | direction |
|---|---|---|---|---|---|---|
| 7 | 11 | 7,143 | 71,427 | 0.876990 | 0.816062 | decreasing |
| 11 | 13 | 5,846 | 58,439 | 0.933075 | 0.867975 | decreasing |
| 17 | 19 | 4,365 | 43,627 | 1.286203 | 1.196265 | decreasing |
| 31 | 37 | 3,118 | 31,047 | 2.794558 | 2.589426 | decreasing |

Along the diagonal `z ≈ x^{1/4}`: `(10⁵, 17) → 1.286203` and `(10⁶, 31) → 2.589426`, i.e. **increasing**.

**Mechanism.** At fixed `z` the numerator's `survivors` factor decays like `~ x/log²x` while the denominator grows like `~x`, so the ratio decreases. Along the diagonal, `z` grows with `x` and `π(p₁²) ~ p₁²/2 ~ x^{1/2}` lifts the numerator, so the ratio increases.

**Asymptotic form and its calibration status.** From that mechanism one can *derive* a diagonal order of magnitude `~ x^{1/2}/(log³x · log log x)` (with a signed constant). **This asymptotic form is derived, not numerically validated**: at `x = 10⁶`, `z ≈ x^{1/4}`, it overestimates the measured ratio by a factor of ≈ 2.4 (derived ≈ 6.1 vs measured 2.589). We therefore register X14.6 as **open / observation level** and do not state it as a proved asymptotic law.

> **Correction to an earlier statement of our own.** An earlier version of our notes stated "the device is never a shortcut and its cost grows with `x`". The present measurement **refutes the second half**: at fixed `z` the ratio *decreases* with `x`; only along the diagonal does it increase. The corrected statement is the one recorded above (old → new is logged as C-33 in our project report).

### 6.4 Layer-by-layer capture

`a` = layer, `t` = tier, `L` = survivors in the layer, `C` = certified in the layer, `share` = `C/L`; `x = 10⁶`:

| z | a = 2 | a = 3 | a = 4 | a = 5 |
|---|---|---|---|---|
| 7 | L 33,938 / C 103 / 0.0030 | L 11,729 / C 459 / 0.0391 | L 1,204 / C 740 / 0.6146 | L 35 / C 35 / 1.0 |
| 11 | L 28,094 / C 162 / 0.0058 | L 7,799 / C 790 / 0.1013 | L 484 / C 437 / 0.9029 | L 4 / C 4 / 1.0 |
| 31 | L 14,093 / C 3,911 / 0.2775 | L 1,021 / C 1,021 / 1.0 | — | — |
| 61 | L 9,241 / C 7,077 / 0.7658 | L 98 / C 98 / 1.0 | — | — |
| 101 | L 6,549 / C 6,549 / 1.0 | — | — | — |
| 211 | L 3,229 / C 3,229 / 1.0 | — | — | — |

Reading: the larger the layer `a`, the more completely the guarantee zone of X14.3 covers it (from `z = 31` layer 3 is 100 % certified; from `z ≥ 101` layer 2 is too). The low share in layer 2 is the `a = 2` criterion of X14.3 (the large prime factor must be `< p₁²`), not a failure of the search.

### 6.5 Blind spot, measured

`x = 10⁶`; `coord1` = the `n` side, `coord2` = the `n+2` side:

| z | coord1 primes | coord1 certified composites | coord1 prime squares | coord1 `p₁²`-coarse composites | coord2 prime squares | twin pairs | pairs judged composite | pairs with an undecided member |
|---|---|---|---|---|---|---|---|---|
| 7 | 24,521 | 35,474 | 0 | 11,432 | 109 | 8,167 | 53,909 | 9,351 |
| 11 | 22,058 | 28,234 | 0 | 8,147 | 109 | 8,166 | 43,162 | 7,111 |
| 31 | 15,933 | 15,114 | 0 | 0 | 79 | 8,164 | 22,838 | 45 |
| 61 | 13,636 | 9,339 | 0 | 0 | 66 | 8,162 | 14,772 | 41 |
| 101 | 12,353 | 6,549 | 0 | 0 | 54 | 8,160 | 10,703 | 39 |
| 211 | 10,568 | 3,229 | 0 | 0 | 38 | 8,154 | 5,612 | 31 |

Two **finite-range effects** that must not be extrapolated: (i) the `p₁²`-coarse composite column is non-zero only at `z = 7, 11` — for `z ≥ 31` we have `p₁² ≥ 1369`, far below `x`, so composites with *all* prime factors `≥ p₁²` are almost nonexistent; (ii) the `coord1` prime-square column is identically 0 because of the `mod 3` effect at `g = 2` (§3.4), not because prime squares are certifiable.

---

## 7. Implementation and machine verification

### 7.1 Assets

| asset | content |
|---|---|
| `twinsieve/leverage.py` | the propositions and the measurement routines (public API: `least_prime_above`, `twin_sifted`, `prime_divisors`, `device_certificate`, `certified_layer`, `undecided_profile`, `cost_estimate`, `cost_series`, `leverage_report`, `phase_map`, `verify_against_boxes`) |
| `run_leverage.py` | CLI entry point (`--out results/leverage.json`, `--quick`) |
| `tests/test_leverage.py` | 19 tests; each test documents the clause it checks, the origin of its expected value, its scope, and what a failure would mean |
| `results/leverage.json` | machine-readable grid, cost trend, totals and per-clause claims |

### 7.2 Verification discipline

* **Independent oracle.** The prime-factor routine used to classify coordinates is a self-contained trial-division implementation, independent of the sieve interface; the twin-sifted set is cross-checked pointwise against `twinsieve/sieve_interface.twin_sifted_set` and the leftover profile's `m11`.
* **Expectation values from outside the implementation.** The propositions' expected values are the closed-form statements of §3, not the output of the code under test; the grid figures in §6 are read back from `results/leverage.json`.
* **A correction found by cross-check.** An earlier draft of the twin-sifted routine omitted the sieving by 2 and 3, which inflated the reported twin count (10,745 instead of the true 8,164 at `x = 10⁶, z = 31`); the cross-check against the leftover profile exposed it. We record the failure because it is instructive: the oracle can be wrong, and a discrepancy must first be triaged as *product defect vs. test-oracle defect vs. environment*, never retried blindly.
* **Range.** All measurements are on `x ≤ 10⁶`, `z ≤ 211`, `g` even, single process.

### 7.3 Reproduction

```
cd /e/claude/twinsieve
python run_leverage.py --out results/leverage.json
python -m pytest tests/test_leverage.py -q        # 19 tests
```

---

## 8. Related work and internal context

* The disjoint bilinear box and its multiplicity theorem (`ν_B`, `X6`/`X7`) are our X-line; see our project report `docs/REPORT.md` §2.20.
* The Buchstab-side accounting interface (`Y1`) and the multi-box coverage optimiser (`X12`/`X13`) are our Y-line and X-multi-box side; see `docs/REPORT.md` §2.21–§2.22 and our companion note `docs/papers/multibox-buchstab-optimizer.md`.
* Classical upper-bound sieve constants (Brun, Selberg, Buchstab, and the modern refinement by Lichtman) are unaffected by anything in this paper.

We deliberately do **not** cite literature we have not consulted in first hand; the classical sieve facts used above (the twin-sifted condition, the `Ω`-layer interpretation, the Buchstab/Chen setting) are standard and are stated here in the form we use them.

---

## 9. What this paper does not do

* It does **not** improve any classical upper-bound constant, including Lichtman's 3.29956.
* It does **not** introduce a new sieve principle; the conditional factor `1 − α` in our Buchstab-side bookkeeping remains **conditional**.
* It does **not** bear on the twin prime conjecture, in either direction; it neither proves nor disproves it.
* It does **not** give an asymptotic law for the cost ratio; X14.6 is observation level and its derived asymptotic form is unvalidated (§6.3).
* X14.5 is an **operation-count estimate**, not a complexity theorem.
* All measurements are **finite-grid** (`x ≤ 10⁶`, `z ≤ 211`); we make no asymptotic claims from them.
* The archive is unreviewed, untagged, and carries no DOI.

---

## 10. References to our own artefacts

* `docs/REPORT.md` §2.23 — the full in-repository write-up of §3–§6, with the complete data tables and the ledger entries X14, X14.1–X14.6.
* `docs/papers/multibox-buchstab-optimizer.md` — companion note on exact multi-box coverage accounting and the Buchstab-side optimiser.
* `docs/REPRODUCE.md` — one-command reproduction and SHA-256 fingerprints of all `results/*.json`.
* <https://github.com/MaoChen1980/twinsieve> — public repository (no DOI, no release tag, no peer review).
