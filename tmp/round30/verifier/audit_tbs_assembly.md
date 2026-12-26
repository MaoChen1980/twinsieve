# Round 30 verifier audit — T_{b,s} C/D assembly (REJECT)

**Auditor:** independent verifier. **Date:** 2026-12-25.
**Audited files (SHA256):**

```
13320D5E433553A89DCA132676EE4C6C8C5600B75ABE94AF72A066014A8B57D4  tmp/round30/tool/tbs_recurrence.py
D577348866D3225DBC339A78052ABAE4F692D09172FC2DDDB7B5797BF9F5DECF  tmp/round30/tool/selftest_tbs.py
2908B9080CE6E87D799A916EEB02FB3AC20EC2881A2A0DAF68B389D338B39881  tmp/round30/tool/report.md
53D17374F2EBBFA4A76E7A69B3344DF48215158B899400F9ACA64EF4760082B9  tmp/round30/tool/selftest_results.json
C0D5D2317C77F4DE7EACDEF6E1D4B1EB6433E6240B5C09273B3D4EEE99E6C3BA  tmp/round27/prover/sources/stadlmann-src/Bounded_Gaps_2.0.tex
```

Wrote only `tmp/round30/verifier/`. I backed up the original
`selftest_results.json` before rerunning the selftest and restored it; only the
timing changed during the rerun.

## Verdict: **REJECT** for the advertised T_{b,s} identification and for the
## unrestricted `M1-via-Tbs` claim.

The selftest does pass (72 Tbs comparisons and 12 M1 comparisons, exit 0), and
the C/D algebra is partly right. But **the region the code actually integrates
is not the T_{b,s} region stated in its report, nor the region implied by the
paper**. The mismatch is hidden in the selftest because every tested cell is
in a parameter corner where the extra condition is automatic.

---

## 1. What the paper actually says

Stadlmann arXiv:2608.31126v1, `Bounded_Gaps_2.0.tex` line 1817:

```
T_{b,s}(k) = { (u_1,...,u_r, v_1,...,v_s) in [delta,1]^r x [0,delta]^s :
               u_1+...+u_r + v_1+...+v_s < A,
               v_1+...+v_r < D }.
```

The condition uses `v_1,...,v_r` although only `v_1,...,v_s` exist. The
**minimal typo fix is r -> s**, i.e. `V := v_1+...+v_s < D`. This is not a
guess: the immediately following displayed formula on pp.32–33 splits at
`U=A−D`:

* for `U > A−D`: inner `v`-interval is `V < A−U` (which is `<D` automatically);
* for `U <= A−D`: inner `v`-interval is explicitly `V < D`.

Nowhere in the Tex/PDF formula is there an inequality `U<D`: the first outer
integral runs `A−D < U < A`, and the second runs `U <= A−D`. If the cap were on
U, the second inner bound would have to be `A−U`, not D. Thus the
"proof-consistent cap on the U group" claimed by the Round-30 report is
**not** what the paper's definition/formula says; the proof-consistent cap is
on the **v (small-coordinate) group**.

The report's "U<D" is therefore a wrong reading, not just an unconfirmed
alternative. The author may clarify, but the burden is on the report to state
that this is a *new* convention, not the paper's T_{b,s}.

## 2. What the code actually integrates: both caps

Reading `tbs_integral`:

* Region 1 (`U>A−D`) uses `upper_u = min(D, A−ell*delta, A)`, so it enforces
  `U<D` as well as the paper's `U<A`. Its inner `v` bound is `S=A−U`; when
  `U>A−D`, `S<D`, so it also enforces `V<D` automatically.
* Region 2 (`U<=A−D`) uses `upper_small_u=min(A−D,D)` (again `U<D`) and
  `fs_general(D,...)` for the inner `v` integral (again `V<D`).

So the code integrates

```
{ U+V<A, U<D, V<D },
```

not the stated `{U+V<A, U<D}` and not the paper's `{U+V<A, V<D}`. The report's
description of its own region is therefore inaccurate.

### Explicit counterexample

Take `r=1,s=2`, `delta=1/10`, `A=1/2`, `D=3/20`, exponents all zero, slack
`c=0`.

* The code returns `7/16000`.
* Direct volume of the report's stated region **U<D only**
  `{u in [.1,.15], v in [0,.1]^2}` is
  `(D−delta)delta^2 = 1/2000`.
* Direct volume of the paper-consistent **V<D only** region is `13/4800`.
* Direct volume of the intersection both caps `U<D and V<D` is `7/16000`,
  matching the code.

I computed these exactly (independent SymPy/piecewise integration); the mismatch
`7/16000 != 1/2000` is not roundoff. This is a region/formula error, not a
numerical issue.

