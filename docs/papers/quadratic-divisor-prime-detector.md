# A quadratic prime detector in divisor functions on every bounded-\(\Omega\) layer

**Twinsieve Working Group**

**Status:** unreviewed research note, 2026-12-26. This note records an exact
elementary identity for the prime indicator in terms of the divisor polynomial
\(d_s(n)\). It does not prove the twin-prime conjecture, gives no new \(H_1\)
bound, and does not supply an averaged correlation theorem.

**Correction (2026-12-26).** The pointwise identity (0.1) below is classical:
\([s]d_s(n)=\Lambda(n)/\log n\), the coefficient of \(n^{-s}\) in
\(\log\zeta(s)\), so (0.1) is the elementary identity
\(\mathbf1_{\{n\text{ prime}\}}=-\mu(n)\Lambda(n)/\log n\). The new content of
this note is the layer-restricted algebraic packaging — the interpolation to
\(d_1,\dots,d_C\), the resulting quadratic factorization, and the SOS degree
statement — not the pointwise identity itself. The same remark applies to the
uniqueness statement proved in [U26].

## Abstract

For \(n=\prod_i p_i^{a_i}\) and a complex parameter \(s\), put
\[
 d_s(n):=\prod_i\binom{s+a_i-1}{a_i}.
\]
Then \(d_s(n)\) is a polynomial in \(s\) of degree \(\Omega(n)\), and
\(d_k(n)\) is the usual \(k\)-fold divisor function for integers \(k\ge1\).
We prove the exact identity
\[
 \mathbf 1_{\{n\text{ prime}\}}
 =-d_{-1}(n)\,[s]\,d_s(n)\qquad(n\ge2),
 \tag{0.1}
\]
where \([s]\) denotes the coefficient of \(s\) in the polynomial
\(s\mapsto d_s(n)\). The two factors have arithmetic meanings:
\(d_{-1}(n)=\mu(n)\), while \([s]d_s(n)\) is zero if \(n\) has at least two
distinct prime divisors, and equals \(1/a\) for \(n=p^a\); equivalently
\([s]d_s(n)=\Lambda(n)/\log n\) for \(n\ge2\), the coefficient of \(n^{-s}\)
in \(\log\zeta(s)\).

Consequently, on every layer \(\{n\ge2:\Omega(n)\le C\}\), the prime indicator is a
product of two rational linear combinations of
\(d_1(n),\dots,d_C(n)\), hence a quadratic detector that factorizes as a
product of two affine-linear forms. Its square is a
quartic sum of squares, so the minimal SOS degree of a prime detector on
\(\Omega\le C\) is exactly \(4\) for every \(C\ge2\). This is in contrast with
the minimal degree of a polynomial in the single variable \(\tau(n)\), which
grows with \(C\). For a prime-pair functional, however, the product of the two
quadratic detectors for its two arguments is a \((2,2)\)-correlation involving four
divisor factors as written. On the squarefree layer where the detector is
valid this collapses to a two-point divisor correlation; see §4, where this
distinction is explained and the remaining obstructions are stated.

The detector is also unique: every quadratic polynomial in
\(d_1,\dots,d_C\) that vanishes on all composite \(n\ge2\) with
\(\Omega(n)\le C\) is a scalar multiple of \(Q_C\). This is proved in the
companion note [U26].

## 1. The divisor polynomial and its two distinguished functionals

For \(n=\prod_i p_i^{a_i}\) and \(s\in\mathbb C\), set
\[
 d_s(n):=\prod_i\binom{s+a_i-1}{a_i}
 =\prod_i\frac{s(s+1)\cdots(s+a_i-1)}{a_i!}.
 \tag{1.1}
\]
For \(n\ge2\), this is a polynomial in \(s\) of degree exactly
\(\Omega(n)=\sum_i a_i\), with zero constant term; at positive integers
\(s=k\) it is the usual \(k\)-fold divisor function. Write \(d_1(n)=1\).

Two values of this polynomial are particularly useful:

**Proposition 1.1.** For every \(n\ge1\),
\[
 d_{-1}(n)=\mu(n),
 \tag{1.2}
\]
and
\[
 c_1(n):=[s]\,d_s(n)=
 \begin{cases}
 1/a,&n=p^a\ \text{is a power of one prime},\\
 0,&n\text{ has at least two distinct prime divisors},\\
 0,&n=1.
 \end{cases}
 \tag{1.3}
\]

