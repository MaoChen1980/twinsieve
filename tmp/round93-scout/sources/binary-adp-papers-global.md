# Anchors: binary ADP / shifted convolution papers — all GLOBAL-ONLY (checked live 2026-12-26)

## (1) Balkanova–Frolenkov, arXiv:1612.01143v1, "A note on the binary additive divisor problem"

Local (round 89, bf_full.html), re-verified today. Verbatim (abstract + Eq. (1.1)):

"In this note we show that the methods of Motohashi and Meurman yield the same upper
bound on the error term in the binary additive divisor problem. With this goal, we
improve an estimate in the proof of Motohashi."
"(1.1) sum_{n=1}^{M} d(n) d(n+f) = M T(M, f) + E(M, f),"

Their improved Motohashi-type bound (verbatim, Eq. (1.2) quoted from [9, Eq. 2.18] and
their sharpened version discussed): E(M,f) << (M^2+Mf)^{1/3+\epsilon}
+ f^{1/8+\alpha/2}(M^2+Mf)^{1/4+\epsilon} + f^{1/2+\alpha} M^{\epsilon}, uniformly for
1 <= f <= M^{2/(1+2\alpha)}; Meurman [7, Eq. 4]: E(M,f) << (M^2+Mf)^{1/3} M^{\epsilon}
+ (M^2+Mf)^{1/4} M^{\epsilon} min(M^{1/4}, f^{1/8+\alpha/2}), uniformly 1 <= f <= M^{2-\epsilon}.

Zero occurrences of "short interval" in the full text (grep). The n-sum is global
(n = 1..M); uniformity is in the SHIFT f. Spectral decomposition quoted from Motohashi:
e_1 (continuous, with |\zeta(1/2+ir)|^4), e_2 (discrete, t_j(f)-weighted), e_3
(holomorphic) — all evaluated globally. **GLOBAL-ONLY**. No windowed version exists
in their paper or (per arXiv author search au:Balkanova, 19 entries fetched today,
raw/q_balkanova.xml) anywhere else in their work — the other papers are moments of
symmetric-square L-functions, non-vanishing, prime geodesic theorems.

## (2) Topacogullari — complete arXiv list (au:"Topacogullari", live 2026-12-26, raw/topac_all.xml)

5 papers; NONE treats short intervals (no window-position parameter anywhere):

- arXiv:1506.02608 "The Shifted Convolution of Divisor Functions": "asymptotic formula
  for the shifted convolution of the divisor functions d_3(n) and d(n), which is
  uniform in the shift parameter and which has a power-saving error term."
- arXiv:1512.05770v2 "On a certain additive divisor problem": "asymptotic formula for
  a variant of the binary additive divisor problem with linear factors in the
  arguments, which has a power saving error term and which is uniform in all involved
  parameters." (Uniformity in parameters = shift etc.; sum still global.)
- arXiv:1605.02364v1 "The shifted convolution of generalized divisor functions"
  (= IMRN 2018, 7681–7724; round 92 anchor). Theorems 1.1/1.2 fetched live today from
  ar5iv, verbatim:
  "Theorem 1.1. Let k >= 4, and let h be a positive integer such that h << x^{15/19}.
   Then D_k^{\pm}(x,h) = x P_{k,h}(\log x) + O(x^{1-4/(15k-9)+\varepsilon} + x^{56/57+\varepsilon}) ...
   Theorem 1.2. Let w : [1/2,1] -> [0,\infty) be smooth and compactly supported. Let h
   be a non-zero integer such that h << x^{15/19}. Then
   sum_n w(n/x) d_k(n) d(n \pm h) = x P_{k,h,w}(\log x) + O(x^{1-1/(3k-2)+\varepsilon} + x^{37/38+\theta/19+\varepsilon})."
  The weight w(n/x) is a GLOBAL smooth window of scale x (integral ~ x), NOT a window
  of length H at position x. **GLOBAL-ONLY** (k >= 4; NOT the binary problem).
