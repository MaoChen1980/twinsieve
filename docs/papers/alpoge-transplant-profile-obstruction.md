# Profile constancy and the failure of divisor-moment coordinates in Alpöge-type transplants

**Twinsieve Working Group**

**Status:** unreviewed research note, 2026-12-26. This note proves a
structural obstruction to transplanting the Alpöge lattice/covolume method
to twin primes using divisor-moment coordinates. It does not prove the
twin-prime conjecture and gives no new \(H_1\) bound.

## Abstract

The Alpöge–Claude proof of the Riemann hypothesis compares an upper and a
lower bound for the covolume of a lattice of automorphic forms; the lower
bound comes from arithmetic integrality and is independent of the quantity
being estimated. For a prime-pair problem the analogous scheme would attach
to each twin prime pair \((p,p+2)\) a coordinate vector \(v(p)\in\mathbb R^R\),
form a Gram matrix, and deduce information from its determinant.

We prove that the entire natural class of coordinates furnished by divisor
functions fails at the first step. If \(\Psi\) is any arithmetic function
which depends only on the prime-factorisation profile \(\lambda(n)\), then
\(\Psi(p)\) takes one and the same value for every prime \(p\). Consequently
every coordinate vector built from \(\Psi\), or from products
\(\Psi(n)\Psi'(n+2)\), or from arbitrary polynomial combinations of divisor
functions, is **constant** on the set of twin prime pairs; the associated
Gram matrix has rank at most \(1\) and vanishing determinant for \(R\ge2\).
In particular no covolume/lattice argument of Alpöge type can be built from
the divisor-moment detectors of [D26, Q26, U26], nor from the shifted divisor
correlations \(d_{k_1}(n)\cdots d_{k_r}(n+2)\) evaluated by Walsh-type
theorems. We also isolate, in an exact statement, what a successful
transplant would require: coordinates which genuinely vary among primes and
whose Gram matrix admits a lower bound independent of the twin-prime count.

## 1. The Alpöge-type scheme

We abstract the part of the Alpöge argument that a prime-pair transplant
would have to reproduce. One has a finite collection of objects attached to
the pairs one wishes to count, a matrix measuring their "size", and two
inequalities:

* a lower bound on a size or covolume, coming from arithmetic integrality
  and **independent** of the number of objects;
* an upper bound obtained by counting how many objects can be small.

In the Alpöge setting the arithmetic input is the product formula and the
divisibility of theta-lift entries. In a prime-pair setting the objects would
be twin prime pairs, and the arithmetic input would have to be something else.

Concretely, let \(\mathcal P_x\) be a set of prime pairs and let
\[
 v:\ \mathcal P_x\to\mathbb R^R,\qquad
 G=\sum_{(p,p+2)\in\mathcal P_x}v(p)v(p)^{\mathsf T}.
 \tag{1.1}
\]
For such a construction to be non-degenerate one needs at least that \(v\) is
not constant on \(\mathcal P_x\); otherwise \(G=|\mathcal P_x|\,v_0v_0^{\mathsf T}\)
has rank \(1\) and no determinant information beyond the cardinality.

## 2. Profile constancy

For \(n\ge2\) write \(n=\prod_i p_i^{\lambda_i}\) and let
\(\lambda(n)=(\lambda_1,\dots,\lambda_\ell)\) be the profile of \(n\) (the
multiset of exponents). Recall the divisor polynomial
\[
 d_s(n)=\prod_i\binom{s+\lambda_i-1}{\lambda_i},
 \qquad d_k(n)=d_k(n)\ \text{for }k\in\mathbb N.
 \tag{2.1}
\]

**Theorem 2.1 (profile constancy).** Let \(\Psi\) be an arithmetic function
such that \(\Psi(n)=\psi(\lambda(n))\) for some function \(\psi\) of the
profile. Then
\[
 \Psi(p)=\psi\bigl((1)\bigr)\qquad\text{for every prime }p.
 \tag{2.2}
\]
Consequently, for any finite family \(\Psi_1,\dots,\Psi_R\) of such
functions the vector \((\Psi_1(p),\dots,\Psi_R(p))\) is independent of the
prime \(p\).

*Proof.* A prime \(p\) has the single prime factor \(p^1\), hence profile
\(\lambda(p)=(1)\). Therefore \(\Psi(p)=\psi((1))\) for every prime \(p\).
\(\square\)

**Theorem 2.2 (divisor-moment coordinates are constant on twin pairs).**
Let \(F_1,\dots,F_R\) be polynomials (in any number of variables) and let
\[
 \Psi_i(n,n+2)=F_i\bigl(d_{k_1}(n),\dots,d_{k_r}(n),\,
                    d_{l_1}(n+2),\dots,d_{l_s}(n+2)\bigr).
 \tag{2.3}
\]
Then for every twin prime pair \((p,p+2)\) the vector
\((\Psi_1(p,p+2),\dots,\Psi_R(p,p+2))\) is one and the same vector. Hence the
matrix (1.1) formed from these coordinates satisfies
\[
 G=|\mathcal P_x|\,v_0v_0^{\mathsf T},
 \qquad \operatorname{rank}G\le1,
 \qquad \det G=0\ \text{if }R\ge2.
 \tag{2.4}
\]

*Proof.* If \(p\) is prime then \(d_k(p)=k\) for every \(k\), since
\(d_k(p)=\binom{k+1-1}{1}=k\). Similarly \(d_l(p+2)=l\) when \(p+2\) is
prime. Thus every divisor function appearing in (2.3) takes a value depending
only on its index, not on \(p\), and the same is true for \(F_i\). Hence the
coordinate vector is constant on twin pairs, and (2.4) follows. \(\square\)

Theorem 2.2 applies to any polynomial combination of divisor functions, and
also to any function of the form \(\psi(\lambda(n),\lambda(n+2))\): for a
twin pair both profiles equal \((1)\).

**Corollary 2.3.** The detectors constructed in [D26, Q26, U26] cannot be
used as coordinates in an Alpöge-type transplant. Indeed \(Q_C(n)\),
\(L_C(n)=\mu(n)\), \(M_C(n)=[s]d_s(n)\) and every polynomial combination of
them depend only on the profile, so by Theorem 2.2 the corresponding
coordinate vectors are constant on twin prime pairs.

## 3. What the obstruction excludes, and what it does not

Theorem 2.2 covers in particular the whole class of shifted divisor
correlations
\[
 d_{k_1}(n)\cdots d_{k_r}(n)\,d_{l_1}(n+2)\cdots d_{l_s}(n+2),
 \tag{3.1}
\]
which is exactly the class evaluated by Walsh's theorem and its variants.
Since each factor equals a fixed number \(k_i\) or \(l_j\) on a twin pair,
every such monomial is constant on \(\mathcal P_x\). Thus the natural
analytic objects of the divisor-correlation theory are precisely the wrong
coordinates for a lattice/covolume transplant: they are constant where they
would need to vary.

The theorem does **not** say that every Alpöge-type transplant is impossible.
It says that no transplant can be built from coordinates determined by the
prime-factorisation profiles, which includes all divisor-function and
divisor-moment coordinates. Coordinates which genuinely vary among primes —
for instance functions of \(p\) modulo a modulus, Dirichlet characters at
\(p\), or other arithmetic data of \(p\) itself — are not covered.

**Proposition 3.1 (a finite-set version).** Suppose \(v(p)\) takes values in a
finite set \(S\subset\mathbb R^R\) with \(|S|=s\), on all primes. Put
\(N_t=\#\{(p,p+2)\in\mathcal P_x:v(p)=t\}\). Then
\[
 G=\sum_{t\in S}N_t\,tt^{\mathsf T},
 \tag{3.2}
\]
so \(G\) is determined by the \(s\) integers \(N_t\), and every quantity
computed from \(G\) is a function of these counts alone.

*Proof.* Group the sum (1.1) according to the value of \(v(p)\). \(\square\)

Thus, if \(v\) takes finitely many values, the Gram matrix carries no
information beyond the distribution of the twin pairs among the finitely many
values. This is the precise sense in which a lower bound "independent of the
twin-prime count" cannot be extracted from such a \(G\) alone.

## 4. What a successful transplant would require

Combining the above, an Alpöge-type scheme for twin primes would need a
coordinate vector \(v(p)\in\mathbb R^R\), \(R\ge2\), such that

1. \(v(p)\) is not constant on twin prime pairs, and in fact the values
   \(v(p)\) separate a positive proportion of the pairs (otherwise the rank
   of \(G\) is smaller than \(R\));
2. there is an arithmetic lower bound on the size or determinant of \(G\)
   which is **independent** of the number of twin pairs and is not reduced to
   the finitely many counts in (3.2);
3. an upper bound is obtained by a "short vectors" or counting argument.

Condition 1 fails maximally for every coordinate system built from divisor
functions: the vector is literally constant. This identifies, as a concrete
structural gap, what must be supplied before the Alpöge analogy can be pushed
further: coordinates depending on arithmetic data of the primes themselves,
together with a genuinely independent arithmetic lower bound for their Gram
matrix.

## 5. Summary

- Any function depending only on the prime-factorisation profile is constant
  on primes, because every prime has profile \((1)\).
- Every polynomial combination of divisor functions
  \(d_k(n),d_l(n+2)\) is therefore constant on twin prime pairs; so is every
  shifted divisor correlation evaluated by Walsh-type theorems.
- Consequently the Gram matrix attached to such coordinates has rank at most
  \(1\), and no covolume/lattice argument of Alpöge type can be built from
  them.
- The obstruction is structural and exact, not a matter of insufficient
  analytic estimates. It does not rule out coordinates depending on the
  primes themselves (characters, residue data, or other arithmetic invariants),
  which are precisely what a successful transplant would have to introduce.

## References

- [D26] Twinsieve Working Group, *Divisor-moment parity detectors: squarefree
  interpolation, prime-power obstruction, and a sieve-constant barrier*,
  this repository (2026).
- [Q26] Twinsieve Working Group, *A quadratic prime detector in divisor
  functions on every bounded-\(\Omega\) layer*, this repository (2026).
- [U26] Twinsieve Working Group, *Uniqueness of the quadratic divisor prime
  detector on every bounded-\(\Omega\) layer*, this repository (2026).
- [W26] M. N. Walsh, *Shifted convolutions of divisor functions*,
  arXiv:2610.40439v2 (preprint, 2026), Theorem 1.1.