*Proof.* Since
\[
 \binom{-1+a-1}{a}=\binom{a-2}{a}
 =\begin{cases}
 -1,&a=1,\\
 0,&a\ge2,
 \end{cases}
\]
equation (1.2) is immediate from multiplicativity (it is the familiar identity
\(d_{-1}=\mu\), the Dirichlet series \(\zeta(s)^{-1}\)). For (1.3), note that
\[
 \binom{s+a-1}{a}
 =\frac{s}{a}\prod_{j=1}^{a-1}\left(1+\frac{s}{j}\right).
 \tag{1.4}
\]
If \(n=p^a\), the coefficient of \(s\) is \(1/a\). If \(n\) has at least two
distinct prime divisors, \(d_s(n)\) is divisible by \(s^{\omega(n)}\) with
\(\omega(n)\ge2\), so the coefficient of \(s\) vanishes. \(\square\)

The function \(c_1\) is classical: it is supported on prime powers with
\(c_1(p^a)=1/a\), so its Dirichlet series is
\(\sum_nc_1(n)n^{-s}=\sum_p\sum_a p^{-as}/a=\log\zeta(s)\). Hence
\[
 c_1(n)=[s]d_s(n)=\frac{\Lambda(n)}{\log n}\qquad(n\ge2).
 \tag{1.5a}
\]

**Theorem 1.2 (the global identity).** For every integer \(n\ge2\),
\[
 \boxed{\ \mathbf 1_{\{n\text{ is prime}\}}
 =-d_{-1}(n)\,[s]\,d_s(n).\ }
 \tag{1.5}
\]
By (1.5a) and \(d_{-1}=\mu\), this is the classical identity
\(\mathbf1_{\{n\text{ prime}\}}=-\mu(n)\Lambda(n)/\log n\); the proof below
is included for completeness.

*Proof.* If \(n=p\) is prime, then \(d_{-1}(p)=-1\) and
\([s]d_s(p)=1\), so the right side is \(1\). If \(n=p^a\) with \(a\ge2\),
then \(d_{-1}(n)=\mu(n)=0\). If \(n\) has at least two distinct prime
divisors, then \([s]d_s(n)=0\) by (1.3). Hence the product is zero for every
composite \(n\). \(\square\)

## 2. A quadratic factorization on bounded-\(\Omega\) layers

Fix \(C\ge2\). For \(n\ge2\) with \(\Omega(n)\le C\), the polynomial
\(s\mapsto d_s(n)\) has degree at most \(C\) and vanishes at \(s=0\).
Therefore it is uniquely determined by its values at \(s=1,\dots,C\), and both
functionals in (1.5) are linear combinations of \(d_1(n),\dots,d_C(n)\) with
rational coefficients.

Let us write these linear forms explicitly. Let \(I_C(F)\in\mathbb Q\) denote
the value at \(-1\) of the unique polynomial of degree \(\le C\), vanishing at
\(0\), that interpolates a function \(F\) at \(1,\dots,C\). Then for
\(n\ge2\) with \(\Omega(n)\le C\),
\[
 L_C(n):=I_C(s\mapsto d_s(n))=d_{-1}(n)=\mu(n).
 \tag{2.1}
\]
Its coefficient form is
\[
 L_C(n)=-\binom{C+1}{2}
 +\sum_{j=2}^{C}(-1)^j\binom{C+1}{C-j}d_j(n)
 \qquad(n\ge2,\ \Omega(n)\le C).
 \tag{2.2}
\]
This can be checked by substituting the Lagrange interpolation formula at
\(s=-1\), or directly by evaluating both sides on the polynomials
\(s,\dots,s^C\) and on the actual divisor polynomials.

Let \(\widehat d_s(n)\) be the unique polynomial of degree at most \(C\),
vanishing at \(s=0\), with
\(\widehat d_s(n)=d_j(n)\) at \(s=j\), \(1\le j\le C\). Put
\[
 M_C(n):=[s]\,\widehat d_s(n).
 \tag{2.3}
\]
Then
\[
 M_C(n)=\sum_{j=1}^{C}(-1)^{j-1}\frac1j\binom Cj d_j(n),
 \tag{2.3a}
\]
so \(M_C\) is also a rational linear combination of
\(d_1(n),\dots,d_C(n)\), and
\[
 \boxed{\ \mathbf 1_{\{n\text{ prime}\}}
 =-L_C(n)M_C(n)
 \qquad(1\le\Omega(n)\le C).\ }
 \tag{2.4}
\]
Thus the prime indicator on \(\Omega\le C\) is a **product of two
affine-linear forms** in the \(C\) divisor values.
Arithmetically, the hyperplane \(L_C(n)=0\) contains every non-squarefree
integer in the layer (because \(L_C(n)=\mu(n)\)), while the hyperplane
\(M_C(n)=0\) contains every integer having at least two distinct prime
divisors (because \([s]d_s(n)=0\) there). Their union covers all composite
integers with \(\Omega\le C\); a prime lies on neither hyperplane.

