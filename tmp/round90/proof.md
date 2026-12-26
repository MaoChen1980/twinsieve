# Round 90 — P238: closed form of PSW's averaged constant for all k, ℓ ≥ 2 and all h ≥ 1

**Prover round:** 90 (2026-12-26). **Mode:** pure theory; no numerics. All checks are exact
rational algebra (`verify_constants.py`, run with `python -I`; Fractions only; the one
"brute force" is an *exact* residue-class sum over Z/p^N, not a float). **Result: the
four consistency gates all close; P238 is proved.**

## 0. Provenance and archive discipline

All source statements were read from the local archives committed in 107fc2f
(`tmp/round89/psw_full.html`, `mrt1_full.html`, `mrt2_full.html`, `walsh_full.html`);
text extracted with `extract_text.py` (HTML parsed as data, math read from `alttext`
LaTeX) into `psw_text.txt`, `mrt1_text.txt`, `mrt2_text.txt`. Verbatim anchors:

- PSW Thm 1.2 and (4.22) (`psw_text.txt` lines 118, 927):
  c_{h,k,l} = Σ_{q≥1} c_q(h)·(Σ_{q0q1=q} μ(q1)a_{k,q0,q1}/(q0 φ(q1)))·(Σ_{q0q1=q} μ(q1)a_{l,q0,q1}/(q0 φ(q1))),
  and Lemma 4.5 confirms the main term c_{h,k,l}·H₁(log X)^{k+l−2} (note: Lemma 4.5's own
  quantifier is "k ≥ l ≥ 2" while Thm 1.2 says k, l ≥ 2 — a PSW-internal cosmetic
  inconsistency, harmless).
- PSW's residue definitions (`psw_text.txt` 875–884):
  F_{k,q0,q1}(s) = Σ_{(n,q1)=1} d_k(q0 n)/n^s,  P_{k,q0,q1}(x) = Res_{s=1} x^s F(s)/s.
- PSW printed (4.18) (lines 888–893): a_{k,q0,q1} = (k−1)!^{−1}∏_{p|q0q1}(1−1/p)^k
  ∏_{p|q0, p^i||q0}(Σ_{j≥0} d_k(p^{i+j})/p^j) — **misprint** (second product ignores p|q1).
- MRT-II Thm 1.1(i) + constant (`mrt2_text.txt` 140–155): C_{k,l,h} := Γ(k)^{−1}Γ(l)^{−1}∏_p 𝔖_{k,l,p}(h),
  main term C_{k,l,h}·X(log X)^{k+l−2}.
- MRT-I Remark 1.2 + (11) (`mrt1_text.txt` 226–249): leading term of P_{k,l,h}(t) is
  (t^{k−1}/(k−1)!)(t^{l−1}/(l−1)!)(∏_p 𝔖_{k,l,p}(h)); Ingham: (6/π²)Σ_{d|h}1/d · t²;
  footnote: 𝔼 d_{k,p}(n) = (1−1/p)^{1−k}; 𝔖_{k,l,p}(h) := 𝔼[d_{k,p}(n)d_{l,p}(n+h)]/(𝔼 d_{k,p} 𝔼 d_{l,p}).

## 1. Statement (ledger form)

