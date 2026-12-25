# Short-interval lower bounds for all fixed-order shifted divisor correlations

**Mao Chen** (Twinsieve Working Group; software project: <https://github.com/MaoChen1980/twinsieve>)

**Status:** unreviewed research note, 2026-12-25 (Round 83). Unconditional lower bounds for all fixed \(k,\ell\ge2\), all shifts \(g\ge1\). No unproved hypothesis. It does not prove any asymptotic formula or the twin prime conjecture.

## Abstract

Let \(d_k\) denote the \(k\)-fold divisor function. For every fixed
\(k,\ell\ge2\) and \(0<\theta<1\), we prove that for all sufficiently
large \(X\), all
\[
 X^\theta\le H\le X,
\]
all \(x\in[X,2X]\), and every integer \(g\ge1\),
\[
 \sum_{x<n\le x+H}d_k(n)d_\ell(n+g)
 \ge
 c_{k,\ell}\,\theta^{k+\ell-2}
 H(\log X)^{k+\ell-2}(1-o(1)),
 \tag{0.1}
\]
where
\[
 c_{k,\ell}:=\frac1{2^{k+\ell-2}(k-1)!(\ell-1)!}
 \prod_p\Bigl(1-r_{p,k}r_{p,\ell}\Bigr)>0,
 \qquad
 r_{p,k}:=1-\Bigl(1-\frac1p\Bigr)^{k-1}.
 \tag{0.2}
\]
For \(g=1\) the constant is an exact leading constant for the
truncated minorant. The proof combines truncated convolution minorants,
CRT, Möbius inversion, Selberg–Delange asymptotics and absolute
convergence of an Euler product. The case \(k=\ell=2\) recovers the
sharp limiting constant of P227; \(k=3,\ell=2\) and \(k=\ell=3\)
improve P229 and P230.

## 1. Statement and minorants

For \(k\ge2\) and \(Y\ge1\), define
\[
 g_{k,Y}(n):=\sum_{\substack{d\mid n\\d\le Y}}d_{k-1}(d).
 \tag{1.1}
\]
Since \(d_k=1*d_{k-1}\),
\[
 0\le g_{k,Y}(n)\le\sum_{d\mid n}d_{k-1}(d)=d_k(n).
 \tag{1.2}
\]

**Theorem 1.1.** Let \(k,\ell\ge2\) be fixed and let
\(0<\theta<1\). Then for all sufficiently large \(X\), all
\(X^\theta\le H\le X\), all \(x\in[X,2X]\) and all integers \(g\ge1\),
\[
 \sum_{x<n\le x+H}d_k(n)d_\ell(n+g)
 \ge c_{k,\ell}\theta^{k+\ell-2}
 H(\log X)^{k+\ell-2}
 -o\!\left(H(\log X)^{k+\ell-2}\right),
 \tag{1.3}
\]
with \(c_{k,\ell}\) as in (0.2).

In particular (0.1) holds. The result is uniform in \(x,H\) and
\(g\ge1\).

## 2. Weighted coprime sums

For \(k\ge2\) put
\[
 A_k(Y):=\sum_{a\le Y}\frac{d_{k-1}(a)}a.
 \tag{2.1}
\]
Then
\[
 A_k(Y)=\frac{(\log Y)^{k-1}}{(k-1)!}+O_k\bigl((\log Y)^{k-2}\bigr).
 \tag{2.2}
\]
For squarefree \(d\) put
\[
 A_{d,k}(Y):=\sum_{\substack{a\le Y\\d\mid a}}\frac{d_{k-1}(a)}a,
 \qquad
 c_{d,k}:=\prod_{p\mid d}r_{p,k}.
 \tag{2.3}
\]

**Lemma 2.1.** For each fixed squarefree \(d\),
\[
 A_{d,k}(Y)=\frac{c_{d,k}}{(k-1)!}(\log Y)^{k-1}
 +O_{d,k}\bigl((\log Y)^{k-2}\bigr).
 \tag{2.4}
\]

*Proof.* The Dirichlet series
\(\sum_{d\mid n}d_{k-1}(n)n^{-s}\) equals
\[
 \zeta(s)^{k-1}\prod_{p\mid d}
 \Bigl(1-(1-p^{-s})^{k-1}\Bigr).
\]
At \(s=1\) the product is \(c_{d,k}\). The standard Selberg–Delange
theorem for \(\zeta(s)^{k-1}\) and partial summation give (2.4). \(\square\)

For squarefree \(d\), using
\[
 \frac{d_{k-1}(pm)}{d_{k-1}(m)}
 =\frac{a+k-1}{a+1}\le k-1
 \quad\text{if }p^a\parallel m,
 \tag{2.5}
\]
we obtain
\[
 A_{d,k}(Y)\le\frac{(k-1)^{\omega(d)}}d\,A_k(Y).
 \tag{2.6}
\]

Define
\[
 S_{k,\ell}(Y):=
 \sum_{\substack{a,b\le Y\\(a,b)=1}}
 \frac{d_{k-1}(a)d_{\ell-1}(b)}{ab}.
 \tag{2.7}
\]
By Möbius inversion,
\[
 S_{k,\ell}(Y)=\sum_{d\le Y}\mu(d)A_{d,k}(Y)A_{d,\ell}(Y).
 \tag{2.8}
\]

**Lemma 2.2.** Uniformly as \(Y\to\infty\),
\[
 S_{k,\ell}(Y)=
 C_{k,\ell}\,A_k(Y)A_\ell(Y)(1+o(1)),
 \qquad
 C_{k,\ell}:=\prod_p(1-r_{p,k}r_{p,\ell})>0.
 \tag{2.9}
\]

*Proof.* Fix \(D\). By (2.4),
\[
 \sum_{d\le D}\mu(d)A_{d,k}(Y)A_{d,\ell}(Y)
 =
 \Bigl(\sum_{d\le D}\mu(d)c_{d,k}c_{d,\ell}\Bigr)
 A_k(Y)A_\ell(Y)(1+o_D(1)).
\]
For the tail, (2.6) gives
\[
 \Bigl|\sum_{d>D}\mu(d)A_{d,k}(Y)A_{d,\ell}(Y)\Bigr|
 \le A_k(Y)A_\ell(Y)
 \sum_{d>D}\frac{\mu^2(d)((k-1)(\ell-1))^{\omega(d)}}{d^2}.
\]
The last series converges, since its full Euler product is
\(\prod_p(1+(k-1)(\ell-1)/p^2)<\infty\). Given any \(\varepsilon>0\),
first choose \(D\) so large that this tail and the tail of the
\(c_{d,k}c_{d,\ell}\)-series are below \(\varepsilon\), and then let
\(Y\to\infty\). Since \(\varepsilon>0\) is arbitrary, the coefficient tends to
\[
 \sum_{d\ge1}\mu(d)c_{d,k}c_{d,\ell}
 =\prod_p(1-r_{p,k}r_{p,\ell})=C_{k,\ell}.
\]
Because \(r_{p,k}\le(k-1)/p\) and \(\sum_pp^{-2}<\infty\), the product
converges absolutely and is strictly positive (each factor is nonzero).
\(\square\)

## 3. Proof of Theorem 1.1

Let \(I=(x,x+H]\) and \(Y=\sqrt H\). By (1.2) and CRT,
\[
 \begin{aligned}
 \sum_{n\in I}d_k(n)d_\ell(n+g)
 &\ge\sum_{n\in I}g_{k,Y}(n)g_{\ell,Y}(n+g)\\
 &=H\sum_{\substack{a,b\le Y\\(a,b)\mid g}}
 \frac{(a,b)}{ab}d_{k-1}(a)d_{\ell-1}(b)
 +O_{k,\ell}\Bigl(\sum_{a,b\le Y}d_{k-1}(a)d_{\ell-1}(b)\Bigr).
 \end{aligned}
 \tag{3.1}
\]
The error is
\(O_{k,\ell}(Y^2(\log Y)^{k+\ell-4})=o_{k,\ell}(Y^2(\log Y)^{k+\ell-2})\).
The main sum contains every coprime pair \((a,b)=1\), so
\[
 \sum_{n\in I}d_k(n)d_\ell(n+g)
 \ge H S_{k,\ell}(Y)-O_{k,\ell}(Y^2(\log X)^{k+\ell-4}).
 \tag{3.2}
\]
By Lemma 2.2 and (2.2),
\[
 S_{k,\ell}(Y)=
 \frac{C_{k,\ell}}{(k-1)!(\ell-1)!}(\log Y)^{k+\ell-2}(1+o(1)).
 \tag{3.3}
\]
Since \(Y\ge X^{\theta/2}\), we have
\(\log Y\ge\frac\theta2\log X\). Inserting (3.3) into (3.2) gives
(1.3). \(\square\)

## 4. Corollaries and comparison

1. For \(k=\ell=2\), \(r_{p,2}=1/p\) and
   \(C_{2,2}=1/\zeta(2)\), so
   \(c_{2,2}\theta^2=\theta^2/(4\zeta(2))\), matching the limiting
   constant of P227.
2. For \(k=3,\ell=2\), the constant is
   \(c_{3,2}=\frac1{16}C_{3,2}\) with
   \(C_{3,2}=\prod_p(1-(2/p-1/p^2)/p)\), improving P229's
   \(1/200\).
3. For \(k=\ell=3\), \(c_{3,3}=C_{3,3}/64\), improving P230's
   \(1/640\); at \(g=1\) this equals the exact minorant constant
   of P231.
4. The lower bound (1.3) is one-sided. It gives no upper bound and no
   asymptotic formula for true \(d_kd_\ell\)-correlations, and does not
   imply any twin-prime statement.
5. Long-range minorant lower bounds for general \(k,\ell\) were given by
   Andrade–Smith [AS]; the present statement is the uniform
   short-interval version for every \(g\ge1\).

## References

- [AS] J. C. Andrade and K. Smith, *The additive divisor problem and minorants of divisor functions*, arXiv:1903.01566.
- [P227] Twinsieve project, `docs/papers/short-interval-additive-divisor-minorant.md`.
- [P229] Twinsieve project, `docs/papers/short-interval-higher-divisor-minorant.md`.
- [P230/P231] Twinsieve project, `docs/papers/short-interval-triple-divisor-lower-bound.md`.