- arXiv:1807.09569v2 "Combinatorial identities and Titchmarsh's divisor problem for
  multiplicative functions": full asymptotic expansion for sum_{|h|<n<=x} f(n) tau(n-h)
  — global n-sum, Titchmarsh-type. **GLOBAL-ONLY**.
- arXiv:1909.11517v1 (fourth moment of Dirichlet L-functions) — irrelevant.

His proof machinery (fetched full text): Voronoi summation + Kuznetsov + the spectral
large sieve (his Theorem 4.3, see kuznetsov-spectral-large-sieve-modern.md) — the
spectral input is the DI large sieve, L² over the spectrum on dyadic blocks.

## (3) Walsh, arXiv:2610.40439v2 (local, round 89; re-verified today)

Theorem 1.1 verbatim (tmp/round89/walsh_full.txt):
"Given integers k, l >= 1, h != 0, there exists \eta = \eta(k,l) > 0 such that, for
every \Phi \in C_c^{\infty}((0,\infty)),
  sum_n \Phi(n/x) d_k(n) d_l(n+h) = \mathfrak{S}_{k,l}(h)/((k-1)!(l-1)!) x(\log x)^{k+l-2}
  int_0^{\infty} \Phi(u) du + O_{k,l,h,\Phi}(x(\log x)^{k+l-2-\eta})."
Error is a function of x with the weight FIXED: the implied constant depends on \Phi
(no uniformity over windows of length H; round 89 documented the non-uniform window
constant). **GLOBAL-ONLY** (smooth global window).

## (4) Matomäki–Radziwiłł–Tao II, arXiv:1712.08840 (local, round 89; re-verified today)

Title: "Correlations of the von Mangoldt and higher divisor functions II. Divisor
correlations in short ranges". Abstract verbatim: "We study the problem of obtaining
asymptotic formulas for the sums sum_{X<n<=2X} d_k(n) d_l(n+h)..." — "short ranges" =
SHORT SHIFTS h, with the n-window [X, 2X] GLOBAL. Method: circle method + large value
estimates; no spectral/Kuznetsov input. **GLOBAL-ONLY in the window variable**.

## (5) Pliego–Sun–Wang, arXiv:2503.02962v1, "Local divisor correlations in almost all short intervals" (local, round 89; re-verified today)

L¹-box over (x, h) with almost-all quantifiers: "sum_{x~X} sum_{0<|h|<=H_2} |sum_{x<n<=x+H_1} f_k(n) f_l(n+h) - c_{h,k,l} H_1 log^{k+l-2} X| = o(X H_1 H_2 log^{k+l-2} X)" (their Theorem-1.2-shaped statement, quoted in the paper's Lemma 2.1 discussion). Method (verified by grep today): circle method, "long-short interval comparison argument for every major-arc frequency"; ZERO occurrences of "Kuznetsov" and ZERO of "spectral" in the full text. **L¹-BOX (almost-all x AND almost-all h)** — per round 92 (P240), a box-L¹ slice cannot give fixed-g pointwise: even expected-size box error (eta ~ H^{-1/2}) fails the slicing criterion eta(X)G(X) = o(1).

## (6) Other binary-ADP hits (arXiv abs search "binary additive divisor", live, raw/q_binary.xml)

- arXiv:2612.25392v1 "On the binary additive divisor problem and divergent geodesics"
  (Dec 2026): confirms Motohashi's conjecture for imaginary quadratic number fields via
  counting common perpendiculars of divergent geodesics — different setting, global counting.
- math/0101096v5 "An additive problem in the Fourier coefficients of cusp forms":
  sums of shifted products of Fourier coefficients — global, used for subconvexity.
- arXiv:2204.08221v1 "Additive divisor problem for multiplicative functions":
  sum_{n<=X} f(n) tau(n-1) — global n-sum.

All **GLOBAL-ONLY**.
