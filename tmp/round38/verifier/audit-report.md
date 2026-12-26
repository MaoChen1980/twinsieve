# Independent audit: `docs/papers/quadratic-divisor-prime-detector.md`

Reviewed snapshot: SHA256 `ABCDF3A4DEC098F199A47ED88E07456672CDE7426A59FE0DD594813E8EFA44E8`
(LastWriteTime 2026-12-26 03:26:19 +08:00; copy saved as
`quadratic-divisor-prime-detector.snapshot.md` in this directory).

All writes are confined to `tmp/round38/verifier/`. `docs/` was not modified.

## Verdict: **ACCEPT** (main mathematics correct; minor wording/domain/citation
corrections recommended)

No counterexample was found to (1.2), (1.3), (1.5), (2.2), (2.4), (2.6), (2.7),
or to Theorem 3.1 as literally stated. The requested SOS distinction is
resolved correctly by the phrase "SOS polynomial \(Q\in\mathbb R[d_1,\dots,d_C]\)":
the lower bound is about global nonnegativity on all of \(\mathbb R^C\), and
is **not** valid under nonnegativity on realized values only. There are several
precise issues that should nevertheless be fixed (score: minor revision, not
reject).

Exact checks: `check_quadratic_detector.py` (SymPy 1.13.1). It checks, for
\(C=2,\dots,8\), every profile \((\lambda_1,\ldots,\lambda_\ell)\vdash r\),
\(1\le r\le C\) (3, 6, 11, 18, 29, 44, 66 profiles respectively): the
interpolated \(L_C,M_C\), the pointwise values \(L_C=\mu\),
\(M_C=[s]d_s(n)\), \(Q_C=-L_CM_C=\mathbf 1_{\text{prime}}\). All pass. It also
checks (2.6), (2.7), \(d_{-1}=\mu\), \([s]d_s\), the squarefree \(A_C\), the
\(Q_C\) degree in formal variables, and \(\deg Q_C^2=4\).

---

## 1. The divisor polynomial and the global identity (correct)

- \(d_s(n)=\prod_i \binom{s+a_i-1}{a_i}\) has degree
  \(\Omega(n)=\sum a_i\), leading coefficient \(1/\prod a_i!\), and (for
  \(n\ge2\)) constant term \(0\). For \(n=1\), \(d_s(1)=1\), degree \(0\).
- At \(s=-1\):
  \( \binom{a-2}{a}=-1\) for \(a=1\), \(0\) for \(a\ge2\), hence
  \(d_{-1}(n)=\prod_i\mu(p_i^{a_i})=\mu(n)\) (including \(n=1\)).
- \(d_s(p^a)=\frac{s}{a}\prod_{j=1}^{a-1}(1+s/j)\), so
  \([s]d_s(p^a)=1/a\); \(d_s(n)\) is divisible by \(s^{\omega(n)}\), hence
  \([s]d_s(n)=0\) when \(\omega(n)\ge2\), and for \(n=1\) it is \(0\).
- Therefore \(-d_{-1}(n)[s]d_s(n)\) equals \(1\) at primes and \(0\) at
  non-prime \(n\ge2\) (for \(n=p^a,a\ge2\), \(d_{-1}=0\); for
  \(\omega\ge2\), \([s]d_s=0\)). The global identity is correct.

## 2. Reduction on \(\{\Omega\le C\}\) (correct)

For \(n\ge2\) with \(\Omega(n)\le C\), \(s\mapsto d_s(n)\) is a degree-\(\le C\)
polynomial vanishing at \(0\). Evaluation at \(1,\dots,C\) is an isomorphism
on this \(C\)-dimensional space, so both \(d_{-1}\) and \([s]\) are rational
linear combinations of \(d_1,\dots,d_C\). Thus \(L_C,M_C\) are legitimate
linear forms; \(Q_C=-L_CM_C\) is rank **at most one as a bilinear product**,
i.e. a product of two linear forms (see terminology warning in §6 below).

Formula (2.2) checked symbolically. In fact Lagrange extrapolation gives

\[
L_C(n)=\sum_{j=1}^{C}(-1)^j\binom{C+1}{j+1}d_j(n),
\]

and using \(d_1(n)=1\) and
\(\binom{C+1}{j+1}=\binom{C+1}{C-j}\) gives exactly (2.2). Similarly

\[
M_C(n)=\sum_{j=1}^{C}(-1)^{j-1}\frac{\binom{C}{j}}{j}\,d_j(n)
\]

(not printed in the paper, but correct for all \(C\); e.g. \(C=2\):
\(2-\frac12d_2\), \(C=3\): \(3-\frac32d_2+\frac13d_3\), matching (2.5)).
No error in (2.2) or (2.4).

## 3. Examples (2.6), (2.7) (correct)

Direct substitution over all profiles with \(\Omega\le3\):

