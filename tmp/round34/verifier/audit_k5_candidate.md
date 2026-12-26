# Round 34 verifier audit — k=5 one-shell J/M2 exact candidate

**Auditor:** independent verifier. **Date:** 2026-12-26.
**Audited files (SHA256):**

```
4665FE8D46263460C787DFDBF62C680A701C51E9FE82089FB70BD6AC3A416A04  tmp/round34/tool/one_shell_j.py
F7DC589A3BC881F251D96CBFB2B1A7A7B7059238E7C539885DD72FA6290F5FE7  tmp/round34/tool/selftest_one_shell_j.py
3E5449453735354B5157EE175D5F50AB4E3B3F4A9AECDB7FA374ED6507AB567D  tmp/round34/tool/report.md
5561068AF1B1A88AE8C1BE697411023622EE4FE96EEFA5D8131F49901AC6DDAA  tmp/round34/tool/computed_k5_j.json
D63B801248ADC023921FF140D1F454877EBC9A962E250E40F059E2DDB64231C5  tmp/round34/tool/round27_k4_reference.json
61068176196170DEA91F39D03AF27C0FEEDF95EDBE5E92D24EB4FF25F0090CE0  tmp/round34/tool/qmc_sanity_k5.py
```

Wrote only `tmp/round34/verifier/`. I backed up the original
`selftest_results.json` before rerunning and restored it; timing changed only.

## Verdict and exact status

**ACCEPT for the implementation as an exact candidate; ACCEPT for the k=2,3,4
regression checks.** The k=5 formula/branch audit found no error, the
exact-arithmetic matrix is reproducible, and independent QMC corroborates
the stated entries.

**Do not call k=5 "independently exact-verified" yet.** There is no
independent exact oracle for k=5 in this round: the Round-27 reference file
does not exist, and my direct 4D symbolic attempt for a raw r=0 check did
not finish in 10 minutes and was stopped. The accurate status is:

> k=2,3 exact Round27-verified; k=4 exact stored-Round27-reference-verified;
> k=5 an exact-arithmetic candidate derived from the accepted active-pattern
> formula, supported by high-accuracy QMC, with an independent exact
> reference pending.

The report uses "pending" and explicitly says the exact Round27 comparison
is not claimed. That wording is appropriate. `selftest_one_shell_j.py` exits
0 even though the k=5 exact oracle is pending: exit 0 is **not** a k5 exact
verification pass.

---

## 1. k=5 active-pattern formula audit

Parameters: `delta=7/250`, `a1=521/2000`, `B1=B2=3/20`,
`B3=B4=B5=17/100`, `M=491/2000`. For fixed four shared coords, define
`r=#{s_i>delta}`, `SA=sum active s_i`, `S=SA+W`, and `H_p(S,U)` as in
the accepted Round-30 J formula. The allowed u set is the union of

```
alpha=0: [0,min(delta,a1-S)]        if SA <= B_r
alpha=1: [delta,min(a1-S,B_{r+1}-SA)]
```

with `B_0=infinity`. The code's r=0..4 branches were checked against this.

### r=0 (four small, W=sum four uniforms in [0,4delta])
For `W <= a1-B1=1105/10000`, `a1-W >= B1`, so `A_p=H_p(W,B1)`.
For `W>a1-B1`, the `a1-W` endpoint is below B1, so
`A_p=H_p(W,a1-W)`. The threshold lies inside segment 3
(`3delta=21/250=0.084`, `4delta=28/250=0.112`), and the code splits there
exactly. The code uses the standard Irwin-Hall density on each segment and
multiplies by `delta^4`; verified.

### r=1 (one active z=s_i-delta, three small W)
* `z in [0,B1-2delta=47/500=0.094]`: allowed u is `[0,B1-SA]`; code
  `H_p(S,B1-SA)` on all W. This is valid: `SA<=B1-delta`, `B1-SA>=delta`,
  and `a1-S >= B1-SA` throughout this W range (difference = `a1-B1-W`,
  minimum at W=3delta is positive).
