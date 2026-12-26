# Round 19 verifier audit — four higher-degree strict rational certificates

**Auditor:** independent verifier (not the tool author). **Date:** 2026-12-25.
**Scope:** the four JSON certificates under `tmp/round19/tool/` and their
Round-18 increments. Wrote only under `tmp/round19/verifier/`.

## Verdict

**ACCEPT** for all four exact rational certificates.

The four exact values really are strict lower bounds for explicit rational
vectors in the claimed symmetric-monomial subspaces, they really are strictly
better than the corresponding Round-18 values, and every integer/denominator
structure is consistent. **High nullity of `J` is real and is not a bug:
exact `QQ` ranks confirm it, and the certificate formula never inverts `J`.
Basis and integer-matrix/order checks all pass.**

All values remain far below `M_k>4` and below the general upper bound
`k/(k-1) log k`; there is no new `H_1`/prime-gap consequence and no world-record
claim. They only continue to exceed the same five-decimal *printed* Table 3
baselines `1.84540` (k=4) and `2.00714` (k=5). Table 3 has no k=6 row.

---

## 1. Files audited

SHA256:

```
C8D0A26C786D0FE4EFDF8D6902778A60827963D96E3998C5CF44ED663613C664  rational_certificate_k4_d9.json
A6A58A09B844BF0455D80662F0D34FDAA2A8EDC28233CFB4ED7265ECC7995D8A  rational_certificate_k4_d10.json
FD1D0B22AC49241BBAEDA2C85209072DA6FA5811238560F6BE84C7D649C690AB  rational_certificate_k5_d11.json
1D7E878A86883FC328C4942A37B12A4FC6C1C5A0388CED3FB3E1A500D391E478  rational_certificate_k6_d10.json
9BB457B33B8419CD6AA921C45F1C2394D30AB150AE37311B179327BB2D25183C  report.md
```

Schema is the Round-19-labelled version of the accepted Round-17 certificate
format (`round19-rational-rayleigh-certificate-v1`); the `cases` structure is
the same verified earlier. Top-level `round19` carries timing/numeric/previous
metadata.

Cases: `(k,d)=(4,9)` N=71, `(4,10)` N=94, `(5,11)` N=150, `(6,10)` N=125.
`Q=10^12`, so `c=n/Q`.

---

## 2. Independent rebuild of `A=I` and `B=J_1`

Script: `tmp/round19/verifier/verify_rational_certificates_round19.py`.
It imports **no** tool/generator code; it reads only the JSON and rebuilds
from the definitions:

```
A_{lam,mu} = int_{Delta_k} m_lam m_mu
B_{lam,mu} = int_{Delta_{k-1}} ( int_0^{1-sum s} m_lam(s,u) du )
                                ( int_0^{1-sum s} m_mu(s,u) du ) ds
```

with `m_lam` = sum over **distinct** permutations of the zero-padded partition
(coefficient 1), exactly the symmetric monomial normalization accepted in the
Round-17/Round18 audits. `B` is the single-coordinate `J_1` (last variable).
All integrals are exact Fractions (Dirichlet/Beta).

### Passed checks (all four cases)

1. `basis` equals the complete partition basis
   `{|lambda|<=d, length(lambda)<=k}` in the stored order; sizes are exactly
   71, 94, 150, 125. No missing, duplicate, or reordered element.
2. `D_I` equals the exact lcm of all denominators of my rebuilt `A`.
3. `D_J` equals the exact lcm of all denominators of my rebuilt `B`.
4. `I_integer_matrix == D_I * A` entrywise for every 71² / 94² / 150² / 125²
   entry, and `J_integer_matrix == D_J * B` entrywise. (Verified with exact
   `Fraction` arithmetic; both matrices symmetric.)
5. Recomputing `S_I=n^T I_int n`, `S_J=n^T J_int n` directly from the stored
   integers equals the stored values and `S_I>0`, `S_J>0`.
6. All stored `n_quadratic_*`, `*_quadratic_form_c`, `exact_M_k_of_c`,
   `strict_margin`, and `cleared_strict_inequality.value` equal my exact
   recomputation. `Q^2` cancels as expected.
