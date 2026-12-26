# Round 18: higher-degree search and strict rational certificates

## Result

**Target A is achieved relative to the published values quoted in the
audited local source.**  All bounds below are strict, exact-arithmetic
statements about explicit rational vectors:

```
M_4(F) > 1.84540        via (k,d)=(4,8)
M_5(F) > 2.00714        via (k,d)=(5,10)
M_6(F) > 2.1437         via (k,d)=(6,9)
```

The strongest new Round 18 objects are the rational certificates at
`(k,d)=(4,8)`, `(5,10)`, and `(6,9)`.  The `k=5,d=9` numerical value already
exceeds `2.00714`; `d=10` gives a slightly stronger strict bound.  The `k=6`
bound is an improvement over the Round 17 internal certificate at `(6,5)`;
no sufficiently precise external `k=6` baseline was found in the audited
local sources, so no priority or world-record claim is made.

This is **not** a claim of a new world record and not a proof of the true
supremum `M_k`.  The general upper bound
`M_k <= (k/(k-1)) log k` still leaves the gaps reported below, all values are
far below the threshold `M_k>4`, and I did not perform an exhaustive
literature search.

All writing for this round is under `tmp/round18/tool/`; public docs were not
changed.  The accepted Round 17 implementation is imported read-only.

## Reproduction

From `E:\claude\twinsieve`:

```powershell
# Numerical screening table at 100 decimal digits.
python tmp/round18/tool/search_round18.py --dps 100 `
  --json tmp/round18/tool/search_results_dps100.json

# Full I/J condition estimates for the three headline cases.
python tmp/round18/tool/search_round18.py `
  --cases 4:8 5:10 6:9 --dps 80 --conds `
  --json tmp/round18/tool/diagnostics_round18_dps80.json

# Increments and gaps to the general upper bound.
python tmp/round18/tool/analyze_round18.py

# Strict rational certificates and the timing/condition/verdict manifest.
python tmp/round18/tool/certify_round18.py --digits 12 --dps 160 `
  --search-json tmp/round18/tool/search_results_dps100.json `
  --diagnostics-json tmp/round18/tool/diagnostics_round18_dps80.json `
  --manifest tmp/round18/tool/certificate_manifest_round18.json

# Independent exact checks; these import no Gram-matrix code.
python tmp/round17/tool/verify_rational_certificate.py `
  tmp/round18/tool/rational_certificate_k4_d8.json
python tmp/round17/tool/verify_rational_certificate.py `
  tmp/round18/tool/rational_certificate_k5_d10.json
python tmp/round17/tool/verify_rational_certificate.py `
  tmp/round18/tool/rational_certificate_k6_d9.json
