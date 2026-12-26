# Anchor (in-disk verification record): Motohashi 1994, exact shapes of Thm 3 and the data laws

Source: `tmp/round93-scout/raw/motohashi1994.pdf` (numdam full text, fetched 2026-12-26;
round-93 archive). This round the PDF pages were read VISUALLY (Read tool, page by page)
because the pdftotext OCR garbles exactly the formula regions. Page map verified:
PDF p.7 = journal p.534, p.8 = 535, p.9 = 536, p.10 = 537.

## Theorem 3 + (2.12) (journal p.536 = PDF p.9; read visually 2026-12-26)

"If W is a C^\infty function with a compact support on the positive real axis, then we
have, for any f >= 1,"

  sum_{n>=1} d(n) d(n+f) W(n/f)
  = (6/pi^2) int_0^infty m(x;f) W(x) dx
  + (f^{1/2}/pi) int_{-infty}^{infty} [ f^{-ir} sigma_{2ir}(f) |zeta(1/2+ir)|^4 /
      |zeta(1+2ir)|^2 ] Theta(r; W) dr                    (continuous spectrum)
  + f^{1/2} sum_{j>=1} alpha_j t_j(f) H_j(1/2)^2 Theta(kappa_j; W)   (discrete spectrum)
  + (1/4) f^{1/2} sum_{k>=6, k = 0 (6)} sum_{j=1}^{vartheta(k)} (-1)^k alpha_{j,k}
      t_{j,k}(f) H_{j,k}(1/2)^2 Xi_0(k - 1/2; W).          (holomorphic spectrum)

"Here m(x;f) is defined by (1.12), and

  Theta(r; W) = (1/2) Re { (1 + i/sinh(pi r)) Xi_0(ir; W) }."

Notes: (i) the continuous-spectrum integral runs over the FULL line; Theta is even in r
(= 1/2 Re{(1 +/- i/sinh)conj-symmetric}), so the full-line shape is equivalent to a
half-line real-part formula; the round-93 report's "int_0^infty" rendering is the same
object. (ii) |f^{-ir} sigma_{2ir}(f)| <= d(f) pointwise (|f^{-ir}| = 1, triangle
inequality over divisors). (iii) The holomorphic sum runs over weights k >= 6 with
k = 0 (6) (i.e. weights divisible by 6; for SL(2,Z) cusp forms exist only for
k = 0 (12), a sub-progression -- immaterial for the bounds below).

## (2.13) the kernel (journal p.537 = PDF p.10; read visually 2026-12-26)

  Xi_0(xi; W) = [Gamma(xi + 1/2)^2 / Gamma(2 xi + 1)]
                * int_0^infty x^{-xi - 1/2} F(xi + 1/2, xi + 1/2; 2 xi + 1; 1 - 1/x) W(x) dx,

"with the hypergeometric function F" (= Gauss 2F1). CRITICAL structural fact: for
xi = ir the parameters (a,b;c) = (1/2+ir, 1/2+ir; 1+2ir) satisfy c = a + b EXACTLY
(zero-balanced case), and the argument z = 1 - 1/x lies in (0,1) with 1 - z = 1/x.

Motohashi's remark (verbatim, OCR-clean, also on p.537): "It should be remarked that in
applications the requirement of the compactness of the supports of the respective weight
functions is by no means restrictive than Kuznetsov's corresponding assumptions, and in
fact it can be replaced by a condition more general than his."

## Maaß data laws (journal p.534-535 = PDF p.7-8; read visually)

- (2.1)  sum_{kappa_j <= K} alpha_j t_j(n)^2 << K^2 + n^{1/2+eps}.  At n = 1: t_j(1) = 1
  (T(1) is the identity), hence sum_{kappa_j <= K} alpha_j << K^2 + 1.
- (2.2)  |t_j(n)| <= d(n)^{1/2}   (Serre's bound; "for the proof of this important fact
  see [23][28]").
- alpha_j = |rho_j(1)|^2 (cosh(pi kappa_j))^{-1}.
- (2.5)  H_j(s) << kappa_j^c  uniformly for bounded s.
- (2.6)  sum_{kappa_j <= K} alpha_j H_j(1/2)^4 << K^2 (log K)^{20}   ("whose proof is
  given in [26]"; the exponent 20 visible in OCR line "K^2 (log K)^{20}" and in the
  page-8 image).

## Holomorphic data laws (journal p.535-536 = PDF p.8-9; read visually)

- (2.7)  sum_{j=1}^{vartheta(k)} alpha_{j,k} << k.
- (2.8)  |t_{j,k}(n)| <= d(n)   "due to Deligne [3]".
- (2.10) H_{j,k}(s) << k^c  uniformly in j, for bounded s.
- (2.11) sum_{k<=K} sum_{j<=vartheta(k)} alpha_{j,k} H_{j,k}(1/2)^4 << K^2 (log K)^c
  ("follows from a large sieve inequality due to Deshouillers and Iwaniec [6], (1.28)
  with a little refinement").

All quotes above were read directly from the PDF page images this round (2026-12-26);
OCR artifacts in `motohashi1994.txt` affect only whitespace/symbols, not these
statements, and the page-10 image confirms (2.13) character-for-character.
