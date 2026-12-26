# Round 18 verifier audit — higher-degree rational certificates

**Auditor:** independent verifier. **Date:** 2026-12-25.
**Scope:** the three strict rational certificates
`tmp/round18/tool/rational_certificate_k{4_d8,5_d10,6_d9}.json`, rebuilt
independently from the raw definitions; and the comparison with Polymath8b
Table 3.

## Verdict

**ACCEPT** for all three exact rational certificates.

**Comparison verdict:**
* `k=4`: **CONFIRMED_NEW_EXPLICIT_LOWER_BOUND relative to the printed
  Polymath8b Table 3 value `1.84540`**; the exact bound is
  `1.845406427010282... > 9227/5000 = 1.84540`.
* `k=5`: **CONFIRMED_NEW_EXPLICIT_LOWER_BOUND relative to the printed
  Polymath8b Table 3 value `2.00714`**; the exact bound is
  `2.007144329761217... > 100357/50000 = 2.00714`.
* `k=6`: **NOT a claim against Table 3** — Table 3 has no `k=6` row. The value
  `2.143731718828864...` is a stronger Round-18 certificate than the Round-17
  internal `(6,5)` one (`2.142857819988518...`). The only local printed
  `k=6` lower bound I found is the coarse `M_6>2` (Bessel-function bound,
  Polymath8b p.46), which this exceeds but which is not a Table 3 entry.

**No world-record claim is justified or made by the report.** The Table 3
numbers are printed to five decimal places and the source does not state a
rounding rule; the comparison is only to the printed numerals, not to the
authors' unrounded internal Maple computations. No exhaustive literature
search was done. All values are far below `M_k>4`, so there is no prime-gap
consequence.

---

## 1. Inputs and integrity

Files audited (`tmp/round18/tool/`, SHA256):

```
30A8B616A04313A9649939E15BAB0C20012947252034D730CE9DFD88B82793D3  rational_certificate_k4_d8.json
9AE2C353C6446767848D713F62D2E3D98FD4E9CD874918F6CCE6B03CE3DB3619  rational_certificate_k5_d10.json
04B1815AA46A779E93941A4CD63A6DBD6D8DC6F9EFF86C3B8BF08715A36C3906  rational_certificate_k6_d9.json
1326833C8DC5814B6989C0B7DF8F267BE97E78ADBD00BC5D05329B3E6AD6DC28  report.md
```

Schema of all three: `round17-rational-rayleigh-certificate-v1`.
Cases: `(k,d)=(4,8)` size 53; `(5,10)` size 113; `(6,9)` size 90.
Each has `Q=10^12` (`c=n/Q`).

---

## 2. Independent rebuild of `A` and `B` (no generator imports)

Script: `tmp/round18/verifier/verify_rational_certificates_round18.py`.
It imports no tool code, reads only the JSON and rebuilds from the definitions

```
A_{lam,mu} = int_{Delta_k} m_lam m_mu,
B_{lam,mu} = int_{Delta_{k-1}}
              ( int_0^{1-sum s} m_lam(s,u) du )
              ( int_0^{1-sum s} m_mu(s,u) du ) ds,
```

where `m_lam` is the sum over **distinct** permutations of the zero-padded
partition with coefficient 1 (standard monomial symmetric polynomial), and
`B` is the **single-coordinate** functional `J_1` (last variable). I expanded
every symmetric monomial into its distinct permutation monomials and used
exact `Fraction` Dirichlet/Beta integrals.

Checks, all passed for **all three** cases:

1. `basis` equals the complete partition basis
   `{|lambda|<=d, length(lambda)<=k}` in the stored order. Sizes are the
   correct 53, 113, 90. No missing/duplicated basis elements.
2. `D_I` equals the least common multiple of all denominators of my
   independently rebuilt `A`.
3. `D_J` equals the lcm of all denominators of my rebuilt `B` (`J_1`).
4. `I_integer_matrix[i][j] == D_I * A[i][j]` exactly for **every one** of
   the 53^2, 113^2, 90^2 entries (and all matrices are symmetric).
5. `J_integer_matrix[i][j] == D_J * B[i][j]` exactly for every entry.
   In particular the integer `J` is **`D_J*J_1`**, not `D_J*sum_i J_i`.
