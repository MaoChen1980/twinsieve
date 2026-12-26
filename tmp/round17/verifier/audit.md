# Round 17 independent audit — Maynard–Tao variational formula and the `tmp/round17/tool` prototype

**Auditor:** independent verifier (not the tool author).
**Workspace:** `E:\claude\twinsieve`. Wrote only under `tmp/round17/verifier/`.
**Date:** 2026-12-25.
**Environment:** Python 3.13.13, mpmath 1.3.0, numpy 2.5.2, scipy 1.17.1.
**Tool revision audited:** `maynard_tao_variational.py` SHA256
`50FF9C7AD31F4D7A3790EDFB237D7FC1B2304FC3BB0DDCC766F4583BB9A2F96A`;
`report.md` SHA256
`98D81805990ED161BC9B5940111953D436BE6E9F766168FF3C4A534206B5CC69`.

---

## Verdict

**ACCEPT** for the formula/normalization and for the numerical tool prototype as a
finite-dimensional lower-bound engine for the Maynard–Tao ratio.

No formula error, no missing factor of `k`, and no wrong threshold was found.
Every independent check agrees with the tool (exact Gram matrices, constant
identity, small-`k` eigenvalues, large-degree eigenvalues, high-precision
stability, and a published rational witness). The only findings are
non-blocking wording/scope warnings and generic numerical caveats, listed in
§6. They are **not** numerical failures of the tool.

The tool is **not** a rigorous interval-arithmetic proof and its `M_k` table is
a **restricted finite-dimensional lower bound**, not the true supremum. Its own
report says so.

---

## 1. What the two primary sources actually define

### 1.1 Maynard, *Small gaps between primes*, arXiv:1311.4600v3

URL: <https://arxiv.org/abs/1311.4600> (v3, 28 Oct 2019; used by ar5iv at
<https://ar5iv.labs.arxiv.org/html/1311.4600>). In §4:

* **Proposition 4.1** defines (with `F` supported on
  `R_k = {(x_1,...,x_k) in [0,1]^k : sum x_i <= 1}`):
  ```
  I_k(F) = ∫_0^1 ... ∫_0^1 F(t_1,...,t_k)^2 dt_1...dt_k

  J_k^(m)(F) = ∫_0^1 ... ∫_0^1
                 ( ∫_0^1 F(t_1,...,t_k) dt_m )^2
                 dt_1...dt_{m-1} dt_{m+1}...dt_k .
  ```
  Because `F` is zero outside `R_k`, the inner integral is effectively over
  `0 <= t_m <= 1 - sum_{j != m} t_j`, and `I_k` is effectively an integral over
  `R_k`. There is **no factor of `k` in `I_k(F)`**.
* **Proposition 4.2** defines
  ```
  M_k = sup_{F in S_k}  ( sum_{m=1}^k J_k^(m)(F) ) / I_k(F),
  r_k = ceil( theta M_k / 2 ).
  ```
  This is the correct normalization: the numerator is the **sum over the `k`
  coordinates**, the denominator is the single `I_k(F)`.
  Consequently, for level `theta`, at least `r` of the `n+h_i` are prime when
  `theta M_k / 2 > r-1`, i.e. `M_k > 2(r-1)/theta`.
  For "at least two primes" at `theta = 1/2` this is exactly `M_k > 4`.
  For "at least three primes" it is `M_k > 8`, etc.
* **Proposition 4.3** states `M_5 > 2`, `M_105 > 4`,
  `M_k > log k - 2 log log k - 2` for large `k`.
  Eq. (8.15) reports `lambda ≈ 4.0020697... > 4` for `k=105` with the
  42-dimensional basis `b+2c <= 11`; eqs. (8.16)–(8.17) give the explicit `k=5`
  polynomial and
  ```
  sum_m J_5^(m)(F) / I_5(F) = 1417255 / 708216 > 2.
  ```
* Eq. (7.1) restates the `M_k` supremum; eq. (7.2) defines the operator
  `L_k` whose quadratic form is `sum_m J_k^(m)`.

### 1.2 Polymath8b, *Variants of the Selberg sieve, and bounded intervals containing many primes*, arXiv:1407.4897v4

URL: <https://arxiv.org/abs/1407.4897>; HTML:
<https://arxiv.org/html/1407.4897v4>; pdf:
<https://arxiv.org/pdf/1407.4897v4>.

