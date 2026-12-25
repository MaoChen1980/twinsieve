# Fixed-shift divisor correlations in almost all short intervals, a dual Gowers bound, and a sieve closure for the Cramér model

> **RETRACTED — 2026-12-25 (Round 70 / C-48).** The proof of Theorem A uses Lemma B (P215), the claimed universal bound \(\|w\|_{U^{2,*}(I)}\ll\|w\|_{L^4(I)}\). That inequality is **false**: the proof applies Hausdorff–Young outside its range \(1\le p\le2\), and a Rademacher counterexample family is proved in [ROUND70](../ROUND70-retraction-dual-gowers.md). Theorem A and Lemma B are withdrawn; the fixed-shift theorem is open, not disproved by this error. Other parts are retained for provenance only and have not been re-audited as a consequence of this retraction.

**Mao Chen** (Twinsieve Working Group; software project: <https://github.com/MaoChen1980/twinsieve>)

**Keywords:** divisor correlation; short intervals; almost all x; fixed shift; Gowers norm; dual norm; Cramér model; Hardy–Littlewood constant; Siegel–Walfisz; Bonferroni sieve

**2010 Mathematics Subject Classification:** 11N37 (divisor functions); 11N25 (distribution of primes in short intervals); 11N30 (Jacobi theta functions and Maass forms — none); 11M06 (ζ(s) and L(s,χ) — none); 11N45 (asymptotic results related to binomial coefficients; none) — primary: **11N37, 11N25, 11A25**.

**Status:** **RETRACTED** — Theorem A and Lemma B are withdrawn (C-48); see the notice above. Formerly an unreviewed preprint with no DOI. Companion round reports: docs/ROUND58–ROUND64; the retraction is recorded in docs/ROUND70 and docs/REPORT.md §10.3 (C-48).

---

## Abstract

We prove three results about correlations of arithmetic functions in short intervals, each closed by an independent adversarial referee.

1. **A fixed-shift divisor theorem in almost all short intervals (partial range).** Fix a nonzero integer g. For X^{1/3+ε} ≤ H ≤ X^{1−ε} and all x ∈ [X,2X] outside a set of measure O(X^{1−c}),
   Σ_{x<n≤x+H} d₂(n)d₂(n+g) = C(g,2,2)·(log X)²·H·(1 + o(1)),
   with the **explicit constant** C(g,2,2) = σ_{−1}(g)/ζ(2), where σ_{−1}(g) = Σ_{d|g} 1/d. The proof is a three-part synthesis: a quantitative U²-discorrelation input of Matomäki–Radziwiłł–Shao–Tao–Teräväinen, a new dual Gowers bound (result 2), and an exact computation of the model–model term (result 3). The novelty over Pliego–Sun–Wang (arXiv:2503.02962) is the **fixed-shift quantifier**: their theorem averages doubly over the window position *and* the shift h, so a single prescribed g is not covered; their windows are, in contrast, much shorter than ours. We do not claim our result is stronger in window length.

2. **A dual Gowers bound via Fourier analysis.** For any finite set I ⊂ ℤ and any function w on I, with probability-normalised Gowers norms,
   ‖w‖_{U^{2,*}(I)} ≤ C·‖w‖_{L⁴(I)},
   an absolute constant C. The proof is four lines: Plancherel on ℤ, Hölder, the identity ‖f‖_{U²(ℤ)}⁴ = ∫|f̂|⁴, and Hausdorff–Young; for applications to d₂(·+g) the L⁴ side is bounded by Shiu's theorem. Combined with any U²-smallness statement for a difference f, this converts it into a correlation bound against the unbounded function d₂(·+g) without truncation. (A companion two-sided audit showed the naive bound with L^{4/3} on the dual side is *false* — the sandwich is L^{4/3} ≤ ‖·‖_{U^{2,*}} ≪ L⁴.)

3. **The model–model term is exactly computable.** For the Matomäki–Radziwiłł–Shao–Tao–Teräväinen divisor model d_k^♯ (k = 2) with parameter η = ε/20,
   Σ_{m,m′ ≤ M₀, gcd(m,m′)|g} P_m(t)·P_{m′}(t)·gcd(m,m′)/(mm′) = (σ_{−1}(g)/ζ(2))·t²·(1+o(1)),
   M₀ = X^{2η}, t = log X; the error budget is O(X^{4η}) = O(X^{ε/5}) = o(H). The identity identifies the two-point correlation constant of the model with the elementary divisor-correlation constant σ_{−1}(g)/ζ(2), by a pointwise Euler-product computation resting on a third-finite-difference identity.

4. **A Cramér-model cross-term closed by classical sieves.** For windows I of length N ≥ X^{7/12+ε},
   Σ_{n∈I} (Λ(n) − Λ♯(n))·Λ♯(n+2) ≪ N/(log N)^A   for every fixed A > 0,
   where Λ♯ is the Cramér–Granville model P(R)/φ(P(R))·1_{(n,P(R))=1}, R = exp((log X)^{1/10}). The proof uses only Bonferroni truncation, primes in arithmetic progressions to moduli up to exp((log N)^{0.1}loglog N) (Siegel zeros suppressed by the 1/φ(d) factor), and the Ingham short-interval prime number theorem; the main term is the classical Mertens twin-constant structure. This closes one of the two mixed terms in the model-transfer expansion of the twin-prime autocorrelation; the remaining e–e core is *equivalent* to the Hardy–Littlewood twin asymptotic and is not reduced by this work.

Honesty boundary: none of these results proves or disproves the twin prime conjecture. The fixed-shift theorem concerns d₂ (divisors), not primes; the Cramér cross-term sits in a chain whose irreducible core is the conjecture itself.

---

## 1. Introduction

### 1.1 The landscape

Let d₂ = d be the divisor function. The **divisor correlation conjecture** predicts, for each fixed shift h,

Σ_{n≤X} d(n)d(n+h) = C(h)·X·(log X)² + o(X(log X)²),

with an Euler-product constant C(h). In the full range this is classical at the level of existence of a main term (Ingham-type error terms O(X^{2/3}log^A) for k = ℓ = 2), and MRSTT [MRTT] prove asymptotics "for proportion 1−o(1) of h ≤ H". In **short intervals** the modern state of the art is Pliego–Sun–Wang [PSW]: for windows H₁ ≥ (log X)^{Φ(X)} they prove an asymptotic for Σ_{x<n≤x+H₁} d_k(n)d_l(n+h) for **almost all x ∈ [X,2X] and almost all h** — a double average. A **single prescribed shift g**, in short windows, almost all x, is not covered by [PSW], by MRT [MRT1, MRT2] (full range, a.e. h), or by [MRTT, Thm 1.6] (full range, proportion of h). This paper fills that quantifier gap in the range H ≥ X^{1/3+ε}.

The engine behind our proof is the approximant d_k^♯ of [MRTT]: an explicit, nonnegative, type-I sum designed so that d_k − d_k^♯ is discorrelated against nilsequences in short windows for almost every x. Two properties are used: a **quantitative U² saving** in the range H ≥ X^{1/3+ε} [MRTT, Thm 1.1(iii) and the remark following it], and an **exact lattice computation** of the model–model correlation (result 3). Result 2 supplies the missing bridge: it converts U²-smallness of the difference into a correlation bound against the *unbounded* weight d₂(·+g), which is not a nilsequence and not bounded.

A second thread (result 4) concerns the von Mangoldt analogue Λ♯ (the Cramér–Granville model). In the model-transfer approach to the twin prime autocorrelation [round reports ROUND56, ROUND58], the expansion of Σ(Λ−Λ♯)(n)(Λ−Λ♯)(n+2) produces mixed terms; we close both mixed terms by classical sieves. What remains, Σ_n (Λ−Λ♯)(n)(Λ−Λ♯)(n+2) = o(N), is shown in [round report ROUND56] to be *equivalent* to the Hardy–Littlewood twin asymptotic once the model–model and prime–rough pieces are computed — so this thread reduces nothing, but it discharges two of the four terms exactly and documents where the irreducible difficulty sits.

### 1.2 Statement of results

Throughout, ε ∈ (0,1/300) is fixed; X → ∞; I = (x, x+H] with x ∈ [X,2X]; ‖·‖_{U^s(I)} is the probability-normalised Gowers norm of [MRTT, §1.2]; f̂(α) = Σ_{n∈I} f(n)e(−nα).

**Theorem A (fixed shift, almost all x, partial range).** Fix g ≠ 0. There is c = c(ε) > 0 such that for X^{1/3+ε} ≤ H ≤ X^{1−ε}, for all x ∈ [X,2X] outside a set of measure O_ε(X^{1−c}),
```
Σ_{x<n≤x+H} d₂(n)d₂(n+g) = (σ_{−1}(g)/ζ(2))·(log X)²·H·(1 + o(1)).
```

**Lemma B (dual Gowers bound).** There is an absolute constant C such that for every finite I ⊂ ℤ and every function w : I → ℂ,
```
‖w‖_{U^{2,*}(I)} ≤ C·‖w‖_{L⁴(I)}.
```

**Proposition C (the model–model identity, k = 2).** Let η ∈ (0, 1/20] be fixed, R = X^η, M₀ = R², t = log X, and let P_m be the degree-1 polynomials of [MRTT, (1.3)] at k = 2:
```
P_m(t) = 2·1_{m ≤ R}  +  ((t − 2 log R)/log R)·1_{R < m ≤ R²}.
```
Then
```
Σ_{m,m′ ≤ M₀, gcd(m,m′)|g} P_m(t)·P_{m′}(t)·gcd(m,m′)/(mm′) = (σ_{−1}(g)/ζ(2))·t²·(1+o(1)),
```
and the total error this contributes to a window sum of length H ≥ X^ε is O(X^{4η}) = o(H) when η ≤ ε/20.

**Theorem D (Cramér cross-term).** For every fixed A > 0 and every window I = (x, x+H] with H ≥ X^{7/12+ε},
```
|Σ_{n∈I} (Λ(n) − Λ♯(n))·Λ♯(n+2)| ≪ H/(log X)^A,
```
and likewise with the roles of the two factors exchanged.

### 1.3 Novelty and positioning (verified)

A dedicated referee search (arXiv metadata + full texts, with the general web unavailable) established: [PSW, Thm 1.2] is a **double average** o(X·H₁·H₂·(log X)^{k+l−2}) over (x,h) pairs — *not* fixed h; MRT [MRT1, MRT2] are full-range with a.e. h; [MRTT, Thm 1.6] is full range with proportion of h. Fixed-shift short-interval a.e.-x statements returned zero hits in arXiv metadata searches; the classical fixed-h results are full-range. **Conditions of use:** (i) the difference from [PSW] is the fixed shift and the explicit constant, *not* the window length ([PSW]'s windows are shorter — do not phrase this as "stronger than PSW"); (ii) search coverage has limits (general engines were unavailable); (iii) the citation network of [PSW] was not checked (rate-limited). Lemma B is presented as a technical tool: its Fourier identity is a definition-level standard fact and we did not locate an explicit prior statement of the dual bound (search-limited) — we claim neither novelty nor folklore status for it. Theorem D's assembly appears unpublished in the searched corpus ("parts classical, assembly unseen").

---

## 2. Notation and the models

d_k(n) = Σ_{n₁···n_k = n} 1 is the k-fold divisor function; d = d₂. For the model we follow [MRTT, (1.2)–(1.3)]:
```
d_k^♯(n) = Σ_{m ≤ R_k^{2k−2}, m|n} P_m(log n),   R_k = X^{η_k},  η_k = 1/(10k),
P_m(t) = Σ_{j=0}^{k−1} C(k,j) Σ_{n₁..n_j ≤ R_k < n_{j+1}..n_{k−1} ≤ R_k², n₁···n_{k−1}=m}
         (t − log(n₁···n_j R_k^{k−j}))^{k−j−1} / ((k−j−1)!·log^{k−j−1} R_k).
```
Two facts recorded by [MRTT] and used throughout: d_k^♯ ≪ d_k pointwise (their (3.14)), and the correlation estimates for d_k − d_k^♯ hold for **any fixed 0 < η ≤ 1/(10k)** with implied constants depending on η. At k = 2, η_k = 1/20 and, writing t = log X, r = log R = ηt,
```
P_m(t) = (t − 2r)/r · 1_{R < m ≤ R²}  +  2·1_{m ≤ R},      Σ_{m ≤ M₀} P_m(t)/m = t + 2γ + O(log X/R).   (2.1)
```
(The Euler–Mascheroni constant enters because only the first block starts at 1; the "+2γ" was a referee correction to an earlier draft.)

For the von Mangoldt side, Λ♯(n) = P(R)/φ(P(R))·1_{(n,P(R))=1} with R = exp((log X)^{1/10}); [Teräväinen26] records Λ♯ = Λ_w at w = R for the Cramér model Λ_w(n) = P(w)/φ(P(w))·1_{(n,P(w))=1}, whose Siegel-corrected refinement Λ̃_w is the object of its Theorem 1.1.

e(z) = exp(2πiz). ζ is the Riemann zeta-function; σ_{−1}(g) = Σ_{d|g} d^{−1}; the divisor-correlation constant of Theorem A is
```
C(g,2,2) = σ_{−1}(g)/ζ(2).                                    (2.2)
```

---

## 3. Lemma B: the dual Gowers bound

**Proof of Lemma B.** Write E_I = H^{−1}Σ_{n∈I}. For ‖g‖_{U²(I)} ≤ 1 set G = g·1_I and Ŵ(α) = Σ_{n∈I} w(n)e(−nα) (Fourier transform on ℤ, α ∈𝕋). Then:

1. **Plancherel on ℤ.**
   |E_I[g·w]| = H^{−1}|Σ_{n∈I} g(n)w(n)| = H^{−1}|∫_𝕋 Ĝ(α)Ŵ(α)* dα|.

2. **Hölder and the Gowers–Fourier identity.**
   ≤ H^{−1}·‖Ĝ‖_{L⁴(𝕋)}·‖Ŵ‖_{L^{4/3}(𝕋)},
   and ∫|Ĝ|⁴ = ‖G‖_{U²(ℤ)}⁴ ≤ ‖1_I‖_{U²(ℤ)}⁴ ≍ H³, by the identity ‖f‖_{U²(ℤ)}⁴ = ∫|f̂|⁴ (regrouping the fourfold sum by n₁+n₄ = n₂+n₃) together with the exact normalisation ‖g1_I‖_{U²(ℤ)} = ‖g‖_{U²(I)}·‖1_I‖_{U²(ℤ)}.

3. **Hausdorff–Young (ℤ → 𝕋, p = 4 → 4/3).**
   ‖Ŵ‖_{L^{4/3}(𝕋)} ≪ ‖w·1_I‖_{ℓ⁴(ℤ)} = (Σ_{n∈I}|w(n)|⁴)^{1/4}.

4. Combining, |E_I[g·w]| ≪ H^{−1}·H^{3/4}·(Σ_{n∈I}|w(n)|⁴)^{1/4}; taking the supremum over g gives
   ‖w‖_{U^{2,*}(I)} ≪ H^{−1}·H^{3/4}·(H·E_I|w|⁴)^{1/4} = (E_I|w|⁴)^{1/4} = ‖w‖_{L⁴(I)}.  ∎

**Corollary B′ (the weight we need).** For w(n) = d₂(n+g) on any window I ⊂ [X, 2X+g] of length H,
```
‖w‖_{U^{2,*}(I)} ≪ (log X)^{15/4}.
```
Indeed, by Shiu's theorem applied to the multiplicative nonnegative function d₂⁴ (d₂(p) = 2 so f(p) = 16, f(p^k) = (k+1)^4 ≤ 16^k),
Σ_{n∈I} d₂(n+g)⁴ ≪ (H/log X)·exp(16 Σ_{p≤2X} 1/p) ≪ H·(log X)^{15},
and (·)^{1/4} gives the bound. The same argument bounds ‖d₂^♯‖_{U^{2,*}(I)} via the pointwise bound d₂^♯ ≪ d₂ ([MRTT1, (3.14)]).

**Remark.** The naive attempt ‖w‖_{U^{2,*}} ≤ ‖w‖_{L^{4/3}} is *false*: U² ≤ L⁴ by AM–GM, so the dual inequality runs the other way; the counterexample I = {1,2,3,4}, w = 1_{{1,2}} gives U^{2,*}(w) ≥ E[w²]/U²(w) = 0.903 > 0.595 = ‖w‖_{4/3}. The correct sandwich is L^{4/3} ≤ ‖·‖_{U^{2,*}} ≪ L⁴, both ends sharp (point indicators and constants). This correction (referee C-44) is what makes Theorem A's cross-term estimate work.

---

## 4. Proposition C: the model–model identity

Let t = log X, r = log R = ηt, M₀ = R², and P_m as in (2.1). The lattice count behind the proposition is elementary: for fixed m, m′, the system n ≡ 0 (m), n ≡ −g (m′) is solvable iff d := gcd(m,m′) | g, and then the solutions form one class mod lcm(m,m′) = mm′/d, so
```
#{n ∈ (x, x+H] : m|n, m′|(n+g)} = H·d/(mm′) + O(1),          (4.1)
```
with the O(1) uniform in x. Multiplying by P_m(t)P_{m′}(t) and summing, the main term is H·LHS and the total boundary error is O(M₀²·max P²) = O_ε(X^{4η}).

**Step 1 (gcd decomposition).** Writing m = da, m′ = db with (a,b) = 1 and d = gcd(m,m′) | g, and d/(mm′) = 1/(d·ab),
```
LHS = Σ_{d|g} (1/d)·Σ_{(a,b)=1} P_{da}(t)P_{db}(t)/(ab).
```

**Step 2 (Möbius on the coprimality).** With 1_{(a,b)=1} = Σ_{e|gcd(a,b)} μ(e),
```
LHS = Σ_{d|g} (1/d)·Σ_{e≥1} μ(e)·B_d(e)²,   B_d(e) := Σ_{a≥1, e|a} P_{da}(t)/a = (1/e)·Σ_{a′≥1} P_{dea′}(t)/a′;
```
the e-sum truncates at de ≤ M₀ since P vanishes beyond R².

**Step 3 (regional closed forms).** With u = t/r − 2:
- de ≤ R: A-block Σ_{a′≤R/(de)} 1/a′ = log(R/(de)) + γ + O(de/R), B-block Σ_{R/(de)<a′≤R²/(de)} 1/a′ = log R + O(de/R) = r + O(de/R) (the interval ratio is exactly R), so
  B_d(e) = (1/e)[2(r − log(de) + γ + O(de/R)) + u·r] = (t − 2log(de) + 2γ)/e + O(t·d/R), using 2r + ur = t — **the key cancellation is independent of η**;
- R < de ≤ R²: B_d(e) = (u/e)·(2r − log(de) + γ + O(de/R²)) (referee correction: the a′-sum runs from 1, the interval ratio is R²/(de), endpoint O(1/M) with M = R²/(de));
- de > R²: 0.

**Step 4 (μ-sum).** Put A_d = t − 2log d + 2γ. On the region e ≤ R/d, expanding (A_d − 2log e)²,
Σ_{e≤R/d} μ(e)(A_d−2log e)²/e² = A_d²/ζ(2) − 4A_d·ζ′(2)/ζ(2)² + 4K₂ + O(t²d/e^{ηt}),
with K₂ = Σ μ(e)(log e)²/e² absolutely convergent. On R/d < e ≤ R²/d the sum is bounded by (t−2r)²·O(d/R) → 0. Hence
```
LHS = Σ_{d|g}(1/d)[A_d²/ζ(2) + O(t)] = (1/ζ(2))·Σ_{d|g} A_d²/d + O(t·σ₀(g))
    = (σ_{−1}(g)/ζ(2))·t²·(1 + O(1/t)),                          (4.2)
```
since A_d² = t² − 4t(log d − γ) + O(1) and Σ_{d|g}1/d = σ_{−1}(g).

**Step 5 (the constant equals the divisor constant).** It remains to identify the right-hand side of (4.2) with the correlation constant of d₂ itself. By [MRTT, (1.12)] at k = ℓ = 2,
```
C(g,2,2) = ∏_p N_p/D_p²,  D_p = E[d_{2,p}] = 1/(1−1/p),  N_p = E[(1+v_p(n))(1+v_p(n+g))],
```
d_{2,p}(p^a) = a+1. Two cases:
- p ∤ g: splitting into (a ≥ 1 ⇒ v_p(n+g) = 0), (a = 0, b = 0) with density 1−2/p, and (a = 0, b ≥ 1),
  N_p = 2(1−1/p)[1/(1−1/p)² − 1] + 1 − 2/p = (1+1/p)/(1−1/p), so c_p = N_p(1−1/p)² = 1 − 1/p².
- p^γ ‖ g, γ ≥ 1: four strata a = 0; 1 ≤ a < γ; a = γ (with E[v_p(m+g′)|p∤m] = x/(1−x)², x = 1/p); a > γ. Dividing by (1−1/p) and summing the geometric tails gives
  N_p/(1−1/p) = Σ_{a=0}^{γ} (a+1)(a−γ)x^a + (1+γ)(1+x^{γ+1})/(1−x)²,
  and the target N_p = (1+x)(1−x^{γ+1})/(1−x)² is equivalent, after clearing denominators, to the polynomial identity
  ```
  Σ_{a=0}^{γ}(a+1)(a−γ)x^a·(1−x)³ = −γ + (2+γ)x − (2+γ)x^{γ+1} + γx^{γ+2},      (4.3)
  ```
  verified coefficientwise: k = 0, 1 direct; 3 ≤ k ≤ γ by the vanishing third finite difference of the quadratic (a+1)(a−γ) (with c_{−1} = 0 matching the quadratic at a = −1); k = 2 checked directly for γ = 1; k = γ+1, γ+2, γ+3 by the truncated boundary values.

Hence c_p = (1+x)(1−x^{γ+1}) = (1−1/p²)(1 + 1/p + … + 1/p^γ) for p^γ ‖ g, and
```
C(g,2,2) = ∏_p(1−1/p²)·∏_{p^γ‖g, γ≥1}(1+1/p+…+1/p^γ) = σ_{−1}(g)/ζ(2).      (4.4)
```
Together with (4.2), Proposition C follows; with η ≤ ε/20 the boundary error O(X^{4η}) = O(X^{ε/5}) = o(H) for H ≥ X^ε. ∎

**Remark (design strength).** A referee audit of the same computation at the level of full-range two-point correlations found that the cross constant of d₂ with d₂^♯ is *also* σ_{−1}(d)/ζ(2): the apparent mismatch (Σ_m P_m/m = t + 2γ vs. the gcd constant) is repaired by the arithmetic-progression density φ(m)/m and the weight W(m,d) of the class sum. Structurally: [MRTT]'s one-point congruence matching, valid for every modulus and every class simultaneously, convolves via Σ_m P_m into two-point matching. All four blocks of C_f(d) = Σ_n f(n)f(n+d), f = d₂ − d₂^♯, then cancel at order X(log X)², leaving C_f(d) ≪ X^{1+o(1)}. (Recorded in ROUND62; the constant-level identity (4.4) is what Theorem A uses.)

---

## 5. Proof of Theorem A

Let c = c_{2,ε} > 0 be the exponent from [MRTT, remark after Theorem 1.1(iii)] at k = 2. Write f = d₂ − d₂^♯ and I = (x, x+H]. Then
```
Σ_I d₂(n)d₂(n+g) = Σ_I d₂^♯(n)d₂^♯(n+g) + Σ_I f(n)d₂(n+g) + Σ_I d₂^♯(n)f(n+g).   (5.1)
```

**Cross terms.** By Lemma B and Corollary B′, for the first cross term,
```
|Σ_I f(n)d₂(n+g)| ≤ H·‖f‖_{U²(I)}·‖d₂(·+g)‖_{U^{2,*}(I)} ≤ H·X^{−c}·C(log X)^{15/4} = o(H),   (5.2)
```
where ‖f‖_{U²(I)} ≤ X^{−c} is the quantitative discorrelation of [MRTT] (their remark after Thm 1.1(iii): for H ≥ X^{1/3+ε}, ‖d_k − d_k^♯‖_{U²(x,x+H]} ≤ X^{−c_{k,ε}} for all x outside O(X^{1−c_{k,ε}}), with c := c_{2,ε} > 0). The second cross term is identical with the roles exchanged: ‖f(·+g)‖_{U²(I+g)} ≤ X^{−c} on the shifted window (left endpoint x+g ∈ [X,2X], losing O(g) in measure), and ‖d₂^♯‖_{U^{2,*}} ≪ ‖d₂^♯‖_{L⁴} ≪ ‖d₂‖_{L⁴} ≪ (log X)^{15/4} by (3.14). Both exceptional sets are O(X^{1−c}).

**Model–model term.** By (4.1) and Proposition C (with η = ε/20),
```
Σ_I d₂^♯(n)d₂^♯(n+g) = H·(σ_{−1}(g)/ζ(2))·(log x)²·(1+o(1)) + O_ε(X^{ε/5}) + O_ε(H² log X / X),
```
where O_ε(X^{ε/5}) = o(H) is the lattice boundary error of (4.1) and O_ε(H² log X / X) = o(H) accounts for replacing P_m(log n) by P_m(log x) across the window (slope 1/(ηt), degree 1; valid since H ≤ X^{1−ε}). Since H ≤ X^{1−ε}, log x = log X + O(H/X) replaces (log x)² by (log X)²(1+o(1)).

**Conclusion.** Combining, outside one set of measure O(X^{1−c}),
```
Σ_I d₂(n)d₂(n+g) = (σ_{−1}(g)/ζ(2))·(log X)²·H·(1 + o(1)).
```
which is Theorem A. ∎

**Remark (why this does not reach primes).** d₂ is not 1_ℙ; Theorem A is a divisor statement. Its value is twofold: it settles the fixed-shift quantifier gap against [PSW] in its range with an explicit constant, and it validates the three-part synthesis (quantitative U² × dual bound × exact model computation) that would be reusable for other weights.

---

## 6. Proof of Theorem D

Write N = |I| = H ≥ X^{7/12+ε}, e = Λ − Λ♯, and c_R = P(R)/φ(P(R)) ~ e^γ log R (Mertens). Both mixed terms are handled identically; we bound T = Σ_{n∈I} e(n)·Λ♯(n+2) = c_R·[Σ_{n∈I} Λ(n)1_{(n+2,P(R))=1} − c_R·Σ_{n∈I} 1_{(n,P)=1}1_{(n+2,P)=1}] (the no-shift analogue is elementary: all primes in I exceed R, so Σ_{n∈I,(n,P)=1}Λ(n) = θ(I) = N + O(N exp(−c₀√log N)) for an absolute constant c₀ > 0, and the rough-count follows from the fundamental lemma with s = log N / log R → ∞).

For the shifted piece T′ = Σ_{p∈I, (p+2,P)=1} log p:

1. **Bonferroni truncation** to ω(d) ≤ k = log log N. The remainder splits: the odd-d part is ≪ N·e_{k+1}({1/(q−1)}) ≤ N(log log R)^{k+1}/(k+1)! = N(log N)^{−log log log N + O(1)} ≪ N/(log N)^{0.3}; the even-d part has O(log N) per term and at most exp((log N)^{0.1}loglog N) ≤ N^{1/2} terms. The needed moduli satisfy d ≤ R^k = exp((log N)^{0.1}loglog N) = N^{o(1)}.

2. **Primes in APs to modulus d = N^{o(1)}**: the non-exceptional-zero part contributes ≪ N·exp(−c log N/log d)·log²N ≪ N/(log N)^A; a possible Siegel zero contributes N^β·log N·log d/φ(d), and Siegel's lower bound 1−β ≫ 1/(√d log²d) (ineffective but sufficient as an upper bound) together with the 1/φ(d) suppression gives ≪ N·log N·log d·exp(−(log N)^{0.1}loglog N)/d ≪ N/(log N)^A for every fixed A.

3. **Main term and tail**: by Mertens, ∏_{3≤q≤R}(q−2)/(q−1) ~ 2e^{−γ}/log R, so the main term is θ(I)·2e^{−γ}/log R, and multiplied by c_R = e^γ(log X)^{0.1}-type factor this matches the classical twin-constant structure 2C₂ at the level recorded in [round report ROUND59 §4.1]; the tail over d > R^{log log N} is ≪ (log N)^{−(log log log N)²/2}·log R ≪ N^{o(1)} relatively (Chernoff in the 1/φ-weight).

Every error is ≪ N/(log N)^A; the short-interval PNT input (Ingham, H ≥ X^{7/12+ε}) covers the window range used. ∎

**Remark (honest boundary).** Theorem D discharges the two mixed terms of the model-transfer expansion; the core term Σ_n e(n)e(n+2) = o(N) is, by the Selberg-sieve computations of [round report ROUND56], *equivalent* to the Hardy–Littlewood twin asymptotic ΛΛ = 2C₂N + o(N). No reduction of the twin prime conjecture is claimed.

---

## 7. References

- [MRTT] K. Matomäki, M. Radziwiłł, X. Shao, T. Tao, J. Teräväinen, *Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*, arXiv:2411.05770; Invent. Math. 244 (2026), 967–1091 — Theorem 1.1(iii) remark (quantitative U², H ≥ X^{1/3+ε}); (1.2)–(1.3) models; (1.4) maximal convention; (1.12) constants; Prop. 8.1/Cor. 8.2.
- [MRTT1] K. Matomäki, X. Shao, T. Tao, J. Teräväinen, *Higher uniformity of arithmetic functions in short intervals I. All intervals*, Forum Math. Pi 11 (2023), e29; arXiv:2204.03754 — Λ♯ = Cramér model; (3.14) d_k^♯ ≪ d_k; (3.16)–(3.17) congruence main terms.
- [PSW] J. Pliego, Y.-C. Sun, M. Wang, *Local divisor correlations in almost all short intervals*, arXiv:2503.02962 — double a.e. (x,h); Theorem 1.2.
- [MRT1] K. Matomäki, M. Radziwiłł, T. Tao, *Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges*, arXiv:1707.01315; Proc. LMS (2019).
- [MRT2] K. Matomäki, M. Radziwiłł, T. Tao, *An averaged form of Chowla's conjecture*, arXiv:1503.05121; Alg. Number Th. 9 (2015).
- [Teräväinen26] J. Teräväainen, *Quantitative Gowers uniformity of the primes in intervals of length X^{5/8+ε}*, arXiv:2610.03707 — Theorem 1.1 (Λ̃_w); Λ♯ = Λ_w at w = R.
- [Shiu] P. Shiu, *A Brun–Titchmarsh theorem for multiplicative functions*, J. reine angew. Math. 313 (1980), 161–170.
- [Ingham] A. E. Ingham, *A mean-value theorem for prime numbers*, Quart. J. Math. Oxford (2) 11 (1939) — short-interval PNT at H ≥ X^{7/12+ε} (as used here); classical fixed-shift divisor-correlation error terms.
- [Hausdorff–Young] the Hausdorff–Young theorem (ℤ → 𝕋, p ∈ [1,2]).
- [Montgomery] H. L. Montgomery, *Ten lectures on the interface between analytic number theory and harmonic analysis*, for the Gowers–Fourier identity context (the identity itself is definitional).

Companion round reports (Chinese, with verbatim referee verdicts): docs/ROUND58 (L_mm), ROUND59 (P213/P214/P215/P216 + novelty), ROUND60–64 (small-H track, closed as blocked; C-46).

---

## 8. Scope statement

This preprint does not prove or disprove the twin prime conjecture. Theorem A concerns the divisor function; Theorem D closes two terms of a chain whose remaining core is equivalent to the conjecture. All constants and ranges above were audited by independent fresh-context referees; corrections to earlier drafts (the dual-norm direction, the design-cancellation bookkeeping, the η-range of the error budget) are recorded in docs/REPORT.md §10.3.