6. `S_I=n^T I_int n`, `S_J=n^T J_int n` recomputed from the stored integer
   matrices (my own loop) equal the stored values exactly and `S_I>0`.
7. All four stored quadratic forms equal `S_I/D_I`, `S_J/D_J`,
   `S_I/(D_I Q^2)`, `S_J/(D_J Q^2)`; the `Q^2` cancels in the ratio.
8. Stored `exact_M_k_of_c`, `strict_margin`, `cleared_strict_inequality.value`
   equal my independent recomputation. Numerator/denominator of `M` and of
   each threshold are coprime.

Denominators actually matched, so the "common denominators" are the true
minimal clearing denominators for these rational Gram matrices:

| case | `D_I` | `D_J` |
|---|---:|---:|
| k=4,d=8 | 2111894104320000 | 88699552381440000 |
| k=5,d=10 | 2244098675250432000000 | 87519848334766848000000 |
| k=6,d=9 | 538583682060103680000 | 161575104618031104000000 |

### Exact Rayleigh quotients

Let `M = k D_I S_J/(D_J S_I)`. The rebuilt values are exactly the stored
fractions (all reduced):

```
k=4,d=8:
  M_4(c) = 13640560336473708915770995287286806632174
         / 7391629365121803647351056033783639169271
         = 1.8454064270102822832914137244078875387... > 9227/5000 = 1.84540

k=5,d=10:
  M_5(c) = 1463874727722374721595798225057251843899859089
         / 729332069456373437589719838511379360779999604
         = 2.0071443297612179508919372219278966400... > 100357/50000 = 2.00714

k=6,d=9:
  M_6(c) = 2886447306189604377963552102092406364801095714
         / 1346459205150209308518044349217496089688902925
         = 2.1437317188288641235365684536222905329... > 21437/10000 = 2.1437
```

Positive cleared integer inequalities, recomputed from my `S_I,S_J`:

| case | `W = q*k*D_I*S_J - p*D_J*S_I` |
|---|---:|
| k=4,d=8 | 6019668354296350900260171566052738009773378379678720000 > 0 |
| k=5,d=10 | 42518942662747279435050430855803378013822784488706245640724480000000 > 0 |
| k=6,d=9 | 27602268783924757690865380009115843922602341020808328193699840000000 > 0 |

The stored strict margins equal `M - p/q` and equal `W/(q D_J S_I)` exactly.
For `k=4` and `k=5` the stored `also_exceeds_2_14` flag is false; for `k=6` it
is true and my recomputation confirms both.

### Normalization / symmetry check

* Every `basis` entry is a partition; expanding it over distinct permutations
  makes `m_lambda` symmetric, so every `F_c` is symmetric. No non-symmetric
  element is present.
* For symmetric `F`, `sum_{i=1}^k J_i(F) = k J_1(F)`. The correct Maynard
  `M_k(F)=sum_i J_i(F)/I(F)` is therefore `k * c^T B c / c^T A c` with
  `B=J_1`; that is exactly what the certificates compute (`M = k D_I S_J/
  (D_J S_I)`).
* If one dropped the `k`, the quotients would be `0.4613516067...`,
  `0.4014288659...`, `0.3572886198...` (k=4,5,6), which do not exceed the
  stated thresholds. The factor `k` is present and necessary.
* If `J` had been `sum_i J_i` and the `k` factor retained, values would be
  `k` times too large. I checked `J_int == D_J*J_1` entrywise, so that error
  is absent.

---

## 3. Check of the "exceeds Polymath8b Table 3 printed value" claim

Local primary-source snapshot used (same source as the accepted Round-17
audit): `tmp/round17/prover/sources/polymath8b-1407.4897v4.txt`,
arXiv:1407.4897v4. **Page 60**, Table 3 is captioned:

> "Selected lower bounds on `M_k` obtained from the Krylov subspace method,
> with the `k/(k-1) log k` upper bound displayed for comparison."

The printed rows relevant here are:

```
k    Lower bound on M_k
4    1.84540
5    2.00714
```

