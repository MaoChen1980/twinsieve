# Round 32 verifier audit — exact final one-shell J/M2 for k=2,3

**Auditor:** independent verifier. **Date:** 2026-12-25.
**Audited files (SHA256):**

```
DD4CB70804CABE1B4DE34C8EBAF1F1FBDB9396DD4211A5829798765CF5381D39  tmp/round32/tool/one_shell_j.py
2468A8CEF86A4D3F57443C49DB1FD3C57C8E43057264D91DE96AA05E08A5984E  tmp/round32/tool/selftest_one_shell_j.py
C05C47D051CA9CBF3FC7DD8D24A59088D47A1FDC28F3FD1FBD90034860C5E08D  tmp/round32/tool/report.md
0BB6793E512140F3C196BE5284CA41D2381A9D2DC64316F0CDFDB6A5F6157809  tmp/round32/tool/selftest_results.json
```

Wrote only `tmp/round32/verifier/`. I backed up `selftest_results.json` before
rerunning and restored the original after (deterministic fields identical;
timing changed only).

## Verdict

**ACCEPT**.

The one-shell J/M2 computation is a correct exact evaluation of the accepted
Round-30 active-pattern J formula at k=2,3, final parameters. It reproduces
all 9 J entries and the c1-scaled M2 at both k values exactly, does not use
the Round-27 triangulation, and does not rely on the paper's T_{b,s}
integral. The Tbs rationale is right: J's active-layer cap is on a
large/active-coordinate sum, whereas the paper's corrected T_{b,s} caps the
small-coordinate group V. They must not be identified; the code does not do
so. No k=49 numerical result is claimed.

---

## 1. Formula implemented

The accepted active-pattern formula (Round 30) gives, for final one-shell
parameters,

```
J(G,H) = sum_r C(k-1,r) sum_{alpha,beta in {0,1}} int_{D_{r,alpha,beta}} G(s,u)H(s,v) ds du dv
```

with `|s|<=M=A1−eps=491/2000`, bands `[a0,a1)=[0,521/2000)`, and caps
`sum_{i<=r}s_i + alpha*u <= B_{r+alpha}` etc. For the symmetric basis
`[1, s, s^2]` with `s=S+u`, integrating over u gives

```
H_p(S,U) = int_0^U (S+u)^p du  (p=0,1,2)
A_p(S)   = sum over allowed u-intervals of H_p-type integrals
J_{p,q}  = int A_p(S) A_q(S) dS  (over the shared-coordinate domain).
```

`H` in `one_shell_j.py` is exactly this polynomial; the sympy integration is
exact rational arithmetic (`Fraction` on output). The implementation matches
the accepted formula's k=2/k=3 reductions:

* **k=2:** with `s=t1`, `B1=B2=3/20`:
  * `0<=s<=delta`: allowed u is `[0,B1]` (the `u>delta` branch cap B1
    dominates; `u<=delta` contributes the first part) -> `H_p(s,B1)`;
  * `delta<s<=B1−delta`: allowed u `[0,B1−s]` -> `H_p(s,B1−s)`;
  * `B1−delta<s<=B1`: allowed u `[0,delta]` -> `H_p(s,delta)`;
  * `s>B1`: zero. All boundaries are measure zero. The total band `<a1`
    is inactive in all these ranges (max total `B1+delta<521/2000`).
* **k=3** (shared `s=(x,y)`, `S=x+y`):
  * `r=0`: x,y in [0,delta], allowed u `[0,B1]`;
  * `r=1`, multiplicity 2: x in [delta,B1−delta] -> u up to B1−x;
    x in [B1−delta,B1] -> u up to delta; y in [0,delta];
  * `r=2`: S in [2delta,B3−delta] -> u up to B3−S; S in
    [B3−delta,B1] -> u up to delta; cross-section length S−2delta (the
    density of x+y=S for x,y>=delta), which the code includes.
    Here B3=17/100; no U<D condition is used beyond these B caps.
The total `<a1` bound is again inactive: the maximum allowed total is
`B1+delta=0.178` in the r=1 branch and `B3=0.17` in r=2, both below
`a1=0.2605`; the code's omission of an extra min with `a1−S` is therefore
correct for the final parameters. The multiplicity 2 for r=1 and density
for r=2 correctly implement `C(k−1,r)` and the cross-section measure.

I found no missing factor, sign, endpoint, or active-pattern type.

## 2. Exact comparisons (independent of the new module)

Running `compare_and_imports.py`:

* k=2: J = Round27 final J for `[1,s,s²]`, all 9 entries exact. First row
  `[468719/375000000, 485771/4000000000, 25649721523/1875000000000000]`.
  `J(1,1)=468719/375000000` as claimed.
