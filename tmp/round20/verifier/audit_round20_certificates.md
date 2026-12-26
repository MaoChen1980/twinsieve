# Round 20 verifier audit — k=105 Krylov and P1/P2 strict rational certificates

**Auditor:** independent verifier (not tool author). **Date:** 2026-12-25.
**Scope:** `tmp/round20/sieve/` Krylov 11-dimensional certificate,
`certificate_k105_D11.json`, `certificate_k105_D16.json`, moment data and the
relevant comparison statements. Wrote only under `tmp/round20/verifier/`.

## Verdict

**ACCEPT** for all three exact rational certificates and for their supporting
moment/Gram arithmetic:
`M_105(F)>4.09` (Krylov, n=11), `M_105(F)>4.01` (P1/P2, D=16; actually
4.014278...), and `M_105(F)>4.0020697` (P1/P2, D=11; actually 4.00206976...).

No error was found in the moments `m_0..m_21`, the Hankel identities, the
coefficient vector, the exact quadratic forms, or the cleared threshold
inequalities. In particular these are **not** numerical-eigenvalue-only
claims: each has an explicit rational vector and a positive integer
`q*S_L - p*S_basis` (or the P1/P2 analogue) computed from exact integer data.

**Novelty caution (important):** `M_105>4` was already proved by Maynard
(Prop. 4.3(2)); the D=11 42-dimensional value reproduces the known
`≈4.0020697...` value. The larger Krylov/D16 numbers are stronger explicit
lower bounds for this `k` than that printed value, but they are not a new
threshold crossing, not a new prime-gap theorem and not a world record. The
report itself says so and is correct to do so. Details in §6.

---

## 1. Files audited / hashes

```
274040B09D3A65FA84764A263D24AB1A7C90D9DAF90E9F5CCA5ADE667843C6A0  krylov_certificate_k105_n11.json
D4FD7201BA88EF79224177F174F72D8CD7D4ACD71C91BEB0C3B10E9BD562CC77  krylov_moments_k105_n21.json
32A2D6178A03F741719AC6BDF6C37B73F302CDC9E59ECA04DA9F4D91A31FDF0C  certificate_k105_D11.json
D754961D8E91AA28996804D9B479F1956A5016AC7F551524353CC4C202E418B6  certificate_k105_D16.json
F0E45448312F57756A7A06F7B5059F0020C267AF8686DAC13A00B68D6DB0D329  report.md
AC3D9191A9DC90F157A4B2DD7BF8B46A80F8A349F50D755F4B6320D1B6463BAD  krylov_explore.py
32FD8BCC103DC9AA64899EFC9249BB7FF179EF2B105AAF4C50619EEA89340E6A  build_krylov_certificate.py
ED2CF57F410DB83B1BA09D14D3A1BD26C498D34B8D6A5EF3ED6F7F5514F03A7D  maynard_p1p2.py
```

`report.md` was read; `krylov_explore.py`, `build_krylov_certificate.py`,
`maynard_p1p2.py`, `verify_krylov_certificate.py`, `verify_certificate.py`
and `selftest.py` were read for the audit but are **not** imported by my
independent scripts (except the supplied verifiers were run as a check).

---

## 2. Definitions / normalization (source check)

Maynard arXiv:1311.4600v3, Prop. 4.1: for `F` supported on
`R_k={t_i>=0, sum t_i<=1}`,

```
I_k(F)   = int_{R_k} F^2
J_k^(m)(F) = int_{R_{k-1}} ( int_0^{1-sum_{j!=m} t_j} F(t with t_m) dt_m )^2 dt_{-m}
M_k      = sup_F sum_{m=1}^k J_k^(m)(F) / I_k(F).
```

Polymath8b (arXiv:1407.4897v4) eq. (31)-(33) and §7.1 have the same
normalization and define

```
(Lf)(t)=sum_{m=1}^k int_0^{1-sum_{i!=m}t_i}
          f(t_1,...,t_{m-1},u,t_{m+1},...,t_k) du,
```

