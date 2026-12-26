# Moment spans, bilinear barriers, and sharp degrees for divisor-moment detectors

**Twinsieve Working Group**

**Status:** unreviewed research note, 2026-12-26. This note proves several
elementary algebraic facts about exact prime-detecting expressions built from
the divisor functions \(d_k(n)\). It does not prove the twin-prime
conjecture, gives no new \(H_1\) bound, and makes no claim about averaged
divisor correlations beyond what is explicitly stated.

## Abstract

Let \(d_k(n)\) be the \(k\)-fold divisor function and let \(v_m(n)\) be the
vector \((d_1(n),\dots,d_m(n))\). We prove four algebraic statements.

1. On integers with \(\Omega(n)=r\), the vectors \(v_m(n)\) span the same
   \(r\)-dimensional space as the polynomials \(k,\dots,k^r\). Hence an
   affine-linear combination of \(d_k\)'s that vanishes on a fixed
   \(\Omega=r\ge2\) layer also vanishes at every prime.
2. No single finite bilinear form with coefficients independent of \(n\),
   \(\sum_{k,l\le m}B_{kl}d_k(n)d_l(n+2)\) can equal the twin-prime
   indicator on all integers with \(\Omega(n),\Omega(n+2)\le2\). The three
   actual pairs \(n=2,3,13\) (namely \(2,4\), \(3,5\), \(13,15\)) give an
   explicit contradiction for every \(m\).
3. Among polynomials in \(\tau(n)=d_2(n)\), the least possible degree of a
   detector on \(\Omega(n)\le C\) is the number of distinct values of
   \(\tau\) taken by composites in that set. This is attained by an explicit
   product, and is much smaller than the degree \(2^C-2\) of the standard
   polynomial \(P_C\).
4. If global nonnegativity is required, the least degree of an SOS
   polynomial detector on \(\Omega\le2\) is \(4\), not \(2\). We also give
   the exact \(\ell^1\)-norm of the squarefree Lagrange detector, its
   exponential error-amplification factor, and the contrasting exact
   Möbius–\(\omega\) square detector.

These are structural statements about the algebraic complexity of the
available detector bases, not a solution of the parity problem.

## 1. Notation and two exact relations

Put \(\Omega(n)=\sum_pv_p(n)\) and \(d_k(n)=\sum_{d\mid n}d_{k-1}(d)\) with
\(d_1(n)=1\). For \(m\ge1\), define the feature vector
\[
 v_m(n):=(d_1(n),\dots,d_m(n))\in\mathbb R^m.
 \tag{1.1}
\]
For distinct primes \(p,q\) one has
\[
 d_k(p)=k,\qquad d_k(pq)=k^2,\qquad d_k(p^2)=\frac{k(k+1)}2.
 \tag{1.2}
\]
Thus \(d_k(p^2)=\frac12(d_k(p)+d_k(pq))\). For each \(m\) and each prime
\(p\), this gives the vector identities
\[
 a:=v_m(p)=(k)_{k=1}^m,\quad
 b:=v_m(p^2)=\Bigl(\frac{k(k+1)}2\Bigr)_{k=1}^m,\quad
 c:=v_m(pq)=(k^2)_{k=1}^m,
 \tag{1.3}
\]
and
\[
 b=\frac{a+c}{2}.
 \tag{1.4}
\]
In particular \(a,b,c\) are collinear and \(b\) is the midpoint of \(a,c\).
These identities hold for every fixed \(m\), and even for \(m=m(x)\).

## 2. Moment spaces on a fixed \(\Omega\)-layer

For a partition \(\lambda=(\lambda_1,\dots,\lambda_\ell)\vdash r\), put
\[
 p_\lambda(k):=\prod_{i=1}^\ell \binom{k+\lambda_i-1}{\lambda_i}.
 \tag{2.1}
\]
If \(n=\prod_i p_i^{\lambda_i}\) has profile \(\lambda\), then
\(d_k(n)=p_\lambda(k)\).

**Proposition 2.1.** For \(1\le r\le m\),
\[
 V_r:=\operatorname{span}\{v_m(n):n\ge2,\ \Omega(n)=r\}
 =\operatorname{span}\{k,k^2,\dots,k^r\},
 \tag{2.2}
\]
where the right side denotes the evaluation vectors of these polynomials at
\(k=1,\dots,m\). In particular \(\dim V_r=r\).