| profile | \(d_2,d_3\) | RHS (2.6) |
|---|---|---|
| \((1)\) (prime) | \(2,3\) | \(1\) |
| \((2)\) \(p^2\) | \(3,6\) | \(0\) |
| \((1,1)\) \(pq\) | \(4,9\) | \(0\) |
| \((3)\) \(p^3\) | \(4,10\) | \(0\) |
| \((2,1)\) \(p^2q\) | \(6,18\) | \(0\) |
| \((1,1,1)\) \(pqr\) | \(8,27\) | \(0\) |

For \(C=2\): \(d_2=2,3,4\) gives \(1,0,0\), so (2.7) is correct. The phrase
"the two profiles with \(\Omega=3\)" after already listing \(p^3\) is slightly
untidy but correct if read as the remaining two profiles \(p^2q,pqr\).

## 4. Theorem 3.1: SOS degree 4 (correct; clarify the global domain)

- **Upper bound.** \(Q_C^2\) is a square in \(\mathbb R[d_1,\dots,d_C]\), hence
  SOS, and (2.4) gives \(Q_C^2=1\) at primes and \(0\) at composites with
  \(\Omega\le C\). Its total degree is exactly \(4\): \(Q_C=-L_CM_C\) is a
  product of two nonzero affine forms; its degree-2 leading part is nonzero,
  and the square has nonzero degree-4 leading part. Verified for \(C=2,\dots,6\).
- **Lower bound.** For a globally nonnegative quadratic \(Q\), its zero set is
  an affine subspace (translate to a zero \(x_0\): \(Q(x_0+h)=h^{T}Ah\) with
  \(A\succeq0\)). If \(Q\) vanishes at
  \(b=v_C(p^2)=\frac12(a+c)\) and \(c=v_C(pq)\), it vanishes on the line
  through \(b,c\), hence at \(a=v_C(p)=2b-c\), contradicting \(Q(a)=1\).
  This is exactly [A26, Theorem 5.1] with \(m=C\). SOS polynomials of total
  degree \(0\) or \(1\) cannot work; a degree-\(\le3\) SOS is a sum of squares
  of affine forms (a nonzero SOS has even degree), so ruling out degree \(2\)
  suffices. The paper's citation of Theorem 5.1 covers this; adding the
  one-line "degree 3 is automatically degree 2" remark would make the proof
  self-contained.
- **"Global nonnegative" is essential and is correctly built into the
  theorem.** If one only required nonnegativity on the realized vectors
  \(\{v_C(n):n\ge2,\Omega(n)\le C\}\), then \(Q_C\) itself is a degree-2
  nonnegative (indeed \(\{0,1\}\)-valued) detector, so "minimal SOS degree 4"
  would be false. SOS in the polynomial ring means nonnegative on all of
  \(\mathbb R^C\); the zero-set argument uses this globally. Recommendation:
  add one explicit sentence "here globally nonnegative means nonnegative on
  all of \(\mathbb R^C\); nonnegativity only on realized vectors would not
  suffice (Q_C itself is a degree-2 counterexample in that weaker sense)."
  The theorem statement is not wrong as written.
- Minor imprecision in the proof of non-global-nonnegativity of \(Q_C\):
  "contains the factor \(\mu(n)\), which changes sign" is heuristic. As a
  formal polynomial \(Q_C=-L_CM_C\) is a product of two nonconstant affine
  forms and is indefinite; e.g. for \(C=3\),
  \(Q_3(400,1700)=-9646/3<0\). On the realized layer, \(L_C=\mu\), and the
  actual \(Q_C\) values are \(0,1\).

## 5. Section 4 and the squarefree subset (accurate with small fixes)

- On squarefree \(n\) with \(r=\Omega(n)\le C\), \(d_j(n)=j^r\), so \(Q_C\)
  depends only on \(r\); indeed \(Q_C=1\) for \(r=1\) and \(0\) for
  \(2\le r\le C\). Checked.
- There does exist a single linear combination of \(d_1,\dots,d_C\)
  representing \(\delta_{r,1}\) for \(r=1,\dots,C\): the Vandermonde
  matrix \((j^r)_{1\le r,j\le C}\) is invertible. In fact one may take
  \[
  A_C(n)=M_C(n)=\sum_{j=1}^{C}(-1)^{j-1}\frac{\binom{C}{j}}{j}d_j(n),
  \]
  because \(\sum_{j=1}^C(-1)^{j-1}\binom{C}{j}j^{r-1}=0\) for
  \(2\le r\le C\) and \(=1\) for \(r=1\). This is **not** the squarefree
  detector printed in [D26, §2.1], which uses \(C+1\) coefficients
  \(c_1,\dots,c_{C+1}\) (for \(C=2\): \((-5/2,4,-3/2)\)); the new
  \(C\)-term choice is \(A_2=(2,-1/2)\). Thus "this is the Lagrange detector
  of the companion note" is not literally accurate; say "a Vandermonde/
  Lagrange linear combination" or identify it with \(M_C\), and cite
  [D26, §2.1] only for the \(C+1\)-term version.
