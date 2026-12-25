# An elementary short-interval lower bound for additive divisor correlations

**Mao Chen** (Twinsieve Working Group; software project: <https://github.com/MaoChen1980/twinsieve>)

**Status:** unreviewed research note, 2026-12-25 (Round 78). Unconditional, one-sided lower bound for the true divisor function. Does not prove or disprove the twin prime conjecture.

## Abstract

Let \(d_2(n)=\sum_{d\mid n}1\). We prove an elementary, completely unconditional lower bound for the shifted additive divisor correlation in short intervals. For every fixed \(\theta\in(0,1)\) and \(0<\rho<1\), putting
\[
 \delta:=\frac{\theta\rho}{2}
\]
one has, for all sufficiently large \(X\), all
\[
 X^\theta\le H\le X,
\]
all \(x\in[X,2X]\), and all integers \(1\le g\le X^\delta\),
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 \ge (1-\rho)^2\frac{\theta^2}{4}\,
 \frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
 -o\!\left(H(\log X)^2\right).
 \tag{0.1}
\]
Letting \(\rho\to0\) makes the leading constant arbitrarily close to
\(\theta^2/(4\zeta(2))\) in front of \(\sigma_{-1}(g)H(\log X)^2\).
This improves the previous \(\theta^2/16\) constant and extends the allowed
exponent from \(\theta<1/2\) to every \(\theta<1\). The proof uses only the
pointwise minorant
\[
 g_Y(n):=\sum_{\substack{d\mid n\\d\le Y}}1\le d_2(n),
\]
the Chinese remainder theorem, and the elementary coprime-harmonic-sum
estimate
\[
 \sum_{\substack{a,b\le Z\\(a,b)=1}}\frac1{ab}
 =\frac{(\log Z)^2}{\zeta(2)}+O(\log Z).
\]
The method is a short-interval analogue of the minorant lower-bound method
of Andrade–Smith [AS], who treated the long-range problem \(\sum_{n\le x}\).

## 1. Statement

For an integer \(Y\ge1\), define the divisor minorant
\[
 g_Y(n):=\sum_{\substack{d\mid n\\d\le Y}}1.
 \tag{1.1}
\]
Clearly \(0\le g_Y(n)\le d_2(n)\) for every \(n\ge1\).

**Theorem 1.1.** Fix \(0<\theta<1\) and \(0<\rho<1\), and put
\[
 \delta:=\frac{\theta\rho}{2}.
\]
Then there is \(X_0=X_0(\theta,\rho)\) such that for every \(X\ge X_0\),
every integer \(H\) with
\[
 X^\theta\le H\le X,
\]
every \(x\in[X,2X]\), and every integer \(1\le g\le X^\delta\), one has
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 \ge (1-\rho)^2\frac{\theta^2}{4}\,
 \frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
 -o\!\left(H(\log X)^2\right).
 \tag{1.2}
\]
The factor \((1-\rho)^2\) can be replaced by \(1-o(1)\) by choosing
\(\rho=\rho(X)\to0\) slowly; then \(\delta=\theta\rho(X)/2\) is a
subpower shift range. For fixed \(\rho>0\), \(\delta\) is a positive
constant depending only on \((\theta,\rho)\).

**Consequence.** For every fixed \(\theta\in(0,1)\),
\[
 \sup_{0<\rho<1}\ \liminf_{X\to\infty}
 \min_{\substack{X^\theta\le H\le X\\x,\;1\le g\le X^{\theta\rho/2}}}
 \frac{\sum_{x<n\le x+H}d_2(n)d_2(n+g)}
      {H(\log X)^2\sigma_{-1}(g)}
 \ge \frac{\theta^2}{4\zeta(2)}.
 \tag{1.3}
\]

Taking \(\rho=\rho(X)=1/\log\log X\to0\) gives a parameter-free form:
for every fixed \(\theta\in(0,1)\), for all sufficiently large \(X\),
all \(X^\theta\le H\le X\), all \(x\in[X,2X]\) and all
\(1\le g\le X^{\theta/(2\log\log X)}\),
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 \ge (1-o(1))\frac{\theta^2}{4}\,
 \frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.
 \tag{1.4}
\]

## 2. The coprime harmonic sum

For \(Z\ge2\), put
\[
 S(Z):=\sum_{\substack{a,b\le Z\\(a,b)=1}}\frac1{ab},
 \qquad L:=\log Z.
 \tag{2.1}
\]

**Lemma 2.1.** There is an absolute constant \(C>0\) such that
\[
 S(Z)=\frac1{\zeta(2)}L^2+O(L).
 \tag{2.2}
\]

