# Round 34: one-shell exact J/M2 extended to k=5

## Status

The one-shell exact piecewise J code now computes a rational 3x3 J matrix
for **k=5** on the basis `[1,s,s^2]`.  The new branch handles the k=5
`min(delta,a1-S)` boundary strips for r=0 and r=1 and uses the r=4 caps B4
and B5 separately.

Validation status:

* k=2,3: direct exact Round 27 comparisons still pass;
* k=4: still matches the stored exact Round 27 reference;
* k=5: the exact Round 27 reference run was started and was still running
  after about **61 minutes**; it was stopped.  Therefore k=5 exact alignment
  against Round 27 is **pending**, not claimed;
* k=5 has an independent numerical sanity check: 2^23 scrambled Sobol points
  reproduce all six independent entries of the rational matrix to absolute
  error at most 2.3e-11 (1.478e-7 for J11).
* the k=5 M2 reduction with c1=0 and c1=1/3 (c2=0) satisfies `k(1-c1)J`
  exactly from the computed J; `c2!=0` raises `NotImplementedError`.

Only `tmp/round34/tool/` was written; no public docs or earlier modules
were modified.

## k=5 active-pattern reduction

As in Rounds 32-33, after the accepted active-pattern split and analytic
integration of the last coordinate u:

```
S = sum_{i=1}^4 s_i, SA = sum_{s_i>delta} s_i,
H_p(S,U) = integral_0^U (S+u)^p du,     p=0,1,2.
```

For a canonical active set of size r (multiply by `C(4,r)`), let `m=4-r`
small shared coordinates, total W, so `S=SA+W`.  The allowed u endpoints
give

```
alpha=0: u in [0,min(delta,a1-S)]       if SA <= B_r,
alpha=1: u in [delta,min(a1-S,B_{r+1}-SA)].
```

For r=2,3,4 the k=5 `min` branches collapse to the finite forms below;
for r=0 and r=1 the extreme W boundary requires the explicit corrections
described next.

### Aggregate integration

For r active shared coordinates shifted by delta, put

```
Z = sum_{i=1}^r (s_i-delta),   SA = r*delta + Z.
```

The cross-section of nonnegative shifted active coordinates is
`Z^(r-1)/(r-1)!` (with r=0 treated as no Z variable).  For m small shared
coordinates `w_j in [0,delta]`, with W=sum w_j, the unit-normalised density
of W on the i-th delta-segment is

```
f_m(W) = 1/((m-1)! delta^m)
         * sum_{j=0}^{i} (-1)^j C(m,j) (W-j delta)^(m-1),
W in [i delta,(i+1)delta].
```

The actual box volume element is `delta^m f_m(W) dW`; that factor was
included in the implementation.  All integrations are exact polynomial
integrals (SymPy) and rational simplification.

### Boundary terms needed at k=5

* **r=0 (m=4).**  For W<=a1-B1=`1105/10000`, A_p=H_p(W,B1).  On the tail
  W in (a1-B1,4 delta], the second-layer endpoint is `a1-W`, so
  A_p=H_p(W,a1-W).  The tail is a real nonzero interval at k=5
  (4 delta=`112/1000` > `1105/10000`).
* **r=1 (m=3).**  For `z=s_active-delta` in `[0,B1-2delta]`, A_p is
  `H_p(S,B1-SA)`.  For z in `[B1-2delta,B1-delta]`, the naive endpoint is
  `delta`; where `a1-S<delta` (equivalently `z>a1-5delta` and
  `W>a1-2delta-z`) the true endpoint is `a1-S`, so the implementation
  subtracts the overcount from `H_p(S,delta) H_q(S,delta)` and uses
  `H_p(S,a1-S)H_q(S,a1-S)` there.
* **r=2 (m=2).**  `A_p=H_p(S,B3-SA)` for `SA<=B3-delta`; then
  `H_p(S,delta)` for `B3-delta<SA<=B2`; zero beyond.
* **r=3 (m=1).**  `A_p=H_p(S,B4-SA)` for `SA<=B4-delta`; then
  `H_p(S,delta)` for `B4-delta<SA<=B3`; zero beyond.  (For final
  parameters B3=B4=17/100, but the named caps are kept separate.)
