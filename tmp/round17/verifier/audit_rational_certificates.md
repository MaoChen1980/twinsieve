# Round 17 verifier addendum — strict rational Rayleigh certificates

**Auditor:** independent verifier. **Date:** 2026-12-25.
**Scope:** re-check `tmp/round17/tool/rational_certificates.json` from the raw
integer data, without importing the tool's generator or Gram code.
Wrote only under `tmp/round17/verifier/`.

**Verdict: ACCEPT.**

Both strict rational inequalities are correct and are genuinely certificates
for the previously accepted Gram matrices `A` (`I`) and `B` (`J_1`):

```
M_6(c) = 31757816115296370437929071498125359291
       / 14820309503999913865604435638965311846
       = 2.14285781998851803545250552504856567286987114…  > 15/7

M_5(c) = 524846691343045240496079668005866477
       / 261534873600014620162046070485135168
       = 2.00679429140197042096624716438818110944228133…  > 2
```

The cleared positive integers are respectively

```
7*6*D_I*S_J - 15*D_J*S_I
  = 734882404494975269703346045133098440173568000 > 0

5*D_I*S_J - 2*D_J*S_I
  = 2904580386487187048489600900195121481767360000 > 0
```

with the stated denominators `D_I`, `D_J`. No wrong normalization or
non-symmetric mixing was found.

---

## 1. Inputs and hashes

Audited JSON: `tmp/round17/tool/rational_certificates.json`
(SHA256 `77B936E7AA502B58053DF1B18F10EDA1B53BA5CAD2F073F7F6B7BDA374FDCBA9`).

Tool verifier read and run:
`tmp/round17/tool/verify_rational_certificate.py`
(SHA256 `8824580809FAFC51D55865B6B289CB4E381148EFCBCDC9192D7D0AD7BE421803`).
Its run printed `ALL STANDALONE RATIONAL CERTIFICATES VERIFIED`, exit 0
(my captured log: `tool_verify_rational_run.txt`).

Schema: `round17-rational-rayleigh-certificate-v1`, two cases:
`(k,d)=(6,5)` and `(5,5)`, both `basis_size=19`.

### What I read in the tool verifier

I read the entire script. It reads only `integer_vector_n`, the two integer
matrices, `D_I`, `D_J`, the stored quadratic forms, threshold and margin. It
recomputes `S_I=n^T I_int n`, `S_J=n^T J_int n`, then
`M=F(k*D_I*S_J, D_J*S_I)` and
`W=q*k*D_I*S_J - p*D_J*S_I > 0`. For what it checks, its algebra is correct.

**Coverage gap it does not close:** that script never checks that the JSON's
`I_integer_matrix`, `J_integer_matrix`, `D_I`, `D_J`, or `basis` actually come
from the mathematical `I`, `J_1` and the claimed monomial basis. It is a
self-consistency check of the integer data. I therefore added the independent
Gram reconstruction below. After that check, the combination is a valid proof.

---

## 2. Independent reconstruction of `A` and `B` from the JSON basis

My script `verify_rational_certificates_independent.py` imports no tool code.
It only reads the JSON and builds, from the definitions for the symmetric
monomial basis (`m_lambda` = sum over **distinct** permutations of the
zero-padded partition, coefficient 1),

```
A_{lambda,mu} = int_{Delta_k} m_lambda m_mu
B_{lambda,mu} = int_{Delta_{k-1}}
                  ( int_0^{1-sum s} m_lambda(s,u) du )
                  ( int_0^{1-sum s} m_mu(s,u) du ) ds
```

using exact `Fraction` Dirichlet/Beta integrals and explicitly expanding each
symmetric monomial into its distinct permutation monomials. This is the
**single-coordinate** `J_1` (last coordinate), not `sum_i J_i`.

Checks performed and passed for both cases:

1. `basis` equals the complete list of partitions with `|lambda| <= d`,
   `length <= k`, in the tool's ordering (same 19 partitions used in the
   previously accepted audit).
2. `D_I` equals the **least common multiple** of all denominators of my
   independently rebuilt `A`.
3. `D_J` equals the **least common multiple** of all denominators of my
   independently rebuilt `B`.
4. Every entry of `I_integer_matrix` equals `D_I * A[i][j]` exactly (all
   19x19 entries, exact integer equality).
5. Every entry of `J_integer_matrix` equals `D_J * B[i][j]` exactly (all
   19x19 entries, exact integer equality; `B` is `J_1`, not `sum_i J_i`).
6. Both integer matrices are symmetric.

Results:

| case | `D_I` | equals lcm | `D_J` | equals lcm | entries match A,B |
|---|---:|---|---:|---|---|
| k=6,d=5 | 871782912000 | YES | 177843714048000 | YES | YES (exact) |
| k=5,d=5 | 326918592000 | YES | 1307674368000 | YES | YES (exact) |

The `(6,5)` and `(5,5)` matrices also agree with the matrices I had accepted in
the first audit (exact `Fraction` comparison done there), so these are the same
`A,B`, not a differently normalized copy. In particular the JSON `J` is
`J_1`; the factor `k` is applied only in the final M formula.

---

## 3. Independent integer recomputation

