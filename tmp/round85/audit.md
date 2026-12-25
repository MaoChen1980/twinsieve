# Referee audit, Round 85: relaxed range in Theorem 5.1

**Verdict: ACCEPT.**

Let \(\varepsilon\in(0,1/2)\) be fixed. Then \(d\le g\le X^{\varepsilon\theta}\le Y^{2\varepsilon}\), hence
\[
Z:=Y/d\ge Y^{1-2\varepsilon}.
\]
Since \(1-2\varepsilon>0\) and \(Y=\sqrt H\ge X^{\theta/2}\to\infty\), we have \(Z\ge Y^{1-2\varepsilon}\to\infty\), even at the smallest possible \(Z\). The proof of Lemma 2.2 supplies, for every prescribed relative error \(\eta>0\), a number \(Z_0=Z_0(k,\ell,\eta)\) such that
\[
S_{k,\ell}(Z)=C_{k,\ell}A_k(Z)A_\ell(Z)(1+O(\eta))
\]
for all \(Z\ge Z_0\). Consequently it is uniform over \(Y^{1-2\varepsilon}\le Z\le Y\) once \(Y^{1-2\varepsilon}\ge Z_0\). No rate for the error is required, so allowing the threshold to worsen as \(\varepsilon\uparrow 1/2\) is harmless: the theorem quantifies over each fixed \(\varepsilon<1/2\), with \(X\) sufficiently large depending on \(k,\ell,\theta,\varepsilon\).

The remaining estimates still apply. Monotonicity gives the gcd-\(d\) contribution at least \(\frac1dS_{k,\ell}(Y/d)\), and
\[
\log(Y/d)\ge(1-2\varepsilon)\log Y
=\frac{1-2\varepsilon}{2}\log Y
\]
is stronger than the previous estimate and, after using \(\log Y\ge\frac\theta2\log X\), yields
\[
\log(Y/d)\ge(1-2\varepsilon)\frac\theta2\log X>0.
\]
With \(K=k+\ell-2\), the exact constant calculation remains
\[
\frac1dS_{k,\ell}(Y/d)\sim
\frac{C_{k,\ell}}{(k-1)!(\ell-1)!}\left(\frac{(1-2\varepsilon)\theta}{2}\log X\right)^K\frac1d
=2^Kc_{k,\ell}(1-2\varepsilon)^K
\left(\frac\theta2\log X\right)^K\frac1d.
\]
(The final equality merely restates the definition of \(c_{k,\ell}\).) Summing \(1/d\) over \(d\mid g\) gives exactly \(c_{k,\ell}(1-2\varepsilon)^K\theta^K\sigma_{-1}(g)H(\log X)^K\). The CRT error remains \(O_{k,\ell}(Y^2(\log Y)^{K-2})=o(H(\log X)^K)\), since \(\theta>0\) is fixed. Although \(\sigma_{-1}(g)\) is unbounded in general, the relative \(o(1)\) is uniform in \(d\) and can be absorbed uniformly over \(d\mid g\), so no bound on \(\sigma_{-1}(g)\) is needed.

**Endpoint behavior.** For every fixed \(\varepsilon<1/2\), \(1-2\varepsilon>0\), so \((1-2\varepsilon)^K>0\) and the constant is positive. As \(\varepsilon\uparrow1/2\), it tends to zero; the statement becomes arbitrarily weak, and the asymptotic threshold \(Z_0\) is not uniform. At \(\varepsilon=1/2\) one only has \(Z=Y/d\ge1\), not \(Z\to\infty\), and the leading factor vanishes, so the argument does not cover that endpoint. Likewise it would fail for \(\varepsilon>1/2\) without a different argument. These are boundary restrictions, not defects in the fixed-\(\varepsilon<1/2\) theorem.

**P227 comparison.** Taking \(\rho=2\varepsilon\) gives exactly P227's shift cutoff
\(\varepsilon\theta=\theta\rho/2\), and the constant is
\[
(1-2\varepsilon)^2\frac{\theta^2}{4\zeta(2)}
=\left(1-\rho\right)^2\frac{\theta^2}{4\zeta(2)}.
\]
Thus the relaxed theorem matches Theorem 1.1 of P227 for every fixed \(0<\rho<1\), including its full fixed-parameter range. At the boundary \(\rho\to1\) the constant vanishes, as it does in P227. The Round 84 scope qualification is therefore fully resolved.
