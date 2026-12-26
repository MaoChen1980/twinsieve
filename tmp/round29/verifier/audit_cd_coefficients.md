# Round 29 verifier audit — symmetric C/D coefficient DP

**Auditor:** independent verifier. **Date:** 2026-12-25.
**Audited files (SHA256):**

```
0960227BF8FB96F3F4BF293E3893AF52E160B7011A602A04C4BE23C9520354C9  tmp/round29/tool/cd_coefficients.py
A60E2047471A99A549086644F8DB82412EE5C5CF5AAA048D298A946EE8C69427  tmp/round29/tool/selftest_cd.py
1EBE93E011F887B7179F5A01975CDF6A3730C8C022201F60BB328C80FCC780E6  tmp/round29/tool/report.md
77BE3C412B96D9A36611EC2D721825AFD2B55704BAE3BFA135B98A558B1DA38C  tmp/round29/tool/selftest_results.json
4932B329C920101227390A856A83FBD5F83D853C6BBEE8010B8EAE6118A76EE8  tmp/round29/prover/verify_cd_formula.py
```

Wrote only under `tmp/round29/verifier/`. I ran the selftest after backing
up the original `selftest_results.json`; its timing fields changed, and I
restored the original bytes. The original hash above is again the current
file hash.

## Verdict

**ACCEPT** for the C/D coefficient arrays and the b>0 C transform, in the
declared scope. The symmetric reduction reproduces the direct Definition-1
coefficient formulas; the signs, factorial factors, m-cutoff, D-empty
convention and beta transform are correct. No T_{b,s} assembly, J/M2 backend,
B19 matrix or k=49 result is claimed.

Two **test-coverage gaps in the supplied selftest** (not formula failures)
are recorded below: its 68/40 direct array comparisons all use m=10 with
k<=3 (D only k<=2), so those comparisons do not exercise small-m C arrays or
the D `k>m -> 0` branch. (The b>0 transform cases with k=3,m=8,9 call
`C_{ell}` for ell=0,1,2<k internally, so small-m C is touched indirectly;
no direct small-m array equality is asserted, and the D `k>m` branch is
never called.) I filled both gaps with independent direct checks and the
code was correct there.

---

## 1. Source definitions used

Stadlmann arXiv:2608.31126v1 §5.2.1:

```
T_s(k) = {t in [0,delta]^k : sum t_i <= 1}
T_b(k) = {t in [delta,1]^k : sum t_i <= 1}

F_s(k,a,b;delta) = int_{T_s(k)} t^a (1-|t|)^b dt = sum_i C_{m,i} delta^i
F_b(k,a,b;delta) = int_{T_b(k)} t^a (1-|t|)^b dt = sum_i D_{m,i} delta^i
```

with `m = floor(1/delta)` and degree `k+|a|+b`. These are exactly the objects
implemented.

---

## 2. Formula / DP audit

### C (small-coordinate block)

Inclusion-exclusion over the coordinate upper bounds `t_i <= delta` gives a
sum over masks `J` of size `j<=m`, then expanding `(delta+u_i)^{a_i}` with
`beta_i=a_i-u_i`; after the shift the simplex has radius `1-j delta`.
Expanding `(1-j delta)^N` with `N=|beta|+b+k` gives the code's exact
coefficient:
`A_fact b! (-1)^j /(prod u_i! N!) * binom(N,r)(-j)^r` at index
`d+r`. The symmetric DP state `(j,d)` accumulates
`(-1)^j/prod u_i!` over coordinate selections/reductions, then convolves
with `binom(N,r)(-j)^r`. I checked the signs and factorial normalization
against this derivation; no error.

The implementation keeps only `j<=m` (it only adds a selected coordinate when
`j<m`), and uses `N=A-d+b+k`; exponent `-j` is correct (not `-k`).
The output length is `k+A+b+1`, covering every possible index.

### D (large-coordinate block)

