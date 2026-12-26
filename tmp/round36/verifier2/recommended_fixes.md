# Round 36 — actionable corrections recommended by verifier2

Companion to `tmp/round36/verifier2/audit_round36.md`.  These are **suggested** edits for the
lead/authoring agents; verifier2 did not modify `docs/` or any other file.

## A. Statements that are safe to keep (verbatim or near-verbatim)

* (prover §2.2 / paper §2.1) the squarefree Lagrange detector — verified numerically; keep, but
  add the sentence: *"Off the squarefree set the same functional is not an indicator; e.g. for
  `C=2`, `Σ_k c_k d_k(p²) = 1/2`."*
* (prover §2.3 / note Lemma 2 / paper §2.2) the affine-linear no-go — keep; add
  *"the obstruction is algebraic (a degeneracy of the family `{d_k}`), not a sieve-theoretic
  parity theorem; it does not apply to nonlinear detectors or to restricted (squarefree) sets."*
* (prover §1, §3, §4; note §3) the description of Walsh's theorem 1.1 and of what it does
  **not** give (no AP uniformity, no uniformity in `k,l`, no short intervals, no diagonal
  powers, no Selberg weights, log-saving only) — accurate and important; keep.
* (prover §4.2) the quantitative point *"one needs `η > k+l-2` after the sieve"* — keep and
  **cross-reference it from §5 and from paper §4**, because it contradicts the hypotheses
  stated there.
* (note §6) the parity discussion — keep as the model wording for the other two documents.

## B. Statements that must be removed or rewritten

| Location | Current claim | Problem | Suggested replacement |
|---|---|---|---|
| paper §4, last paragraph of §4 | "One obtains (4.4): `π₂(x)=C_tw x/log²x+o(x/log²x)`" | Does not follow: (i) hypothesis error too weak (`δ>0` vs needed `δ>k+l-2`); (ii) Selberg weight is a majorant — sieve constant ≠ twin-prime constant (`z=x^{1/2}` example: `1.123 x/log x` vs true `x/log x`); (iii) the exact cancellation `Σ_k c_k M_k = N_1` is invisible to termwise main-term evaluation | Replace with: *"We do **not** obtain (4.4). Three gaps remain: (G1) the hypothesis's error must be strengthened to an `x`-power saving (or `δ>k+l-2`); (G2) the Selberg majorant evaluates the sifted sum only up to a parity-type constant factor, so `C_tw` is not determined; (G3) the detector's cancellation survives only if the restricted moments `M_k` are known to absolute accuracy `o(x/log²x)`, i.e. relative accuracy `o(1/log x)` on sifted counts — precisely the parity-level accuracy that sieve methods cannot deliver."* |
| paper §4 | "Any positive `θ>0` suffices by taking the fixed parameter `C` large enough" | Ignores the `s=log R/log z = 2` boundary (`β`-sieve needs `s>2.44`) and the growth of the required moment list | *"Any positive `θ` would suffice *if* the gaps above could be closed; the sieve parameter must in addition be kept at `s>2` (e.g. `z=R^{1/(2+ε)}`, `C=⌈(2+ε)/θ⌉`), and the list of required fixed moments then grows like `1/θ`."* |
| paper §4 | "A Selberg lower-bound sieve of level `R≍z` plus (4.1) … evaluates the resulting bilinear sum term by term" | A lower-bound sieve gives a bound with a *smaller* constant; it never yields the asymptotic | *"The Selberg majorant gives an upper bound with the sieve constant; the lower-bound sieve gives a smaller constant. Neither evaluates the restricted sum."* |
| prover §5.4 | "用 Selberg 权重 W … 以及标准 sieve fundamental lemma，将 z-rough 条件换成 W 的带权渐近" | Same as above; the fundamental lemma gives bounds | Replace with the G1–G3 statement above. |
| prover §5.4 | "于是得到 π₂(x)=C_tw x/log²x+o(x/log²x)" | As above | Delete the boxed formula; replace by the gap statement. |
| prover §5.5 | "即 `APW(θ,C,δ)`（加上标准 Selberg/矩估计）推出孪生素数定理" | False as stated | *"What `APW` would give, at best, is an upper bound with the sieve constant — and the constant, not the order, is the obstruction."* |
| note §5 (last paragraph of §5) | "If such a theorem were available, the algebraic expansion would be legitimate … Completing the positivity/optimization step would still be a separate theorem" | Understates: `JC` is (i) false in its literal reading (error `O_A(x^η(log x)^{−A})` fails for the diagonal `τ²`, whose classical error is `O(x^η(log x)^2)`), and (ii) insufficient even if granted: the detector identity `P_C(τ(n))P_C(τ(n+2))=1_{twins}` holds only on the bounded-`Ω` set, and the unrestricted joint moments have leading size `x(log x)^K` (e.g. `τ(n)²τ(n+2)² ≍ x(log x)^7`) with a *unique* highest log power, so no cancellation to `x/log²x` is possible | Rewrite as: *"`JC` is a candidate input for the *sieve-weighted* version of the problem, not for the pointwise detector; and as stated it is false in the diagonal case."* |
| note §3 | "The unweighted version follows with `Φ=1_{(0,1]}`" | `1_{(0,1]}` is not `C_c^\infty`; the `O`-constant depends on `Φ` | *"The sharp-cutoff version does not follow formally from (W); it requires an extra argument."* |
| paper §3 | reason given for why (3.1) does not give (3.2) | Misidentified: (3.2) is a finite combination of sums Walsh *does* estimate; the real problems are the sharp cutoff and the fact that the global sum is not the twin-prime count | Rewrite as in audit D2. |
| paper §4 / prover §5.3 | justification of (4.3)/(5.4) | Cauchy–Schwarz + second moment gives `x/p`, not `x/p²` | Use the first-moment argument: `Σ_{m≤X}d_l(am+b) ≪ X(log X)^{l−1}` and `max_{m≤x}d_k(m)=x^{o(1)}`; add the `n+2` case and the roughness hypothesis. |
| paper refs | `[M15] Maynard` | never used | remove, or explain the Maynard route |