*Proof.* Every \(p_\lambda(k)\) has degree \(r\), and it is divisible by
\(k^{\ell(\lambda)}\) because
\[
 \binom{k+\lambda_i-1}{\lambda_i}
 =\frac{k(k+1)\cdots(k+\lambda_i-1)}{\lambda_i!}.
 \tag{2.3}
\]
Hence \(p_\lambda\in\operatorname{span}\{k,\dots,k^r\}\). For each
\(\ell=1,\dots,r\), the hook partition
\(\lambda^{(\ell)}=(r-\ell+1,1^{\ell-1})\) satisfies
\(\ell(\lambda^{(\ell)})=\ell\). The \(r\) polynomials
\(p_{\lambda^{(1)}},\dots,p_{\lambda^{(r)}}\) have distinct orders of
vanishing at \(k=0\) (namely \(1,\dots,r\)); they are therefore linearly
independent. The right side of (2.2) has dimension \(r\) when \(r\le m\)
because the evaluation map from polynomials of degree \(\le r\) with zero
constant term to their values at \(1,\dots,m\) is injective. \(\square\)

**Corollary 2.2.** Let \(m\ge C\ge2\), and suppose an affine-linear
combination
\[
 Q(n)=c_0+\sum_{k=1}^m c_kd_k(n)
 \tag{2.4}
\]
vanishes for every \(n\) with \(\Omega(n)=r\), for some \(2\le r\le C\).
Then \(Q(p)=0\) for every prime \(p\).

*Proof.* Since \(d_1=1\), absorb \(c_0\) into \(c_1\). The coefficient vector
annihilates \(V_r\). But \(V_1=\operatorname{span}\{v_m(p)\}\) is the line
spanned by \(a=(k)_{k=1}^m\), and \(a\in V_1\subset V_r\) (for example
\(a=2b-c\)); therefore it annihilates \(V_1\). \(\square\)

This extends the three-evaluation obstruction of
[divisor-moment-parity-detectors, (2.9)] from \(\Omega=2\) to every fixed
\(\Omega=r\) layer, and identifies the full moment span.

## 3. A bilinear barrier for all pair correlations of \(d_k\)

Let \(B=(B_{kl})_{1\le k,l\le m}\) be a real matrix independent of \(n\),
and define
\[
 F_B(n):=\sum_{k,l\le m}B_{kl}d_k(n)d_l(n+2)=B(v_m(n),v_m(n+2)),
 \tag{3.1}
\]
where \(B(x,y):=\sum_{k,l\le m}B_{kl}x_ky_l\).

**Theorem 3.1.** For every \(m\ge1\) there is no matrix \(B\) such that
\[
F_B(n)=
\begin{cases}
1,&n\text{ and }n+2\text{ are both prime},\\
 0,&\text{at least one of }n,n+2\text{ is composite},\ \Omega(n),\Omega(n+2)\le2
\end{cases}
 \tag{3.2}
\]
for all \(n\) with \(\Omega(n),\Omega(n+2)\le2\).

*Proof.* Use the three actual pairs
\[
 n=3:\ (3,5),\qquad n=13:\ (13,15),\qquad n=2:\ (2,4).
\tag{3.3}
\]
The value vectors of the first and second or third arguments are,
respectively, \(a,a\), \(a,c\), and \(a,b\), where \(a,b,c\) are as in
(1.3). If (3.2) held, then
\[
 B(a,a)=1,\qquad B(a,c)=0,\qquad B(a,b)=0.
\tag{3.4}
\]
But \(b=(a+c)/2\), so bilinearity gives
\[
 B(a,b)=\frac12\bigl(B(a,a)+B(a,c)\bigr)=\frac12,
\tag{3.5}
\]
a contradiction. \(\square\)

The contradiction already uses mixed prime/composite pairs, not
composite/composite pairs, and does not use any asymptotic estimate: it is
an exact identity for the three displayed integers. The coefficients must be
independent of \(n\). If one allows a matrix \(B(n)\) to depend on the
integer being tested, the problem is vacuous: with \(m=1\), \(d_1\equiv1\),
one could simply set \(B_{11}(n)=1_{\{n,n+2\text{ both prime}\}}\).

**Interpretation.** A sum in (3.1) is precisely the kind of bilinear divisor
correlation that Walsh's theorem evaluates (after applying a smooth weight in
\(n\)). Theorem 3.1 rules out only a **single** fixed, \(n\)-independent
homogeneous bilinear form equalling the twin-prime indicator pointwise on
\(\Omega\le2\). It does not rule out nonlinear combinations of exact
bilinear values or coefficients depending on \(n\). For example, the two
bilinear values \(\tau(n)=d_2(n)\) and \(\tau(n+2)=d_2(n+2)\) already
determine the answer on \(\Omega\le2\) by checking whether both equal \(2\).
Thus the theorem is a finite pointwise obstruction to one bilinear form, not
an obstruction to Walsh's averaged global correlations. The squarefree linear
detector of the companion note avoids the obstruction by imposing
squarefreeness, which removes the vectors \(b=v_m(p^2)\) from the domain. By
contrast, the product of the two linear detectors does detect twins on the
squarefree bounded-\(\Omega\) set, where the examples \(2\) and \(4\) no longer
occur.

