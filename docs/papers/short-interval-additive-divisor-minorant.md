# An elementary short-interval lower bound for additive divisor correlations

**Mao Chen** (Twinsieve Working Group; software project: <https://github.com/MaoChen1980/twinsieve>)

**Status:** unreviewed research note, 2026-12-25 (Rounds 78–79; corrected in Round 88). Unconditional short-interval lower bound for the true divisor function, plus a two-sided asymptotic in near-full intervals. Does not prove or disprove the twin prime conjecture.

**Erratum (Round 88).** The range \(H\ge X^{1/2+\delta}\) in the previous Theorem 1.2 is not justified. With \(Y=2\sqrt X\), the CRT error in (3.8) is \(O(X)\), and
\[
 \frac{X}{H(\log X)^2}\le \frac{X^{1/2-\delta}}{(\log X)^2},
\]
which grows, rather than decays, as \(X\to\infty\). Thus the old Theorem 1.2 is withdrawn as stated. The corrected result, Theorem 1.2' below, uses the range \(H\ge X/(\log X)^{2-\eta}\); in that range the same error is \(O((\log X)^{-\eta})\).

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

The same divisor-pairing argument (with two different cutoffs) gives a two-sided asymptotic
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 = \frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
 \left(1+O_\eta\!\left(\frac1{(\log X)^\eta}\right)\right)
\]
for every fixed \(0<\eta<1\), all
\(X/(\log X)^{2-\eta}\le H\le X\), every \(x\in[X,2X]\) and every
\(1\le g\le X\). This is a near-full-interval statement. It does not cover
\(H=X^{1/2+\delta}\) with fixed \(\delta>0\), and the former claim in that
range is withdrawn.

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

**Theorem 1.2' (corrected near-full-interval asymptotic).**
For every fixed \(0<\eta<1\), all sufficiently large \(X\), all
\(x\in[X,2X]\), all
\[
 \frac{X}{(\log X)^{2-\eta}}\le H\le X,
\]
and all integers \(1\le g\le X\),
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 = \frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
 \left(1+O_\eta\!\left(\frac1{(\log X)^\eta}\right)\right).
 \tag{1.5'}
\]
The implied constant is independent of \(x,H,g\). This is an asymptotic
formula for the true shifted correlation, but only for intervals of length
at least \(X/(\log X)^{2-\eta}\). It does not assert anything for
\(H=X^{1/2+\delta}\) with fixed \(\delta>0\).

## 2. The coprime harmonic sum

For \(Z\ge1\), put
\[
 S(Z):=\sum_{\substack{a,b\le Z\\(a,b)=1}}\frac1{ab},
 \qquad L:=\log Z.
 \tag{2.1}
\]