* k=3: J = Round27 final J, all 9 entries exact. First row
  `[9947101/150000000000, 9821062657/1250000000000000, 714988745711/703125000000000000]`.
  `J(1,1)=9947101/150000000000` as claimed.
* `M2(c1=0,c2=0)=k J`; `M2(c1=1/3,c2=0)=k(2/3)J`, both equal Round27's
  `m2_matrix` in the selftest. `c2 != 0` raises `NotImplementedError`.
* Selftest rerun exited 0:

```
PASS k=2: J(1,1)=468719/375000000, all 9 J entries and M2(c1=0,1/3;c2=0) equal Round27; one-shell 0.343s
PASS k=3: J(1,1)=9947101/150000000000, all 9 J entries and M2(c1=0,1/3;c2=0) equal Round27; one-shell 1.255s
PASS one_shell_j.py has no Round27 triangulation import
ALL ROUND 32 ONE-SHELL J/M2 TESTS PASSED
```

The k=2/k=3 values were already independently verified in the Round-27 audit
by QMC and (for k=2) hand piecewise integration; the new exact values agree.

## 3. No triangulation / no hybrid_m2 import

AST inspection of `one_shell_j.py` shows imports only
`__future__`, `fractions`, `math`, `typing`, `sympy`. Its source contains
neither `hybrid_m2` nor `polytope_triangulation`. The selftest imports Round27
`hybrid_m2` only as the comparison oracle, as stated. Thus the actual J/M2
result does not depend on the Round-27 rational-polytope triangulator.

## 4. Tbs rationale

The Round-31 corrected paper `T_{b,s}` has the cap on
`V = sum v_j` (the small-coordinate group; minimal typo fix `v_r -> v_s`),
while the J active-pattern caps are on the **active/large** group:
`sum_{i<=r}s_i + alpha u <= B_{r+alpha}` and
`sum_{i<=r}s_i + beta v <= B_{r+beta}`. These are not the same object:
J can have both `u>delta` and `v>delta`, and its cap includes the shared
active sum plus the last coordinate. A V<D Tbs integral would impose a
different condition. The report's refusal to equate them is correct, and
`one_shell_j.py` does not call the Round31 Tbs module.

The J result is therefore valid **independently of Tbs**: it comes directly
from Definition 5 plus the Definition-1 active caps, not from the disputed
p.33 mixed-block convention. (The Round-30 prover active-pattern formula has
already been accepted as the correct direct specialization.)

## 5. k=49 scope

`j_gram_basis` raises `NotImplementedError` for `k not in (2,3)`. The report
contains only a k=49 pattern-count estimate and explicitly says no k=49
J/M2/B19/eigenvector/H1 result is produced. I found no contradictory claim.
The quoted pattern-count arithmetic is also correct
(`4*sum_{r<=5} C(48,r)+C(48,6)=19,972,940`, 25 canonical `(r,alpha,beta)`
types), but it is only a count.

## 6. Caveats

* Exactness relies on SymPy's symbolic polynomial integration (no floating
  point in the numeric results; all final entries converted to `Fraction`).
  Good for these low-degree polynomials, but it is not an independent
  interval proof of the integrals; the direct formulas and exact Round27
  comparisons are the evidence.
* SymPy's `_to_fraction` fallback `nsimplify` is only used if the expression
  is not recognised as rational; all tested results were rational. No
  numerical approximation was observed.
* Scope is only final one-shell parameters, k=2,3, basis `[1,s,s²]`. It does
  not extend as written to k=49 or the B19 basis; the report says so.
* Selftest imports Round27 as oracle. That is appropriate for comparison, but
  the mathematical validity of the computation is the accepted active-pattern
  formula plus the explicit reductions above, not the oracle itself.
* Running the selftest rewrites its own `elapsed_seconds` (20.35s vs saved
  20.10s). Deterministic matrices/counts were identical; original result file
  was restored from the pre-run copy.

## 7. Reproduce

```powershell
python tmp/round32/tool/selftest_one_shell_j.py
python tmp/round32/verifier/compare_and_imports.py
```

Evidence: `selftest_rerun_output.txt`,
`compare_and_imports_output.txt`.

## Bottom line

**ACCEPT.** `one_shell_j.py` correctly and exactly evaluates the accepted
final one-shell J formula at k=2,3; all 18 J entries and both c1-scaled M2
matrices equal Round27; it does not use the triangulator or hybrid_m2; and
its reason for not using the corrected V<D Tbs block is correct. No k=49
numerical/J/M2 claim is made.