* **Eqs. (31)–(33)** (Section 3, "Theorem 3.8 (Sieving on the standard
  simplex)") define
  ```
  I(F)   = ∫_{[0,∞)^k} F(t_1,...,t_k)^2 dt_1...dt_k
  J_i(F) = ∫_{[0,∞)^{k-1}}
             ( ∫_0^∞ F(t_1,...,t_k) dt_i )^2 d t_{-i}
  M_k    = sup_F ( sum_{i=1}^k J_i(F) ) / I(F).
  ```
  Again: denominator is `I(F)`, not `k I(F)`; numerator is the sum of `k`
  one-coordinate functionals. (If `F` is **symmetric**, `J_i(F)` is independent
  of `i`, so `sum_i J_i(F) = k J_1(F)`; this is the only place a factor of
  `k` enters. It is not an extra factor in the definition of `M_k`.)
* **Theorem 3.8**: if `EH[theta]` holds and
  `M_k > 2m/theta`, then `DHL[k, m+1]` holds.
  With `theta = 1/2`, `m = 1`: `M_k > 4`. This is the exact threshold for two
  primes in the interval. (`DHL[k,m+1]` = infinitely many `n` with at least
  `m+1` primes among the `k` shifts.)
  Warning: unconditionally Bombieri–Vinogradov gives only every
  `theta < 1/2`. Since the threshold is **strict**, `M_k > 4` lets one take
  `theta` in `(4/M_k, 1/2)`; `M_k = 4` exactly does **not** suffice
  (`r_k = ceil(1) = 1`). The source's own Theorem 1.3 uses
  `theta = 1/2 - eps`.
* **Corollary 6.3**: `M_2 = 1/(1 - W(1/e)) = 1.38593...` (with the Lambert
  `W`-function). This is the *exact* `M_2`, not a bound.
* **Corollary 6.4**: `M_k <= (k/(k-1)) log k` for `k >= 2`
  (e.g. `M_2 <= 2 log 2 = 1.38629...`, `M_4 <= (4/3) log 4 = 1.84839...`).
  (The upper bound is not tight at small `k`.)
* **Section 7.1 / Table 3** (Krylov lower bounds): `M_2 >= 1.38593`,
  `M_3 >= 1.64644`, `M_4 >= 1.84540`, `M_5 >= 2.00714`,
  `M_54 >= 4.00223`, ...
  Also `⟨1,1⟩ = 1/k!` and `⟨L1,1⟩ = 2k/(k+1)!`, matching the constant
  calculation below.

### 1.3 Answer to the normalization questions

| Question | Answer from sources |
|---|---|
| Does `I_k(F)` contain a factor `k` or not? | No. `I_k(F)=∫_{R_k} F^2`; only the single integral. |
| Is `J_i` a one-coordinate integral? | Yes: integrate `F` in coordinate `i` (over its allowed interval), square, integrate over the other `k-1`. `J_k^(m)` in Maynard = `J_m` in Polymath8b. |
| Is `M_k = sum_i J_i / I` or `k J_1/I`? | Literature: the **sum** `sum_i J_i(F) / I(F)`. For **symmetric** `F` this equals `k J_1(F)/I(F)`. `M_k` has no extra `k` beyond the sum. |
| Is `M_k > 4` the threshold at level `theta=1/2`? | Yes, for "at least two primes" (`m=1`, `DHL[k,2]`). General threshold `M_k > 2m/theta`; for `theta=1/2`: `M_k > 4m`. Strict `>` is needed. For at least three primes (`m=2`) it is `M_k > 8`. |

---

## 2. Constant function: exact calculation

Let `F = 1` on `R_k`.

```
I_k(1) = vol(R_k) = 1/k! .

J_k^(m)(1) = ∫_{R_{k-1}} ( 1 - sum_{j != m} t_j )^2 dt
            = 2! / ((k-1)+2)! = 2/(k+1)! .
```

(Used the Dirichlet integral
`∫_{R_n}(1-sum t)^a dt = a!/(n+a)!`.) Hence

```
sum_{m=1}^k J_k^(m)(1) = k * 2/(k+1)! = 2k/(k+1)!

R(1) := [sum_m J_k^(m)(1)] / I_k(1) = [2k/(k+1)!] / [1/k!] = 2k/(k+1).
```

