# Squarefree collapse: the layer reduction of the twin-prime count and the minimum missing input

**Twinsieve Working Group**

**Status:** unreviewed research note, 2026-12-26. This note corrects the
framing of the preceding notes and proves an exact layer reduction. It does
not prove the twin-prime conjecture and gives no new \(H_1\) bound.

## Abstract

Earlier notes in this series described the twin-prime indicator produced by
the quadratic detector \(Q_C\) as a *four-factor* divisor correlation lying
outside Walsh's bilinear theorem. We show that this framing is misleading
once squarefreeness is used, and we prove the correct statement.

On squarefree integers \(d_k(n)=k^{\Omega(n)}\), so
\(d_{k_1}(n)d_{k_2}(n)=d_{k_1k_2}(n)\); consequently every polynomial in
\(d_1,\dots,d_m\) is a *linear* combination of single divisor functions, and
\(Q_C(n)Q_C(n+2)\) is a **two-point (bilinear) divisor correlation**
\(\sum_{\lambda,\mu}c'_\lambda c'_\mu d_\lambda(n)d_\mu(n+2)\) with index set
\(\{\lambda=kl:k,l\le C\}\subset\{1,\dots,C^2\}\). Since the non-squarefree
contribution is \(o(x/(\log x)^2)\), this yields an exact reduction of the
twin-prime count to finitely many two-point correlations on a rough
squarefree layer. The genuine obstructions are then: the sifting restriction,
which demands arithmetic-progression uniformity and introduces a sieve
constant different from the twin-prime constant; and the requirement of
*absolute* accuracy \(o(x/(\log x)^2)\) rather than a logarithmic saving.

We also prove that no Selberg square weight can act as a prime indicator on
\([1,x]\), and we isolate a minimum missing-input statement \((\mathrm{MI}_C)\)
and prove that it implies the twin-prime asymptotic, while remaining at least
as strong as the conjecture itself.

## 1. Squarefree collapse

For \(n\ge2\) write \(\Omega(n)\) for the number of prime factors with
multiplicity and \(d_k(n)\) for the \(k\)-fold divisor function.

**Lemma 1.1.** If \(n\) is squarefree and \(\Omega(n)=r\), then
\(d_k(n)=k^r\) for every \(k\ge1\). Hence
\[
 d_{k_1}(n)d_{k_2}(n)=d_{k_1k_2}(n)
 \tag{1.1}
\]
for all \(k_1,k_2\ge1\), and more generally
\(\prod_{i=1}^{t}d_{k_i}(n)=d_{k_1\cdots k_t}(n)\).

*Proof.* For a prime \(p\), \(d_k(p)=k\), and \(d_k\) is multiplicative; so on
a product of \(r\) distinct primes \(d_k(n)=k^r\). Then
\(d_{k_1}(n)d_{k_2}(n)=(k_1k_2)^r=d_{k_1k_2}(n)\). \(\square\)