For example, for \(C=3\) one may take
\[
 L_3(n)=4d_2(n)-d_3(n)-6,\qquad
 M_3(n)=3-\frac32d_2(n)+\frac13d_3(n),
 \tag{2.5}
\]
so
\[
 \mathbf 1_{\{n\text{ prime}\}}
 =\frac{(4d_2(n)-d_3(n)-6)(9d_2(n)-2d_3(n)-18)}6
 \qquad(1\le\Omega(n)\le3).
 \tag{2.6}
\]
At a prime \(d_2=2,d_3=3\), giving \((-1)(-6)/6=1\). For \(n=p^2,pq,p^3\)
the product has a zero factor, and it similarly vanishes for the two
profiles with \(\Omega=3\). For \(C=2\),
\[
 \mathbf 1_{\{n\text{ prime}\}}
 =\frac{(d_2(n)-3)(d_2(n)-4)}2
 \qquad(1\le\Omega(n)\le2),
 \tag{2.7}
\]
which is the familiar quadratic detector in \(\tau=d_2\).

The formulas (2.4) are pointwise on \(\Omega\le C\); they are not a finite
global combination of \(d_k\)'s without an \(\Omega\) restriction. The
restriction is exactly what makes the interpolation polynomial
\(\widehat d_s(n)\) agree with \(d_s(n)\): its degree is at most \(C\), and it
vanishes at \(0\).

## 3. Minimal SOS degree is \(4\) for every \(C\ge2\)

Put \(Q_C(n):=-L_C(n)M_C(n)\). By (2.4),
\[
 Q_C(n)\in\{0,1\},\qquad
 Q_C(n)=1\iff n\text{ is prime},
 \qquad(1\le\Omega(n)\le C).
 \tag{3.1}
\]
Consequently
\[
 Q_C(n)^2=Q_C(n)\qquad(1\le\Omega(n)\le C),
 \tag{3.2}
\]
and \(Q_C^2\) is the square of a quadratic polynomial in
\(d_1,\dots,d_C\). It is therefore an SOS detector of total degree \(4\).

On \(\Omega\le2\) no degree-\(2\) SOS polynomial can work. Write
\(v_C(n)=(d_1(n),\dots,d_C(n))\). If a nonnegative quadratic \(Q\) vanished
at the vectors \(v_C(p^2)\) and \(v_C(pq)\), its
affine zero set would contain the whole line through them, hence also
\(v_C(p)\) (because \(v_C(p^2)=\frac12(v_C(p)+v_C(pq))\)), contradicting
\(Q(v_C(p))=1\). We recorded this argument in [A26, Theorem 5.1]. Therefore:

**Theorem 3.1.** For every \(C\ge2\), the least total degree of a
globally nonnegative SOS polynomial \(Q\in\mathbb R[d_1,\dots,d_C]\) that
equals \(1\) at primes and \(0\) at composites with \(\Omega\le C\) is
exactly \(4\).

Here "globally nonnegative" means nonnegative on all of \(\mathbb R^C\), not
merely on the realized vectors \(v_C(n)\).

*Proof.* Existence is \(Q_C^2\), which is a degree-\(4\) SOS polynomial by
(2.4). The lower bound follows by restricting to \(\Omega\le2\) and applying
the nonnegative-quadratic zero-set argument. \(\square\)

If no nonnegativity is required, \(Q_C\) itself is a degree-\(2\) detector;
degree \(1\) is impossible by [A26, Corollary 2.2]. Hence \(2\) is also the
least total degree of an arbitrary polynomial detector in
\(d_1,\dots,d_C\) on the layer \(1\le\Omega\le C\).