> **P238 (closed form of PSW's averaged shifted-divisor constant).** Let k, ℓ ≥ 2 and
> h ≥ 1 be fixed, d_r the r-fold divisor function, Γ(r) = (r−1)!. Define
> A_k(q) := Σ_{q0 q1 = q} μ(q1) a_{k,q0,q1}/(q0 φ(q1)), where a_{k,q0,q1} is the leading
> coefficient of P_{k,q0,q1}(x) = a(log x)^{k−1} + O((log x)^{k−2}) for PSW's residue-defined
> P (i.e. (4.18) **corrected** for the (n,q1)=1 constraint; see Step 1). Then PSW's (4.22)
> evaluates in closed form:
>
> **c_{h,k,ℓ} = 𝔖_{k,ℓ}(h) / (Γ(k)Γ(ℓ))**,   𝔖_{k,ℓ}(h) := ∏_p (1−p^{−1})^{k+ℓ−2} I_{p,h},
> I_{p,h} := ∫_{Z_p} d_k(p^{v_p(u)}) d_ℓ(p^{v_p(u+h)}) du  (Haar measure),
>
> i.e. **c_{h,k,ℓ} equals, term by term, MRT-II's explicit constant C_{k,ℓ,h} of Theorem 1.1(i)**.
> Corollaries: (i) c_{h,2,2} = σ_{−1}(h)/ζ(2) for every h (P237); (ii) c_{k,ℓ,1} =
> C_{k,ℓ}/((k−1)!(ℓ−1)!) with C_{k,ℓ} = ∏_p(1−r_{p,k}r_{p,ℓ}) (P235); (iii) c_{h,k,ℓ} > 0.

## 2. Derivation (four steps; each machine-verified exactly)

Throughout t = 1/p, x = 1−t, K = k+ℓ−2, d_r(p^e) = C(e+r−1, r−1). The identity
Σ_{s≥0} C(s+r−1, r−1) t^s = (1−t)^{−r} (negative binomial) and its shift form
Σ_{s≥E} C(s+r−1,r−1) t^s = (1−t)^{−r} − Σ_{s<E} C(s+r−1,r−1) t^s are the only series facts used.

**Step 1 (re-derivation of a_{k,q0,q1}; misprint confirmed, one number corrected).**
The coefficient function n ↦ 1_{(n,q1)=1} d_k(q0 n) is a product of local factors, so
F_{k,q0,q1}(s) = ∏_p L_p(s) with L_p = d_k(p^i) (p|q1 slot, i = v_p(q0): (n,q1)=1 kills
v_p(n) ≥ 1), L_p = Σ_{e≥0} d_k(p^{i+e}) t^e·(1−p^{−s})^k-normalized (p|q0, p∤q1),
L_p = (1−p^{−s})^{−k} (p∤q0q1). Since F = ζ(s)^k·G(s) with G regular at s = 1,
x^sF(s)/s = x·c_{−k}((log x)^{k−1}/(k−1)! + ⋯) with c_{−k} = G(1) = ∏_p L_p(1), whence

a_{k,q0,q1} = (k−1)!^{−1} ∏_{p|q0q1} (1−1/p)^k ·
  [∏_{p|q0, p∤q1, p^i||q0} Σ_{j≥0} d_k(p^{i+j})/p^j] · [∏_{p|q0q1, p|q1, p^i||q0} d_k(p^i)].

This is the round-89 referee's corrected formula, re-derived here from PSW's own
definitions. Checks (exact): a_{2,3,3} = 8/9 both by this formula and by the direct
residue computation F_{2,3,3}(s) = 2ζ(s)²(1−3^{−s})² (F route coded independently);
the **printed** (4.18) gives (4/9)·Σ_{j≥0}(j+2)/3^j = (4/9)(15/4) = **5/3 ≠ 8/9**.
*Note:* the round-89 documents state the printed value as 7/3 (they evaluate
Σ_{j≥0}d(3^{1+j})/3^j as 21/4); the correct value is 15/4, so the printed coefficient is
5/3. The misprint diagnosis itself (printed ≠ 8/9 = residue-forced) is unchanged, and
harmless to PSW's proof (their argument evaluates the residue-defined P). Formula grid
check: corrected a == independent residue-route a for all (k,q0,q1) with k ≤ 5,
q0 ∈ {1,2,3,4,6,9,12}, q1 ∈ {1,2,3,5,6,9}.

**Step 2 (A_k closed form; the (k−1)!^{−1} is global, so A_k is *not* multiplicative for k ≥ 3).**
Write a_{k,q0,q1} = (k−1)!^{−1} ∏_p b_p(i_p, j_p) and define the *multiplicative* function
B_k(q) := Σ_{q0q1=q} μ(q1) ∏_p b_p(i_p, j_p)/(q0 φ(q1)) — the (k−1)!^{−1} factors out of
the whole sum, so **A_k(q) = B_k(q)/(k−1)!** (for k = 2 these coincide, which is why
P237 saw A₂ = 1/q = multiplicative). For prime powers, summing the two allowed
decompositions (i, j) = (e, 0), (e−1, 1):

A_k(p^e) = (k−1)!^{−1}(1−t)^k[ Σ_{m≥e} C(m+k−1,k−1) t^m − C(e+k−2,k−1) t^e/(1−t) ].

Using (1−t)R_e − C(e+k−2,k−1)t^e = Σ_{m≥e} C(m+k−2,k−2) t^m (a two-term telescoping
with Pascal's identity C(n,k−1) − C(n−1,k−1) = C(n−1,k−2)), this collapses to

**A_k(p^e) = (1−p^{−1})^{k−1}/(k−1)! · Σ_{j≥e} C(j+k−2, k−2) p^{−j}  (e ≥ 0, empty tail at e=0),
  i.e. A_k(p^e) = (1−t)^{k−1} N_k(e)/(k−1)!,  N_k(e) := Σ_{j≥e} d_{k−1}(p^j) t^j.**

Checks (exact): definitional A_k(p^e) == closed form for k = 2..6, p ∈ {2,3,5,7,11},
e ≤ 8; A_k(1) = 1/(k−1)!; A₂(p^e) = p^{−e} (P237); B_k multiplicative on composites;
A_k(p) = r_{p,k}/(k−1)! where r_{p,k} = 1−(1−1/p)^{k−1}.

**Step 3 (Eulerization).** |B_k(p^e)| ≤ C_k d_k(p^e)/p^e (two terms), so
|c_q(h)A_kA_ℓ| ≤ σ₁(h)·q^{ε−2}-type: the series in (4.22) converges absolutely and every
function in sight is multiplicative except for the single global factor (k−1)!^{−1}Γ(ℓ)!^{−1}.
Hence

c_{h,k,ℓ} = Σ_q c_q(h)A_k(q)A_ℓ(q) = (Γ(k)Γ(ℓ))^{−1} ∏_p F_p(h),
  **F_p(h) := Σ_{e≥0} c_{p^e}(h) B_k(p^e) B_ℓ(p^e)**,

with c_{p^e}(h) = 1, p^{e−1}(p−1), −p^a, 0 for e = 0, e ≤ a, e = a+1, e ≥ a+2
(a = v_p(h); checked against Σ_{d|(p^e,h)} μ(p^e/d)d including composite h). This is
where an earlier draft of this round went wrong: treating A as the per-prime Euler
object divides by ((k−1)!(ℓ−1)!) once *per prime* — the defining series
Σ_q c_q(h)A_k(q)A_ℓ(q) itself still converges, but each per-prime A-factor carries an
extra 1/ΓΓ < 1 relative to its B-factor, so the naive per-prime evaluation converges to
the wrong constant (and the truncated Euler evaluation collapses as P grows) — the
machine caught it (gate-b full-product failure), the B-factorization above is the
correction.

**Step 4 (master local identity: F_p(h) = x^K I_{p,h}).**
Put N_r(e) = Σ_{j≥e} d_{r−1}(p^j) t^j, so B_r(p^e) = x^{r−1} N_r(e). Expanding the
double tails and swapping the finite e-sum (e runs to min(a, i, j)), then using
Σ_{e=1}^m t^{−e} = (t^{−m} − 1)/(1−t), the third term −x^K t^{−a}N_k(a+1)N_ℓ(a+1)
cancels the i+j−a powers of the first sum on the min ≥ a+1 region, leaving

F_p(h) = 1 + x^K[ Σ_{i,j≥1, min(i,j) ≤ a} d_{k−1}(p^i) d_{ℓ−1}(p^j) t^{max(i,j)}
                 − (Σ_{i≥1} d_{k−1}(p^i) t^i)(Σ_{j≥1} d_{ℓ−1}(p^j) t^j) ].        (†)

Independently, by Tonelli (d_k(p^v) = Σ_{i≤v} d_{k−1}(p^i)), the coset measure
meas{v_p(u) ≥ i, v_p(u+h) ≥ j} = t^{max(i,j)}·1_{min(i,j) ≤ a} (the two congruences
u ≡ 0 (p^i), u ≡ −h (p^j) are compatible iff p^{min} | h, and their solution set is one
coset mod p^{max}), and the hockey-stick identity Σ_{i≤m} d_{k−1}(p^i) = d_k(p^m):

I_{p,h} = Σ_{i,j ≥ 0, min(i,j) ≤ a} d_{k−1}(p^i) d_{ℓ−1}(p^j) t^{max(i,j)}.        (‡)

The i = 0 ∨ j = 0 slice of (‡) equals x^{1−k} + x^{1−ℓ} − 1, and
(Σ_{i≥1} d_{k−1}(p^i) t^i)(Σ_{j≥1} d_{ℓ−1}(p^j) t^j) = (x^{1−k}−1)(x^{1−ℓ}−1);
the two bracket corrections in (†) therefore sum to
x^{1−k} + x^{1−ℓ} − 1 + (x^{1−k}−1)(x^{1−ℓ}−1) = x^{−K}. Substituting into (†):

**F_p(h) = 1 + x^K I_{p,h} − x^K·x^{−K} = x^K I_{p,h}.**  ∎

Machine verification of Step 4: F_p == x^K I_{p,h} for all k, ℓ ∈ {2,3,4,5},
p ∈ {2,3,5,7,11}, a ≤ 12, where I_{p,h} is computed by **three independent routes** that
agree exactly: (i) the p-adic class table (round-89 Lemma 2 generalized to weights
d_k(p^s)d_ℓ(p^{s'}), all infinite tails closed-form); (ii) formula (‡) (Tonelli/max-layer/
hockey); (iii) an *exact* brute-force sum over all residue classes mod p^N (N ≤ 16),
with the two boundary classes u = 0 and u = p^N − p^a summed analytically over higher
digits — this reproduces I_{p,h} exactly, to the last bit of the Fraction.

**Step 5 (identification with Walsh/MRT normalization).** MRT-I's local factor is
𝔖_{k,ℓ,p}(h) := 𝔼[d_{k,p}(n)d_{ℓ,p}(n+h)]/(𝔼 d_{k,p}·𝔼 d_{ℓ,p}) with Haar-random
n ∈ Ẑ; the joint law of (v_p(n), v_p(n+h)) in that expectation is exactly the measure in
I_{p,h}, and 𝔼 d_{k,p} = Σ_e d_k(p^e)t^e(1−t) = (1−t)^{1−k} (MRT-I's own footnote).
Hence 𝔖_{k,ℓ,p}(h) = x^{K} I_{p,h} = F_p(h): Walsh's, MRT-I's and PSW's-corrected local
factors are the same rational function. ∎

## 3. Normalization dictionary (PSW ↔ Walsh ↔ MRT ↔ Ingham)

| object | normalizing factor | value |
|---|---|---|
| PSW (4.22) c_{h,k,ℓ} | multiplies H₁(log X)^{k+ℓ−2} | 𝔖_{k,ℓ}(h)/(Γ(k)Γ(ℓ)) |
| Walsh 𝔖_{k,ℓ}(h) (Thm 1.1 smooth-window global) | multiplies the windowed main term | ∏_p x^K I_{p,h} |
| MRT-I (11) predicted leading coeff of P_{k,ℓ,h}(t) | t^{k−1}/(k−1)!·t^{ℓ−1}/(ℓ−1)!·∏𝔖_p | 𝔖_{k,ℓ}(h)/(Γ(k)Γ(ℓ)) |
| MRT-II Thm 1.1(i) C_{k,ℓ,h} (proved, h-average, global n-sum) | multiplies X(log X)^{K} | Γ(k)^{−1}Γ(ℓ)^{−1}∏_p𝔖_{k,ℓ,p}(h) = same |
| Ingham (MRT-I Remark 1.2), k=ℓ=2 | t² coefficient | (6/π²)σ_{−1}(h) = σ_{−1}(h)/ζ(2) = 𝔖_{2,2}(h)/1·1 |
| P235 / P232 C_{k,ℓ} at h = 1 | 𝔖_{k,ℓ}(1) | ∏_p(1−r_{p,k}r_{p,ℓ}); minorant constant = 𝔖_{k,ℓ}(1)/(2^K Γ(k)Γ(ℓ)) |

Dictionary rule: **PSW's averaged constant = Walsh/MRT singular series ÷ (Γ(k)Γ(ℓ))**.
The ΓΓ is exactly the (log X)^{K} normalization: d_k(n) ~ (log n)^{k−1}/(k−1)! on average.

## 4. Consistency gates (all closed; verify_constants.py, 55/55 checks pass)

- **Gate a (k=ℓ=2 → P237).** F_p(h) = (1−t²)(1+t+⋯+t^a) for all a ≤ 20 at eleven primes;
  full c_{h,2,2} = σ_{−1}(h)·∏_{p≤149}(1−p^{−2}) exactly for all h ≤ 240 (incl.
  120, 180, 240); with the classical identity Σ_q c_q(h)q^{−s} = σ_{s−1}(h)/ζ(s) this is
  σ_{−1}(h)/ζ(2). Matches Ingham's (6/π²)Σ_{d|h}1/d. **CLOSED.**
- **Gate b (h=1 → P235/MRT).** F_p(0) = 1 − r_{p,k}r_{p,ℓ} exactly (k, ℓ ≤ 6,
  p ∈ {2,3,5,7,11}); c_{k,ℓ,1} = ∏_{p≤149}(1−r_{p,k}r_{p,ℓ})/ΓΓ for
  (k,ℓ) ∈ {(2,2),(3,2),(2,3),(3,3),(4,3),(5,5)}. Since a = 0 at every prime when h = 1,
  the master identity applies at every prime and this is the full constant:
  c_{k,ℓ,1} = C_{k,ℓ}/((k−1)!(ℓ−1)!) = 𝔖_{k,ℓ}(1)/(Γ(k)Γ(ℓ)) = MRT-II's C_{k,ℓ,1}.
  **CLOSED.**
- **Gate c (exact rational spot checks, general k, ℓ, h).** (i) Euler product
  ∏_{p≤149}F_p/ΓΓ vs independent partial Dirichlet sum Σ_{q≤400} c_q(h)A_k(q)A_ℓ(q)
  (A computed definitionally from a_{k,q0,q1}, all Fractions) for
  (k,ℓ) ∈ {(2,2),(3,2),(3,3),(4,2),(5,5)} × h ∈ {1,6,30,120,240} — the comparison is
  **truncated with slack-dominated error, certified rigorously end-to-end by the
  Referee's independent exact check (16 rows, Q=600)**: partial Dirichlet sum
  Σ_{q≤600}c_q(h)A_k(q)A_ℓ(q) vs ∏_{p≤309}x^K I_{p,h}/ΓΓ with closed-form tails
  covering all e ≥ 1 of the majorant, all non-smooth q ≤ 600 exactly, and a closed-form
  prime tail — prod == dictionary exactly and |psum − prod| ≤ bound in all 16 rows
  (audit §3; the script's own tail certificate leaves three numerically-negligible
  unaccounted tails and is not itself the load-bearing certificate);
  (ii) full dictionary ΓΓ·c_{k,ℓ,h} = ∏_{p≤149} x^K I_{p,h}
  exact for six (k,ℓ) pairs and ten h ≤ 240; (iii) positivity F_p(h) > 0 on the grid
  (needed for PSW's "c_{k,ℓ,h} > 0") — and in fact analytically: I_{p,h} ≥
  ∫ 1·1 du = 1 since d_r(p^v) ≥ 1 pointwise, and ∏|F_p − 1| < ∞ by Step 3, so
  c_{h,k,ℓ} > 0 is a theorem, not a grid fact. **CLOSED.**
- **Gate d (MRT-I/II cross-check).** MRT-II's Thm 1.1(i) constant is *defined* as
  Γ(k)^{−1}Γ(ℓ)^{−1}∏_p𝔖_{k,ℓ,p}(h) and MRT-I's (11) predicts the same leading
  coefficient; Step 5 shows 𝔖_{k,ℓ,p}(h) = F_p(h) term by term, so P238's constant
  **is** MRT-II's constant and MRT-I's predicted leading coefficient. For k = ℓ = 2 this
  is Ingham's constant (gate a). The two averaged theorems — PSW (local in x, averaged
  over (x,h)) and MRT-II (global n-sum, averaged over h) — thus provably carry the same
  explicit singular series for every fixed k, ℓ ≥ 2, h ≥ 1. (Script note: the script's own
  "gate d" assertion is a vacuous `check(..., True)` marker, not a check; the content of
  this gate is carried by Step 5 plus the Step-4 grid, both independently verified by the
  Referee.) **CLOSED.**

## 5. Consequences (ledger-style)

1. **P235's 2^{−K} gap is exactly the large-divisor tail — now on the averaged side.**
   P235 identified the truncated minorant constant at g = 1 as 𝔖_{k,ℓ}(1)/(2^K Γ(k)Γ(ℓ)),
   a 2^{−K} fraction of 𝔖_{k,ℓ}(1)/(Γ(k)Γ(ℓ)). P238 proves the latter is precisely the
   constant PSW's averaged asymptotic carries (c_{k,ℓ,1}), and gates b/d tie it to the
   peer-reviewed MRT-II normalization. So: **the averaged theory recovers, on average,
   exactly what the Selberg-truncated minorant loses**; the missing 2^{−K} is attributable
   to divisors > √H (the minorant's support constraint (a,b) ≤ √H), not to any defect of
   the singular-series normalization. This upgrades P235's ledger remark from heuristic
   to a theorem-level identification, *on average*. A pointwise minorant at the full
   constant 𝔖_{k,ℓ}(1)/(Γ(k)Γ(ℓ)) would need the large-divisor cancellation — the same
   Kloosterman/spectral barrier that sank P228 — and remains open.
2. **h-dependence for k, ℓ > 2 is NOT σ_{−1}-like (and not σ_{3−K}-like).** With
   ρ_p(a) := F_p(p^a)/F_p(0) = I_{p,p^a}/I_{p,1} (the x^K factors cancel — the shift
   factor is exactly the ratio of Walsh local integrals):
   - k = ℓ = 2: ρ_p(a) = 1 + t + ⋯ + t^a **exactly**, hence c_{h,2,2}/c_{1,2,2} = σ_{−1}(h)
     (machine-exact for h ≤ 60);
   - every other tested (k, ℓ) ∈ {(3,2),(3,3),(4,2)}: ρ_p(a) ≠ 1+⋯+t^a (e.g. ρ_2(1) = 9/5
     at (k,ℓ) = (3,2)), and c_{k,ℓ,h}/c_{k,ℓ,1} ≠ σ_{−1}(h) for all 59 h ∈ [2,60];
   - for all tested (k, ℓ): ρ_p(a) is nondecreasing in a with an explicit geometric gap
     to ρ_p(∞) = (1−t)[1 + Σ_{s≥1} d_k(p^s) d_ℓ(p^s) t^s] / [(1−t)^{1−k} + (1−t)^{1−ℓ} − 1] < ∞
     (exact p = 2 values: 2, 16/5, 52/7, 40/9, 5136/31 for (2,2),(3,2),(3,3),(4,2),(5,5)).
   So for k+ℓ > 4 the averaged h-dependence **saturates per prime**: c_{k,ℓ,h} ≤
   c_{k,ℓ,1}·∏_p ρ_p(∞), a bounded multiplicative distortion — much tamer than σ_{−1}(h)
   (which grows like log log h by Gronwall). The P233-type σ_{−1}(g) shift factor is a
   k = ℓ = 2 special feature; it does not persist at higher orders. Also not σ_{3−K}:
   e.g. at (3,2) (K = 3) σ_{0}(p^a) = a+1 is unbounded while ρ_p(a) is bounded.
3. **A₂(q) = 1/q generalizes to a clean but non-multiplicative A_k.** A_k(p^e) =
   (1−p^{−1})^{k−1} Σ_{j≥e} C(j+k−2,k−2) p^{−j}/(k−1)!; A_k(p) = r_{p,k}/(k−1)!; the
   multiplicative object is B_k = (k−1)!·A_k, and the ΓΓ^{−1} in the final constant is
   the trace of that global factor.

## 6. 限定 (what P238 does not prove)

1. **Preprint risk, inherited.** The *shape and range* of the averaged asymptotic come
   from PSW arXiv:2503.02962v1 (unrefereed, one confirmed misprint in (4.18)). P238
   evaluates the constant of the *corrected* (4.22) — which is what PSW's residue-defined
   argument actually produces (round-89 referee C2 logic) — but if further misprints exist
   in PSW §4, the short-interval *theorem* behind c_{h,k,ℓ} weakens. The constant
   identification itself (Steps 2–5) is independent of PSW's proof and rests only on
   their definitions.
2. **No pointwise claim anywhere.** P238 says nothing new pointwise in x or for fixed h:
   both PSW (averaged over (x,h)) and MRT-II (averaged over h) are averaged statements;
   the leading coefficient of Conjecture 1.1 at a fixed (x, h) remains open. PSW nowhere
   assert c_{h,k,ℓ} equals their Conjecture 1.1's (unnamed) leading coefficient; the
   identification delivered here is between two *averaged* constants (MRT-I's (11) remains
   a heuristic for the pointwise polynomial).
3. **P228 stays withdrawn and open**; P227/P232/P233/P236 lower bounds are unchanged
   (P238 is an averaged main-term statement and cannot upgrade one-sided pointwise
   bounds). The minorant's 2^{−K} gap is *explained* on average, not *closed* pointwise.
4. **h-dependence fine print.** Monotonicity and the saturation bound of ρ_p(a) are
   machine-verified exactly on the grid (k, ℓ ≤ 5; monotonicity on **p ∈ {2,3,5}**, a ≤ 30;
   saturation-gap check on p ∈ {2,3}, a ∈ {12,20,30}; the p ≤ 11 grid is the *positivity*
   grid) with an explicit
   analytic gap formula checked against the grid; the collapse ρ_p(a) = 1+⋯+t^a is proved
   analytically for k = ℓ = 2 (P237/Lemma-2 route) and *falsified* exactly at (3,2),(3,3),(4,2)
   (59/59 h ∈ [2,60] each). A general-(k,ℓ) analytic proof of monotonicity is not written.
5. **Not a twin-prime result.** No primes, no Λ, no prime gaps. Ledger use: contexts
   needing the *value* of the averaged shifted-divisor constant at general (k, ℓ, h) —
   e.g. calibrating average-case main terms or identifying truncated-constant gaps.
6. **Round-89 number correction (non-load-bearing).** The printed-(4.18) counterexample
   value in round-89 documents (7/3) should read **5/3**; the misprint verdict (8/9 vs
   5/3, both exact) is unaffected.

## 7. External dependencies

| ID | Source | Used for | Fetched |
|---|---|---|---|
| [PSW2503] | Pliego–Sun–Wang, arXiv:2503.02962v1, Thm 1.2, (4.16)–(4.22) | the averaged theorem + the constant's definition | 2026-12-26, on disk (round 89) |
| [MRT2-1712] | Matomäki–Radziwiłł–Tao, arXiv:1712.08840, Thm 1.1(i) | C_{k,l,h} := ΓΓ^{−1}∏𝔖_{k,l,p}(h) (peer-reviewed) | on disk (round 89) |
| [MRT1-1707] | Matomäki–Radziwiłł–Tao, arXiv:1707.01315, Remark 1.2 + (11) | leading-term heuristic + Ingham + 𝔖_{k,l,p} definition | on disk (round 89) |
| [W2610] | Walsh, arXiv:2610.40439v2, Thm 1.1 | 𝔖_{k,ℓ}(h) normalization | on disk (rounds 87/89) |

All computation: `tmp/round90/verify_constants.py` (python -I, Fractions only, 55 checks).
No files outside tmp/round90/ were modified.