so `sum_m J_k^(m)(F)=<LF,F>=<L^{1/2}F,L^{1/2}F>` and `I_k(F)=<F,F>`; `L` is
self-adjoint and positive semidefinite. Thus for `b_i=L^i1`
(`i>=0`) and `m_r=<L^r1,1>`:

```
<b_i,b_j> = m_{i+j},       <L b_i, b_j> = m_{i+j+1}.
```

For symmetric `F`, `sum_i J_i(F)=k J_1(F)`. The `I` denominator is the
single `I_k(F)`, not `k I_k(F)`; the `k` is only the number of equal
`J_i` terms. All three certificates use the correct normalization. No extra
factor of `k`, `1/2`, or `2` was found.

The P1/P2 family `{(1-P_1)^b P_2^c : b+2c<=D}` has
`N_D=(D+2)^2/4` for even D and `(D+1)(D+3)/4` for odd D; checking the listed
cases gives N=42 (D=11), 81 (D=16), 121 (D=20). The D=11 space is exactly
Maynard's 42-dimensional family from §8. No asymptotic or non-exact
"exponential basis" step is involved: `G_{b,2}(x)` is a finite polynomial
coefficient with integer `x=k` or `k-1`, and I rederived it from the finite
composition sum in Lemma 8.1 (see §5).

---

## 3. Independent recomputation of all Krylov moments

### 3.1 New implementation

Script: `tmp/round20/verifier/independent_krylov_moments.py`. It does not
import `krylov_explore` or any tool code. It represents a symmetric polynomial
in the monomial-symmetric basis `m_lambda` and implements the single-variable
integral directly from the definition:

```
int_0^{1-P1'} m_lambda(t',u) du
  = sum_{alpha in distinct padded parts of lambda}
        (1-P1')^{alpha+1}/(alpha+1) * m_{lambda minus alpha}(t').
```

Then it expands `(1-P1')^{alpha+1}` by multiplying by P1 (with an independently
implemented multiplicity formula for `P1*m_lambda`), lifts each
`(k-1)`-variable `m_mu` to k variables by
`sum_{j=1}^k m_mu(t with t_j omitted) = (k-length(mu)) m_mu(t)`, and integrates
`m_lambda` via the Dirichlet formula
`orbit(lambda,k)*prod lambda_i!/(k+|lambda|)!`.

