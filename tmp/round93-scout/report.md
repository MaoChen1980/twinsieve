# Round 93 — Scouting report: window-scale dispersion in the published spectral toolbox

Question: does the published spectral toolbox contain ANY window-scale dispersion input
usable for fixed-g pointwise window asymptotics of
S_g(x,H) := Σ_{x<n≤x+H} d(n)d(n+g)
at H ≥ X^{1/2+δ} (the P228-restoration target, blocked by the round-92 differencing
barrier P239 for any method consuming only the global asymptotic)?

Method note: every candidate below was checked against a fetched statement (live fetch
2026-12-26, or round-89/92 local archive re-parsed today). Verbatim quotes and
provenance in sources/*.md; raw fetches in ../raw/ (this directory's sibling raw/ holds
all live-fetched files). The live-fetch gate is satisfied for every row of the table.

## 1. Inventory table

| # | Candidate (fetched statement) | What it actually gives | Class | Anchor | Feasibility impact |
|---|---|---|---|---|---|
| 1 | DI82a, binary ADP global asymptotic (J. LMS 1982; via Drappeau Thm B) | T₂(x) = xP₂(logx) + O_ε(x^{2/3+ε}); sum n ≤ x, no window parameter | GLOBAL-ONLY | sources/di82a-di82b-via-drappeau.md §1 | Per P239 gives pointwise window error ≤ 2E(3X) = X^{2/3+ε} only — off by X^{1/6+ε−δ} from main scale at H = X^{1/2+δ}. Dead end for pointwise. |
| 2 | DI82b spectral large sieve, basic + q-switched ([DI82b Thm 5,6]; Drappeau Lem 4.8/4.9) | Σ_{f∈B(q,χ)} Y^{2\|t_f\|}\|Σ_{N<n≤2N} a_n n^{1/2}ρ_{fa}(n)\|² ≪ (Qq₀⁻¹+N+NY^{1/2})·‖a‖², q-averaged | L²-ONLY | sources/di82a-di82b-via-drappeau.md §2 | The engine of the dispersion method; output is a spectral second moment. RHS ∝ ‖a‖²: window input (‖a‖²=H) pays no excess — but nothing is pointwise in x. Confirms round-92: fixed-g L² has zero density content. |
| 3 | **DI82b Theorem 7 — interval-input large sieve** (Drappeau Lem 4.10: "(a_n) is the characteristic sequence of an interval") | q-averaged spectral L² with Y-limit enhanced: ≪ (Qq₀⁻¹+N+(NY)^{1/2})·N for interval input (Y up to Q²/N); Q/N-parts carry the full block size N, NOT the window length H | L²-ONLY (interval-input special case) | sources/di82a-di82b-via-drappeau.md §3 | **The only published spectral statement with window-shape input.** Shows the spectral L² cost of a length-H window at position x has no excess (and the bound is uniform in the interval). This is the fetchable anchor closest to "window-scale dispersion input" — but it is still an L²-over-spectrum statement, not a pointwise one. |
| 4 | DI82b Thm 12 w/ congruence conditions (Drappeau Thm 2.1) | quintilinear Kloosterman form ≪ (qCDNRS)^ε q^{3/2} K(C,D,N,R,S)·‖b‖₂ | L²-ONLY | sources/di82a-di82b-via-drappeau.md §4 | Cauchy–Schwarz over smooth variables; no window-position parameter. |
| 5 | Drappeau Thm 5.1 (dispersion method output) | Σ_{Q<q≤2Q} Σ α_m β_n 𝔲_R(mnā₁a₂;q) ≪ x(logx)^{O(1)}R⁻¹, q-averaged | L²-ONLY | sources/di82a-di82b-via-drappeau.md §5 | Averaged over moduli; the dispersion machinery by construction consumes averaging — no sup_x form exists. |
| 6 | **Kuznetsov trace formula, weighted** (Motohashi 1994 Thm 3/4, Ann. ENS; full PDF fetched) | Exact spectral identity for Σ d(n)d(n+f)W(n) with W ANY C^∞_c weight: main term + continuous (|ζ(1/2+ir)|⁴) + discrete (α_j t̄_j(f) H_j²) + holomorphic terms | Identity WINDOW-AGNOSTIC; error bounds GLOBAL-ONLY | sources/motohashi-1994-ann-ens.md | The identity needs no new proof at window scale (Motohashi: compactness of support "by no means restrictive"). The MISSING piece is only the ERROR ESTIMATE of the three spectral terms at window scale — this is the named lemma ML-B below. |
| 7 | Motohashi 1994 Thm 1 / Cor 1–2; Meurman (via BF 1612.01143 quotes) | D(N;f) = ∫m(x;f)dx + O((N(N+f))^{1/3+ε} + f^{1/8+α/2}(N(N+f))^{1/4+ε} + f^{1/2+α}), uniform in f ≤ N^{2/(1+2α)} | GLOBAL-ONLY (uniformity in shift f) | sources/motohashi-1994-ann-ens.md; sources/binary-adp-papers-global.md §1 | Fixed f: error X^{2/3+ε}-class. Shift-uniformity is not window uniformity. |
| 8 | Balkanova–Frolenkov arXiv:1612.01143 | Motohashi's and Meurman's methods "yield the same upper bound"; zero occurrences of "short interval"; author's other 18 arXiv papers: none windowed | GLOBAL-ONLY | sources/binary-adp-papers-global.md §1 | No windowed version anywhere in the BF line. |
| 9 | Topacogullari 1605.02364 (k≥4), 1506.02608 (d₃·d), 1512.05770 (variant), 1807.09569 (Titchmarsh-type) | Thm 1.1/1.2: xP(logx) + power-saving error, uniform in shift h ≪ x^{15/19}; weights w(n/x) are GLOBAL smooth windows of scale x | GLOBAL-ONLY (uniform-in-shift) | sources/binary-adp-papers-global.md §2 | Best modern spectral-binary machinery; its spectral input is precisely the DI large sieve (Thm 4.3, L²). No window-position parameter in any of his 5 papers. |
| 10 | Walsh arXiv:2610.40439v2 Thm 1.1 | Σ Φ(n/x)d_k d_l(n+h) = main + O(x(logx)^{k+l−2−η}), constant O_{k,l,h,**Φ**} — fixed weight, not uniform over windows | GLOBAL-ONLY | sources/binary-adp-papers-global.md §3 | Strongest unconditional global smooth-window theorem; constant non-uniformity kills any window-scale reading (round 89). |
| 11 | MRT I (1707.01315) / II (1712.08840) | I: global shift ranges; II: "short ranges" = short SHIFTS h, window [X,2X] global; almost-all/L¹, circle method | GLOBAL-ONLY in window variable | sources/binary-adp-papers-global.md §4 | Naming trap: "short ranges" is about h. No pointwise-x content. |
| 12 | PSW arXiv:2503.02962 (almost-all short intervals) | L¹-box over (x,h): Σ_x Σ_h \|window sum − main\| = o(XH₁H₂log^{k+l−2}); circle method; **zero** "Kuznetsov"/"spectral" occurrences (verified) | L¹-BOX (almost-all x AND h) | sources/binary-adp-papers-global.md §5 | P240 (round 92): box-L¹ cannot slice to fixed g — even expected-size box error fails the slicing criterion. Not usable for P228. |
| 13 | **Ivić–Zhai arXiv:1209.0872 (unary)** | Pointwise: Δ(x+U)−Δ(x) ≪_ε x^{1/4+ε}U^{1/4} (U ≤ x^{3/5}) — POINTWISE in x, windows to U ≈ x^{1/3}; plus Jutila mean-square and Ω-scale V ≫ U^{1/2}(log) | **WINDOW-SCALE (unary precedent)** | sources/ivic-zhai-1209.0872.md | Existence proof that pointwise window asymptotics at H ≈ X^{1/2} are provable in the unary world; its Ω-values (X^{1/4+δ/2}·log^{O(1)} at H = X^{1/2+δ}) are sub-main-term ⇒ **no Ω-barrier blocks the binary target**. Unary tool = truncated Voronoï; the binary problem has no Voronoi analogue — its expansion IS the spectral one ⇒ the binary route must pass through ML-B. |
| 14 | Qi–Qiao arXiv:2608.29558 "Luo's spectral large sieve on short intervals" (2026) | Twisted spectral large sieve restricted to SPECTRAL window T < t_j ≤ T+M, √T < M ≤ T ("Eisenstein–Kloosterman cancellation effective") | L²-ONLY — "short intervals" are in t_j, not in n | sources/kuznetsov-spectral-large-sieve-modern.md §2 | Closest published TITLE-level match for "spectral large sieve + short intervals"; wrong kind of interval. Shows the spectral-large-sieve frontier is active, but nothing pointwise-in-x exists. |
| 15 | BFKM-line bilinear Kloosterman bounds (1601.05123, 1608.06160, 1612.05905, 1801.05880) | Cancellation between Kloosterman sums with arguments in short intervals — algebraic-geometry bounds | Object-level; NOT spectral; NOT pointwise-ADP | sources/failed-leads.md §6 | Adjacent toolbox; no Kuznetsov content; no fixed-g windowed-correlation application published. |
| 16 | Linnik dispersion method; Sarnak's Linnik–Selberg | Second moments over shifts; Kloosterman-sum variance (mean-square) | L²-ONLY | sources/kuznetsov-spectral-large-sieve-modern.md §5 | Dispersion = averaging over the shift; the exact operation P240 shows cannot slice to fixed g. |
| 17 | Estermann zeta literature | Cotangent sums / Nyman–Beurling (9 arXiv hits); no window-scale Ω machinery | (none found) | sources/failed-leads.md §5 | No known Ω at window scale for the binary problem from pole structure. |

Class definitions: GLOBAL-ONLY = error is a function of the global endpoint/shift, no
window-position parameter (unusable per P239); L²-ONLY = second moment over spectrum
and/or over x and/or shifts (zero fixed-g density content per round 92); WINDOW-SCALE =
sup_x or per-window statement (usable). Note: rows 1–12, 14–16 jointly cover every
published spectral input we could find; none is WINDOW-SCALE for the binary problem.

## 2. Verdict: CONDITIONAL

**No published tool provides window-scale dispersion for the binary problem.** There is
no paper with a pointwise-in-x short-interval binary ADP statement (arXiv abs
"additive divisor"+"short interval" → 1 irrelevant hit; all 5 Topacogullari papers, all
binary-ADP papers, all Titchmarsh papers, all spectral-large-sieve papers checked).

But the verdict is CONDITIONAL, not NO, because three fetchable facts make a Prover
route well-defined:

1. **The identities are already window-agnostic.** Motohashi's Thm 3/4 (Kuznetsov-type)
   hold for arbitrary compactly supported weights; choosing W_{x,H} gives an exact
   spectral decomposition of each individual window. No new identity is needed.
2. **The spectral L² cost of window input is already controlled at window scale.**
   DI82b Thm 7 (Drappeau Lem 4.10) — the interval-input large sieve — shows a length-H
   window costs no more, spectrally, than the tools allow (Y can be taken to Q²/N).
   The large-sieve half of any windowed spectral proof is available today.
3. **No Ω-barrier.** The unary sibling has pointwise window asymptotics proven
   (Ivić–Zhai Thm 1) and its known Ω-scale is sub-main-term at H ≥ X^{1/2+δ}; the
   binary window-scale Ω is unknown. P239 does not obstruct these lemmas: P239 blocks
   only inference from GLOBAL size bounds, and ML-B below is a genuinely pointwise
   analytic input (a different object, like Ivić–Zhai's Thm 1 is for the unary problem).

What is missing is one precise analytic statement (ML-B, or equivalently its
pre-spectral form ML-C). The gap is real, not cosmetic: the published large sieve
destroys the t_j-phase that a pointwise statement must keep. A window located at x
enters the spectral terms through Bessel transforms Θ(κ_j; W_{x,H}) whose phase
oscillates with the window position; the DI large sieve bounds Σ_j |Σ_n a_n ρ_j(n)|²
and is blind to phases, so plugging it in pointwise costs the full spectral density —
this is exactly where every published proof stops (they sum over x or over h, i.e.,
exactly the operations P239/P240 disallow for the fixed-g pointwise target).

## 3. The named missing lemma(s)

**ML-A (target form — P228-restoration).** For every fixed g ≥ 1 and δ ∈ (0, 1/2)
there exist γ = γ(δ) > 0 and C such that for all X ≥ 2, all x ∈ [X, 2X], all
H ∈ [X^{1/2+δ}, X]:

  Σ_{x<n≤x+H} d(n)d(n+g) = (σ_{−1}(g)/ζ(2))·H·(log X)²
                          + O_{g,δ}( C·H·(log X)²·X^{−γ} ),   pointwise in x.

(Any fixed γ > 0 suffices for P228; nothing better than γ > 0 is needed, and nothing
better should be expected given the unary Ω precedent.)

**ML-B (spectral form — the natural gate).** Fixed-g window-scale spectral dispersion
("windowed Motohashi error bound"). In the notation of Motohashi 1994, Thm 3
(sources/motohashi-1994-ann-ens.md): for W ∈ C^∞_c(0,1) with ‖W^{(k)}‖∞ ≪_k 1, put
W_{x,H}(u) = W((u−x)/H); let e_cont(x,H,g), e_disc(x,H,g), e_hol(x,H,g) be the
continuous, discrete and holomorphic spectral terms of the identity, e.g.

  e_cont = ∫₀^∞ (|ζ(1/2+ir)|⁴/|ζ(1+2ir)|²)·σ_{2ir}(g)g^{−ir}·Θ(r; W_{x,H}) dr,
  e_disc = g^{1/2}·Σ_{j≥1} α_j·t̄_j(g)·H_j²(1/2)·Θ(κ_j; W_{x,H}).

Then for fixed g, all H ∈ [X^{1/2+δ}, X], uniformly in the window position x ∈ [X, 2X]:

  sup_x { |e_cont| + |e_disc| + |e_hol| } ≪_{g,δ,ε} H·(log X)²·X^{−γ+ε}.

ML-B ⟹ ML-A directly (the identity is exact; only the error estimate is new). The new
analytic content is phase-sensitive: the Θ(κ_j; W_{x,H}) oscillate in κ_j with the
window position x, and the lemma asserts this oscillation produces cancellation
EFFECTIVE ON EACH INDIVIDUAL WINDOW — precisely the "window-scale dispersion" object
named by round 92. Note the L²-over-x version of ML-B is essentially known (that is
P237's content via the classical machinery); ML-B is its pointwise counterpart.

**ML-C (pre-spectral form — equivalent gate, the prompt's shape).** Fixed-g windowed
Kloosterman large sieve. For fixed g, H ∈ [X^{1/2+δ}, X], W as above, and any
coefficients with |a_m|, |b_n| ≪ d(·)^A at scale ≍ X, let the Voronoi-transformed
window weights 𝒲_{x,H}(m, c) denote the archimedean Bessel/Vandermonde factors
produced by Poisson/Kuznetsov from w_{x,H}(n) = W((n−x)/H) (explicit shapes as in
Topacogullari's §4 / Drappeau's §4). Then, uniformly in x ∈ [X, 2X]:

  sup_x | Σ_{c≥1} (1/c²) Σ_{m,n≈X} S(m, n+g; c)·a_m·b_n·𝒲_{x,H}(m,n,c) |
        ≪_ε X^{ε}·H·(log X)²·X^{−γ},

i.e. the DI spectral large sieve must hold with the L²-over-window-positions REPLACED
by sup over window positions, at window scale, with a power saving over the trivial
differencing transfer (P239 gives sup_x ≤ X^{2/3+ε}; ML-C asks for ≪ H(logX)²X^{−γ},
a saving of X^{1/6+δ−γ} at H = X^{1/2+δ}). For H = X (full dyadic window) ML-C must
degenerate to the known global statements (DI82a/Drappeau Thm 5.1) — a built-in
consistency check for any Prover attempt.

Sub-lemmas a Prover would have to establish inside ML-B (named for the record):
- **ML-B1** (phase-sensitive spectral sum): a pointwise bound for
  Σ_{|κ_j|≤K} α_j·t̄_j(g)·H_j²(1/2)·Θ(κ_j; W_{x,H}) with the Θ-phase retained —
  the "sup_x spectral large sieve". No published analogue exists (rows 2, 3, 14 are
  all L²); the nearest tool is the DI large sieve plus the observation that
  Θ(κ_j; W_{x,H}) is a Bessel transform of a scale-H test function, so the sum is
  spectral-localized at K ≍ (X/H)-frequencies — plausible but unproven.
- **ML-B2** (continuous spectrum at window scale): pointwise-in-x bounds for the
  |ζ(1/2+ir)|⁴-integral against Θ(r; W_{x,H}) — needs the zeta fourth-moment
  integrand bounded on the actual oscillation range of Θ(r; W_{x,H}); the window
  scale H ≥ X^{1/2+δ} is exactly what makes this range finite (frequency cutoff
  ≍ X/H ≤ X^{1/2−δ}).

## 4. Best usable tools found (for a future Prover round)

1. Motohashi 1994 Thm 3/4 (window-agnostic exact spectral identity; full PDF on disk) —
   the free starting point: no new identity work needed, all window dependence enters
   through W ∈ C^∞_c.
2. DI82b Thm 7 via Drappeau Lem 4.10 (interval-input spectral large sieve) — proves the
   spectral L² cost of window input is already acceptable at window scale; any Prover
   route starts here and must add the phase-sensitive pointwise layer (ML-B1).
3. Ivić–Zhai Thm 1 (unary pointwise precedent + sub-main-term Ω) — justifies feasibility
   (no Ω obstruction; pointwise window asymptotics at this scale exist in the unary
   world) and calibrates the achievable error (γ small; relative error o(1) is the goal).

## 5. Scope limits of this report

- DI82a/DI82b/Meurman/Motohashi-1994/Linnik are pre-arXiv; they are anchored via fetched
  secondary restatements (Drappeau, BF, Topacogullari) and via the numdam full text of
  Motohashi 1994 — quotes are verbatim from those fetched sources, OCR artifacts marked.
- No claim is made that ML-B is TRUE — only that it is unproven, unobstructed by known
  Ω-results, and the unique viable gate (the binary problem has no Voronoi-type
  alternative to the spectral expansion; row 13's unary shortcut does not transplant).
- The witnesses of round 92 (abstract functions) do not construct an adversarial ADP
  sequence; ML-B could fail with a genuinely new obstruction — that would be a new
  result, not a known barrier.
