# Round 20 sieve: rational certificates above \(M_{105}>4\)

## Bottom line

This directory contains three **exact rational Rayleigh certificates** for the
Maynard--Tao functional

\[
M_k(F)=\frac{\sum_{m=1}^k J_k^{(m)}(F)}{I_k(F)}.
\]

All three work at \(k=105\).  The strongest here is from an 11-dimensional
Krylov/operator-power family:

```
M_105(F_Krylov) = 4.094384567221712961933678628235632613003377226839...
                > 409/100 = 4.09.
```

The certificate is an exact integer inequality; it uses no interval or
floating-point assertion.  A second, 81-dimensional polynomial certificate in
Maynard's \(P_1,P_2\) family gives

```
M_105(F_D16) = 4.014278664127642285846591893229331347048106410678...
             > 401/100 = 4.01.
```

The original 42-dimensional Maynard family is also rationalized exactly:

```
M_105(F_D11) = 4.002069761938047136868058793403355421513744327949...
             > 4.0020697.
```

The last value agrees with the numerical value quoted in Proposition 4.3 of
Maynard's paper.  The 81-dimensional value and the Krylov value are stronger
explicit lower bounds for \(k=105\) than that printed value.  They are new
**certificates**, not a new prime-gap theorem or a world record: Maynard
already proved \(M_{105}>4\); Polymath8b Table 3 already lists, for example,
\(M_{100}>4.46424\), far above all values here.  This task wrote only inside
`tmp/round20/sieve/`; no public docs were edited.

Numerically, the strongest value here exceeds Maynard's printed
`4.0020697...` by `0.092314805...`, and both new certificates are far above
the previous Round 19 accepted maximum `2.1437388868...` at \(k\le6\).  They
do not exceed the published \(k=100\) table value `4.46424...`.

## 1. Strictness and the three certificates

The final checks below use exact integers only.  The eigensolver is used only
to propose a coefficient vector; rounding that vector cannot affect the
verdict because the quotient is then recomputed with `Fraction`/`int`.

| scheme | \(k\) | family size | exact quotient | rational threshold | verifier |
|---|---:|---:|---:|---:|---|
| Maynard \(P_1,P_2\), \(D=11\) | 105 | 42 | 4.002069761938047... | \(40020697/10000000\) | PASS |
| Maynard \(P_1,P_2\), \(D=16\) | 105 | 81 | 4.014278664127642... | \(401/100\) | PASS |
| Krylov \(\operatorname{span}\{1,L1,\ldots,L^{10} 1\}\) | 105 | 11 | 4.094384567221713... | \(409/100\) | PASS |

For the polynomial schemes, the certificate JSON stores
\(I_{\rm scaled}=D_I I\), \(A_{2,\rm scaled}=D_2 A_2\) with
\(A_2=\sum_{m=1}^k J^{(m)}=kJ^{(1)}\), an integer coefficient vector \(n\),
and the exact integer quadratic values.  Writing \(c=n/Q\), the proof is

\[
\frac{c^T A_2c}{c^T I c}
 =\frac{D_I\,n^T A_{2,\rm scaled}n}
        {D_2\,n^T I_{\rm scaled}n}.
\]

The verifier recomputes the right side exactly and checks a positive cleared
integer.  For the \(D=11\) and \(D=16\) cases the stored positive integers are
respectively

```
508383675526205612098300552409766414173883451688711787... > 0
569870503955470594750493276000090813351671550948603703... > 0
```

and the full values are in `certificate_k105_D11.json`,
`certificate_k105_D16.json`, and their verifier logs.

For the Krylov family, the certificate JSON stores the exact scaled moments
\(D m_0,\ldots,D m_{21}\), the integer vector, and

```
S_basis = 336231060168043035275118842613271549336213641132355158993556854...
S_L     = 137665926377263061446624092224086590310597393113461488627421391...
S_L/S_basis = 4.094384567221712961933678628235632613003377226839...
```

with the positive cleared integer

