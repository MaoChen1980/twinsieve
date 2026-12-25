# Round 78 audit

**Verdict: ACCEPT WITH CORRECTIONS.** The elementary proof and leading
constant are correct, but the displayed theorem needs an error term (or
a slightly smaller constant), and there are two small notation fixes.

## Mathematics

The coprime-harmonic lemma is correct. Indeed Möbius inversion gives
\[
S(Z)=\sum_{n\le Z}\frac{\mu(n)}{n^2}H(Z/n)^2,
\]
and using \(H(y)=\log y+\gamma+O(1/y)\), the convergent sums
\(\sum \mu(n)n^{-2}\) and \(\sum\mu(n)\log^k n/n^2\), and the
\(O(L^2/Z)\) tail gives \(S(Z)=L^2/\zeta(2)+O(L)\).

The CRT count is also correct:
\[
\sum_{n\in I}g_Y(n)g_Y(n+g)
=H\sum_{\substack{a,b\le Y\\(a,b)\mid g}}\frac{(a,b)}{ab}+O(Y^2).
\]
Writing \(a=da',b=db'\) yields
\(T_g(Y)=\sum_{d\mid g}d^{-1}S(Y/d)\). Since \(d\le g\le Y^\rho\),
\(\log(Y/d)\ge(1-\rho)\log Y\), and Lemma 2.1 gives
\[
T_g(Y)\ge\frac{(1-\rho)^2}{\zeta(2)}(\log Y)^2\sigma_{-1}(g)
-C\sigma_{-1}(g)\log Y.
\]
With \(Y=\sqrt H\ge X^{\theta/2}\) and \(Y^2=H\), the error terms
after multiplication by \(H\) are \(O(\sigma_{-1}(g)H\log X+H)=o(H\log^2 X)\);
they are even \(o(\sigma_{-1}(g)H\log^2X)\). The constant
\((1-\rho)^2\theta^2/4\) is correct.

## Mandatory correction: missing remainder in Theorem 1.1

The proof yields
\[
\sum_I d_2(n)d_2(n+g)
\ge (1-\rho)^2\frac{\theta^2}{4}\frac{\sigma_{-1}(g)}{\zeta(2)}
H(\log X)^2 + o\!\left(H(\log X)^2\right),
\tag{*}
\]
because the last two terms in (3.6) are negative. Statement (1.2),
which omits the \(o(H\log^2X)\) term (and all error terms), does not
follow. In particular at \(H=X^\theta\) one has
\(\log Y=\frac\theta2\log X\), so the first term in (*) is exactly
the claimed main term and the negative error makes the proved lower
bound strictly smaller. The abstract (0.1) already includes the
necessary \(o\)-term; Theorem 1.1 and its displayed (1.2) should match
it, or the coefficient should be reduced by a fixed
\(\varepsilon>0\). Equivalently one may write the lower bound with a
factor \(1-o(1)\). The consequence (1.3), the parameter-free (1.4),
and the comparison of constants remain valid with this correction.

The error is uniform in \(g\): the bounds
\(\sigma_{-1}(g)\le 1+\log g\ll\log X\) (the displayed \(\log g\)
alone is undefined at \(g=1\), so use \(1+\log g\)) and
\(\log Y\asymp\log X\) give the required uniformity. Choosing
\(\rho=\rho(X)=1/\log\log X\) is valid directly from these estimates;
the error is \(O(H\log X\log\log X+H)=o(H\log^2X)\).

## Minor correction and scope

There is a malformed tag `\tagon{3.2}` after the CRT count; it should be
`\tag{3.2}`. Otherwise the proof is elementary and unconditional:
it uses only Möbius inversion, CRT, harmonic sums, and
\(g_Y\le d_2\). It uses no MRSTT/P215/P223/P224/P225 input and no
Shiu theorem.

The Andrade–Smith comparison is accurate. Their minorants are
\(d_\ell(n,A)=\sum_{q\mid n,q\le n^A}d_{\ell-1}(q)\), and their
Theorem 1.4/Corollary 1.5 concern long sums for fixed shifts; the
present result is the uniform short-interval (indeed all-window)
fixed-cutoff analogue. The statement that the method is only a
one-sided lower bound, and the explanation of why \(Y=H^{1/2}\) is the
natural cutoff for this elementary error \(O(Y^2)\), are also correct.
