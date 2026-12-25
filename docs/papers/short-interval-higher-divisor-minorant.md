# A short-interval lower bound for \(d_3(n)d_2(n+g)\) by a coprime-weighted minorant

**Mao Chen** (Twinsieve Working Group; software project: <https://github.com/MaoChen1980/twinsieve>)

**Status:** unreviewed research note, 2026-12-25 (Round 80). Unconditional lower bound for true higher divisor functions; no unproved hypothesis. Not a proof of the twin prime conjecture.

## Abstract

Let \(d_j\) be the \(j\)-fold divisor function. For every fixed
\(0<\theta<1\), the truncated-convolution minorant
\[
 g_{3,Y}(n):=\sum_{\substack{d\mid n\\d\le Y}}d_2(d)
 \le d_3(n)
\]
together with \(g_{2,Y}(n)=\sum_{d\mid n,d\le Y}1\le d_2(n)\) yields a
uniform short-interval lower bound for \(d_3(n)d_2(n+g)\). We prove:
for all sufficiently large \(X\), all
\[
 X^\theta\le H\le X,
\]
all \(x\in[X,2X]\), and **every** integer \(g\ge1\),
\[
 \sum_{x<n\le x+H}d_3(n)d_2(n+g)
 \ge \left(\frac{\theta^3}{200}-o(1)\right)
 H(\log X)^3.
 \tag{0.1}
\]
The proof uses the Chinese remainder theorem and the elementary
coprime-weighted sum. The absolute constant follows from
\(1-2\sum_p p^{-2}>0.08\). No exceptional set in \(x\) is needed.

## 1. The minorants and the theorem

For \(k\ge2\) and \(Y\ge1\), put
\[
 g_{k,Y}(n):=\sum_{\substack{d\mid n\\d\le Y}}d_{k-1}(d).
 \tag{1.1}
\]
Since \(d_k=1*d_{k-1}\),
\[
 g_{k,Y}(n)\le\sum_{d\mid n}d_{k-1}(d)=d_k(n),
 \qquad g_{k,Y}(n)\ge0.
 \tag{1.2}
\]
In particular \(g_{3,Y}(n)=\sum_{d|n,d\le Y}d_2(d)\) and
\(g_{2,Y}(n)=\sum_{d|n,d\le Y}1\).

**Theorem 1.1.** Fix \(0<\theta<1\). Then for every sufficiently large
\(X\), every \(H\) with
\[
 X^\theta\le H\le X,
\]
every \(x\in[X,2X]\), and every integer \(g\ge1\),
\[
 \sum_{x<n\le x+H}d_3(n)d_2(n+g)
 \ge \frac{\theta^3}{200}\,H(\log X)^3-O_\theta\!\left(H(\log X)^2\right).
 \tag{1.3}
\]
In particular the stronger asymptotic-lower-bound form (0.1) holds.

No upper bound in \(g\) is required and no exceptional set in \(x\) is
needed. The constant is not optimized.

## 2. Weighted coprime sum

Put, for \(Y\ge2\),
\[
 A(Y):=\sum_{a\le Y}\frac{d_2(a)}{a},\qquad
 B(Y):=\sum_{b\le Y}\frac1b,
\]
and
\[
 S(Y):=\sum_{\substack{a,b\le Y\\(a,b)=1}}\frac{d_2(a)}{ab}.
 \tag{2.1}
\]

**Lemma 2.1.** One has \(S(Y)\ge(0.08+o(1))A(Y)B(Y)\).

*Proof.* Let \(A_p(Y)=\sum_{a\le Y,p\mid a}d_2(a)/a\) and
\(B_p(Y)=\sum_{b\le Y,p\mid b}1/b\). The union-bound inequality
\(1_{(a,b)=1}\ge1-\sum_{p\mid a,\ p\mid b}1\) gives
\[
 S(Y)\ge A(Y)B(Y)-\sum_{p\le Y}A_p(Y)B_p(Y).
 \tag{2.2}
\]
For \(b=pm\le Y\),
\(B_p(Y)=\frac1p\sum_{m\le Y/p}1/m\le B(Y)/p\). For \(a=pm\le Y\),
\(d_2(pm)\le2d_2(m)\) (write \(p^e\parallel m\) and use
\((e+2)/(e+1)\le2\)), hence
\[
 A_p(Y)=\sum_{m\le Y/p}\frac{d_2(pm)}{pm}
 \le\frac2p\sum_{m\le Y/p}\frac{d_2(m)}m
 \le\frac2p A(Y).
 \tag{2.3}
\]
Therefore
\[
 \sum_{p\le Y}A_p(Y)B_p(Y)
 \le2A(Y)B(Y)\sum_{p\le Y}\frac1{p^2}.
 \tag{2.4}
\]
The prime-zeta value is
\(\sum_p p^{-2}=0.4522474\dots<0.46\); the bound <0.46 follows also from
the standard Möbius-series representation
\(P(2)=\sum_{k\ge1}\frac{\mu(k)}k\log\zeta(2k)\).
Thus \(1-2\sum_pp^{-2}>0.08\), proving the lemma. \(\square\)

We also use the elementary estimates
\[
 A(Y)=\frac12(\log Y)^2+O(\log Y),\qquad
 B(Y)=\log Y+O(1).
 \tag{2.5}
\]
Indeed, \(\sum_{n\le Y}d_2(n)/n=\sum_{ab\le Y}1/(ab)\), and the usual
hyperbola summation gives (2.5).

## 3. Proof of Theorem 1.1

Let \(I=(x,x+H]\), \(Y:=\sqrt H\), and \(g\ge1\). By (1.2),
\[
 \sum_{n\in I}d_3(n)d_2(n+g)
 \ge\sum_{n\in I}g_{3,Y}(n)g_{2,Y}(n+g).
 \tag{3.1}
\]
Expand the two divisor sums. For \(a,b\le Y\), the congruence
\(n\equiv0\pmod a,\ n\equiv g\pmod b\) is solvable iff \((a,b)\mid g\);
then it has \(H(a,b)/(ab)+O(1)\) solutions in \(I\). Hence
\[
 \begin{aligned}
 \sum_{n\in I}g_{3,Y}(n)g_{2,Y}(n+g)
 &=H\sum_{\substack{a,b\le Y\\(a,b)\mid g}}\frac{(a,b)}{ab}d_2(a)
   +O\left(\sum_{a,b\le Y}d_2(a)\right)\\
 &\ge H\,S(Y)+O\bigl(Y^2\log Y\bigr),
 \end{aligned}
 \tag{3.2}
\]
because \((a,b)=1\Rightarrow(a,b)\mid g\), and
\(\sum_{a\le Y}d_2(a)\ll Y\log Y\). By Lemma 2.1 and (2.5),
\[
 S(Y)\ge (0.04+o(1))(\log Y)^3.
 \tag{3.3}
\]
Since \(Y=\sqrt H\ge X^{\theta/2}\), we have \(\log Y\ge\frac\theta2\log X\).
Also \(Y^2\log Y=H\log Y\). Therefore
\[
 \sum_{n\in I}d_3(n)d_2(n+g)
 \ge \left(0.04\frac{\theta^3}{8}-o(1)\right)H(\log X)^3
 =\left(\frac{\theta^3}{200}-o(1)\right)H(\log X)^3.
\]
This proves (1.3); the explicit \(O_\theta(H(\log X)^2)\) remainder in
(1.3) absorbs the \(O(S)\)-loss from \(A(Y)\) and \(O(H\log Y)\). \(\square\)

## 4. Scope and comparison

- This is a genuine lower bound for \(d_3(n)d_2(n+g)\), with the exact
  expected order \(H(\log X)^3\), for every fixed polynomial short
  interval and **all** shifts \(g\ge1\), all \(x\in[X,2X]\).
- It uses no Gowers norm, no \(d_2^\sharp\) model, no P215/P216/P222,
  and no unproved conjecture.
- It is only a lower bound with a small constant; it gives no upper
  bound and no asymptotic equality. It does not solve the additive
  divisor problem for \(d_3d_3\), nor the twin prime conjecture.
- For long ranges, lower bounds for higher divisor correlations via
  minorants were obtained by Andrade–Smith [AS]. The present result is
  a short-interval, shift-uniform version with an explicit elementary
  constant.

## References

- [AS] J. C. Andrade and K. Smith, *The additive divisor problem and minorants of divisor functions*, arXiv:1903.01566 — long-range minorants \(d_k(n,A)\) and lower bounds for additive divisor correlations.
- [P227] Twinsieve project, `docs/papers/short-interval-additive-divisor-minorant.md` — the \(d_2d_2\) minorant argument.
