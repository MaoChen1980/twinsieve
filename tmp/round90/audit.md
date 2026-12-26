# Referee audit — Round 90, P238 (closed form of PSW's averaged shifted-divisor constant)

## VERDICT: ACCEPT WITH CORRECTIONS

P238's mathematical content is **correct and now independently verified**: I re-derived
every step by hand from PSW's own residue definitions, re-proved the master local identity
end-to-end, and confirmed everything in exact rational arithmetic with my own code (written
from scratch in `E:\tmp\r90referee\`, outside the repo — grid, routes, and spots all chosen
independently of the Prover's). The corrections required are about **documentation of the
verification machinery**, not about the proposition: gate (c)'s "rigorous exact tail bounds"
certificate has three formally unaccounted tails (quantified below — all numerically
negligible, and the identity does not rest on gate c anyway); one grid description in 限定
item 4 overstates p ≤ 11 where the monotonicity check runs on p ∈ {2,3,5}; and the
committed 7/3 must be replaced by 5/3 in ten files (list in §5).

---

## 0. Provenance check (read first)

All verbatim anchors were re-verified by fixed-string search **in the raw archived HTML**
(`tmp/round89/psw_full.html`, `mrt1_full.html`, `mrt2_full.html`), not just the extracted
text files: PSW's `F_{k,q0,q1}(s)=\sum_{(n,q1)=1}d_k(q0n)/n^s`, `P=\text{Res}_{s=1}x^sF/s`
(count = 2 each), the printed (4.18) with its second product verbatim
`\prod_{\begin{subarray}{c}p|q_{0}\\ p^{i_p}||q_{0}\end{subarray}}` — over **p|q0 only, no
p∤q1 exclusion** (misprint confirmed at the raw-LaTeX level), (4.22) verbatim, PSW Thm 1.2
("c_{k,l,h} > 0 is some explicit constant defined in (4.22)"), PSW Lemma 4.5 with main term
`c_{h,k,l}H_1(\log X)^{k+l-2}` (psw_text.txt line 935-941; note its quantifier is
"k ≥ l ≥ 2" while Thm 1.2 says k,l ≥ 2 — a PSW-internal cosmetic inconsistency, harmless);
MRT-II `C_{k,l,h}\coloneqq\frac{1}{\Gamma(k)\Gamma(l)}\prod_p\mathfrak{S}_{k,l,p}(h)` with
Thm 1.1(i) main term `C_{k,l,h}\cdot X(\log X)^{k+l-2}` (mrt2_text.txt ~140-155); MRT-I
eq. (11), footnote `\mathbb{E}d_{k,p}(\mathbf{n})=(1-1/p)^{1-k}`, the
`\mathfrak{S}_{k,l,p}(h)` expectation definition, and Ingham's
`(6/\pi^2\sum_{d|h}1/d)t^2` (mrt1_text.txt ~226-249). Extraction is faithful.

## 1. Re-derivation of a_{k,q0,q1} and A_k — PASS

- **Corrected (4.18) re-derived independently by hand** (G(1)-route: F = ζ^k·G with
  L_p = d_k(p^i)·(1−1/p)^k at p|q1 slots, (1−1/p)^k·Σ_{j≥0}d_k(p^{i+j})p^{−j} at p|q0,p∤q1
  slots, (1−1/p)^{−k} elsewhere; residue of x^sζ^kG/s = x·c_{−k}(\log x)^{k−1}/(k−1)!+⋯).
  Matches the Prover's Step 1 (proof.md lines 56-58) and round-89 audit C2 formula.
- **Five independent closed-form residue spots** (hand factorizations of F, exact, no
  truncation): a_{2,3,3} = 8/9 (F = 2ζ²(1−3^{−s})²), a_{2,4,2} = 3/4, a_{3,2,2} = 3/16
  (note: 3·(1/2)³/**2!** — the (k−1)! is global), a_{2,6,3} = 4/3, a_{3,6,2} = 19/48.
  All agree with the formula. The Prover's grid (k ≤ 5, q0 ∈ {1,2,3,4,6,9,12},
  q1 ∈ {1,2,3,5,6,9} vs their residue-route) also passed in their script.
- **Misprint harmlessness re-verified**: (4.19) holds verbatim for the corrected
  coefficient, using d_k(p^{i+j}) ≤ d_k(p^i)d_k(p^j) (submultiplicativity) — so PSW's proof
  is unaffected and their theorem produces the corrected-(4.22) constant (round-89 referee
  C2 logic confirmed).
- **A_k structure**: A_k(q) = B_k(q)/(k−1)! with B_k multiplicative — hand-verified
  (B_k(p^e) = (1−t)^k[T_e − d_k(p^{e−1})t^e/(1−t)] collapses to (1−t)^{k−1}N_k(e) by
  Pascal: d_k(p^j) − d_k(p^{j−1}) = d_{k−1}(p^j)). Machine checks (mine + theirs) agree:
  A_k(p^e) = (1−t)^{k−1}Σ_{j≥e}C(j+k−2,k−2)t^j/(k−1)! for k = 2..7, p ≤ 13, e ≤ 6;
  A_k(1) = 1/(k−1)!; A₂(p^e) = p^{−e}; A_k(p) = r_{p,k}/(k−1)!.
- **A_k NOT multiplicative for k ≥ 3 — reason verified**: since A_k = B_k/(k−1)! with
  B_k(1) = 1, multiplicativity of A_k forces (k−1)!² = (k−1)!, i.e. k = 2. Exact
  counterexamples: A₃(4) = 1/4 ≠ 9/64 = A₃(2)²; A₄(9) = 11/162 ≠ 361/26244 = A₄(3)²;
  A₅(4) = 13/384 ≠ 25/16384. The (k−1)!^{−1} in a_{k,q0,q1} is global, so per-prime
  aggregation with A would factor it once per prime — the B-normalization is the only
  correct Euler object. (The proof.md line 100-103 "collapse to 0" narrative is loose as
  written — it is correct under the reading "each ΓΓ-renormalized A-factor tends to
  1/ΓΓ < 1"; the naive A-product itself converges, but to the wrong constant. Wording only,
  non-load-bearing.)

## 2. Crux identity F_p(h) = x^K·I_{p,h} — PASS (analytically and by machine)

- **The Prover's Step 4 analytic proof verified line by line** (proof.md lines 105-134):
  (a) F_p = 1 + x^K[(1−t)Σ_{e=1}^{a}t^{−e}N_k(e)N_ℓ(e) − t^{−a}N_k(a+1)N_ℓ(a+1)] — correct
  from the c_{p^e} local values and B_r(e) = x^{r−1}N_r(e); (b) geometric-sum swap gives
  Σ_{e≤min(a,i,j)}t^{−e} = (t^{−min}−1)/(1−t); (c) the third term cancels the min(i,j) > a
  region of the first exactly, leaving (†); (d) the i=0∨j=0 slice of (‡) is
  x^{1−k}+x^{1−ℓ}−1 and the correction product is (x^{1−k}−1)(x^{1−ℓ}−1), summing to x^{−K}
  — I expanded x^{−K} − x^{1−k} − x^{1−ℓ} + 1 + x^{1−k} + x^{1−ℓ} − 1 = x^{−K} myself; the
  a = 0 case also checks (F_p(0) = 1 − (x^{1−k}−1)(x^{1−ℓ}−1)x^K = x^{k−1}+x^{ℓ−1}−x^K).
  (e) Tonelli d_k(p^v) = Σ_{i≤v}d_{k−1}(p^i) (hockey stick, machine-checked to v ≤ 40),
  coset measure meas{v(u) ≥ i, v(u+h) ≥ j} = t^{max(i,j)}·1_{min(i,j) ≤ a} (CRT for
  non-coprime moduli), max-layer grouping gives (‡) — I re-derived the max-layer form
  myself: I(a) = Σ_{m≤a}t^m[d_{k−1}(p^m)d_ℓ(p^m) + d_k(p^{m−1})d_{ℓ−1}(p^m)] +
  d_ℓ(p^a)N_k(a+1) + d_k(p^a)N_ℓ(a+1), matching their `I_closed`.
- **My own machine grid (independent code)**: F_p == x^K·I_{p,h} for k,ℓ ∈ {2,3,4,5,6},
  p ∈ {2,3,5,7,11,13}, a ≤ 10 — **1650 points, 0 mismatches**, with I computed by THREE
  routes I wrote from scratch: (α) my max-layer closed form; (β) raw inclusion–exclusion
  sum of d_k(p^s)d_ℓ(p^{s′})Δ²M(s,s′) with M = t^{max}·1_{min≤a} plus exact row/column
  tails (Δ²M vanishes identically outside rows/cols s = a — verified by hand, so no
  Tonelli/hockey used); (γ) exact residue-class brute force over Z/p^N (N ≤ 16, both
  boundary classes summed analytically) at 10 spots incl. (5,3,7,2), (6,4,2,3), (2,5,11,4),
  (2,2,13,4) — all three routes agree to the last bit of the Fraction. This grid is
  different from and larger than the Prover's (theirs: k,ℓ ≤ 5, p ≤ 11, a ≤ 12).

## 3. The Prover's script — 55/55 confirmed, checks genuinely exact; gate (c) certificate NOT literally rigorous

- `python -I tmp/round90/verify_constants.py` runs clean: **55/55, 0 fail** (I counted the
  `check()` call sites: 55). All comparisons are exact Fractions (floats appear only inside
  `print`); the "brute force" is an exact residue-class sum, as claimed.
- **Gate (c)'s "rigorous exact tail bounds" do not literally hold as certified.** Three
  omissions in `rigorous_tail` (verify_constants.py lines 485-519):
  1. `Wtot` sums the majorant only over e = 1..11 (line 500: `for e in range(1, 12)`) —
     the true majorant product needs all e ≥ 1; the omitted e ≥ 12 mass is ≈ 3.2e−7 (2,2),
     3.5e−6 (3,3), 1.2e−3 (5,5) at h = 120 (computed by me).
  2. `s2` sums primes only up to 30000 (line 514) — primes ≥ 30007 are unaccounted
     (≤ 4/30007 ≈ 1.33e−4 by my own majorant A_k_bound(p,1) = 1/(p(k−1)) for k ≥ 3).
  3. The quadratic term `t2 = 2·s2 + s2²` is not a formally valid bound of the A-scale
     prime-tail deviation, which needs the ΓΓ-scaled `ΓΓ·U²` (for (5,5): s2² = 1.2e−6 vs
     formally needed ΓΓ·U² = 7.0e−4 — 576× short as a *certificate*).
  All three are drowned in the actual slack (their bound ≈ 3.0 / 1.8 / 55.7 at
  (2,2)/(3,3)/(5,5), h = 120, vs observed diffs ≪ 1). **The identification does not rest on
  gate c**: the identity is proved analytically (§2) and machine-exact locally. I ran my
  OWN fully rigorous end-to-end check on my grid — partial Dirichlet sum
  Σ_{q≤600}c_q(h)A_k(q)A_ℓ(q) (definitional a) vs ∏_{p≤309}x^K I_{p,h}/ΓΓ, with a tail
  bound covering ALL e ≥ 1 (closed form Σ_{e≥1}β = [(1−t)^{−(r−1)}−1]/(r−1)), ALL non-smooth
  q ≤ 600 exactly, and a closed-form prime-tail bound — for (k,ℓ) ∈ {(2,2),(2,5),(5,3),(6,4)}
  × h ∈ {1,7,12,210}: **prod == dic exactly in all 16 cases, and |psum − prod| ≤ my bound in
  all 16** (margins 8e−3 … 5e−8). Correction C1 below repairs the wording.
- Minor: "gate d" in the script is the vacuous `check(..., True)` (line 651) — a marker,
  not a check; its content is carried by Step 5 + the G3 grid (both verified here).

## 4. Normalization dictionary — PASS, anchors verbatim

- **Step 5 verified analytically by me**: 𝔖_{k,ℓ,p}(h) := 𝔼[d_{k,p}(n)d_{ℓ,p}(n+h)]/
  (𝔼 d_{k,p}·𝔼 d_{ℓ,p}) with 𝔼 d_{k,p} = (1−t)Σ_e d_k(p^e)t^e = (1−t)^{1−k} (MRT-I's own
  footnote, verbatim on disk) gives 𝔖_{k,ℓ,p}(h) = I_{p,h}·x^{k+ℓ−2} = F_p(h) by the master
  identity. Hence c_{h,k,ℓ} = ∏F_p/ΓΓ = 𝔖_{k,ℓ}(h)/(Γ(k)Γ(ℓ)) = MRT-II's C_{k,ℓ,h}
  (their Thm 1.1(i) constant is *defined* by that formula — quoted verbatim) and equals
  MRT-I (11)'s predicted leading coefficient t^{k−1}t^{ℓ−1}∏𝔖/(ΓΓ)-form term by term.
  MRT-II's "𝔖 defined in [17]" resolves to MRT-I's definition — consistent.
- **(2,2) ζ(2) consistency**: Γ(2)Γ(2) = 1, so c_{h,2,2} = 𝔖_{2,2}(h) =
  ∏_p(1−t²)(1+t+⋯+t^a) = ζ(2)^{−1}σ_{−1}(h) — the ζ(2)^{−1} enters through the Euler
  product ∏_p(1−p^{−2}), NOT through ΓΓ (which is 1 here). Exactly P237's constant and
  Ingham's (6/π²)σ_{−1}(h) (6/π² = 1/ζ(2) — consistent). Gate a passed in their script and
  in my checks.
- **Gate b vs P235**: F_p(0) = x^{k−1}+x^{ℓ−1}−x^K = 1 − r_{p,k}r_{p,ℓ} (hand-verified two
  ways), so c_{k,ℓ,1} = C_{k,ℓ}/((k−1)!(ℓ−1)!) with C_{k,ℓ} = ∏(1−r_{p,k}r_{p,ℓ}) =
  𝔖_{k,ℓ}(1) — exactly P235/P232's Prop 6.1 (docs/papers/short-interval-all-divisor-
  correlations.md §6, read on disk), and the minorant constant 𝔖/(2^KΓΓ) is its 2^{−K}
  fraction, confirming proof.md §5.1's consequence paragraph. Their gate b passed
  (k,ℓ ≤ 6, p ≤ 11; six full-product pairs truncated at p ≤ 149 consistently on both
  sides).

## 5. The 7/3 → 5/3 correction — CONFIRMED; ten committed files carry 7/3

Recomputed exactly: Σ_{j≥0}d(3^{1+j})/3^j = Σ_{j≥0}(j+2)/3^j = 2/(1−t) + t/(1−t)² at
t = 1/3 = **15/4** (the round-89 documents' 21/4 corresponds to Σ(j+3)/3^j, i.e. an
off-by-one in the divisor value d(3^{j+1}) = j+2). So the printed (4.18) at (2,3,3) gives
(4/9)·(15/4) = **5/3**, not 7/3. The misprint verdict is unaffected either way
(residue-forced 8/9 ≠ 5/3 ≠ 7/3), and the Prover's proof.md/summary.md already state 5/3.
The Prover's own script confirms: `a_printed(2,3,3) == 5/3` exactly.

**Every committed file carrying the wrong 7/3** (all git-tracked; fix list for the writer):

| file | line(s) |
|---|---|
| `tmp/round89/proof.md` | 84, 177 |
| `tmp/round89/audit.md` | 83, 192 |
| `tmp/round89/summary.md` | 6 |
| `tmp/round89/sources/psw-2503.02962.md` | 38 |
| `docs/ROUND89-psw-averaged-short-interval-asymptotic.md` | 64 (with the (4/9)(21/4) arithmetic) |
| `docs/REPORT.md` | 4110 (P237 ledger row) |
| `docs/REPORT.html` | 9970 (same row) |
| `docs/LEDGER-COVERAGE-MAP.md` | 43 |
| `docs/papers/short-interval-additive-divisor-minorant.md` | 428 |
| `docs/papers/short-interval-additive-divisor-minorant.html` | 374 |

(The "7/3" hits in docs/ROUND50-*, docs/ROUND47-*, papers/singular-series-calculus.*,
REPORT.md:2867, REPRODUCE.md:189 are unrelated quantities or substrings like "17/30" — not
carriers. docs/papers/short-interval-all-divisor-correlations.md does not carry 7/3.)

## 6. ρ_p saturation claims — all five values exact; honesty statement adequate

- **Five exact p = 2 values confirmed by my own route** (Newton-series closed form of
  I(∞) = (1−t)Σ_{s≥0}d_k(p^s)d_ℓ(p^s)t^s, exact via forward differences — no truncation;
  cross-checked against the 120-term cutoff and against my α-route limit
  I(∞) = Σ_{m≥0}t^m[d_{k−1}(p^m)d_ℓ(p^m) + d_k(p^{m−1})d_{ℓ−1}(p^m)]):
  ρ_2(∞) = 2, 16/5, 52/7, 40/9, 5136/31 for (2,2),(3,2),(3,3),(4,2),(5,5). I(0) = 3, 5, 7,
  9, 31 respectively; e.g. at (4,2): I(∞) = 40 by row-sum
  Σ(i+1)(i+2)²2^{−i−1} = (26+30+16+8)/2. All five match the Prover's claimed values
  exactly.
- **Collapse ρ_p(a) = 1+⋯+t^a ⟺ k = ℓ = 2**: ⇐ direction analytic ((1−t²)(1+⋯+t^a)
  closed form; also P237/Lemma-2 route) — re-verified; ⇒ direction falsified exactly on my
  grid at (2,3),(3,2),(3,3),(4,2),(5,2) for p ∈ {2,3,5}, a ≤ 5 (Prover: ρ_2(1) = 9/5 ≠ 3/2
  at (3,2); 59/59 h ∈ [2,60] full-constant falsifications at (3,2),(3,3),(4,2)). The 限定
  (proof.md §6.4) states this honestly ("machine-verified… falsified exactly at…; a
  general-(k,ℓ) analytic proof of monotonicity is not written").
- **Non-saturation claims consistent**: ρ_p(∞) < ∞ bounded per prime while σ_{−1}(h)
  grows like log log h (Gronwall) and σ_{0}(p^a) = a+1 is unbounded — so the P233-type
  σ_{−1}(g) shift factor is indeed a k = ℓ = 2 special feature on the averaged side.
  Saturation/monotonicity themselves are machine-verified (exact grid), as disclosed.
- **Nit (correction C2)**: 限定 item 4 says the grid is "(k, ℓ ≤ 5, p ≤ 11, a ≤ 30)" but
  the script's monotonicity check runs on p ∈ {2,3,5} (a ≤ 30) and the saturation-gap check
  on p ∈ {2,3} (a ∈ {12,20,30}); p ≤ 11 is the positivity grid. Fix the sentence.

## 7. Scope honesty — PASS

- **Preprint risk inherited, constant independent of PSW's proof**: verified — Steps 1-5
  use only PSW's *definitions* (F, residue P, (4.22), Ramanujan c_q) plus the negative
  binomial series; no step imports PSW's argument. The (4.19)-harmlessness re-derivation
  (§1 above) closes the "their proof produces the corrected constant" link. If further
  misprints exist in PSW §4, only the shape/range weakens, as 限定 item 1 says.
- **Averaged-only**: P238 says nothing pointwise in x or at a fixed (x,h) — both PSW Thm
  1.2 and MRT-II Thm 1.1(i) are h-averaged; proof.md §6.2 and summary item 23-24 state this;
  MRT-I (11) is correctly described as a heuristic for the pointwise polynomial, and PSW's
  Conjecture-1.1 leading coefficient remains unnamed/untouched (no overclaim).
- **P228 stays withdrawn** (§6.3); no upgrade claimed for P227/P232/P233/P236.
- Corollary (iii) c_{h,k,ℓ} > 0 is actually analytic (I_{p,h} ≥ ∫1·1 du = 1 > 0 since
  d_k(p^v) ≥ 1 pointwise, and ∏|F_p − 1| < ∞ by Step 3) — worth one line in proof.md, since
  the script only grid-checks positivity (suggestion, not mandatory).
- Statement quantifiers: P238 is stated for all fixed k,ℓ ≥ 2, h ≥ 1 — legitimate because
  both sides are explicit formulas defined at every such triple; no quantifier overreach.
  (MRT-II's theorem itself assumes k ≥ l ≥ 2, but the constant formula is symmetric under
  (k,d_k) ↔ (ℓ,d_ℓ); the identification is between formulas, not theorems.)

## Corrections (for the writer; none affects the proposition)

- **C1 (mandatory, wording)**: proof.md gate (c) lines 169-175 / summary item 14: replace
  "rigorous *exact* tail bounds" by either (a) a repaired certificate (add the closed-form
  Σ_{e≥1}β tail, the p ≥ 30007 tail, and the ΓΓ-scaled quadratic term — my script in
  E:\tmp\r90referee\ref_audit_4.py shows the repair passes) or (b) an honest sentence that
  the certificate has three numerically-negligible unaccounted tails and that the
  identification rests on the analytic Step 4 + exact local grids (this audit's §3).
- **C2 (mandatory, factual doc)**: 限定 item 4 grid description: monotonicity/saturation
  grid is p ∈ {2,3,5} / p ∈ {2,3}, not "p ≤ 11" (that is the positivity grid).
- **C3 (mandatory, number)**: replace 7/3 → 5/3 (and (4/9)(21/4) → (4/9)(15/4)) in the ten
  files of §5.
- **C4 (suggested, not mandatory)**: one-line analytic proof of corollary (iii) positivity
  (I_{p,h} ≥ 1); note that gate d's script check is a vacuous marker; soften the "collapse
  to 0" sentence at proof.md lines 100-103; note PSW Lemma 4.5's k ≥ l ≥ 2 quantifier.

## What P238 does NOT prove

1. **Nothing pointwise in x.** The asymptotic behind c_{h,k,ℓ} (PSW Thm 1.2) is an L¹
   statement over (x,h) ∈ (X,2X] × (0,H₂]; no claim at a prescribed x, and the exceptional
   set may concentrate arbitrarily. The pointwise leading coefficient of Conjecture 1.1 at
   a fixed (x,h) remains open; MRT-I (11) stays a heuristic.
2. **Nothing for a fixed shift.** PSW's theorem averages over h; a single fixed h is not
   isolated by P238 (only the constant *indexed* by that h is evaluated). P227/P232/P233/
   P236's pointwise/shift-uniform claims are neither upgraded nor touched.
3. **No prime, Λ, or twin content** — pure shifted-divisor correlation constants.
4. **P228 stays withdrawn and open.** The localized dispersion barrier (Kloosterman/
   spectral large-divisor cancellation, two powers of X short via differencing O(X^{2/3+ε})
   global error) is untouched. The minorant's 2^{−K} gap is *explained on average*
   (c_{k,ℓ,1} = 𝔖/(ΓΓ) is now theorem-level via peer-reviewed MRT-II normalization), not
   *closed pointwise*; a pointwise minorant at the full 𝔖/(ΓΓ) remains open.
5. **Shape/range risk inherited from PSW arXiv:2503.02962v1** (unrefereed, one confirmed
   misprint in (4.18), corrected here per PSW's own residue definitions). If further §4
   misprints exist, the averaged theorem behind c weakens — the *constant evaluation*
   (Steps 1-5) would survive, being definition-based.
6. **h-dependence fine print**: the collapse-converse (k+ℓ > 4 ⟹ no σ_{−1}-behavior),
   per-prime saturation, and monotonicity of ρ_p(a) are exact-grid facts (k,ℓ ≤ 5(6),
   p ≤ 5/11, a ≤ 30/12) plus an explicit gap formula checked on the grid — not general
   analytic theorems, as 限定 item 4 (after C2) correctly states.
7. **No fixed-h asymptotic, no minorant upgrade, no new error terms**: P238 evaluates a
   constant; it adds no error-term technology, no dispersion, no one-sided bounds.

---
Referee verification artifacts (outside the repo, `E:\tmp\r90referee\`): `ref_audit_1.py`
(a-spots, 5/3, A_k structure), `ref_audit_2.py` (master identity 1650-pt grid, 3-route
brute force, ρ_p(∞) Newton-exact, collapse grid), `ref_audit_4.py` (end-to-end 16 rows with
fully rigorous tails; gate-c forensics). All `python -I`, Fractions only. Repo modified only
by this file.
