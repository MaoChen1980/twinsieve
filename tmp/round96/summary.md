# round96 summary (≤10 lines) — post-audit (REJECT; 2026-12-26)

1. **REJECTED: the headline (Theorem A, "Problem 2.5 CLOSED, answer NO") is NOT
   established.** Fatal convention conflation (audit finding 3): F(z)=Σa_k k^z is
   ℓ¹-bounded on Re z < 0 but the zero constraints sit at +2,+3,…; under
   D(s)=Σa_k k^{−s} the zeros −2,−3,… exist but the ℓ¹ bound holds on Re s ≥ 0.
   No reading makes Steps 2/3 simultaneously true; the proof proves only a
   sign-flipped chimera (Theorem A′, negative moments). 1/Γ(s+2) shows the zero
   pattern is realizable by an entire function bounded on every strip.
2. **Corollary A.3 is FALSE — new referee counterexample (ledger P244, 已证)**:
   the Taylor coefficients q_k (k≥1) of Q(w)=exp(−(1−w)^{−1/2}) are nonzero
   (q₁ = −e^{−1}/2), rapidly decaying (a fortiori ℓ¹), with Σ q_k k^n = 0 for
   every n ≥ 1 (flatness of Q at w=1; verified analytically + numerically to
   ~1e−38 at r = 1−10^{−4}). The moment map on ℓ¹/rapid-decay is NOT injective;
   the homogeneous system has a nontrivial rapidly-decaying kernel. Consequence:
   a formal particular solution, if one exists in any class, can be shifted by
   kernel elements.
3. **Problem 2.5 stays OPEN**; nothing in detector-resolution-hierarchy.md §2
   becomes obsolete. Fallen with A: Theorem A, Corollaries A.3/A.4, Prop 3c.2
   (injectivity + closure), Prop 3d.3, the closing move of Prop 3b.3.
4. **Surviving, ledgered as P245 (已证)**: Step-1 reduction (Σa_k k² convergent
   ⇒ ℓ¹); Lemma A.1 (audit's two-line repair applied verbatim); Lemma A.2
   (half-plane Blaschke uniqueness — true but INAPPLICABLE to Problem 2.5,
   recorded as a tool with that boundary); Action-1 escape laws: V₁^{(N)}=2^N−1
   and V₂^{(N)}=N·2^{N−1} exact, V_R=2^N(N/2)^{R−1}(1+o(1)); e^{−ck} escapes at
   rate ln(1+e^{−c})>0, e^{−c√k} at rate ln 2; Prop 2.7: every nonzero
   nonnegative weight fails; Γ-normalized smoothing limits to the δ_{k,1}
   Dirichlet series, which violates the required zeros (only the "consistent
   with Theorem A" framing is withdrawn).
5. **Surviving further**: Carlson annotation (e^{z²}sin(πz) refutes the literal
   fetched dichotomy; mandatory annotation in the source record); Prop 3a.3 as
   conditional; Prop 3c.1 (Vandermonde density, exact 1,2,12,288,34560,24 883 200);
   Prop 3d.1/3d.2 (Σa_k p(k) = p′(0) + λp(0), one free parameter λ=F(0)).
6. All exact identities re-verified by the referee (python -I / Fractions;
   verify_round96.py output byte-identical to verification-output.txt, 7/7 PASS).
7. Source-record corrections (audit finding 9): arXiv:2108.12846 = Armen
   Vagharshakyan (sole), not Mitkovski–Poltoratski; arXiv:2502.13282 = Andrew
   Fiori (sole, v1–v3), not Fiori–Gafni–Simoni; fetched e-print is v3 not v1;
   unverified JNT/ScienceDirect claim dropped.
8. Residue OPEN (formulation unchanged): Abel-summability version (A(t)=Σa_k t^k
   on [0,1), (t∂_t)^nA(t)→δ_{n,1} at t→1⁻; referee's boundary-jet form: formal
   Taylor series of G(w)=Σa_k w^k at w=1 equals λ+log w, G in the Wiener algebra,
   G(0)=0). NEW open question: can the P244 kernel build a genuine solution?
9. Files: proof.md (post-audit relabeled), audit.md (REJECT verdict), sources/*.md
   (corrected), verify_round96.py + verification-output.txt; round doc
   docs/ROUND96-moment-kernel-counterexample.md; ledger rows P244/P245.
