# Anchors (live fetch 2026-12-26): DLMF hypergeometric + gamma + elliptic

## 1. Euler integral representation (DLMF 15.6.1)
URL: https://dlmf.nist.gov/15.6 (fetched 2026-12-26)
F(a,b;c;z) = [1/(Gamma(b)Gamma(c-b))] * int_0^1 t^{b-1} (1-t)^{c-b-1} (1-zt)^{-a} dt,
validity: "|ph(1-z)| < pi;  Re c > Re b > 0".
Used for: exact Gamma-cancellation identity for Xi_0 (Lemma A-1) -- for xi = ir the
parameters (a,b;c) = (1/2+ir, 1/2+ir; 1+2ir) satisfy Re c = 1 > Re b = 1/2 > 0 and
|ph(1-z)| = 0 (z = 1-1/x real in (0,1)): conditions satisfied.

## 2. Zero-balanced expansion (DLMF 15.8.10)
URL: https://dlmf.nist.gov/15.8 (fetched 2026-12-26)
Stated for c = a+b+m (m >= 0 integer): finite sum over k < m plus an infinite sum
with factor (1-z)^k / [Gamma(a)Gamma(b)]-normalization and the logarithmic/digamma
bracket "-psi(k+1)-psi(k+m+1)+psi(a+k+m)+psi(b+k+m)" + ln(1-z);
validity: |z-1| < 1 and |ph(1-z)| < pi.
The m = 0 specialization is the classical zero-balanced expansion
(Equivalent to A&S 15.3.10 with prefactor Gamma(a+b)/Gamma(a)Gamma(b), which equals
Gamma(c)/Gamma(a)^2 for a = b and c = a+b). Used for: the explicit value-shape of
F(1/2+ir,1/2+ir;1+2ir;1-1/x) (Lemma A-4 corroboration). Our |1-z| = 1/x <= g/X < 1:
validity satisfied. NOTE: the proofs in round94 do not DEPEND on this expansion --
they use the exact Euler double-integral form; the expansion is corroborating shape
only.

## 3. Euler reflection formula (DLMF 5.5.3)
URL: https://dlmf.nist.gov/5.5 (fetched 2026-12-26)
"Gamma(z) Gamma(1-z) = pi / sin(pi z),  z != 0, +/-1, ..." (A&S 6.1.17).
Used for: the exact modulus identities |Gamma(1/2+ir)|^2 = pi/cosh(pi r) and
|Gamma(1+2ir)|^2 = 2 pi r / sinh(2 pi r) (Lemma A-2's Gamma-cancellation constants),
and for the exact imaginary part Im psi(1/2+ir) = (pi/2) tanh(pi r) via
psi(1-z) - psi(z) = pi cot(pi z) (the digamma reflection formula, same source family).

## 4. Complete elliptic integral asymptotics (DLMF 19.12.1)
URL: https://dlmf.nist.gov/19.12 (fetched 2026-12-26)
K(k) = ln(4/k') + O(k'^2 ln(1/k')) as k' = sqrt(1-k^2) -> 0 (series in k'^2 with
coefficients (1/2)_m and d(m) = psi(1+m) - psi(1/2+m), d(0) = 2 ln 2).
Used for: the uniform kernel bound 2 K(1 - 1/x) = log(16 x) + O(x^{-1} log x) in
Lemma A-2 (the t-integral of the Euler form is exactly 2K(1-1/x) via t = sin^2 theta).
