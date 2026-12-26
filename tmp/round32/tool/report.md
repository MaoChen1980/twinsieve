# Round 32: exact final one-shell J/M2 at k=2,3

## Outcome

The accepted Round 30 one-shell active-pattern J formula was implemented
for k=2,3 and evaluated exactly by analytic integration of the last variable
u.  It reproduces Round 27/28 exactly:

* `J(1,1)` at k=2 is `468719/375000000`;
* `J(1,1)` at k=3 is `9947101/150000000000`;
* all nine entries of the `[1,s,s^2]` J Gram matrix at k=2 and at k=3
  equal the Round 27 exact matrices;
* `M2 = k(1-c1)J` with `c2=0` equals Round 27's M2 for `c1=0` and
  `c1=1/3` at both k=2 and k=3.

The J computation does **not** import or call the Round 27 rational-polytope
triangulation.  It uses the verifier-accepted active-pattern one-shell
formula and one-dimensional elementary polynomial antiderivatives.

**Important scope qualification:** this is not literally a call to the
Round 31 V<D `T_{b,s}` block.  The verifier's accepted reading is that the
paper's Tbs caps the small `V` group, while the J active caps are on the
large/active `U` group; using V<D Tbs here would impose the wrong cap.  The
implemented J path is therefore the accepted J formula reduced directly,
not a V<D-Tbs-only computation.  It also uses no Round 27 triangulation.

Only `tmp/round32/tool/` was written; public docs and earlier modules were
not modified.

## Implemented one-shell reduction

For the final one-shell parameters

```
delta=7/250, a1=521/2000, B1=B2=3/20, B3=17/100,
```

let `S=sum_{i=1}^{k-1} s_i` be the shared-coordinate sum and let

```
H_p(S,U) = integral_0^U (S+u)^p du,      p=0,1,2.
```

The weight `(sum_i t_i)^p = (S+u)^p` is integrated over the allowed
u-intervals from the active-pattern formula.  The caps collapse the allowed
u-interval to simple endpoints:

### k=2

With `s` the single shared coordinate and `r=0` for `s<=delta`, `r=1` for
`s>delta`:

```
0 <= s <= delta:       A_p(s)=H_p(s,B1)
delta < s <= B1-delta: A_p(s)=H_p(s,B1-s)
B1-delta < s <= B1:    A_p(s)=H_p(s,delta)
s > B1:                A_p(s)=0.
```

Then `J_{p,q}=integral A_p(s)A_q(s) ds` on these three intervals.

### k=3

The three active-pattern types are:

* `r=0`: both shared coordinates <=delta, `A_p(S)=H_p(S,B1)` on
  `[0,delta]^2`;
* `r=1`: one active coordinate `x` and one small coordinate `y`, with
  `A_p(S)=H_p(S,B1-x)` on `x in [delta,B1-delta]`, and
  `A_p(S)=H_p(S,delta)` on `x in [B1-delta,B1]`, with the symmetric factor
  2;
* `r=2`: both active.  With total `S`, the cross-section length is
  `S-2delta`; `A_p(S)=H_p(S,B3-S)` on `[2delta,B3-delta]`, and
  `A_p(S)=H_p(S,delta)` on `[B3-delta,B1]`.

The matrix is exact; SymPy is used only for polynomial integration and
exact rational simplification.

## Tests actually run

```powershell
python tmp/round32/tool/selftest_one_shell_j.py
```

Exit code `0`; elapsed `20.10s`; output:

```
PASS k=2: J(1,1)=468719/375000000, all 9 J entries and M2(c1=0,1/3;c2=0) equal Round27; one-shell 0.349s
PASS k=3: J(1,1)=9947101/150000000000, all 9 J entries and M2(c1=0,1/3;c2=0) equal Round27; one-shell 1.300s
PASS one_shell_j.py has no Round27 triangulation import
ALL ROUND 32 ONE-SHELL J/M2 TESTS PASSED
```

The 18 J entries (2 k-values x 3 x 3) and the corresponding M2 matrices are
exact `Fraction` equalities against Round 27's `j_gram` / `m2_matrix`.
The selftest imports Round 27 only as the comparison oracle; the module
`one_shell_j.py` does not import it.

### K-terminal

`c2 != 0` raises `NotImplementedError`.  Only the final route `c2=0` is
implemented, with `M2=k(1-c1)J`.  The ambiguity in the printed K formula
is unchanged.

## k=49 estimate (no k49 run)

For the final one-shell parameters the nonzero active-pattern types satisfy
`r+alpha<=6` and `r+beta<=6`, so:

```
canonical (r,alpha,beta) types = 25
weighted coordinate-pattern count
  = 4*sum_{r=0}^5 C(48,r) + C(48,6)
  = 19,972,940.
```

Using symmetry (one canonical active set per r and the binomial
multiplicity) reduces the outer pattern types to 25 blocks, but each block
is a 49-variable integral.  The present Round 32 piecewise integration is
only a k=2,3 validation; it does not extend as written to base dimension 48.

Relevant previously computed state counts at D=19 (the final B19 degree)
are: Round 28 ordered paired partition states `3,987,755`, unordered-last
pair `2,210,346`, and the prover's tighter `(lambda,b)` target `785,350`;
the full `(m,i)` C/D coefficient table estimate is about `2.26e9` rational
entries.  Round 29 measured one k=49 C coefficient array at m=35 in the
range `0.6-1.3 s`; the full table was not computed.

There is no feasible k=49 J run in this round: the missing piece is a
general C/D (or correctly capped U-group) assembly for the 25 high-
dimensional one-shell blocks, not merely the outer active-pattern count.
No k=49 J/M2, B19 matrix, eigenvector or H1 result is claimed.

## Files

* `one_shell_j.py` -- exact k=2,3 J Gram matrix for `[1,s,s^2]`, general
  degree<=2 coefficient bilinear form, and M2 with c2=0.
* `selftest_one_shell_j.py` -- exact Round 27 comparisons and constant
  checks.
* `selftest_output.txt`, `selftest_results.json` -- actual outputs/matrices.
* `report.md` -- this report.
