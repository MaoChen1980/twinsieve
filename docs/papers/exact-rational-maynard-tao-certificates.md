# Exact rational certificates for finite-dimensional Maynard–Tao variational bounds

**Twinsieve Working Group**

**Status:** unreviewed research note, 2026-12-26. This note gives a reproducible
certificate method and explicit finite-dimensional lower bounds. It does not
prove the twin-prime conjecture, does not improve any published record on
bounded prime gaps, and does not claim priority over high-precision internal
computations.

## Abstract

For the Maynard–Tao sieve weight
\[
 I_k(F)=\int_{\Delta_k}F(t)^2\,dt,\qquad
 J_k(F)=\int_{\Delta_{k-1}}
 \Bigl(\int_0^{1-\sum_{j<k}t_j}F(t_1,\ldots,t_{k-1},u)\,du\Bigr)^2
 dt_1\cdots dt_{k-1},
\]
and \(M_k(F)=k J_k(F)/I_k(F)\) for symmetric \(F\), we record exact rational
Gram matrices on the symmetric-monomial space
\(m_\lambda\), \(|\lambda|\le d\).  If \(c\in\mathbb Q^n\) and
\(I_k(F)=c^TAc\), \(J_k(F)=c^TBc\), then the integer inequalities
\[
 c^TAc>0,\qquad k\,c^TBc-T\,c^TAc>0
\]
prove \(M_k(F)>T\) with no floating-point input.  We give explicit certificates
at \((k,d)=(4,8),(4,9),(4,10),(5,10),(5,11),(6,9),(6,10)\), and a
\(k=105\) Krylov-subspace certificate.  The \(k=4,5\) values exceed the
five-decimal lower bounds printed in Polymath8b Table 3; this is a statement
about the printed decimals, not a claim against unprinted high-precision
computations.  All values remain far below the threshold \(M_k>4\) relevant to
the Bombieri–Vinogradov level, and no prime-gap consequence is asserted.

## 1. Variational quantities

Put
\[
 \Delta_k=\{t\in\mathbb R_{\ge0}^k:\ |t|:=\sum_{i=1}^k t_i\le1\}.
\]
For a symmetric polynomial \(F\) on \(\Delta_k\) define \(I_k(F)\) and \(J_k(F)\)
as in the abstract.  We write
\[
 M_k(F)=\frac{kJ_k(F)}{I_k(F)}.
\]
For non-symmetric \(F\) one puts \(J_k^{(i)}(F)\) for the integral of the
\(i\)-th marginal and \(\mathcal M_k=\sup_F\sum_{i=1}^kJ_k^{(i)}(F)/I_k(F)\);
the present symmetric \(F\) gives the same quotient.  For the Probabilistic
Method context and the threshold \(M_k>4\), see Maynard [M13], Propositions
4.1–4.3, and Polymath8b [P14b], Theorem 3.8 and Table 3.  We use the
normalization of Maynard: \(M_k>4\) at level \(1/2\) is sufficient for at
least two primes, while \(M_k=4\) is not.

## 2. Exact symmetric-monomial Gram matrices

Let \(\lambda\) be a partition; after padding it by zeros to length \(k\), let
\(\operatorname{Orb}(\lambda)\) be the set of distinct permutations of the
padded vector.  The symmetric monomial is
\[
 m_\lambda(t)=\sum_{\alpha\in\operatorname{Orb}(\lambda)}t^\alpha,
 \qquad t^\alpha=\prod_{i=1}^k t_i^{\alpha_i}.
\]
The Dirichlet integral on the simplex is
\[
 \int_{\Delta_k}t^\alpha\,dt=\frac{\prod_i\alpha_i!}{(k+|\alpha|)!}.
 \tag{2.1}
\]
Consequently, with
\(A_{\lambda\mu}=\int_{\Delta_k}m_\lambda m_\mu\) and
\(B_{\lambda\mu}=J_k(m_\lambda,m_\mu)\) (the second argument is polarized),
\[
 A_{\lambda\mu}
 =\frac{1}{(k+|\lambda|+|\mu|)!}
   \sum_{\alpha\in\operatorname{Orb}(\lambda)}
        \sum_{\beta\in\operatorname{Orb}(\mu)}
        \prod_{i=1}^k(\alpha_i+\beta_i)!,
 \tag{2.2}
\]
\[
 B_{\lambda\mu}
 =\frac{1}{(k+|\lambda|+|\mu|+1)!}
   \sum_{\alpha,\beta}
   \frac{(\alpha_k+\beta_k+2)!}{(\alpha_k+1)(\beta_k+1)}
   \prod_{i=1}^{k-1}(\alpha_i+\beta_i)!.
 \tag{2.3}
\]
Both matrices are rational and can be built with exact integer arithmetic.
For example \(I_k(1)=1/k!\), \(J_k(1)=2/(k+1)!\), hence
\(M_k(1)=2k/(k+1)\).  At \(k=2\) this gives \(4/3\), the constant-function
Rayleigh quotient, not the optimal \(M_2\).

## 3. Rational Rayleigh certificates

Put \(F=\sum_i c_i m_{\lambda_i}\), \(c=(c_i)\in\mathbb Q^n\), and write
\(I_k(F)=c^TAc\), \(J_k(F)=c^TBc\).

**Lemma 3.1.** If \(c^TAc>0\) and, for a rational \(T\),
\[
 k\,c^TBc-T\,c^TAc>0,
 \tag{3.1}
\]
then \(M_k(F)>T\).

