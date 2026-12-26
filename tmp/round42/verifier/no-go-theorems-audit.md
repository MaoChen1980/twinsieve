# Round 42 — independent audit of the "no global polynomial prime detector" theorems

**Auditor:** verifier2
**Object of audit:** Theorems A / B / C as stated in the lead's request, cross-checked against the
already-written note `docs/papers/divisor-moment-parity-detectors.md` (no), i.e.
`docs/papers/no-global-polynomial-prime-detector.md` (Theorems 1.1–1.3, Lemma 2.1), and against
`docs/papers/quadratic-divisor-prime-detector.md` [Q26] and
`docs/papers/unique-quadratic-prime-detector.md` [U26].
**Files written:** only `tmp/round42/verifier/` (no `docs/` edits).
**Date:** 2026-12-26

---

## 0. Verdict

| Theorem | Statement | Proof | Verdict |
|---|---|---|---|
| **A** — no polynomial in `d_1,…,d_m` detects primes on all squarefree `n≥2` | correct (and correctly stated with `m≥1`, not `m≥2`) | correct | **ACCEPT** |
| **B** — same with `μ(n)` adjoined | correct | correct | **ACCEPT** |
| **C** — no polynomial in `(d_2(n),Λ(n))` detects primes | correct **as written in the note, where Λ = von Mangoldt** | correct *for that Λ* | **ACCEPT** (with a definitional caveat: the lead's message-hint, which assumes `Λ(n)=log n`, contains a broken step — see §3.3) |

No counterexample exists to any of the three. The proofs are elementary and complete up to
three small presentational gaps, listed in §4 (R1–R3), none of which affects correctness.

**Recommended status:** the note is publishable as an "algebraic no-go" research note after
R1–R3; the parity-barrier framing in §6.2 is already correct and should be kept.

---

## 1. What the note actually says (and where it differs from the request)

The note `docs/papers/no-global-polynomial-prime-detector.md` already contains these three
theorems:

* **Theorem 1.1** — for every `m ≥ 1` and `P ∈ ℝ[x_1,…,x_m]` there is no `P` with
  `P(d_1(n),…,d_m(n)) = 1_{n prime}` for every squarefree `n ≥ 2`; hence none for all `n ≥ 2`.
* **Theorem 1.2** — same with `μ(n)` adjoined (`P ∈ ℝ[x_1,…,x_m,y]`).
* **Theorem 1.3** — no `P ∈ ℝ[x,y]` with `P(d_2(n),Λ(n)) = 1_{n prime}` for every squarefree `n ≥ 2`.
* **Lemma 2.1** — if `λ_1,…,λ_N` are distinct nonzero reals and `Σ d_iλ_i^r = 0` for all `r ≥ 2`,
  then all `d_i = 0` (proved by a pole argument).

The note defines **`Λ` as the von Mangoldt function** (§1: "Λ for the von Mangoldt function"),
consistent with [Q26]/[U26], where `Λ(n)/log n = [s]d_s(n)`. This definition is *essential* for
Theorem 1.3 and is the single point where the request's hint deviates from a correct proof (§3.3).

---

## 2. Theorem A — verification

### 2.1 The reduction (note §3)

For squarefree `n` with `Ω(n)=r`: `d_k(n)=k^r` for every `k≥1` (because `d_k(p)=k` and `d_k` is
multiplicative) ✔. Hence for a polynomial `P = Σ_α c_α x^α`

```
P(1,2^r,3^r,…,m^r) = Σ_α c_α ∏_k k^{α_k r} = Σ_λ d_λ λ^r,
```

with `λ_α := ∏_k k^{α_k}` and `d_λ := Σ_{α: λ_α=λ} c_α` — the grouping is **necessary**, not
optional. Concrete check (computed): for `m=2` and total degree `≤2` the six monomials
`1, x_1, x_2, x_1², x_1x_2, x_2²` give `λ = 1,1,2,1,2,4`, i.e. only the three distinct values
`{1,2,4}` — so three of the six monomials collide at `λ=1` and two at `λ=2`. The note groups
correctly ✔.

### 2.2 The λ's are pairwise distinct *after grouping*, nonzero, and real ✔

`λ_α = ∏_{k=1}^m k^{α_k}` with `α_k ≥ 0` is a **positive integer** (`k=1` contributes `1`;
`d_1(n)=1=1^r` is correctly absorbed by `k=1`, as the note says). Distinct after grouping ✔,
nonzero ✔, so Lemma 2.1 applies ✔.

### 2.3 The Vandermonde / pole argument ✔

Both routes are valid and I checked them numerically.

*Vandermonde route* (the request's hint): with `s` distinct λ's, take the equations for
`r = 2,3,…,s+1`; the matrix `(λ_i^{r_j})` equals `diag(λ_i²)·(λ_i^{j})` with the second factor a
Vandermonde matrix in the distinct λ's, hence invertible. Computed determinants (rows `r=2..s+1`):

```
λ={1,2}:        det = 4
λ={1,2,4}:      det = 384
λ={1,2,4,8}:    det = 4128768
λ={-1,1,2}:     det = 24
λ={-4,-1,1,2,8}:det = 10032906240
λ={3,9,27,81}:  det = 2.7408e18
```

all nonzero ✔.

*Pole route* (the note's Lemma 2.1): `R(z)=Σ_i d_i/(1-λ_i z)` has Taylor coefficients
`Σ_i d_iλ_i^r`; vanishing for all `r ≥ 2` makes `R` a polynomial of degree `≤1` near `0`, hence
identically (rational functions agreeing on an open set agree everywhere); but `d_i ≠ 0` gives a
genuine pole at `z=1/λ_i` (no other summand has a pole there, the λ's being distinct), so all
`d_i=0` ✔. Sound.

### 2.4 The logical close ✔

`Σ_λ d_λλ^r = 0` for all `r ≥ 2` forces `d_λ = 0` for all λ, so `P(1,2^r,…,m^r)=0` for every `r`,
contradicting the required value `1` at `r=1` (realised at `n=2`) ✔.

One implicit step to state explicitly (R3): for the reduction to be legitimate one needs that
**every** `r ≥ 1` is realised by a squarefree `n ≥ 2` with `Ω(n)=r` (true: `r=1` via `n=2`,
`r≥2` via any product of `r` distinct primes) **and** that the detector's value on squarefree `n`
depends only on `r` (true, by `d_k(n)=k^r`). Both are clear but are implicit in the note.

### 2.5 Statement precision

* The note's `m ≥ 1` is right and **stronger** than the request's `m ≥ 2`. `m=1` is covered by the
  general argument (`λ = 1^{α_1} = 1`, one λ, the equation at `r=2` forces `d_1=0`, then `r=1`
  gives `0 ≠ 1`); equivalently `d_1 ≡ 1` makes any `P(d_1(n))` constant. Keep `m ≥ 1`.
* The note says "the same proofs work over `ℂ`" ✔ (the λ's are real integers and the pole
  argument is valid over `ℂ`). A one-line caveat is worth adding: the argument uses **characteristic 0**
  (in positive characteristic distinct integers may coincide and the Vandermonde can degenerate).
* The quantifier "for every squarefree `n ≥ 2`" ✔ precise; `n=1` is excluded and its exclusion
  is harmless (adding the `r=0` equation `Σ_λ d_λ = 0` changes nothing).

---

## 3. Theorems B and C

### 3.1 Theorem B ✔

For squarefree `n` with `Ω(n)=r`: `μ(n) = (−1)^r` ✔ (Möbius is `(−1)^{ω(n)}` on squarefree `n`,
and `ω=Ω` there). Then

```
P(1,2^r,…,m^r,(−1)^r) = Σ_{α,β} c_{α,β} ((−1)^β ∏_k k^{α_k})^r = Σ_γ e_γ γ^r
```

with `γ := (−1)^β ∏_k k^{α_k}` — **signed** exponents ✔. The sign handling in the request's hint
is correct: one must group by the **signed** value `γ`, not by `λ` with signs attached, because
`+λ` and `−λ` are different exponents and can cancel each other. After grouping the `γ`'s are
pairwise distinct, nonzero (a `γ` is `±` a positive integer), and real ✔; Lemma 2.1 is stated for
nonzero reals and applies verbatim ✔. Computed: the Vandermonde on `γ ∈ {−4,−1,1,2,8}` with rows
`r=2..5` has determinant `10032906240 ≠ 0` ✔. Tiny-instance check (`γ ∈ {+1,−1}`, equations at
`r=2,3`): the solution is `e=0`, so the `r=1` value is `0 ≠ 1` ✔.

The note's §4 wording ("the same two applications as in §3, with Lemma 2.1 in the form allowing
negative γ's") is fine — Lemma 2.1 already allows negative λ's ✔.

### 3.2 Theorem C as written in the note ✔ (Λ = von Mangoldt)

The note's proof is correct **because** `Λ` is the von Mangoldt function:

* primes: `d_2(p)=2`, `Λ(p)=log p` ⇒ `P(2,log p)=1` for all primes `p`; `{log p}` is infinite ⇒
  `P(2,·) ≡ 1` ✔ (note §5 (5.2));
* squarefree composite `n` with `Ω(n)=r ≥ 2`: `n` is **not a prime power**, hence `Λ(n)=0` ✔, and
  `d_2(n)=2^r` ✔ ⇒ `P(2^r,0)=0` for every `r ≥ 2` (one such `n` exists for each `r`: a product of
  `r` distinct primes) ⇒ `P(x,0)` has infinitely many roots ⇒ `P(x,0) ≡ 0` ⇒ `y` divides `P` ⇒
  `P(2,0)=0`, contradicting `P(2,·) ≡ 1` ✔.

So the note's Theorem 1.3 is sound ✔, and it hinges on the `Λ(n)=0` property.

### 3.3 The request's hint for C is broken — and the alternative is also true

The request states Theorem C with the hint "需 `P(2^r,0)=0` 对所有 `r≥2`" after describing
`Λ(n)=log n`. **With `Λ(n)=log n` that line is false**: `log n = 0` only for `n=1`, where
`d_2(1)=1`, not `2^r`. The note avoids this because it uses the von Mangoldt function.

However, the theorem is **also true for `Λ(n)=log n`**, by a different argument:

1. primes ⇒ `P(2, log p)=1` for infinitely many `p` ⇒ `P(2,y) ≡ 1` (same as above);
2. for each fixed `r ≥ 2`, the squarefree composites with `Ω(n)=r` are infinite and have pairwise
   distinct `log n`, so `P(2^r,·)` has infinitely many roots ⇒ `P(2^r,·) ≡ 0` for every `r ≥ 2`;
3. hence `P(x,0)` vanishes at `x=2^r` for all `r ≥ 2` ⇒ `P(x,0) ≡ 0` ⇒ `y | P` ⇒ `P(2,0)=0`,
   contradicting `P(2,·) ≡ 1` ✔.

So the theorem is robust to the definition of `Λ`; only the *proof* differs. Recommended: keep the
note's von Mangoldt version (it is the shorter proof and matches the corpus convention) but add
"where `Λ` is the von Mangoldt function" **inside the theorem statement** (currently it appears
only in §1), and optionally add the remark above for `log n`.

---

## 4. Residual issues (recommended edits; none affects correctness)

| # | Severity | Location | Issue | Fix |
|---|---|---|---|---|
| **R1** | should-fix | Theorem 1.3 / (1.3) | The theorem's truth hinges on `Λ` being the von Mangoldt function (`Λ(n)=0` for non-prime-powers), but the statement does not say so (only §1 does). A reader who takes `Λ(n)=log n` will find the proof's step (5.3) false. | Write "where `Λ` is the von Mangoldt function" in the statement; optionally add the `log n` remark of §3.3 above. |
| **R2** | should-fix | Lemma 2.1 proof | "so `R` is a polynomial of degree at most 1 in a neighbourhood of 0, hence everywhere" — the "hence everywhere" needs the standard identity principle for rational functions; and the case `N=0` (i.e. `P≡0`) is not covered by the lemma as stated (it is trivial there). | Add one clause: "a rational function agreeing with a polynomial on a neighbourhood agrees with it identically (identity principle)"; and note in §3 that `P≡0` is immediately contradictory. |
| **R3** | minor | §3 | Two implicit steps: (i) every `r ≥ 1` is realised by a squarefree `n ≥ 2` with `Ω(n)=r`; (ii) the detector's value on squarefree `n` depends only on `r`. | Add one sentence before (3.1). |
| **R4** | minor | §6.1 | "required for any algebraic detector of this type" is too broad: the corpus itself has the **global** exact identity `1_{n prime} = −μ(n)Λ(n)/log n` ([Q26] §…), which is algebraic in the broad sense and defeats nothing, because `Λ` is not a polynomial in the divisor functions. | Restrict the wording to "for any polynomial detector in the divisor functions (with `μ` adjoined)". |
| **R5** | minor | Abstract/title | Possible misreading against the classical fact that the **level set** `d_2(n)=2` characterises the primes exactly. The obstruction is to a polynomial *function* of the divisor functions, not to level-set conditions. | Add one clarifying sentence to the abstract. |
| **R6** | optional | §6.3 | Sharpen with the positive counterpart: `1_{n prime}=−μ(n)Λ(n)/log n` is a global detector using non-polynomial data, exactly consistent with the theorems' scope. | One sentence. |
| **R7** | optional | new remark | **Strengthening:** *rational* functions are excluded too. If `P=A/B` with `B` nonvanishing on all the values, then `A(d(n))=0` at every composite squarefree `n`, so `A ≡ 0` by the same exponential argument, and `P ≡ 0` contradicts the prime value. | Add as a remark; it costs two lines and pre-empts the obvious next question. |
| **R8** | optional | new remark | **Strengthening:** adjoining `Ω(n)` as an extra variable does not help either: the level values are then `Σ_λ λ^r q_λ(r)` with `q_λ` polynomials, and the largest `λ` dominates for large `r` (exponential separation), so vanishing for all `r ≥ 2` forces all coefficients to vanish. | Add as a remark if the note wants to advertise the strength of the obstruction. |
| **R9** | minor | §1 | State that the argument is over characteristic 0. | One clause. |

---

## 5. The specific questions asked

**(i) Statement precision.**
A: correct as stated in the note (`m ≥ 1`; the request's `m ≥ 2` is unnecessarily weak — `m=1` is
trivial since `d_1 ≡ 1`). B: correct (`m ≥ 1` likewise). C: correct **only after** fixing the
meaning of `Λ` (R1). In all three, "squarefree `n ≥ 2`" is the right quantifier, and the
"all `n ≥ 2`" consequence is immediate.

**(ii) Proof holes.**
* Are the λ's distinct? — Yes **after grouping**; the grouping is essential and the note does it
  (verified numerically: `m=2`, degree `≤2` gives λ's `1,1,2,1,2,4` → `{1,2,4}`).
* Is the Vandermonde applicable? — Yes; the matrix with rows `r=2..s+1` is
  `diag(λ_i²)·Vandermonde`, invertible; computed determinants listed in §2.3. The note's pole
  argument is equivalent and sound, with the identity-principle clause to be added (R2).
* Sign handling in B? — Correct, provided one groups by the **signed** exponent `γ=±λ`; the
  note does this, and Lemma 2.1 already allows negative λ's.
* C? — Correct for the von Mangoldt `Λ`; the request's hint (for `Λ = log n`) has an invalid step
  but the theorem survives with the corrected argument of §3.3.

**(iii) Does the squarefree version imply the "all `n`" version?** — **Yes**, in the right
direction: a detector valid for *all* `n ≥ 2` would in particular be valid for all squarefree
`n ≥ 2`, which is impossible. (The squarefree statement is the stronger/harder one, so its
negation implies the negation of the weaker one.) Note also that the squarefree restriction is
*needed by the proof*, not by the statement: for non-squarefree `n` the tuple
`(d_1(n),…,d_m(n))` is not a function of `Ω(n)` alone, so the exponential reduction does not apply
— but the squarefree subset already yields the contradiction. The note says this correctly
("Consequently no such `P` works for all `n ≥ 2` either", §1 after (1.1)).

**(iv) Classical context / relation to the parity barrier.**
* This is an **algebraic** statement about polynomial identities among arithmetic functions; it
  uses no sieve, no analytic input, and no hypothesis about primes. The note's §6.2 says exactly
  this ✔ and should be kept verbatim.
* It is **not** an instance of the sieve parity theorem. The parity theorem constrains weights
  that depend only on small-prime divisibility patterns; these theorems constrain the algebraic
  span of finite families of divisor functions. Conversely, the classical parity barrier does
  **not** imply these theorems (it is silent about pointwise polynomial identities), and these
  theorems do **not** imply the parity barrier.
* The right way to position the result: it shows that the **pointwise** detector route of [Q26] /
  [U26] cannot be globalised by enlarging the family of divisor functions — the bounded-`Ω`
  layer is structurally necessary, not an artefact. This is consistent with [Q26]'s detector,
  which is valid only on `{n ≥ 2 : Ω(n) ≤ C}`; there is **no conflict** with [Q26] or [U26].
* Classical anchors: the mechanism is the standard linear independence of exponential sequences
  (equivalently, the non-degeneracy of linear recurrences in the Skolem–Mahler–Lech family); the
  statement "the prime indicator is not a finite exponential-polynomial in `Ω`" is a special case
  of it. If the note wants a literature anchor for the *characterisation-of-primes-by-multiplicative-
  functions* neighbourhood (Spiro, Vsemirnov), such citations should be checked by the author —
  I could not verify them from within this workspace, so I do not assert them here.

**(v) Counterexamples.** None exist for A, B or C as stated. The only way to "defeat" them is to
leave the polynomial class (e.g. the corpus's own `−μ(n)Λ(n)/log n`, which is global and exact),
to use infinitely many divisor functions, or to restrict the range (`Ω(n) ≤ C`), which is exactly
the regime of [Q26]/[U26]. A useful *counterexample check* to cite in the note: on the layer
`Ω(n) ≤ C` the quadratic detector of [Q26] works, so the theorems cannot be extended to the
bounded-`Ω` regime — i.e. the hypotheses "all squarefree `n`" and "`Ω(n) ≤ C`" are genuinely
different, and the note should say that explicitly at least once.

---

## 6. Numerical appendix (all recomputed during this audit)

```
Vandermonde rows r=2..s+1:
  λ={1,2}            det = 4
  λ={1,2,4}          det = 384
  λ={1,2,4,8}        det = 4128768
  λ={-1,1,2}         det = 24
  λ={-4,-1,1,2,8}    det = 10032906240
  λ={3,9,27,81}      det = 2740822750443967500

Monomial → λ grouping (m=2, total degree ≤ 2):
  monomials 1, x1, x2, x1², x1x2, x2²  →  λ = 1, 1, 2, 1, 2, 4
  ⇒ three distinct λ only; grouping is mandatory.

Theorem B tiny instance (γ ∈ {+1,−1}, equations at r=2,3):
  e = (0,0)  ⇒  V₁ = 0 ≠ 1  ⇒ contradiction.

Theorem A tiny instance (λ ∈ {1,2,4}):
  the finite constraints r=1,2 are satisfiable, e.g. d=(2,−1/2,0) gives V₁=1, V₂=0,
  but then V₃=−2 ≠ 0 — the obstruction is genuinely asymptotic (it appears only when all
  r ≥ 2 are imposed), which is worth stating in the note: no finite truncation of the
  condition is contradictory.
```

**Bottom line:** Theorems A, B and C (as stated in
`docs/papers/no-global-polynomial-prime-detector.md`) are **ACCEPT**; the proofs are complete
and elementary; only R1–R3 (and optionally R4–R9) should be edited. The one substantive caveat
is that the request's hint for C silently assumes `Λ(n)=log n`, under which its key line is
false — the note's von Mangoldt formulation avoids this, and the theorem is in fact true for
`log n` as well by the argument in §3.3.
