# A Möbius reduction of fourfold divisor correlations to bilinear correlations in arithmetic progressions

**Twinsieve Working Group**

**Status:** unreviewed research note, 2026-12-26. This note proves an exact
structural reduction for fourfold divisor correlations. It does not prove the
twin-prime conjecture and gives no new \(H_1\) bound.

## Abstract

An analytic object arising from the quadratic prime detector of [Q26] is the
fourfold divisor correlation
\[
 S(x)=\sum_n\Phi(n/x)\,
 d_{k_1}(n)d_{k_2}(n)d_{l_1}(n+h)d_{l_2}(n+h),
 \qquad h\ne0,
\]
which is outside the scope of Walsh's theorem [W26] for shifted convolutions
of two divisor functions. We prove an exact reduction: every such fourfold
correlation is a sum over pairs of square moduli of **bilinear** correlations
of Selberg–Delange type multiplicative functions restricted to arithmetic
progressions. The key identity is a Möbius inversion,
\[
 d_{k_1}(n)d_{k_2}(n)=\sum_{m^2\mid n}\mu(m)\,h_{k_1,k_2}(n/m^2),
\]
where \(h_{k_1,k_2}\) is multiplicative with Dirichlet series
\(\zeta(s)^{k_1+k_2}\zeta(2s)G(s)\), \(G\) absolutely convergent for
\(\sigma>1\) and nonzero for \(\sigma>0\). Consequently an arithmetic-progression
uniform Walsh-type theorem for bilinear correlations of this family would
yield the fourfold asymptotic. We also record the precise form of the
remaining gap and verify all identities by exact computation. (The
unrestricted fourfold correlation is one route through the detector; the
squarefree-layer route uses only two-point correlations, see [S26].)

## 1. The object and its role

Fix integers \(k_1,k_2,l_1,l_2\ge1\), a nonzero integer \(h\), and
\(\Phi\in C_c^\infty((0,\infty))\). Put
\[
 S(x)=\sum_{n\ge1}\Phi(n/x)\,
 d_{k_1}(n)d_{k_2}(n)d_{l_1}(n+h)d_{l_2}(n+h).
 \tag{1.1}
\]
Since \(d_k\ge1\) and \(\Phi\) has compact support, \(S(x)\) is a finite sum.
Walsh's theorem [W26, Theorem 1.1] covers only the two-factor case
\(d_k(n)d_l(n+h)\), so (1.1) is not directly accessible from it.

Two remarks on the role of (1.1) in the twin-prime problem, one of which
corrects an earlier formulation. First, if one uses the detector
\(Q_C\) of [Q26] *without* imposing squarefreeness, then
\(Q_C(n)Q_C(n+2)\) does expand into a linear combination of the fourfold
correlations (1.1), one for each quadruple \((k_1,k_2,l_1,l_2)\le C\).
Second — and this is the correction — that unrestricted route is **not**
what the detector framework requires. On the squarefree layer, where
\(Q_C=\mathbf1_{\rm prime}\) holds, products of divisor functions collapse
(\(d_k(n)=k^{\Omega(n)}\) gives \(d_{k_1}d_{k_2}=d_{k_1k_2}\)), and the
twin-prime count reduces to a finite combination of *two-point* correlations
on a rough squarefree layer; see [S26, Theorem 3.1]. Evaluating (1.1) is
therefore one available route, not a necessary step. The present note proves
the exact reduction (4.1) for the unrestricted fourfold correlation, which
remains true in its own right.