```
147422768533460019100485595258526632086013890328228599056637957244544346740173076030007900 > 0.
```

The full exact numerator and denominator (about 60 digits each) are in
`krylov_certificate_k105_n11.json`; the unrounded quotient is

\[
\frac{25493690069863529897522980041497516724184702428418794190263220602512104022669229932676983}
     {6226501114223019171761460048393917580300252613562132573954756556022856894669639978286050}.
\]

The rational coefficient vector of this weight (with \(Q=10^{30}\)) is

```
[-787286950816803045676032032, 18186106546000125484936433043,
 -121593863156636677175825060602, 367249223488379183706714714901,
 -601816908269158247685141111746, 586090721486127308145016165315,
 -354156678264986216992594009832, 133920107607376399572908474693,
 -30798990472450975726457084819, 3935664856844973327930077236,
 -214134903248569336753079538].
```

The previous dimension-10 Krylov certificate (`krylov_certificate_k105_n10.json`,
value 4.0350174...) is retained as a convergence check.

## 2. Scheme A: Maynard's \(P_1,P_2\) polynomial family

Let

\[
P_1=\sum_{i=1}^k t_i,\qquad P_2=\sum_{i=1}^k t_i^2,
\]

and, for \(D\ge0\), use all symmetric polynomials

\[
(1-P_1)^b P_2^c,\qquad b+2c\le D.
\]

The number of basis elements is \(N_D=(D+2)^2/4\) for even \(D\) and
\((D+1)(D+3)/4\) for odd \(D\); in particular \(N_{11}=42\),
\(N_{16}=81\), \(N_{20}=121\).

### Exact identities used

Lemma 8.1 of Maynard (2013) gives

\[
\int_{R_k}(1-P_1)^a P_2^b\,dt
 =\frac{a!}{(k+2b+a)!}G_{b,2}(k),
\]

where

\[
G_{b,2}(x)
 =b!\,[z^b]\left(\sum_{j\ge0}\frac{(2j)!}{j!}z^j\right)^x.
\]

This coefficient-extraction form is exact for nonnegative integer \(x\), and
avoids enumerating all compositions of \(b\).  The Gram matrix \(I\) follows
immediately.  Integrating one variable in
\((1-P_1)^bP_2^c\) and applying Lemma 8.1 again in \(k-1\) variables gives
the exact formula implemented in `maynard_p1p2.py` (Lemmas 8.2--8.3 of the
paper).  Multiplying by \(k\) gives \(A_2=\sum_m J^{(m)}=kJ^{(1)}\).

Two independent exact checks are included:

* \(F=1\) gives \(M_k(1)=2k/(k+1)\), checked for \(k=5,42,105\).
* Maynard's explicit \(k=5\) polynomial
  \[
  P=(1-P_1)P_2+\frac7{10}(1-P_1)^2+\frac1{14}P_2-\frac3{14}(1-P_1)
  \]
  gives exactly \(1417255/708216\), from both our \(I,A_2\) matrices.  This
  reproduces the exact value printed in Proposition 4.3.

### Certificate values and an exploratory enlargement

The \(D=11\) numerical top eigenvalue is
\(4.0020697619380471368\ldots\), agreeing with Maynard's quoted
`λ ≈ 4.0020697...`.  Using a much finer rational grid than the naive
`10^{-12}` grid is needed here: rounding the eigenvector to \(10^{-12}\)
produced a wrong Rayleigh quotient because the exact \(A_1,A_2\) forms are
very ill-conditioned.  The certificate uses \(Q=10^{40}\) for \(D=11\) and
\(Q=10^{80}\) for \(D=16\); the final verification is independent of \(Q\).

The \(D=20,N=121\) exploratory run (log `explore_d20.txt`) has numerical top
eigenvalue

```
4.014502629775167943742593485889776895739...
```

which shows that enlarging the \((P_1,P_2)\) basis past degree 16 gives only
about \(2.2\times10^{-4}\) more here.  This \(D=20\) value is numerical only;
it is not one of the strict certificates.  A \(P_1\)-only basis, tested
separately up to \(D=32\), has maximum about `3.487167798626603`, numerically
below 4; the proof of that numerical value is not claimed.

