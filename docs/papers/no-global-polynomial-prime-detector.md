# No global finite polynomial prime detector

**Twinsieve Working Group**

**Status:** unreviewed research note, 2026-12-26. This note proves that no
polynomial in finitely many divisor functions can detect primes globally. It
does not prove the twin-prime conjecture and gives no new \(H_1\) bound.

## Abstract

On a bounded-\(\Omega\) layer the prime indicator is given by an explicit
quadratic polynomial in \(d_1,\dots,d_C\) [Q26], and that detector is unique
[U26]. We show that the boundedness hypothesis is necessary in a strong
sense:

> For every \(m\ge1\) and every polynomial \(P\), there is no \(P\) with
> \(P(d_1(n),\dots,d_m(n))=\mathbf1_{\{n\text{ prime}\}}\) for all squarefree
> \(n\ge2\). The same holds if \(\mu(n)\) is adjoined as an extra variable,
> and also for polynomials in \((d_2(n),\Lambda(n))\).

The point is that the prime indicator *is* cut out by level sets, for
instance \(d_2(n)=2\) characterises the primes among squarefree integers, but
that level set is not the zero set of a polynomial function of
\((d_1,\dots,d_m)\) taking the required values on *all* squarefree integers:
the obstruction is to a single polynomial identity valid for every
\(\Omega(n)=1,2,3,\dots\) simultaneously.

The obstruction is elementary and exact. On squarefree integers with
\(\Omega(n)=r\) one has \(d_k(n)=k^r\) for every \(k\), so such a \(P\) would
give an exponential polynomial \(\sum_\lambda d_\lambda\lambda^r\) equal to
\(\delta_{r,1}\) for all \(r\ge1\); this forces all \(d_\lambda=0\) by a pole
argument, contradicting the value \(1\) at \(r=1\). Thus no finite algebraic
expression in divisor functions detects primes without a boundedness
restriction on \(\Omega(n)\). This is an algebraic statement, not a
sieve-theoretic parity theorem.

## 1. Statements

Write \(d_1(n)=1\) and \(d_k(n)\) for the \(k\)-fold divisor function,
\(\mu\) for the Möbius function and \(\Lambda\) for the von Mangoldt function.
All polynomials are real (the same proofs work over \(\mathbb C\)).

**Theorem 1.1.** Let \(m\ge1\) and let \(P\in\mathbb R[x_1,\dots,x_m]\). Then
there is no polynomial \(P\) satisfying
\[
 P\bigl(d_1(n),\dots,d_m(n)\bigr)=\mathbf1_{\{n\text{ prime}\}}
 \quad\text{for every squarefree }n\ge2.
 \tag{1.1}
\]
Consequently no such \(P\) works for all \(n\ge2\) either.

**Theorem 1.2.** Let \(m\ge1\) and \(P\in\mathbb R[x_1,\dots,x_m,y]\). Then
there is no \(P\) satisfying
\[
 P\bigl(d_1(n),\dots,d_m(n),\mu(n)\bigr)=\mathbf1_{\{n\text{ prime}\}}
 \quad\text{for every squarefree }n\ge2.
 \tag{1.2}
\]

**Theorem 1.3.** There is no \(P\in\mathbb R[x,y]\) satisfying
\[
 P\bigl(d_2(n),\Lambda(n)\bigr)=\mathbf1_{\{n\text{ prime}\}}
 \quad\text{for every squarefree }n\ge2.
 \tag{1.3}
\]
Here \(\Lambda\) is the von Mangoldt function; the proof uses
\(\Lambda(n)=0\) for squarefree composite \(n\). The same statement holds
with \(\log n\) in place of \(\Lambda(n)\), with a slightly different proof
(see the remark after §5).

Since primes are squarefree, Theorems 1.1–1.3 each imply the corresponding
statement with "every \(n\ge2\)" in place of "every squarefree \(n\ge2\)".

## 2. A lemma on exponential polynomials

**Lemma 2.1.** Let \(\lambda_1,\dots,\lambda_N\) be nonzero real numbers,
pairwise distinct, and let \(d_1,\dots,d_N\in\mathbb R\). If
\[
 \sum_{i=1}^{N}d_i\lambda_i^{\,r}=0
 \quad\text{for every integer }r\ge2,
 \tag{2.1}
\]
then \(d_1=\cdots=d_N=0\).

