# Referee audit, Round 86: Corollary 5.2

**Verdict: ACCEPT.**

This is a straightforward corollary of Theorem 5.1 and Gronwall's theorem. No additional arithmetic estimate is hidden in it.

Let \(G=X^\delta=X^{\varepsilon\theta}\), with all parameters fixed. The assumption \(0<\varepsilon<1/2\) gives \(0<\rho:=2\varepsilon<1\), so the full P227 parameter range is covered. For every \(g\le G\), Theorem 5.1 gives
\[
L(g):=\sum_{x<n\le x+H}d_k(n)d_\ell(n+g)
\ge \left(C_0\sigma_{-1}(g)-o(1)\right)H(\log X)^K,
\quad
C_0:=c_{k,\ell}(1-2\varepsilon)^K\theta^K,
\]
where the \(o(1)\) is uniform for \(1\le g\le G\). Choose \(g^*\le G\) at which \(\sigma_{-1}\) attains the finite maximum. Then
\[
\max_{g\le G}L(g)\ge L(g^*)
\ge \left(C_0\max_{g\le G}\sigma_{-1}(g)-o(1)\right)H(\log X)^K.
\]
Gronwall's theorem gives
\[
\max_{g\le G}\sigma_{-1}(g)=(e^\gamma+o(1))\log\log G
=(e^\gamma+o(1))(\log\log X+\log\delta)
=(e^\gamma+o(1))\log\log X,
\]
because \(\delta=\varepsilon\theta\) is fixed and positive. Substitution yields
\[
\max_{g\le G}L(g)\ge
c_{k,\ell}(1-2\varepsilon)^K\theta^K e^\gamma
H(\log X)^K\log\log X\,(1+o(1)),
\]
which is exactly (5.2). The maximizer exists since \(1\le g\le G\) is finite and nonempty; no assertion about a fixed or uniquely determined \(g^*\) is needed.

**Constants.** There is no missing factor. By definition
\[
c_{k,\ell}=\frac{C_{k,\ell}}{2^K(k-1)!(\ell-1)!},
\qquad K=k+\ell-2,
\]
and \(C_{k,\ell}=\prod_p(1-r_{p,k}r_{p,\ell})\). These already contain the factorial normalization, the \(2^{-K}\), and the Euler product. The only new factor in passing to the maximum is \(e^\gamma\); the two \(\log\log\) factors are asymptotic according to Gronwall. In particular, for \(k=\ell=2\), \(c_{2,2}=1/(4\zeta(2))\), so no additional \(1/\zeta(2)\) should be inserted. The form of the \(\log X\) factor, \((\log X)^K\), matches Theorem 5.1; no factor of 2 or \(\theta\) is lost, because the shift cutoff enters only through \(\log\log G=(\log\log X)(1+o(1))\).

**Scope.** The result is an existential statement about a shift that may depend on \(X,H,x,\theta,\varepsilon,k,\ell\). It is not a uniform lower bound for all \(g\), nor an asymptotic formula, an upper bound, or a statement about infinitely many shifts. The original one-sidedness warning remains in force. At the endpoint \(\varepsilon=1/2\) the leading factor \(C_0\) vanishes and Theorem 5.1 is not available, so the corollary is naturally restricted to fixed \(0<\varepsilon<1/2\).