- The identity \( \mathbf1_{\{n,n+2\ \text{prime}\}}=A_C(n)A_C(n+2)\) holds
  only on the intersection of the squarefree set with
  \(2\le n,\ \Omega(n),\Omega(n+2)\le C\); state this. It is rank-one as a
  bilinear form and is the squarefree regime of [D26, §3], which also notes
  the expression is not a prime indicator outside squarefree bounded-\(\Omega\)
  integers. This does not contradict [A26, Theorem 3.1]: that no-go is for
  all \(\Omega\le2\) integers and uses \(p^2\) (the vector \(b\)), which the
  squarefree restriction removes.
- The four-factor claim is correct: expanding
  \(Q_C(n)Q_C(n+2)\) gives a finite sum of
  \(d_{k_1}(n)d_{k_2}(n)d_{l_1}(n+2)d_{l_2}(n+2)\), \(k_i,l_j\le C\)
  (terms with fewer factors are absorbed using \(d_1=1\)). [W26, Theorem
  1.1] is only for fixed \(k,l\) two-factor sums, not this object.
  "and its proposed arithmetic-progression extensions" is uncited in the
  reference list; either give a source (e.g. [D26, §5]) or delete "proposed".

## 6. Required/minor corrections

1. **\(n=1\) boundary counterexample to the domain as written in §4.**
   (4.1) says "on \(\Omega(n),\Omega(n+2)\le C\)" without \(n\ge2\). At
   \(n=1\): \(d_j(1)=1\), \(L_C(1)=-C\),
   \(M_C(1)=H_C=\sum_{j=1}^C1/j\), so
   \(Q_C(1)=C H_C>0\), while \(Q_C(3)=1\). Thus the RHS of (4.1) is
   \(C H_C\) (e.g. \(3\) for \(C=2\)) but the LHS is \(0\) (1 is not prime).
   Fix by stating \(n\ge2\) (or \(n\ge3\)) and defining every "layer" as
   \(\{n\ge2:\Omega(n)\le C\}\). The abstract's "on every layer
   \(\{\Omega(n)\le C\}\)" (which includes \(n=1\)) and the summary's
   "every layer \(\Omega\le C\)" should be aligned likewise. The main
   statements (2.1), (2.4), (3.1) already have \(1\le\Omega\) so are safe.
2. **"rank-one quadratic" terminology.** \(Q_C=-L_CM_C\) is a product of two
   distinct affine linear forms; its homogeneous degree-2 part has symmetric
   rank \(2\) for \(C\ge3\) (e.g. \(C=3\): \(6d_2^2-\frac{17}{6}d_2d_3+
   \frac13d_3^2\), matrix determinant \(-1/144\ne0\)). A rank-one quadratic
   form would be a square and would already be a degree-2 SOS, contradicting
   the paper's own nonnegativity claim. Replace "rank-one quadratic" by
   "product of two linear forms" / "rank-one *bilinear* factorization"
   (define the sense), notably in the abstract, §2, and §5.
3. **Citations.** Use the tags from the reference list: [A26, Theorem 5.1]
   for the SOS lower bound (not the bare slug), [D26, §2.1 and §3] for the
   squarefree linear detector and bilinear expression, [W26, Theorem 1.1]
   for Walsh. "the companion note" is ambiguous between [A26] and [D26].
4. **Univariate-degree wording.** "the apparent exponential degree growth in
   \(\tau\)" is not the minimal univariate degree. The minimal degree is
   \(|\mathcal D_C|\), and \(|\mathcal D_C|\le\sum_{r\le C}p(r)\), which is
   subexponential; the exponential \(2^C-2\) is only the degree of the
   non-minimal product interpolant \(P_C\) of [D26, Lemma 1.1]. Rephrase.
5. **Minor definitions.** \(v_m(n)\) is used in §3 but not defined in this
   note; define \(v_C(n)=(d_1(n),\dots,d_C(n))\) (or keep [A26]'s \(m\)'s
   fixed to \(C\)). "\(\widehat d_s(n):=\) the interpolation polynomial in
   (2.1)" is loose because (2.1) only defines the functional \(I_C\);
   explicitly define \(\widehat d_s(n)\) as the degree-\(\le C\) polynomial
   vanishing at \(0\) with \(\widehat d_j(n)=d_j(n)\), \(1\le j\le C\).
   Formula (2.2) uses \(d_1(n)=1\) implicitly; say so. Also (2.2) is a
   statement for \(n\ge2\) if \(L_C\) is to mean the \(I_C\)-value (at \(n=1\)
   it gives \(-C\ne\mu(1)\)).

No other algebraic errors or overclaims were found. In particular the
numerical factor \(\frac16\) in (2.6), the constant \(3\) in (2.7), the
constant \(-\binom{C+1}{2}\) in (2.2), and the claimed minimal SOS degree
\(4\) are all correct.
