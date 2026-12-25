# Round 72 audit: Corollary 1.2

**Verdict: ACCEPT (with minor clarifying caveats).** The lower bound and
the value $c(\theta)=\theta^2/4608$ are correct.

## Pointwise bound

For $n\in[X,3X]$ and $m\le R^2$, (1.1) gives
$0\le P_m(\log n)\le 2+\log(3X)/(\eta\log X)$. Indeed, the only possible
positive values are $2$ and $\log n/(\eta\log X)-2$, and the latter is
at most $\log(3X)/(\eta\log X)$. For $X\ge e^2$ and $\eta\le1/20$,
\[
2+\frac{1+\log3/\log X}{\eta}
\le2+\frac{1+2/\log X}{\eta}\le\frac3\eta,
\]
the last inequality being equivalent, in particular, to
$\eta+1/\log X\le1$, which follows from $\eta\le1/20$ and
$1/\log X\le1/2$. Thus
$0\le d_2^\sharp(n)\le(3/\eta)d_2(n)$ for all $n\in[X,3X]$.
The constant is not optimized.

One minor endpoint caveat: from $x<2X$, $H\le X^{1-\theta}$, and
$g\le X^\delta\le X^{1-\theta}$ one gets only
$n+g<2X+2X^{1-\theta}$, which is $\le3X$ once $X^\theta\ge2$.
Thus the assertion $n,n+g\in[X,3X]$ is valid for all sufficiently large
$X$ (threshold depending on $\theta$), which is all the corollary needs.
Alternatively (3.8) also holds up to $4X$ with the same constant.

## Positivity step

Both factors are nonnegative, so on $n\in I$,
\[
d_2(n)d_2(n+g)\ge \frac{\eta^2}{9}\,
d_2^\sharp(n)d_2^\sharp(n+g),
\]
and summing is legitimate. With $\eta=\theta/16$, the factor after applying
Theorem 1.1 with relative error at most $1/2$ is
\[
\frac{\eta^2}{9}\cdot\frac12
=\frac{\eta^2}{18}
=\frac{\theta^2}{4608}.
\]
So the displayed candidate constant is correct.

## Absorption of $O(\kappa)$

This is valid. Theorem 1.1's implied constant in $O(\kappa)$ is absolute;
call it $C_{\rm abs}$. Choose a fixed $\kappa_0>0$ with
$C_{\rm abs}\kappa_0\le1/2$. Then the theorem gives, for all sufficiently
large $X$ (the threshold may depend on $\theta,\kappa_0$),
\[
\sum_I d_2^\sharp(n)d_2^\sharp(n+g)
\ge(1-C_{\rm abs}\kappa_0)\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
\ge\frac12\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.
\]
No uniformity in $\kappa$ is required for this step. The corresponding
$\delta$ is the positive value supplied by Theorem 1.1 at this fixed
$\kappa_0$ (and may depend on $\theta$). The threshold in $X$ may depend
on $\theta,\kappa_0$, which is allowed by the quantifiers.

If “effective” is read strictly, $C_{\rm abs}$ (hence a numerical
$\kappa_0$) can be extracted from the explicit constants in the proof;
the displayed value of $c(\theta)$ itself is already explicit.

## Caveat / scope

The conclusion is only a one-sided lower bound for the true correlation.
It follows merely from nonnegativity and the proved model bound; it gives
no asymptotic or upper bound, and it does not use or restore P215/P216/P222.
There is no remaining mathematical objection to Corollary 1.2.
