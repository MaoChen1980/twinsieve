# The Archimedean gate and spectral reciprocity: a No-Go theorem for purely non-Archimedean bridges, an automorphic-period test at shift two, and a GL(3)×GL(2) reciprocity audit of the balanced ternary barrier

**Twinsieve Working Group** (software project: <https://github.com/MaoChen1980/twinsieve>)

*Unreviewed preprint (round #46 of the twinsieve ledger; companion Chinese round report: docs/ROUND46-archimedean-bridges.md). No DOI, no peer review. An independent adversarial referee agent (fresh context) blind-verified every literature anchor through arXiv/Springer/Numdam fetches and re-audited all exponent ledgers; its raw verdicts are quoted verbatim in the round report. Three literature mismatches in the Prover's first draft were caught and replaced by the referee (recorded in §4 and the round report's correction log).*
> **Positioning note (added after author review, 2026-12-24):** This document is a *systematization and engineering audit* — a faithful organisation of classical analytic number-theoretic principles and of this project's own prior results, with adversarial verification of external anchors. It is intended as an AI-assisted research-workflow and pitfall-avoidance reference; the authors do **not** claim it as original pure-number-theory research. The genuinely new mathematical content of this program is concentrated in the companion paper *A perturbation calculus for the singular series of admissible tuples* (docs/papers/singular-series-calculus.md), which contains the perturbation ratio formula, the dilation law, and the non-monotonicity theorem for admissible superset extension.

---

## Abstract

Round #46 continues the pure-theory mode of round #45 with one structural asset carried forward: a cross-domain bridge into the shifted sieve **must contain an Archimedean spectral component** to carry the additive shift. Three propositions are audited under the four-step cycle, adjudicated by an independent referee:

1. **P191 — a No-Go theorem (proved, within a stated category) and the U0′ axiom.** In the category of sieve-transmission functors that are linear, place-local over finitely many non-Archimedean places, and trace-pairing preserving, the additive-shift transmission channel is **identically zero**: place-local functionals factor through finite quotients Z/pZ (where the shift is a permutation), the project's machine-checked J1/R1 zero theorem makes all such data parity-blind, and local class field theory — under the standard *discrete-coefficients convention*, as the referee requires us to flag — blocks p-adic deformations from manufacturing additive functionals. The referee approves the status *proved (in-category)* while requiring three annotations: the H¹ citation's convention dependence; the theorem's marginal content (a categorical compression of W10, J1/R1 and the round-#45 AS/Kummer dichotomy — it must not be cited as an independent new constraint); and U0′'s boundary (a *pre-check filter*: it has zero force against bridges whose Archimedean component is present but degenerate — which is exactly how the Λ-half of P192 dies).

2. **P192 — the automorphic-period bridge at shift two: split verdict, one block point corrected.** The Λ(n)Λ(n+2) half **passes U0′** — in the Kuznetsov/Poincaré channel the shift enters through the Archimedean Kloosterman–Bessel phase 4π√(nh)/c — but closing the ledger against the HL main term 2C₂·x requires **zero-pair-correlation (GUE-grade) input for the ζ-family**: the referee rejected our first draft's "density-hypothesis level" as a mis-location (the density hypothesis controls N(σ,T) and neither implies nor matches the two-point correlations; GRH plus density still falls short of twin-grade asymptotics). Blocked, on a named input stronger than and independent of the density hypothesis. The μ(n)μ(n+2) half is **falsified as a main-term channel**, on a stronger argument than our draft: period formulas (Waldspurger, Compositio Math. 54 (1985); Ichino–Ikeda, GAFA 19 (2010)) contain **no fixed additive shift at all** — Hecke-theoretic objects do not see the shift, so the transmission map is empty at the domain definition; moreover 1/ζ is not the L-function of any GL(n)/Q automorphic form (local factors of automorphic L-functions are inverse polynomials; 1−p^{−s} is a polynomial — a folk lemma, cited as such). The distilled boundary: period/spectral channels transport **divisor-type convolution weights** unconditionally (Motohashi, Ann. Sci. ÉNS 27 (1994); Topacogullari, Q. J. Math. 67 (2016) — including the **ternary** shifted convolution Σ d₃(n)d(n+h) with power saving, uniform in the shift) and **not primitive weights** (Λ: zero-correlation-grade ledger; μ: outside the premise class).

3. **P193 — GL(3)×GL(2) reciprocity at the balanced ternary barrier: blocked, with the block point demoted (special ruling: demotion holds conditionally).** The referee's blind fetches overturned our first draft's literature chain (the cited "Blomer–Khan GL(3)×GL(2) subconvexity" paper does not exist; Blomer–Khan's reciprocity papers are GL(2) objects, Duke Math. J. 168 (2019); Zacharias' reciprocity is the triple-product GL(2)³; Nelson: unverified) and replaced it with a fetched chain that supports the mechanism: Huang–Xu, Alg. Number Th. 17 (2023), 1715–1752 (published, unconditional hybrid GL(3)×GL(2) subconvexity); Kumar–Mallesham–Singh, arXiv:2006.07819 (GL(3)-spectral aspect, degenerate window); Han, arXiv:2612.09870 (preprint, GL(2)-spectral aspect, constant ≪_{π,ε} for fixed π). **Special ruling: the generalised Ramanujan conjecture exits the critical path** — overturning round #45's positioning that "the Ramanujan gap is the sole main bottleneck" — at the price of replacing one conjecture-grade gap by **three theorem-shaped gaps**: (α) sieve-compatible balanced ternary shifted-convolution spectral theory (well-factorable weights, composite moduli, shift pairing — no published coverage); (β) GL(3)-parameter-uniform GL(2)-spectral-aspect subconvexity (Han's constant is fixed-π; this gap is larger than our draft's "pure Archimedean lemma"); (γ) the Λ weight boundary. Until α–β close, the balanced-stratum error exponent is ≥ the main-term exponent. Verdict: blocked (demoted block).

The round updates the Uniformity Gate to **U0′–U3** and generates the next batch (P194–P196, executed in round #47, awaiting human confirmation per the circuit-breaker discipline).

Nothing here improves any classical upper-bound constant, and nothing constitutes a proof or disproof of the twin prime conjecture.

---

## 1. Setup and protocol

Ruler unchanged (progress = change the set of provable propositions). Four mandatory steps per proposition; the adversarial audit is adjudicated by an independent referee subagent in a fresh context, which fetched primary sources itself and re-computed the ledgers; referee corrections are adopted in full (§ correction log of the round report). Carried forward from round #45 (confirmed): P188 falsified; P189 blocked; P190 blocked (block list replaced by this round's special ruling); the gate U0–U3.

## 2. P191 — the No-Go theorem and the U0′ axiom

**Category.** A *sieve-transmission functor* T maps residue-class data functionals on the survivor set to sieve weights, subject to: (i) linearity; (ii) place-locality, T = ∏_{p∈P} T_p with T_p a linear functional on functions on Z/pZ; (iii) preservation of the place-wise trace pairing.

**Theorem P191 (No-Go).** For every T in this category, the additive-shift transmission channel is identically zero.

*Proof.* Place-locality restricts T's information content to finite-quotient data, on which the shift acts as a permutation of Z/pZ (Pontryagin duality: discrete torsion dual; no continuous translation parameter). J1/R1 (machine-checked) shows all such data vectors are identical on the Ω-even and Ω-odd halves: T's output cannot separate them. Local class field theory (H¹(G_{Q_p}, Q_p) = 0 **with discrete coefficients**) closes the deformation loophole. ∎

**Corollary (U0′).** Any shift-relevant bridge whose transmission map lacks an Archimedean factor has Δ = 0.

**Scope and referee-mandated annotations.** (i) The category is a formalisation choice; the theorem is an assembly of standard facts and in-project theorems, not new analytic number theory. (ii) Its marginal content is the categorical compression of W10, J1/R1, and the round-#45 AS/Kummer dichotomy; it must not be cited downstream as an independent constraint. (iii) U0′ is a pre-check filter: it excludes the entire class of purely non-Archimedean shift-transport bridges (including adelic-deformation variants that claim mere transport rather than a mirror isomorphism), but has no force against bridges whose Archimedean component degenerates.

## 3. P192 — the period bridge at shift two

**The Λ half (blocked; block point corrected by the referee).** Λ = coefficients of −ζ′/ζ, so the weight is in the automorphic premise class; the Kuznetsov/Poincaré channel carries the shift through the Archimedean phase 4π√(nh)/c (U0′ satisfied). Writing Λ = μ ∗ log turns the correlation into a (d, e)-double divisor sum with μ(d)μ(e) weights: each fixed (d, e) layer is transported with power saving by the Motohashi mechanism (Ann. Sci. ÉNS (4) 27 (1994), 529–572 — the binary additive divisor problem), but the **outer μ-weighted spectral average has no theorem** — that layer is exactly the sieve-parity blind zone (J1/R1). Via the explicit formula the correlation unfolds into four-fold correlations of ζ-zeroes; closing the main term requires **zero-pair-correlation (GUE-grade) cancellation** — the density hypothesis controls N(σ,T) and neither implies nor corresponds to this. Verdict: **blocked** (zero-correlation-grade input; our draft's "density-hypothesis level" was rejected as a mis-location). Hard framing fact (elementary, checked): an asymptotic Σ Λ(n)Λ(n+2) = 2C₂·x + o(x) implies infinitely many twin primes, so every channel faces twin-grade hardness.

**The μ half (falsified as a main-term channel).** Two independent mechanisms, both recorded: (i) 1/ζ is not the L-function of any GL(n)/Q automorphic form (automorphic local factors are inverse polynomials; 1−p^{−s} is a polynomial — folk lemma, cited with that attribution); (ii) period formulas contain **no fixed additive shift**: Hecke-theoretic objects do not see the translation, so the transmission map is empty at the domain definition. This is a U0 failure (the channel's domain is empty), stronger than an exponent failure. Boundary note: the falsification kills only the automorphic-period channel for μ×μ; the problem itself is Chowla-grade (best published: Tao's log-weighted o(log x); Lichtman-grade unweighted bounds are preprints, not adopted here).

**Boundary criterion (with published anchors).** Divisor-type convolution weights pass unconditionally: Motohashi (binary); Topacogullari Q. J. Math. 67 (2016), 331–363 (**ternary** Σ d₃(n)d(n+h), power saving, uniform in the shift); Acta Arith. 181 (2017); IMRN 2018 (d_k×d, k ≥ 4). Primitive weights do not pass (Λ: zero-correlation-grade; μ: outside the premise class).

## 4. P193 — spectral reciprocity at the balanced barrier

**Mechanism and corrected literature.** Transfer the dual side of the balanced ternary shifted convolution from GL(3) to GL(2) spectral averages. Our draft's supporting chain (Blomer–Khan GL(3)×GL(2) subconvexity; Zacharias as GL(3)×GL(2) reciprocity; Nelson) does not survive blind fetches and is withdrawn. The fetched chain supporting the mechanism: **Huang–Xu**, Alg. Number Th. 17 (2023), 1715–1752 (unconditional hybrid subconvexity for twists of GL(3)×GL(2), prime-modulus multiplicative characters); **Kumar–Mallesham–Singh**, arXiv:2006.07819 (GL(3)-spectral aspect, degenerate window only); **Han**, arXiv:2612.09870 (preprint: GL(2)-spectral aspect, L(1/2, π⊗f) ≪_{π,ε} k^{9/7+ε}, via δ-method variants and two-dimensional oscillatory integrations). None of these carries Ramanujan/GRC-grade inputs on its critical path (verified to abstract-and-mechanism precision).

**Ledger (post-referee).** With unconditional inputs, the balanced-stratum error exponent is ≥ the main-term exponent. But the obstruction is restructured into three theorem-shaped gaps: **(α)** sieve-compatible balanced ternary shifted-convolution spectral theory (well-factorable weights, composite moduli, u/u+g pairing — Topacogullari's published ternary asymptotic is a pure convolution statement and does not cover the sieve stratum); **(β)** GL(3)-parameter-uniform GL(2)-spectral-aspect subconvexity (the fixed-π constant is insufficient for the Type III spectral average; larger than a pure Archimedean-derivative lemma; strongest anchor is a preprint); **(γ)** the Λ weight boundary. **Special ruling: the demotion holds conditionally** — GRC exits the critical path (mechanism supported by the fetched chain), overturning round #45's "the Ramanujan gap is the sole main bottleneck"; the price is one conjecture-grade gap replaced by three theorem-shaped gaps. Verdict: **blocked (demoted block)**, recorded as old → new in the change history.

## 5. The updated gate (U0′–U3) and the weight-boundary criterion

| Bridge | U0 | U0′ | U1 | U2 | U3 | Verdict |
|---|---|---|---|---|---|---|
| P188 prismatic (#45) | ✗ | ✗ (P191 No-Go) | — | — | ✗ | falsified |
| P189 nilsequence (#45) | ✓ | ✓ | ✗ (orthogonality constants) | △ (LSS fixed the loss end) | ✗ | blocked |
| P190 GL(3) delta (#45) | ✓ | ✓ | ✗ (block list replaced: α/β/γ) | ✓ | ✗ | blocked (demoted block) |
| **P191 No-Go** | — | produces U0′ (pre-check filter) | — | — | — | **proved (in-category)** |
| **P192 period bridge** | ✓ (Λ) / ✗ (μ) | ✓ (Bessel phase) | ✗ (zero-correlation grade) | ✓ | ✗ | **Λ blocked; μ falsified** |
| **P193 reciprocity bridge** | ✓ | ✓ | ✗ (α + β + γ) | ✓ | ✗ | **blocked (demoted block)** |

**Weight-boundary criterion (with published anchors):** divisor-type convolution weights pass unconditionally (Motohashi ÉNS 1994; Topacogullari QJM 2016, IMRN 2018); primitive weights do not (Λ: zero-correlation-grade ledger; μ: outside the automorphic premise class). This criterion generates the next batch (P194–P196, round #47).

## 6. Scope statement

No new sieve; no classical upper-bound constant improved; no numerical computation in this round; no claim toward proving or disproving the twin prime conjecture. P191's status is a theorem within a stated category, carrying the referee-mandated annotations. Three literature mismatches in our own draft were caught by the independent referee and replaced; the referee's own errata (two mis-remembered arXiv IDs, discarded on fetch) are recorded in the round report — the double-sided lesson: *fetch, never recall*.

## References

(all blind-verified by the referee; full fetch table in docs/ROUND46-archimedean-bridges.md §6–7)

1. H. Iwaniec, E. Kowalski, *Spectral Methods of Automorphic Forms* (Kuznetsov formula).
2. Y. Motohashi, *The binary additive divisor problem*, Ann. Sci. ÉNS (4) 27 (1994), 529–572.
3. B. Topacogullari, *The shifted convolution of divisor functions*, Q. J. Math. 67 (2016), 331–363 (arXiv:1506.02608); *On a certain additive divisor problem*, Acta Arith. 181 (2017), 143–172 (arXiv:1512.05770); *The shifted convolution of generalized divisor functions*, IMRN 2018, 7681–7724 (arXiv:1605.02364).
4. J.-L. Waldspurger, Compositio Math. 54 (1985), 173–242 (central L-values and toric periods; MR783012; not on arXiv).
5. A. Ichino, T. Ikeda, *On the periods of automorphic forms on special orthogonal groups and the Gross–Prasad conjecture*, Geom. Funct. Anal. 19 (2010), 1378–1425.
6. P. Michel, A. Venkatesh, *The subconvexity problem for GL₂*, Publ. Math. IHÉS 111 (2010), 171–280.
7. B. Huang, Z. Xu, *Hybrid subconvexity for twists of GL(3)×GL(2) L-functions*, Alg. Number Th. 17 (2023), 1715–1752 (arXiv:2103.11361).
8. R. Kumar, N. Mallesham, A. Singh, *GL(3)×GL(2) L-functions in the GL(3) spectral aspect*, arXiv:2006.07819 (preprint).
9. H. Han, *GL(3)×GL(2) L-functions in the GL(2) spectral aspect*, arXiv:2612.09870 (preprint, 2026).
10. V. Blomer, R. Khan, *Twisted moments of L-functions and spectral reciprocity*, Duke Math. J. 168 (2019), 1109–1177 (arXiv:1706.01245) — GL(2) objects; recorded as the correction of our draft's mismatch.
11. R. Zacharias, *Periods and reciprocity I/II*, arXiv:1809.10593 / arXiv:1912.01512 (triple-product GL(2)³) — same correction record.
12. S. Drappeau, *Sums of Kloosterman sums in arithmetic progressions, and the error term in the dispersion method*, Proc. London Math. Soc. 114 (2017), 684–732 (arXiv:1504.05549).
13. T. Leng, A. Sah, M. Sawhney, *Quasipolynomial bounds on the inverse theorem for the Gowers U^{s+1}[N]-norm*, arXiv:2402.17994 (preprint).
14. H. H. Kim, appendix by H. Kim, P. Sarnak, J. Amer. Math. Soc. 16 (2003), 139–183 (appendix 2: pp. 175–183; the 7/64 bound; not on arXiv).
15. T. Tao, *The logarithmically averaged Chowla and Elliott conjectures for two-point correlations*, Forum of Math., Pi 4 (2016) e8 (arXiv:1509.05422).