7. Numerator and denominator of each `M` and each threshold are coprime.

Values verified:

| case | `D_I` | `D_J` |
|---|---:|---:|
| k=4,d=9 | 162615846032640000 | 22440986752504320000 |
| k=4,d=10 | 3740164458750720000 | 2244098675250432000000 |
| k=5,d=11 | 262559545004300544000000 | 22055001780361245696000000 |
| k=6,d=10 | 350079393339067392000000 | 18904287240309639168000000 |

---

## 3. Exact Rayleigh values and cleared inequalities

Computed from the integer certificates (identical to the stored reduced
fractions):

```text
(4,9):  M = 3451063859472060934486960318041470752731814
            / 1870082229375386210784939714276788069752767
        = 1.84540754693162767234144216039034653524...  > 9227/5000

(4,10): M = 86276609448927106703000499760344535867991073
            / 46752055734385723995428703771959271150538900
        = 1.84540782418411224218320301242927892162...  > 9227/5000

(5,11): M = 316197030740231170286128801745661339245298944371
            / 157535727002582437332026259749191060716749117604
        = 2.00714489821758237971114748864486188451...  > 100357/50000

(6,10): M = 844288660118869251598500249549488074050535263541
            / 393839317506441930025901653244717916141524250411
        = 2.14373888687499930906580246131821008342...  > 21437/10000
```

All four exact differences `M - threshold` and the stored margins match.

Cleared integer inequalities `W = q*k*D_I*S_J - p*D_J*S_I` (my recomputation):

```text
k=4,d=9 : 137703580315142673266552758502247149354852642018584826880000 > 0
k=4,d=10: 328353548494481660266320062961815541673443591217216223232000000 > 0
k=5,d=11: 1418217975116009632794545431498811339919806031430998671878218731520000000 > 0
k=6,d=10: 2573533935212820409658335299304568014587706395803267450070782066688000000 > 0
```

Also `also_exceeds_2_14` is true for k=6 only and false for the others, as
stored, confirmed from `W2=50*k*D_I*S_J-107*D_J*S_I`.

### Normalization: the factor `k`

For symmetric `F`, `sum_i J_i(F)=k J_1(F)`. The correct Maynard
`M_k(F)=sum_i J_i(F)/I(F)` is therefore `k c^T B c/c^T A c` with `B=J_1`, and
the certificates use exactly `M=k D_I S_J/(D_J S_I)`. Here `J_integer_matrix
= D_J*J_1` entrywise (not `sum_i J_i`); if the factor `k` were dropped, the
quotients would be about `0.4613518867`, `0.4613519560`, `0.4014289796`,
`0.3572898145` for the four cases, nowhere near the thresholds. No incorrect
normalization is present.

---

## 4. High nullity of `J` (explicitly checked)

The reported `J_nullity` values are exact integer-rational rank deficiencies.
I computed ranks of the stored integer `J` matrices over **QQ** independently
with `sympy.polys.matrices.DomainMatrix(Matrix(J)).rank()`:

| case | N | rank_QQ(I) | rank_QQ(J) | nullity(J) | claimed |
|---|---:|---:|---:|---:|---:|
| k=4,d=9 | 71 | 71 | 53 | 18 | 18 |
| k=4,d=10 | 94 | 94 | 67 | 27 | 27 |
| k=5,d=11 | 150 | 150 | 121 | 29 | 29 |
| k=6,d=10 | 125 | 125 | 113 | 12 | 12 |

So the nullities are real, not roundoff or a basis bug. They do **not** affect
the certificate: `M` is computed by direct evaluation of the two quadratic
forms `S_I=n^T I_int n` and `S_J=n^T J_int n`, with no inversion of `J` and no
division by a near-zero eigenvalue. Independently recomputed `S_J>0`, so the
chosen integer vector is not in the nullspace. Exact `I` ranks are full, as
required. The mpmath `cond(C+)`/residual metadata are only diagnostics and
were not used in these exact checks.

---

## 5. Declared exact values and Round-18 increments