For `k=2`: `R(1) = 4/3 = 1.333333...`. This is **the Rayleigh quotient at
`F=1`**, a lower bound for `M_k`, **not** the value of `M_2`.

The literature's value is `M_2 = 1/(1-W(1/e)) = 1.38593327599819425386...`
(Polymath8b Cor. 6.3), strictly larger than `4/3`. **There is no conflict**:
`F=1` is simply not the optimizer. The values `R(1)` for `k=1..8` are
`1, 4/3, 3/2, 8/5, 5/3, 12/7, 7/4, 16/9`.

I checked these with exact fractions and with direct smooth nested `scipy.integrate.quad`
(no Beta formula): for `k=2,3,4` the direct quadrature gives
`I=0.5, 0.1666666667, 0.0416666667`; `J_1=0.3333333333, 0.08333333333,
0.01666666667`; `k J_1/I = 1.3333333333, 1.5, 1.6`.

If anyone documents "`M_2 = 4/3`", that would be a **conceptual/normalization
error** (constant test mistaken for a supremum); the tool's report does **not**
do that — it writes `M_2(1) = 4/3`, i.e. the value at `F=1`, which is correct.

---

## 3. Independent numerical construction (`check.py`)

I did not use any code or formula from `tmp/round17/tool` for this part.
For a full **non-symmetric monomial basis** `t^alpha`, `|alpha|<=D`, I used the
paper's raw definitions and exact `Fraction` arithmetic:

```
I_{alpha,beta} = (prod_j (alpha_j+beta_j)!) / (k + |alpha|+|beta|)!
J_{alpha,beta} = sum_{i=1}^k
   (alpha_i+beta_i+2)! * prod_{j != i}(alpha_j+beta_j)!
   / [ (alpha_i+1)(beta_i+1) * (k+1+|alpha|+|beta|)! ] .
```

Then solved the generalized eigenproblem `J v = lambda I v`.
Largest generalized eigenvalue = largest quotient `sum_i J_i(F)/I(F)` on that
polynomial subspace.

### 3.1 Values and convergence (independent)

| k | D | dim | lambda_max (`= R` for this subspace) | literature comparison |
|---|---:|---:|---:|---|
| 2 | 2 | 6 | 1.385653465476 | below exact `M_2` |
| 2 | 4 | 15 | 1.385930947159 | below |
| 2 | 6 | 28 | 1.385933255583 | below |
| 2 | 8 | 45 | 1.385933275816 | below |
| 2 | 10 | 66 | 1.385933275997 | exact `M_2=1.3859332759981942` |
| 2 | 11 | 78 | 1.385933275998 | (float limited) |
| 3 | 2 | 10 | 1.643880993363 | below Table 3 lower bound 1.64644 |
| 3 | 3 | 20 | 1.646031256962 | below |
| 3 | 4 | 35 | 1.646364844417 | below |
| 3 | 5 | 56 | 1.646427240032 | below |
| 4 | 2 | 15 | 1.837453638410 | = tool row |
| 4 | 3 | 35 | 1.843715439561 | = tool row |
| 5 | 2 | 21 | 1.990552559166 | = tool row |
| 5 | 3 | 56 | 2.002887195763 | = tool row |

All values are below the published `Table 3` lower bounds (which use larger
spaces) and below the proven upper bound `k/(k-1) log k`: this is exactly the
expected ordering for a restricted subspace.

### 3.2 Direct quadrature cross-check

For `F = 1 + t_1 t_2` on the `k=2` triangle, direct nested quadrature gives

```
I = 0.5888888888888889      (exact 53/90)
J_1+J_2 = 0.7714285714285715
ratio = 1.3099730458221024
```

and the exact monomial-matrices give the identical values
(`I=0.5888888888888888`, `J=0.7714285714285715`, `ratio=1.3099730458221026`,
difference ~1e-16). Random coefficient trials matched between exact and
quadrature paths.

### 3.3 Published rational witness (normalization check beyond the constant)

Substituting Maynard's `k=5` polynomial (8.16),
`P = (1-P_1)P_2 + (7/10)(1-P_1)^2 + (1/14)P_2 - (3/14)(1-P_1)`,
`P_1=sum t_i`, `P_2=sum t_i^2`, into my independent exact integrals gives

```
sum_m J_5^(m)(P)/I_5(P) = 1417255/708216 = 2.0011620748472216...
```