* `z in [B1-2delta,B1-delta=61/500=0.122]`: the `alpha=1` endpoint is
  `<delta`, so normally u is `[0,delta]`. The code's explicit tail
  correction is needed where `a1-S<delta`: this is
  `z > a1-5delta=241/2000=0.1205` and `W > a1-2delta-z=409/2000-z`.
  At z just above 0.1205, W threshold is just below `3delta=0.084` and lies
  in density segment 2; the code subtracts
  `H_p(S,delta)H_q(S,delta) - H_p(S,a1-S)H_q(S,a1-S)` over
  `W in [w0,3delta]`, using density(3,2) and delta^3. Both the inequality
  derivation and the integration range are correct. (The threshold
  `w0` is in [0.0825,0.084], inside [2delta,3delta].)
* Multiplicity `C(4,1)=4`.

### r=2 (two active, two small; cross-section Z^1/1!=Z)
`SA=2delta+Z`, `S=SA+W`.
* `Z in [0,B3-delta-2delta]=[0,43/500=0.086]`: `SA<=B3-delta`; allowed
  u extent `[0,B3-SA]`; code `H_p(S,B3-SA)` times Z.
* `Z in [0.086, B2-2delta=47/500=0.094]`: `SA<=B2`, `alpha=1` endpoint
  below delta, allowed `[0,delta]`; code `H_p(S,delta)` times Z.
* beyond zero. The tail `a1-S` never falls below delta on these ranges
  (minimum at Z=.094,W=2delta is .0545 > .028), so no correction is needed.
* Multiplicity `C(4,2)=6`; the small-coordinate density has m=2.

### r=3 (three active, one small)
`SA=3delta+Z`, `S=SA+w` with w in [0,delta]; cross-section Z^2/2.
* `Z in [0,B4-delta-3delta]=[0,29/500=0.058]`: allowed `[0,B4-SA]`;
  code `H_p(S,B4-SA)`.
* `Z in [0.058,B3-3delta=43/500=0.086]`: `alpha=0` only, allowed
  `[0,delta]`; code `H_p(S,delta)`.
* beyond zero. `B3=B4` numerically here but the code keeps named b4/b3.
* Multiplicity `C(4,3)=4`.

### r=4 (four active, no small; cross-section Z^3/3!)
`SA=S=4delta+Z`, B4 first cap, B5 second cap separately.
* `Z in [0,B5-delta-4delta]=[0,3/100=0.03]`: `SA<=B5-delta`, allowed
  `[0,B5-SA]`; code uses `b5-SA`.
* `Z in [0.03,B4-4delta=29/500=0.058]`: `alpha=0` only, allowed
  `[0,delta]`; code uses H(...delta).
* beyond zero. `B4=B5` for final parameters, and the code has separate
  `b4` and `b5` variables (no b3 alias).
* Multiplicity 1.

### Densities, measures, multiplicities
The code's Irwin-Hall density on segment i,

```
f_m(W) = 1/((m-1)! delta^m) sum_{j=0}^i (-1)^j C(m,j)(W-j delta)^(m-1),
```

is the standard unit-box B-spline on `[i delta,(i+1)delta]`; it integrates to
one and is multiplied by `delta^m`. The cross-section measures
`Z^(r-1)/(r-1)!` are used correctly: r=2 -> Z, r=3 -> Z²/2, r=4 -> Z³/6
(r=0,1 have no such factor). The sum `r0 + 4 r1 + 6 r2 + 4 r3 + r4`
implements `C(4,r)`. The total bound `a1-S` is otherwise inactive: the
largest allowed totals for r≥2 are below `a1` with positive margin; only
the two explicitly handled r=0/r=1 tails reach it. No missing branch,
endpoint, sign, or multiplicity was found.

---

## 2. Independent numerical check (not a proof)

I re-ran the supplied Sobol sanity check (2^23 points, seed 777): it printed
exactly the table in the report, all six independent entries agreeing with
the candidate within 2.21e-11 for J11 (max over entries 2.221e-11).