## 3. Scheme B: Krylov/operator powers (strongest certificate)

Define the self-adjoint positive semidefinite operator

\[
(Lf)(t)=\sum_{m=1}^k\int_0^{1-\sum_{i\ne m}t_i}
 f(t_1,\ldots,t_{m-1},u,t_{m+1},\ldots,t_k)\,du.
\]

Then \(\sum_mJ^{(m)}(F)=\langle LF,F\rangle\), \(I(F)=\langle F,F\rangle\).
For \(b_i=L^i1\), \(i=0,\ldots,n-1\), put

\[
m_r=\langle L^r1,1\rangle .
\]

The Gram matrices in this basis are Hankel:

\[
\langle b_i,b_j\rangle=m_{i+j},\qquad
\langle Lb_i,b_j\rangle=m_{i+j+1}.
\]

All \(m_r\) are computed exactly in the monomial symmetric basis
\(m_\lambda\).  The implementation uses the exact one-variable integral
identity

\[
\int_0^{1-P_1'}m_\lambda(t',u)\,du
 =\sum_{\alpha}\frac{(1-P_1')^{\alpha+1}}{\alpha+1}
       m_{\lambda\setminus\alpha}(t'),
\]

where \(\alpha\) runs over the distinct padded parts of \(\lambda\); it
expands \((1-P_1')^{\alpha+1}\), lifts from \(k-1\) to \(k\) variables with

\[
\sum_{j=1}^k m_\mu(t\text{ without }t_j)
 =(k-\ell(\mu))m_\mu(t),
\]

and integrates monomial symmetric functions using
\(\int_{R_k}m_\lambda=\frac{\text{orbit}(\lambda,k)\prod\lambda_i!}{(k+|\lambda|)!}\).
The full recurrence is in `krylov_explore.py`; `krylov_k105_n21.txt` is the
exact run log (the earlier `krylov_k105_n20.txt` is retained for timing).

Checks: the computed moments satisfy the published first identities exactly:

\[
m_1=\frac{2k}{(k+1)!},\quad
m_2=\frac{k(5k+1)}{(k+2)!},\quad
m_3=\frac{2k^2(7k+5)}{(k+3)!},
\]

and \(m_0=1/k!\).  For \(k=105\), the top Krylov Rayleigh quotient grows as

| \(n\) | 4 | 6 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|
| top quotient | 3.4529677 | 3.7133433 | 3.8959096 | 3.9707773 | 4.0350174 | **4.0943846** |

The \(n=11\) entry uses exactly \(m_0,\ldots,m_{21}\), stored in
`krylov_moments_k105_n21.json`; its strict rational vector gives the
certificate above.  This is the strongest rigorous value delivered here.

## 4. Scheme C: exact no-go checks for simple power and slab weights

These are quick structural alternatives, not numerical guesses.

### C1. Pure slack-power family

For \(a>-1/2\), let \(F_a(t)=(1-P_1(t))^a\) on \(R_k\).  Beta/gamma
integrals give

\[
I_k(F_a)=\frac{\Gamma(2a+1)}{\Gamma(k+2a+1)},\qquad
J_k^{(1)}(F_a)
 =\frac{1}{(a+1)^2}\frac{\Gamma(2a+3)}{\Gamma(k+2a+2)}.
\]

Consequently

\[
M_k(F_a)=
\frac{2k(2a+1)}{(a+1)(k+2a+1)}.
\]

Differentiating with \(t=a+1\) gives the unique global maximizer
\(t=(1+\sqrt{k})/2\).  For \(k=105\),

\[
\max_{a>-1/2}M_{105}(F_a)
 =\frac{4k}{(1+\sqrt{k})^2}
 =3.320318172762013\ldots<4.
\]

Thus no exponent in this explicit power family can reach the target.

### C2. Symmetric slab/indicator family

For \(0\le r\le1\), let \(F_r(t)=\mathbf1_{\{P_1(t)\le r\}}\).  Scaling the
simplex gives exactly

\[
I_k(F_r)=\frac{r^k}{k!},\qquad
\sum_mJ^{(m)}(F_r)=\frac{2r^{k+1}}{(k+1)!},
\]

hence

\[
M_k(F_r)=\frac{2kr}{k+1}\le\frac{2k}{k+1}<2.
\]

This family also cannot reach 4.

### C3. P1-only polynomials

A dense \(P_1\)-only basis up to \(D=32\) numerically plateaus at
`3.4871677986266...` (not a certified maximum).  This is consistent with the
need for a genuinely \(P_2\)-dependent or Krylov direction.  It is included
as a diagnostic, not as an exact no-go theorem.

## 5. Reproduction

From `E:\claude\twinsieve`:

```powershell
python tmp/round20/sieve/selftest.py

python tmp/round20/sieve/build_certificate.py --k 105 --D 11 --dps 140 `
  --digits 40 --threshold 40020697/10000000 `
  --json tmp/round20/sieve/certificate_k105_D11.json `
  --summary tmp/round20/sieve/certificate_k105_D11_summary.txt

python tmp/round20/sieve/build_certificate.py --k 105 --D 16 --dps 200 `
  --digits 80 --threshold 401/100 `
  --json tmp/round20/sieve/certificate_k105_D16.json `
  --summary tmp/round20/sieve/certificate_k105_D16_summary.txt

# Exact moment recurrence (about 3 minutes here, output is also logged):
python tmp/round20/sieve/krylov_explore.py --k 105 --nmax 21 `
  --json tmp/round20/sieve/krylov_moments_k105_n21.json

python tmp/round20/sieve/build_krylov_certificate.py --k 105 --n 11 `
  --moments tmp/round20/sieve/krylov_moments_k105_n21.json `
  --dps 200 --digits 30 --threshold 409/100 `
  --json tmp/round20/sieve/krylov_certificate_k105_n11.json `
  --summary tmp/round20/sieve/krylov_certificate_k105_n11_summary.txt

python tmp/round20/sieve/verify_certificate.py `
  tmp/round20/sieve/certificate_k105_D11.json
python tmp/round20/sieve/verify_certificate.py `
  tmp/round20/sieve/certificate_k105_D16.json
python tmp/round20/sieve/verify_krylov_certificate.py `
  tmp/round20/sieve/krylov_certificate_k105_n11.json
```

Add `--recompute-moments` to the last command to recompute all
\(m_0,\ldots,m_{21}\) from the exact recurrence before checking the
certificate.  The saved logs `verify_*_output.txt` are the outputs used here.

## 6. Files and boundaries

Core files:

* `maynard_p1p2.py` — exact formulas for \(I\) and \(A_2\) in the \(P_1,P_2\)
  basis.
* `build_certificate.py`, `verify_certificate.py` — rational certificate
  builder and exact verifier for Scheme A.
* `certificate_k105_D11.json`, `certificate_k105_D16.json` — exact
  \(k=105\) certificates.
* `krylov_explore.py`, `build_krylov_certificate.py`,
  `verify_krylov_certificate.py` — Krylov moment recurrence, builder, and
  exact verifier for Scheme B.
* `krylov_moments_k105_n21.json`, `krylov_certificate_k105_n11.json` — exact
  Krylov data and strongest certificate.
* `selftest.py` — exact constant-weight, \(k=5\) Maynard polynomial, and
  small-moment checks.
* `explore_d20.txt`, `krylov_k105_n20.txt`, `krylov_k105_n21.txt` — exploratory/timing logs.

Boundaries: this is a variational-constant computation only.  It does not
claim a new bound on prime gaps beyond the known Maynard--Tao theorem, does
not claim a world record, and does not prove an upper bound on \(M_{105}\).
The only formal claims are the three strict rational inequalities above and
the exact identities supporting them.