which **exactly matches** the published eq. (8.17). This independently validates
the `J_i` normalization (not just the constant test).

### 3.4 Stability / numerical warning

The raw full-monomial `I` matrix becomes severely ill-conditioned with degree
(`cond(I)` ~3.6e3 at `k=2,D=2`, ~1.2e19 at `D=10`, ~1.3e22 at `D=12`).
At `D=12` scipy's float generalized eigensolver fails its positive-definiteness
check; at `D=10,11` the smallest float eigenvalue is spurious negative
(~ -4e-4, -9.3e-3) while the **largest** eigenvalue is still stable
(1.385933275997 vs exact 1.385933275998194). This is a **purely numerical
conditioning issue of the naive basis**, not a formula error; exact rational
Gram entries are fine. This is precisely why the lead tool's exact rational
`LDL^T` whitening is a sensible design.

---

## 4. Review of `tmp/round17/tool/maynard_tao_variational.py`

### 4.1 What the code computes

* Basis: symmetric monomials `m_lambda(t_1,...,t_k)` (`lambda` a partition,
  `|lambda|<=d`, `length<=k`). No normalization coefficient other than 1 per
  distinct permutation monomial; that is the standard monomial symmetric
  polynomial.
* `I_{lambda,mu}` by expanding both `m_lambda` into permutation monomials and
  the Dirichlet formula — matches the standard formula.
* `J_{lambda,mu}` is the **single-coordinate** functional
  `J_1(m_lambda,m_mu) = ∫_{R_{k-1}} (∫_0^{1-|t|} m_lambda(t,u)du)
  (…m_mu…) dt`. It uses the identity
  `∫_0^L m_lambda(t,u)du = sum_b m_{lambda minus one part b}(t) L^{b+1}/(b+1)`.
* It solves `J x = lambda I x` by exact rational LDL of `I`, exact
  `B=L^{-1} J L^{-T}`, then `C = D^{-1/2} B D^{-1/2}` in high precision and
  `mpmath.eigsy`. Reports `lambda_max` and **`M_max = k * lambda_max`**.

The code's `M_max = k*lambda` is the right conversion **because the basis is
symmetric** and `J` is `J_1`: for symmetric `F`, `sum_i J_i(F)=k J_1(F)`.
Without symmetry, `M_k(F) = sum_i J_i(F)/I(F)`, not `k J_1(F)/I(F)`.

Restricting to symmetric `F` is harmless: `L=sum_i L_i` commutes with all
coordinate permutations and is positivity preserving (positive kernel), so a
nonnegative top eigenfunction exists and may be averaged to a nonzero
symmetric one. Numerically, my full non-symmetric monomial top eigenvalues
(`k=2..5`, §3.1) equal the tool's symmetric-basis values.

### 4.2 Exact Gram comparison to my independent construction

For

`(k,d) = (2,1),(2,2),(2,3),(3,1),(3,2),(4,2),(5,2),(5,3)`

I expanded the same symmetric basis from my own raw monomial formulas, building
`I`, each `J_i` separately, and `sum_i J_i`; then compared every entry to the
tool's `exact_grams(k,d)`:

```
I_equal=True, J1_equal=True, all_Ji_equal=True, sum_Ji=True   (all 8 cases)
```

i.e. exact `Fraction` equality, entry by entry. In particular the tool's `J`
equals my `J_1` for all these cases, and my `sum_i J_i = k * J_1` as expected.

For larger degrees I recomputed the Grams from the raw definitions and
re-solved with an independent float generalized eigensolver:

```
k=4 d=4 n=12 -> 1.844988528150  (report: 1.84498852814952843)
k=4 d=5 n=18 -> 1.845309943883  (report: 1.84530994388317407)
k=5 d=4 n=12 -> 2.005879371463  (report: 2.00587937146087179)
k=5 d=5 n=19 -> 2.006794291410  (report: 2.00679429140197042)
k=6 d=5 n=19 -> 2.142857819947  (report: 2.14285781998851804)
```

agreement to ~1e-10 or better (float-limited on my independent side), with
exact `Fraction` equality of all Gram entries in these cases too.

### 4.3 Small-`k` check of the lead tool (they did not tabulate k=2,3)

I ran their CLI for `k=2, d=0..10` and `k=3, d=0..5` at 100 digits:

```
k=2 d=0  -> M_max = 1.333333333333...   (= constant, 4/3)
k=2 d=1  -> 1.38309518948453
k=2 d=2  -> 1.38565346547634
k=2 d=4  -> 1.385930947158976
k=2 d=6  -> 1.385933255583490
k=2 d=8  -> 1.385933275816030
k=2 d=10 -> 1.385933275996555
(and at 120 digits, d=12 -> 1.3859332759981794378)
exact M_2 = 1/(1-W(1/e)) = 1.3859332759981942539
```

So the tool converges to the literature's exact `M_2`; at `d=12` it is below by
only ~1.5e-14 (relative ~1.1e-14). Its `k=3` values equal my independent
values at every degree I compared (`d=2..5`; e.g.
`d=5 -> 1.646427240032063...`; `d=0` is the exact constant `3/2`).
These are consistent with the Polymath8b Table 3 bound `M_3 >= 1.64644`.

### 4.4 Stability, nullity, residual claims

I reran the tool's `selftest`: exit code 0, `ALL SELFTESTS PASSED`.
Checked its `verify_80_160.json` (18 rows, k=4,5,6; d=0..5):

* relative difference `M_max(80dps)` vs `M_max(160dps)`: min `5.39e-83`,
  max `6.38e-81`; agreeing decimal digits 80–82. Claim confirmed.
* max relative L2 residual at 160 dps: `7.09e-160` (claim confirmed).
* max `cond(C_nonzero)` over the grid: 284.978. Claim confirmed.
* claimed exact nullities `(4,4)=1, (4,5)=2, (5,5)=1` (also `(2,3)=2`)
  confirmed independently by exact rational `sympy.Matrix.rank` on the
  tool's `J`: ranks 11,16,18,4 for dimensions 12,18,19,6. The tool's zero
  pivots are genuine singular `J` modes, not eigensolver failure.

The report's table values for the rows I checked independently agree.
The `J` of the tool is genuinely singular for small `k` (e.g. `k=2,d=12`
has rank 13 of 49); the code handles this by certifying `J>=0` exactly and
computing condition numbers on the positive part only. Good practice.

---

## 5. Does the prototype support a Maynard–Tao claim?

No new bound is claimed by the tool. Its largest computed values are

```
M_4 <= 1.84531 (d=5), M_5 <= 2.00679 (d=5), M_6 <= 2.14286 (d=5),
```

all far below 4, so none reaches the threshold `M_k>4` for two primes at
`theta=1/2`. This is consistent with the literature (Maynard needed `k=105`
with a 42-dimensional degree-<=11 basis to get `M_105>4`; Polymath8b later
`k=54`). The prototype is correctly scoped as a numerical exploration tool.
The report's caveats (`k<=6`, `d<=5`, no rigorous enclosure) are appropriate.

---

## 6. Findings: hard failures, numerical caveats, normalization/wording

### Hard failures

**None found.** No incorrect `I_k`/`J_k` formula, no missing `k`, no wrong
threshold, and no numerical instability in the tool's own reported outputs.

### Non-blocking wording / scope issues (not numerical errors)

1. **`M_k(F) = k J_k(F)/I_k(F)` needs "for symmetric `F`".**
   The report's opening line (and the prover certificate's shorthand) can be
   read as the general definition. The general definition is
   `M_k(F) = sum_{i=1}^k J_i(F)/I_k(F)`. The identity
   `sum_i J_i(F) = k J_1(F)` holds only for symmetric `F`. The tool's basis is
   symmetric, so all its numbers are correct; this is a notation/documentation
   issue only. Suggest writing `M_k(F)=k J_1(F)/I_k(F) (F symmetric)`.
2. **`M_2=4/3` would be wrong as a statement about the supremum.**
   `4/3` is merely `R(1)=sum_i J_i(1)/I(1)`. Literature `M_2=1.38593...`.
   The report correctly labels it `M_2(1)`, but any downstream summary that
   drops the `(1)` would be a conceptual/normalization error.
3. **The table column labelled `M_k` is a finite-dimensional lower bound.**
   Strictly it is `M_{k,d}` (max over the symmetric monomials of degree <= d);
   `M_{k,d} <= M_k`. The report's caveats say this; readers should not quote
   e.g. `1.845309...` as the true `M_4` (Polymath8b only knows `>=1.84540`).
