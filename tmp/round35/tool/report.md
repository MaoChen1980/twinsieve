# Round 35: runnable 4D U-cap angular-kernel prototype

## Outcome

A standalone exact prototype of the Round 33 prover's 4D U-cap angular
formula is implemented and run.  It uses no Round 27 triangulation import
or engine: vertices are enumerated by exact rational linear-system solving,
SciPy Delaunay supplies simplex incidence only, and all determinants and
monomial integrals are `Fraction`.

The new path reproduces the previously established exact/candidate results:

* full k=2 `[1,s,s^2]` J matrix: 9/9 entries exact;
* full k=3 `[1,s,s^2]` J matrix: 9/9 entries exact;
* selected k=4 entries `(0,0),(0,1),(1,1),(0,2)`: exact against the stored
  Round 27/33 reference;
* selected k=5 entries `(0,0),(0,1),(0,2)`: exact against the Round 34
  rational candidate matrix.

The terms are aggregated by the four total exponents `(A,B,p,q)` (U-power,
V-power, x-power, y-power) before applying the angular kernel.  The kernel
is cached by the complete pattern parameter set plus `(A,B,p,q)`.

Only `tmp/round35/tool/` was written; public docs and earlier modules were
not modified.

## Implemented formula

After the accepted active-pattern split and shift/box-inclusion-exclusion,
the shared `z` variables enter only through

```
U = sum_{i=1}^r z_i,       V = sum_{i=r+1}^{k-1} z_i,       Z=U+V.
```

For a weight \((S+u)^p\), after the shifts

```
S+u = q1*delta + U + V + x,
```

with analogous `q2*delta+U+V+y` for the second layer.  Expanding the product
in `(U,V,x,y)` gives terms \(U^A V^B x^p y^q\).  The angular Dirichlet
identity replaces each term by

```
1/((r-1)!(s-1)!)
  * integral_{R_{r,s}^{alpha,beta}}
      U^(A+r-1) V^(B+s-1) x^p y^q dU dV dx dy
```

for r,s>0.  Boundary r=0 or s=0 is handled by the dimension-3 versions of
the same kernel with U=0 or V=0 (and the corresponding radial factors
omitted).  Thus only four totals `(A,B,p,q)` are needed per fixed pattern.

The polytope inequalities are exactly the Round 33 prover (2.3):

```
L1 <= Z+x <= H1,
L2 <= Z+y <= H2,
Z <= M0,
U+alpha*x <= C1,
U+beta*y <= C2,
U,V,x,y >= 0,
```

with `L_i = -q_i*delta`, `H_i = a1-q_i*delta`,
`M0 = M-(r+j)*delta`, `C_i = B_{r+i_flag}-(r+i_flag)*delta`.

### Exact standalone kernel

`ucap_kernel_4d.py`:

1. builds the rational inequalities in d=3 or4 variables;
2. enumerates vertices by taking every d-subset of boundary hyperplanes,
   solving exactly with Gaussian elimination over `Fraction`, and filtering
   by all inequalities;
3. uses SciPy `Delaunay` only for simplex incidence;
4. integrates each monomial over each simplex by affine substitution into
   barycentric coordinates and the exact Dirichlet formula
   \(\prod e_i!/(d+\sum e_i)!\).

Two prototype bugs were found and fixed during validation: the
nonnegativity rows initially had the wrong sign, and the simplex
integration initially used one fixed Dirichlet denominator for all terms
of the substituted polynomial instead of a per-term denominator.  The unit
cube monomial checks and all reported J checks pass after those fixes.

## Tests actually run

```powershell
python tmp/round35/tool/selftest_ucap.py
python tmp/round35/tool/state_counts_ucap.py
```

`selftest_ucap.py` exit code `0`; elapsed **207.36 s**; output:

```
PASS full k=2 [1,s,s^2]: 9/9 exact; 10.694s; kernel misses=729, hits=1395
PASS full k=3 [1,s,s^2]: 9/9 exact; 85.846s; kernel misses=2052, hits=3708
PASS k=4 entry (0,0): exact; 3.250s; cumulative kernel misses=90
PASS k=4 entry (0,1): exact; 10.160s; cumulative kernel misses=315
PASS k=4 entry (1,1): exact; 32.511s; cumulative kernel misses=942
PASS k=4 entry (0,2): exact; 4.260s; cumulative kernel misses=1032
PASS k=5 entry (0,0): candidate exact match; 6.030s; cumulative kernel misses=135
PASS k=5 entry (0,1): candidate exact match; 19.387s; cumulative kernel misses=486
PASS k=5 entry (0,2): candidate exact match; 32.591s; cumulative kernel misses=1134
PASS new U-cap modules do not import Round27 triangulation/engine
ALL ROUND 35 4D U-CAP PROTOTYPE TESTS PASSED
```

The k=2/k=3 comparisons are against the accepted exact one_shell_j path;
k=4 against the stored exact Round 27 reference; k=5 against the Round 34
rational candidate (the k=5 Round 27 exact run itself previously timed out
at about 61 minutes).

The new path is slower than the Round 32-34 piecewise path at these small
k (10.7 s vs sub-second for k=2, 85.8 s vs 1.8 s for k=3), which is
expected for a 4D kernel prototype in Python.  It does, however, validate
the angular compression and provide timings/states for extrapolation.

## k=49 state counts and feasibility

`state_counts_ucap.py` reproduced the Round 33 prover numbers:

```
legal shifted IE patterns: 363
D=19: (A,B,p,q) states = 111,930; worst pattern*state = 40,630,590
D=21: (A,B,p,q) states = 163,185; worst pattern*state = 59,236,155
```

In this prototype the observed kernel speed is:

* k=2 full: 729 misses / 10.69 s -> about 14.7 ms per new kernel;
* k=3 full: 2052 misses / 85.85 s -> about 41.8 ms per new kernel;
* k=4/k=5 selected entries: roughly 30-45 ms per new kernel.

At tens of milliseconds per new kernel, the worst-case 40.6M (D=19) or
59.2M (D=21) pattern-state evaluations correspond to roughly
**10-30 single-core CPU-days** even before full coefficient aggregation and
cache memory.  A Python dict with millions of large `Fraction` values also
becomes memory-infeasible.  This is therefore a working prototype but not
a runnable k=49 backend; it needs either the faster symbolic segmentation
route or a compiled/batched implementation.  These are extrapolations from
small-k timings, not an actual k=49 run.

No k=49 J/M2, B19 matrix, eigenvector or H1 certificate is claimed.  K and
`c2!=0` remain unimplemented.

## Files

* `ucap_kernel_4d.py` -- standalone exact vertex/simplex kernel.
* `one_shell_ucap.py` -- accepted-pattern shift/IE assembly aggregated by
  `(A,B,p,q)`, `j_ucap(k,p,q)` and `j_gram_ucap(k)`.
* `selftest_ucap.py`, `selftest_output.txt`, `selftest_results.json` --
  exact comparisons and timings.
* `state_counts_ucap.py`, `state_counts_output.txt` -- k=49 state counts.
* `report.md` -- this report.
