# Round 76 audit

**Verdict: ACCEPT WITH CORRECTIONS.** The parameterized corollaries are
correct; only the saturation wording should be qualified.

## Parameter dependence

For fixed \(\theta\in(0,1/2)\), the choice \(\eta=\theta/4\) still gives
\(4\eta=\theta\), so \(R^4=X^\theta\le H\) and all estimates remain valid.
Let \(C_0\) be the absolute implied constant in Theorem 1.1's
\(O(\kappa)\)-term. Choose a fixed
\[
\kappa_0>0\quad\text{with}\quad C_0\kappa_0\le\rho,
\]
e.g. \(\kappa_0=\rho/(2C_0)\) when \(C_0>0\). Then Theorem 1.1 gives
\[
\sum_I d_2^\sharp(n)d_2^\sharp(n+g)
\ge(1-\rho)\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2,
\]
and multiplying by \(\eta^2\) yields
\[
c_{\theta,\rho}=(1-\rho)\eta^2=(1-\rho)\theta^2/16.
\]
The resulting
\[
\delta=\min\{\eta/4,\kappa_0/100\}>0
\]
depends on \(\theta,\rho\), as stated. The threshold in \(X\) also depends
on \(\theta,\rho\). This is legitimate: the corollary is asserted for each
fixed \(\rho>0\), with its own positive \(\delta\). Taking
\(\rho\downarrow0\) is not an interchange of limits or a claim of
uniformity in \(\rho\); it merely makes the numerical coefficient approach
\(\theta^2/16\) while the permitted shift range may shrink. Corollary 1.3
works for each fixed \(\rho\) by Gronwall and the same \(\delta\).

## Saturation claim

Within the present proof, the ceiling is valid: the pointwise estimate
\(d_2^\sharp(n)\le\eta^{-1}d_2(n)\) loses \(\eta^2\), and the CRT error
\(O_\eta(R^4)\) is absorbed using \(R^4=X^{4\eta}\le H=X^\theta\), i.e.
\(4\eta\le\theta\). Hence this route cannot produce a coefficient
exceeding \(\eta^2\le\theta^2/16\), and for the stated parameterization
the constants are \((1-\rho)\theta^2/16\), whose supremum over
\(\rho\in(0,1)\) is \(\theta^2/16\).

This is not a proof that \(\theta^2/16\) is the optimal constant for the
true-divisor lower bound or that no other argument can do better. The
\(O(1)\)-per-pair CRT error and the crude pointwise majorant are artifacts
of this proof. Also the endpoint value \(\theta^2/16\) is only approached,
not attained by any fixed \(\rho>0\) in the present statement. It is
therefore safer to say “this argument yields constants approaching
\(\theta^2/16\)” or “the method saturates at \(\theta^2/16\) within this
proof,” rather than “the optimal/sharp constant is \(\theta^2/16\).”
The current text of the note states only the approach to
\(\theta^2/16\), which is accurate.
