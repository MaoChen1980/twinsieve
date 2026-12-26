# Window phase is phase-blind: exact obstructions for a phase-sensitive fixed-shift spectral large sieve

**Mao Chen**

*Independent researcher.*

December 2026

*Status: round 101 tool-attack program, direction 1. Prover-level results; all external anchors live-verified 2026-12-27 (arXiv API, small XML); full audit trail with 22/22 exact-arithmetic checks in `tmp/round101/tool01-phase-sensitive-sieve.md` and `tmp/round101/check_round101.py`. Referee pass pending.*

## Abstract

The fixed-shift short-interval binary additive divisor problem has been reduced (rounds 93–94; ledger P241–P243) to a single gate ML-B1′: a uniform \(\sup_x\) bound, with decay \(x^{1/2}(\log X)^2X^{-\gamma}\), for the discrete spectral sum carrying the window oscillation \(e^{-i\kappa_j\log x}\). The tool direction examined here proposed a *phase-sensitive* spectral large sieve retaining that oscillation, to be fed by the two genuine structural inputs named by the method-class obstruction P242-R/W: the two-point trace identity and Hecke multiplicativity. We prove that this direction, taken literally, is obstructed. **Theorem 1 (phase location).** The window phase table for \(\Theta(\kappa_j;W_{x,H})\) is invariant under every phase rotation \(t_j(n)\mapsto e^{i\varphi_j}t_j(n)\); it belongs to the phase-blind input class \(\mathbb I\) of P242-R, so any ML-B1′ proof consuming only \(\mathbb I\) reduces verbatim to the aligned magnitude sum \(M(x_0,H,g)\asymp g^{1/2}d(g)^{1/2}X^{3/2}H^{-1}(\log X)^{11}\), leaving the dead gap \(X^{1/2-2\delta+\gamma}(\log X)^9\) (\(X^{5/16}\log^9\) at \(\delta=1/8,\gamma=1/16\)). Hence retaining the window phase is necessary but not sufficient: the only phase-sensitive degrees of freedom live in the coefficient column \((\alpha_j\,t_j(g)\,H_j(1/2)^2)_j\). **Theorem 2 (identification and folding impossibility).** \(H_j(s)\) is the Hecke \(L\)-function of the Maass form and \(H_j(1/2)=0\) iff \(\varepsilon_j=-1\) (both anchored verbatim in Motohashi 1994); the discrete band therefore runs over even forms only, is real-valued, and is *not* a single Kuznetsov dual sum — no published construction identifies \(\sum_j\alpha_j\overline{t_j(g)}H_j(1/2)^2\Theta(\kappa_j)\) with \(\sum_j\alpha_j\overline{t_j(g)}\,h(\kappa_j)\), and the data laws supply only the \(L^4\) moment, no pointwise control of \(\kappa_j\mapsto H_j(1/2)^2\). The single-formula dualization route to ML-B1′ does not exist among known tools; the only known dual is the double-Kuznetsov (ML-C) shape. **Theorem 3 (subconvexity irrelevance).** For every \(\Delta\in(0,1/2)\), a hypothetical spectral subconvex bound \(|H_j(1/2)|\ll\kappa_j^{1/2-\Delta+\varepsilon}\) improves the baseline by at most \((\log X)^{20\Delta/(1-2\Delta)}\): even Lindelöf-class bounds change nothing at the level of \(X\)-powers. The dead gap is counting-limited, not size-limited. **Theorem 4 (multiplicative ceiling).** Within the fixed-shift gate, Hecke multiplicativity has exactly three entry points — coefficient rewriting (two-point family of size \(\le\tau(g)\)), weight rewriting ((2.3) is form-wise, no cross-\(j\) cancellation), dual side (twisted multiplicativity lives in the modulus, not the fixed shift) — and each yields total gain \(O_g(1)\): no \(X\)-power, against the required \(X^\gamma\). **Theorem 5 (modulation is an isometry).** For the modulation family \(h_\theta(\kappa)=h(\kappa)e^{-i\kappa\theta}\), \(|\mathfrak K_{h_\theta}(c)|\le\mathfrak K_{|h|}(c)\) for all \(\theta,c\): modulation transfers oscillation to the \(\theta\)-direction and creates no new absolute-value estimate. **Theorem 6 (gap transfer).** Within the reachable class, the required sign gain is \(\ge X^{\min\{1/2-2\delta+\gamma,\;1/6+\varepsilon-\delta+\gamma\}}\times(\log\text{-account})\); at \(\delta=1/8,\varepsilon=1/50,\gamma=1/16\) the spectral route costs \(X^{5/16}\log^9\) and the dual route (via the global-error transfer P239) costs exponent \(149/1200\) plus a \((\log X)^2\) factor, while known tools supply \(X^0\). The unique remaining open object is the *fixed-shift, window-scale sign fluctuation of the coefficient family* — a problem shape with no remaining averaging dimension and no published or unpublished incumbent. Consequences for the twin prime conjecture are structural: the gate blocks the pointwise fixed-shift asymptotic exactly on the short-window segment \(\delta\in(0,1/6+\varepsilon)\), and any future spectral attack on Möbius-type correlations must pass through the same coefficient-level phase problem.

