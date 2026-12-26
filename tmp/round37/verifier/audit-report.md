# Independent audit: algebraic-complexity-divisor-detectors.md

Verdict: **NOT ACCEPT as written.** The assertions in Sections 2–6 (apart from minor endpoint/log wording), and (7.2), (7.3), (7.7), are correct. However, the displayed identity (7.6) is false: the congruence compatibility is not automatic. Two quantifier/interpretation passages also overstate the scope of the algebraic results. No file outside `tmp/round37/verifier/` was modified.

## Blocking error: (7.6), and the claimed gcd

Paper lines 391–400 claim that for squarefree \(d,e\), the congruences
\(n\equiv0\pmod d\), \(n\equiv-2\pmod e\) are compatible because their gcd is
\(1\) or \(2\). Squarefreeness does **not** imply coprimality. For example,
\(d=e=3\) are squarefree, \(\gcd(d,e)=3\), and
\[
g(3)=-\mu(3)\omega(3)=-(-1)\cdot1=1\ne0.
\]
The expanded quadratic form contains the term with \(d=e=3\). For this term

* the actual number of \(n\) satisfying \(3\mid n\) and \(3\mid n+2\) is **zero**;
* the paper's assertion would give \(x/[3,3]+O(1)=x/3+O(1)\).

Thus even a single term of the asserted sum is wrong by a linear quantity; this is not a boundary or \(O(1)\) bookkeeping issue. Numerically, dropping the unspecified \(O(1)\)'s and summing the paper's leading expression over \(d,e\le x\) gives, for example, \(195.26,2242.71,12857.53\) at \(x=100,1000,5000\), whereas the actual left side is \(17,50,146\). The termwise \(d=e=3\) contradiction already proves the point independently of this numerical check.

Correct repair: retain the compatibility indicator. With \(n+2\le x\),
\[
\sum_{n+2\le x}L(n)L(n+2)
 =\sum_{\substack{d,e\le x\\ \gcd(d,e)\mid 2}}
   g(d)g(e)\left(\frac{x}{[d,e]}+O(1)\right).
\]
For squarefree \(d,e\), the condition is \(\gcd(d,e)\in\{1,2\}\), i.e. \(d,e\)
share no odd prime factor; it is not automatic. Equivalently keep a factor
\(\mathbf 1_{\gcd(d,e)\mid2}\) in front of the count. If the sum is taken as
\(n\le x\), then also \(e\le x+2\), not \(e\le x\) (or change the endpoint of
the sum to \(n+2\le x\) globally). Once restricted to compatible pairs, CRT
and \(x/[d,e]+O(1)\) are correct.

## Quantifier problem: “`B` may depend on `x`”

The theorem itself, with one fixed real matrix \(B\), is correct. But lines
163–165 say it also covers matrices whose entries depend on \(x\). If \(x\) is
the summation variable (equivalently, \(B=B(n)\)), this is false. With \(m=1\),
all divisor values are \(1\), and
\[
B_{11}(x)=\mathbf 1_{\{x,\ x+2\ \text{both prime}\}},\qquad
F_B(x)=B_{11}(x)
\]
is a finite-support \(1\times1\) “matrix depending on \(x\)” that equals the
required twin-prime indicator on the whole bounded-\(\Omega\) domain. The proof
cannot use one \(B\) to impose equations at \(n=2,3,13\) if three different
matrices \(B(2),B(3),B(13)\) are allowed.

Repair: delete “even if its entries depend on \(x\)”. If the intended meaning is
a common external parameter/truncation \(x\) held fixed for all three
evaluations, say precisely that: for each fixed \(x\), one and the same \(B(x)\)
is forbidden by applying the three-point argument at that \(x\). That is not
n-dependent coefficients and must not be written as “\(B\) may depend on \(x\)”.

## Walsh/analytic interpretation is too strong

Theorem 3.1 proves only: no single \(n\)-independent homogeneous bilinear form
\(F_B\) equals the twin indicator **pointwise** on the full \(\Omega\le2\)
domain. The paragraph at lines 167–176, and the “analytic barrier” reading it
invites, should be repaired as follows.

