# Round 31: correction of the Round 30 T_{b,s} cap interpretation

## Correction

The Round 30 Tbs implementation and its M1-via-Tbs claim were rejected by
the independent verifier.  The error was the region convention: the minimal
correction of the printed

```
v_1 + ... + v_r < D
```

is `r -> s`, namely

```
V := v_1 + ... + v_s < D.
```

Round 30 instead imposed `U<D` (and actually both `U<D` and `V<D` in the
implementation).  The paper's two-region formula (Section 5.2.2) confirms
the V cap:

* for `U>A-D`, the inner v interval is `V<A-U` and `U<A`;
* for `U<=A-D`, the inner v interval is explicitly `V<D` and outer `U<=A-D`.

There is no `U<D` condition in the paper's `T_{b,s}`.

The corrected `tmp/round31/tool/tbs_recurrence.py` now implements:

```
T_{b,s}: u in [delta,1]^r, v in [0,delta]^s,
         U+V < A,  V < D.
```

Only `tmp/round31/tool/` was written; public docs and earlier results were
not modified.

## Corrected Tbs algorithm

The region split and the C/D evaluation are:

1. `U>A-D`: `V<A-U` and `U<A` (no U<D bound).  The inner v integral uses
   C arrays with total bound `A-U`; the outer u integral has total bound A
   and uses D arrays.
2. `U<=A-D`: the inner v integral uses total bound D (C arrays), and the
   outer u integral has total bound `A-D` (D arrays).  No `U<D` is added.

The b=0/b>0 C/D coefficient DP of Round 29 is unchanged.  All arithmetic
remains `Fraction`.

### Separate U-cap block for M1 (different object)

The M1 active-set block needed by Round 26 has the cap on the active
large-coordinate sum `U<D`.  That is **not** the paper's `T_{b,s}` and is now
kept as a separate, explicitly named function

```
m1_active_block_integral(..., A, D, delta)   # region U+V<A, U<D
m1_cell_integral(poly, cell, k)              # active-set sum for M1
```

Its correct evaluation uses only `V<A-U` for every U<D; it does not use
`V<D` in the `U<=A-D` branch.  This fixes the Round-30 hidden-branch failure
identified by the verifier.

## The verifier's counterexample and hidden branch

For `r=1,s=2`, `delta=1/10`, `A=1/2`, `D=3/20`, all exponents and slack
zero:

```
Round 30 code (both U<D and V<D):  7/16000
U<D-only region:                   1/2000
paper-consistent V<D region:      13/4800
```

The corrected `tbs_integral` returns exactly `13/4800`.  This is the first
hidden-branch check where `D < s*delta`.

The verifier's additional valid M1 cell

```
k=3, low=0, high=2/5, delta=1/10, B=(3/20,1/5,1/5)
```

is also checked.  The corrected separate U-cap M1 path returns its direct
Round 26 volume `1/400` (Round 30 returned the wrong `37/16000` because it
used a V<D inner bound where only U<D was intended).

## Tests actually run

```powershell
python tmp/round31/tool/selftest_tbs.py
```

Exit code `0`; elapsed `1.44s`; output:

```
PASS non-hidden V<D Tbs vs direct no-cap active block: 84 exact comparisons
PASS hidden V<D branch: exact volume 13/4800 and 10 SymPy-chosen exponent/slack cases
PASS separate U-cap active block vs Round26: 19 exact comparisons incl verifier cell (1/400)
ALL ROUND 31 TBS CORRECTION TESTS PASSED
```

The non-hidden tests cover k=2,3, all active-set sizes, c=0,1,2 and four
exponent channels; when `D>=s*delta` the V cap is inactive and the result is
compared with the direct no-cap Round 26 active block.  The hidden branch
uses an independent SymPy exact integration of the V<D region (10 exponent
and slack cases) plus the exact `13/4800` volume.  The separate U-cap M1
block is compared with Round 26 on cap-limited, final and verifier cells.
All comparisons are exact rational equalities.

## Status of J/M2 and k=49

This round corrects Tbs and separates the paper's V-cap block from the
U-cap block used for M1 validation.  It does **not** reconnect J/M2 to the
C/D recurrence.  The J paired domain still has two total bands, two last
variables and two layer caps; no new J/M2 values are produced here, and no
k=49 J/M2 or H1 claim is made.

The next step remains the two-layer C/D assembly (or retaining the already
accepted active-pattern J formula); the Tbs correction alone is not a J
backend.

## Files

* `tbs_recurrence.py` -- corrected V<D `tbs_integral`, separate corrected
  U<D `m1_active_block_integral` / `m1_cell_integral`.
* `selftest_tbs.py` -- 84 non-hidden, 10 hidden-branch and 19 U-cap
  exact/independent checks.
* `selftest_output.txt`, `selftest_results.json` -- actual outputs.
* `report.md` -- this correction report.