## 1. Setup

Fix \(g\ge1\), \(\delta\in(0,1/2)\), \(X\ge2\), \(H\in[X^{1/2+\delta},X]\), \(x\in[X,2X]\), \(W\in C_c^\infty(0,1)\), and let \(K_0=X/H\in[1,X^{1/2-\delta}]\), \(K_1=C_0\log X\). Motohashi's exact identity [Mot94, Thm 3] gives
\[
\sum_n d(n)d(n+g)\,w_{x,H}(n)=\text{main}+e_{\mathrm{cont}}+e_{\mathrm{disc}}+e_{\mathrm{hol}},
\qquad
e_{\mathrm{disc}}=g^{1/2}\sum_{j\ge1}\alpha_j\,t_j(g)\,H_j(1/2)^2\,\Theta(\kappa_j;W_{x,H}),
\]
with data laws (2.1)–(2.11) of [Mot94] as transcribed in round 94: \(\sum_{\kappa_j\le K}\alpha_j\ll K^2+1\), \(|t_j(n)|\le d(n)^{1/2}\), \(\sum_{\kappa_j\le K}\alpha_j H_j(1/2)^4\ll K^2(\log K)^{20}\), and the in-band window transform (round 94, (4.1))
\[
\Theta(\kappa_j;W_{x,H})=Hx^{-1/2}e^{-i\kappa_j\log x}\,\mathfrak B_j(x)\,(1+O(\kappa_j^2\log/x)).
\]
*Convention note (carried from round 101; affects no prior bound, all of which use absolute values):* the true \(e_{\mathrm{disc}}\) is real (\(\Theta=\tfrac12\mathrm{Re}\{\cdot\}\)); the printed (4.1) is shorthand for a complex amplitude followed by taking the real part. ML-B1′ [R:4229] is the gate
\[
\Bigl|\sum_{K_1\le\kappa_j\le K_0}\alpha_j\,\overline{t_j(g)}\,H_j(1/2)^2\,\mathfrak B_j(x)\,e^{-i\kappa_j\log x}\Bigr|\ll_{g,W,\varepsilon}x^{1/2}(\log X)^2X^{-\gamma+\varepsilon}\quad(\sup_x),
\]
with a complexified (sufficient) and a real-part (necessary) reading; everything below holds for both.

## 2. Theorem 1 (phase location and the phase-blind reduction)

