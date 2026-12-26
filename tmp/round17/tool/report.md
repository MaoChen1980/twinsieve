# Round 17 tool: Maynard–Tao sieve-weight variational prototype

## Scope

This directory contains a reproducible finite-dimensional numerical prototype
for

`M_k(F) = k J_k(F) / I_k(F)`,

where `F` is a symmetric polynomial represented in the monomial-symmetric basis
`m_lambda`, `|lambda| <= d`, `length(lambda) <= k`.

Only `tmp/round17/tool/` was written by this task. Public archives
(`README.md`, `docs/REPORT.md`, `docs/papers/`, ...) were not edited.

The exact rational Gram-matrix construction and the exact rational
orthogonalization are algebraically exact. The final eigensolve is a
high-precision floating-point computation, not interval arithmetic, so the
eigenvalues below are **numerical evidence, not a rigorous proof**.

**Update after the verifier's ACCEPT.** The eigenvalue tables remain numerical
evidence for the finite-dimensional maxima. A separate rational-vector step
now gives strict rational lower bounds for `(k,d)=(6,5)` and `(5,5)`; see
[Strict rational Rayleigh certificates](#strict-rational-rayleigh-certificates).
Those bounds are established by exact integer arithmetic, but they certify
only the values at the displayed vectors, not optimality or an upper bound on
the true `M_k`.

## Reproduce

Run from `E:\claude\twinsieve` (PowerShell; use `python` from the active
environment):

```powershell
python tmp/round17/tool/maynard_tao_variational.py selftest

python tmp/round17/tool/maynard_tao_variational.py table `
  --ks 4 5 6 --dmin 0 --dmax 5 --dps 100 --conds `
  --json tmp/round17/tool/table_k4-6_d0-5.json

python tmp/round17/tool/maynard_tao_variational.py verify `
  --ks 4 5 6 --dmin 0 --dmax 5 --dps-lo 80 --dps-hi 160 --conds `
  --json tmp/round17/tool/verify_80_160.json
```

The run used Python 3.13.13 and mpmath 1.3.0. The implementation needs only
the standard library and mpmath.

## Method

Let `lambda` be padded by zeros to length `k`. The code expands `m_lambda` as
the sum of its distinct permutation monomials and uses the Dirichlet formula

```
integral_{Delta_n} prod_i t_i^{a_i} dt
    = prod_i a_i! / (n + |a|)! .
```

This gives, with `p` and `q` ranging over the distinct permutations of the
padded exponents,

```
I_{lambda,mu}
  = 1/(k+|lambda|+|mu|)!
    * sum_{p,q} prod_i (p_i+q_i)! .
```

For `J`, let `L = 1 - sum_{i=1}^{k-1} t_i`. Integrating the last variable first
gives the exact polynomial identity

```
integral_0^L m_lambda(t,u) du
  = sum_b m_{lambda minus one b}(t) * L^{b+1}/(b+1),
```

where `b` runs over the distinct parts of the zero-padded partition. The
Dirichlet formula with a slack variable exponent `R = b+c+2` gives

```
J_{lambda,mu}
  = 1/(k+|lambda|+|mu|+1)!
    * sum_{b,c} (b+c+2)!/((b+1)(c+1))
      * sum_{p in Perm(lambda-b), q in Perm(mu-c)}
          prod_i (p_i+q_i)! .
```

The implementation constructs `I` and `J` entry by entry as
`fractions.Fraction`. As an independent implementation check, the self-test
also expands the polynomials `L^{b+1}` and integrates them directly for
several small `(k,d)` cases; those entries agree exactly with the formula
above.

### Stabilization and the generalized eigenproblem

1. Compute the exact rational factorization `I = L D L^T` (unit lower
   triangular `L`, positive diagonal `D`). Every pivot is checked exactly, so
   this certifies `I` is positive definite.
2. Compute `B = L^{-1} J L^{-T}` exactly with Fractions.
3. At high precision form

   ```
   C = D^{-1/2} B D^{-1/2},
   ```

   which is a symmetric matrix in the ordinary Euclidean inner product.
   Solve `C y = lambda y` with `mpmath.eigsy`.
4. Recover the generalized eigenvector by
   `x = L^{-T} D^{-1/2} y`. It satisfies `x^T I x = y^T y` and
   `x^T J x = y^T C y`.

Thus all rational Gram data and the congruence are exact; only the final
square roots, symmetric eigendecomposition, and rescalings are rounded.
This is a rational LDL-based analogue of exact Cholesky whitening.

`J` is only positive semidefinite and can be singular. For example it has
exact nullity 1 at `(k,d)=(4,4)` and nullity 2 at `(4,5)`. The code therefore
certifies `J >= 0` with an exact PSD `LDL^T` (allowing zero pivots) and records
its nullity. Zero generalized eigenvalues are real features of the finite
basis, not failures of the eigensolver. `cond(C)` in the tables below refers
only to the positive (nonzero) part of the spectrum; raw near-zero computed
eigenvalues are excluded after the exact nullity has been removed.

### Exact constant check

For `F = 1 = m_empty`,

`I_k(1) = 1/k!` and `J_k(1) = 2/(k+1)!`, hence

`M_k(1) = k * (2/(k+1)!) / (1/k!) = 2k/(k+1)`.

The self-test verifies this as an exact Fraction equality for
`k = 2,3,4,5,6` and `d in {0,1,3,5}`. For instance, for `k=2,d=1` the exact
Gram matrices are

```
I = [[1/2, 1/3], [1/3, 1/4]]
J = [[1/3, 5/24], [5/24, 2/15]]
```

and `M_2(1) = 4/3 = 2*2/(2+1)`.

## Actual self-test output

Command and tail of its output (exit code 0):

```text
python tmp/round17/tool/maynard_tao_variational.py selftest

PASS: exact constant quotient k=6 d=0: M_k(1)=12/7 = 2k/(k+1); size=1; J_nullity=0
PASS: exact constant quotient k=6 d=1: M_k(1)=12/7 = 2k/(k+1); size=2; J_nullity=0
PASS: exact constant quotient k=6 d=3: M_k(1)=12/7 = 2k/(k+1); size=7; J_nullity=0
PASS: exact constant quotient k=6 d=5: M_k(1)=12/7 = 2k/(k+1); size=19; J_nullity=0
PASS: independent expanded-polynomial J check k=2 d=2
PASS: independent expanded-polynomial J check k=3 d=2
PASS: independent expanded-polynomial J check k=4 d=2
PASS: independent expanded-polynomial J check k=2 d=3
PASS: high-precision solve k=4 d=2 lambda_max=0.45936340960246903707873232883833 M_max=1.8374536384098761483149293153533 relres=2.9642822e-81
ALL SELFTESTS PASSED
```

The complete output, including all 20 exact-constant checks, is in
`selftest_output.txt`. The high-precision assertion requires
`rel_res_l2 < 1e-50`, `relative Rayleigh error < 1e-50`, and agreement
within `1e-60` with `M_max = k*lambda_max` at 80-digit working precision.

## Numerical results

The table was produced at 100 decimal working digits. `N` is the number of
basis elements. `lambda` is the largest generalized eigenvalue of
`J x = lambda I x`, and `M_k = k*lambda`. The relative residual is

```
||Jx - lambda Ix||_2 / (||Jx||_2 + |lambda| ||Ix||_2),
```

with `x` rescaled to `x^T I x = 1`. `nullity(J)` is exact.

Only 18 significant digits are displayed; this is not a claim that the
remaining digits are unverified. The 80/160-digit comparison below supports
at least 80 agreeing digits.

| k | d | N | nullity(J) | largest lambda | M_k | rel. L2 residual |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 0 | 1 | 0 | 0.400000000000000000 | 1.60000000000000000 | 0.0 |
| 4 | 1 | 2 | 0 | 0.453229134279408198 | 1.81291653711763279 | 1.06e-101 |
| 4 | 2 | 4 | 0 | 0.459363409602469037 | 1.83745363840987615 | 2.08e-101 |
| 4 | 3 | 7 | 0 | 0.460928859890176099 | 1.84371543956070439 | 4.20e-101 |
| 4 | 4 | 12 | 1 | 0.461247132037382108 | 1.84498852814952843 | 5.40e-101 |
| 4 | 5 | 18 | 2 | 0.461327485970793517 | 1.84530994388317407 | 7.55e-101 |
| 5 | 0 | 1 | 0 | 0.333333333333333333 | 1.66666666666666667 | 3.67e-102 |
| 5 | 1 | 2 | 0 | 0.390152977645347025 | 1.95076488822673512 | 1.25e-101 |
| 5 | 2 | 4 | 0 | 0.398110511833189942 | 1.99055255916594971 | 3.41e-101 |
| 5 | 3 | 7 | 0 | 0.400577439152598567 | 2.00288719576299283 | 6.50e-101 |
| 5 | 4 | 12 | 0 | 0.401175874292174359 | 2.00587937146087179 | 1.23e-100 |
| 5 | 5 | 19 | 1 | 0.401358858280394084 | 2.00679429140197042 | 1.31e-100 |
| 6 | 0 | 1 | 0 | 0.285714285714285714 | 1.71428571428571429 | 5.24e-102 |
| 6 | 1 | 2 | 0 | 0.343302748431685376 | 2.05981649059011226 | 5.55e-102 |
| 6 | 2 | 4 | 0 | 0.352597961962548919 | 2.11558777177529352 | 6.19e-101 |
| 6 | 3 | 7 | 0 | 0.355902494588322104 | 2.13541496752993263 | 2.00e-100 |
| 6 | 4 | 12 | 0 | 0.356819856718055565 | 2.14091914030833339 | 5.47e-100 |
| 6 | 5 | 19 | 0 | 0.357142969998086339 | 2.14285781998851804 | 1.21e-99 |

Key largest-degree rows:

```
M_4(d=5) = 1.84530994388317407
M_5(d=5) = 2.00679429140197042
M_6(d=5) = 2.14285781998851804
```

## Conditioning / warnings

`cond(C)` is on the positive generalized eigenspace. `cond(I)` and `cond(J)`
are numerical 2-norm condition-number estimates from high-precision
eigensolves of the exact rational matrices. They are diagnostics, not
rigorous bounds. In particular, the giant values for `I` in the
monomial-symmetric basis are one reason to use exact whitening rather than a
floating generalized eigensolver directly on `(J,I)`.

| k | d | cond(C), positive part | cond(I) | cond(J), positive part |
|---:|---:|---:|---:|---:|
| 4 | 0 | 1.00000 | 1.00000 | 1.00000 |
| 4 | 1 | 3.83444 | 102.157 | 274.568 |
| 4 | 2 | 12.4260 | 11405.5 | 91529.8 |
| 4 | 3 | 55.0548 | 2.29070e+6 | 8.67839e+7 |
| 4 | 4 | 78.9893 | 8.69367e+8 | 3.28917e+8 |
| 4 | 5 | 95.0451 | 1.97853e+11 | 1.82314e+11 |
| 5 | 0 | 1.00000 | 1.00000 | 1.00000 |
| 5 | 1 | 3.55178 | 146.107 | 343.039 |
| 5 | 2 | 9.80906 | 19435.3 | 110090 |
| 5 | 3 | 28.6921 | 4.23204e+6 | 7.04415e+7 |
| 5 | 4 | 128.999 | 1.55413e+9 | 1.31942e+11 |
| 5 | 5 | 183.132 | 9.74440e+11 | 5.79871e+11 |
| 6 | 0 | 1.00000 | 1.00000 | 1.00000 |
| 6 | 1 | 3.39428 | 198.078 | 424.664 |
| 6 | 2 | 8.59298 | 31297.8 | 141997 |
| 6 | 3 | 21.1135 | 7.54373e+6 | 7.99496e+7 |
| 6 | 4 | 59.7957 | 2.86677e+9 | 9.31910e+10 |
| 6 | 5 | 284.978 | 1.70595e+12 | 3.11410e+14 |

The largest `cond(I)` is about `1.71e12` and the largest `cond(J)` on its
positive part is about `3.11e14`, yet the orthogonalized matrix `C` has
condition number at most `285` in these computations. This is a substantial
stabilization, but the table of condition numbers is not an a posteriori
error certificate.

### Exact zero modes of J

For the three singular rows in the tested box:

```
(k,d)=(4,4): nullity(J)=1, smallest raw computed C eigenvalue  2.40e-102
(k,d)=(4,5): nullity(J)=2, smallest raw computed C eigenvalue  7.22e-103
(k,d)=(5,5): nullity(J)=1, smallest raw computed C eigenvalue -2.49e-102
```

These raw values are numerical roundoff around the exact zero eigenvalue, not
evidence of an indefinite `J`. The exact PSD LDL certificate gives the
nullities and excludes those modes from `cond(C)`.

## Precision cross-check

All 18 cases `k in {4,5,6}`, `d=0,...,5` were rerun at 80 and 160 decimal
digits:

* `M_max(80)` and `M_max(160)` have relative difference between
  `5.39e-83` and `6.39e-81`, i.e. 80–82 agreeing decimal digits.
* The 160-digit relative L2 residuals are between `2.65e-162` and
  `7.09e-160`; the 80-digit residuals are at most `8.91e-80`.
* For the top eigenvalue, the relative gap to the second eigenvalue is at
  least `0.131` in every tested case (apart from the one-dimensional `d=0`
  cases where there is no second eigenvalue), so the top eigenvalue is not
  near-degenerate.

## Strict rational Rayleigh certificates

After the verifier accepted the formula/Gram-matrix work, the top numerical
eigenvectors for `(k,d)=(6,5)` and `(5,5)` were rounded to rational vectors
and checked with exact integer arithmetic. The floating eigensolve is used
only to propose the rational vector. The strict inequalities in this section
are finite exact computations.

### Construction and exact check

For each case, `solve_case(k,d,dps=240)` supplied a top eigenvector. With
`Q = 10^12`, the integer vector was chosen by

```
n_i = floor(Q*x_i + 1/2),     c = n/Q.
```

Let `D_I` be the least common multiple of all denominators of `I` and `D_J`
that of `J`, and set `I_int = D_I I`, `J_int = D_J J`. These are integer
matrices. Put

```
S_I = n^T I_int n,     S_J = n^T J_int n.
```

Then, exactly,

```
c^T I c = S_I/(D_I Q^2),   c^T J c = S_J/(D_J Q^2),
M_k(c) = k D_I S_J / (D_J S_I).
```

For a threshold `T=p/q>0`, the strict lower-bound check is the integer
inequality

```
q*k*D_I*S_J - p*D_J*S_I > 0.
```

### Case `(k,d)=(6,5)`

`Q=10^12`, `D_I=871782912000`, `D_J=177843714048000`.

```
S_I = 871782911999994933270849155233253638 > 0
S_J = 63515632230592740875858142996250718582
```

The exact reduced Rayleigh quotient is

```
M_6(c)
 = 31757816115296370437929071498125359291
   / 14820309503999913865604435638965311846
 = 2.1428578199885180354525055250485...
```

With threshold `T=15/7 = 2.142857142857142857...`,

```
M_6(c) - 15/7
 = 10035296555011633852271771119621
   / 14820309503999913865604435638965311846 > 0.
```

After clearing denominators, the certificate is the positive integer

```
7*6*D_I*S_J - 15*D_J*S_I
 = 734882404494975269703346045133098440173568000 > 0.
```

This also proves the requested modest benchmark `M_6(c)>2.14=107/50`.
The raw candidate value from the 240-digit eigensolve is
`2.14285781998851803545250552506559...`, and the exact rounded-vector value
differs from it by `1.70e-29`.

### Case `(k,d)=(5,5)`

`Q=10^12`, `D_I=326918592000`, `D_J=1307674368000`.

```
S_I = 326918592000018275202557588106418960 > 0
S_J = 524846691343045240496079668005866477
```

The exact reduced Rayleigh quotient is

```
M_5(c)
 = 524846691343045240496079668005866477
   / 261534873600014620162046070485135168
 = 2.00679429140197042096624716438...
```

With the strict threshold `T=2`,

```
M_5(c) - 2
 = 1776944143016000171987527035596141
   / 261534873600014620162046070485135168 > 0,
```

and after clearing denominators,

```
5*D_I*S_J - 2*D_J*S_I
 = 2904580386487187048489600900195121481767360000 > 0.
```

The raw numerical candidate was `2.006794291401970420966247165463...`;
the exact rounded-vector value differs from it by `1.07e-27`. This certificate
does not assert `>2.14` for this case.

### Reproduce and independently re-verify

```powershell
python tmp/round17/tool/rational_certificate.py `
  --cases 6:5:15/7 5:5:2 --digits 12 --dps 240 `
  --json tmp/round17/tool/rational_certificates.json `
  --txt tmp/round17/tool/rational_certificates.txt

python tmp/round17/tool/verify_rational_certificate.py `
  tmp/round17/tool/rational_certificates.json
```

The generator run exited with code 0 and printed:

```text
PASS [1/2] k=6 d=5: S_I>0; M_k(c)=31757816115296370437929071498125359291/14820309503999913865604435638965311846 (~2.1428578199885180354525055250485656728698711405040) > threshold 15/7.
PASS [1/2] k=6 d=5: cleared integer form q*k*D_I*S_J - p*D_J*S_I > 0 = 734882404494975269703346045133098440173568000 > 0.
PASS [1/2] k=6 d=5: also > 2.14 = 107/50; |exact-numeric| = 1.70244344289e-29.
PASS [2/2] k=5 d=5: S_I>0; M_k(c)=524846691343045240496079668005866477/261534873600014620162046070485135168 (~2.0067942914019704209662471643881811094422813273646) > threshold 2.
PASS [2/2] k=5 d=5: cleared integer form q*k*D_I*S_J - p*D_J*S_I > 0 = 2904580386487187048489600900195121481767360000 > 0.
ALL RATIONAL CERTIFICATE ASSERTIONS PASSED
```

The standalone verifier imports no Gram-matrix code and uses no floating
point. It reads only the integer vector, integer matrices, and clearing
denominators stored in the JSON; its run printed
`ALL STANDALONE RATIONAL CERTIFICATES VERIFIED` (exit code 0). The complete
vector, both integer matrices, and both exact quadratic forms are in
`rational_certificates.json` and the human-readable
`rational_certificates.txt`.

### Comparison with the verifier and literature

* The verifier's accepted audit already reported the same numerical regime
  (`M_6 ~ 2.142857819947` for this basis); this certificate is a strict
  rational rendering of the already-observed value, not a new numerical
  improvement. It certifies a lower bound for one explicit vector, not the
  finite-dimensional maximum or the global `M_6`.
* Polymath8b Table 3 (p. 60 of the local source) lists `M_5 >= 2.00714`.
  Our strict `M_5(c)=2.006794...` is below that published lower bound and is
  therefore not a new `k=5` record.
* The same Table 3 selection has no `k=6` row. The local Polymath8b text only
  quotes the coarse `M_6 > 2` (from the earlier Bessel-function lower bound).
  Our explicit `M_6(c)>15/7>2.14` is larger than that coarse quoted value,
  but no exhaustive literature search or priority claim is made. The general
  upper bound `M_k <= (k/(k-1)) log k` gives
  `M_6 <= 2.150111363073666...`, so this is still below the general upper
  bound and far below the `M_k>4` threshold. There is no new prime-gap
  consequence.

## Reliability assessment

Supported by the computation:

* The basis, both exact Gram matrices, and the exact rational LDL/PSD
  certificates are reproducible Fraction computations.
* The constant-function identity `M_k(1)=2k/(k+1)` is checked exactly.
* The `J` formula agrees exactly with an independent expanded-polynomial
  computation on several small cases.
* The explicit rational vectors in `rational_certificates.json` prove the
  strict lower bounds `M_6(F)>15/7` and `M_5(F)>2` by exact integer
  arithmetic. These are proofs about those two explicit vectors only.
* The displayed top eigenvalues are strongly stable across 80 and 160
  working digits with residuals near `10^-100` and `10^-160`, respectively.

Not established here:

* There is no rigorous enclosure of the tabulated eigenvalues or of the
  finite-dimensional maximum; mpmath rounding is not interval arithmetic.
  The rational-vector certificates prove only the stated lower bounds at
  explicit vectors. No rigorous upper bound or optimality statement is
  supplied here.
* No claim is made beyond `k<=6`, `d<=5`, or the monomial-symmetric basis.
* In singular cases the raw smallest eigenvector/value near zero should not
  be interpreted as a small positive signal; the exact nullity is the
  meaningful statement.
* The condition numbers are numerical diagnostics. The large `cond(I)` and
  `cond(J)` values mean that a direct floating generalized eigensolver in
  this basis can lose accuracy; use the included exact-rational whitening
  path.
* This is a tool for exploring the finite-dimensional variational problem, not
  a proof of a new Maynard–Tao bound.
* The strict rational lower bounds above are not new literature records and do
  not reach `M_k>4` (or even the published `M_5>=2.00714` bound).

## Files

* `maynard_tao_variational.py` — implementation and CLI.
* `report.md` — this report.
* `table_k4-6_d0-5.json` — full-precision output of the 100-digit table.
* `verify_80_160.json` — precision-comparison output.
* `selftest_output.txt` — complete self-test log.
* `rational_certificate.py` — rationalizes a top eigenvector and emits exact
  Rayleigh certificates.
* `verify_rational_certificate.py` — standalone exact verifier for the JSON
  certificate.
* `rational_certificates.json` — integer vector, integer Gram matrices,
  clearing denominators, exact fractions, and threshold checks.
* `rational_certificates.txt` — human-readable version of the certificates.
* `rational_certificate_run.txt` — generator assertion output.
* `rational_certificate_verify_output.txt` — independent verifier output.