**Result: all 22 moments m_0..m_21 recomputed from the operator definition
match the stored fractions exactly.** The term counts also match
`1,2,4,7,12,19,30,45,67,97,139,195,272,373,508,684,915,1212,1597,2087,2714,3506`.
The computation took about 106 s (comparable to the tool's 231 s).

The first four also match the published identities exactly:

```
m_0=1/k!,  m_1=2k/(k+1)!,  m_2=k(5k+1)/(k+2)!,  m_3=2k^2(7k+5)/(k+3)!.
```

(All stored moments are positive reduced Fractions.)

### 3.2 Brute-force sanity check of the recurrence

Script: `tmp/round20/verifier/verify_operator_smallk.py`. For `k=5` and `k=4`
it independently represents polynomials as dense raw monomials in the k
variables, applies `L` by the multinomial expansion of
`(1-sum_{i!=m}t_i)^(a_m+1)`, and integrates each monomial by the Dirichlet
integral. For n<=4 it reproduced the same moments as the symmetric-reduced
recurrence and checked `<L^i1,L^j1>=m_(i+j)` for i+j<=4. This validates the
one-variable integral/lift/multiplicity formulas on small exact cases.

Consequently the Hankel forms used by the certificate are exactly
`H1_{ij}=m_{i+j}` (basis Gram) and `H2_{ij}=m_{i+j+1}` (`L` form), up to the
common moment denominator. No hidden factor or wrong index was found.

---

## 4. Krylov n=11 certificate arithmetic (independent)

Script: `tmp/round20/verifier/verify_krylov_arithmetic.py`, reading only JSON.
Its results:

* `Q=10^30=10^rounding_digits`; the 11 integer coefficients `n` are nonzero
  (all entries nonzero, gcd 1).
* `D = lcm` of all 22 moment denominators; `scaled_moments[i]=D*m_i`
  exactly for i=0..21; `D` equals the stored `moment_denominator`.
* `S_basis = n^T H1 n` and `S_L = n^T H2 n` equal the stored values:

```
S_basis = 336231060168043035275118842613271549336213641132355158993556854025234272312160558827446700
S_L     = 1376659263772630614466240922240865903105973931134614886274213912535653617224138416364557082
gcd(S_L,S_basis) = 54.
```

* Reduced Rayleigh quotient equals the stored fraction exactly:

```
25493690069863529897522980041497516724184702428418794190263220602512104022669229932676983
--------------------------------------------------------------------------------------------------
6226501114223019171761460048393917580300252613562132573954756556022856894669639978286050
= 4.0943845672217129619336786282356326130033772268392805442455...
```

* threshold `409/100 = 4.09`; independent strict cleared integer

```
q*S_L - p*S_basis = 147422768533460019100485595258526632086013890328228599056637957244544346740173076030007900 > 0.
```

This is a strict quadratic-form certificate, not an eigenvalue-only claim.
The mpmath top eigenvalue (`eigenvalue_numeric`) is only candidate metadata;
the exact quotient follows from the integer vector and moment integers.
`rayleigh_decimal` agrees with the exact fraction to <1e-50.

---

## 5. P1/P2 certificates D11 and D16 (independent)

Script: `tmp/round20/verifier/verify_p1p2_gram_independent.py`. It rebuilds
both rational forms from Maynard Lemma 8.1-8.2 directly, using the explicit
composition sum for

```
G_{b,2}(x)=b! sum_{r=1}^b binom(x,r)
              sum_{b1+...+br=b,b_i>=1} prod_i (2b_i)!/b_i!
```

and the formula for `I` and `J_1`; `A_2=k J_1`. It does not import
`maynard_p1p2.py`.

For both `(k,D)=(105,11)` (N=42) and `(105,16)` (N=81):

* `basis` is the complete `(b,c)` list in the stored order (`c` then `b`);
  N=42/81.
* every entry of the independently rebuilt `I_scaled=D_I I` and
  `A2_scaled=D_A2 A_2` is exactly the corresponding JSON integer matrix entry;
* `D_I` and `D_A2` are exactly the least common multiples of the denominators
  of my independent rational matrices;
* the independent integer forms reproduce the stored quadratic values and
  reduced Rayleigh fractions.

Independent arithmetic check (`verify_p1p2_arithmetic.py`) also confirms:

```
D=11: 39503559015398976224176419264314401423746348612142132243810627799022672907893811201258549
      / 9870782211519704998968456133813020471324784508089251836485355269572227794373314284400128
      = 4.0020697619380471368680587934033554215...  > 40020697/10000000 = 4.0020697

D=16: 173114343388481018462760730004578456007522580960930527695011989010565946894095087426678841060550368302428142220545499844200767008521020886349814887063823176800991513895077763637
      / 43124645265776818070125280561658849861323441837518161576052151157527629382163408865086880532503210094826524213335496088310096409849210401311152234155816649992389887542529424160
      = 4.0142786641276422858465918932293313470481...  > 401/100 = 4.01.
```

The stored cleared differences are positive and equal to my recomputation;
`Q=10^40`/`10^80` matches `rounding_digits=40`/`80`; `I[0,0]=1/105!` and
`A2[0,0]=2*105/106!` are exact. The supplied `selftest.py` also passes
(constant weights at k=5,42,105; Maynard's k=5 polynomial exactly
1417255/708216; small moment identities).

The D=11 value agrees with Maynard's quoted `λ≈4.0020697...` (he computed
the 42-dimensional family b+2c<=11; the number is quoted in the proof of
Prop. 4.3, eq. (8.15)). The D=16 value is a larger explicit lower bound at
k=105; the Krylov value is larger still.