**Definition.** Let \(R_\varphi\) (\(\varphi\in\mathbb R^{\mathbb N}\)) act by \(t_j(n)\mapsto e^{i\varphi_j}t_j(n)\). The phase-blind input class \(\mathbb I\) is any set of statements invariant under all \(R_\varphi\). Named members, re-verified item by item in round 101: the data laws (2.1)–(2.11) except (2.3)/(2.9); the Motohashi spectral-term shape including the round-94 Lemma A phase table; the entire round-93 published-tool inventory (DI82b Thm 5/6/7, Drappeau Thm 2.1/5.1/Lem 4.9–4.10, Topacogullari Thm 4.3, Qi–Qiao 2608.29558). The Hecke relations (2.3)/(2.9) are *not* in \(\mathbb I\): their left side rotates under \(R_\varphi\) while the right side \(\zeta(2s-\nu)^{-1}H_j(s)H_j(s-\nu)\) does not.

**Theorem 1.** (i) Every named member is \(R_\varphi\)-invariant. (ii) Any ML-B1′ proof consuming only \(\mathbb I\) holds verbatim for the whole rotation family; choosing \(\varphi_j=\arg\Theta(\kappa_j;W_{x_0,H})-\arg t_j(g)\) aligns the discrete sum at any prescribed \(x_0\), so the proof must establish the aligned magnitude sum
\[
M(x_0,H,g):=g^{1/2}\sum_{\kappa_j\le K_0}\alpha_j|t_j(g)|\,H_j(1/2)^2\,|\Theta(\kappa_j;W_{x_0,H})|\;\ll\;H(\log X)^2X^{-\gamma+\varepsilon}
\]
uniformly in \(x_0\). (iii) Cauchy–Schwarz against (2.6)+(2.1)+(2.2)+(4.1) gives
\[
M\;\ll_{g,W}\;d(g)^{1/2}g^{1/2}\,X^{3/2}H^{-1}(\log X)^{11}\,\|\widehat{\mathfrak W}\|_\infty .
\]
(iv) At \(H=X^{1/2+\delta}\) the ratio to the target is \(X^{1/2-2\delta+\gamma}(\log X)^9\); no published input shortens this gap by any \(X\)-power (round-93 inventory, structural conclusion). \(\square\)

*Proof sketch.* (a) invariance is checked entrywise: \(t_j(n)^2\), moduli, \(|\cdot|^2\) large sieves, kernel-shape statements, and two-point pairings \(e^{i\varphi_j}e^{-i\varphi_j}=1\) are all fixed; (b) is the rotation argument; (c) is Cauchy–Schwarz with \(K_0^2HX^{-1/2}=X^{3/2}H^{-1}\) exact. Full details and the exact-arithmetic checks (C2/C2′, C14) are in the round-101 audit file. \(\square\)

This is a self-contained restatement of P242-R [R:4119]; it is the reduction against which every candidate tool below is measured.

## 3. Theorem 2 (the discrete coefficient is Hecke \(L\)-data; no single-formula dual route)

**(i) Identification (anchored).** \(H_j(s)=\sum_{n\ge1}t_j(n)n^{-s}\) is the Hecke \(L\)-function attached to \((\rho_j)\) [Mot94, L402–405, L511–513; OCR noise in formula zones flagged]. Consequently \(H_j(1/2)^2\) is per-form central \(L\)-value data; there is no published identity folding \(\sum_j\alpha_j\overline{t_j(g)}H_j(1/2)^2\Theta(\kappa_j)\) into a single Kuznetsov dual sum \(\sum_j\alpha_j\overline{t_j(g)}\,h(\kappa_j)\), and no pointwise input on \(\kappa_j\mapsto H_j(1/2)^2\) beyond the \(L^4\) law (2.6) exists to legalize any such \(h\) against the Kuznetsov admissibility/growth conditions. (Pointwise interpolation is set-theoretically possible; the claim is the *absence of a published construction*, a scoped negative.)

**(ii) Central vanishing (anchored).** \(H_j(1/2)=0\) for every \(\varepsilon_j=-1\) [Mot94, L2178–2179], a functional-equation consequence: the discrete band runs over even forms only; the effective spectral density halves (no exponential change).

