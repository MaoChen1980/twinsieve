# Anchor: Deshouillers–Iwaniec 1982 pair, re-verified via Drappeau (1504.05549)

Fetch provenance: primary sources are NOT on arXiv (1982). Anchored through
S. Drappeau, "Sums of Kloosterman sums in arithmetic progressions, and the error
term in the dispersion method", Proc. Lond. Math. Soc. (3) 114 (2017), no. 4,
684–732, arXiv:1504.05549 — full text fetched live in round 89 and re-parsed
locally today (E:\claude\twinsieve\tmp\round89\drappeau_full.txt; raw HTML
drappeau_full.html). Re-verification date: 2026-12-26.

## Bibliographic identity (from Drappeau's reference list, verbatim)

- DI82a: "J.-M. Deshouillers and H. Iwaniec, An additive divisor problem, J.
  London Math. Soc. (2) 26 (1982), no. 1, 1–14."
- DI82b: "J.-M. Deshouillers and H. Iwaniec, Kloosterman sums and fourier
  coefficients of cusp forms, Invent. Math. 70 (1982), no. 2, 219–288."

## (1) DI82a = the global binary ADP — Drappeau Theorem B (verbatim)

drappeau_full.txt (ar5iv text), Theorem B block:

  "Theorem B  There holds:
   T_2(x) = x P_2(log x) + O_\varepsilon(x^{2/3+\varepsilon}),   ([DI82a]),
   T_3(x) = x P_3(log x) + O(x^{1-\delta}),   ([Des82], [Top15]),
   T_k(x) = x P_k(log x) + O_k(x e^{-\delta\sqrt{\log x}}) for fixed k >= 4, ([FT85]).
   Here \varepsilon > 0 is arbitrary, \delta > 0 is some constant depending on k,
   and P_k is an explicit degree k polynomial."

with T_k(x) := sum_{n<=x} tau_k(n) tau(n+1).

Classification: **GLOBAL-ONLY**. The sum runs n <= x; there is no window-position
parameter; the error is a function of the global endpoint x only. Per P239
(round 92) this yields pointwise window error exactly <= 2E(3X) = 2(3X)^{2/3+\varepsilon},
which at H = X^{1/2+\delta} exceeds the main scale H(log X)^2 by X^{1/6+\delta-\varepsilon-?}·
(round-92 ledger: transferred error exceeds main scale by X^{1/6+\varepsilon-\delta}/(logX)^2).

## (2) DI82b spectral large sieve, basic shape — Drappeau Lemmas 4.8/4.9 (verbatim)

The L² object (drappeau_full.txt):

  "E_{q,\mathfrak{a}}(Y,(a_n)) := sum_{f in B(q,\chi), t_f in iR} Y^{2|t_f|}
   | sum_{N<n<=2N} a_n n^{1/2} \rho_{f\mathfrak{a}}(n) |^2"

Lemma 4.9 (the q-averaged large sieve = analogue of [DI82b, Theorem 6]):

  "sum_{q<=Q, q_0|q} E_{q,\infty}(Y,(a_n)) <<_\varepsilon (QN)^{\varepsilon}
   (Q q_0^{-1} + N + N Y^{1/2}) ||a_N||_2^2, where the scaling matrices are
   chosen independently of q."

Classification: **L²-ONLY**. It is a sum of squares over the spectrum, averaged
over moduli q <= Q; nothing is pointwise in any window position. Note the RHS is
proportional to ||a_N||_2^2 = (input length), so for an interval input of length
H the L² spectral cost scales like H — no penalty for window input, but also no
pointwise content.

## (3) DI82b Theorem 7 = the ONLY published spectral statement with window-shape input — Drappeau Lemma 4.10 (verbatim)

Drappeau's framing (verbatim): "The final situation is the special case when
(a_n) is the characteristic sequence of an interval of integers. Then
Deshouillers and Iwaniec are able to provide an even stronger bound
[DI82b, Theorem 7], by enhancing the initial step in the induction."

Lemma 4.10 (verbatim):

  "Assume that the situation is as in Lemma 4.9. Assume moreover that (a_n)_{N<n<=2N}
   is the characteristic sequence of an interval of integers. Then
   sum_{q<=Q, q_0|q} E_{q,\infty}(Y,(a_n)) <<_\varepsilon (QN)^{\varepsilon}
   (Q q_0^{-1} + N + (NY)^{1/2}) N.
   In the situation when N <= Q, the parameter Y can then be taken as large as
   Q^2/N while still yielding an acceptable bound."

Reading (critical for this inventory): the gain of [DI82b, Theorem 7] is in the
Y-direction only (Y^{1/2}N -> (NY)^{1/2}, and the Y-limit (Q/N)^2 -> Q^2/N), and
only for interval inputs; the Q-part and N-part of the RHS carry the FULL block
size N, not the interval length H. So even the interval-input case of the DI
large sieve is an L² statement whose RHS does not scale with the window length
in the Q/N directions. It shows the spectral L² cost of a window input has no
EXCESS cost, i.e. the large-sieve half of a windowed spectral proof is available
at window scale — but it gives no pointwise-in-x content whatsoever.

Classification: **L²-ONLY (interval-input special case; no window-position parameter,
no pointwise content; nearest published anchor to "window-scale dispersion input")**.

## (4) DI82b Theorem 12 extension with congruence conditions — Drappeau Theorem 2.1 (shape, verbatim fragments)

"The main result, which extends [DI82b, Theorem 12] and has potential for
applications beyond the scope of the present paper, is the following. Theorem 2.1
Let C,D,N,R,S >= 1 ... (b_{n,r,s}) supported inside (0,N] x (R,2R] x (S,2S] ...
g smooth compactly supported in ]C,2C] x ]D,2D] x ... Then
   sum_{c,d,n,r,s} b_{n,r,s} g(c,d,n,r,s) e(n \overline{rd}/(sc))
   << (qCDNRS)^{\varepsilon+O(\varepsilon_0)} q^{3/2} K(C,D,N,R,S) ||b_{N,R,S}||_2,
where ||b||_2 = (sum |b_{n,r,s}|^2)^{1/2} and
K(C,D,N,R,S)^2 = qCS(RS+N)(C+RD) + C^2 DS sqrt((RS+N)R) + D^2 NRS^{-1}."

Classification: **L²-ONLY** — a Cauchy–Schwarz/L² bound over the smooth variables;
quintilinear form in Kloosterman sums; no window-position parameter.

## (5) Dispersion-method output — Drappeau Theorem 5.1 (shape, verbatim fragments)

"sum_{Q<q<=2Q, (q,a_1 a_2)=1} sum_{n,m} \alpha_m \beta_n
 \mathfrak{u}_R(mn \overline{a_1} a_2; q) << x (log x)^{O(1)} R^{-1}"
with x = MN, |alpha_m| <= tau(m)^A, |beta_n| <= tau(n)^A, and conditions
x^{\eta} <= N <= Q^{2/3-\eta}, Q <= x^{1/2+\delta}, R, |a_1|, |a_2| <= x^{\delta}.

Classification: **L²-ONLY** (averaged over moduli q; the dispersion method's
output is a q-average equidistribution statement). This is the machinery whose
global application produces the X^{2/3+\varepsilon}-type errors of DI82a.