*Proof.* Let \(\mathcal H(M):=\sum_{m\le M}1/m\). By Möbius inversion,
\[
 S(Z)=\sum_{n\le Z}\frac{\mu(n)}{n^2}\mathcal H\bigl(Z/n\bigr)^2.
\]
Using \(\mathcal H(y)=\log y+\gamma+O(1/y)\) and
\(\sum_{n\ge1}\mu(n)n^{-2}=1/\zeta(2)\), together with absolute convergence of
\(\sum_{n\ge1}\mu(n)(\log n)n^{-2}\), gives
\[
 S(Z)=\sum_{n\ge1}\frac{\mu(n)}{n^2}
   (L+\gamma-\log n)^2+O(L)
 =L^2\sum_{n\ge1}\frac{\mu(n)}{n^2}+O(L)
 =\frac{L^2}{\zeta(2)}+O(L).
\]
The extension of the finite sum to \(n\ge1\) costs
\(O(\sum_{n>Z}(\log n)^2/n^2)=O(L^2/Z)\). \(\square\)

## 3. The short-interval minorant correlation

Let \(I=(x,x+H]\), \(x\in[X,2X]\), and take
\[
 Y:=\sqrt H.
 \tag{3.1}
\]
Since \(H\ge X^\theta\), \(\log Y\ge\frac\theta2\log X\). Also
\(g\le X^\delta=X^{\theta\rho/2}\le Y^\rho\).

By CRT, for \(a,b\le Y\) the congruence
\(n\equiv0\pmod a,\ n\equiv g\pmod b\) is solvable if and only if
\((a,b)\mid g\); in that case it has
\[
 H\frac{(a,b)}{ab}+O(1)
 \tag{3.2}
\]
solutions in \(I\). Hence
\[
 \sum_{n\in I}g_Y(n)g_Y(n+g)
 =H\sum_{\substack{a,b\le Y\\(a,b)\mid g}}\frac{(a,b)}{ab}
 +O(Y^2).
 \tag{3.3}
\]
Write the double sum as
\[
 T_g(Y):=\sum_{\substack{a,b\le Y\\(a,b)\mid g}}\frac{(a,b)}{ab}
 =\sum_{d\mid g}\frac1d
   \sum_{\substack{a',b'\le Y/d\\(a',b')=1}}\frac1{a'b'}
 =\sum_{d\mid g}\frac1d S(Y/d).
 \tag{3.4}
\]
For \(d\mid g\) we have \(d\le g\le Y^\rho\), so
\(\log(Y/d)\ge(1-\rho)\log Y\). Lemma 2.1 therefore yields
\[
 \begin{aligned}
 T_g(Y)
 &\ge \frac1{\zeta(2)}\sum_{d\mid g}\frac{(\log(Y/d))^2}{d}
     -C\sum_{d\mid g}\frac{\log(Y/d)}d\\
 &\ge \frac{(1-\rho)^2}{\zeta(2)}(\log Y)^2\sigma_{-1}(g)
     -C\sigma_{-1}(g)\log Y.
 \end{aligned}
 \tag{3.5}
\]
The estimate \(g_Y(n)\le d_2(n)\) and (3.3) now give
\[
 \sum_{I}d_2(n)d_2(n+g)
 \ge \frac{(1-\rho)^2}{\zeta(2)}
   (\log Y)^2\sigma_{-1}(g)H
 -C\sigma_{-1}(g)H\log Y-C H.
 \tag{3.6}
\]
Here we used \(Y^2=H\). Since
\[
 \log Y=\tfrac12\log H\ge\tfrac\theta2\log X,
 \qquad
 \sigma_{-1}(g)\le\prod_{p\mid g}\frac1{1-1/p}\ll1+\log g\ll\log X,
\]
the last two terms are \(o(H(\log X)^2)\), uniformly in
\(x,g,H\). This proves (1.2).

## 4. Comparison with previous bounds and literature

1. The earlier model-based lower bound P224 gave
   \(c=\theta^2/16\) in front of
   \(\sigma_{-1}(g)/\zeta(2)\,H(\log X)^2\) for \(\theta<1/2\). The minorant
   argument above gives \((1-\rho)^2\theta^2/4\), i.e. up to four times
   the constant, and allows every fixed \(\theta\in(0,1)\). It is also
   elementary: no MRSTT approximant or second-moment input is needed.
2. Andrade–Smith [AS] study the long-range sums \(\sum_{n\le x}\) and use
   the minorants \(d_k(n,A)=\sum_{m\mid n,m\le n^A}d_{k-1}(m)\); in
   particular their Corollary 1.5 yields full-range lower bounds. The
   present theorem concerns arbitrary short intervals and uniform
   polynomial shift ranges, and uses the fixed-cutoff minorant \(g_Y\).
3. The bound is only one-sided. It gives no upper bound and no asymptotic
   equality; it does not approach the twin-prime problem.
4. The constant \(\theta^2/4\) is the natural limit of the cutoff
   argument: the mean of \(g_Y\) is about \(\log Y=\frac12\log X\), so
   its square gives \(1/4\); taking \(Y>H^{1/2}\) causes a CRT error
   \(Y^2\gg H\), which would dominate the main term.

## References

- [AS] J. C. Andrade and K. Smith, *The additive divisor problem and minorants of divisor functions*, arXiv:1903.01566; in particular Theorem 1.4 and Corollary 1.5 for the long-range minorant method.