I also wrote my own independent QMC (`own_qmc_k5.py`): 2^23 scrambled Halton
points in `[0,M]^4`, evaluating the allowed-u intervals directly from the
caps (not the code's aggregated pieces), with a different seed. All six
entries agree with the candidate:

| entry | my Halton abs diff from candidate |
|---|---:|
| (0,0) | 6.747e-11 |
| (0,1) | 1.219e-11 |
| (0,2) | 2.295e-12 |
| (1,1) | 2.232e-12 |
| (1,2) | 4.232e-13 |
| (2,2) | 8.052e-14 |

The Halton error is larger than Sobol's but still at the expected
quasi-Monte Carlo scale. It is **numerical sanity only, not an exact
oracle**, and a small coding error at the 1e-4 relative level could not be
excluded by QMC alone; the structural formula audit above is the main
evidence.

I attempted an exact raw-coordinate 4D SymPy integral of the r=0 J11
contribution (`try_r0_direct.py`). It did not finish in 10 minutes and was
stopped; the Round27 k=5 j_gram remains unavailable (the would-be
`round27_k5_reference.json` does not exist). I did not obtain an independent
exact k=5 oracle. The acceptable phrasing is therefore "exact candidate",
not "verified exact".

---

## 3. k=2,3,4 regression, M2, scope

* Selftest rerun exited 0:
  * k=2,3: all 9 J entries directly equal live Round27 j_gram; M2 equal.
  * k=4: all 9 J entries equal the stored Round27 reference whose SHA256 is
    identical to the reference accepted in Round33; M2(c1=0,1/3) checked.
  * k=5: matrix reproducible from `j_gram_basis(5)` and equals the stored
    `computed_k5_j.json`; its J11 is
    `1135096063349239/7680000000000000000000` (float
    `1.4779896658193217e-7`).
  * reported lines explicitly say `ROUND 34 k=2,3,4 EXACT TESTS PASSED;
    k=5 REFERENCE PENDING`.
* `m2_gram_basis(5,c1=0,c2=0)` and `c1=1/3` equal `5(1-c1)J` exactly
  (selftest checks both), and `c2!=0` raises `NotImplementedError`.
* `one_shell_j.py` imports only `__future__`, `fractions`, `math`, `typing`,
  `sympy`; no `hybrid_m2`/`polytope_triangulation` import. The selftest
  uses Round27 as oracle for k2,3, not inside the computation.
* `j_gram_basis` raises `NotImplementedError` for k not in {2,3,4,5}; the
  report contains only k=49 complexity counts and explicitly no k=49
  J/M2/B19/eigenvector/H1 result. No overclaim found.
* The selftest's "general degree<=2" bilinear check again compares
  `j_coefficients` against the same `j_gram_basis` sum; it is a consistency
  smoke test, not independent. (The function itself is straightforward and
  correct for the degree<=2 basis.)
* Selftest timing on rerun changed (66.77s vs saved 94.42s); deterministic
  matrix values/counts identical, original result file restored.

---

## 4. Reproduce

```powershell
python tmp/round34/tool/selftest_one_shell_j.py
python tmp/round34/tool/qmc_sanity_k5.py
python tmp/round34/verifier/own_qmc_k5.py
```

Evidence in `tmp/round34/verifier/`:
`selftest_rerun_output.txt`, `qmc_sanity_k5_rerun_output.txt`,
`own_qmc_k5_output.txt`. The failed direct-symbolic attempt is
`try_r0_direct_output.txt` (no result; stopped after 10 minutes).

## Bottom line

**ACCEPT the k=5 piecewise implementation as an exact candidate**, and
**ACCEPT** the exact k=2,3,4 regression results. The r=0/r=1 boundary
corrections, density formula, cross-section measures, multiplicities and
B3/B4/B5 endpoint logic all check out, and independent QMC agrees with the
candidate to ~1e-10 absolute. But with no Round27 k5 result and no other
exact independent oracle obtained, k=5 must not yet be described as
"verified exact"; its exact-reference status remains pending.