**(iii) Real-valuedness.** \(e_{\mathrm{disc}}\in\mathbb R\) exactly: \(t_j(g)\in\mathbb R\), \(H_j(1/2)\in\mathbb R\) (Schwarz reflection), \(\Theta\in\mathbb R\), \(\alpha_j\in\mathbb R_{\ge0}\). ML-B1′ is a \(\sup_x\) question for a real trigonometric-type sum \(\sum_j\beta_j\cos(\kappa_j\theta-\varphi_j^{(0)})\) in \(\theta=\log x\) with signed \(\beta_j\).

**(iv) Route consequence.** The modulation families of the tool direction act on single Kuznetsov sums; ML-B1′ is not of that shape. The only known dual is the double-Kuznetsov (ML-C) structure, upgrading the round-94 assertion "ML-C and ML-B1′ are the same gate" from "no other route excluded" to "single-formula routes do not exist among known tools". \(\square\)

## 4. Theorem 3 (subconvexity irrelevance: the gap is counting-limited)

**Theorem 3.** Assume H-SC(\(\Delta\)): \(|H_j(1/2)|\ll_\varepsilon\kappa_j^{1/2-\Delta+\varepsilon}\) for some \(\Delta\in(0,1/2)\) (the best current \(\Delta\) is not asserted — the lemma is uniform in \(\Delta\)). Then the improvement of the Theorem 1(iii) baseline is at most \((\log X)^{20\Delta/(1-2\Delta)}\) — never an \(X\)-power.

*Proof (dichotomy).* If \(K_0\ge(\log X)^{20/(2-4\Delta)}\) the moment law \(\sum_{\kappa_j\le K_0}\alpha_j|H_j(1/2)|^4\le K_0^2(\log K_0)^{20}\) already dominates the pointwise bound and the baseline is unchanged. If \(K_0<(\log X)^{20/(2-4\Delta)}\) the gain is \(\le K_0^{2\Delta}\le(\log X)^{20\Delta/(1-2\Delta)}\) (\(\log^5\) at \(\Delta=1/6\)). Even \(\Delta\to1/2^-\) (Lindelöf-class) leaves the first Cauchy–Schwarz factor \(\asymp K_0\): the baseline is a *counting* limitation. \(\square\)

Corollary: "stronger \(L\)-value bounds as input" is excluded as a route; the two P242 inputs are exhaustive among absolute-value-type inputs.

## 5. Theorem 4 (the fixed-shift multiplicative ceiling)

Write \(\lambda_j(n)=t_j(n)/d(n)^{1/2}\) (multiplicative). Within the fixed-shift gate, multiplicativity enters at exactly three places, each priced:

- **E1 (coefficients).** \(\overline{t_j(g)}=\overline{t_j(d)}\,\overline{t_j(e)}\) over \(g=de\), \((d,e)=1\), turning the linear spectral sum into a two-point family of size \(\le\tau(g)\); under the triangle reconstruction the per-family gain enters multiplied by at most \(\tau(g)=O_g(1)\): ceiling \(C(g)\), no \(X\)-power.
- **E2 (weights).** The Hecke relation (2.3) \(\sum\sigma_\nu(n)t_j(n)n^{-s}=\zeta(2s-\nu)^{-1}H_j(s)H_j(s-\nu)\) is a form-wise algebraic rewriting; it produces no cross-\(j\) cancellation and only Cauchy–Schwarz-grade information for linear spectral sums.
- **E3 (dual side).** Kloosterman twisted multiplicativity lives in the modulus \(c\) [Drap, L689], not in the fixed shift \(g\): \(S(1,g;c)\) is not multiplicative in \(g\). No entry at fixed \(g\).

**Theorem 4.** Any use of Hecke multiplicativity as an input, combined with absolute-value reconstruction, yields total gain \(O_g(1)\) against the required \(X^\gamma\). The constraint binds across shifts, and the fixed-shift gate consumes a single member of the family; binding a single member requires averaging over members, which is exactly the operation P237/P240 forbid for pointwise targets. Multiplicativity *jointly with a new sign-sensitive input* is not excluded — that joint use is precisely the unnamed object of §7. \(\square\)

