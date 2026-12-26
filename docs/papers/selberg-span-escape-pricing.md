# The exact price of a sieve escape: a Schur-complement identity, the full divisibility span, and the twin-scale divisor gap

**Mao Chen**

*Independent researcher.*

December 2026

*Status: round 101 tool-attack program, direction 2. Prover-level results; all identity claims machine-verified in exact rational arithmetic; external anchors live-verified 2026-12-27 (Lichtman arXiv:2109.02851v2: API + full text). Full audit trail in `tmp/round101/tool02-non-selberg-weights.md`. Referee pass pending.*

## Abstract

The falsification of "smooth divisor-type upper-bound sieve weights \(\Lambda^\sharp\) evaluated by Kuznetsov spectral means improve the twin-prime upper-bound constant independently of \(\theta\)" (P194) carried an explicit scope clause: *non-Selberg weight systems whose constants depend directly on spectral data are not covered*. That clause is the only escape hatch from the structural lower bound \(C\ge 2/\theta\ge 2\) (J4) on the twin sieve constant. This paper converts the escape hatch from an omission into a priced mechanism. **Theorem 1 (four uses of residue-class dependence).** Selberg upper-bound sieving on the twin sequence \(u=n(n+2)\) is quadratic-form minimization over the divisibility span \(\Lambda(n)=\sum_{d\mid u,\,d<D}\lambda_d\): the square lemma \(\Lambda(n)^2\ge 1_{S_z}\) (valid iff \(D\le z\)), the main term \(x\,Q(\lambda)\) with \(Q(\lambda)=\sum_{d,e<D}\lambda_d\lambda_e\,g([d,e])\) depending on the sequence only through the density \(g=\rho/\varphi\), the Euler–Lagrange system \(\sum_e g([d,e])\lambda_e=0\) with exact minimum \(1/(G^{-1})_{00}\), and the remainder budget capping \(D\le x^\theta\). The four places where "weights depend on residue classes only" enters are itemized (U1–U4); within the span the constant is one-dimensional in \((g,s=\log D/\log z)\) and spectral data enters only through \(\theta\) — the mechanical origin of J4 and of the P194 \(\theta\)-transport law. **Corollary (range sharpening).** The effective extent of "Selberg type" in P194's scope clause is the *full divisibility span*: any support \(D\le\min(z,x^\theta)\), any constraint on \(\lambda\) (including well-factorable/Lichtman weights), is in scope; support extension never escapes. **Theorem 2 (exact escape pricing).** Adjoining Type-II factorization-profile functions \(V\) (the \(\nu_B\) operator of X4 is the prototype) with coefficients \(c\), the coupled main term \(\Phi(\lambda,c)=\lambda^\mathsf{T}G\lambda+2\lambda^\mathsf{T}\Gamma c+c^\mathsf{T}\Sigma c\) satisfies the exact identity
\[
\min\Phi=\frac{1}{(G^{-1})_{00}+\kappa},\qquad
\kappa=(G^{-1}\Gamma)^\mathsf{T}\bigl(\Sigma-\Gamma^\mathsf{T}G^{-1}\Gamma\bigr)^{-1}(G^{-1}\Gamma)\ \ge\ 0,
\]
with \(\Sigma-\Gamma^\mathsf{T}G^{-1}\Gamma\) the \(L^2\) residual Gram of the Type-II functions against the divisibility span: *the escape is priced as coupling strength × inverse new information*, and \(\kappa>0\) iff the \(V\)'s leave the span with nonzero coupling. Small-box \(\nu_B\) weights (box elements \(\le z\)) degenerate into the span exactly — residual \(=0\), machine-verified — so the naive escape is dead; escape must be sought at scales \(\gg z\). **Theorem 3 (twin-scale perfection).** \(d=n+a\mid n(n+2)\iff n+a\mid a(a-2)\); hence for \(|a|\le A\) with \(a\notin\{0,2\}\) and \(n>A^2+3A\) no \(n+a\ne n,n+2\) in the window divides \(n(n+2)\) — at twin scale (\(A=2\), \(n\ge11\), verified) the \(\nu_B\) detector reads the twin structure itself without noise, and at that scale the coupled Gram entries are expectations of *mid-range divisor events on the \(z\)-rough set at \(\sqrt x\) scale*. **Gap-T101 (named).** Converting the combinatorial certificate (\(\nu_B\ge2\Rightarrow\Omega\ge3\), distribution-free) into a constant gain requires main-term-precision (\(o(1/\log^2x)\)) asymptotics for those mid-range divisor events — magnitude results (Ford-type) exist, precision does not; the input is parity-breaking-strength, and until it is supplied the escaped constant \(C_{\mathrm{new}}=1/((G^{-1})_{00}+\kappa)\) is not evaluable and no new constant is claimed. Lichtman's \(\pi_2(x)\lesssim 3.29956\,\Pi(x)\) at distribution level \(x^{10/17}\) is independently verified (arXiv API + v2 full text, Theorem 1.2 verbatim). Consequence for the twin prime conjecture: this channel is the unique one on which both sides are still open — if Gap-T101 is ever proved, the lower-bound sieve can down-weight \(\Omega\ge3\) survivors at depth \(z=x^{1/2}\) while retaining twin pairs, reducing a TPC proof to one distribution input; if instead a span-extended blindness theorem (a J1-type result covering factorization-profile weights) is proved, the channel is closed permanently and the obstruction itself is a structural theorem.

