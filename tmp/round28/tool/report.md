# Round 28: symmetric partition-state compression for the J/M2 backend

## Scope and outcome

This round implements a **symmetric partition-state layer** on top of the
Round 27 exact J/M2 backend.  It projects arbitrary symmetric polynomials to
the monomial-symmetric basis and evaluates the paired J integrals through a
memoized table indexed by

```
(lambda, r, s)
```

where `lambda` is the partition of the shared base exponents and `r,s` are
the exponents of the two last coordinates.  The active base set is compressed
to one canonical set for each size, with a binomial multiplicity `C(k-1,a)`.

The layer exactly reproduces Round 27 J and M2 for k=2,3 in the tested cases.
It is a real symmetry compression of the polynomial side and of the active
base patterns.  It is **not yet the Section 5.2 C/D coefficient recurrence**:
each partition-state value still bottoms out in the Round 27 rational-polytope
integrator.  Consequently it does not make k=49 practical, and no k=49 number
is computed or claimed here.

Only `tmp/round28/tool/` was written; public docs and the earlier Round 26/27
modules were not modified.

## Reading used

* `tmp/round27/prover/hybrid_M2_formulas.md` (exact Definition 5 J/M2,
  active-set caps, state-space warnings);
* Stadlmann arXiv:2608.31126v1, Section 5.1--5.2 and Definition 5 (the
  recurrence page is rendered locally as `pdf_page32.png`);
* the actual Round 26 M1 and Round 27 J/M2 implementations as reference.

The paper's Section 5.2 target is the coefficient recursion for
`T_s(k)`, `T_b(k)`, and the mixed `T_{b,s}` block, with states that can
ultimately be compressed to `(lambda,b)`.  The present round implements the
first executable half: symmetric polynomial projection, partition-state
expansion, active-set symmetry, and memoization.  It does not yet eliminate
the geometric integrator/last exponents with the paper's recursion.

## Mathematical compression

Write the `k-1` shared base variables as `x` and the two last variables as
`t,t'`.  A symmetric weight has a monomial-symmetric expansion

```
F(x,t) = sum_lambda c_lambda * m_lambda(x,t).
```

The projection in `symmetric_partition_dp.py` groups every exponent vector by
its sorted partition.  For a partition `lambda` of total degree `d` in
`k-1` base variables,

```
orbit_size(lambda,k-1)
  = (k-1)! / product_over_values v (multiplicity of v in lambda padded with 0).
```

The coefficient of `m_lambda` is the sum of the raw coefficients in that
orbit divided by `orbit_size`.  `expand_symmetric_polynomial` is the inverse
for the small k used in the tests.

For a product of two symmetric weights, one evaluated at `(x,t)` and one at
`(x,t')`, the engine forms

```
F(x,t) G(x,t') = sum_{lambda,r,s} c[lambda,r,s] m_lambda(x) t^r (t')^s.
```

The coefficients are obtained by adding the exponent vectors of the shared
base, sorting the result to a partition, and dividing by the same orbit
size.  This turns all permutations of the shared base exponents into one
state key.

For a state `(lambda,r,s)`, the integral over the paired J domain is computed
once and cached:

```
state_integral(support, lambda, r, s)
 = sum_{cell,cell'} sum_{a=0}^{k-1} binom(k-1,a)
     integral_{active base size a} m_lambda(x) t^r (t')^s .
```

The last integral is evaluated using the Round 27 rational polyhedron for
the canonical active base `{0,...,a-1}` and the last-coordinate flags.  The
`binom(k-1,a)` factor is exact because `m_lambda` and the paired support are
symmetric in the base variables.  Results are memoized by
`(support,lambda,r,s)`.

This is the "partition state DP" implemented here.  It is a compression and
memoization layer, not a new bottom-level recurrence for the state values.

## Interface added

```python
project_symmetric_polynomial(poly, k)
expand_symmetric_polynomial(coeffs, k)
paired_product_expansion(F, G, k)
state_integral(support, lambda, r, s)
j_gram_dp(weights, support)
m2_matrix_dp(weights, support, c1=0, c2=0)
count_partition_states(k, max_degree)
```

It is a drop-in comparison path for Round 27's `j_gram`/`m2_matrix`; M1 is
still supplied by the Round 26 backend (`m1_gram`).  The M2 function retains
the same `c2!=0 -> NotImplementedError` policy as Round 27 because the
K-terminal ambiguity is unchanged.

## Tests actually run

Command:

```powershell
python tmp/round28/tool/selftest_partition_dp.py
```

Exit code `0`; elapsed `46.34 s`; output ended with
`ALL SYMMETRIC PARTITION DP TESTS PASSED`.  Full results are in
`selftest_results.json`.

### Projection and expansion

For k=2,3 and basis `[1,s,s^2]`:

* `expand_symmetric_polynomial(project_symmetric_polynomial(F,k),k)` equals
  F exactly for all three weights;
* reconstructing every paired product from its
  `paired_product_expansion` states equals the direct lifted product
  `F(x,t)G(x,t')` exactly.

### Exact Round 27 reproduction

