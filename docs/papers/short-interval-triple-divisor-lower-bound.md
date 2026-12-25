# Short-interval lower bounds for \(d_3(n)d_3(n+g)\) by a weighted minorant and Möbius inversion

**Mao Chen** (Twinsieve Working Group; software project: <https://github.com/MaoChen1980/twinsieve>)

**Status:** unreviewed research note, 2026-12-25 (Round 81). Unconditional lower bound for true divisor functions. It does not prove or disprove the twin prime conjecture, and does not solve the \(d_3d_3\) additive divisor problem.

## Abstract

Let \(d_3(n)=\sum_{abc=n}1\). For every fixed \(0<\theta<1\), we prove that
for all sufficiently large \(X\), all
\[
 X^\theta\le H\le X,
\]
all \(x\in[X,2X]\), and all integers \(g\ge1\),
\[
 \sum_{x<n\le x+H}d_3(n)d_3(n+g)
 \ge \left(\frac{\theta^4}{640}-o(1)\right)H(\log X)^4.
 \tag{0.1}
\]
The proof uses the truncated convolution minorants
\[
 g_{3,Y}(n):=\sum_{\substack{d\mid n\\d\le Y}}d_2(d)\le d_3(n),
\]
CRT, Möbius inversion for the coprime weighted divisor sum, and the
Selberg–Delange asymptotics for \(\sum_{n\le Z,d\mid n}d_2(n)/n\).
The constant \(1/640\) is explicit and not optimized.
For the fixed shift \(g=1\), the Möbius computation is two-sided and
improves the constant to \(C_3\theta^4/64>9\theta^4/3200\), where
\(C_3=\prod_p(1-(2/p-1/p^2)^2)\).

## 1. Statement

Recall \(d_3(n)=\sum_{d\mid n}d_2(d)\). For \(Y\ge1\), define
\[
 g_{3,Y}(n):=\sum_{\substack{d\mid n\\d\le Y}}d_2(d).
\]
Then \(0\le g_{3,Y}(n)\le d_3(n)\).

**Theorem 1.1.** Fix \(0<\theta<1\). Then for every sufficiently large
\(X\), every \(H\) satisfying
\[
 X^\theta\le H\le X,
\]
every \(x\in[X,2X]\), and every integer \(g\ge1\),
\[
 \sum_{x<n\le x+H}d_3(n)d_3(n+g)
 \ge \frac{\theta^4}{640}\,H(\log X)^4
 -O_\theta\!\left(H(\log X)^3\right).
 \tag{1.1}
\]

The result is uniform in \(x,H\), and \(g\ge1\) is unrestricted.
No unproved conjecture is used.

## 2. The weighted coprime sum

For \(Y\ge2\), put
\[
 A(Y):=\sum_{a\le Y}\frac{d_2(a)}a,\qquad
 S(Y):=\sum_{\substack{a,b\le Y\\(a,b)=1}}
       \frac{d_2(a)d_2(b)}{ab}.
 \tag{2.1}
\]
We first show that \(S(Y)\) has the same order \((\log Y)^4\) as \(A(Y)^2\).

For squarefree \(d\), define
\[
 A_d(Y):=\sum_{\substack{a\le Y\\d\mid a}}\frac{d_2(a)}a,
 \qquad
 r_p:=1-\left(1-\frac1p\right)^2=\frac2p-\frac1{p^2},
 \qquad
 c_d:=\prod_{p\mid d}r_p.
 \tag{2.2}
\]

### 2.1 Selberg–Delange input

The Dirichlet series \(\sum_{d\mid n}d_2(n)n^{-s}\) has Euler product
\[
 \zeta(s)^2\prod_{p\mid d}
 \bigl(1-(1-p^{-s})^2\bigr).
\]
Since the Euler factor at a fixed prime \(p\) is
\(1-(1-p^{-s})^2=r_p+O(p^{-1}.(s-1))\), the standard
Selberg–Delange theorem for a double pole at \(s=1\) and partial
summation give, for each fixed squarefree \(d\),
\[
 A_d(Y)=\frac{c_d}{2}(\log Y)^2+O_d(\log Y),
 \qquad
 A(Y)=\frac12(\log Y)^2+O(\log Y).
 \tag{2.3}
\]
In particular \(A_d(Y)/A(Y)\to c_d\) for fixed \(d\).

### 2.2 Lower bound for \(S(Y)\)

By Möbius inversion,
\[
 S(Y)=\sum_{d\le Y}\mu(d)A_d(Y)^2.
 \tag{2.4}
\]
For squarefree \(d\), the bound \(d_2(pm)\le2d_2(m)\) (if
\(p^a\parallel m\), the ratio is \((a+2)/(a+1)\le3/2<2\)) iterated gives
\[
 A_d(Y)\le\frac{2^{\omega(d)}}d A(Y).
 \tag{2.5}
\]
Consequently the tail of (2.4) satisfies
\[
 \sum_{d>D}\mu^2(d)A_d(Y)^2
 \le A(Y)^2\sum_{d>D}\frac{\mu^2(d)4^{\omega(d)}}{d^2},
 \tag{2.6}
\]
and the last series converges absolutely since
\[
 \sum_{d\ge1}\frac{\mu^2(d)4^{\omega(d)}}{d^2}
 =\prod_p\left(1+\frac4{p^2}\right)<\infty.
 \]
For fixed \(D\), (2.3) gives
\[
 \sum_{d\le D}\mu(d)A_d(Y)^2
 =\left(\sum_{d\le D}\mu(d)c_d^2\right)A(Y)^2(1+o_D(1)).
 \tag{2.7}
\]
Let \(D\to\infty\). The absolutely convergent series
\(\sum_d\mu(d)c_d^2\) equals the Euler product
\[
 C:=\prod_p(1-r_p^2)>0.
 \tag{2.8}
\]
It is positive: already the primes \(2,3,5,7,11,13,17,19,23\) give
\[
 \prod_{p\le23}(1-r_p^2)>0.225,
\]
and the tail is at least
\(1-4\sum_{n>23}n^{-2}>1-\frac4{23}>0.8\).
Thus \(C>0.18\). Choosing first \(D\) large enough in (2.6)–(2.7),
and then \(Y\) large enough, gives
\[
 S(Y)\ge \frac{0.1}{1}\,A(Y)^2
 \quad(Y\ge Y_0),
 \qquad\text{hence}\qquad
 S(Y)\ge \frac1{40}(\log Y)^4-O\bigl((\log Y)^3\bigr).
 \tag{2.9}
\]

## 3. Proof of Theorem 1.1

Let \(I=(x,x+H]\), \(Y:=\sqrt H\). Since \(g_{3,Y}\le d_3\),
\[
 \sum_{n\in I}d_3(n)d_3(n+g)
 \ge\sum_{n\in I}g_{3,Y}(n)g_{3,Y}(n+g).
 \tag{3.1}
\]
For \(a,b\le Y\), the CRT congruence
\(n\equiv0\pmod a,\ n\equiv g\pmod b\) has
\(H(a,b)/(ab)+O(1)\) solutions if \((a,b)\mid g\), and none otherwise.
Hence
\[
 \sum_{n\in I}g_{3,Y}(n)g_{3,Y}(n+g)
 =H\sum_{\substack{a,b\le Y\\(a,b)\mid g}}
       \frac{(a,b)}{ab}d_2(a)d_2(b)
   +O\left(\left(\sum_{a\le Y}d_2(a)\right)^2\right).
 \tag{3.2}
\]
The last error is \(O(Y^2\log^2Y)=O(H(\log X)^2)\). The sum over
\((a,b)\mid g\) contains all coprime pairs, so it is at least \(S(Y)\).
Therefore
\[
 \sum_{n\in I}d_3(n)d_3(n+g)
 \ge H S(Y)-O(H(\log X)^2).
 \tag{3.3}
\]
Using \(Y=\sqrt H\ge X^{\theta/2}\) in (2.9),
\[
 H S(Y)\ge \frac1{40}\left(\frac{\theta}{2}\right)^4
 H(\log X)^4
 =\frac{\theta^4}{640}H(\log X)^4.
 \]
The error \(O(H(\log X)^2)\) is absorbed into
\(O_\theta(H(\log X)^3)\). This proves (1.1). \(\square\)

## 4. Scope

- This is an unconditional lower bound of the expected order
  \(H(\log X)^4\) for \(d_3(n)d_3(n+g)\), uniformly for every
  \(g\ge1\) and all \(x\) in a short interval of any polynomial
  length \(H\ge X^\theta\).
- It is one-sided and the constant is small; no upper bound, no
  asymptotic formula, and no parity-breaking statement are claimed.
- The \(d_3d_3\) additive divisor problem remains open; the method only
  captures the contribution of divisors \(\le\sqrt H\).
- The long-range minorant lower-bound strategy is that of
  Andrade–Smith [AS]; the present short-interval Möbius-unweighted
  uniform version appears to be new, but no priority claim is made.

## 5. Exact leading constant of the fixed-shift minorant (\(g=1\))

For \(g=1\) the coprime condition \((a,b)\mid1\) is exactly
\((a,b)=1\), so the lower-bound main term of §3 equals \(H S(Y)\) and
the Möbius computation gives the true asymptotic of the minorant
correlation. The constant below is the exact leading constant of this
truncated minorant at \(Y=\sqrt H\); it is not claimed to be the sharp
constant for the true \(d_3d_3\) argument (for \(H\asymp X\), the
long-range result [AS, Cor. 1.5] gives a larger constant).

**Theorem 5.1.** Put
\[
 C_3:=\prod_p\left(1-\left(\frac2p-\frac1{p^2}\right)^2\right)>0.18.
 \tag{5.1}
\]
For every fixed \(0<\theta<1\), all sufficiently large \(X\), all
\(X^\theta\le H\le X\) and all \(x\in[X,2X]\),
\[
 \sum_{x<n\le x+H}d_3(n)d_3(n+1)
 \ge \left(\frac{C_3\theta^4}{64}-o(1)\right)H(\log X)^4.
 \tag{5.2}
\]
In particular, using \(C_3>0.18\), the constant \(\theta^4/640\) of
(1.1) can be replaced by \(9\theta^4/3200\) for the fixed shift
\(g=1\).

*Proof.* The argument of §2, keeping both sides, shows
\[
 S(Y)=C_3 A(Y)^2(1+o(1)),\qquad A(Y)=\tfrac12(\log Y)^2+O(\log Y).
 \tag{5.3}
\]
Indeed, for fixed \(D\),
\[
 \Bigl|S(Y)-\sum_{d\le D}\mu(d)A_d(Y)^2\Bigr|
 \le A(Y)^2\sum_{d>D}\frac{\mu^2(d)4^{\omega(d)}}{d^2},
\]
\[
 \sum_{d\le D}\mu(d)A_d(Y)^2
 =\Bigl(\sum_{d\le D}\mu(d)c_d^2\Bigr)A(Y)^2(1+o_D(1)),
\]
and \(\sum_{d\le D}\mu(d)c_d^2\to C_3\) absolutely. For \(g=1\),
(3.2) and (2.4) give
\[
 \sum_{n\in I}g_{3,Y}(n)g_{3,Y}(n+1)
 =H S(Y)+O(Y^2\log^2Y).
\]
Using \(S(Y)\sim C_3/4(\log Y)^4(1+o)\), \(Y=\sqrt H\) and
\(\log Y\ge\frac\theta2\log X\) proves (5.2). \(\square\)

## References

- [AS] J. C. Andrade and K. Smith, *The additive divisor problem and minorants of divisor functions*, arXiv:1903.01566.
- [SD] H. Delange, *Sur des formules de Atle Selberg*, Acta Arith. **19** (1971), 105–146 (standard Selberg–Delange asymptotics for Dirichlet-convolution weights).
- [P229] Twinsieve project, `docs/papers/short-interval-higher-divisor-minorant.md` — the \(d_3d_2\) minorant lower bound.