* Walsh's theorem concerns fixed-\(k,l\), fixed-shift, smooth weighted sums over
  unrestricted integers. It is not a theorem about the values on
  \(\Omega\le2\), and the three-point contradiction is local/finite. The finite
  exceptional points contribute \(O(1)\) in an unweighted averaged count, so
  this theorem is not an obstruction to Walsh's analytic averages (nor a new
  analytic barrier to sieve methods).
* “Even exact values of finitely many such pair correlations cannot give a
  detector” does not follow. The theorem excludes one pointwise finite bilinear
  ansatz; it does not exclude \(n\)-dependent coefficients, nonlinear detectors,
  additional data, or averaged detection. In particular, Walsh's global
  correlations are not ruled out as analytic correlations.
* The obstruction is only in the exact, all-integers pointwise class. For
  instance on squarefree \(\Omega\le2\) and \(n\ge2\), the “Conversely” claim is
  true: for \(m=2\), \(u=(2,-1/2)\) gives \(u\cdot a=1\), \(u\cdot c=0\), and
  \(F(x,y)=(u\cdot x)(u\cdot y)\) is the twin detector there. Thus this is a
  squarefree/pointwise algebra phenomenon, not evidence about analytic
  correlation methods.

The caution in Section 4 (lines 233–236) that the degree result is only about
the single-variable polynomial ansatz is correct and should be retained. The
SOS result is likewise only an algebraic lower bound for this interpolation
problem. Statements calling either one an “analytic barrier” should be
removed; “algebraic degree barrier” is the accurate scope.

## Item-by-item result

1. **Proposition 2.1 and Corollary 2.2: ACCEPT.** For a partition \(\lambda\)
   of \(r\), \(p_\lambda(k)=\prod_i\binom{k+\lambda_i-1}{\lambda_i}\) has
   degree \(r\) and exact vanishing order \(\ell(\lambda)\) at \(0\). For the
   hooks \(\lambda^{(\ell)}=(r-\ell+1,1^{\ell-1})\), the orders are
   \(1,\ldots,r\), so the polynomials are independent. They all lie in
   \(\mathrm{span}\{k,\ldots,k^r\}\), and evaluation at \(1,\ldots,m\) is
   injective because \(r\le m\). Thus \(V_r\) has dimension \(r\) and the stated
   equality holds. There are \(\Omega=r\) integers for every \(r\ge1\). In
   Corollary 2.2, absorbing \(c_0\) into \(c_1\) is valid, and
   \(a=2b-c\in V_r\) for \(r\ge2\); hence the coefficient vector kills
   \(V_1\), giving \(Q(p)=0\). This is not by itself a claim that an arbitrary
   function on the \(\Omega=r\) layer is a prime indicator; the literal
   vanishing implication is correct.
2. **Theorem 3.1: ACCEPT for fixed \(B\); reject the “\(x\)-dependent \(B\)”
   extension.** The three pairs give exactly
   \(B(a,a)=1\), \(B(a,c)=0\), \(B(a,b)=0\); \(b=(a+c)/2\) gives the last equal
   to \(1/2\). This works for every \(m\ge1\) (for \(m=1\), \(a=b=c=(1)\),
   still a contradiction), needs no symmetry of \(B\), and “at least one
   composite” is sufficient because only the two mixed pairs and one twin
   pair are used. There is no missing \(\Omega\le2\) case.
3. **Proposition 4.1 and Table (4.5): ACCEPT.** Enumeration over integer
   partitions with \(2\le\sum a_i\le C\) gives
   \[
   |\mathcal D_1|,\ldots,|\mathcal D_8|
   =0,2,4,8,12,19,26,37,
   \]
   matching the table. For example
   \(\mathcal D_2=\{3,4\}\), \(\mathcal D_3=\{3,4,6,8\}\),
   \(\mathcal D_8=\{3,4,5,6,7,8,9,10,12,14,15,16,18,20,21,24,25,27,28,30,
   32,36,40,45,48,54,60,64,72,80,81,96,108,128,144,192,256\}\).
   Every divisor count for a composite with \(\Omega\le C\) is represented by
   such a partition (taking \(a_i\) as the positive exponents), and no prime
   value \(2\) occurs. A nonzero polynomial detector must have all
   \(|\mathcal D_C|\) roots, so has degree at least that number; the displayed
   product has exactly that degree, is normalized at \(2\), and is the unique
   scalar multiple normalized to equal \(1\) at \(2\). For \(C=1\) it is the
   constant \(1\). No omitted \(\tau\)-values or second minimal polynomial.
