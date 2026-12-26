# Round 36 independent audit (verifier2)

**Auditor:** verifier2 (independent of the authoring agents)
**Scope:** `tmp/round36_theory/prover.md`, `tmp/round36/sieve/parity_divisor_moments_note.md`,
`docs/papers/divisor-moment-parity-detectors.md`
**Date:** 2026-12-26
**Files written:** only `tmp/round36/verifier2/` (no edits to `docs/`).

---

## 0. Verdict summary

| Item audited | Verdict |
|---|---|
| (a) Squarefree Lagrange detector `c_k = ℓ_k'(0)`, `Σ_{k=1}^{C+1} c_k d_k(n) = 1_{Ω(n)=1}` | **ACCEPT** (verified numerically for C ≤ 6; two wording caveats) |
| (b) No-linear-detector on general integers from `d_k(p) = 2d_k(p²) − d_k(pq)` | **ACCEPT** (correct as stated; scope caveats needed) |
| (c) Conditional reduction `AP-Walsh ⇒ π₂(x) ∼ C_tw x/log²x` | **REJECT as written** (3 independent defects; the claimed conditional theorem does not follow from the stated hypothesis) |
| (d) Other conceptual errors / over-claims | **REJECT the two "conditional theorem"/"sufficient missing input" claims**; the algebraic parts survive. 8 further defects listed in §4. |

**One-line verdict:** the *algebra* of the note and paper is correct and publishable as an
"algebraic observations" note; the *analytic reduction* (§4 of the paper, §5 of the prover,
§5 of the note) is **not** a valid implication and must be downgraded to a roadmap with
explicitly listed open gaps.

---

## 1. (a) Squarefree linear detector — ACCEPT

**Claim (prover §2.2 / paper §2.1).** With nodes `1,…,C+1`, `ℓ_k` the Lagrange basis
polynomial at node `k`, and `c_k := ℓ_k'(0)`, one has for every `P` of degree `≤ C`
`Σ_{k=1}^{C+1} c_k P(k) = [k^1]P(k)`; hence for squarefree `n` with `Ω(n) ≤ C`,
`Σ_k c_k d_k(n) = 1_{Ω(n)=1}`.

**Verification.** The justification is: the interpolation identity
`P(t) = Σ_{j=1}^{C+1} P(j) ℓ_j(t)` holds for `deg P ≤ C`; differentiating at `t = 0` gives
`P'(0) = Σ_j P(j) ℓ_j'(0)`, i.e. exactly `Σ_k c_k P(k) = [k^1]P`. So (2.4)/(2.2) is correct
as written ("by interpolation" is the right citation, but the *differentiate-at-zero* step
should be written out, because plain interpolation alone does not give it).

Numerical check (computed, `C = 1…6`): `Σ_k c_k k^r = δ_{r,1}` for `0 ≤ r ≤ C` in every case,
e.g.

```
C=1: c = (-1, 1)                              moments (r=0,1) = (0, 1)
C=2: c = (-5/2, 4, -3/2)                       moments (r=0,1,2) = (0, 1, 0)
C=3: c = (-13/3, 19/2, -7, 11/6)              moments = (0, 1, 0, 0)
```

and `d_k(n) = k^{Ω(n)}` for squarefree `n` (since `d_k(n) = ∏_p binom(k+1-1,1) = k^{ω(n)}`),
so `Σ_k c_k d_k(n) = Σ_k c_k k^{Ω(n)} = δ_{Ω(n),1}`. **Confirmed.**

**Caveats to keep:**
1. The identity is `Σ_k c_k d_k(n) = δ_{Ω(n),1}` **only for squarefree `n`**. On general `n`
   the same linear functional returns a non-trivial number; e.g. with `C=2`,
   `Σ_k c_k d_k(p²) = (−5/2)·1 + 4·3 + (−3/2)·6 = 1/2` (not 0). Both documents should state
   this number as an explicit warning, because it is the crispest way to see that the
   detector is *not* an indicator off the squarefree set.
2. `Ω(n) = 0` (i.e. `n = 1`) gives `0` (`Σ_k c_k = 0`) — consistent with `1_{Ω=1}`, but note
   `1_{n prime}` agrees there too, so no problem.