Shift `t_i=delta+u_i`: `u_i>=0`, `sum u_i<=1-k delta`; upper bounds
`u_i<=1-delta` are automatic. Expanding `(delta+u_i)^{a_i}` and using the
Dirichlet integral over the shifted simplex gives
`A_fact b!/N! * W_D(d) * binom(N,r)(-k)^r` with `N=A-d+b+k` and
`W_D(d)=sum 1/prod u_i!`. The code's DP weights implement exactly this.
For `k>m`, `m=floor(1/delta)` implies `delta>1/(m+1)` and
`k delta>k/(m+1)>=1`, so `T_b(k)` is empty; the code returns the zero array.
Correct. (At `k=m, delta=1/m` the region has measure zero; the polynomial
evaluates to zero there although its coefficients can be nonzero. That is
expected and no inconsistency.)

### b>0 transform

For b>0 the code uses the §5.2.1 change of variable with
`theta=1-s^{1/b}`:
`F_s(k,a,b;delta) = sum_{ell=0}^m int_{ell delta}^{min((ell+1)delta,1)}
theta^{k+|a|}[F_s(k,a,0;delta/theta)] b(1-theta)^{b-1} dtheta`.
On `theta in [ell delta,(ell+1)delta)` one has
`floor(theta/delta)=ell`, so `C_{ell,i}(k,a,0)` is the right b=0 array; the
inner polynomial contributes `delta^i theta^{-i}`, leaving
`theta^{k+|a|-i}`. The code does exactly this, uses a finite binomial
expansion for the beta integral, and the signs in the expansion of
`(1-theta)^{b-1}` are correct. This is only a C (small-block) transform;
D b>0 is computed directly.

---

## 3. Direct tests performed

Selftest rerun: exit 0; 68 C arrays and 40 D arrays matched
`verify_cd_formula.C_coeffs`/`D_coeffs`, the evaluated-value checks passed,
and five b>0 transform cases passed. I also ran
`tmp/round29/prover/verify_cd_formula.py`: exit 0 (its direct SymPy checks
passed).

Beyond the selftest (which only uses m=10, k<=3), I did:

* comparison against the direct closed form for **m=0..5**, k=1,2,3,
  all exponent partitions of degree<=3, b=0..3: 408 C arrays and 240 D
  arrays matched exactly (this exercises small m, the C `j<=m` cutoff, and
  the D `k>m` branch);
* explicit `k>m` D checks: `(k,m)=(2,1),(3,1),(3,2),(5,3)` with b=0,1 all
  give all-zero arrays (the region is empty);
* direct SymPy integrals at a cutoff-active C point
  `k=2, delta=2/3, m=1` (`T_s` is the cube minus a corner triangle):
  e.g. `F_s(2,(0,0),0)=7/18`, `F_s(2,(1,0),0)=19/162`,
  `F_s(2,(0,0),1)=25/162`, `F_s(2,(1,0),1)=71/1944`; all match evaluation
  of the DP coefficient arrays;
* direct SymPy integrals for k=3, delta=2/5, m=2:
  `F_s(3,(0,0,0),0)=47/750`,
  `F_s(3,(1,0,0),0)=37/3000`,
  `F_s(3,(0,0,0),1)=77/3000`,
  `F_s(3,(1,0,0),1)=1609/375000`; all match;
* direct SymPy D tests: k=2, delta=1/3, m=3 (k<m) gives
  `F_b(2,(0,0),0)=1/18`, `F_b(2,(1,0),0)=2/81`,
  `F_b(2,(0,0),1)=1/162`, `F_b(2,(1,1),0)=7/648`; k=1, delta=1/2, m=2
  gives `1/2, 3/8, 1/8`; all match;
* b>0 transform at the cutoff-active points also matches the direct b>0
  coefficient evaluation: e.g. k=2,delta=2/3,m=1,b=1 gives `25/162` and
  `71/1944` for a=(0,0),(1,0); k=3,delta=2/5,m=2,b=1 gives `77/3000`,
  `1609/375000`; and b=2 examples match.

The signs, factorials and conventions therefore survive direct tests beyond
the prover's m=10 suite.