```

The recorded runs used Python 3.13.13 and mpmath 1.3.0.  The `certify` step
exited with code 0 and printed
`ALL ROUND 18 CERTIFICATE WRAPPERS PASSED`; each standalone verification
exited with code 0 and printed
`ALL STANDALONE RATIONAL CERTIFICATES VERIFIED`.

## Numerical screening

`M_k(d)` below is the largest value on the symmetric monomial basis
`|lambda|<=d`, `length(lambda)<=k`; it is a finite-dimensional lower-bound
candidate, not a rigorously certified value by itself.  `N` is the basis
size.  `relres` is the relative L2 generalized-eigenvector residual; `C+` is
the whitened matrix restricted to its positive spectrum after the exact
zero eigenvalues of `J` are removed by the Round 17 PSD LDL certificate.
Timings are wall-clock seconds from `search_round18.py` at 100 digits.

| k | d | N | nullity(J) | candidate M_k(d) | relres | cond(C+) | grams s | solve s | total s |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 6 | 27 | 4 | 1.84538352249874029 | 1.86e-100 | 109.094 | 0.04 | 1.63 | 1.67 |
| 4 | 7 | 38 | 7 | 1.84540197382403673 | 6.63e-100 | 122.975 | 0.09 | 3.05 | 3.14 |
| 4 | 8 | 53 | 12 | 1.84540642701028228 | 1.03e-99 | 138.955 | 0.28 | 9.61 | 9.89 |
| 5 | 6 | 29 | 2 | 2.00704087355048367 | 9.21e-100 | 216.592 | 0.27 | 2.36 | 2.63 |
| 5 | 7 | 42 | 4 | 2.00711497300619033 | 1.99e-99 | 242.422 | 0.79 | 5.46 | 6.25 |
| 5 | 8 | 60 | 7 | 2.00713609715366584 | 4.66e-99 | 265.026 | 1.50 | 14.68 | 16.18 |
| 5 | 9 | 83 | 12 | 2.00714245431517792 | 1.07e-98 | 288.046 | 4.20 | 54.13 | 58.33 |
| 5 | 10 | 113 | 19 | 2.00714432976121795 | 1.70e-98 | 317.200 | 10.86 | 79.73 | 90.59 |
| 6 | 6 | 30 | 1 | 2.14344519984207039 | 2.28e-99 | 401.263 | 0.88 | 1.84 | 2.72 |
| 6 | 7 | 44 | 2 | 2.14364609638160724 | 5.91e-99 | 469.747 | 2.27 | 4.67 | 6.93 |
| 6 | 8 | 64 | 4 | 2.14371000097513987 | 1.95e-98 | 518.538 | 7.67 | 15.04 | 22.71 |
| 6 | 9 | 90 | 7 | 2.14373171882886412 | 3.16e-98 | 557.427 | 22.09 | 38.46 | 60.54 |

The positive-spectrum condition numbers stay between 109 and 558 even though
the exact `J` nullities grow to 19 (`k=5,d=10`).  The first numerical values
above the audited quoted baselines occur at `(4,7)` and `(5,9)`; the highest
tested degrees `(4,8)`, `(5,10)`, `(6,9)` are the ones certified below.
These basis sizes are much smaller than the rough 462/792 guess: the
symmetric-monomial basis has only partitions, with `N=113` at `(5,10)`.

## Convergence with degree

The `d=5` rows come from the accepted Round 17 table; the higher rows come
from the Round 18 screen.  `increment` is the numerical increase over the
previous degree.  `upper-M` uses the general upper bound
`k/(k-1) log k`, not a finite-dimensional upper bound.

| k | d | candidate M_k(d) | increment | increment ratio | upper-M |
|---:|---:|---:|---:|---:|---:|
| 4 | 5 | 1.8453099438831741 | — | — | 0.0030825376 |
| 4 | 6 | 1.8453835224987403 | 7.35786e-5 | — | 0.0030089590 |
| 4 | 7 | 1.8454019738240367 | 1.84513e-5 | 0.25077 | 0.0029905077 |
| 4 | 8 | 1.8454064270102823 | 4.45319e-6 | 0.24135 | 0.0029860545 |
| 5 | 5 | 2.0067942914019704 | — | — | 0.0050030991 |
| 5 | 6 | 2.0070408735504837 | 2.46582e-4 | — | 0.0047565170 |
| 5 | 7 | 2.0071149730061903 | 7.40995e-5 | 0.30051 | 0.0046824175 |
| 5 | 8 | 2.0071360971536658 | 2.11241e-5 | 0.28508 | 0.0046612934 |
| 5 | 9 | 2.0071424543151779 | 6.35716e-6 | 0.30094 | 0.0046549362 |
| 5 | 10 | 2.0071443297612180 | 1.87545e-6 | 0.29501 | 0.0046530608 |
| 6 | 5 | 2.1428578199885180 | — | — | 0.0072535431 |
| 6 | 6 | 2.1434451998420704 | 5.87380e-4 | — | 0.0066661632 |
| 6 | 7 | 2.1436460963816072 | 2.00897e-4 | 0.34202 | 0.0064652667 |
| 6 | 8 | 2.1437100009751399 | 6.39046e-5 | 0.31810 | 0.0064013621 |
| 6 | 9 | 2.1437317188288641 | 2.17179e-5 | 0.33985 | 0.0063796442 |

Every observed increment is positive, and the ratios settle near 0.24 for
`k=4`, 0.29--0.30 for `k=5`, and 0.32--0.34 for `k=6`.  This is a geometric
convergence pattern in the numerical evidence; it is not a proof of
convergence or of a limit.  The remaining gaps to the general upper bound
are about `0.00299`, `0.00465`, and `0.00638` respectively.

## Strict rational certificates

Generation is exactly the accepted Round 17 pipeline: exact Fraction Gram
matrices `I=A`, `J=B`, exact `LDL^T`/PSD certificates, high-precision
`mpmath.eigsy`, then

```
Q = 10^12
n_i = floor(Q*x_i + 1/2)
c = n/Q
```

using the top vector at 160 decimal digits.  The certificate then uses only
exact integers: `D_I`, `D_J` clear all Gram denominators, `S_I=n^T I_int n`,
`S_J=n^T J_int n`, and for a threshold `T=p/q`

```
M_k(c) = k*D_I*S_J/(D_J*S_I)
M_k(c) > p/q  <=>  q*k*D_I*S_J - p*D_J*S_I > 0.
```

The JSON/TXT files contain the full integer vector `n`, both integer Gram
matrices, both clearing denominators, exact quadratic forms, and the
cleared positive integer.  Only the rounding step uses the numerical
eigenvector; it is a candidate generator, not part of the proof.

### Case `(k,d)=(4,8)`

```
M_4(c) = 13640560336473708915770995287286806632174
         / 7391629365121803647351056033783639169271
       = 1.8454064270102822832914137244078875...
