# Round 33: one-shell exact J extended from k=2,3 to k=4

## Outcome

The Round 32 exact one-shell J method was generalized from k=2,3 to **k=4**
and validated against the Round 27 exact J/M2 matrices.

* `k=4`, `[1,s,s^2]`: all 9 J entries match the exact Round 27 reference;
* `k=4` `J(1,1) = 6084275149/1875000000000000`;
* `k=4` `M2 = k J` (with `c1=0, c2=0`) matches the reference;
* k=2 and k=3 are retained and still match Round 27 exactly;
* general degree<=2 coefficient bilinear combinations are also checked.

The comparison is exact `Fraction` equality.  The J path uses the accepted
one-shell active-pattern formula and analytic integration of the last
coordinate; it does not import or call the Round 27 rational-polytope
triangulation.

Only `tmp/round33/tool/` was written.  No public docs or earlier modules
were modified.  K-terminal / `c2!=0` remains unimplemented.

## General active-pattern reduction

For final one-shell parameters write

```
delta=7/250, a1=521/2000,
B1=B2=3/20, B3=B4=17/100.
```

Let `s=(s_1,...,s_{k-1})` be the shared coordinates and

```
r      = #{i: s_i > delta},
SA     = sum of active s_i,
S      = sum_i s_i,
H_p(S,U) = integral_0^U (S+u)^p du,     p=0,1,2.
```

The accepted one-shell active-pattern formula allows the last coordinate
`u` in the union of

```
alpha=0: u in [0,min(delta,a1-S)]        if SA <= B_r,
alpha=1: u in [delta,min(a1-S,B_{r+1}-SA)].
```

This is the reduction used here: the two B-caps from Definition 1 are
inserted in the alpha=0/alpha=1 endpoints.  It is the same calculation as
the Round 30 verifier-accepted formulas (1.3)-(1.4), not the p.33 Tbs cap.

### k=4 specialisation used

For k=4 the three shared coordinates give r=0,1,2,3 and the final
parameters make all `min` branches explicit:

```
r=0:  A_p(S)=H_p(S,B1)                                on all 3 coords <=delta
      weight C(3,0)=1.

r=1:  A_p=H_p(S,B1-SA)   for SA <= B1-delta,
      A_p=H_p(S,delta)   for B1-delta < SA <= B1,
      A_p=0              otherwise;                 weight C(3,1)=3.

r=2:  A_p=H_p(S,B3-SA)   for SA <= B3-delta,
      A_p=H_p(S,delta)   for B3-delta < SA <= B2,
      A_p=0              otherwise;                 weight C(3,2)=3.

r=3:  A_p=H_p(S,B4-SA)   for SA <= B4-delta,
      A_p=H_p(S,delta)   for B4-delta < SA <= B3,
      A_p=0              otherwise;                 weight C(3,3)=1.
```

(`B1-delta=61/500`, `B3-delta=71/500`.)  The inequalities follow from
`a1-S>delta` and `a1-S>B_{r+1}-SA` on the relevant ranges for k=4; these
conditions were checked in the construction.

For the integration over the shared coordinates we use the exact aggregate
variables:

* r=0: three small `w_i in [0,delta]`;
* r=1: one shifted active `z=s_i-delta>=0` and two small `w`;
* r=2: sum `Z` of two shifted active coordinates has cross-section `Z`,
  plus one small `w`;
* r=3: sum `Z` of three shifted active coordinates has cross-section
  `Z^2/2`.

The piecewise breakpoints for Z are the corresponding `SA` breakpoints after
substituting `SA=r*delta+Z`.  Each integral reduces to a polynomial integral
over a rectangle or over `Z` with the cross-section measure.  SymPy is used
for exact polynomial integration and rational simplification only.

The general formula for r=0..k-1, alpha,beta and both caps is the same
endpoint expression; k=4 demonstrates its nontrivial r=1,2,3 cases and
multiplicities.  (k=5 was not needed for this round; its additional r=4 and
more borderline `min` branches were not implemented.)

## Tests actually run

```powershell
python tmp/round33/tool/selftest_one_shell_j.py
```

Exit code `0`; elapsed `33.75s`; output:

```
PASS k=2: J11=468719/375000000, all 9 J entries and M2 equal Round27; one-shell 0.437s
PASS k=3: J11=9947101/150000000000, all 9 J entries and M2 equal Round27; one-shell 1.758s
PASS k=4: J11=6084275149/1875000000000000, all 9 J entries and M2 match the stored Round27 exact reference; one-shell 4.571s
PASS general degree<=2 G,H bilinear checks for k=2,3,4
PASS one_shell_j.py has no Round27 triangulation import
ALL ROUND 33 ONE-SHELL J/M2 TESTS PASSED
```

### k=4 reference provenance

The k=4 Round27 reference was generated once by running Round 27
`hybrid_m2.j_gram` with the final support and basis `[1,s,s^2]`; the run took
about 159 seconds.  The exact 3x3 matrix is stored in
`round27_k4_reference.json`.  The selftest compares to that stored matrix
(it does not recompute the 159-second triangulation).  k=2,3 are compared
directly to Round 27 in the same run.

## What is not done, and k=49 complexity

* k=5 is not implemented; k=4 already meets the requested at-least-four
  small-k validation.
* The present piecewise reduction relies on the k=4 endpoint inequalities
  and cross-section dimensions (r<=3).  It is not a k=49 algorithm.  For
  k=49 the final caps still restrict the nonzero active types to
  `r<=6`: there are `25` canonical `(r,alpha,beta)` types and
  `4*sum_{r=0}^5 C(48,r)+C(48,6)=19,972,940` coordinate patterns after the
  binomial multiplicities.
* The state estimates remain: Round 28 D=19 ordered paired states
  `3,987,755` (unordered-last-pair `2,210,346`), prover `(lambda,b)` target
  `785,350`, and about `2.26e9` `(m,i)` rational entries in the full C/D
  table.  Round 29 measured one k=49 C array at m=35 in `0.6-1.3 s`.
* No k=49 J/M2, B19 matrix, eigenvector or H1 result is computed or
  claimed.
* K-terminal `c2!=0` is not implemented; the final route has `c2=0` and
  `M2=k(1-c1)J`.

## Files

* `one_shell_j.py` -- exact k=2,3,4 one-shell J for `[1,s,s^2]`, quadratic
  coefficient bilinear form and `M2` with `c2=0`.
* `selftest_one_shell_j.py` -- exact checks described above.
* `round27_k4_reference.json` -- exact k=4 Round27 comparison matrix and
  provenance.
* `selftest_output.txt`, `selftest_results.json` -- actual outputs.
* `report.md` -- this report.