---

## 4. Memoization / canonical reduction

`c_coefficients` and `d_coefficients` are `lru_cache`d on `(k,a,b,m)` with
the raw exponent tuple as key; the function canonicalizes (sorts) inside, so
different orderings give the same value but are cached separately. That is
only a small efficiency nuance, not a correctness issue. The DP state is
`(j,d)`; no coefficient is dropped except masks `j>m` (C) or the entire D
array when `k>m`, both correct. No double counting was found: the state
transition offers exactly "unselected" and "selected with reduction u∈[0,a_i]"
once per coordinate. The b>0 transform calls the b=0 arrays with the correct
`ell` index and only `ell<=m`; it contains no unstated reuse across supports.

---

## 5. What is and is not claimed

The report explicitly says T_{b,s} is not assembled, the C/D arrays have not
been wired into the two-layer J/M2 integral, and no k=49 J/M2/B19/eigenvector
or H1 result is claimed. I confirmed there is no such calculation in the code:
the b>0 transform is only for C, D is standalone, and the only k=49 work is a
single-state C-array timing benchmark (`k=49`, b=0, m=35, four partitions;
array length 88). This is a coefficient-array timing, not a completed k=49
table or a J/M2 claim. The statement that the C/D recurrence replaces only
part of the Section 5.2 pipeline is accurate.

---

## 6. Caveats / test coverage gaps

1. **Direct selftest comparisons use only m=10 and never call D with k>m.**
   Its `k=1..3` (D only k<=2), `m=10` loop means the `k>m` D-zero branch is
   never executed; the report's phrase "checked here" for that convention is
   therefore inaccurate about the delivered selftest. No direct C array
   comparison uses small m either. (The b>0 transform cases do call
   `C_{ell}(k,a,0)` for ell=0,1,2<k when k=3,m=8,9, so the small-m C code is
   touched indirectly.) I checked both explicitly with the direct tests
   above, and the code is correct; a future selftest should add
   `m∈{1,2,3}` and an explicit `k>m` D assertion.
2. The selftest's direct b>0 transform equality tests all have
   delta=1/10,1/8,1/9 (m>=8>k); they call small-m C arrays internally but
   do not separately assert the transform against the definition at a
   cutoff-active small-m point. My extra small-m transform checks pass.
3. The reported `68` C and `40` D arrays are exact matches against the
   prover's independently written formula, not independently derived
   Definition-integral checks for every array. The direct SymPy tests cover
   representative small k/m cases (above); no contrary result was found.
4. The `lru_cache` key keeps unsorted raw exponent orderings as distinct
   entries (harmless efficiency nuance).
5. No T_{b,s}/J/M2/B19/k=49 complete result is claimed; the k=49 single-state
   timing numbers are not a table or a certificate. This is stated correctly.

## 7. Reproduce

```powershell
python tmp/round29/tool/selftest_cd.py
python tmp/round29/verifier/check_small_m_and_Dzero.py
python tmp/round29/verifier/verify_cd_smallm_direct.py
python tmp/round29/verifier/verify_D_direct.py
python tmp/round29/verifier/verify_transform_smallm.py
python tmp/round29/prover/verify_cd_formula.py
```

Evidence outputs are in `tmp/round29/verifier/`:
`selftest_rerun_output.txt`, `check_small_m_and_Dzero_output.txt`,
`verify_cd_smallm_direct_output.txt`, `verify_D_direct_output.txt`,
`verify_transform_smallm_output.txt`, `prover_verify_cd_output.txt`.

## Bottom line

**ACCEPT.** The C/D symmetric coefficient DP and b>0 C beta-transform match
the defined coefficient formulas, including the small-m cutoff and the
`k>m => D=0` convention; direct Definition-1 integrations at several
`(k,a,b,m)` points agree. It is correctly scoped as coefficient arrays only,
with no T_{b,s}/J/M2/B19/k=49 completion claim. The only issues are
selftest-coverage gaps (and one inaccurate "checked here" sentence), not
mathematical errors in the implementation.