The DP J and M2 matrices equal the Round 27 matrices entry by entry in all
four cases:

| case | k | basis size | states used | DP seconds | Round27 seconds | J/M2 equal |
|---|---:|---:|---:|---:|---:|---|
| degenerate ordinary simplex | 2 | 3 | 27 | 1.36 | 0.85 | yes |
| degenerate ordinary simplex | 3 | 3 | 38 | 18.04 | 7.33 | yes |
| final-parameter support | 2 | 3 | 27 | 1.27 | 0.51 | yes |
| final-parameter support | 3 | 2 | 9 | 4.04 | 4.41 | yes |

The degenerate supports are `[0,2/5)`, `delta=1/7`, `epsilon=0`, no caps;
the final supports use `stadlmann_final_support(k)`.  The basis is
`[1,s,s^2]` for k=2 and for the k=3 degenerate case; the k=3 final case
uses `[1,s]`.

For each case the DP path also checks:

* `m2_matrix_dp(..., c1=0,c2=0)` equals Round 27's M2 and equals `kJ`;
* `c1=1/3` scales M2 by `k(1-c1)` exactly;
* `c2!=0` raises `NotImplementedError` rather than dropping K.

The DP is not automatically faster than Round 27 at these small sizes (for
example k=3, three weights: 18.04 s vs 7.33 s).  Its purpose here is the
symmetric state compression and the verified expansion, not a small-k speed
claim.

## k=49 state-count estimate

For all states with `|lambda|+r+s <= N` and `len(lambda)<=k-1`:

```
S_ordered(k,N) =
  sum_{lambda: len<=k-1, |lambda|<=N}
     (N-|lambda|+1)(N-|lambda|+2)/2.
```

`count_partition_states(49,2D)` gives:

| D | base partitions | ordered `(lambda,r,s)` | unordered last pair `(r<=s)` |
|---:|---:|---:|---:|
| 19 | 146,785 | 3,987,755 | 2,210,346 |
| 21 | 313,065 | 9,319,806 | 5,140,558 |

The unordered count is the possible reduction if the exact symmetry
`I(lambda,r,s)=I(lambda,s,r)` is exploited; the current implementation stores
ordered states.  These counts are upper bounds over all partitions of
degree `<=2D`, before restricting to the actual products of the paper's B19
basis.

For comparison, the prover's Round 27 count for a tighter paper-target
`(lambda,b)` table is `785,350` at D=19 and `1,751,584` at D=21.  The present
`(lambda,r,s)` table is therefore about 2.8--5.3 times larger than that
target (about 2.8--2.9 times larger after the unordered reduction, or about
5.1--5.3 times larger in the current ordered implementation).  This is
significant but not astronomical as an index set; the hard part is the value
recurrence.

### Memory and time implications

* At D=19 there are at least 2.21M unordered partition states (3.99M in the
  current ordered implementation) before any coefficient expansion.  Even a
  rough Python dict with tuple keys and Fraction values costs hundreds of
  bytes per entry, so this is already an order-0.5--2 GB state table; no
  k=49 table was allocated in this round.
* A value recurrence must replace `state_integral` calling the Round 27
  polytope triangulator.  The latter is dimension `k+1` (50 at k=49), so it
  cannot be used for the 2--4M states.  The state count alone is not a time
  estimate.
* The paper's full `C_{m,i}`/`D_{m,i}` coefficient table would still be much
  larger (the prover's rough full-table count is about 2.26e9 rational
  entries at D=19), and the real B19 product expansion has to be generated.
  This confirms that the missing C/D recurrence and rational coefficient
  representation are the principal blockers, not the partition index alone.

No k=49 J/M2 value, eigenvector, or H1 bound is computed or claimed.

## Remaining blockers

1. **C/D recurrence.**  Derive and implement the Section 5.2 recursion for
   the `T_s(k)`, `T_b(k)` and mixed `T_{b,s}` building blocks, rather than
   evaluating each `(lambda,r,s)` through a 50-dimensional polytope.
2. **Paper-target `(lambda,b)` compression.**  Eliminate the separate last
   exponents or combine them with the slack exponent to reach the prover's
   `(lambda,b)` state count, instead of the larger `(lambda,r,s)` table.
3. **B19 basis expansion / matrices.**  The tests use degree<=2 weights.  The
   actual B19 family and its exact product coefficients are not generated.
4. **K-terminal.**  The Round 27 ambiguity in the printed K formula remains;
   `c2!=0` is not implemented.  The final route has c2=0, so M2=kJ there.
5. **Distribution inputs / Proposition 3.**  Outside this finite algebra
   backend.

## Files

* `symmetric_partition_dp.py` -- symmetric projection, paired-state
  expansion, active-size compression, memoized state integrals and the
  `j_gram_dp`/`m2_matrix_dp` interfaces.
* `selftest_partition_dp.py` -- exact tests and state-count calculation.
* `selftest_output.txt`, `selftest_results.json` -- actual output, matrices
  and k=49 counts.
* `pdf_page32.png` -- local rendering of the Section 5.2 recurrence page.
* `report.md` -- this report.
