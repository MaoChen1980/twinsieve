# Round 77 audit: Theorem 2.1 (P226)

**Verdict: ACCEPT WITH CORRECTIONS.**

## The \(H^{1/4}L^2\) bound

The proof is correct. For any \(h\) with \(\|h\|_{U^2(I)}\le1\), put
\(G=h1_I\), \(W=w1_I\). Homogeneity of the local norm gives
\[
\|\widehat G\|_{L^4(\mathbb T)}
=\|G\|_{U^2(\mathbb Z)}
=\|h\|_{U^2(I)}\|1_I\|_{U^2(\mathbb Z)}
\le\|1_I\|_{U^2(\mathbb Z)}.
\]
The number \(N\) of additive quadruples in \(I\) is at most \(H^3\)
(each \((a,b,c)\) determines \(d\)), so
\(\|1_I\|_{U^2(\mathbb Z)}=N^{1/4}\le H^{3/4}\).
On the probability space \(\mathbb T\),
\[
\|\widehat W\|_{L^{4/3}(\mathbb T)}
\le\|\widehat W\|_{L^2(\mathbb T)}
=\Bigl(\sum_{n\in I}|w(n)|^2\Bigr)^{1/2}
=H^{1/2}\|w\|_{L^2(I)}.
\]
Plancherel and Hölder therefore give
\[
\left|\mathbb E_I(h\overline w)\right|
\le H^{-1}\|\widehat G\|_4\|\widehat W\|_{4/3}
\le H^{-1}H^{3/4}H^{1/2}\|w\|_{L^2(I)}
=H^{1/4}\|w\|_{L^2(I)}.
\]
Taking the supremum over \(h\) proves Theorem 2.1, with constant \(1\).

There is one formal typo in the displayed proof: the sum and integral
should pair \(h\) with \(\overline w\) (as in the definition of the dual
norm), not \(h\) with \(w\). The integral explicitly shown already has
\(\overline{\widehat W}\), so only the middle display needs repair.

## Sharpness

The sharpness assertion is correct. The Rademacher sign vector from
P222 has \(\|w\|_{L^2(I)}=1\) and
\[
\|w\|_{U^{2,*}(I)}\ge (H/6)^{1/4}.
\]
Together with the upper bound \(H^{1/4}\), this pins down the factor and
exponent up to absolute constants. No stronger universal power of \(H\)
can replace \(H^{1/4}\).

## The \(d_2\) remark

Shiu's second-moment bound gives
\[
\|d_2(\cdot+g)\|_{L^2(I)}^2
=\frac1H\sum_{n\in I}d_2(n+g)^2
\ll(\log X)^3,
\qquad
\|d_2(\cdot+g)\|_{L^2(I)}
\ll(\log X)^{3/2}.
\]
This upper bound suffices to insert into Theorem 2.1 and obtain the
polylog times \(H^{1/4}\) estimate. However, Shiu's inequality used here
does not also supply a matching lower bound. Accordingly the written
\(\asymp\) (and “\(\sim\)”) is stronger than the cited argument. Unless a
uniform short-interval lower second-moment theorem is supplied or cited,
replace it by \(\ll\), or explicitly qualify it as the expected/typical
size. This does not affect Theorem 2.1 or the conclusion that the bound
does not restore P216 blindly.

Indeed the resulting cross-term bound contains
\(H^{1/4}X^{-c(\varepsilon)}\) (up to polylogarithms). It is \(o(1)\)
uniformly over the target range only under an additional lower bound on
the unspecified discorrelation exponent \(c(\varepsilon)\). Thus
Theorem 2.1 alone does not close P216 in its stated range.