This is a substantial sharpening of the earlier univariate result. In the
single variable \(\tau=d_2\), the minimal degree is
\(|\mathcal D_C|\), which grows with \(C\). With all \(C\) functions
\(d_1,\dots,d_C\) allowed, a **degree-\(4\) SOS certificate exists for every
\(C\)**, and degree \(4\) is best possible. The large degree \(2^C-2\) of
the nonminimal polynomial \(P_C\), and the growing minimal degree
\(|\mathcal D_C|\) in the single variable \(\tau\), are artefacts of
restricting to one variable; the full divisor-moment feature space admits a
fixed-degree quadratic factorization.

Notice that \(Q_C\) itself is not globally nonnegative as a polynomial on
\(\mathbb R^C\); for example, the \(C=3\) form (2.5) is a product of two
nonproportional affine forms, and using the formal variables
\(Q_3(400,1700)=-9646/3<0\). This does not contradict [A26, Theorem 5.1],
because \(Q_C\) is not an SOS polynomial of degree \(2\). Its square is SOS.
The pointwise detector \(Q_C\) is quadratic, while its globally nonnegative
certificate is quartic.

## 4. What this does and does not supply for twin primes

At first sight (2.4) seems to be a cheap parity-breaking detector. Its
algebraic form, however, appears to be a four-factor object. If \(Q_C(n)\)
is the quadratic polynomial of Section 2, the twin-prime indicator for
\(n\ge2\) with \(\Omega(n),\Omega(n+2)\le C\) is
\[
 \mathbf 1_{\{n,n+2\text{ prime}\}}=Q_C(n)Q_C(n+2).
 \tag{4.1}
\]
Each factor is quadratic in divisor functions of one argument, so (4.1) is a
sum of products
\[
 d_{k_1}(n)d_{k_2}(n)d_{l_1}(n+2)d_{l_2}(n+2),
 \qquad k_i,l_j\le C,
 \tag{4.2}
\]
i.e. apparently a four-factor correlation. **This appearance is misleading
once squarefreeness is used**, and the point is important enough to correct
here. On squarefree integers \(d_k(n)=k^{\Omega(n)}\), hence
\[
 d_{k_1}(n)d_{k_2}(n)=(k_1k_2)^{\Omega(n)}=d_{k_1k_2}(n),
 \tag{4.3}
\]
and every polynomial in \(d_1,\dots,d_C\) becomes a *linear* combination of
single divisor functions \(d_\lambda\). Therefore, on the squarefree layer
where (4.1) is valid, \(Q_C(n)\) is itself a linear combination of
\(d_\lambda\)'s and (4.1) is a **two-point (bilinear) divisor correlation**
\[
 Q_C(n)Q_C(n+2)=\sum_{\lambda,\mu}c'_\lambda c'_\mu\,
 d_\lambda(n)d_\mu(n+2),
 \tag{4.4}
\]
with finitely many terms \(\lambda,\mu\le C^2\). For \(C=3\) the index set
is \(\{1,2,3,4,6,9\}\) and the coefficients are
\(c'_1=18,\ c'_2=-21,\ c'_3=5,\ c'_4=6,\ c'_6=-\tfrac{17}{6},\ c'_9=\tfrac13\)
(verified exactly). Thus Walsh's theorem [W26, Theorem 1.1] does concern
correlations of the right *shape* once the squarefree reduction is applied;
the obstructions are elsewhere. They are: (i) the correlation must be
restricted to a rough/sifted set, which requires arithmetic-progression
uniformity and introduces a sieve constant that is not the twin-prime
constant; (ii) the required precision is absolute \(o(x/(\log x)^2)\), not a
log-saving relative error; and (iii) the exact cancellation in the moment
identity is invisible to termwise main-term evaluation. See [D26, §5] and
the companion note [S26] for a precise reduction and for the resulting
minimum missing input. The earlier bilinear no-go
[A26, Theorem 3.1] says that a single fixed bilinear form cannot be the twin
indicator on all \(\Omega\le2\) integers; the present quadratic factorization is the natural
next algebraic form, but it does not fall under the available bilinear
machinery.