## 3. Why the selftest passes

All 72 Tbs exact comparisons and 12 M1-via-Tbs comparisons use the three
k=2,3 cells with

* no-cap: `high=2/5`; cap-limited: `high=1/2, B=(1/4,3/10,2/5,..)`;
  final: `high=521/2000, B=(3/20,3/20,17/100,...)`.

For each test call the code's D is `D_high=min(cell.cap(r), cell.high)` (or
`cell.high` if no cap). Direct checking shows `D >= (k−r)*delta` for every
r of every selftest cell. (e.g. cap-limited k=3,r=1: `1/4 >= 1/5`; final
k=2,r=1: `3/20 >= 7/250`; final k=3,r=1: `3/20 >= 7/125`). Therefore
`V <= (k−r)delta <= D` throughout the tested domains; the extra **V<D**
condition in the code is vacuously satisfied. The tests cannot detect the
mismatch.

This is also not a hypothetical corner: the final **k=49** cell has
`B_1=3/20` while `s*delta=(k−1)delta=48*7/250=336/250=1.344`; `V<D` is far
from automatic there. Thus the "exact M1-via-Tbs path" cannot be assumed to
work for the final k=49 cell from these k=2,3 tests.

## 4. Independent direct failure of `m1_cell_integral`

I built a valid clipped cell (Definition-1 cap-monotonicity satisfied):

```
k=3, low=0, high=2/5, delta=1/10,
B_1=3/20, B_2=1/5, B_3=1/5
```

and compared `m1_cell_integral(1, cell, k)` with Round-26
`cs.integrate_polynomial(1, cell, k)` (already independently accepted in
Round 26):

```
M1 via Tbs = 37/16000
direct M1  = 1/400
```

These are unequal. This valid cell has `D=B_1=3/20 < s*delta=2/10`, exactly
where the hidden V<D restriction is active. So the new `M1-via-Tbs` path is
not exact in general and should not be advertised that way until fixed/tested.

## 5. What is still true

* The C/D coefficient arrays and their b>0 transform (Round 29) are not
  questioned here; they were separately verified.
* If one *defines a different block* `{U+V<A, U<D, V<D}` (both caps), the
  splitting/expansion algebra in `tbs_integral` is consistent with it; the
  code seems to compute that block.
* If one wanted the reported `U<D`-only block (needed as an M1 building block),
  the `U<=A−D` branch must use inner `v` bound `A−U`, not D; the current code
  is wrong for that objective.
* If one wants the paper's T_{b,s} (likely `V<D` with `v_s`), the U<D bounds
  in both regions must be removed. The displayed p.33 formula, not the
  report's reinterpretation, should be the reference.
* The claim "no J/M2 reconnection yet, no k=49 values" is otherwise correct;
  this audit does not accuse a false k=49 result. The Tbs deliverable itself
  is the rejected part.

## 6. Recommended correction

1. Change the stated definition: the direct typo correction is
   `v_1+...+v_s<D`, i.e. **V<D**. If a U-cap block is actually needed for
   M1, define it as a separate new block and derive its formula; do not
   relabel the paper's T_{b,s} as U<D.
2. Fix `tbs_integral` to match whichever region is chosen, or restrict its
   claim to the both-caps object it currently computes.
3. Add selftest cases with `D < (k−r)*delta` (or `A>D` with active V cutoff),
   and with `B_r<(k−r)delta` in `m1_cell_integral`; run them against direct
   Round 26. The current test grid is vacuous on the disputed branch.
4. Correct the report and code docstring sentence “proof-consistent cap on
   the u-group”.

## 7. Reproduction

```powershell
python tmp/round30/tool/selftest_tbs.py        # PASS, but see test-domain note
python tmp/round30/verifier/test_cap_ambiguity.py
python tmp/round30/verifier/test_m1_cap_failure.py
python tmp/round30/verifier/check_selftest_margins.py
```

Output files: `selftest_rerun_output.txt`,
`test_cap_ambiguity_output.txt`, `test_m1_cap_failure_output.txt`,
`check_selftest_margins.py` (console).

## Bottom line

**REJECT** the Round-30 T_{b,s}/M1-via-Tbs correctness claim as stated. The
selftest passes only because all its cells have the hidden cap inactive; a
valid cell with `B_r<s*delta` gives `37/16000` instead of the true `1/400`,
and an explicit small Tbs example gives `7/16000` instead of the stated
`U<D`-only volume `1/2000` (paper-consistent V<D-only gives `13/4800`). The
likely source typo is `v_1+...+v_r<D` -> `v_1+...+v_s<D` (cap on V), not a
change to a U-cap.