3. The `c_k` are rationals (depend only on `C`); they are **not** bounded independently of `C`
   — they grow like `k^{C}`-ish (e.g. `|c_k| ≲ C^{C}`). Irrelevant pointwise, but relevant if
   one ever wants to move the detector inside a sieve quadratic form (then the *large*
   `c_k` are harmless only because the combination is taken at the pointwise level; see §3.3).

**Verdict (a): ACCEPT** with the two additions above (`c_k` growth, and the explicit value
`1/2` on `p²`).

---

## 2. (b) No-linear-detector on general integers — ACCEPT (with scope caveats)

**Claim (prover §2.3 / note Lemma 2 / paper §2.2).** `d_k(p) = 2d_k(p²) − d_k(pq)` for all `k ≥ 1`;
hence no fixed affine-linear functional `Q(n) = c_0 + Σ_{k=1}^m c_k d_k(n)` can take the value
`1` at primes and `0` at all composites with `Ω ≤ 2`.

**Verification.** `d_k(p)=k`, `d_k(p²)=k(k+1)/2`, `d_k(pq)=k²`; hence
`2·k(k+1)/2 − k² = k`. ✔ (checked for `k = 1,2,3,5,10`.)

The note's proof is the sharpest form and is correct: with `S_r = Σ_k c_k k^r`,
prime gives `c_0+S_1=1`, `pq` gives `c_0+S_2=0`, `p²` gives `c_0+(S_1+S_2)/2=0`; subtracting
`(2)` from `(3)` gives `S_1=S_2`, whence `(1)` reads `c_0+S_1 = -S_2+S_1 = 0 ≠ 1`. ✔
The prover's alternative phrasing ("a linear functional vanishing on all `Ω=2` composites
must also vanish on primes, because `k ∈ V_2`") is the same argument. ✔

**Caveats to keep (all three documents should say these):**
1. The no-go is for **one fixed finite affine-linear functional valid simultaneously on all
   integers** (or on all `Ω ≤ 2` integers). It says *nothing* about
   (i) linear detectors on a restricted set (squarefree — which is exactly the theorem in (a));
   (ii) coefficients depending on `n`; (iii) nonlinear detectors (`P_C(τ)`); (iv) detectors
   that are allowed to use *products* `d_{k_1}d_{k_2}`.
2. The no-go does **not** by itself yield a "parity barrier": it is an algebraic degeneracy of
   the family `{d_k}`, not a sieve-theoretic obstruction. Calling it "the first
   parity/algebraic barrier" (prover §2, end) is defensible only if the qualifier
   "algebraic, not a sieve parity theorem" is kept — the note gets this right (§6), the paper
   should mirror it.
3. Corollary 2.2 of the paper ("`τ(n)^r` is not a finite linear combination of the `d_k`'s for
   any `r ≥ 2`") is correct: the three evaluations force `(4^r+2^r)/2 = 3^r`, which fails for
   every `r ≥ 2` (checked `r = 2…6`: `10≠9, 36≠27, 136≠81, 528≠243, 2080≠729`); `r=1` is the
   trivial identity `τ = d_2`. ✔ But add the caveat that **on squarefree `n` one has
   `τ(n)² = d_4(n)` identically** (both `= 4^{Ω(n)}`), so the corollary is a statement about
   general integers only; the note's §4 argument makes this point correctly, the paper does not.

**Verdict (b): ACCEPT**, add caveats 1–3.

---

## 3. (c) The conditional reduction `AP-Walsh ⇒ π₂(x) ∼ C_tw x/log²x` — REJECT

This is the heart of the audit. The claim appears three times:
prover §5 (`(5.6)`), paper §4 (`(4.4)`), and, in a different but related form, the note's
§5 hypothesis `JC_{R,η,θ}`. **In all three places the stated hypothesis does not imply the
stated conclusion.** There are three *independent* defects; each alone is fatal.

### 3.1 Defect 1 — the error in the hypothesis is far too large

The hypothesis `APW(θ,C,δ)` (prover (5.1)) only promises
`O(x(log x)^{k+l-2-δ} q^{-1+ε})` with **some fixed `δ > 0`**, whereas the conclusion
`(5.6)/(4.4)` needs a *total* error `o(x/log²x)`.

Even in the best case (`k=l=1`, where `d_1 ≡ 1`), the per-term error is `x(log x)^{-δ}`,
which is `≫ x(log x)^{-2}` unless `δ > 2`; for `k+l-2 ≥ 0` the requirement is
`δ > k+l-2`. **The prover's own §4.2 says exactly this** ("`η > k+l-2` is necessary"), and
then §5 assumes only "`δ > 0`". The document therefore contradicts itself, and the paper's
§4 (which never mentions the `δ > k+l-2` requirement) inherits the error.

*Repair:* the hypothesis must be strengthened to an `x`-power saving
(e.g. `O(x^{1-δ'})`) or at least to `δ > k+l-2` **uniformly for the finite set of `(k,l)`**;
with `C ≈ 2/θ` and `θ` possibly small this means a growing list of moments, which is another
reason the phrase "a single explicitly stated AP-uniform averaged Walsh theorem … implies the
twin-prime asymptotic" (paper §4) over-simplifies.

### 3.2 Defect 2 — the Selberg weight gives an *upper bound*, not an evaluation, and the constant is wrong

The paper's §4 says: "A Selberg lower-bound sieve of level `R ≍ z` plus (4.1) (in its averaged
form) then evaluates the resulting bilinear sum term by term." The prover's §5.4 says:
"用 Selberg 权重 W (3.1) 在 level R ≈ x^{θ/2}、以及标准 sieve fundamental lemma，将 z-rough
条件换成 W 的带权渐近".