## 4. The sharp degree of a polynomial in \(\tau\)

For \(C\ge1\), let
\[
 \mathcal D_C:=\{\tau(n):n\ge2,\ n\text{ composite},\ \Omega(n)\le C\}.
\tag{4.1}
\]
Equivalently, \(\mathcal D_C\) is the set of products
\(\prod_i(a_i+1)\) over integer tuples \(a_i\ge1\) with
\(2\le\sum_i a_i\le C\). The prime value \(\tau(p)=2\) is not in
\(\mathcal D_C\).

**Proposition 4.1.** The polynomial
\[
 D_C(X):=\prod_{t\in\mathcal D_C}\frac{X-t}{2-t}
 \tag{4.2}
\]
satisfies, for every \(n\ge2\) with \(\Omega(n)\le C\),
\[
 D_C(\tau(n))=
 \begin{cases}
 1,&n\text{ is prime},\\
 0,&n\text{ is composite}.
 \end{cases}
 \tag{4.3}
\]
Moreover, \(D_C\) is the unique detector polynomial in \(\tau\) of minimal
degree, and
\[
 \deg D_C=|\mathcal D_C|.
 \tag{4.4}
\]

*Proof.* If \(n\) is prime then \(\tau(n)=2\), and \(D_C(2)=1\). If \(n\) is
composite with \(\Omega(n)\le C\), then \(\tau(n)\in\mathcal D_C\), so one
factor vanishes. Any polynomial detector must vanish at every element of
\(\mathcal D_C\); its degree is therefore at least \(|\mathcal D_C|\), unless
it is zero. The product has this degree and is normalized to be \(1\) at
\(2\); uniqueness follows by comparing leading coefficients. \(\square\)

For comparison, the earlier polynomial
\(P_C(X)=\prod_{j=3}^{2^C}(X-j)/(2-j)\) has degree \(2^C-2\) because it uses
all integer values in the range rather than only the realized divisor
counts. The first values are
\[
 \begin{array}{c|rrrrrrrr}
 C&1&2&3&4&5&6&7&8\\ \hline
 |\mathcal D_C|&0&2&4&8&12&19&26&37\\
 2^C-2&0&2&6&14&30&62&126&254
 \end{array}
 \tag{4.5}
\]
(for \(C=1\), \(\mathcal D_1\) is empty and the constant polynomial \(1\)
works). Thus the degree gap already appears at \(C=3\).

The improvement is only in the *single-variable* polynomial degree. It does
not by itself produce a manageable higher moment or make the moments
uniformly evaluable; it records the exact minimal algebraic complexity of
that detector ansatz. If all the functions \(d_1,\dots,d_C\) are allowed,
the companion note [Q26] constructs a quadratic detector on every
\(\Omega(n)\le C\); thus \(|\mathcal D_C|\) is not a lower bound once several
divisor functions are used.

## 5. A global nonnegativity/SOS degree barrier

Let \(m\ge2\) and let
\[
 \mathscr S_2=\{n\ge2:\Omega(n)\le2\}.
 \tag{5.1}
\]
A polynomial \(Q\in\mathbb R[x_1,\dots,x_m]\) is an SOS polynomial if it is
a finite sum of squares of polynomials. We ask for
\[
 Q(v_m(p))=1\quad(p\ \text{prime}),\qquad
 Q(v_m(n))=0\quad(n\in\mathscr S_2\setminus\{\text{primes}\}).
 \tag{5.2}
\]

**Theorem 5.1.** The least total degree of an SOS polynomial satisfying
(5.2) is \(4\).

*Proof.* No degree-\(0\) polynomial works. A degree-\(1\) SOS polynomial is a
nonnegative affine-linear function, hence constant, and also cannot work. A
degree-\(2\) SOS polynomial is a nonnegative quadratic polynomial. Let \(Q\)
be such a polynomial with \(Q(a)=1\), \(Q(b)=Q(c)=0\), where \(a,b,c\) are
the vectors (1.3). For a nonnegative quadratic with zero at a point \(x_0\),
its zero set is affine: after translation to \(x_0\),
\[
 Q(x_0+h)=h^{\mathsf T}Ah
 \tag{5.3}
\]
with \(A\) positive semidefinite. Hence the zero set is an affine subspace.
It contains \(b\) and \(c\), so it contains the whole line through them.
By \(b=(a+c)/2\), the point \(a=2b-c\) lies on that line; therefore
\(Q(a)=0\), contradicting \(Q(a)=1\). Thus degree \(2\) is impossible. Every
nonzero SOS polynomial has even degree, so the only remaining possibility
below \(4\) would be a constant. Therefore the degree is at least \(4\).