* **r=4 (m=0, B4/B5).**  The first-layer cap uses B4 and the second-layer
  cap uses B5.  The code defines and uses `b4` and `b5` separately; for the
  final parameters both happen to equal `17/100`, but no `b3` alias is
  used.  The resulting A_p pieces are:

  ```
  A_p=H_p(S, b5-SA)   for SA <= b5-delta,
  A_p=H_p(S, delta)   for b5-delta < SA <= b4,
  A_p=0               beyond.
  ```

  In shifted Z coordinates these are `Z in [0,b5-delta-4delta]` and
  `[b5-delta-4delta,b4-4delta]`, with cross-section `Z^3/6`.

The outer multiplicities are `C(4,r) = 1,4,6,4,1`.

## Tests actually run

```powershell
python tmp/round34/tool/selftest_one_shell_j.py
python tmp/round34/tool/qmc_sanity_k5.py
```

Selftest exit code `0`; elapsed `94.42s`; its final line is deliberately
`ROUND 34 k=2,3,4 EXACT TESTS PASSED; k=5 REFERENCE PENDING`:

```
PASS k=2: ... J + M2 equal Round27
PASS k=3: ... J + M2 equal Round27
PASS k=4: ... J and M2(c1=0,1/3;c2=0) match stored Round27 reference
PENDING k=5 exact Round27 reference ... stopped after ~61 minutes
PASS k=5 computed matrix is reproducible and stored
PASS general degree<=2 G,H bilinear checks at k=2,3,4,5
PASS one_shell_j.py has no Round27 triangulation import
```

The k=5 computed matrix is in `computed_k5_j.json`; its J11 is

```
J(1,1) at k=5 = 1135096063349239/7680000000000000000000
               = 1.4779896658193217e-7.
```

QMC sanity (`qmc_sanity_k5.py`, 2^23 scrambled Sobol points, cube
`[0,M]^4` with M=491/2000) gave, for the six independent entries:

| entry | QMC approximation | rational value | abs diff |
|---|---:|---:|---:|
| (0,0) | 1.4782117598183624e-7 | 1.4779896658193217e-7 | 2.221e-11 |
| (0,1) | 2.2973883794829791e-8 | 2.2969988224544275e-8 | 3.896e-12 |
| (0,2) | 3.7326088876265225e-9 | 3.7318880705453622e-9 | 7.208e-13 |
| (1,1) | 3.6363232377788969e-9 | 3.6356398518326220e-9 | 6.834e-13 |
| (1,2) | 5.9939282216704165e-10 | 5.9926618661426106e-10 | 1.266e-13 |
| (2,2) | 9.9982503622079103e-11 | 9.9959019139166413e-11 | 2.348e-14 |

This is strong numerical evidence but **not** an exact proof.  The direct
Round 27 k=5 reference job was started at 00:32:34 and stopped after about
61 minutes of wall time without producing a result; its CPU use was about
3500 seconds when last checked.  That makes the Round 27 triangulation
route clearly much slower at k=5 than the piecewise route (21.1 s for the
computed exact J candidate).

## k=49 complexity (no k=49 run)

The k=5 route adds the uniform-sum density and boundary corrections and
does not extend directly to k=49.  From the Round 33 prover's U-cap
compression:

* final caps leave 25 canonical `(r,alpha,beta)` types;
* the outer IE count reduces to 363 legal patterns after `r+j<=8`;
* each pattern needs four-total kernels `(A,B,p,q)`:
  111,930 at D=19 and 163,185 at D=21;
* worst-case kernel counts are about 40.6 million (D=19) or 59.2 million
  (D=21), still needing a fast exact 4D U-cap integrator and coefficient
  aggregation.

No k=49 J/M2, B19 matrix, eigenvector or H1 result is computed or claimed.
The K-terminal and `c2!=0` remain unimplemented.

## Files

* `one_shell_j.py` -- one-shell exact piecewise J/M2 for k=2,3,4,5.
* `selftest_one_shell_j.py`, `selftest_output.txt`,
  `selftest_results.json` -- exact k=2,3,4 tests and the documented k=5
  pending status.
* `qmc_sanity_k5.py`, `qmc_sanity_output.txt` -- independent numerical
  sanity check only.
* `computed_k5_j.json` -- the computed exact rational k=5 candidate matrix.
* `round27_k4_reference.json` -- stored exact k=4 Round 27 reference.
* `report.md` -- this report.