Both sentences are false as statements about a *general weighted statistic*. The Selberg weight
`W(n) = (Σ_{d|n(n+2), d≤R} λ_d)²` satisfies `W ≥ 1_{(n(n+2),P(z))=1}` and `W = 1` on the
rough set, so `Σ_n W(n)F(n)` is a **majorant**: the fundamental lemma yields a bound with a
sieve constant, never an evaluation with the correct constant.

Concrete demonstration of the size of the gap (this is the classic parity-type constant gap,
and it is *not* a technicality): take `z = x^{1/2}`. Then every `z`-rough `n ≤ x` is `1` or a
prime, so the true count is `π(x) ≈ x/log x`. The density/Selberg model predicts
`x·∏_{p≤z}(1−1/p) ≈ 2e^{−γ} x/log x ≈ 1.123 x/log x` — a constant factor `2e^{−γ} ≈ 1.123`
too large. For twins the analogous factor is `4e^{−2γ} ≈ 1.26`. So:

* a Selberg-weight evaluation of the restricted sum carries a constant-factor error of exactly
  the size that changes `C_tw`;
* the paper's `(4.4)` asserts a **specific** `C_tw > 0` "determined by the AP main terms and
  the `c_k` combination" — but the sieve constant enters multiplicatively and is *not* the
  twin-prime constant. If the argument were carried through literally it would produce
  `π₂(x) ~ 4e^{−2γ}·2C₂ x/log²x`, which is false. That the argument "must" be wrong is
  itself the proof that the passage is invalid;
* "lower-bound sieve" is the wrong tool: the (Brun–Selberg) lower-bound sieve produces a
  constant strictly **smaller** than the upper-bound constant, so it cannot deliver the
  asymptotic either.

*Repair:* the honest statement is that the *sieving step* is exactly where the parity problem
survives the detector. The detector breaks the parity of the *statistics*, but the count of
the sifted set — and hence the constant — is still governed by the sieve constant. So the
"conditional reduction" does not avoid the parity barrier; it relocates it.

### 3.3 Defect 3 — the cancellation that makes the detector work is invisible to term-by-term evaluation

This is the subtlest and most fatal point, and it is not mentioned in any of the three
documents. On the `z`-rough squarefree set, put
`M_k := Σ_{n ≤ x, z-rough, sqfree} d_k(n)`. Because `d_k(n) = k^{Ω(n)}` on squarefree `n` and
`Ω(n) ≤ C` there,

```
M_k = Σ_{r=0}^{C} N_r k^r ,      N_r := #{ n ≤ x : z-rough, sqfree, Ω(n) = r }  (integers),
```

so `M_k` is *exactly* a polynomial of degree `≤ C` in `k` with **integer** coefficients, and the
detector gives the exact identity

