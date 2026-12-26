# Round 30: T_{b,s} assembly from C/D coefficients

## Outcome

Round 30 adds a working exact assembly of the mixed `T_{b,s}` block from the
Round 29 C/D coefficient DP.  The new code:

* splits the mixed block at `U=A-D`;
* evaluates the inner small-coordinate box integrals from the C coefficient
  arrays (with total bound `A-U` or `D`);
* integrates the outer `u in [delta,1]^r` part from the D coefficient arrays;
* matches the direct Round 26 clipped-simplex integral exactly for the tested
  k=2,3 cases, including slack powers `c=0,1,2` and active-set caps;
* provides an exact `M1`-via-Tbs path which matches Round 26's M1 Gram for
  cap-limited and final-parameter cells.

**J/M2 reconnection is not completed.**  `J` has a paired two-layer domain
with two distinct total-sum bands and a base-sum cap; that is not a single
`T_{b,s}` block.  A further recursion/generalization is still needed before
Round 28's `j_gram_dp` can stop using the Round 27 rational-polytope
integrator.  No k=49 J/M2 matrix, B19 matrix, or H1 bound is computed or
claimed.

Only `tmp/round30/tool/` was written; public docs and earlier modules were
not modified.

## T_{b,s} conventions and exact formula

The proof-consistent mixed block is

```
T_{b,s} = { u in [delta,1]^r, v in [0,delta]^s :
            U+V < A,  U < D },          U=sum u_i, V=sum v_j.
```

The printed TeX has `v_1+...+v_r<D`; that is a subscript typo—the subsequent
formula and the role of D use the large-coordinate sum `u_1+...+u_r<D`.
This is the convention implemented in `tbs_integral`.

The code computes

```
integral_{T_{b,s}} u^a v^b (A-U-V)^c du dv
```

by two regions:

1. **`U>A-D`.**  The inner small-coordinate integral has total bound
   `S=A-U` and is evaluated using the C arrays scaled to total one:

   ```
   integral_{v in [0,delta]^s,V<S} v^b (S-V)^c dv
     = S^(s+|b|+c) F_s(k=s,b,c; delta/S).
   ```

   Here `F_s` uses the C coefficient array with `m=floor(S/delta)`.  After
   converting `S=A-U` into a polynomial in U, the outer `u` integral over
   `U<B` is evaluated with the D coefficient arrays.

2. **`U<=A-D`.**  Expand

   ```
   (A-U-V)^c = sum_n binom(c,n) (A-D-U)^(c-n) (D-V)^n.
   ```

   The inner v integral has total bound D (C arrays); the outer u integral
   has total bound `min(A-D,D)` (D arrays).

The outer helper `integrate_u_polynomial` expands `U^k` in powers of
`(B-U)` and uses

```
integral_{u in [delta,1]^r,U<B} u^a (B-U)^q du
  = B^(r+|a|+q) F_b(r,a,q; delta/B).
```

The scaled general-bound calls use the same C/D arrays; at a general total
bound `B` the scaled lower endpoint is `delta/B` and
`m=floor(B/delta)`.  All arithmetic is `Fraction`; no floating point or
polytope vertex enumeration is used in these Tbs/M1 paths.

## What was checked

Command:

```powershell
python tmp/round30/tool/selftest_tbs.py
```

Exit code `0`; elapsed `1.39s`; output:

```
PASS Tbs vs direct clipped-simplex: 72 exact cumulative checks (k=2,3; c=0,1,2; channels 4)
PASS M1 via Tbs: 12 exact comparisons to Round26 (k=2,3; cap-limited and final cells)
ALL TBS / M1 ASSEMBLY TESTS PASSED
```

### T_{b,s} checks

For k=2,3, three cells (no-cap `[0,2/5)`, cap-limited `[0,1/2)`, and the
final parameter cell), channels `1`, `t_1`, `t_1^2`, and alternating
exponents, and slack powers c=0,1,2, the Tbs sum over active sets agrees
exactly with Round 26's `integrate_polynomial` on

```
monomial * (cell.high - sum_i t_i)^c.
```

All 72 comparisons are exact Fraction equalities.

### M1 via Tbs

For k=2,3 and the cap-limited and final-parameter cells, the exact `M1`
integral of each of `[1, s=sum_i t_i, s^2]` computed by summing Tbs blocks
equals Round 26's direct `M1` integral (12 comparisons).  This verifies the
Tbs assembly against the accepted M1 implementation.

The active-set enumeration in this validation function is deliberately
explicit; a symmetric monomial-symmetric basis can later remove it using
the orbit multiplicities of Round 28.  The per-active-set Tbs evaluation
itself is the recurrence-based replacement for spatial vertex integration.

## J/M2 status

`J` is not a single Tbs integral.  In the paired domain the constraints are

```
U_base+V_base <= max(A_m-epsilon,A_m' -epsilon),
U_base+V_base+t in I_m,
U_base+V_base+t' in I_m',
U_base+I_large-layer <= B_layer,
```

with two last variables, two separate total bands, and caps coupling only
one last coordinate to the shared base active sum.  The Tbs assembly only
handles one total bound and one large-variable cap.  Therefore:

* Round 28's `j_gram_dp` still evaluates its `(lambda,r,s)` state values
  through Round 27's `k+1`-dimensional rational polytope triangulator;
* no new J or M2 matrix from C/D coefficients was produced in this round;
* the exact Round 27/28 J/M2 results remain the reference for the legacy
  path, not a C/D recurrence computation.

The next mathematical piece is a two-layer version of the Tbs assembly:
after fixing the shared base active set, the t and t' intervals must be
integrated against the two band constraints and the two layer caps, and the
result must be re-expressed through C/D coefficient blocks without a
d-dimensional polytope.  This is not yet written.

The printed K-terminal ambiguity from Round 27 is unchanged; the final
`c2=0` route avoids K but `c2!=0` remains unimplemented.

## k=49 feasibility note

The Tbs assembly removes the spatial vertex enumeration for one fixed
active-set block, but does not remove the C/D coefficient-table cost.  From
Round 29, one k=49 `(lambda,b=0,m=35)` C array took about 0.6--1.3 seconds;
the prover's D=19 count is 785,350 `(lambda,b)` states and roughly 2.26e9
`(m,i)` rational entries in the full coefficient table.  A Tbs integral
also needs sums over the relevant ell intervals and both C and D calls, so
the full k=49 cost remains large and was not run.

No k=49 J/M2, B19 basis/matrix, rational eigenvector, distribution theorem,
Proposition 3, or H1 improvement is claimed.

## Files

* `tbs_recurrence.py` -- exact Tbs assembly, cumulative C/D scaling helpers,
  outer-U integration, and the explicit-active-set M1-via-Tbs validation.
* `selftest_tbs.py` -- 72 Tbs checks and 12 M1 checks.
* `selftest_output.txt`, `selftest_results.json` -- actual outputs.
* `report.md` -- this report.
