# Round 31 verifier audit — corrected V<D T_{b,s} and separate U-cap M1 block

**Auditor:** independent verifier. **Date:** 2026-12-25.
**Audited files (SHA256):**

```
535D475D57F45707AF450D98F6B90A852C714DDDD6CF6B924FE63228F628D5A0  tmp/round31/tool/tbs_recurrence.py
2C4A3F2EFE7189C2DC52B0B85C8111F76C6ABFB5FFAFD78FFA4679564CE446BC  tmp/round31/tool/selftest_tbs.py
89FCAFF270CDBCDCAE2F1D21B8A80E48C210E55A28ED089500CD69E29C149298  tmp/round31/tool/report.md
06F9034AC32B5B4B04B2A1FC9E9134BC9F456ACE88125C3225069DA9A6797F3A  tmp/round31/tool/selftest_results.json
```

Wrote only `tmp/round31/verifier/`. (Running the selftest rewrote its own
`elapsed_seconds`; the deterministic fields/results are unchanged.)

## Verdict: **ACCEPT**

The Round-30 cap error is corrected:

* The paper's `T_{b,s}` is now implemented with **V = sum v_j < D only**;
  there is no U<D cap in `tbs_integral`.
* The U-cap M1 active-set building block is now a **separate function**
  (`m1_active_block_integral` / `m1_cell_integral`), correctly using the
  inner bound `V < A-U` for all U<D.
* The verifier's counterexamples, the formerly hidden `D < s*delta` branch,
  and independent SymPy cases now pass.

The report also correctly disclaims any J/M2 reconnection or k=49 result.

---

## 1. Source-corrected region

The primary TeX (`Bounded_Gaps_2.0.tex`, lines 1817–1833) prints
`v_1+...+v_r<D` for `v_1,...,v_s`, and its two-region formula confirms the
minimal correction is

```
V := v_1+...+v_s < D.
```

`tbs_integral` now has region: `u in [delta,1]^r`, `v in [0,delta]^s`,
`U+V<A`, `V<D`, with no U<D. The code's two regions are:

* `U>A-D`: lower `U=max(A-D, A-(ell+1)delta, 0)`, upper
  `U=min(A-ell delta, A)` (no D); inner V bound is `S=A-U<D`; C arrays with
  `ell=floor(S/delta)` and D arrays with total A. Correct.
* `U<=A-D`: upper `U=A-D` (not `min(A-D,D)`); inner V bound is `D`; the
  outer D arrays use total `A-D`. Correct.

In particular the code no longer contains the two Round-30 `U<D` restrictions
(`upper_u=min(D,...)` in region 1 and `upper_small_u=min(A-D,D)` in region 2).

I checked the identity of the decomposed formula with the corrected
definition conceptually and against the exact tests below; signs, `ell`
indexing and boundary splits are right. Boundaries (equal sums) are measure
zero.

---

## 2. Counterexamples / hidden branch rechecked

I reran the exact targets from the Round-30 rejection:

```
tbs_integral(1,2,(0,),(0,0),0, A=1/2, D=3/20, delta=1/10)
    = 13/4800          (was 7/16000 in Round 30)
```

That agrees with the direct paper-consistent V<D volume
`13/4800`; the report's stated U<D-only volume `1/2000` is no longer what
the code computes. The old both-caps value was `7/16000`; the difference is
entirely from the removed U<D restriction.

The previously failing valid M1 cell is

```
k=3, low=0, high=2/5, delta=1/10,
B_1=3/20, B_2=1/5, B_3=1/5
```

with Round-26 direct volume `1/400`. The corrected
`m1_cell_integral(1,cell,3)` now returns exactly `1/400` (Round 30 returned
`37/16000`). This cell still has `B_1=3/20 < s*delta=1/5`, so the hidden
branch is genuinely exercised.

The selftest also includes ten independent SymPy exact integrations at
`(r,s)=(1,2), delta=1/10, A=1/2, D=3/20` with exponent and slack channels
`(a0,b1,b2,c)` covering several nontrivial weights; all match. The SymPy
region used (`u in [delta,A-v-w]`, `v,w in [0,delta]`, `v+w<D`, with the
three cases for `min(D,A-delta)` vs `delta`) is a correct independent direct
integration of `V<D`. Its volume check is `13/4800`.

The 84 non-hidden comparisons give the corrected V<D block with
`D=max(A,s*delta) >= s*delta` (V cap inactive) vs the direct no-cap active
block for k=2,3, all r, c=0,1,2 and four exponents. These pass. The test
includes `s=0`, `r=0` and the boundary cases; I found no sign/factor issues.

---

## 3. Separate U-cap M1 block

`m1_active_block_integral` is now separate and named as NOT the paper's
T_{b,s}. It implements `{U+V<A, U<D}`. It loops over `ell` intervals of
`S=A-U`; for every interval the inner V bound comes from C coefficients
with total `S=A-U` (never a V<D cap); the outer U bound is
`min(D, A-ell delta, A)`. This correctly covers the U<D cap.

`m1_cell_integral` sums this over active sets for M1. The selftest's U-cap
checks are 19 exact comparisons to Round 26 on cap-limited, final and
verifier cells (`1/400` included), with weights `[1,s,s^2]` for k=2,3.
All pass. The docstring/report keep the U-cap block explicitly distinct
from the paper's V-cap T_{b,s}, as requested.

---

## 4. Selftest rerun

`python tmp/round31/tool/selftest_tbs.py` exited 0 and printed:

```
PASS non-hidden V<D Tbs vs direct no-cap active block: 84 exact comparisons
PASS hidden V<D branch: exact volume 13/4800 and 10 SymPy-chosen exponent/slack cases
PASS separate U-cap active block vs Round26: 19 exact comparisons incl verifier cell (1/400)
ALL ROUND 31 TBS CORRECTION TESTS PASSED
```

The selftest results record the same counts and `hidden_volume=13/4800`.
Only wall-clock timing changed on rerun (1.39s vs 1.44s in the saved output);
all deterministic fields are unchanged.

---

## 5. Scope / no overclaims

The report says the T_{b,s} correction is not a J/M2 reconnection and makes
no k=49 J/M2, B19, eigenvector or H1 claim. I found no contradictory code or
statement. The separate U-cap M1 block is explicitly labelled not to be the
paper's T_{b,s}. This is correct and clears the Round-30 rejection.

## 6. Reproduction

```powershell
python tmp/round31/tool/selftest_tbs.py
python tmp/round31/verifier/check_counterexamples.py
python tmp/round30/verifier/cap_readings.py   # independent cap volume values
```

Evidence in `tmp/round31/verifier/`:
`selftest_rerun_output.txt`, `check_counterexamples_output.txt`,
`cap_readings_rerun.txt`.

## Bottom line

**ACCEPT.** The corrected code now implements the paper's V<D T_{b,s}
(no U<D), reproduces the verifier's `13/4800` counterexample and the old
U-cap cell's `1/400`, has explicit hidden-branch and SymPy checks, and keeps
the separate U-cap M1 block distinct from the paper's T_{b,s}. No J/M2 or
k=49 claim is made.