```
Σ_k c_k M_k = N_1 = π₂(x)  (up to the finitely many primes ≤ z).      (*)
```

Now the Selberg expansion evaluates each `M_k` through its own "expected main term"
(`≈ x·V(z)·G(k)`, of order `x/log x`), *not* through its exact polynomial form. Consequently

* the `c_k`-combination of those main terms is **not** `N_1`: the `r ≥ 2` contributions
  (`N_2, N_3, …`, each of order `x/log x`) cancel *exactly* in the true identity (*), and that
  exact cancellation is invisible to any termwise main-term computation;
* recovering `N_1` therefore requires each `M_k` to absolute accuracy `o(x/log²x)`, i.e.
  **relative accuracy `o(1/log x)`** on quantities of size `x/log x` — i.e. one must know the
  *constant* of the sifted count to better than a logarithm. But the constant of the sifted
  count is exactly what the parity barrier blurs (see the `z = x^{1/2}` computation in §3.2:
  a 12 % constant error on `M_1` alone).

So the AP-Walsh hypothesis, even in the (unrealistically) strong form with an `x`-power saving,
does **not** deliver (4.4)/(5.6): the residual requirement ("`o(1/log)` relative accuracy on
sifted counts") is a parity-level requirement, and the whole point of the exercise was to
avoid it.

*Repair (the only honest one):* replace the claimed implication by a **statement of what is
actually missing**, e.g.

> Assume there exists a function `Φ : [1,x]² → [0,1]` with `Φ(u,v) = 0` unless
> `u,v > z`, `Φ ≤ 1`, such that for the relevant fixed `(k,l)`
> `Σ_{n ≤ x} Φ(n/x, (n+2)/x) d_k(n) d_l(n+2) = M_{k,l}(2C₂) x/log²x + o(x/log²x)`
> with `M_{k,l}(2C₂) > 0` the *known* twin-prime local density. Then
> `π₂(x) ~ 2C₂ x/log²x`.

That statement is true (the detector identity applies on the support of `Φ`), but it is
essentially the twin-prime conjecture restated, so it should be labelled as such rather than
as a "new bridge".

### 3.4 Defect 4 (bookkeeping) — the sieve parameter sits exactly on the boundary

With `z = x^{θ/2}` and level `R ≍ z`, the sieve parameter is `s = log R/log z = 2` exactly.
`s = 2` is the boundary case: the upper-bound sieve is at its sharpest but the lower-bound
sieve has a strictly smaller constant; the classical `β`-sieve needs `s > β_+ ≈ 2.44`. To be
safe one should take `z = R^{1/(2+ε)}` (or `R^{1/β_+}`) and correspondingly `C = ⌈(2+ε)/θ⌉`
or `⌈β_+/θ⌉`. Both documents' claims "any positive `θ > 0` suffices" and "`C = ⌈2/θ⌉`" ignore
this. This is minor compared with §3.1–3.3, but it must be fixed.

### 3.5 What about the note's `JC_{R,η,θ}` hypothesis?

The note's §5 is the same reduction in different clothing, and it is **not** a valid
"exact sufficient missing-distribution statement" either:

1. **The detector identity only holds on the bounded-`Ω` set.** `P_C(τ(n))P_C(τ(n+2))` equals
   `1_{twins}` only when `Ω(n), Ω(n+2) ≤ C`. An expansion in *unrestricted* joint moments
   therefore does not reproduce `π₂`: in the Selberg–Delange model the leading term of
   `Σ_n τ(n)²τ(n+2)²` is of order `x(log x)^7` (the two arguments are locally independent at
   `p ≠ 2`, `ζ(s)^8`-type), and it occurs **with a unique highest log power** in the expansion,
   so no cancellation of the leading `x(log x)^K` term is possible. The combination of the
   "expected main terms" is `x(log x)^K`, not `x/log²x`. (For `C=2`:
   `P_2(τ) = (τ−3)(τ−4)/2`, so the expansion contains `τ(n)²τ(n+2)²` with coefficient `1/4`.)
2. **The stated error is false in the classical diagonal case.** `JC` demands
   `O_A(x^η(log x)^{−A})` for *all* `A`, for every shift tuple "with repetitions allowed", i.e.
   including the diagonal `r=2, h_1=h_2=0, k=2`: `Σ_{x<n≤x+x^η} τ(n)²`. Classically
   `Σ_{n≤y} τ(n)² = y(log y)^3 + O(y(log y)^2)` (constant `1/Γ(4) = 1/6`), and short-interval
   versions carry the same `O(x^η(log x)^2)` error — which is *not* `O(x^η(log x)^{−A})` for
   `A > 2`. So either "expected main term" means a full Selberg–Delange expansion (in which
   case the formulation must be rewritten) or the hypothesis is false.
3. The formulation "require `JC` after multiplication by every fixed Selberg-sieve coefficient"
   does not describe Selberg weights correctly: the sieve expansion is a **quadratic form**
   `Σ_{d,e} λ_d λ_e Σ_{n: [d,e] | n(n+2)} ∏_j d_{k_j}(n+h_j)`, not a multiplication by a
   coefficient.

**Verdict (c): REJECT.** Neither `APW` nor `JC` as stated implies the twin-prime asymptotic.

---

## 4. (d) Further conceptual issues and over-claims

| # | Where | Issue | Required action |
|---|---|---|---|
| D1 | paper §4 / prover §5.3 (4.3)/(5.4) | The non-squarefree bound is *true in substance* but the given proof is wrong: "Cauchy–Schwarz and the standard second-moment estimate" yields `Σ_{m≤X} d_k(m)d_l(p²m+2) ≪ (x/p)(log x)^{O}`, not `(x/p²)(log x)^{O}`. Correct one-liner: `Σ_{m≤X} d_l(am+b) ≪ X(log X)^{l−1}` (write `d_l` as a divisor sum and count solutions of `e | am+b`), plus `max_{m≤x} d_k(m) = x^{o(1)}`; then the contribution is `≪ x^{1+o(1)} Σ_{p>z}p^{−2} = o(x/log²x)`. Also state that it covers `n+2` and that the set is `z`-rough. | Rewrite the justification; add `n+2`; state the roughness hypothesis. |
| D2 | paper §3 | The stated reason why (3.1) does not give (3.2) is partly wrong: (3.2) is a finite linear combination of exactly the sums Walsh estimates. The real obstructions are (i) `Φ` must be `C_c^\infty`, so the sharp cutoff `n ≤ x` is not covered and the `O`-constant depends on `Φ`; (ii) much more importantly, the global sum (3.2) is **not** the twin-prime count: off the squarefree rough set the summand is not an indicator and the global sum is dominated by integers with many prime factors. | Rewrite the paragraph; separate "AP-uniformity is needed for the *sieve* step" from "the global sum is the wrong object". |
| D3 | note §3 | "The unweighted version follows with `Φ = 1_{(0,1]}`" — `1_{(0,1]}` is **not** in `C_c^\infty((0,∞))`, and since the `O`-constant depends on `Φ`, the sharp-cutoff version does **not** follow automatically. | Add "(this requires an extra argument; it is not a formal consequence of (W))". |
| D4 | note §2 | "the degree `C` polynomial is determined by `d_1(n),…,d_{C+1}(n)`" — should be "degree `≤ C`"; also `d_1 ≡ 1` carries no information (the multiplicity of the root `0` is `Ω(n)`, recoverable from the other values). | Minor fix. |
| D5 | note §5 | `JC` is not a *sufficient* input (§3.5 above); moreover the note says "With `Φ = 1_{(0,1]}`"-type sharpness issues. The hypothesis is (i) false in its literal reading and (ii) insufficient in its charitable reading. | Downgrade from "exact sufficient missing-distribution statement" to "one (very strong, and probably false-as-stated) candidate input; see §3.5 for why it does not by itself yield the twin-prime asymptotic". |
| D6 | note §5 | "require `JC` after multiplication by every fixed Selberg-sieve coefficient" mis-describes the sieve weights (quadratic form in `λ`). | Rewrite. |
| D7 | paper refs / note | `[M15] Maynard` is cited but never used: the reductions use Selberg upper-bound machinery plus a pointwise detector, not Maynard's method. | Remove the citation or explain the Maynard route explicitly. |
| D8 | all three | Terminology drift: "parity barrier" (note) vs "parity problem" (paper/prover); also the note's §6 correctly calls the detector an "escape from the *scope* of the parity theorem", while the paper's §4 and the prover's §5 call the same object a "new bridge". | Harmonise; adopt the note's more careful wording. |
| D9 | paper §2.2 / prover §2.3 | The no-go is an algebraic degeneracy of `{d_k}`, not a sieve parity theorem; but the papers' prose ("first parity/algebraic barrier") can be read as claiming a sieve-theoretic obstruction. | Add the qualifier (the note does this well). |
| D10 | paper abstract / §4 | "On squarefree integers one can do better linearly" — true, but the abstract should say that the linear detector is *useless off the squarefree set* (value `1/2` on `p²`) and that the paper does not show how to use it in a sieve. | Add. |
| D11 | prover §5.2 / paper §4 | `C = ⌈2/θ⌉` and "any positive `θ` suffices" ignore the sieve-parameter boundary `s = 2` (see §3.4) and the fact that `C` (hence the list of required moments) grows like `1/θ`. | Fix. |

---

## 5. Bottom line and recommended verdict for each document

**`tmp/round36/sieve/parity_divisor_moments_note.md` — ACCEPT WITH REVISION.**
Lemmas 1 and 2 are correct and useful; §3's scope analysis of Walsh is accurate; §4's
argument that `τ²` is not spanned by the `d_k`'s is correct; §6's parity discussion is the
most careful statement in the whole round. Revisions: D3, D4, D5, D6 and the two substantive
points in §3.5 (the detector identity needs the bounded-`Ω` restriction; the stated error is
false in the diagonal case). The §5 claim "this is the exact missing input" must be replaced.

**`tmp/round36_theory/prover.md` — ACCEPT WITH REVISION for §§1–4, REJECT §5.**
§§1–4 are a good, careful reading of Walsh and of the sieve bookkeeping; §4's quantitative
point (log-saving vs `x`-power-saving; `η > k+l-2`) is correct and important. §5 must be
re-labelled: it is not a "conditional theorem" but a *roadmap* whose remaining gaps are
(a) the error size, (b) the sieve constant / parity barrier, (c) the exact-cancellation
problem, (d) the `s=2` boundary. In particular the sentence "即使假设 AP 一致性 … `η > k+l-2`
是必要型" (§4.2) directly contradicts the hypothesis of §5 and should be cross-referenced there.

**`docs/papers/divisor-moment-parity-detectors.md` — REJECT in its current form as a
"conditional reduction" paper; ACCEPT as an "algebraic observations" paper.**
§§1–3 are sound (with D2, D9, D10). §4's "(4.4)" and the sentence "One obtains (4.4)" must be
removed or replaced by an explicit statement of the three gaps listed above; the sentence
"Any positive `θ > 0` suffices by taking the fixed parameter `C` large enough" must be
removed. The paper's own status line ("unreviewed research note … does not prove the twin-prime
conjecture") is appropriate and should be strengthened to say that it also does **not**
establish a conditional reduction.

---

## 6. Evidence appendix

* Lagrange detector verified by direct computation for `C = 1,…6`
  (`Σ_k c_k k^r = δ_{r,1}`, `r = 0…C`; `c = (−1,1)` for `C=1`, `(−5/2,4,−3/2)` for `C=2`).
* No-go identity verified for `k = 1,2,3,5,10`.
* `(4^r+2^r)/2 ≠ 3^r` verified for `r = 2,…6` (values `10, 36, 136, 528, 2080` vs `9, 27, 81, 243, 729`).
* `Σ_k c_k d_k(p²) = 1/2` for `C = 2` (computed).
* `∏_{p≤x^{1/2}}(1−1/p) ≈ 2e^{−γ}/log x ≈ 1.123/log x` vs true count `π(x) ≈ x/log x`
  (Mertens; `e^{−γ} = 0.5615`).
* Twin-prime analogue of the same constant gap: `4e^{−2γ} ≈ 1.2608`.
* Selberg–Delange orders used above: `Σ_{n≤y}τ(n)² = y(log y)^3/Γ(4) + O(y(log y)^2)`;
  joint two-argument moment `≈ y(log y)^7` for `τ(n)²τ(n+2)²` (local factors independent at
  `p ≠ 2`, `ζ(s)^8`).
