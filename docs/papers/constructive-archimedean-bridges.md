# Constructive Archimedean bridges: the theta-transmission law, an uncertainty-principle falsification of the width–Sobolev trade, and the short-interval localization barrier

**Twinsieve Working Group** (software project: <https://github.com/MaoChen1980/twinsieve>)

*Unreviewed preprint (round #47 of the twinsieve ledger; companion Chinese round report: docs/ROUND47-constructive-bridges.md). No DOI, no peer review. An independent adversarial referee agent (fresh context) blind-verified all anchors through arXiv/msp.org/Numdam fetches, independently re-derived every scaling argument, and adjudicated all verdicts; its raw opinions are quoted verbatim in the round report.*
> **Positioning note (added after author review, 2026-12-24):** This document is a *systematization and engineering audit* — a faithful organisation of classical analytic number-theoretic principles and of this project's own prior results, with adversarial verification of external anchors. It is intended as an AI-assisted research-workflow and pitfall-avoidance reference; the authors do **not** claim it as original pure-number-theory research. The genuinely new mathematical content of this program is concentrated in the companion paper *A perturbation calculus for the singular series of admissible tuples* (docs/papers/singular-series-calculus.md), which contains the perturbation ratio formula, the dilation law, and the non-monotonicity theorem for admissible superset extension.

---

## Abstract

Round #47 switches from defensive auditing to **constructive bridge-building**: using the structural laws distilled in rounds #45–#46 (the U0′ Archimedean-necessity axiom; the weight-boundary criterion — period/spectral channels transport divisor-type convolution weights, not primitive weights; and the project's M2c wide-cluster base), three bridges are built and audited. Two positive laws and one open lemma with a precise shape emerge:

1. **P194 — the theta-transmission law (proved, as an explicit assembly of the standard framework), and a falsification with a locked scope.** In any standard Selberg-type upper-bound assembly (majorant family Λ♯ with Λ ≤ Λ♯, Λ²Λ⁻-type limits, the fundamental lemma), the twin-prime upper-bound constant depends on exactly two degrees of freedom: the sieve-cone shape (quantified by β₂(κ); in-project primary values 4.26645028… / 4.516…; the J4 law gives the parity floor constant ≥ 2 at θ ≤ 1) and the distribution level θ. Spectral inputs (Kuznetsov-grade evaluation of the divisor-type shifted-convolution error terms) act **only through θ**: they certify which distribution levels are usable and never change the cone. Hence a spectral constant improvement *independent of θ* does not exist within the framework — falsified, with the scope locked to standard Selberg-type assemblies. The historical record supports the law: every constant improvement classifies as cone-shape improvement (Brun → Selberg Λ²) or level raising (Bombieri–Davenport → BFI 4/7 → Maynard 7/12 → Lichtman 10/17; "π₂(x) ≲ 3.29956Π(x)" verified verbatim, Alg. Number Th. 19:1 (2025)). Fetched unconditional exponents for the divisor-type shifted convolutions that feed θ: Topacogullari's truncated **8/9** (uniform for h ≪ x^{2/3}) and smoothed **≈ 7/8** (via Kim–Sarnak 7/64); Drappeau's x^{1−δ/k} (his Titchmarsh power series is GRH-conditional and is *not* adopted as unconditional). Bettin–Chandee (Adv. Math. 328 (2018), 1234–1262) is reclassified on the referee's instruction as a **tool paper** (trilinear Kloosterman fraction bounds; saving N^{1/20} vs. DFI's N^{1/48}) with no divisor-convolution applications in the paper.

2. **P195 — the width–Sobolev trade is real but backwards (naive sub-proposition falsified); the correct open lemma L195\* is pinned down.** The natural constructive hope — that widening an admissible tuple (M2c: tight-prime compression 199 → 61 at k = 200, core-factor gains ≥ 95%) suppresses the dual-side Sobolev penalty of the spectral channel — fails by an uncertainty-principle scaling argument, independently re-derived line-by-line by the referee and **robust to normalization**: w_D(x) = w(x/D) gives Ŵ_D(ξ) = D·Ŵ(Dξ), hence ‖Ŵ_D′‖² = D³‖Ŵ′‖² (L² book: ‖Ŵ_D′‖ = D^{3/2}‖Ŵ′‖) and, in the sup book, ‖Ŵ_D′‖_∞ = D²‖Ŵ′‖_∞ — widening *raises* dual derivative norms in both natural normalizations. What remains open is a precisely shaped lemma **L195\***: in the Kuznetsov sum the *number* of dual terms shrinks as the support narrows; the equilibrium between the D^{3/2} (resp. D²) derivative growth and the term-count reduction — with the term-count factor written as an explicit unknown, and both books ledgered per the referee's precision requirements — has no published answer (independent searches returned nothing; delta-method literature optimizes test-function width per application, never as a general scaling theorem).

3. **P196 — the real-place localization bridge: blocked at the Λ boundary (as P192); the divisor-type version is an open construction candidate.** Matomäki–Radziwiłł localization (Ann. of Math. 183 (2016), 1015–1056; arbitrary 2 ≤ h ≤ X, first-moment approximation δ + C′ log log h / log h) is the correct Archimedean compensation for the missing p-adic additive layer (U0′-aligned), and the referee confirms the conceptual alignment. Two explicit gaps block the target theorem: (i) the primitive-weight boundary (Λ fails as in P192); (ii) a **second-moment/variance layer** — the first-moment approximation must be upgraded to main-term-level pinning of the two-point correlation Σ d(n)d(n+g) over almost-all intervals x. A hard anti-misuse clause is ledgered: the nearest literature (Matomäki–Radziwiłł–Tao, Proc. London Math. Soc. 118 (2019), 284–350) averages over **almost all shifts h**, which is orthogonal to the needed "fixed g, almost all x" — it must not be cited as coverage. Three arXiv searches found no unconditional short-interval result for the two-point divisor correlation: the divisor-type version is registered as an **open construction candidate**, not as covered. The alternative route — ×2×3 affine rigidity (Einsiedler–Katok–Lindenstrauss, Ann. of Math. 164 (2006)) — is evaluated and **not selected**: the positive-entropy classification applies to diagonal *linear* actions; no published theorem covers affine/translation perturbations (ledgered exactly so; the word "impossible" is forbidden).

The round adds three structural laws to the project's toolbox — the **theta-transmission law**, the **dual-derivative inverse law** (D^{3/2} in L², D² in sup), and the **weight-boundary criterion** (re-confirmed on all three bridges) — and generates the next batch P197–P199 (awaiting human confirmation).

Nothing here improves any classical upper-bound constant (Lichtman's 3.29956 is a fetched, pre-existing record, registered as such), performs any numerical computation (the only computation in the paper is a symbolic scaling derivation, independently re-derived by the referee), or constitutes a proof or disproof of the twin prime conjecture.

---

## 1. Setup

Ruler unchanged. Four mandatory steps per proposition; verdicts adjudicated by an independent referee subagent in a fresh context (fetches through arXiv/msp.org; independent re-derivation of all scalings; referee corrections adopted in full). Carried forward: U0′ (P191), the weight-boundary criterion (P192/P193, with published anchors), the M2c base (width gain, tight-prime compression).

## 2. P194 — the theta-transmission law

**Construction.** π₂(x) ≤ Σ Λ♯(n)Λ♯(n+2), where Λ♯ ranges over standard Selberg-type majorants (Λ ≤ Λ♯). Expansion gives x·𝔍(λ) plus off-diagonal divisor-type shifted-convolution error terms, which the Kuznetsov channel evaluates with power saving.

**Law (theta-transmission).** The upper-bound constant depends on exactly two degrees of freedom — the cone shape (β₂(κ)) and the level θ — and the spectral channel's contribution enters **only through θ**. Fetched anchors: Lichtman's Theorem 1.1 (D = x^{10/17−ε}) and Theorem 1.2 (π₂(x) ≲ 3.29956Π(x)) verbatim; ANT 19:1 (2025) publication confirmed via the msp.org record (the arXiv page carries no journal-ref). Referee's historical audit: no counterexample of a spectral input improving the constant without θ.

**Falsification (scoped).** Within standard Selberg-type assemblies, a θ-independent spectral constant-improvement channel does not exist. Scope lock: non-Selberg-type weight systems whose constants depend directly on spectral data are outside the falsification's reach.

## 3. P195 — the width–Sobolev trade

**Naive sub-proposition (falsified).** w_D(x) = w(x/D) ⟹ Ŵ_D(ξ) = D·Ŵ(Dξ) ⟹ ‖Ŵ_D′‖² = D³‖Ŵ′‖² (L²) and ‖Ŵ_D′‖_∞ = D²‖Ŵ′‖_∞ (sup): widening raises dual derivative norms in both books. The referee independently re-derived the scaling and added the L¹-normalization robustness check (D^{1/2}; direction unchanged).

**Open lemma L195\* (precise shape).** In the Kuznetsov sum, the dual-term count shrinks as the support narrows. The equilibrium — D^{3/2} (L²) / D² (sup) derivative growth × the (explicit-unknown) term-count reduction, Bessel-kernel-specific — has no published answer; independent searches by the referee found none. The delta-method literature optimizes test-function width per application and never states a general scaling theorem of this shape.

## 4. P196 — the localization bridge

**Alignment.** Short intervals [x, x+H] are the Archimedean implementation of additive localization (U0′-aligned); Matomäki–Radziwiłł (Ann. 183 (2016), Theorem 1, arbitrary 2 ≤ h ≤ X) supplies the first-moment approximation.

**Gaps (explicit, per the referee).** (i) Primitive-weight boundary: Λ fails at the P192 boundary. (ii) Second-moment layer: upgrading the first-moment approximation to main-term-level pinning of Σ d(n)d(n+g) over almost-all x requires a variance-layer estimate — no published theorem (three searches; zero hits). **Anti-misuse clause:** MRT (Proc. LMS 118 (2019), 284–350) averages over almost-all *shifts* — orthogonal; never cite as coverage. Divisor-type version: **open construction candidate**. The ×2×3 affine-rigidity route is not selected (EKL's positive-entropy classification covers diagonal linear actions; no published affine version — ledgered without the word "impossible").

## 5. The updated gate and the three new laws

| Bridge | U0 | U0′ | U1 | U2 | U3 | Verdict |
|---|---|---|---|---|---|---|
| P194 smooth-divisor upper-bound bridge | ✓ | ✓ | theta-transmission law | ✓ | ✗ (θ-raising capped by P193's α/β/γ) | **falsified (θ-independent constant channel) + theta-transmission law proved** |
| P195 width × reciprocity coupling | ✓ | ✓ | **L195\* open** (dual books) | — | — | **open (naive sub-proposition falsified)** |
| P196 localization bridge | ✓ (divisor) / ✗ (Λ) | ✓ (real-place) | ✗ (second-moment layer) | ✓ | ✗ | **blocked (Λ) + divisor version open-construction** |

**New laws:** (1) the theta-transmission law; (2) the dual-derivative inverse law (D^{3/2} L² / D² sup, normalization-robust); (3) the weight-boundary criterion, re-confirmed on all three bridges.

## 6. Scope statement

No new sieve; no classical constant improved; zero numerical computation (the scaling argument is symbolic and was independently re-derived); no claim toward proving or disproving the twin prime conjecture. P194's falsification is scoped to standard Selberg-type assemblies. UNVERIFIED items (Lichtman's well-factorable 66/107 preprint; a specific Radziwiłł–Soundararajan short-interval bound) remain flagged and must not be upgraded before fetching.

## References

(all blind-verified by Referee #2; full fetch table in docs/ROUND47-constructive-bridges.md §5)

1. H. Iwaniec, E. Kowalski, *Spectral Methods of Automorphic Forms*.
2. J. D. Lichtman, *A modification of the linear sieve, and the count of twin primes*, Alg. Number Th. 19:1 (2025), 1–?? (arXiv:2109.02851; journal record via msp.org).
3. B. Topacogullari, *The shifted convolution of divisor functions*, Q. J. Math. 67 (2016), 331–363 (arXiv:1506.02608; exponents 8/9 truncated, ≈7/8 smoothed).
4. S. Drappeau, *Sums of Kloosterman sums in arithmetic progressions…*, Proc. London Math. Soc. 114 (2017), 684–732 (arXiv:1504.05549; Titchmarsh series GRH-conditional).
5. O. Bettin, S. Chandee, *Trilinear forms with Kloosterman fractions*, Adv. Math. 328 (2018), 1234–1262 (arXiv:1502.00769; tool paper).
6. K. Matomäki, M. Radziwiłł, *Multiplicative functions in short intervals*, Ann. of Math. 183 (2016), 1015–1056 (arXiv:1501.04585).
7. K. Matomäki, M. Radziwiłł, T. Tao, *Correlations of the von Mangoldt and higher divisor functions I*, Proc. London Math. Soc. 118 (2019), 284–350 (arXiv:1707.01315; shift-averaged — anti-misuse clause).
8. M. Einsiedler, A. Katok, E. Lindenstrauss, *Invariant measures and the set of exceptions to Littlewood's conjecture*, Ann. of Math. 164 (2006), 513–560 (arXiv:math/0612721).
9. T. Tao, log-weighted two-point Chowla, Forum of Math., Pi 4 (2016) e8 (arXiv:1509.05422).