**Lemma 2.1.** There is an absolute constant \(C>0\) such that
\[
 S(Z)=\frac1{\zeta(2)}L^2+O(1+L).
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

### 3.1 Proof of the corrected theorem (Theorem 1.2')

Set
\[
 D_-:=\sqrt X,\qquad D_+:=2\sqrt X.
 \tag{3.7}
\]
For \(n\in I=(x,x+H]\) with \(x\ge X\), both \(n\) and \(n+g\) exceed
\(X\), so every divisor \(d\le D_-\) of either number is strictly below
its square root. Pairing \(d\) with \(m/d\) shows
\[
 d_2(m)\ge2g_{D_-}(m)\qquad(m=n\text{ or }n+g).
\]
On the other hand, \(n+g\le4X=D_+^2\). Divisors \(d>D_+\) map injectively
to \(m/d\le D_+\), so
\[
 d_2(m)\le2g_{D_+}(m)\qquad(m=n\text{ or }n+g).
\]
Consequently,
\[
 4g_{D_-}(n)g_{D_-}(n+g)
 \le d_2(n)d_2(n+g)
 \le4g_{D_+}(n)g_{D_+}(n+g).
 \tag{3.8}
\]

For \(D\in[D_-,D_+]\) and \(g\le X\), the CRT identity (3.3) gives
\[
 \sum_{I}g_D(n)g_D(n+g)=H\,T_g(D)+O(D^2),
 \qquad
 T_g(D)=\sum_{d\mid g}\frac1d S(D/d).
 \tag{3.9}
\]
The error is \(O(X)\). We evaluate \(T_g(D)\) uniformly in
\(D_-\le D\le D_+\). Put \(L_d:=\log(D/d)\). By (2.2), for \(d\le D\),
\[
 S(D/d)=\frac{L_d^2}{\zeta(2)}+O(1+L_d),
\]
while \(S(D/d)=0\) for \(d>D\). Hence
\[
 T_g(D)=\frac1{\zeta(2)}
 \sum_{\substack{d\mid g\\d\le D}}\frac{L_d^2}{d}
 +O\bigl(\sigma_{-1}(g)(1+\log X)\bigr).
 \tag{3.10}
\]
The sum is at most \((\log D)^2\sigma_{-1}(g)\). Fix an absolute
constant \(C\) such that \(\tau(g)\le\exp(C\log X/\log\log X)\) for
\(g\le X\). For the lower bound, choose \(K>2C\) and put
\(\delta:=K/\log\log X\). If
\(d\le D^\delta\), then \(L_d\ge(1-\delta)\log D\). Moreover,
\[
 \sum_{\substack{d\mid g\\d>D^\delta}}\frac1d
 \le\frac{\tau(g)}{D^\delta}=o(1),
\]
because \(\log D\ge\tfrac12\log X\), \(\log\tau(g)\le
C\log X/\log\log X\), and \(K>2C\). Therefore
\[
\begin{aligned}
 \sum_{\substack{d\mid g\\d\le D}}\frac{L_d^2}{d}
 &\ge(1-\delta)^2(\log D)^2
   \sum_{\substack{d\mid g\\d\le D^\delta}}\frac1d\\
 &=(1-o(1))(\log D)^2\sigma_{-1}(g).
\end{aligned}
\]
Combining the upper and lower bounds, uniformly for
\(D_-\le D\le D_+\) and \(g\le X\),
\[
 T_g(D)=\frac{\sigma_{-1}(g)}{\zeta(2)}(\log D)^2(1+o(1))
 +O\bigl(\sigma_{-1}(g)\log X\bigr).
 \tag{3.11}
\]
Since \(\log D=\tfrac12\log X+O(1)\),
\[
 4(\log D)^2=(\log X)^2(1+O(1/\log X)).
\]
Inserting (3.11) into (3.9), with \(D=D_-\) for the lower bound and
\(D=D_+\) for the upper bound, yields
\[
 \sum_{I}d_2(n)d_2(n+g)
 =\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2(1+o(1))
 +O(X).
\]
Finally, \(H\ge X/(\log X)^{2-\eta}\) implies
\[
 \frac{X}{H(\log X)^2}\le(\log X)^{\eta-2}.
\]
Since \(0<\eta<1\), this is \(O_\eta((\log X)^{-\eta})\). This proves
(1.5'), uniformly in \(g\le X\). \(\square\)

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
3. The short-interval lower bound (1.2) is one-sided. The corrected
   Theorem 1.2' is a two-sided asymptotic, but only for near-full
   intervals \(H\ge X/(\log X)^{2-\eta}\). Neither result approaches the
   twin-prime problem.
4. The constant \(\theta^2/4\) is the natural limit of the minorant
   argument with \(Y=H^{1/2}\): the mean of \(g_Y\) is about
   \(\log Y=\frac12\log X\), so its square gives \(1/4\). Taking
   \(Y>H^{1/2}\) makes the CRT error \(Y^2\) dominate for fixed
   \(H=X^\theta\) with \(\theta<1\). The corrected Theorem 1.2' uses
   the two cutoffs \(D_-=\sqrt X\) and \(D_+=2\sqrt X\), which is
   legitimate only in the near-full range where \(X=o(H(\log X)^2)\).

## References

- [AS] J. C. Andrade and K. Smith, *The additive divisor problem and minorants of divisor functions*, arXiv:1903.01566; in particular Theorem 1.4 and Corollary 1.5 for the long-range minorant method.