The proof is immediate from
\(M_k(F)=k(c^TBc)/(c^TAc)\) and the positivity of \(c^TAc\).  In machine
verification, \(A\) can be certified positive definite by an exact
\(LDL^\top\) decomposition (all pivots positive), and (3.1) is an inequality
between integers after clearing denominators.  No eigenvalue routine is
used in the verification step; a floating-point eigensolver may only be used
to propose the rational vector \(c\).

Because \(A\) is the Gram matrix of linearly independent polynomials,
\(c^TAc>0\) is automatic for \(c\ne0\).  Clear denominators by writing
\(c=n/Q\); the sign of \(c^TAc\) and of (3.1) is the sign of the corresponding
integer quadratic forms.

## 4. Explicit certificates

The following rational lower bounds are produced by the preceding elementary
lemma.  Here \(N\) is the number of partitions of integers at most \(d\)
having at most \(k\) parts (the dimension of the symmetric-monomial space),
and the displayed rational number is \(k\,c^TBc/(c^TAc)\).

| \(k\) | \(d\) | \(N\) | certified strict lower bound | decimal |
|---:|---:|---:|---:|---:|
| 4 | 8 | 53 | \(>9227/5000=1.84540\) | \(1.845406427010282\ldots\) |
| 4 | 9 | 71 | \(>9227/5000=1.84540\) | \(1.845407546931628\ldots\) |
| 4 | 10 | 94 | \(>9227/5000=1.84540\) | \(1.845407824184112\ldots\) |
| 5 | 10 | 113 | \(>100357/50000=2.00714\) | \(2.007144329761218\ldots\) |
| 5 | 11 | 150 | \(>100357/50000=2.00714\) | \(2.007144898217582\ldots\) |
| 6 | 9 | 90 | \(>21437/10000=2.1437\) | \(2.143731718828864\ldots\) |
| 6 | 10 | 125 | \(>21437/10000=2.1437\) | \(2.143738886874999\ldots\) |

For illustration, the rational certificates at \((4,10)\), \((5,11)\) and
\((6,10)\) are respectively
\[
 \begin{aligned}
 M_4&=\frac{86276609448927106703000499760344535867991073}
             {46752055734385723995428703771959271150538900},\\
 M_5&=\frac{316197030740231170286128801745661339245298944371}
             {157535727002582437332026259749191060716749117604},\\
 M_6&=\frac{844288660118869251598500249549488074050535263541}
             {393839317506441930025901653244717916141524250411}.
 \end{aligned}
\]
All three fractions are exact values of the corresponding rational Rayleigh
quotients.  The law of the table is not monotone in \(d\) for fixed \(k\) as a
statement about the supremum; only the strict lower bounds are asserted.

At \(k=105\), a Krylov-space calculation in the 11-dimensional space
\(\operatorname{span}\{\mathbf1,L\mathbf1,\ldots,L^{10}\mathbf1\}\)
(\(L\) the symmetric Markoff operator) gives the exact rational value
\[
 M_{105}(F)
 =\frac{25493690069863529897522980041497516724184702428418794190263220602512104022669229932676983}
        {6226501114223019171761460048393917580300252613562132573954756556022856894669639978286050}
 >\frac{409}{100}.
\]
The denominator was cleared and checked as an integer identity.  This is not
a new \(M_{105}>4\); that inequality was already proved by Maynard [M13],
Proposition 4.3(2).  Nor is it a world record: Polymath8b [P14b] records, for
example, \(M_{100}\ge4.46424\) and \(M_{60}\ge4.09101\).  The current
certificate is stronger than the printed value \(4.0020697\ldots\) of the
original 42-dimensional \(P_1,P_2\) family, but it is still only a
finite-dimensional lower bound.

## 5. Relation to printed values

Polymath8b [P14b], Table 3, lists the five-decimal values
\[
 M_4\ge1.84540,\qquad M_5\ge2.00714.
\]
The \(k=4\) and \(k=5\) certificates above are strictly larger than these
printed decimal values.  Table 3 is printed to five decimals and gives no
error information about the authors' underlying high-precision
calculations.  Hence we make no claim of a new record or of priority over
those calculations.  Likewise, no claim of a new record is made for
\(k=6\) or \(k=105\).

The certificates of this note are mathematically elementary: the only
ingredients are the Dirichlet integral (2.1), positive-definite Gram
matrices, and Lemma 3.1.  Their value is reproducibility and independence
from floating-point decisions.  They give no new bound on \(H_1\): in
particular \(M_k\le k\log k/(k-1)\) remains far below \(4\) for \(k=4,5,6\),
and the known \(k=105\) admissible tuple has diameter \(600\).

## References

- [M13] J. Maynard, *Small gaps between primes*, Ann. of Math. (2) **181**
  (2015), 383–413; arXiv:1311.4600v3, Propositions 4.1–4.3.
- [P14b] D. H. J. Polymath, *Variants of the Selberg sieve, and bounded
  intervals containing many primes*, Res. Math. Sci. **1** (2014), Art. 12;
  arXiv:1407.4897v4, Theorem 3.8, Table 3.
- [W26] M. N. Walsh, *Shifted convolutions of divisor functions*,
  arXiv:2610.40439v2 (preprint, 2026).  This is not used in the certificates;
  it is background for the broader shifted-correlation problem.