*Proof.* Consider the rational function
\[
 R(z)=\sum_{i=1}^{N}\frac{d_i}{1-\lambda_iz}.
 \tag{2.2}
\]
Its Taylor expansion at \(z=0\) is \(\sum_{r\ge0}\bigl(\sum_id_i\lambda_i^{\,r}\bigr)z^r\).
By (2.1) all coefficients with \(r\ge2\) vanish, so \(R\) is a polynomial of
degree at most \(1\) in a neighbourhood of \(0\), hence everywhere. On the
other hand, if \(d_i\ne0\) then \(R\) has a pole at \(z=1/\lambda_i\), since
the \(\lambda_i\) are nonzero and distinct. As a polynomial has no poles, all
\(d_i=0\). \(\square\)

Here we used the identity principle for rational functions: two rational
functions agreeing on a nonempty open set agree everywhere. The same proof
shows more, namely that no nontrivial exponential polynomial
\(\sum_id_i\lambda_i^{\,r}\) with distinct nonzero \(\lambda_i\) can vanish at
all integers \(r\ge2\); it can of course vanish at finitely many values.

## 3. Proof of Theorem 1.1

For squarefree \(n=\prod_{j=1}^{r}p_j\) with \(r=\Omega(n)\) distinct prime
factors one has \(d_k(n)=k^r\) for every \(k\ge1\); indeed
\(d_k(p_j)=k\) and \(d_k\) is multiplicative.

Suppose (1.1) holds. Writing \(P=\sum_\alpha c_\alpha x^\alpha\) over the
finitely many multi-indices \(\alpha\) in its support, we obtain for every
\(r\ge1\)
\[
 P(1,2^r,3^r,\dots,m^r)
 =\sum_\alpha c_\alpha\prod_{k=1}^{m}\bigl(k^{\alpha_k}\bigr)^{r}
 =\sum_{\lambda\in\Lambda}d_\lambda\lambda^{\,r},
 \tag{3.1}
\]
where \(\Lambda\) is the finite set of distinct positive reals
\(\lambda=\prod_{k=1}^mk^{\alpha_k}\) arising, and
\(d_\lambda=\sum_{\alpha:\,\prod_k k^{\alpha_k}=\lambda}c_\alpha\) is the
corresponding sum of coefficients. Note \(d_1(n)=1=1^r\) is accounted for
by \(k=1\). Every integer \(r\ge1\) is realized by a squarefree integer,
for instance \(n=2\cdot3\cdots p_r\) (the product of the first \(r\) primes),
and on squarefree integers \(d_k(n)\) depends only on \(r=\Omega(n)\); so
(1.1) really does constrain the values of \(P\) at all points
\((1,2^r,\dots,m^r)\).

Condition (1.1) gives \(\sum_\lambda d_\lambda\lambda^r=\delta_{r,1}\) for
every integer \(r\ge1\), in particular
\(\sum_\lambda d_\lambda\lambda^r=0\) for all \(r\ge2\). The elements of
\(\Lambda\) are nonzero and distinct, so Lemma 2.1 yields \(d_\lambda=0\) for
all \(\lambda\). Hence \(P(1,2^r,\dots,m^r)=0\) for all \(r\), contradicting
the value \(1\) required at \(r=1\) (take \(n=2\)). \(\square\)

## 4. Proof of Theorem 1.2

If \(n\) is squarefree with \(\Omega(n)=r\) then \(\mu(n)=(-1)^r\). Writing
\(P=\sum_{\alpha,\beta}c_{\alpha,\beta}x^\alpha y^\beta\), we get for every
\(r\ge1\)
\[
 P(1,2^r,\dots,m^r,(-1)^r)
 =\sum_{\alpha,\beta}c_{\alpha,\beta}
   \Bigl((-1)^\beta\prod_k k^{\alpha_k}\Bigr)^{\!r}
 =\sum_{\gamma\in\Gamma}e_\gamma\gamma^{\,r},
 \tag{4.1}
\]
where \(\Gamma\) is the finite set of distinct nonzero reals
\(\gamma=(-1)^\beta\prod_k k^{\alpha_k}\) and \(e_\gamma\) the corresponding
coefficient sums. The same two applications as in §3, with Lemma 2.1 in the
form allowing negative \(\gamma\)'s, force all \(e_\gamma=0\) and contradict
the value \(1\) at \(r=1\). \(\square\)

## 5. Proof of Theorem 1.3

