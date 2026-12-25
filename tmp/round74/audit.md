# Round 74 audit

**Verdict: ACCEPT.** The revisions are valid.

## Equality case \(4\eta=\theta\)

If \(4\eta=\theta\), then \(R^4=X^{4\eta}=X^\theta\le H\). Thus the
lattice-count error is \(O_\eta(R^4)=O_\eta(H)\), whose ratio to the
main term \(H(\log X)^2\) is \(O_\eta((\log X)^{-2})=o(1)\), hence it is
absorbed (as is the \(O(1/\log X)\) term). No strict inequality was
needed. Taking \(\eta=M_\theta=\min\{\theta/4,1/20\}\) satisfies
\(0<\eta\le1/20\) and \(4\eta\le\theta\).

## Enlarged upper range

For \(H\le X/(\log X)^2\), (3.5) gives
\[
\left|\sum_I d_2^\sharp(n)d_2^\sharp(n+g)
-\sum_I d_{2,x}^\sharp(n)d_{2,x}^\sharp(n+g)\right|
\ll_\eta \frac{H^2(\log X)^2}{X}
=C_\eta H(\log X)^2\frac{H}{X}
\le C_\eta H(\log X)^2\frac{1}{(\log X)^2}
=o(H(\log X)^2).
\]
Thus the freezing error is still negligible. Also
\(\delta\le\eta/4\le\theta/16<\theta\), so
\(g\le X^\delta\le H\), and
\[
n+g\le 2X+2H\le 2X+2X/(\log X)^2\le3X
\]
eventually, so the pointwise comparison and shifted Shiu interval stay
in the required range. Shiu requires \(H\ge X^\theta\) and only an upper
\(H\le X\), both of which hold; with fixed \(\theta\) its permitted
range is unaffected. Moreover \(H\le X/(\log X)^2\le X\) ensures the
shifted interval start is at most \(O(X)\) and the same argument as
before applies. This is an enlarged explicit upper range for the theorem,
not merely a normalization to be imposed on an arbitrary \(H\).

## Exact constants

With \(\eta=M_\theta\),
\[
c_\theta=\frac{\eta^2}{2}
=\begin{cases}
\theta^2/32,&0<\theta\le1/5,\\
1/800,&1/5<\theta<1/2.
\end{cases}
\]
The pointwise bound still gives
\(0\le d_2^\sharp(n)\le\eta^{-1}d_2(n)\), once
\(\log X\ge1/\eta\), and hence
\(d_2(n)d_2(n+g)\ge\eta^2 d_2^\sharp(n)d_2^\sharp(n+g)\).
Using the model theorem with relative error at most \(1/2\) gives the
stated exact constant. The absorption of the absolute \(O(\kappa)\)
constant is unchanged (choose \(\kappa_0\) with
\(C_{\rm abs}\kappa_0\le1/2\)).

Finally, Corollary 1.3 follows unchanged by taking the maximum over
\(g\le X^\delta\) in Corollary 1.2 and applying Gronwall:
\(\max_{g\le G}\sigma_{-1}(g)=(e^\gamma+o(1))\log\log G\) with
\(G=X^\delta\). No new input or gap appears.