On the squarefree subset, \(d_k(n)=k^{\Omega(n)}\), so \(Q_C(n)\) depends
only on \(r=\Omega(n)\in\{1,\dots,C\}\). The \(C\) values \(r=1,\dots,C\) can
again be represented by one linear combination \(A_C(n)\) of
\(d_1(n),\dots,d_C(n)\); one may take \(A_C=M_C\), a squarefree Lagrange
detector of the same type as, but not identical to, the \((C+1)\)-node
detector in [D26, §2.1]. Then the twin indicator is
\(A_C(n)A_C(n+2)\), a single bilinear form across the two arguments, with
the squarefree restriction on both arguments. That is the regime treated
there. The new point
here is that on all bounded-\(\Omega\) integers one can retain a fixed
degree-\(4\) SOS certificate, at the price of moving from bilinear to
four-factor correlations.

## 5. Uniqueness (now proved)

Let
\(D=\dim\{P\in\mathbb R[d_1,\dots,d_C]:\deg P\le2\}=C(C+1)/2\).
Evaluation of a quadratic polynomial on all composite profiles with
\(\Omega\le C\) was checked by exact modular linear algebra for
\(C=2,\dots,17\): over \(\mathbb F_{1000000007}\) the evaluation matrix has
rank \(D-1\). Since the rank over \(\mathbb Q\) is at least the rank after
reduction, the space of quadratic polynomials vanishing on those composites
has dimension at most \(1\); \(Q_C\) supplies one nonzero element. Hence the
quadratic detector is unique up to a scalar for \(C\le17\). The general
statement — for every \(C\ge2\), every quadratic prime detector in
\(d_1,\dots,d_C\) on the layer \(1\le\Omega\le C\) is a scalar multiple of
\(Q_C\) — is proved in the companion note [U26].

A naive paired analogue of this uniqueness statement is **false already for
\(C=2\)**. Put \(X=d_2(n)\), \(Y=d_2(n+2)\), and
\[
 H(X,Y):=(X-2)(X-4)(Y-2)(Y-4).
\]
For \(\Omega(n),\Omega(n+2)\le2\), \(X,Y\in\{2,3,4\}\), and \(H\) is
nonzero only at \((X,Y)=(3,3)\). That value would mean \(n=p^2\) and
\(n+2=q^2\), which is impossible since a difference of two positive squares
is never \(2\). Thus \(H\) vanishes on every realized profile pair, and
\(Q_2(X)Q_2(Y)+tH(X,Y)\) has the same values for every real \(t\). The
paired bidegree-\((2,2)\) detector is therefore not unique as a polynomial;
uniqueness must be formulated modulo the ideal of polynomials vanishing on
the realized profile locus. This is not an additional lower-order detector.

## 6. Summary

- For every \(n\ge2\),
  \[
  \mathbf 1_{\{n\text{ prime}\}}=-d_{-1}(n)[s]d_s(n),
  \qquad d_{-1}=\mu.
  \]
- On every layer \(\{n\ge2:\Omega(n)\le C\}\), both factors are rational
  linear forms in \(d_1,\dots,d_C\), so the prime indicator is a product of
  two affine-linear forms.
- Its square is a quartic SOS detector; the minimal SOS degree is \(4\) for
  every \(C\ge2\).
- As written the twin-prime indicator is a \((2,2)\)-correlation with four
  divisor factors; **on the squarefree layer it collapses to a two-point
  divisor correlation** (4.4), so the obstruction to using Walsh's theorem is
  the sifting restriction and the required absolute precision, not the number
  of factors.
- The quadratic detector is unique up to scale; see [U26].
- The underlying pointwise identity is classical, since
  \([s]d_s(n)=\Lambda(n)/\log n\) and \(d_{-1}=\mu\); the new content is the
  layer-restricted algebraic packaging (interpolation, quadratic
  factorization, SOS degree, uniqueness).
- No twin-prime theorem or new \(H_1\) bound is claimed.

## References

- [U26] Twinsieve Working Group, *Uniqueness of the quadratic divisor prime
  detector on every bounded-\(\Omega\) layer*, in this repository (2026).
- [S26] Twinsieve Working Group, *Squarefree collapse: the layer reduction of
  the twin-prime count and the minimum missing input*, this repository (2026).
- [D26] Twinsieve Working Group, *Divisor-moment parity detectors:
  squarefree interpolation, prime-power obstruction, and a sieve-constant
  barrier*, this repository (2026).
- [A26] Twinsieve Working Group, *Moment spans, bilinear barriers, and sharp
  degrees for divisor-moment detectors*, this repository (2026).
- [W26] M. N. Walsh, *Shifted convolutions of divisor functions*,
  arXiv:2610.40439v2 (preprint, 2026), Theorem 1.1.