There is **no k=6 row**; the selected `k` values are
2,3,4,5,10,20,30,40,50,53,54,60,100. The only `M_6` lower bound in the local
text is `M_6>2` (Bessel-function bound, p.46, not Table 3).

Taking the printed decimal literally:

```
M_4(c) - 1.84540 = 0.0000064270102822832914137244...  > 0
M_5(c) - 2.00714 = 0.0000043297612179508919372219...  > 0
```

so the two statements in the report are correct **relative to the printed
five-decimal values**. The report itself correctly notes that the printed
table is rounded to five decimals and that this does not establish beating a
more precise internal computation by the Polymath8b authors. The table does
not state a rounding rule. I therefore confirm only:

```
k=4, k=5: CONFIRMED_NEW_EXPLICIT_LOWER_BOUND relative to printed Table 3 values.
k=6:      no Table 3 baseline; internal improvement only, no record claim.
```

All three exact values also remain below the general upper bounds:
`M_4 <= (4/3)log4 = 1.848392481...`, `M_5 <= (5/4)log5 = 2.011797390...`,
`M_6 <= (6/5)log6 = 2.150111363...`; and far below the `M_k>4` threshold.
The `k=6` value improves the Round-17 `(6,5)` certificate by
`0.000873898840346...`, as the report states. No "world record" or priority
claim is supported or made. No exhaustive search for later/better values was
performed here.

---

## 4. Practical checks

* The Round-17 standalone `verify_rational_certificate.py` (schema-compatible)
  was run on all three files: all `VERIFIED`, exit 0
  (`tool_verify_round18_rerun.txt`).
* The tool-builder's `verify_round18_output.txt` also reports all three
  `ALL STANDALONE RATIONAL CERTIFICATES VERIFIED`.
* The certificate JSONs contain full integer matrices and integer vectors;
  as before, the standalone checker alone is only internal-consistency
  arithmetic. The crucial `I_int=D_I A`, `J_int=D_J J_1`, exact basis, and
  lcm-denominator checks were supplied by my independent rebuild above.
* The candidate numeric eigenvectors (`candidate_numeric_M_max`) are
  floating-point search metadata, not part of the proof. The exact fractions
  from the rounded integer vectors are what was verified. Decimal candidates
  differ from the exact rounded-vector values by about `1e-26` to `1e-28`,
  consistent with the reported metadata.

## 5. Caveats / non-blocking findings

1. **"Exceeds" is only against printed Table 3 decimals, not against internal
   high-precision Maple results.** Table values have 5 decimals and no
   rounding rule is stated. The report says this, but any downstream sentence
   must keep the qualifier "printed values" to avoid overstating.
2. **No k=6 Table 3 comparison exists.** Do not cite the k=6 certificate as
   beating a printed Table 3 entry. Its only local textual baseline is the
   coarse `M_6>2`.
3. **No world record / no priority claim.** No exhaustive literature search;
   the report itself disclaims this. The values are just explicit rigorous
   lower bounds for particular rational vectors in fixed degree-8/10/9
   symmetric subspaces, not the true suprema `M_k`.
4. **Independent verifier coverage gap (same as R17/R18 addenda).** The
   bundled standalone checker verifies only arithmetic internal to the JSON
   (S values, M, margin, W); it does not verify that the integer matrices are
   `D_I*A`, `D_J*J_1`, nor that the basis order is correct. I closed that gap
   by the full independent reconstruction above.
5. **Precision metadata** (`candidate_numeric_M_max`,
   `rounded_vector_close_to_numeric`) is not a proof; only the integer
   certificate is used. No numeric instability affects the result.

---

## 6. Reproduce

```powershell
python tmp/round18/verifier/verify_rational_certificates_round18.py
python tmp/round17/tool/verify_rational_certificate.py tmp/round18/tool/rational_certificate_k4_d8.json
python tmp/round18/verifier/compare_print_table3.py
```

Evidence in `tmp/round18/verifier/`:
`verify_rational_certificates_round18.py`,
`rational_round18_independent_output.txt`, `tool_verify_round18_rerun.txt`,
`table3_comparison_output.txt`, `check_gcds.py`, `check_tuple*.py` (Round-18
H1 audit), and `audit_h1_conversion.md`.