## 6. Theorem 5 (modulation is an absolute-value isometry) and the model gate

For \(h_\theta(\kappa)=h(\kappa)e^{-i\kappa\theta}\): the diagonal and Eisenstein terms merely rescale; and
\[
|\mathfrak K_{h_\theta}(c)|=\Bigl|\int h(\kappa)e^{-i\kappa\theta}\,\mathbb J(4\pi\sqrt{mn}/c,\kappa)\,d\mu(\kappa)\Bigr|\;\le\;\mathfrak K_{|h|}(c)\qquad(\text{all }\theta,c):
\]
modulation has *zero effect on every dual-side absolute-value account*; it moves the oscillation into the \(\theta\)-direction, deforming the gate into a sign-fluctuation problem for a fixed coefficient family against smooth \(\theta\)-windows (§7), not a new estimate.

*Conditional model-gate equivalence.* Under the explicit assumption package **Kuz-Asm-min** — (K1) Kuznetsov formula for band-limited smooth \(h\) with diagonal/Kloosterman/Eisenstein decomposition; (K2) diagonal+Eisenstein \(\ll K_0\,\mathrm{polylog}\); (K3) effective support \(\mathfrak K_h(c)\) for \(c\le C_K\sqrt g\), \(X\)-independent — the model gate \(\sup_\theta|\sum_{\mathrm{band}}\alpha_j\overline{t_j(g)}h(\kappa_j)e^{-i\kappa_j\theta}|\) is equivalent to a sign-fluctuation problem over \(\asymp\sqrt g\) *fixed* terms \(\sum_{c\le C_K\sqrt g}\tfrac1cS(1,g;c)\,\mathfrak K_{h_\theta}(c)\) with no \(X\)-averaging dimension; its Weil-magnitude evaluation reproduces the phase-blind baseline up to \(g\)-powers and logarithms. All constants in (K2)/(K3) are UNVERIFIED (journal/book-only sources); the conclusions used depend only on the shapes.

## 7. Theorem 6 (gap transfer: the precise form of the obstruction)

Let \(\mathbb I^+\) = \(\mathbb I\) ∪ {two-point trace identity (double-Kuznetsov), Hecke multiplicativity, real/parity structure (incl. central vanishing), Weil-type bounds} — all of the genuine structure P242 names. Then:

1. **Inventory.** No published estimate consumes \(\mathbb I^+\) phase-sensitively at window scale (round-93 inventory + 2026-12-27 refresh query: `all:"spectral large sieve" AND all:"additive divisor"` → 0 hits).
2. **Reachable class.** Only two absolute-value evaluations are available: spectral side — the Cauchy–Schwarz baseline with gap \(X^{1/2-2\delta+\gamma}(\log X)^9\) (Theorems 1/3); dual side (via ML-C) — the global-error transfer of P239, \(\sup_x\le 2E(3X)\approx X^{2/3+\varepsilon}\), relative gap \(X^{1/6+\varepsilon-\delta+\gamma}(\log X)^2\).
3. **Master inequality.** In the reachable class,
\[
\text{required sign gain}\;\ge\;X^{\,\min\{1/2-2\delta+\gamma,\;1/6+\varepsilon-\delta+\gamma\}}\times(\log\text{-account}),
\]
with \((\log X)^9\) on the spectral route and a \((\log X)^2\) factor on the dual route. At \(\delta=1/8,\varepsilon=1/50,\gamma=1/16\): spectral \(X^{5/16}\log^9\) vs. dual exponent \(149/1200\) — while known tools supply \(O_g(1)=X^0\) (Theorem 4). Diagonal gain = 0, non-diagonal gain = 0.
4. **Scope.** This is a *method-class* statement, not an \(\Omega\)-result: pseudo ≠ true (three-structure difference of P242-W); nothing is claimed about the true \((\alpha_j,t_j(g),H_j(1/2))\) or true Kloosterman families reaching magnitude scale in a window.