Suppose (1.3) holds. For a prime \(p\) we have \(d_2(p)=2\) and
\(\Lambda(p)=\log p\), so
\[
 P(2,\log p)=1\qquad\text{for every prime }p.
 \tag{5.1}
\]
The set \(\{\log p:p\text{ prime}\}\) is infinite and unbounded, so the
univariate polynomial \(y\mapsto P(2,y)\) takes the value \(1\) infinitely
often and is therefore identically \(1\):
\[
 P(2,y)=1\qquad\text{for all }y.
 \tag{5.2}
\]
On the other hand, if \(n\) is squarefree and composite with
\(\Omega(n)=r\ge2\), then \(d_2(n)=2^r\) and \(\Lambda(n)=0\), so
\[
 P(2^r,0)=0\qquad\text{for every integer }r\ge2.
 \tag{5.3}
\]
The set \(\{2^r:r\ge2\}\) is infinite, so the polynomial \(x\mapsto P(x,0)\)
vanishes infinitely often and is identically \(0\). Hence \(y\) divides
\(P(x,y)\) in \(\mathbb R[x,y]\), say \(P=yQ\), and then
\(P(2,y)=yQ(2,y)\) is divisible by \(y\). By (5.2) it equals \(1\), which is
not divisible by \(y\) — a contradiction. \(\square\)

*Remark.* The same conclusion holds with \(\log n\) in place of \(\Lambda(n)\):
for each \(r\ge2\) there are infinitely many squarefree composite \(n\) with
\(\Omega(n)=r\), and \(\log n\) takes infinitely many distinct values on
them, so \(P(2^r,\cdot)\) would vanish at infinitely many points and hence
be identically zero; then \(P(x,0)\equiv0\) as before, while (5.2) gives the
same contradiction.

## 6. Consequences and scope

1. **Boundedness is necessary.** The quadratic detector \(Q_C\) of [Q26] is
   valid on \(\{n\ge2:\Omega(n)\le C\}\), and Theorem 1.1 shows that no
   finite polynomial in divisor functions can be valid on all squarefree
   integers, let alone all integers. Thus some restriction such as
   \(\Omega(n)\le C\) (or a level-\(C\) sieve) is not an artefact of the
   construction but is required for **polynomial** detectors of this type.
   This restriction of scope is necessary: there *are* exact global
   non-polynomial identities for the prime indicator, for instance
   \(\mathbf1_{\{n\text{ prime}\}}=-\mu(n)\Lambda(n)/\log n\) (see [Q26]),
   which is why the theorem is stated for polynomials only.
2. **The obstruction is not the parity barrier.** Theorems 1.1–1.3 are
   elementary statements about polynomial identities; they use no sieve, no
   analytic input, and no hypothesis on primes. They should not be read as a
   proof of the sieve parity obstruction. What they do show is that the
   algebraic detector route cannot be upgraded to a global statement by
   enlarging the list of divisor functions used.
3. **What remains open here.** The statements above concern polynomial
   (equivalently, finite algebraic) expressions in finitely many divisor
   functions. They say nothing about transcendental expressions, about
   infinitely many divisor functions, or about non-algebraic detection.
   Two natural strengthenings follow from the same proofs: rational functions
   of \(d_1,\dots,d_m\) are excluded as well (multiply through by a
   denominator and apply the same pole argument), and adjoining
   \(\Omega(n)\) itself as an extra variable does not help (on squarefree
   integers \(\Omega(n)=r\) is already accounted for by the exponent of
   \(\lambda\), and the exponential-polynomial argument is unchanged).

## 7. Summary

No polynomial in finitely many of \(d_1,\dots,d_m\) detects the primes on
the squarefree integers; neither does one using \(\mu(n)\) in addition, nor
one in \((d_2(n),\Lambda(n))\). The proof reduces the claim on squarefree
integers to the exponential-polynomial identity
\(\sum_\lambda d_\lambda\lambda^r=\delta_{r,1}\) and rules it out by a pole
argument. Combined with [Q26] and [U26], this shows that the bounded-\(\Omega\)
restriction in the quadratic detector is necessary: global algebraic prime
detection of this finite polynomial kind is impossible.

## References

- [Q26] Twinsieve Working Group, *A quadratic prime detector in divisor
  functions on every bounded-\(\Omega\) layer*, this repository (2026).
- [U26] Twinsieve Working Group, *Uniqueness of the quadratic divisor prime
  detector on every bounded-\(\Omega\) layer*, this repository (2026).