**Proposition 1.2 (collapse of polynomial detectors).** Let \(Q\) be a
polynomial in \(d_1,\dots,d_m\). Then there are finitely many \(\lambda\ge1\)
and coefficients \(c'_\lambda\) with
\[
 Q(n)=\sum_{\lambda}c'_\lambda d_\lambda(n)\qquad\text{for every squarefree }n.
 \tag{1.2}
\]
For the quadratic detector \(Q_C\) of [Q26], which is a quadratic polynomial
in \(d_1,\dots,d_C\), the index set may be taken as
\[
 \Lambda_C=\{k_1k_2:1\le k_1,k_2\le C\}\subset\{1,\dots,C^2\}.
 \tag{1.3}
\]

*Proof.* Write \(Q=\sum_\alpha a_\alpha\prod_kd_k^{\alpha_k}\). On squarefree
\(n\) with \(\Omega(n)=r\), Lemma 1.1 gives
\(\prod_kd_k(n)^{\alpha_k}=\bigl(\prod_kk^{\alpha_k}\bigr)^r
=d_{\prod_kk^{\alpha_k}}(n)\); grouping equal values of
\(\lambda=\prod_kk^{\alpha_k}\) yields (1.2). For a quadratic \(Q_C\) in
\(d_1,\dots,d_C\) only products of at most two indices occur, giving (1.3).
\(\square\)

**Example 1.3.** For \(C=3\), \(\Lambda_3=\{1,2,3,4,6,9\}\) and
\[
 Q_3=18\,d_1-21\,d_2+5\,d_3+6\,d_4-\tfrac{17}{6}d_6+\tfrac13 d_9
 \qquad\text{on squarefree }n,
 \tag{1.4}
\]
verified exactly on all squarefree \(n<4000\).

**Corollary 1.4.** On squarefree \(n,n+2\),
\[
 Q_C(n)Q_C(n+2)=\sum_{\lambda,\mu\in\Lambda_C}c'_\lambda c'_\mu\,
 d_\lambda(n)d_\mu(n+2).
 \tag{1.5}
\]
Thus the object needed to count twin primes is a finite linear combination of
**two-point** divisor correlations \(d_\lambda(n)d_\mu(n+2)\) with
\(\lambda,\mu\le C^2\).

This corrects the statement in [Q26, §4] that the detector product is a
four-factor correlation lying outside Walsh's theorem: the four-factor form
is an artefact of not using squarefreeness, and once squarefreeness is
imposed the correlation is of exactly the shape treated by [W26].

## 2. The non-squarefree part is negligible

**Lemma 2.1.** Let \(k,l\ge1\) be fixed, \(z=x^\alpha\) with fixed
\(\alpha>0\). Consider \(n\le x\) with **both \(n\) and \(n+2\) \(z\)-rough**,
but with \(n\) or \(n+2\) not squarefree. Their contribution to
\(\sum_{n\le x}d_k(n)d_l(n+2)\) is
\[
 \ll_{k,l}x(\log x)^{O(1)}\sum_{p>z}\frac1{p^2}
 \ll_{k,l,\alpha}x^{1-\alpha+o(1)}=o\!\left(\frac{x}{(\log x)^2}\right).
 \tag{2.1}
\]

This is the elementary estimate recorded in [D26, (4.10)–(4.12)], proved there
by a first-moment bound for \(d_k\) and \(\max_{N\le x+2}d_l(N)\le x^{o(1)}\).
**The hypothesis that both \(n\) and \(n+2\) are \(z\)-rough is essential**:
if only \(n\) is required to be \(z\)-rough, the statement is false. Indeed
take \(k=l=1\) and let \(n\le x\) run over primes with \(n>z\) and
\(9\mid n+2\); by Dirichlet's theorem there are
\(\sim\frac{x}{6\log x}\) such \(n\), and each has \(n+2\) non-squarefree, so
the contribution is \(\gg x/\log x\), not \(o(x/\log^2x)\). (This corrects
the abbreviated wording of [D26, (4.10)], where the proof itself uses
\(p>z\) in both cases; see the erratum note there.)

## 3. Exact layer reduction

For \(\lambda,\mu\in\Lambda_C\) and \(z=x^{1/C}\) put
\[
 M^{(z)}_{\lambda,\mu}(x)=\sum_{n\in\mathcal S_z(x)}d_\lambda(n)d_\mu(n+2).
 \tag{3.1}
\]

**Theorem 3.1 (layer reduction).** For every fixed \(C\ge2\),
\[
 \pi_2(x)=\sum_{\lambda,\mu\in\Lambda_C}c'_\lambda c'_\mu\,
 M^{(z)}_{\lambda,\mu}(x)+o\!\left(\frac{x}{(\log x)^2}\right),
 \qquad z=x^{1/C},
 \tag{3.2}
\]
where \(c'_\lambda\) are the coefficients of \(Q_C\) in (1.2).

*Proof.* For \(n\in\mathcal S_z(x)\) every prime factor of \(n(n+2)\) exceeds
\(z=x^{1/C}\), so \(\Omega(n),\Omega(n+2)<C\) and \(Q_C(n)=1_{\{n\text{
prime}\}}\) holds exactly on \(\mathcal S_z(x)\) by [Q26]. By (1.5) the
left-hand side of (1.5) summed over \(\mathcal S_z(x)\) equals the number of
twin prime pairs in \(\mathcal S_z(x)\), which differs from \(\pi_2(x)\) by
\(O(z)=o(x/(\log x)^2)\); and by Lemma 2.1 restricting to squarefree pairs
costs \(o(x/(\log x)^2)\). \(\square\)

Theorem 3.1 is an exact identity up to the stated error: the entire
twin-prime asymptotic is equivalent to evaluating finitely many two-point
correlations on the \(z\)-rough squarefree layer to absolute accuracy
\(o(x/(\log x)^2)\).

## 4. A Selberg square weight cannot be a prime indicator

Recall the standard sieve weight \(w(n)=\bigl(\sum_{d\mid n,\,d\le R}
\lambda_d\bigr)^2\).

**Theorem 4.1.** Let \(x\) be large and \(R\le\sqrt x/2\). Then there is no
choice of coefficients \(\lambda_d\) for which \(w(n)=\mathbf1_{\{n\text{
prime}\}}\) for all \(n\le x\).

*Proof.* By Bertrand's postulate there is a prime \(p\) with \(R<p\le\sqrt x\).
Then \(p^2\le x\) and the only divisor of \(p^2\) not exceeding \(R\) is
\(1\), so \(w(p^2)=\lambda_1^2\). If \(\lambda_1\ne0\) then \(w(p^2)\ne0\),
but \(p^2\) is composite, so \(w\) is not the prime indicator. If
\(\lambda_1=0\), then for every \(n\le x\) all of whose prime factors exceed
\(R\) the only divisor \(\le R\) is \(1\) and hence \(w(n)=0\); this includes
the primes \(p\) with \(R<p\le x\), where the prime indicator requires
\(w(p)=1\). Both cases are contradictions. \(\square\)

Moreover, since \(w(n)=\lambda_1^2\) for every \(n\le x\) with least prime
factor exceeding \(R\), a real-coefficient weight with \(\lambda_1=1\)
overcounts: \(\sum_{n\le x}w(n)\) is at least the number of \(R\)-rough
integers up to \(x\), which by the prime number theorem is
\(\ge(1+\log\frac{1-\eta}{\eta}+o(1))\frac{x}{\log x}\) when \(R=x^\eta\),
\(\eta<1/2\) (the primes contribute \(\sim x/\log x\) and the semiprimes
\(pq\le x\) with \(p,q>R\) contribute
\(\sim\frac{x}{\log x}\log\frac{1-\eta}{\eta}\)). This quantifies the
familiar fact that a Selberg weight is a majorant with the wrong constant;
it closes the "modified truncation" possibility left open in [N26, §7] for
the particular square weights considered here.

## 5. The minimum missing input

**Definition 5.1.** For fixed \(C\ge2\) let \((\mathrm{MI}_C)\) be the
statement:
1. for every \(\lambda,\mu\in\Lambda_C\) there is an explicit
   \(M^*_{\lambda,\mu}(x)\) with
   \(M^{(z)}_{\lambda,\mu}(x)=M^*_{\lambda,\mu}(x)+o(x/(\log x)^2)\);
2. the finite combination satisfies
   \(\sum_{\lambda,\mu}c'_\lambda c'_\mu M^*_{\lambda,\mu}(x)
   =2C_2x/(\log x)^2+o(x/(\log x)^2)\), where \(C_2\) is the twin-prime
   constant.

**Proposition 5.2.** \((\mathrm{MI}_C)\) implies
\(\pi_2(x)=2C_2x/(\log x)^2+o(x/(\log x)^2)\).

*Proof.* Immediate from Theorem 3.1 and the finite error ledger: a finite sum
of \(o(x/(\log x)^2)\) errors is \(o(x/(\log x)^2)\). \(\square\)

**Proposition 5.3.** \((\mathrm{MI}_C)\) is at least as strong as the
twin-prime asymptotic: given \((\mathrm{MI}.1)\) and the value of \(\pi_2\),
the combination in \((\mathrm{MI}.2)\) is determined. Hence no proof of
\((\mathrm{MI}_C)\) can be easier than a proof of the conjecture; the
reduction in Theorem 3.1 simplifies the *shape* of the required analytic
input but not its strength.

**Remark 5.4 (why the natural candidates fail).**
1. *Walsh-type log-saving is insufficient twice over.* First, the layer
   restriction cannot be replaced by a naive density factor: at
   \(z=x^{1/2}\) the density model gives \(4e^{-2\gamma}\approx1.261\) times
   the true local count, a constant-factor error far larger than
   \(o(x/(\log x)^2)\). Second, the required absolute error
   \(o(x/(\log x)^2)\) from a main term of size \(x(\log x)^{\lambda+\mu-2}\)
   demands a log-saving \(\delta>\lambda+\mu\), whereas [W26] supplies some
   unspecified \(\eta(\lambda,\mu)>0\).
2. *Relative accuracy is far too weak*: an error of relative size
   \(o(1)\) on terms of size \(x(\log x)^{\lambda+\mu-2}\) is
   \(x(\log x)^{\lambda+\mu-2}\), which for \(\lambda=\mu=9\) is
   \(x(\log x)^{16}\), enormously larger than the target.
3. *Exact cancellation is invisible termwise*: the identity (1.5) is exact,
   but it does not follow from the leading terms of the individual
   correlations.

## 6. What is proved, and what is not

Proved here: the squarefree collapse (1.1)–(1.5), the negligible
non-squarefree contribution (2.1), the exact layer reduction (3.2), the
impossibility of a Selberg square weight as a prime indicator (Theorem 4.1),
and the implication \((\mathrm{MI}_C)\Rightarrow\) twin-prime asymptotic
together with its strength (Propositions 5.2–5.3). The numerical values in
Example 1.3 and the collapse identity were verified by exact rational
computation on all squarefree \(n<4000\).

Not proved, and not claimed: any asymptotic for the two-point correlations
\(M^{(z)}_{\lambda,\mu}\), any case of \((\mathrm{MI}_C)\), the twin-prime
conjecture, or any new bound on \(H_1\). The correction made here is to the
framing: the obstruction is not the number of divisor factors in the
correlation, but the sifting restriction, the sieve constant, and the demand
for absolute precision.

## References

- [Q26] Twinsieve Working Group, *A quadratic prime detector in divisor
  functions on every bounded-\(\Omega\) layer*, this repository (2026).
- [D26] Twinsieve Working Group, *Divisor-moment parity detectors: squarefree
  interpolation, prime-power obstruction, and a sieve-constant barrier*,
  this repository (2026).
- [N26] Twinsieve Working Group, *No global finite polynomial prime detector*,
  this repository (2026).
- [W26] M. N. Walsh, *Shifted convolutions of divisor functions*,
  arXiv:2610.40439v2 (preprint, 2026), Theorem 1.1.
