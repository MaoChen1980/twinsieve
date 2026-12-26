# Referee audit: P228 withdrawal and P236

## 1. P228

The displayed final estimate in the original proof is
\[
O\!\left(\frac{X}{\sigma_{-1}(g)H(\log X)^2}\right)
\le O\!\left(\frac{X^{-1/2-\delta}}{\log^2 X}\right).
\]
The inequality is reversed. From \(H\ge X^{1/2+\delta}\) one gets
\(X/H\le X^{1/2-\delta}\), which tends to infinity.
The CRT term with \(Y=2\sqrt X\) is \(O(X)\), so the relative error is
\(O(X/(H\log^2X))\), not \(o(1)\) on the stated range.

Verdict: the old proof does not establish the theorem. No counterexample
to the theorem statement is asserted here; it is withdrawn as proved.

## 2. P236

Put \(D_-=\sqrt X\), \(D_+=2\sqrt X\). For \(m>X\), every divisor
\(d\le D_-\) is strictly below \(\sqrt m\), so pairing \(d\) with \(m/d\)
gives \(d_2(m)\ge2g_{D_-}(m)\). For \(m\le4X=D_+^2\), every divisor
\(d>D_+\) maps to \(m/d\le D_+\), so \(d_2(m)\le2g_{D_+}(m)\). Hence,
for \(n\in(x,x+H]\) with \(x\ge X\),
\[
4g_{D_-}(n)g_{D_-}(n+g)
\le d_2(n)d_2(n+g)
\le4g_{D_+}(n)g_{D_+}(n+g).
\]
For any \(D\in[D_-,D_+]\), the CRT count of \((a,b)\) with
\(a,b\le D\) and \((a,b)\mid g\) is \(H(a,b)/(ab)+O(1)\). Thus
\[
\sum_I g_D(n)g_D(n+g)=H T_g(D)+O(D^2),\qquad
T_g(D)=\sum_{d\mid g}\frac1d S(D/d).
\]
Here \(D^2\le4X\) and \(S(Z)=\zeta(2)^{-1}(\log Z)^2+O(1+\log Z)\).

For \(L_d=\log(D/d)\),
\[
T_g(D)=\frac1{\zeta(2)}
 \sum_{\substack{d\mid g\\d\le D}}\frac{L_d^2}{d}
 +O\bigl(\sigma_{-1}(g)(1+\log X)\bigr).
\]
The upper bound by \(\sigma_{-1}(g)(\log D)^2\) is immediate. For the
lower bound choose a fixed \(K>2C\) and \(\delta=K/\log\log X\).
Since \(D\ge\sqrt X\),
\[
\sum_{\substack{d\mid g\\d>D^\delta}}\frac1d
\le \tau(g)D^{-\delta}=o(1),
\]
uniformly in \(g\le X\). Since \(L_d\ge(1-\delta)\log D\) for
\(d\le D^\delta\),
\[
 \sum_{\substack{d\mid g\\d\le D}}\frac{L_d^2}{d}
 \ge(1-\delta)^2(\log D)^2(\sigma_{-1}(g)-o(1))
 =(1-o(1))(\log D)^2\sigma_{-1}(g).
\]
Consequently
\(T_g(D)=\sigma_{-1}(g)\zeta(2)^{-1}(\log D)^2(1+o(1))
+O(\sigma_{-1}(g)\log X)\), uniformly for \(D_-\le D\le D_+\).
Using \(4(\log D)^2=(\log X)^2(1+O(1/\log X))\), the lower estimate
with \(D_-\) and the upper estimate with \(D_+\) yield
\[
\sum_{x<n\le x+H}d_2(n)d_2(n+g)
=\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2(1+o(1))+O(X).
\]
Finally, if \(H\ge X/(\log X)^{2-\eta}\) with \(0<\eta<1\), then
\(X/(H(\log X)^2)\le(\log X)^{\eta-2}\le(\log X)^{-\eta}\).

Verdict: **ACCEPT P236**, with no unproved hypothesis and with uniformity
in \(g\le X\). It is a true near-full-interval asymptotic, not a result
on \(H=X^{1/2+\delta}\) and not a twin-prime result.