The unique remaining open object: **fixed-shift, window-scale sign fluctuation of the coefficient family** — \(\sup_{\theta\in[\log X,\log X+\log 2]}\) below magnitude scale requires \(X\)-power sign cancellation whose averaging dimensions (\(m,n,c,x,g\)) are each already occupied by the P239/P240 pointwise prohibitions or by globalization (DI82a). No remaining averaging dimension exists; no published or unpublished incumbent occupies this problem shape. Either an *arithmetized* resonance witness (an \(\Omega\)-direction result refuting ML-B1′ — a genuinely new obstruction theorem) or a deep sign-smallness proof (= ML-B1′ itself) must supply it; both are untried.

## 8. Consequences for the twin prime conjecture

- The tool, if built, would restore the pointwise fixed-shift binary additive divisor asymptotic (the withdrawn P228 shape, at error \(H(\log X)^2X^{-\gamma}\)) on the short-window segment \(\delta\in(0,1/6+\varepsilon)\) — exactly the interval unreachable by the double averaging of [PSW] (P237) and the differencing transfer (P239). This is the precise content of "breaking the PSW double-averaging limitation".
- TPC is *not* thereby provable: the \(d_2\)-correlation is an unsigned model problem, and the sign-sensitive detector algebra and parity barrier between \(d_2\) and \(\mu\) stand untouched. The value is structural: window-scale spectral dispersion is the template any future Möbius-correlation spectral attack must reuse (binary correlations have no Voronoi alternative expansion), and if ML-B1′ fails, the arithmetized-witness direction delivers a new obstruction theorem on the falsification side of the TPC program.
- The literal tool direction (a large sieve retaining \(e^{-i\kappa_j\log x}\)) is closed by Theorem 1: phase sensitivity must be re-targeted at the coefficient column, where Theorems 2–6 price every known input at zero \(X\)-gain.

## 9. Verification record

- Exact-arithmetic checks: `tmp/round101/check_round101.py` (python `-I`, Fraction/integer only), 22/22 PASS, including two intercepted manual slips.
- Live anchors (2026-12-27, arXiv API): [PSW] = arXiv:2503.02962v1, title/authors/abstract verbatim against ledger P237; refresh queries registered; one unrelated TPC-claim preprint (arXiv:2612.25640) logged, unclassified.
- In-repo verbatim anchors: `motohashi1994.txt` L402–405 (H\(_j\) definition), L416–419 (2.3), L511–513, L2178–2179 (central vanishing); `drappeau_full.txt` L689–706 (Lemma 4.2, twisted multiplicativity/Weil shape — the \((mn)^{1/2}\) placement is a convention question, UNVERIFIED, immaterial at fixed \(g\)); round-93/94 files as listed in the audit file; `docs/REPORT.md` L4105, L4114–L4120, L4229, L4450 (C-49).
- UNVERIFIED (explicit assumptions): Kuz-Asm-min constants (K1)–(K3); H-SC(\(\Delta\)) best value (not needed); dual-kernel phase-slope constants.

## References

[Mot94] Y. Motohashi, *A note on the binary additive divisor problem*, 1994 (repo transcription `tmp/round94/sources/motohashi-1994-exact-shapes.md`; verbatim anchors as above). — [PSW] Pliego–Sun–Wang, arXiv:2503.02962. — [Drap] D. Drappeau, repo full-text anchor. — Round-93/94 audit documents: `docs/ROUND93-window-scale-tool-inventory.md`, `tmp/round94/proof.md`. — Ledger rows: `docs/REPORT.md` P228 (L4105), P237 (L4114), P239 (L4116), P241 (L4118), P242 (L4119), P243 (L4120), C-49 (L4450), ML-B1′ (L4229). — Companion paper: *The differencing barrier* (`docs/papers/differencing-barrier.md`). — Round-101 audit trail: `tmp/round101/tool01-phase-sensitive-sieve.md`.