From the JSON integers only (my own loop, not the tool's `_quadratic_form`):

| quantity | k=6,d=5 | k=5,d=5 |
|---|---:|---:|
| `S_I = n^T I_int n` | 871782911999994933270849155233253638 | 326918592000018275202557588106418960 |
| `S_J = n^T J_int n` | 63515632230592740875858142996250718582 | 524846691343045240496079668005866477 |
| `M = k D_I S_J/(D_J S_I)` | 31757816115296370437929071498125359291 / 14820309503999913865604435638965311846 | 524846691343045240496079668005866477 / 261534873600014620162046070485135168 |
| decimal | 2.14285781998851803545250552504856567… | 2.00679429140197042096624716438818111… |
| threshold `p/q` | 15/7 | 2/1 |
| `W=q k D_I S_J - p D_J S_I` | 734882404494975269703346045133098440173568000 | 2904580386487187048489600900195121481767360000 |
| `W>0` | YES | YES |
| `M-p/q` | 10035296555011633852271771119621 / 14820309503999913865604435638965311846 | 1776944143016000171987527035596141 / 261534873600014620162046070485135168 |

All four stored quadratic forms (`n_quadratic_I`, `n_quadratic_J`,
`I_quadratic_form_c`, `J_quadratic_form_c`) equal `S_I/D_I`, `S_J/D_J`,
`S_I/(D_I Q^2)`, `S_J/(D_J Q^2)` with `Q=10^12`, exactly. Thus the stated
`c=n/Q` convention is the one actually used; the `Q^2` cancels in the ratio.
The stored `exact_M_k_of_c`, `strict_margin`, `cleared_strict_inequality.value`
all equal my independent recomputation. `M - p/q` also equals
`W/(q D_J S_I)`.

For the extra claim: `M_6 > 107/50 = 2.14` is true
(`W2 = 50*6*D_I*S_J - 107*D_J*S_I > 0`); for `k=5` it is false
(`W2 < 0`), and the JSON makes no such claim for k=5.

The integer vector has gcd 1 in both cases; all entries are integers; length 19
equals `basis_size`; not all zero (k=5 has one zero coordinate, harmless).

---

## 4. Normalization / symmetry check (the important risk)

* The basis in the JSON is exactly the symmetric monomial basis (partitions;
  each `m_lambda` is the sum over distinct permutation monomials). Hence
  `F_c = sum_i c_i m_{lambda_i}` is symmetric for any rational `c`.
* For symmetric `F`, `sum_{i=1}^k J_i(F) = k J_1(F)`. Therefore the correct
  Maynard `M_k(F)=sum_i J_i(F)/I(F)` equals
  `k * c^T B c / c^T A c` with `B = J_1`. This is exactly what the JSON
  computes (`M = k D_I S_J/(D_J S_I)`).
* If one dropped the `k`, the quotients would be
  `0.357142969998086…` (k=6) and `0.401358858280394…` (k=5), which would *not*
  exceed the claimed thresholds. The factor `k` is present and necessary.
* If one mistakenly used `sum_i J_i` as `J_integer_matrix` **and** kept the
  factor `k`, the result would be `k` times too large. I verified the JSON
  `J_integer_matrix` is exactly `D_J * J_1`, not `D_J * sum_i J_i`; so this
  error is absent.
* No non-symmetric basis element appears. Basis order matches the previously
  accepted matrices, and vector `n` couples to that order (verified by the
  exact quadratic forms).
* `I` and `J` are genuine Gram matrices (`A` positive definite; the selected
  rational combination has `S_I>0`). No sign/scale inconsistency of `D_I` or
  `D_J` exists; both are the exact lcms.

---

## 5. Non-blocking comments / requested fixes (if any)

1. **Tool verifier coverage (recommendation, not a certification failure).**
   `verify_rational_certificate.py` checks only internal JSON arithmetic. It
   would also pass for arbitrary integer matrices that happen to make the
   ratio large. Please add (or keep attached) the check
   `I_int == D_I*A`, `J_int == D_J*B` from an independent definition; I did
   this in `verify_rational_certificates_independent.py` and it passes.
2. **`rounded_vector_close_to_numeric` is not part of the proof.** It is a
   floating-point metadata assertion; only the integer/Fraction inequality
   matters. The certificate itself is exact and does not depend on it.
3. **Scope.** These are lower bounds for the two explicit vectors `c` in a
   fixed degree-5 symmetric subspace, not for the full supremum `M_k` and not
   a new record. `M_5(c)=2.006794…` is below Polymath8b Table 3's
   `M_5 >= 2.00714`; `M_6(c)=2.14285782…` is below
   `M_6 <= (6/5) log 6 = 2.150111…`. The report says this correctly. No
   threshold `M_k>4` is reached.
4. The thresholds are strict and are checked by a positive integer. No exact
   equality edge case is present.

---

## 6. Reproduce

```powershell
python tmp/round17/verifier/verify_rational_certificates_independent.py
python tmp/round17/tool/verify_rational_certificate.py tmp/round17/tool/rational_certificates.json
```

Evidence:

* `verify_rational_certificates_independent.py` — independent,
  no tool imports; rebuilds A,B from raw definitions, checks lcms and all
  integer entries, recomputes S_I, S_J, M, margins, cleared inequalities.
* `rational_independent_output.txt` — its run output, all checks passed.
* `tool_verify_rational_run.txt` — run of the tool's own standalone verifier,
  exit 0.

---

## Bottom line

**ACCEPT.** The record's integer Gram matrices are exactly the previously
accepted `A=I` and `B=J_1` scaled by the true minimal common denominators; the
integer vector reproduces the stated `c=n/Q` quadratic forms exactly; and
`M_6(c)>15/7`, `M_5(c)>2` both follow from positive cleared integer
inequalities. No normalization, symmetry, denominator, or transcription error
was found. Only the extra recommendation that the tool verifier also check
that the JSON matrices equal `D_I*A` and `D_J*B` (done independently here).