## C. Additions worth making (cheap, and they strengthen the note)

1. Print the explicit coefficients: `c = (−1,1)` for `C=1`; `c = (−5/2, 4, −3/2)` for `C=2`.
   This makes the theorem concrete and checkable.
2. Print `Σ_k c_k d_k(p²) = 1/2` for `C=2` — the single most convincing illustration that the
   linear detector is squarefree-only.
3. Add the `z = x^{1/2}` sanity check to the discussion of the sieve constant:
   *"the number of `z`-rough `n ≤ x` is `π(x) ≈ x/log x`, whereas the density model predicts
   `x∏_{p≤z}(1−1/p) ≈ 2e^{−γ}x/log x ≈ 1.123 x/log x`; the twins analogue is `4e^{−2γ}`."*
   This is the cleanest way to explain why the sieve constant cannot be replaced by the
   twin-prime constant.
4. In the note, state explicitly the *exact* identity
   `Σ_k c_k M_k = N_1` with `M_k = Σ_{n: z-rough, sqfree} d_k(n)` and
   `N_r = #{n: Ω(n)=r}`, and the consequence that recovering `π₂` from the `M_k` requires
   relative accuracy `o(1/log x)` on sifted counts — the parity-level requirement.

## D. Suggested final verdict lines

* paper: *"Status: unreviewed research note. **Part I** records two elementary algebraic
  observations (a pointwise detector on bounded-`Ω` integers; the linear no-go caused by prime
  powers). **Part II** states, and *does not* claim, a conditional program: an AP-uniform
  averaged Walsh theorem would have to be combined with a mechanism that evaluates sifted
  counts with the correct constant. We show that the Selberg majorant does not provide such a
  mechanism and that the detector's exact cancellation survives only at parity-level accuracy.
  Hence no implication of the twin-prime asymptotic is established here."*
* prover: replace "§5 严格的**条件**定理（新桥，不是无条件结果）" by
  "§5 条件归约的**缺口清单**（不是定理）".
* note: replace "### 5 An exact sufficient missing-distribution statement" by
  "### 5 Candidate missing-distribution statements (and why they are not sufficient as stated)".
