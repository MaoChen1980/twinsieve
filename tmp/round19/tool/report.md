# Round 19: targeted higher-degree search with exact certificates

## Bottom line

All four requested targets completed inside the 300-second per-case
subprocess timeout and produced full strict rational certificates:

| k | d | N | exact M_k(c) | Round 18 -> Round 19 improvement | internal run s | cond(C+) |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 9 | 71 | 1.8454075469316276723414421603903465... | +1.1199213453890500e-6 | 19.196 | 158.560 |
| 4 | 10 | 94 | 1.8454078241841122421832030124292789... | +1.3971738299588918e-6 (vs Round 18 d=8) | 41.200 | 181.515 |
| 5 | 11 | 150 | 2.0071448982175823797111474886448619... | +5.6845636442881921e-7 | 189.102 | 354.916 |
| 6 | 10 | 125 | 2.1437388868749993090658024613182101... | +7.1680461351855292e-6 | 200.068 | 591.776 |

Every target has a **new strict value compared with Round 18**.  No candidate
timed out and there is no "no new value" case.  The `k=5,d=11` run finished in
189.1 s with `N=150`; the largest runtime was `k=6,d=10` at 200.1 s, all below
the configured 300-second per-case abort limit.

The new bounds still exceed only the same quoted printed baselines:

```
k=4: 1.84540       (Polymath8b Table 3 printed value)
k=5: 2.00714       (Polymath8b Table 3 printed value)
k=6: no printed k=6 row in the audited Table 3; Round 18 internal threshold 2.1437
```

No new printed five-digit benchmark is claimed, no world record is claimed,
and no public docs were modified.  These are finite-degree strict lower
bounds, not evaluations of the true supremum `M_k`.

## Reproduction

Run from `E:\claude\twinsieve`:

```powershell
# One case can be regenerated directly.  This is also the first command used
# for k=4,d=9.
python tmp/round19/tool/case_certificate_round19.py --k 4 --d 9 `
  --threshold 9227/5000 --digits 12 --dps 100 `
  --json tmp/round19/tool/rational_certificate_k4_d9.json `
  --txt tmp/round19/tool/rational_certificate_k4_d9.txt

# Finite driver: one subprocess per target, 300 s timeout each.
python tmp/round19/tool/run_round19.py --skip-existing `
  --timeout-seconds 300 --digits 12 --dps 100 `
  --manifest tmp/round19/tool/round19_manifest.json
```

The final driver used `--skip-existing` because `k=4,d=9` had already been
generated with the case command immediately before it.  Omitting that flag
runs all four cases from a clean state.  The driver order is
`5:11`, `4:9`, `4:10`, `6:10`.

The certificate format is the accepted Round 17 format.  For each case:

* the mpmath top vector was computed at `dps=100`;
* it was rounded with `Q=10^12` to `c=n/Q`;
* exact integer certificates were produced by the Round 17 builder;
* the existing independent integer verifier
  `tmp/round17/tool/verify_rational_certificate.py` was run on each JSON.

All four certificates passed independent verification.

## Exact new values and thresholds

Every fraction below is reduced and is the exact Rayleigh quotient for the
integer vector stored in that certificate JSON.  The same thresholds as the
corresponding Round 18 certificates are retained.  Each certificate proves
`M_new > threshold`; separately, the Round 19 metadata gives the exact
rational difference `M_new - M_Round18 > 0`.

### `(k,d)=(4,9)`, `N=71`

```
M_4(c) = 3451063859472060934486960318041470752731814
         / 1870082229375386210784939714276788069752767
       = 1.8454075469316276723414421603903465352400278717850...
       > 9227/5000 = 1.84540.
```

Relative to Round 18 `(4,8)`:
`+1.1199213453890500284e-6`.

### `(k,d)=(4,10)`, `N=94`

```
M_4(c) = 86276609448927106703000499760344535867991073
         / 46752055734385723995428703771959271150538900
       = 1.8454078241841122421832030124292789216178904343098...
       > 9227/5000 = 1.84540.
```

Relative to Round 18 `(4,8)`: `+1.3971738299588917893e-6`.
The increment from the new `d=9` value is `+2.7725248456984e-7`.

### `(k,d)=(5,11)` — highest new degree, `N=150`

```
M_5(c) = 316197030740231170286128801745661339245298944371
         / 157535727002582437332026259749191060716749117604
       = 2.0071448982175823797111474886448618845077192142873...
       > 100357/50000 = 2.00714.
```

Relative to Round 18 `(5,10)`: `+5.6845636442881921027e-7`.
This is the largest new basis (`N=150`) and took 189.102 s internally.

### `(k,d)=(6,10)`, `N=125`

```
M_6(c) = 844288660118869251598500249549488074050535263541
         / 393839317506441930025901653244717916141524250411
       = 2.1437388868749993090658024613182100834171612499831...
       > 21437/10000 = 2.1437.