Throughout, \(\mu\) is the Möbius function and all sums over \(m,m'\) range
over positive integers.

## 2. The Euler factor of a product of two divisor functions

For \(a\ge0\) and \(k\ge1\) write \(\binom{k+a-1}{a}\) for the usual
binomial coefficient, and for \(x\) in the open unit disc put
\[
 R_{k_1,k_2}(x)=\sum_{a\ge0}\binom{k_1+a-1}{a}\binom{k_2+a-1}{a}x^a.
 \tag{2.1}
\]

**Lemma 2.1.** For all \(k_1,k_2\ge1\),
\[
 R_{k_1,k_2}(x)\,(1-x)^{k_1+k_2}\quad\text{is a polynomial in }x,
 \tag{2.2}
\]
with value \(1\) at \(x=0\).

*Proof.* First,
\[
 \binom{k+a-1}{a}=\frac{(a+1)(a+2)\cdots(a+k-1)}{(k-1)!}
 \tag{2.3}
\]
is a polynomial in \(a\) of degree \(k-1\) (equal to \(1\) when \(k=1\)). Hence
\(P(a):=\binom{k_1+a-1}{a}\binom{k_2+a-1}{a}\) is a polynomial in \(a\) of
degree \(k_1+k_2-2\). It is classical that for any polynomial \(P\) of degree
\(m\), \(\sum_{a\ge0}P(a)x^a=N(x)/(1-x)^{m+1}\) with \(N\) a polynomial;
applying this with \(m=k_1+k_2-2\) gives
\(R_{k_1,k_2}(x)=N(x)/(1-x)^{k_1+k_2-1}\), so multiplying by
\((1-x)^{k_1+k_2}\) yields the polynomial \(N(x)(1-x)\). At \(x=0\) the
series (2.1) begins \(1+\cdots\) and \((1-x)^{k_1+k_2}=1+\cdots\), so the
value is \(1\). \(\square\)

For example, \(R_{2,2}(x)(1-x)^4=1-x^2\) and \(R_{2,3}(x)(1-x)^5=1+x-2x^2\).

**Lemma 2.2.** Let \(g(n)=d_{k_1}(n)d_{k_2}(n)\). Then \(g\) is multiplicative
and its Dirichlet series is
\[
 G(s)=\sum_{n\ge1}\frac{g(n)}{n^s}
     =\prod_pR_{k_1,k_2}(p^{-s}).
 \tag{2.4}
\]
Consequently
\[
 G(s)=\zeta(s)^{k_1+k_2}\,\mathcal G(s),
 \qquad \mathcal G(s)=\prod_pP(p^{-s}),
 \tag{2.5}
\]
where \(P(x)=R_{k_1,k_2}(x)(1-x)^{k_1+k_2}\) is the polynomial of Lemma 2.1
with \(P(0)=1\). The product \(\mathcal G(s)\) converges absolutely for
\(\sigma>1\), is analytic and nonzero for \(\sigma>0\) apart from at most
finitely many possible zeros.

*Proof.* Multiplicativity of \(g\) is clear, and for a prime \(p\)
\(g(p^a)=\binom{k_1+a-1}{a}\binom{k_2+a-1}{a}\), so the Euler factor of \(G\)
is (2.1) with \(x=p^{-s}\). By Lemma 2.1,
\(R_{k_1,k_2}(p^{-s})=P(p^{-s})/(1-p^{-s})^{k_1+k_2}\), and
\((1-p^{-s})^{-(k_1+k_2)}\) is the Euler factor of \(\zeta(s)^{k_1+k_2}\).
Since \(P\) is a polynomial with \(P(0)=1\), we have
\(P(p^{-s})=1+O(p^{-\sigma})\), so \(\prod_pP(p^{-s})\) converges absolutely
for \(\sigma>1\); and \(P(p^{-s})\ne0\) for all but finitely many primes
when \(\sigma>0\), because \(P(x)\to P(0)=1\) as \(x\to0\). \(\square\)

## 3. Möbius inversion

**Proposition 3.1.** Let \(g\) be a multiplicative arithmetic function with
Dirichlet series \(G(s)\), and let \(h\) be the multiplicative function whose
Dirichlet series is \(H(s)=G(s)\zeta(2s)\). Then for every \(n\ge1\),
\[
 g(n)=\sum_{m^2\mid n}\mu(m)\,h(n/m^2).
 \tag{3.1}
\]
Conversely this identity determines \(h\) uniquely.

*Proof.* The right-hand side has Dirichlet series
\[
 \Bigl(\sum_m\frac{\mu(m)}{m^{2s}}\Bigr)H(s)
 =\frac{1}{\zeta(2s)}G(s)\zeta(2s)=G(s),
\]
and both sides are multiplicative, so they agree coefficient by coefficient.
\(\square\)

Applying this to \(g=d_{k_1}d_{k_2}\) gives the promised identity.

**Theorem 3.2.** Put
\[
 h=h_{k_1,k_2},
 \qquad
 \sum_{n\ge1}\frac{h(n)}{n^s}
 =G(s)\zeta(2s)
 =\zeta(s)^{k_1+k_2}\zeta(2s)\,\mathcal G(s),
 \tag{3.2}
\]
with \(G,\mathcal G\) as in Lemma 2.2. Then \(h\) is multiplicative and
\[
 \boxed{\ d_{k_1}(n)d_{k_2}(n)=\sum_{m^2\mid n}\mu(m)\,h(n/m^2)\ }
 \qquad(n\ge1).
 \tag{3.3}
\]

*Proof.* Immediate from Proposition 3.1 and Lemma 2.2. \(\square\)

For instance \(h_{2,2}=d_4\), and (3.3) is the familiar identity
\(\tau(n)^2=\sum_{m^2\mid n}\mu(m)d_4(n/m^2)\).

## 4. The reduction theorem

**Theorem 4.1.** Let \(h=h_{k_1,k_2}\) and \(h'=h_{l_1,l_2}\) be as in
Theorem 3.2. Then for every \(x>0\),
\[
 S(x)=\sum_{m,m'\ge1}\mu(m)\mu(m')
 \sum_{\substack{n\ge1\\ m^2\mid n,\ m'^2\mid(n+h)}}
 \Phi(n/x)\,h(n/m^2)\,h'\bigl((n+h)/m'^2\bigr).
 \tag{4.1}
\]
The inner sum is empty unless \(\gcd(m,m')^2\mid h\); when it is nonempty it
runs over a single arithmetic progression \(n\equiv a\bmod\operatorname{lcm}(m^2,m'^2)\),
and the summand is a product of one value of \(h\) and one of \(h'\).

*Proof.* Insert (3.3) for \(n\) and for \(n+h\) into (1.1) and interchange
the order of summation; all sums are finite because \(\Phi\) has compact
support. The congruence conditions \(n\equiv0\pmod{m^2}\) and
\(n\equiv-h\pmod{m'^2}\) are compatible exactly when
\(\gcd(m^2,m'^2)\mid h\), i.e. \(\gcd(m,m')^2\mid h\), in which case their
solution set is a single class modulo \(\operatorname{lcm}(m^2,m'^2)\).
\(\square\)

## 5. What this buys, and what remains

**Corollary 5.1.** Suppose that for all multiplicative \(f,f'\) whose
Dirichlet series are of the form
\(\zeta(s)^{A}\zeta(2s)\mathcal G_f(s)\) with \(A>0\) and \(\mathcal G_f\)
absolutely convergent for \(\sigma>1\) and nonzero for \(\sigma>0\), the
following arithmetic-progression uniform shifted-correlation estimate holds:
for every fixed \(\theta>0\), every \(q\le x^\theta\), every admissible class
\(a\bmod q\), and every \(\Phi\in C_c^\infty((0,\infty))\),
\[
 \sum_{\substack{n\ge1\\ n\equiv a\bmod q}}
 \Phi(n/x)f(n)f'(n+h)
 =\mathfrak M(q,a)\,x(\log x)^{A+A'-2}\int_0^\infty\Phi
 +O\bigl(x(\log x)^{A+A'-2-\eta}\bigr)
 \tag{5.1}
\]
with \(\eta>0\) independent of the indicated data and with the errors
summable in the quadratic form appearing in (4.1). Then
\[
 S(x)=c_{k_1,k_2,l_1,l_2}\,x(\log x)^{k_1+k_2+l_1+l_2-2}
 \int_0^\infty\Phi+o\bigl(x(\log x)^{k_1+k_2+l_1+l_2-2}\bigr)
 \tag{5.2}
\]
with \(c_{k_1,k_2,l_1,l_2}\) an explicit product of Euler factors determined by
the local densities of the two functions.

The corollary records the shape of a sufficient input. We do **not** prove
(5.1), and we do not prove (5.2); the point of Theorem 4.1 is that the
fourfold problem is exactly the arithmetic-progression uniform bilinear
problem for a specific and explicitly described family of multiplicative
functions.

**Remarks on the gap.**

1. The moduli occurring in (4.1) are squares \(m^2,m'^2\) with
   \(m^2\le x,\ m'^2\le x+h\), and \(\gcd(m,m')^2\mid h\) for the inner sum
   to be nonempty. So the required uniformity is over moduli
   \(\operatorname{lcm}(m^2,m'^2)\ll x^2\) in principle, although the
   compatibility condition and the decay of the summand in \(m,m'\) are
   essential and must be quantified.
2. Each inner sum is a bilinear shifted correlation in an arithmetic
   progression, which is precisely the kind of statement missing from
   [W26]; see the gap analysis in [D26, §5].
3. For the twin-prime application, the correlation actually needed is the
   layer-restricted one, and there the three independent obstructions
   recorded in [D26, §5] (error size, sieve constant, and loss of the exact
   moment cancellation) remain. Thus Theorem 4.1 is a structural reduction of
   the *unrestricted* fourfold correlation and does not by itself yield a
   twin-prime asymptotic.

## 6. Verification

All identities used here were checked by exact rational computation, without
floating point:

* Lemma 2.2 was checked for \((k_1,k_2)\in\{(2,2),(2,3),(3,3),(2,4),(3,4)\}\):
  in each case \(R_{k_1,k_2}(x)(1-x)^{k_1+k_2}\) is a polynomial, namely
  \(1-x^2\), \(1+x-2x^2\), \(1+3x-3x^2-x^3\), \(1+2x-3x^2\) and
  \(1+5x-3x^2-3x^3\).
* Theorem 3.2 was checked on all \(n<2000\) for
  \((k_1,k_2)\in\{(2,2),(2,3),(3,3),(2,4)\}\), with no counterexample; for
  \((2,2)\) it reproduces \(\tau(n)^2=\sum_{m^2\mid n}\mu(m)d_4(n/m^2)\).
* Theorem 4.1 was checked for \((k_1,k_2,l_1,l_2)=(2,3,2,2)\), \(h=3\),
  \(\Phi=\mathbf1_{(0,200]}\): both sides equal \(1\,041\,289\).

## 7. Summary

The fourfold divisor correlations generated by the quadratic prime detector
are exactly sums over square moduli of bilinear correlations, in arithmetic
progressions, of multiplicative functions with Dirichlet series
\(\zeta(s)^A\zeta(2s)\mathcal G(s)\). This converts a four-factor problem
into a two-factor problem with modulus uniformity, and identifies precisely
the analytic statement that is missing. No unconditional asymptotic for (1.1)
is claimed.

## References

- [Q26] Twinsieve Working Group, *A quadratic prime detector in divisor
  functions on every bounded-\(\Omega\) layer*, this repository (2026).
- [D26] Twinsieve Working Group, *Divisor-moment parity detectors: squarefree
  interpolation, prime-power obstruction, and a sieve-constant barrier*,
  this repository (2026).
- [S26] Twinsieve Working Group, *Squarefree collapse: the layer reduction of
  the twin-prime count and the minimum missing input*, this repository (2026).
- [W26] M. N. Walsh, *Shifted convolutions of divisor functions*,
  arXiv:2610.40439v2 (preprint, 2026), Theorem 1.1.
- [S59] A. Selberg, *Note on a paper by L. G. Sathe*, J. Indian Math. Soc.
  **18** (1954), 83--87; H. Delange, *Sur des formules dues à Atle Selberg*,
  Bull. Sci. Math. (2) **82** (1958), 101--102.