## 1. Setup

Sieve the twin sequence \(A=\{u=n(n+2):n\le x\}\), \(A_d=\#\{n\le x:d\mid u\}\), sifting level \(z\), \(P(z)=\prod_{p<z}p\), \(S_z=\{n\le x:(u,P(z))=1\}\), density \(g(d)=\rho(d)/d\) with \(\rho(d)=\#\{a\bmod d:d\mid a(a+2)\}\) multiplicative, \(\rho(p)=2\) for odd \(p\), \(\rho(2)=1\). The divisibility span is the set of weights \(\Lambda(n)=\sum_{d\mid u,\,d<D}\lambda_d\) with \(\lambda\in\mathbb R\), \(\lambda_1=1\). Throughout, "Selberg type" means: weights in this span, assembled by the square mechanism, with main term evaluated by density and remainder budgeted by level of distribution.

## 2. Theorem 1 (the quadratic form and the four uses of residue-class dependence)

**(a) Square lemma.** If \(D\le z\) then \(\Lambda(n)^2\ge 1_{S_z}(n)\) pointwise: a sifted \(u\) has no nontrivial divisor below \(z\), hence \(\Lambda(n)=\lambda_1=1\). The constraint \(D\le z\) is structural — for \(D>z\) the pointwise majorization fails. *(b) Main-term rigidity.* \(\sum_n\Lambda(n)^2=x\,Q(\lambda)+\sum_{d,e}\lambda_d\lambda_e r_{d,e}\) with \(Q(\lambda)=\sum_{d,e<D}\lambda_d\lambda_e g([d,e])\); the identity \(g([d,e])\,g((d,e))=g(d)\,g(e)\) (exact, multiplicativity) makes \(Q\) depend on the sequence only through \(g\): residue-class geometry does not enter. Machine check: the identity on a 12×12 grid and period-sampled Grams (periods 60, 2310) equal the density Gram entrywise, in exact rationals. *(c)* Minimizing \(Q\) under \(\lambda_1=1\): the Gram matrix \(G=(g([d,e]))_{d,e<D}\) is positive definite and \(\min Q=1/(G^{-1})_{00}\) exactly. *(d) One-dimensionalization.* For multiplicative \(g\) of dimension \(\kappa\), \(\sum_{d<D}g(d)\asymp(\log D)^\kappa\): the minimum depends only on \((\kappa,s)\), and the remainder budget \(|r_{d,e}|\) for \([d,e]\lesssim D^2\) caps \(D\le x^\theta\), whence \(s=\log D/\log z\le 2\theta\) at \(z=x^{1/2}\) — the mechanical origin of \(C\le 2/\theta\) and of the \(\theta\)-transport law.

**The four uses (escape-hatch localization).**

| # | place | content | replaceable? |
|---|---|---|---|
| U1 | weight ansatz \(\Lambda=\sum\lambda_d 1_{d\mid\cdot}\) | the span itself | **yes — the hatch** |
| U2 | square mechanism \(\Lambda^2\ge 1_{S_z}\) | sign-free; costs \(D\le z\) | keepable for any \(w\) with \(w=\pm1\) on \(S_z\) |
| U3 | density substitution \(A_{[d,e]}=xg([d,e])+r\) | makes \(Q\) residue-blind | not within U1 |
| U4 | remainder budget \(\sum\lvert r\rvert\) | level-of-distribution input caps \(\theta\) | the classical home of spectral methods (errors only, never constants) |

## 3. Theorem 2 (Type-II coupling and the exact Schur escape identity)

Adjoin Type-II functions \(V\) (box counts / factorization profiles; \(\nu_B\) of X4 is the prototype) with coefficients \(c\), weight \(w=\Lambda+\sum_V c_V V\), square mechanism retained (any \(w\) equal to \(\pm1\) on \(S_z\) majorizes). The coupled main term is
\[
\Phi(\lambda,c)=\lambda^\mathsf{T}G\lambda+2\lambda^\mathsf{T}\Gamma c+c^\mathsf{T}\Sigma c,\qquad
\Gamma[d][V]=\langle 1_{d\mid\cdot},V\rangle,\quad \Sigma[V][V']=\langle V,V'\rangle,
\]
the Gram entries being shifted-divisor and Type-I/II sums whose delta-method decomposition carries the Kloosterman/Kuznetsov spectral kernel \(K(n,m)\) — *spectral data enters the constant through the Gram entries, never through pointwise phases* (the pointwise route was mined out by X1: it lies in the multiplicative closure).

**Theorem 2 (Schur escape identity).** With \(\widehat G=\begin{pmatrix}G&\Gamma\\ \Gamma^\mathsf{T}&\Sigma\end{pmatrix}\) positive definite,
\[
\min\Phi=\frac{1}{(\widehat G^{-1})_{00}}=\frac{1}{(G^{-1})_{00}+\kappa},\qquad
\kappa=(G^{-1}\Gamma)^\mathsf{T}(\Sigma-\Gamma^\mathsf{T}G^{-1}\Gamma)^{-1}(G^{-1}\Gamma)\ge 0,
\]
\(\Sigma-\Gamma^\mathsf{T}G^{-1}\Gamma\) being the \(L^2\) residual Gram of the \(V\)'s against the span. \(\kappa>0\) iff some \(V\notin\operatorname{span}\) couples nonzero. *The escape is priced: constant gain = coupling × inverse new information.* \(\square\)

*Machine verification* (exact rationals, period 2310, span \(\{1,2,3,5,6\}\) + boxes \(\{7,11\}\)): residual Gram \(=\mathrm{diag}(10/49,\,18/121)\); \(\kappa=28/45\) matching \((\widehat G^{-1})_{00}=328/45=20/3+28/45\) digit-for-digit; \(\min_{\mathrm{Selberg}}=3/20\to\min_{\mathrm{ext}}=45/328\), exact gain \(21/1640\); pointwise majorization at \(z=13\) with zero violations. *Reading guard:* boxes \(\{7,11\}\) carry divisibility indicators at moduli beyond \(D\) — this instance demonstrates *support extension, still inside the span*; its gain is the standard depth gain, \(s\le 2\theta\)-capped. A genuine escape requires \(V\) outside the divisibility span at *all* scales.

## 4. Theorem 3 (range sharpening: the span is the extent of "Selberg type")

**Theorem 3.** Every major-assembly \(w(n)=\sum_{d\mid u,\,d\le D}\lambda_d\) — arbitrary real \(\lambda\), any \(D\le\min(z,x^\theta)\), any factorization constraint on \(\lambda\) — has constant \(=\Phi(g,s)\), one-dimensional; spectral/\(\eta\) data enters only through \(\theta\). Small-box \(\nu_B\) weights (box elements \(\le z\)) lie in the span exactly — e.g. \(1_{4\mid n(n+2)}\equiv 1_{2\mid n(n+2)}\) — with residual Gram \(=0\) (machine-verified) and zero escape. \(\square\)

Consequence: P194's "non-Selberg-type weight systems", to have content, must leave the divisibility span *as such*; well-factorable/Lichtman weights (strong factorization properties are still divisibility-span data) do not escape — consistent with their historical classification as level-raising, not constant-lowering.

## 5. Theorem 4 (twin-scale perfection lemma)

**Lemma.** For integers \(n\) and \(a\ne0,-2\): \(d=n+a\mid n(n+2)\iff n+a\mid a(a-2)\), since \(n(n+2)=(n+a)(n+2-a)+a(a-2)\). \(\square\)

**Corollary (twin-scale perfection).** For \(|a|\le A\), \(a\notin\{0,2\}\), and \(n>A^2+3A\) (so that \(n-A>A^2+2A\ge|a(a-2)|\)), the divisors of \(n(n+2)\) in \([n-A,n+A]\) are exactly \(\{n,n+2\}\). Verified instance: \(A=2\), \(n\ge11\). *(The sufficient bound \(n>A^2+3A\) corrects the round-file's \(n>A^2+A\); at \(n=A^2+3A\) the divisor \(n-A=A^2+2A\) is a genuine counterexample, e.g. \(A=2,n=10\): \(8\mid120\).)*

At twin scale the Type-II detector's reading equals the twin structure itself, noiselessly: the certificate direction (\(\nu_B\ge2\Rightarrow 3\le\Omega(u)\le t+1\), distribution-free, X6/X7) separates twin pairs from all non-twin survivors pointwise at \(z=x^{1/2}\) depth. What it cannot do unaided is convert into a constant: the coupled Gram entries \(\Gamma,\Sigma\) at that scale are expectations of mid-range divisor events on the \(z\)-rough ensemble — precisely the parity-split computation.

## 6. Gap-T101 (named): the twin-scale Type-II expectation is a parity-breaking input

**Definition (Gap-T101).** Prove, for \(z=x^{1/2+o(1)}\) and \(z\)-rough survivors \(u=n(n+2)\), \(n\in[x,2x]\):
\[
\sum_n \mathbf 1\{\exists\text{ nontrivial factorization }u=m_1n_1,\ m_1\in[x^{1/2-\delta},x^{1/2+\delta}]\cdot B\}
=(\text{main term})(1+o(1/\log^2 x))
\]
— a *precision* estimate; magnitude is known (Ford-type distribution theorems), precision is not.

Status of the surrounding mechanism: (i) small-box degeneracy — proved (Theorem 3); (ii) combinatorial certificate — proved, distribution-free; (iii) expectation conversion — blocked exactly by Gap-T101: the strongest published shifted-divisor tools reach power-saving asymptotics only down to \(x^{8/9+\varepsilon}\)-type ranges [Top], and no main-term asymptotic for \(\sqrt x\)-scale mid-range divisor counts exists. The window-scale spectral gate ML-B1′/O-E is a *sibling* input (windowed spectral sums ≠ rough-set mid-range divisor asymptotics); success of one does not imply the other — the interface is registered, not conflated.

*Reverse check (P194 coverage).* Inside the span: covered, no escape (Theorem 3). Outside the span: exempt in form, but \(C_{\mathrm{new}}=1/((G^{-1})_{00}+\kappa(\Gamma,\Sigma))\) with twin-scale \(\Gamma,\Sigma\) = Gap-T101 input ⇒ not evaluable today; whether it beats \(2/\theta\) is undecidable with current tools. **No new constant is proved.**

## 7. The P194 exemption clause, audited

| clause | status after this paper |
|---|---|
| "non-Selberg weight systems with constants depending on spectral data not excluded" | holds in form; the escape-hatch existence is constructive (Theorem 2 weights), its computability is blocked (Gap-T101); "non-Selberg type" is now decidable via the span characterization (Theorem 3) |
| \(\theta\)-transport law | strict inside the span (Theorem 3 extension); outside the span, the expectation input is itself a \(\theta_2=1/2\)-type distribution problem — escape, if real, is priced in another \(\theta\)-type resource, not in the one-dimensional \(s\) |
| pointwise majorization \(\Lambda\le\Lambda^\sharp\) | preserved (square mechanism on any \(w=\pm1\) on \(S_z\)) |
| interface with X4 | \(\nu_B\) is the first usable new generator, one-way: certificate free and pointwise, expectation blocked by Gap-T101; Y1's conditional \(\alpha\)-deduction is the combinatorial ancestor of \(\kappa\) |
| interface with X1/X5, J1/J3 | pointwise phase coupling mined out (multiplicative closure); residue-blindness of U3/U4 is the analytic face of J1; Gap-T101 is the precision form of J3's reverse half |

**Verdict on the hatch: formally open, substantively unliquidated.** This is the unique direction on the parity barrier (O-C) with both sides unsealed: a J1-type span-extended blindness theorem would seal it from below; Gap-T101 would open it from above.

## 8. Consequences for the twin prime conjecture

This paper builds a *pricing machine*, not a proof. If **Gap-T101** is ever proved:

- **Upper-bound side.** \(C_{\mathrm{new}}=1/((G^{-1})_{00}+\kappa)\)-type non-Selberg systems become computable; the twin constant lowers along the "spectral data enters the constant directly" channel, and the HL value 1.0 is no longer structurally blocked by the factor-2 gap (that block is proved only inside the span).
- **Lower-bound side (the load-bearing direction for TPC).** The same input lets the lower-bound sieve, at depth \(z=x^{1/2}\), down-weight \(\Omega\ge3\) survivors via the free \(\nu_B\) certificate while retaining \(\Omega=2\) survivors (= twin pairs, by Theorem 4); if the down-weighting error enters the remainder, a lower bound \(\pi_2(x)\gg 2C_2x/(\log x)^2(1+o(1))\) becomes provable — the TPC proof path reduces to a single distribution input.
- **Reverse closure.** If instead a span-extended version of the blindness theorem J1 is proved ("every expectation-computable weight system, Type-II included, has twin constant \(\ge2\)"), the channel is sealed and the sealing is itself a structural theorem. Neither has happened; both are now precisely stated targets.

## 9. Verification record

- All identity claims machine-verified in exact rational arithmetic (python `-I`, stdin-inline Fractions; no persistent scripts, no `tests/` modification): density algebra 12×12; Selberg toy system (\(z=7\), span \(\{1,2,3,5,6\}\)): \(\lambda^\ast=(1,-9/10,-9/10,-1/4,9/10)\), \(\min=3/20\) with period-30 sampled expectation equal exactly; extended class (boxes \(\{7,11\}\), period 2310): \(\min=45/328\), gain \(21/1640\), \(\kappa=28/45\) digit-matching the joint inverse; small-box degeneracy residual \(=0\); window-lemma instance \(A=2\), \(n\ge11\).
- External anchor live-verified (2026-12-27): Lichtman arXiv:2109.02851v2 — API metadata + full-text PDF (437,189 B, streamed zlib parse): Theorem 1.2 verbatim \(\pi_2(x)\lesssim 3.29956\,\Pi(x)\), level \(x^{10/17}\), "2.94% refinement" over Wu's 3.39951; arithmetic re-checks \(17/5=3.4\ge3.29956\) and \(1/\beta_2=10^{20}/426645028414864191641\approx0.23439\).
- Ledger anchors: `docs/REPORT.md` J4 (:3844), P194 (:4059), C-36 (:4437), \(\beta_2\) first-hand values (:3758, :4290), X4 (:3980), X1/X6/X7/Y1 (:1954, :2038), O-C/O-E per `docs/LEDGER-COVERAGE-MAP.md` :16, :22, :76, :90.
- No numeric experiments are used as evidence; all quoted numbers are exact rationals.

## References

[Licht] J. D. Lichtman, *A modification of the linear sieve, and the count of twin primes*, arXiv:2109.02851v2; Alg. Number Th. 19:1 (2025) (journal ref per repo round-47 capture; not load-bearing here). — [Top] B. Topacogullari, QJM 2016 (repo anchor). — Ledger rows as cited in §9. — Companion papers: *Operator-cluster boundary audit* (`docs/papers/operator-cluster-boundary-audit.md`), *Sieve trap anti-hallucination benchmark* (`docs/papers/sieve-trap-antihallucination-benchmark.md`). — Round-101 audit trail: `tmp/round101/tool02-non-selberg-weights.md`.