For existence, with \(\tau=d_2\),
\[
 Q_0(v_m(n))
 :=\left(\frac{(\tau(n)-3)(\tau(n)-4)}{2}\right)^2
 =P_2(\tau(n))^2
 \tag{5.4}
\]
is a square, hence SOS, and has degree \(4\) (for \(m\ge2\)). At a prime
\(\tau=2\), so \(P_2(2)=1\). For the two composite types with \(\Omega=2\),
\(\tau(p^2)=3\) and \(\tau(pq)=4\), so \(P_2(3)=P_2(4)=0\). The assertion
follows. \(\square\)

The distinction from the pointwise detector \(P_2(\tau)\) is important:
\(P_2(\tau)\) is already a degree-\(2\) detector on the integer values
occurring in \(\mathscr S_2\), but \(P_2(x)<0\) for \(3<x<4\), so it is not
globally nonnegative as a polynomial. The SOS requirement therefore raises
the complexity from \(2\) to \(4\). This gives an algebraic reason why a
globally nonnegative certificate at quadratic level is unavailable, whereas
a pointwise detector is not. The companion note [Q26] extends this
degree-\(4\) upper bound to every \(\Omega\le C\) layer, while the
\(\Omega\le2\) restriction above supplies the general lower bound.

## 6. The squarefree detector's coefficient norm and error amplification