```

```
M_4(c) > 9227/5000 = 1.84540
M_4(c) - 9227/5000
 = 237530389662324746782412712394546006483
   / 36958146825609018236755280168918195846355000 > 0.
```

### Case `(k,d)=(5,10)`

```
M_5(c) = 1463874727722374721595798225057251843899859089
         / 729332069456373437589719838511379360779999604
       = 2.0071443297612179508919372219278966...
```

```
M_5(c) > 100357/50000 = 2.00714
M_5(c) - 100357/50000
 = 39472921366750899599354844023421298633547843
   / 9116650868204667969871497981392242009749995050000 > 0.
```

### Case `(k,d)=(6,9)`

```
M_6(c) = 2886447306189604377963552102092406364801095714
         / 1346459205150209308518044349217496089688902925
       = 2.1437317188288641235365684536222905...
```

```
M_6(c) > 21437/10000 = 2.1437
M_6(c) - 21437/10000
 = 17083243640273317368172269943998933997805471
   / 538583682060083723407217739686998435875561170000 > 0.
```

### Certificate timing, conditioning, and verdict

Certificate runtimes below are wall-clock times of the generator wrapper,
including exact Gram construction, the 160-digit candidate solve, and the
exact rational certificate.  `cond(C+)` is from the 100-digit screening
run.  `cond(I)` and `cond(J+)` are from the 80-digit full-conditioning
diagnostic; they are diagnostics, not error bounds.

| k | d | certificate runtime s | cond(C+) | cond(I) | cond(J+) | verdict |
|---:|---:|---:|---:|---:|---:|---|
| 4 | 8 | 7.72 | 138.955 | 3.15808e18 | 1.21431e16 | exceeded quoted 1.84540 exactly |
| 5 | 10 | 86.29 | 317.200 | 6.44703e24 | 1.61690e22 | exceeded quoted 2.00714 exactly |
| 6 | 9 | 61.93 | 557.427 | 1.26922e23 | 1.22001e22 | improved Round 17 internal bound |

The exact `I` and `J` matrices are extremely ill-conditioned at these
degrees (up to `cond(I) ~ 6.45e24`), while the exact rational whitening gives
`cond(C+) <= 558`.  This is the reason the certificate pipeline retains the
Round 17 exact LDL/congruence stage.

All three certificate-generator runs exited 0; the independent verifier
recomputed the integer quadratic forms from the stored integer matrices and
reported:

```text
ALL STANDALONE RATIONAL CERTIFICATES VERIFIED
```

for each of the three files (three exit codes 0).  The complete log is
`verify_round18_output.txt`.

## Comparison with the audited literature values and scope

* Polymath8b Table 3 (page 60 of the local audited text) prints
  `M_4 >= 1.84540` and `M_5 >= 2.00714`.  The exact certificates above are
  strictly larger than those **printed values** by
  `6.4270e-6` and `4.3298e-6`, respectively.  The printed table is rounded
  to five decimals, so this does not establish beating a more precise
  internal computation by the paper's authors; priority is limited to the
  quoted baseline.
* The same selected Table 3 has no `k=6` row.  The local text only quotes the
  coarse `M_6>2`.  The exact `(6,9)` value
  `2.143731718828864...` is above the Round 17 `(6,5)` exact certificate
  `2.142857819988518...` by `8.73899e-4`; this is an improved internal
  certificate, not a claim about a published `k=6` record.
* The general upper bound gives `M_4 <= 1.848392481...`,
  `M_5 <= 2.0117973905...`, and `M_6 <= 2.1501113630...`.  The remaining
  gaps are `0.00298605`, `0.00465306`, and `0.00637964`, respectively.
* No bound here reaches `M_k>4` (or `M_k>8`), so there is no new prime-gap
  consequence.  No new world record is claimed.

## Reliability assessment

Exact (integer/Fraction) facts:

* For each of the three quoted vectors, the displayed exact fractions satisfy
  the displayed strict inequalities; the independent verifier checks this
  using only the certificate JSON.
* The `J` nullities in the table are exact PSD-LDL zero counts; `C+` excludes
  those zero modes.  The large condition numbers of `I`/`J` are therefore a
  warning about naive floating arithmetic, not about these exact checks.

Numerical evidence only:

* The screening `M_k(d)` values and their convergence ratios come from
  mpmath eigensolves at 100 digits.  Residuals are around `1e-98` to
  `1e-100` at that precision.
* The exact rounded-vector values differ from their 160-digit candidates by
  `9.48e-27` for `(4,8)`, `9.41e-29` for `(5,10)`, and `4.25e-28` for
  `(6,9)`; the exact values are slightly below the candidates.
* Convergence of the finite-dimensional maxima is not proved, no rigorous
  finite-dimensional upper bound is supplied, and the search stopped at
  basis sizes `N=53,113,90` (bases `(4,8),(5,10),(6,9)`).  Larger degrees
  were not attempted; this is a budgeted search, not a claim of the absolute
  highest affordable degree.

## Files

* `report.md` — this report.
* `search_round18.py`, `search_results_dps100.json`, `search_round18_run.txt`
  — screening implementation, data, and log.
* `diagnostics_round18_dps80.json`, `diagnostics_round18_run.txt` — full
  `I`/`J` conditioning estimates.
* `analyze_round18.py`, `convergence_round18.json`,
  `convergence_round18_run.txt` — convergence increments and upper gaps.
* `certify_round18.py`, `certificate_manifest_round18.json`,
  `certify_round18_run.txt` — certificate wrapper, timing/condition/verdict
  manifest, and its log.
* `rational_certificate_k4_d8.json`, `rational_certificate_k4_d8.txt`,
  `rational_certificate_k5_d10.json`, `rational_certificate_k5_d10.txt`,
  `rational_certificate_k6_d9.json`, `rational_certificate_k6_d9.txt`
  — complete exact certificates.
* `rational_certificate_k4_d8_run.txt`,
  `rational_certificate_k5_d10_run.txt`,
  `rational_certificate_k6_d9_run.txt` — per-certificate generator logs.
* `verify_round18_output.txt` — complete independent-verifier log.
