# A perturbation calculus for the singular series of admissible tuples

**Mao Chen** (Twinsieve Working Group; software project: <https://github.com/MaoChen1980/twinsieve>)

**Keywords:** singular series; admissible tuple; prime k-tuple; Hardy–Littlewood constant; dilation; Mertens' theorem; CRT construction

**2010 Mathematics Subject Classification:** 11N37 (distribution of primes in residue classes); 11N05 (distribution of primes); 11A41 (elementary number theory); 11B75 (combinatorial number theory)

**Status:** unreviewed preprint in submission-ready format (INTEGERS / Acta Arith. short-note style). No DOI, no peer review. Companion round reports: docs/ROUND48–ROUND52 (Chinese, with verbatim referee verdicts).

---

## Abstract

For an admissible tuple H (a finite set of integers avoiding a full residue class modulo every prime), let

𝔖(H) = ∏_q (1 − ν_q(H)/q)·(1 − 1/q)^{−k},   k = |H|,

be its singular series, where ν_q(H) is the number of residue classes occupied by H modulo the prime q. We develop a perturbation calculus for 𝔖 under the two basic growth operations on tuples — **adding one element** and **dilation** — and settle the monotonicity and range questions it raises. The results are eight elementary, entirely deductive theorems, each line re-derived by an independent adversarial referee:

1. **Perturbation ratio.** For a₀ ∉ H with H⁺ = H ∪ {a₀} admissible, 𝔖(H⁺)/𝔖(H) factors prime-by-prime into collision gains q/(q−1) > 1 and new-class losses 1 − ν/((q−1)(q−ν)) < 1, with the first-order 1/q term cancelling identically. For k = 1 the formula reproduces the classical gap formula 2C₂·∏(p−1)/(p−2) exactly — a built-in symbolic verification against the Hardy–Littlewood constant C₂ (OEIS A005597).
2. **Dilation law.** 𝔖(mH)/𝔖(H) = ∏_{q | m} (1−1/q)/(1−ν_q/q) ≥ 1, with equality iff rad(m) divides the offset gcd g(H): dilation is the widening direction that never loses.
3. **Non-monotonicity.** There exist admissible H ⊊ H⁺ = H ∪ {0} with 𝔖(H⁺)/𝔖(H) = 2^{2−π(Y)}·e^{O(1)}·log Y → 0 — admissible superset extension can drive the singular series arbitrarily close to zero (CRT class assignment + Dirichlet primes; the counterexample was constructed by the referee, overturning the authors' initial open classification).
4. **Two-sided unboundedness.** For fixed H the insertion ratios are unbounded above (CRT collision family a₀ = a₁ + t·W_Y, Mertens asymptotics); the infimum 0 holds in the existential-pair sense (|H| → ∞), while for fixed H every insertion is bounded below by an explicit positive floor.
5. **Collision domination.** Collisions strictly dominate fresh classes term by term; the optimal family is the CRT collision set on the smallest primes (gain ≥ e^γ·log M).
6. **Explicit floor.** For fixed H every admissible insertion satisfies 𝔖(H⁺)/𝔖(H) ≥ floor′(H) > 0 — a computable product over the must-collide set, small primes, and a convergent tail (the first stated truncation was falsified by the referee's counterexample ({0,2}, 6) and repaired).
7. **Width-for-series achievability.** Gains ≍ e^γ·log Y are attainable at span cost ≍ exp((1+o(1))·Y).
8. **Matching exchange law.** The attainable gain from one insertion in span S is e^γ·log log S·(1+o(1)) — achievable (7) and optimal (8), sharp already for k = 1 at g = W_Y.
9. **Dual-books equilibrium, first decidable case (Gaussian family).** With the dual term count `N_D = N(ξ_0/D)` given by the GL(2) Weyl law (β = 2) and penalty `D^α` (`α = 3/2` L² book, `α = 2` sup book): in the Weyl region the equilibrium product behaves like `D^{α−2}` — the L² book decreases like `D^{−1/2}` (term-count gain beats derivative penalty), the sup book ties at a constant; beyond the spectral saturation threshold `D_1 = ξ_0/√λ_1` the product equals `D^α` and is strictly increasing (widening harmful), with the equilibrium point in the crossover region left open. The first draft's `D→∞` criterion was falsified by an independent referee (cutoff back-substitution failure + asymptotic-direction misalignment) and repaired here; a large-λ asymptotic may not be evaluated at λ→0.

Novelty: multi-route referee searches (arXiv, general web, full-text extractions; the Hensley–Richards direction compared pointwise) found no published statement of these theorems in general form; the k = 1 special case of Theorem 1 is the classical gap formula. A folklore-risk footnote applies: MathSciNet full text was not searched.

The singular series is the conjectural main-term coefficient of prime-tuple counts; the calculus concerns its exact algebraic structure and makes no claim toward proving or disproving the twin prime conjecture.

---

## 1. Setup

A finite non-empty set H = {a₁, …, a_k} of integers is *admissible* if ν_q(H) := |H mod q| < q for every prime q. The singular series

𝔖(H) = ∏_q (1 − ν_q(H)/q)·(1 − 1/q)^{−k}

converges for admissible H. The offset gcd is g(H) = gcd{a − a′ : a, a′ ∈ H}. Two classical anchors used for verification: 𝔖({0}) = 1, and for even g,

𝔖({0, g}) = 2C₂·∏_{p | g, p > 2} (p−1)/(p−2),  C₂ = ∏_{p > 2} (1 − 2/p)/(1 − 1/p)² = ∏_{p > 2}(1 − 1/(p−1)²) ≈ 0.6601618 (OEIS A005597; the twinsieve B-line recomputes C₂ to 15 decimals from first principles).

## 2. Theorem 1 — the perturbation ratio

*Proof.* At each prime the local factor of 𝔖(H⁺)/𝔖(H) is (q/(q−1))·(1 − ν_q(H⁺)/q)/(1 − ν_q(H)/q). Three cases: (G) a₀ ≡ aᵢ (mod q) for some i — then ν_q(H⁺) = ν_q(H) and the local factor is q/(q−1); (L) a₀ avoids all occupied classes and ν_q(H) ≥ 1 — then ν_q(H⁺) = ν_q(H) + 1 and the local factor is q(q − ν − 1)/((q−1)(q−ν)) = 1 − ν/((q−1)(q−ν)) < 1, where the equality is exact: the denominator expands to q² − qν − q + ν and the numerator to q² − qν − q, a difference of exactly ν (the first-order 1/q coefficient cancels identically: −(ν+1) + 1 + ν = 0). Case (N) (ν = 0, H = ∅) is vacuous for k ≥ 1. The (L)-factors are 1 + O(1/q²) uniformly — since ν_q(H) ≤ k, the factor is ≤ 1 − k/((q−1)(q−k)) for q > k — so the second product converges absolutely; the first runs over the finitely many prime divisors of gcd(a₀ − H). ∎

**Consistency check (k = 1).** H = {0}, a₀ = g even: collision only at q = 2 (gain 2); new-class losses at every odd prime (ν = 1): q(q−2)/(q−1)²; divisor-gains at odd p | g: p/(p−1). Assembling:

𝔖({0,g}) = 2·∏_{p>2} p(p−2)/(p−1)² · ∏_{p | g, p>2} [(p/(p−1))·((p−1)²/(p(p−2)))] = 2C₂·∏_{p | g, p>2} (p−1)/(p−2),

which is the classical gap formula verbatim. For odd g the local factor at q = 2 vanishes (ν⁺ = 2 = q): 𝔖 = 0 — the analytic signature of inadmissibility (one of n, n+g is even). ∎

## 3. Theorem 2 — dilation

The map x ↦ mx on Z/qZ has kernel of size gcd(m, q) and its collision relation is q | m(a−a′) ⟺ (q/gcd(m,q)) | (a−a′); hence ν_q(mH) = ν_{q/gcd(m,q)}(H). For q ∤ m this equals ν_q(H) (neutral); for q | m it equals 1 (all elements collapse to the zero class), giving the local ratio (1 − 1/q)/(1 − ν_q(H)/q) ≥ 1, with equality iff q | g(H). ∎

**Corollary (M2c correspondence).** The width-gain decomposition of the twinsieve M2c line — widening tail factors ≥ 1, and the one-exception classification ν_q = 1 ⟺ q | g(H) — is Theorem 2 restricted to dilation. Consistency instances: m = 2, H = {0,2} gives 𝔖({0,4}) = 𝔖({0,2}) (even gaps without odd divisors share the series); m = 3, H = {0,2} gives 𝔖({0,6}) = 2𝔖({0,2}) = 4C₂, matching the classical gap-6 constant.

## 4. Theorem 3 — non-monotonicity under superset extension (referee's construction)

**Theorem.** For every Y ≥ 3 there exist admissible tuples H ⊊ H⁺ = H ∪ {0} with

𝔖(H⁺)/𝔖(H) = 2^{2−π(Y)}·e^{O(1)}·log Y.

In particular 𝔖(H⁺)/𝔖(H) → 0 along the construction: the singular series is not monotone under admissible superset extension.

*Construction.* Let K = p_Y − 1, where p_Y is the largest prime ≤ Y. By CRT on the odd primes q ≤ Y, choose K integers a₁, …, a_K such that for each odd prime q ≤ Y the set {a₁, …, a_K} mod q occupies exactly the classes {1, …, q} \ {0, c_q} for a prescribed c_q ∈ {1, …, q−1} (possible since K ≥ q − 2). Then impose, again by CRT with modulus W = ∏_{q ≤ Y²} q, that each a_j = −2m_j with m_j ≡ 1 (mod q) for every prime Y < q ≤ Y² and m_j prime in the prescribed class (Dirichlet). Set H = {a₁, …, a_K}, H⁺ = H ∪ {0}.

*Local accounting.* At q = 2: all entries even (m_j ≡ 1 mod odd q, a_j = −2m_j; and the CRT classes were chosen even-compatible), ν₂(H) = 1, and 0 lands on the occupied class — collision gain q/(q−1) = 2. At an odd prime q ≤ Y: H occupies q − 2 classes, 0 is a fresh class (the construction excluded it), so ν_q(H⁺) = q − 1 and the new-class loss factor is 1 − (q−2)/((q−1)·1) = q/(2(q−1)). At Y < q ≤ Y²: all a_j ≡ −2 (mod q), so ν_q(H) = 1, 0 is fresh, ν_q(H⁺) = 2: loss factor 1 − 1/((q−1)(q−2)) — a product over (Y, Y²] that is bounded between absolute constants. At q > Y²: all entries distinct (ν = K = Y−1, ν⁺ = Y), loss factor 1 − O(K/q²) — product 1 + o(1) relative to the Mertens-scale gains. Assembling:

ratio = 2 × ∏_{2 < q ≤ Y} q/(2(q−1)) × O(1) = 2^{1−π_odd(Y)}·e^{γ log Y + O(1)} × O(1) = 2^{2−π(Y)}·e^{O(1)}·log Y → 0,

by Mertens' theorem ∏_{q ≤ Y} q/(q−1) = e^γ log Y + O(1). ∎

*Small-scale consistency check (referee-verified).* For Y at the low end the gains dominate: e.g. H = {16, 22, 28}, H⁺ = {0, 16, 22, 28} gives R = (77/64)·∏_{q ≥ 13}(1 − 3/((q−1)(q−3))) ≈ 1.10 > 1 — consistent with the general scaling; the ratio crosses below 1 only once π(Y) grows.

**Consequences for weight construction.** In sieve-optimization practice (Maynard–Tao tuple growth), Theorem 3 shows that careless superset growth can silently destroy the singular series — the ratio has no positive lower bound over admissible one-point extensions — while Theorem 2 shows dilation never loses. The safe widening direction is dilation; arbitrary supersets require the per-prime accounting of Theorem 1.

## 5. Two-sided unboundedness and optimal insertion

**Theorem 4 (two-sided unboundedness).** For every admissible k-tuple H (k ≥ 1):
(i) **sup = ∞.** For Y ≥ k+1 let W_Y = ∏_{q ≤ Y} q and set a₀ = a₁ + t·W_Y (t ≥ 1, chosen so a₀ exceeds max H). Then H⁺ = H ∪ {a₀} is admissible (collisions at every q ≤ Y keep ν_q(H⁺) = ν_q(H) ≤ q−1; for q > Y, ν ≤ k+1 < q) and

𝔖(H⁺)/𝔖(H) ≥ (∏_{q ≤ Y} q/(q−1)) · ∏_{q > Y} (1 − k/((q−1)(q−k))) = (e^γ·log Y + O(1))·(1 − o(1)) → ∞,

by Mertens' theorem and the convergence of the loss tail. In particular the insertion ratios are unbounded above for every fixed admissible H.
(ii) **inf = 0.** Theorem 3's counterexample family (Referee #3's construction) attains ratios tending to 0.

*Proof of (i).* At each prime q ≤ Y: a₀ ≡ a₁ (mod q) since q | t·W_Y — collision, local factor q/(q−1). At q > Y (with Y ≥ k+1): admissibility of H⁺ needs ν ≤ q−1, and ν_q(H⁺) ≤ ν_q(H) + 1 ≤ k+1 < q; the local loss factor is 1 − ν_q/((q−1)(q−ν_q)) ≥ 1 − k/((q−1)(q−k)) > 0, and the tail product over q > Y converges to a positive constant c_k ≥ exp(−Σ_{q > Y} k/((q−1)(q−k))) = exp(−O(k/(Y log Y))) → 1. Assembling with Mertens' product gives ratio ≥ c_k·e^γ·log Y·(1+o(1)) → ∞. ∎

**Theorem 5 (collision domination; optimal insertion).** For a fixed H, the local factor at prime q is strictly larger when the insertion *collides* (q/(q−1)) than when it *opens a fresh class* (1 − ν/((q−1)(q−ν))), for every ν ≥ 1 — the comparison q(q−ν−1) vs (q−1)(q−ν) reduces to 0 < ν. Hence among insertions, enlarging the collision set C(a₀) improves the ratio factor-by-factor at every prime; the CRT family of Theorem 4(i) (collisions at the smallest primes) is optimal in this term-wise sense, with ratio ≥ e^γ·log M + O(1) when collisions cover all primes up to M. ∎

## 6. An explicit floor for fixed H, and the width-for-series exchange law

**Theorem 6 (explicit floor — corrected form; the first stated version is falsified, see below).** Let B(H) = {prime q : ν_q(H) = q−1} (the *must-collide* set). Then for every admissible insertion a₀ ∉ H:

𝔖(H⁺)/𝔖(H) ≥ floor′(H) := ∏_{q ∈ B(H)} q/(q−1) × ∏_{q ∉ B(H), 3 ≤ q ≤ k+1} q/(2(q−1)) × ∏_{q ∉ B(H), q ≥ k+2} (1 − k/((q−1)(q−k−1))) > 0.

*Proof.* At q ∈ B(H): every admissible insertion collides (else inadmissible), factor q/(q−1) ≥ 1. At 3 ≤ q ∉ B(H), q ≤ k+1: a fresh class has ν⁺ = ν+1 ≤ q−1, and the exact local factor is (q/(q−1))·((q−ν−1)/q)·(q/(q−ν)); with ν ≤ q−2 this is ≥ q/(2(q−1)) (referee-supplied small-prime control). At q ≥ k+2, q ∉ B(H): factor ≥ 1 − k/((q−1)(q−k−1)) (ν ≤ k). Tail product converges to a positive constant; partial products converge to the pointwise value. ∎

**Falsification of the first stated version (Referee #5, symbolic).** Our first draft truncated the loss product at q₀ = 2(k+2), discarding the strictly-<1 fresh-class loss factors at q ≤ q₀ — an illegal direction for a lower bound. Explicit counterexample: (H, a₀) = ({0, 2}, 6), k = 2, B(H) = {2, 3}, B-product = 3; the exact ratio R = (7/3)·∏_{q ≥ 11}(1 − 2/((q−1)(q−2))) while floor(H) = 3·∏_{q ≥ 11}(1 − 2/((q−1)(q−3))); the quotient R/floor = (7/9)·∏_{q ≥ 11}(1 + 2/[(q−2)(q²−4q+1)]) ≤ (7/9)·e^{1/25} < 1. The quantitative goal survives in the corrected form: inf_{a₀} ≥ floor′(H) > 0 — the explicit form of Referee #4's fixed-H strengthening.

This is the quantitative form of Referee #4's strengthening: for **fixed** H the insertion ratios are bounded below by an explicitly computable positive function of H — the "inf = 0" phenomenon requires varying H itself (Theorem 3's family has |H| → ∞).

**Theorem 7 (width-for-series exchange law; achievability).** For every Y ≥ k+1 there exists an admissible insertion a₀ = a₁ + t·W_Y (W_Y = ∏_{q ≤ Y} q, t ∈ {1, …, k+1} bounded) with

𝔖(H⁺)/𝔖(H) ≥ c_k·e^γ·log Y·(1 − o(1))  and  diam(H⁺) ≥ t·W_Y = exp((1+o(1))·Y),

where c_k := ∏_{q > k+1}(1 − k/((q−1)(q−k−1))) > 0 (first factor 1/(k+1); convergent positive product, valid for all Y ≥ k+1).

*Proof.* Same collision construction as Theorem 4(i); Mertens for the gains; the tail product is bounded below by c_k as above. The span claim is immediate. ∎

*Reading (achievability only; corrected per the referee).* With span S ≍ e^{(1+o(1))·Y}: the gain is ≍ log S, i.e. **log-gain ≍ log log S** — one log fewer than an earlier draft; the necessary direction is not claimed.

## 7. The necessity direction: a matching two-sided exchange law

**Theorem 8 (necessity upper bound).** Fix an admissible k-tuple H and an admissible insertion a₀ with S = diam(H∪{a₀}) ≥ 2, and let Y_* = max{prime p : ∏_{q≤p} q ≤ S^k} (prime truncation). Then

R := 𝔖(H∪{a₀})/𝔖(H) ≤ ∏_{q ≤ Y_*} q/(q−1) ≤ e^γ·log(k log S) + O(1).

*Proof.* (i) Dropping the strictly-<1 new-class loss factors at q ∉ C(a₀) (legitimate for an upper bound — the mirror image of the illegal direction in the first Theorem 6) gives R ≤ ∏_{q∈C} q/(q−1). (ii) Each collision prime divides some difference |a₀ − a|, distinct primes are coprime, so ∏_{q∈C} q divides ∏_a (a₀−a) ≤ S^k. (iii) Among prime sets with product ≤ X, the product ∏ q/(q−1) is maximised by the initial segment {q ≤ Y(X)} (q↦ q/(q−1) strictly decreasing; exchange argument; downward-closed = initial segment). (iv) θ(Y_*) = log ∏_{q≤Y_*} q ≤ k log S with Chebyshev's *lower* bound θ(Y) ≥ c₁Y gives Y_* ≤ c₁^{-1} k log S; Mertens' theorem ∏_{q≤Y} q/(q−1) = e^γ log Y + O(1) finishes. (Referee #7 verified all four steps and corrected two draft-level slips: the Y_* definition domain and the Chebyshev direction.) ∎

**Corollary (matching two-sided exchange law).** Combining Theorem 8 with the achievability construction (Theorem 7; taking a₁ = min H, t = 1, W_Y > diam(H) gives S = W_Y exactly, so log S = θ(Y) + O_H(1) and log log S = log Y + o(1)), and noting the tail product in Theorem 7 tends to 1 (so c_k upgrades to 1−o(1)):

**max_{a₀: diam(H∪{a₀}) ≤ S} R = e^γ·log log S·(1+o(1))** (fixed H, S → ∞).

The *width-for-series exchange rate* is therefore not merely achievable but asymptotically optimal up to the 1+o(1): the maximum attainable singular-series gain from one insertion grows exactly like e^γ·log log(span). Sharpness at the constant level is witnessed already for k = 1 by g = W_Y (referee-verified: R(W_Y) = ∏_{q≤Y} q/(q−1)·Tail(Y), Tail → 1). Novelty: multi-route search found no equivalent published statement (nearest: Hensley–Richards' large-𝔖 phenomenon over diameter-bounded families — orthogonal direction); folklore-risk note applies (elementary derivation; MathSciNet full text not searched).

## 7b. Round #55 addition: the dual-books equilibrium — first decidable case (Gaussian family)

Fix the Gaussian self-dual weight family and let the dual term count be `N_D = N(ξ_0/D)`, where `N` is the GL(2) spectral counting function (Weyl: `N(λ) = Area/(4π)·λ² + O(λ log λ)` in the spectral parameter, Mueller arXiv:0710.2319 Thm 4.2, after Selberg) and `ξ_0 = √(log(1/ε)/π)` is fixed under the **relative-tolerance convention** `Ŵ_D(ξ) ≤ ε·D`. The penalty for the widened dual weight is `P(D) = D^α`, with `α = 3/2` (L² first-derivative book) or `α = 2` (sup book).

**Theorem 9 (equilibrium, corrected form).** Write `A = Area/(4π)`, `λ_1` for the first positive Laplace eigenvalue, `D_1 = ξ_0/√λ_1`.

1. *Weyl region* (`λ = ξ_0/D → ∞`, i.e. `D` small): `Q(D) = N_D·P(D) = A·ξ_0²·D^{α−2}·(1 + O(D|log D|))`. In the L² book (`α = 3/2`) the equilibrium product **decreases like `D^{−1/2}`** as the window widens within this region (term-count gain `D^{−2}` beats the derivative penalty `D^{3/2}`); in the sup book (`α = 2`) it **ties at the constant `A·ξ_0²`**. The Selberg-grade remainder `O(λ log λ)` is `o(λ²)` and already seals this expansion — no sharper Weyl remainder is needed (a negative "input need" from the first draft was a pseudo-requirement and is deleted).
2. *Saturation region* (`D ≥ D_1`): the counting function saturates, `N_D ≡ 1` (the trivial eigenvalue is counted and the discrete spectrum is locally finite), so `Q(D) = D^α` is **strictly increasing — widening is harmful** in this region, with no further teeth.
3. *Sawtooth structure*: between spectral jumps `Q` rises (N constant, P rising) and drops by the **multiplicity** of the crossed eigenvalue; the envelope `D^{α−2}` holds only in the Weyl region, and the terminal segment `D ≥ D_1` is tooth-free and increasing. The **equilibrium point `D*` lies in the crossover region** `(ξ_0/λ₀, D_1)` where teeth and the first spectral parameter control — locating `D*` explicitly is left open (it requires crossover-region spectral data; the Weyl exponent alone cannot place it).

**Falsification of the first draft (recorded as referee correction).** The initial `D→∞` form of the criterion was falsified on three counts by an independent referee: (i) the fixed cutoff `ξ_0 = √(log(1/ε))` fails its own inequality under back-substitution (the correct absolute-tolerance cutoff carries `log D` and `1/√π`); (ii) the asymptotic direction was misaligned — Weyl's theorem is "as λ→∞" while the draft took `D→∞ ⇔ λ→0`, so part (a) is *provably false* at large `D` (`N_D ≡ 1` forces `Q = D^α → ∞`, contradicting the stated `o(D^α)` right-hand side) and part (b)'s "sharper remainder needed" inverts in the valid domain (`λ log λ = o(λ²)`); (iii) the sawtooth lacked multiplicity and the terminal monotone segment. Lesson recorded: **a large-λ asymptotic may not be evaluated at λ→0**.

Novelty: eleven-route referee search (Weyl/truncated-spectral, Kuznetsov/test-function optimization, spectral-sum truncation) found no published general equilibrium theorem of this type; the nearest works (Hu–Petrow–Young, Blomer, Guerreiro) optimize test functions per application only.

## 8. The calculus at a glance

| Operation | Ratio formula | Sign |
|---|---|---|
| dilation ×m | ∏_{q \| m} (1−1/q)/(1−ν_q/q) | ≥ 1 always (equality iff q \| g(H)) |
| add element +a₀ | ∏_{C} q/(q−1) × ∏_{N} (1 − ν/((q−1)(q−ν))) | competition; **can be arbitrarily small** (Thm 3) **and arbitrarily large** (Thm 4) |
| translate +t | 1 | invariant |

## 9. Provenance and verification protocol

This paper is the product of a two-agent convergence event: the Prover (this project's main session) and a parallel independent session derived the same calculus (Theorems 1–2, the open monotonicity question) independently and simultaneously; the round-#48 document records the parallel session's version as canonical. Referee #3 (fresh context) then re-derived every lemma, verified the classical special cases symbolically, performed the novelty search, corrected two errors in the Prover's auxiliary analysis (the product ∏_{odd q ≤ Y}(1 − 1/(q−1)²) tends to C₂ ≈ 0.66, not 1/2), and **resolved the open monotonicity question by proving Theorem 3** — overturning the Prover's "open" classification into a falsification with an explicit counterexample family. The referee's report is quoted verbatim in the companion round report. Novelty searches found no published statement of Theorems 1–3 in general form; the k = 1 case of Theorem 1 is classical (Hardy–Littlewood gap formula), and a folklore-risk footnote applies (searches: arXiv + general web; MathSciNet full text not searched).

## 10. Scope statement

The singular series is the conjectural main-term coefficient of prime-tuple counts; the calculus concerns its exact algebraic structure and is independent of the truth of any prime-tuple conjecture. All results are elementary and deductive. Nothing here constitutes progress on the twin prime conjecture itself, and no classical constant is improved.

## References

1. G. H. Hardy, J. E. Littlewood, *Some problems of "Partitio Numerorum"; III: On the expression of a number as a sum of primes*, Acta Math. 44 (1923), 1–70.
2. N. J. A. Sloane et al., *The On-Line Encyclopedia of Integer Sequences*, A005597 (twin-prime constant C₂ ≈ 0.6601618158…), <https://oeis.org/A005597>; independently recomputed to 15 decimals from first principles in the twinsieve B-line (docs/REPORT.md §2.1).
3. R. C. Vaughan, *The Hardy–Littlewood Method*, 2nd ed., Cambridge Univ. Press, 1997.
4. D. A. Goldston, J. Pintz, Ş. Yıldırım, *Primes in tuples I*, Ann. of Math. 170 (2009), 819–862.
5. J. Maynard, *Small gaps between primes*, Ann. of Math. 183 (2016), 383–431.
6. D. H. J. Polymath, *Variants of the Selberg sieve, and bounded intervals containing many primes*, Res. Math. Sci. 1 (2014), no. 12.
7. D. Hensley, H. Richards, *Primes in intervals*, Acta Arith. 25 (1973/74), 375–391. — nearest published neighbour of Theorems 6–8 (large-𝔖 phenomenon over diameter-bounded families; no per-insertion floor, no exchange rate).
8. H. Mertens, *Über eine zahlentheoretische Function*, Acta Math. 4 (1884), 110–139. — the product theorem ∏_{p≤x} p/(p−1) = e^γ log x + O(1) used in Theorems 4, 7, 8.
9. P. X. Gallagher, *On the distribution of primes in short intervals*, Mathematika 17 (1970), 232–236. — averaging 𝔖 over tuples (context for Theorem 3).
10. Twinsieve Working Group, round reports #48–#52: docs/ROUND48-singular-series-calculus.md, ROUND49-insertion-range.md, ROUND50-insertion-floor.md, ROUND51-channel-reaudit.md, ROUND52-exchange-necessity.md — full proofs, verbatim referee verdicts, novelty-search tables.