4. **Theorem 5.1: ACCEPT, with \(m\ge2\).** A globally nonnegative quadratic
   attaining zero has zero gradient there, so after translation equals
   \(h^{T}Ah\) with \(A\succeq0\); its zero set is the affine space
   \(x_0+\ker A\). Since it contains distinct \(b,c\), it contains the whole
   line, hence \(a=2b-c\), contradicting \(Q(a)=1\). A nonconstant nonnegative
   affine polynomial cannot exist; a square of an affine polynomial is
   nonnegative, so only the constant case remains below degree \(2\). A
   nonzero SOS polynomial has even degree, excluding degree \(3\). The square
   \(Q_0=P_2(\tau)^2\) is a polynomial in the \(x_2\)-coordinate only, has
   total degree \(4\), is SOS, and equals \(1,0,0\) at the prime, \(p^2\),
   and \(pq\) vectors. \(m\ge2\) is exactly what makes \(x_2\) available;
   for \(m=2\) all conditions hold. The excluded \(n=1\) matters: \(Q_0\) does
   not vanish there, but \(n\ge2\) is part of the definition of
   \(\mathscr S_2\).
5. **Section 6: ACCEPT, with the small log-index caveat.** For \(n=C+1\ge2\),
   \[
   \ell_k(0)=(-1)^{k-1}\binom nk,\qquad
   c_k=\ell_k'(0)=(-1)^k\binom nk\left(H_n-\frac1k\right),
   \]
   which is (6.2). Since \(H_n-1/k>0\) for \(1\le k\le n\),
   \[
   \|c\|_1=H_n(2^n-1)-\sum_{k=1}^n\frac{\binom nk}{k}.
   \]
   The inequalities in (6.4) and the quadratic triangle-inequality bound in
   (6.6) are correct. The final displayed asymptotic should be
   \(4^{C+1}(\log(C+1))^2\Delta\), or explicitly state \(C\to\infty\); at
   \(C=1\), the printed \((\log C)^2\) is zero while \(\|c\|_1^2=4\).
6. **Section 7: (7.2), (7.3), (7.5), (7.7) ACCEPT; (7.6) FAIL.** The proof of
   (7.2) has a sign slip: with \(f_r(z)=(1-z)^r\),
   \[
   f_r'(1)=\sum_{j=0}^r\binom rj(-1)^jj
   \quad\text{and}\quad
   L(n)=\sum_{j=1}^r\binom rj(-1)^{j+1}j=-f_r'(1).
   \]
   For \(r=1\), \(f_r'(1)=-1\), so \(L=1\); for \(r\ge2\),
   \(f_r'(1)=0\), so \(L=0\). Thus the conclusion (7.2) is correct, but line
   379 appears to say the displayed (positive-sign) sum equals \(1\) at
   \(r=1\); add the minus sign. The prime-power count in (7.3) is correctly
   \(\pi_2(x)+O(\sqrt x)\). The square identity \(L=L^2\) is pointwise true.
   (7.6) must be replaced by the compatibility-restricted sum displayed above.
   (7.7) is pointwise true: for \(p>R\), the only divisors are \(1,p\);
   \(g(1)=0\) and \(g(p)=1\), with \(p>R\) removed. What follows, however, is
   only that this naive truncation is not a pointwise replacement for \(L\)
   on large primes. The stronger summed-correlation conclusion “cannot
   approximate (7.3)” needs an additional average-size argument; the pointwise
   identity alone does not prove it. Likewise “unavoidable level-1 divisor
   range” should be limited to this exact naive truncation, not asserted for
   every possible reweighting.

## Check scripts

* `check_moment_spans.py`: rank checks for \(2\le m\le7\), \(1\le r\le m\), and
  \(b=(a+c)/2\) for \(m=1,2,3\).
* `compute_tau_sets.py`: exhaustive integer-partition enumeration of
  \(\mathcal D_C\), \(C=1,\ldots,8\).
* `check_lagrange.py`: exact symbolic checks of (6.2) and (6.3) for
  \(C=1,\ldots,6\).
* `check_7_6.py`: numerical comparison illustrating the failure of (7.6).
* `check_7_7.py`: sample truncated \(L_R\) counts.
