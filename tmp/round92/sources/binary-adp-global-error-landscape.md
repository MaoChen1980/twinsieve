# Source record (round 92): the global binary ADP error landscape — no source improves x^{2/3+eps}

**Question settled here:** what is the best known (fetchable) global error E(X) in
𝒯₂(x) = Σ_{n≤x} d₂(n)d₂(n+g) = xP₂(log x) + O(E(X)) for fixed g? P239's corollary table
depends on this value. **Answer: O_ε(X^{2/3+ε})** (Deshouillers–Iwaniec 1982), with every
alternative lead checked and found not to apply to k=l=2.

All quotes below were re-extracted LOCALLY (python -I, 2026-12-26) from the committed round-89
HTML files (`tmp/round89/abs_*.html`); original fetches were made 2026-12-26 in round 89.

## 1. The best global result — DI82a via Drappeau Theorem B

See `sources/drappeau-thmB-1504.05549.md` (verbatim, line 249 of the committed
`tmp/round89/drappeau_full.txt`):

> 𝒯_2(x) = xP_2(log x) + O_ε(x^{2/3+ε}),   ([DI82a])

Secondary confirmation, PSW introduction (committed record `tmp/round89/sources/di82a-record.md`):

> For instance, [3] established the above formula when k=l=2 with an error term of the shape O(X^{2/3+o(1)}),

## 2. Checked and excluded (verbatim abstracts from the committed abs pages)

### 2a. Balkanova–Frolenkov, arXiv:1612.01143 ("error-term note" for the binary problem)

> Abstract: In this note we show that the methods of Motohashi and Meurman yield the same upper
> bound on the error term in the binary additive divisor problem. With this goal, we improve an
> estimate in the proof of Motohashi.

Verdict: "the SAME upper bound" — explicitly no exponent improvement over the known global error.

### 2b. Topacogullari, arXiv:1512.05770 ("On a certain additive divisor problem")

> Abstract: We prove an asymptotic formula for a variant of the binary additive divisor problem
> with linear factors in the arguments, which has a power saving error term and which is uniform
> in all involved parameters.

Verdict: variant with linear factors (weighted arguments), not the unweighted τ·τ correlation; not short-interval.

### 2c. Topacogullari, arXiv:1506.02608 ("The Shifted Convolution of Divisor Functions")

> Abstract: We prove an asymptotic formula for the shifted convolution of the divisor functions
> $d_3(n)$ and $d(n)$, which is uniform in the shift parameter and which has a power-saving error
> term. [...] These asymptotics improve previous results obtained by several different authors.

Verdict: d₃·d (k=3 with l=1), not k=l=2.

### 2d. Topacogullari, arXiv:1605.02364 (LIVE fetch, round 92 — see `sources/topacogullari-1605.02364.md`)

> ...the shifted convolution of the divisor functions $d_k(n)$ and $d(n)$ with $k \geq 4$...

Verdict: k ≥ 4 with l=1, not k=l=2; closes the one gap left by round 89's author sweep.

### 2e. Topacogullari–Drappeau, arXiv:1807.09569 (title check only, from round-89 author sweep)

Combinatorial identities / Titchmarsh divisor problem for multiplicative functions — different problem; not fetched further, no exponent claim used.

## 3. Survey statements (committed round-89 scouting, `sources/failed-leads.md` §3)

- arXiv all-field search `all:"additive divisor problem"`: 11 hits, none a pointwise
  short-interval theorem; PSW 2503.02962's own introduction cites only DI (global),
  MRT-I/II (shift-averaged), Wang 2402.18342 (x-averaged), and PSW's averaged theorem.
- Walsh arXiv:2610.40439 Theorem 1.1: global smooth-window statement, error
  O(x(log x)^{k+l−2−η}) — restated in round 89 from the committed full text.

## 4. Conclusion for P239

E_best(X) = O_ε(X^{2/3+ε}) for the global binary problem, uniformly credible across every
fetched source. Differencing (P239) therefore yields pointwise short-interval asymptotics only
for H ≫ X^{2/3+ε}/(log X)²; the PSW/withdrawn-P228 range H = X^{1/2+δ} is short of the threshold
by an X-exponent of 1/6 + ε − δ plus the (log X)² factor (exact table in proof.md, check B).