```

Relative to Round 18 `(6,9)`: `+7.168046135185529234e-6`.
This is the largest numerical value among the Round 19 certificates, but it
belongs to a different `k` than the `k=5` target and is not a world-record
claim.

Each certificate JSON also stores the exact rational difference from the
Round 18 certificate, the full integer vector `n`, both integer Gram matrices,
clearing denominators, exact quadratic forms, and the positive cleared
integer for the strict threshold inequality.

## Timings, size, nullity, and conditioning

The per-case internal times are from `case_certificate_round19.py`; the
driver's wall-clock times include process startup and are slightly larger.
The `cond(C+)` values are on the positive generalized spectrum after the
exact PSD-LDL nullity of `J` is removed.

| k | d | N | internal s | driver wall s | nullity(J) | relres | cond(C+) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 9 | 71 | 19.196 | — (pre-generated) | 18 | 3.59e-99 | 158.560 |
| 4 | 10 | 94 | 41.200 | 41.405 | 27 | 2.05e-99 | 181.515 |
| 5 | 11 | 150 | 189.102 | 189.347 | 29 | 1.22e-98 | 354.916 |
| 6 | 10 | 125 | 200.068 | 200.256 | 12 | 5.62e-98 | 591.776 |

No case reached the 300 s timeout or had a memory failure.  The largest
basis was `N=150` (`k=5,d=11`), within the planned finite search.  No basis
larger than the four listed targets was attempted.

The exact `J` matrices have nontrivial nullities at these degrees (up to 29
zero modes at `k=5,d=11`); these are genuine exact zero generalized
eigenvalues and are excluded from `cond(C+)`.  The positive-spectrum
`cond(C+)` remains at most 592, while the exact rational whitening avoids
working directly with the much larger raw `I`/`J` condition numbers.

## Convergence and comparison with Round 18

The last Round 18 increments and the new Round 19 increments are:

| k | previous increment | new increment | new/previous ratio |
|---:|---:|---:|---:|
| 4 | `d8-d7 = 4.45319e-6` | `d9-d8 = 1.11992e-6` | 0.2515 |
| 4 | `d9-d8 = 1.11992e-6` | `d10-d9 = 2.77252e-7` | 0.2476 |
| 5 | `d10-d9 = 1.87545e-6` | `d11-d10 = 5.68456e-7` | 0.3031 |
| 6 | `d9-d8 = 2.17179e-5` | `d10-d9 = 7.16805e-6` | 0.3301 |

The increments remain positive and their ratios stay close to the Round 18
geometric-like pattern (about 0.25 for `k=4`, 0.30 for `k=5`, 0.33 for
`k=6`).  This is continued numerical convergence evidence, not a proof of a
limit.

The general upper bound `M_k <= k/(k-1) log k` leaves the new gaps:

```
k=4,d=10: upper 1.848392481493187... - M = 0.002984657309075...
k=5,d=11: upper 2.011797390542625... - M = 0.004652492325043...
k=6,d=10: upper 2.150111363073666... - M = 0.006372476198667...
```

Thus the new values are still strictly below the general upper bounds, far
below `M_k>4`, and **only continue to exceed the same quoted five-digit
printed baseline for k=4/k=5**.  No new external baseline or world record is
claimed.  The `k=6` value improves the internal Round 18 bound only; the
audited local Polymath8b table has no `k=6` row.

## Verification and reliability

* `run_round19.py` enforces a per-case subprocess timeout (default 300 s),
  records completion/timeout/failure and wall time, and runs the independent
  integer verifier on every completed certificate.
* `round19_manifest.json` records, for each target, the status, N, internal
  and wall times, `cond(C+)`, nullity, residual, exact M fraction, the
  Round 18 predecessor, and the exact rational improvement.
* `verify_round19_output.txt` contains the independent verifier output.  All
  four cases show `VERIFY_EXIT_CODE=0` and
  `ALL STANDALONE RATIONAL CERTIFICATES VERIFIED`.
* The strict inequalities and improvements are exact integer/Fraction facts.
  The mpmath top vectors at `dps=100` are only candidate generators; their
  residuals are `1e-98` to `6e-98`.
* No rigorous finite-dimensional upper bound is supplied and no true
  supremum is proved.  The convergence ratios are numerical evidence only.

## Files

* `report.md` — this report.
* `case_certificate_round19.py` — per-case certificate wrapper and timing
  metadata; `run_round19.py` — finite timeout driver.
* `round19_manifest.json` — timing/condition/improvement manifest;
  `round19_driver_run.txt` — driver log.
* `verify_round19_output.txt` — independent verifier log.
* `rational_certificate_k4_d9.json`, `.txt`, `_run.txt`;
  `rational_certificate_k4_d10.json`, `.txt`, `_run.txt`;
  `rational_certificate_k5_d11.json`, `.txt`, `_run.txt`;
  `rational_certificate_k6_d10.json`, `.txt`, `_run.txt` — complete exact
  certificates and generation logs.