Let \(n=C+1\) and let
\[
 \ell_k(k')=\prod_{j=1,j\ne k}^{n}\frac{k'-j}{k-j},\qquad
 c_k=\ell_k'(0)\qquad(1\le k\le n).
 \tag{6.1}
\]
As in the companion note, \(\sum_{k=1}^n c_kd_k(n')=1\) on squarefree
integers with \(\Omega(n')\le C\), and this linear functional is the unique
one on those nodes with \(\sum c_k=0\).

A direct computation gives
\[
 c_k=(-1)^k\binom nk\left(H_n-\frac1k\right),
 \qquad H_n=\sum_{j=1}^n\frac1j.
 \tag{6.2}
\]
Indeed \(\ell_k(0)=(-1)^{k-1}\binom nk\) and
\(\ell_k'(0)=\ell_k(0)(-H_n+1/k)\). Since \(H_n-1/k>0\) for \(1\le k\le n\),
\[
 \|c\|_1:=\sum_{k=1}^n|c_k|
 =H_n(2^n-1)-\sum_{k=1}^n\frac1k\binom nk.
 \tag{6.3}
\]
Because \(0<\sum_{k=1}^n\binom nk/k\le2^n\), one has
\[
 (H_n-1)2^n-O(\log n)\le\|c\|_1\le H_n\,2^n,
 \qquad\text{so}\qquad
 \|c\|_1\asymp 2^n\log n.
 \tag{6.4}
\]
In the double moment ledger
\[
 \sum_{k,l\le C+1}c_kc_l\bigl(M_{k,l}-M^*_{k,l}\bigr)
 \tag{6.5}
\]
an error bound \(\max_{k,l}|M_{k,l}-M^*_{k,l}|\le\Delta\) therefore gives
only the triangle-inequality bound
\[
 \left|\sum_{k,l}c_kc_l(M_{k,l}-M^*_{k,l})\right|
 \le \|c\|_1^2\,\Delta,
 \qquad \|c\|_1^2\asymp 4^{C+1}(\log(C+1))^2.
 \tag{6.6}
\]
This is an upper bound on the possible error, not a lower bound: cancellation
among the \(E_{k,l}\) could help. It does show quantitatively that the
canonical \((C+1)\)-node detector pays an exponentially growing factor if
moment errors are bounded uniformly. The bound does not apply to a different
detector using a larger set of \(k\)-nodes; such a detector may have a smaller
\(\ell^1\)-norm.

## 7. A non-polynomial square detector: Möbius–\(\omega\)

There is another exact detector which is nonnegative and a square at every
integer, but has no bounded divisor level. Define
\[
 g(d):=-\mu(d)\omega(d),\qquad
 L(n):=\sum_{d\mid n}g(d).
 \tag{7.1}
\]
Here \(\omega(d)=\sum_{p\mid d}1\) (so \(\omega(1)=0\) and
\(\mu(d)=0\) if \(d\) is not squarefree).

**Proposition 7.1.** For every \(n\ge1\),
\[
 L(n)=
 \begin{cases}
 1,&n\text{ is a power of one prime},\\
 0,&\text{otherwise}.
 \end{cases}
 \tag{7.2}
\]
Consequently \(L(n)\in\{0,1\}\), \(L(n)^2=L(n)\), and
\[
 \sum_{n\le x}L(n)L(n+2)=\pi_2(x)+O(\sqrt{x}),
 \tag{7.3}
\]
with the usual endpoint convention for \(n+2\le x\).

*Proof.* If \(n\) has \(r=\omega(n)\) distinct prime factors, only
squarefree divisors matter, and
\[
 L(n)=\sum_{j=1}^r\binom rj(-1)^{j+1}j=-f_r'(1),
 \qquad f_r(z)=(1-z)^r.
 \tag{7.4}
\]
Since \(f_r'(1)=-1\) for \(r=1\) and \(f_r'(1)=0\) for \(r=0\) or \(r\ge2\),
we obtain (7.2). For (7.3), besides primes,
the only prime powers \(p^a\le x\) with \(a\ge2\) are at most \(O(\sqrt x)\)
in number; these account for all pairs counted by the left side that are
not pairs of primes. \(\square\)

Since \(L=L^2\), one may call \(L\) an exact square weight:
\[
 L(n)=\left(\sum_{d\mid n}g(d)\right)^2.
 \tag{7.5}
\]
Expanding the square and summing over \(n\le x\) gives the exact quadratic
form
\[
 \sum_{n\le x-2}L(n)L(n+2)
 =\sum_{\substack{d,e\le x\\(d,e)\mid2}}g(d)g(e)
 \left(\frac{x}{[d,e]}+O(1)\right),
 \tag{7.6}
\]
because the congruences \(n\equiv0\pmod d\) and \(n\equiv-2\pmod e\) are
compatible exactly when \((d,e)\mid2\), and then the number of solutions in
\(1\le n\le x\) is \(x/[d,e]+O(1)\). The difference between the sums at
\(x\) and \(x-2\) is \(O(1)\).

The square weight has an important cost. For any \(R<x\),
\[
 L_R(n):=\sum_{\substack{d\mid n\\d\le R}}g(d)
 \qquad\text{satisfies}\qquad
 L_R(p)=0\quad\text{for every prime }p>R,
 \tag{7.7}
\]
because the squarefree divisors of \(p\) are \(1,p\), with \(g(1)=0\) and
\(g(p)=1\). Thus the direct truncation \(L_R\) misses every twin-prime pair
whose two entries exceed \(R\). This does not by itself preclude a modified
truncation or a cancellation argument, but it shows that the naive square
weight is not a bounded-level detector. The Möbius–\(\omega\) detector is
exact and nonnegative but uses divisors of size as large as \(n\); the
squarefree Lagrange detector uses only \(C+1\) divisor functions but needs
the squarefree bounded-\(\Omega\) restriction. The two approaches pay at
opposite ends.

## 8. Summary

The algebraic facts proved here are:

- the full moment span \(V_r=\operatorname{span}\{k,\dots,k^r\}\);
- the affine-linear no-go for every fixed \(\Omega=r\ge2\);
- the bilinear barrier of Theorem 3.1, with the three-pair witness
  \(2,3,13\);
- the sharp degree \(|\mathcal D_C|\) of a polynomial detector in \(\tau\);
- the minimal SOS degree \(4\) on \(\Omega\le2\);
- the exact \(\ell^1\)-norm (6.3) of the canonical squarefree detector;
- the Möbius–\(\omega\) square identity (7.2), together with the failure of
  its direct bounded-level truncation.

None of these statements is an unconditional theorem about twin primes. They
qualify the available detector algebra, rule out a single fixed finite
bilinear form on unrestricted bounded-\(\Omega\) integers, and isolate
exactly where the squarefree and divisor-level restrictions enter.

## References

- [D26] Twinsieve Working Group, *Divisor-moment parity detectors: squarefree
  interpolation, prime-power obstruction, and a sieve-constant barrier*,
  in this repository (2026).
- [Q26] Twinsieve Working Group, *A quadratic prime detector in divisor
  functions on every bounded-\(\Omega\) layer*, in this repository (2026).
- [W26] M. N. Walsh, *Shifted convolutions of divisor functions*,
  arXiv:2610.40439v2 (preprint, 2026), Theorem 1.1.
- [S47] A. Selberg, *On an elementary method in the theory of primes*,
  Norske Vid. Selsk. Forh. Trondhjem **19** (1947), 64--67.