---

## 6. Comparison with Maynard / Polymath8b published values

**Already known, not new:**
* Maynard Prop. 4.3(2): `M_105>4`. The threshold crossing `M_k>4` and its
  consequence `H_1<=600` (with the known diameter-600 admissible 105-tuple)
  are Maynard's 2013 result.
* Maynard's proof quotes `λ≈4.0020697...` for the 42-dimensional
  `(P_1,P_2)` family. Our independently verified D=11 certificate gives
  `4.002069761938047...`, i.e. the same known computation rationalized.

**New relative to the printed same-k value:**
* D=16 gives `4.014278664127642...`; Krylov (n=11) gives
  `4.094384567221713...`. Both are strictly above the printed
  `4.0020697...` value at k=105. As explicit strict lower bounds they are
  new certificates.
* They do not reach `M_k>8`; so they provide no additional-prime
  consequence and do not change the known `H_1<=600` bound. No new
  prime-gap theorem follows.

**Not a world record:**
* Polymath8b Table 3 (arXiv:1407.4897v4 p.60) has no k=105 row. It lists
  larger values at other k, e.g. `M_54>=4.00223`, `M_60>=4.09101`,
  `M_100>=4.46424`. The local text elsewhere only repeats Maynard's
  `M_105>4`. Thus there is no same-k published Table-3 value above these
  numbers, but Table 3's `M_100>4.46424` is numerically far above all
  values here; this is not a world-record claim. No exhaustive literature
  search was done. The report's stated scope and disclaimers are correct.

All values are exact rational lower bounds for explicit test functions, not
the true supremum `M_k`, and no rigorous finite-dimensional upper bound is
provided. Numeric convergence/asymptotic statements (D=20, P1-only, slack
families) were not used for the certified claims; the two exact P1/P2
families and the Krylov family are legitimate symmetric Riemann-integrable
test functions supported on `R_105`, exactly as in Prop. 4.1.

---

## 7. Caveats / non-blocking observations

1. The supplied `verify_certificate.py` imports `maynard_p1p2` (the same
   generator) and `verify_krylov_certificate.py --recompute-moments` imports
   `krylov_explore`. My full independent rebuild avoids that circularity;
   the supplied scripts were run only as additional consistency checks.
2. `eigenvalue_numeric`, `rayleigh_decimal` extra digits, D=20/P1-only
   exploratory values, conditioning numbers and timings are not used as
   proof. The proofs are the exact quadratic forms and the positive cleared
   integers above.
3. "Maynard's value 4.0020697" is quoted in the proof/eq. (8.15), while
   Prop. 4.3's statement itself says `M_105>4`; the report conflates those
   two wording locations slightly, but the mathematical comparison to
   eq. (8.15) is correct.
4. The report's positive difference phrase `0.092314805...` for Krylov vs
   Maynard is obtained against the 4.002069761938... D=11 value; against
   the literal truncated `4.0020697` it is `0.092314867...`. This is a
   harmless digit-rounding wording point, not a mathematical error.
5. No public docs were modified; only `tmp/round20/verifier/` was written.

---

## 8. Reproduce

```powershell
python tmp/round20/verifier/verify_krylov_arithmetic.py
python tmp/round20/verifier/independent_krylov_moments.py
python tmp/round20/verifier/verify_operator_smallk.py
python tmp/round20/verifier/verify_p1p2_gram_independent.py
python tmp/round20/verifier/verify_p1p2_arithmetic.py
```

Evidence files: `krylov_arithmetic_output.txt`,
`independent_krylov_moments_output.txt`,
`verify_operator_smallk_output.txt`, `p1p2_gram_independent_output.txt`,
`p1p2_arithmetic_output.txt`.
