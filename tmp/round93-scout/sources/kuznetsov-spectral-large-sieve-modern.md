# Anchor: modern statements of the spectral large sieve / Kuznetsov-side machinery

Fetch date: 2026-12-26 (all fetched live this session unless marked local).

## (1) Topacogullari, arXiv:1605.02364v1, Theorem 4.3 — the standard spectral large sieve used in binary-ADP work

Full text fetched live from ar5iv: https://ar5iv.labs.arxiv.org/html/1605.02364
(local: tmp/round93-scout/raw/topac_1605_full.html). Verbatim:

"Theorem 4.3. Let K >= 1 and M >= 1/2 be real numbers, and a_m a sequence of complex
numbers. Then
  sum_{|\kappa_j| <= K} (1/cosh(\pi \kappa_j)) | sum_{M<m<=2M} a_n \rho_j(m) |^2
    << (K^2 + M^{1+\varepsilon}/q) sum_{M<m<=2M} |a_m|^2,
  sum_{\mathfrak{c}} int_{-K}^{K} | sum_{M<m<=2M} a_m m^{ir} \varphi_{\mathfrak{c},m}(1/2+ir) |^2 dr
    << (K^2 + M^{1+\varepsilon}/q) sum_{M<m<=2M} |a_m|^2,
  [holomorphic part analogous],"
"where the implicit constants depend only on \varepsilon." He attributes these to
"[3, Theorem 2]" = Deshouillers–Iwaniec 1982b.

Classification: **L²-ONLY** — sums of squares over cusp spectrum / Eisenstein spectrum
/ holomorphic spectrum, inputs on a dyadic block [M, 2M]. The input sequence can be an
interval (then sum |a_m|^2 = H), but the OUTPUT is a spectral L² norm: no pointwise-in-x
content. The "q" in the RHS is the level of the congruence subgroup.

## (2) Qi–Qiao, arXiv:2608.29558v2, "Luo's Spectral Large Sieve Inequality on Short Intervals" — the closest published TITLE-level match, WRONG kind of "short interval"

Abstract fetched live (arXiv API, v2; abs page also fetched):
https://arxiv.org/abs/2608.29558 — authors Zhi Qi, Ruihua Qiao. Verbatim abstract:

"Let u_j traverse an orthonormal basis of Hecke–Maass forms for SL_2(Z) with Hecke
eigenvalues \lambda_j(n) and Laplace eigenvalue 1/4+t_j^2. In this paper, we consider
the short-interval variant of the twisted spectral large sieve inequality of Luo for
\lambda_j(n) n^{it_j} on the range t_j <= T and prove that the 'Eisenstein–Kloosterman'
cancellation discovered by Luo is effective on the interval T < t_j <= T + M as long as
\sqrt{T} < M <= T. Moreover, our approach yields an improvement of the large sieve
inequality of Luo."

Classification: **L²-ONLY — and the "short intervals" are intervals of the SPECTRAL
parameter t_j, not of the arithmetic variable n**. This is a 2026 improvement of the
spectral large sieve restricted to a spectral window (T, T+M]. It contains no window
in the arithmetic variable and no sup_x statement. Recorded here because a future
searcher hitting "spectral large sieve on short intervals" must not confuse the two.

## (3) Other spectral-large-sieve lines (arXiv abs search "spectral large sieve", 2025–2013, live 2026-12-26)

All fetched entries are L²-over-spectrum inequalities, some over other groups
(GL(3): 1512.01152, 1505.02150; symmetric square: 2205.07754; Picard manifold:
2407.17959, 2404.09085, 1302.3112, 1302.3127; SL_3: 2102.02796; extension of
"Deshouillers, Iwaniec, Luo, and Young": 2407.17711). None has a pointwise/sup
counterpart in the arithmetic variable. (Raw list: tmp/round93-scout/raw/q_sls.xml.)

## (4) Kuznetsov trace formula, general weighted form

Modern restatement used in binary-ADP work: Motohashi 1994 Theorems 3–4 (see
motohashi-1994-ann-ens.md) — valid for arbitrary C^{\infty}_c weights, hence
window-agnostic as an IDENTITY; all published error estimates are global. Drappeau
(1504.05549) uses the Kuznetsov formula "systematically" (verbatim: "Theorem 2.1 is
proved by a systematic use of the Kuznetsov formula, which establishes a link between
sums of Kloosterman sums and Fourier coefficients of holomorphic and Maass cusp
forms.") — again with L²-type outputs (Drappeau Theorem 2.1).

## (5) "Dispersion of Kloosterman sums" — lead checked

Linnik's dispersion method: Yu. V. Linnik, "The Dispersion Method in Binary Additive
Problems" (1963; English translation AMS 1963). Kuznetsov's connection: Sarnak, "On
Linnik and Selberg's conjecture about sums of Kloosterman sums" (2007,
https://web.math.princeton.edu/sarnak/LinnikSelbergApr07.pdf) proves the Linnik–Selberg
conjecture via the Kuznetsov formula — an L²/mean-square statement about sums of
Kloosterman sums. No published paper titled "dispersion of Kloosterman sums" with a
pointwise window-scale statement was found (web search 2026-12-26; the Encyclopedia of
Mathematics entry "Dispersion method" describes only Linnik's mean-square Chebyshev
machinery for binary additive problems). The dispersion method is by construction a
SECOND MOMENT over the shift/binary variables — the exact object round 92 showed to be
density-empty for fixed g.