4. **Threshold is `M_k>4` for two primes at `theta=1/2` only under the
   normalization `sum_i J_i/I`, and it is a strict inequality.** If one uses
   the single-coordinate `lambda=J_1/I`, the threshold is `lambda>4/k`.
   The tool's `M_max=k*lambda` is the right object; `lambda_max` alone is not.
   Also, unconditionally BV gives only `theta<1/2`, so `M_k>4` must be strict
   (then choose `theta in (4/M_k,1/2)`). `M_k=4` exactly is not enough.
5. **Scope:** the tool's values `k<=6,d<=5` are all `<2.15`, so they do not
   establish `M_k>4`. That is expected and not a defect.

### Numerical caveats (not formula failures)

* `mpmath.eigsy` rounding is not interval arithmetic; report says so. The
  80/160-digit agreement is numerical evidence, not a proof of an enclosure.
* The **naive full-monomial** generalized eigensolver loses positive
  definiteness at high degree due to conditioning (`cond(I)` reaches
  ~1e22 at `k=2,D=12`). The tool avoids this with exact rational `LDL^T`
  whitening; its own `cond(C_nonzero)<=285`. This difference is purely
  numerical.
* The tool's `J` can be exactly singular (genuine zero modes); the reported
  finite positive eigenvalues are unaffected. Exact nullities were confirmed
  by rational rank.

---

## 7. Reproduce

From `E:\claude\twinsieve`:

```powershell
python tmp/round17/verifier/check.py
python tmp/round17/verifier/crosscheck_tool.py
python tmp/round17/verifier/indep_highd.py
python tmp/round17/verifier/nullity.py

python tmp/round17/tool/maynard_tao_variational.py selftest
python tmp/round17/tool/maynard_tao_variational.py table --ks 2 --dmin 0 --dmax 10 --dps 100
python tmp/round17/tool/maynard_tao_variational.py single --k 2 --d 12 --dps 120
```

Evidence files in this directory:

* `check.py` and `check_output.txt` — independent exact monomial construction,
  constant table, direct quadrature, convergence, Maynard k=5 witness.
* `crosscheck_tool.py` and `crosscheck_output.txt` — exact entry-by-entry
  comparison of the tool's `I`,`J` with an independent construction.
* `indep_highd.py` and `indep_highd_output.txt` — independent Grams +
  eigen-solve for higher degrees (k=4,5,6).
* `nullity.py` — exact nullity cross-check via sympy.
* `tool_k2_d12.json` — tool output at k=2,d=12, 120 digits.
* `m2.py` — 60-digit exact `M_2` value from the Lambert W formula.
* `polymath8b.html`, `polymath8b.txt` — locally saved copy of the Polymath8b
  source (arXiv HTML v4) used for the quotations above.

---

## 8. Bottom line

The Maynard–Tao normalization in the lead's tool is correct:

```
M_k = sup_F (sum_{i=1}^k J_i(F))/I_k(F),
I_k(F)=∫_{R_k}F^2,  J_i(F)=∫(∫F dt_i)^2 dt_{-i},
```

`M_k` is the supremum of the **sum** quotient, already containing the `k`
coordinates; the single-coordinate eigenvalue must, and in the tool does,
get multiplied by `k` for symmetric `F`. At `theta=1/2` the threshold for at
least two primes is exactly `M_k>4` (strict). The constant test gives
`2k/(k+1)` (so `4/3` at `k=2`) as a lower bound only; the true `M_2` is
`1.385933275998...`, so there is no conflict. The tool's exact matrices,
eigenvalues, precision and stability claims reproduce independently. **ACCEPT.**

---

## 9. Addendum — strict rational certificates (second pass)

Independently re-verified `tmp/round17/tool/rational_certificates.json` from
the raw integers, without importing tool/generator code. Verdict **ACCEPT**:
`I_integer_matrix = D_I A` and `J_integer_matrix = D_J J_1` hold exactly for
both cases with `D_I,D_J` the exact lcm denominators; the integer vector
reproduces the stated `c=n/Q` forms; `M_6(c)>15/7` and `M_5(c)>2` hold by
positive cleared integer inequalities. Full detail:
[audit_rational_certificates.md](<E:\claude\twinsieve\tmp\round17\verifier\audit_rational_certificates.md>).
The tool's standalone verifier is correct for its internal-consistency checks
but does not check the JSON matrices against mathematical `A,B`; that gap was
closed by the independent script.