Using the accepted Round-18 JSON fractions (no trust in metadata) I recomputed
each difference exactly and compared it with `round19.improvement_over_round18`
(the stored fraction is reduced) and `improved_over_round18=True`:

| new - old | exact difference (decimal) |
|---|---:|
| `M_4(d9) - M_4(d8)` | `1.1199213453890500284e-6` |
| `M_4(d10) - M_4(d8)` | `1.3971738299588917893e-6` |
| `M_4(d10) - M_4(d9)` | `2.7725248456984176085e-7` |
| `M_5(d11) - M_5(d10)` | `5.6845636442881921027e-7` |
| `M_6(d10) - M_6(d9)` | `7.168046135185529234e-6` |

All are strictly positive; the metadata improvement fractions equal these
differences exactly. The previous values stored in `round19.previous_round18`
equal the actual Round-18 certificate fractions. The claimed ordering/deltas
in the report are correct. The new values remain below the general upper
bounds (`1.848392481...`, `2.011797390...`, `2.150111363...`, gaps
`0.0029846573...`, `0.0046524923...`, `0.0063724762...`).

The Round-19 thresholds are the same as the corresponding Round-18
thresholds (`9227/5000`, `100357/50000`, `21437/10000`), as the report says;
these certificates improve the value at fixed threshold.

---

## 6. Comparison with printed literature values (scope)

The previously audited Polymath8b primary source (arXiv:1407.4897v4, p.60,
Table 3, "Selected lower bounds …") prints for k=4 and k=5:

```
M_4 >= 1.84540   (printed 5 decimals)
M_5 >= 2.00714   (printed 5 decimals)
```

The new exact values remain strictly above these printed five-decimal values:
`M_4(d9)-1.84540 ≈ 7.5469e-6`, `M_4(d10)-1.84540 ≈ 7.8242e-6`, and
`M_5(d11)-2.00714 ≈ 4.8982e-6`. Table 3 has no k=6 row; the
only local k=6 printed bound is the much coarser `M_6>2` (Bessel bound, p.46).
As in Round 18, "exceeds" is only relative to the printed, rounded numerals,
not to the authors' unrounded internal computations. **No new benchmark,
priority, or world-record claim is justified.** No exhaustive literature
search was performed.

All four values are far below the `M_k>4` threshold (and `M_k>8`); hence they
imply no new `H_1`/prime-gap bound. They are strict lower bounds on explicit
finite-degree rational vectors, not the true suprema `M_k`. The general upper
bounds are verified above.

---

## 7. Other checks / caveats

* I ran the accepted standalone `tmp/round17/tool/verify_rational_certificate.py`
  on all four JSONs: all report `ALL STANDALONE RATIONAL CERTIFICATES
  VERIFIED`, exit 0 (`tool_verify_round19_rerun.txt`).
* The tool-builder's own `verify_round19_output.txt` also shows four
  `VERIFY_EXIT_CODE=0`.
* As in earlier rounds, the standalone checker validates only arithmetic
  internal to the JSON (S-values, M, margin, W); it does not itself check
  `I_int=D_I*A`, `J_int=D_J*J_1`, minimal denominators, basis order, or lcm.
  My rebuild above closes those gaps. Without it a self-consistent but wrong
  Gram matrix could pass the standalone checker.
* Numeric candidate/residual/convergence-ratio statements are not proofs; only
  the integer/Fraction certificate matters. I did not use the reported
  timings/`cond(C+)` as evidence.
* The Round-19 value is computed from a rounded candidate vector `n/Q`; the
  exact fraction may be slightly below the numeric candidate (as metadata
  says), but the exact strict inequality above is what is proved.

## 8. Reproduce

```powershell
python tmp/round19/verifier/verify_rational_certificates_round19.py
python tmp/round19/verifier/verify_round19_improvements.py
python tmp/round19/verifier/exact_rank_QQ.py
python tmp/round19/verifier/exact_rank_I_QQ.py
```

Evidence: `rational_round19_independent_output.txt`,
`round19_improvements_output.txt`, `exact_rank_QQ_output.txt`,
`exact_rank_I_QQ_output.txt`, `tool_verify_round19_rerun.txt`.
