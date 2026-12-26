# Round 26 verifier audit — clipped-simplex exact integration and M1 Gram backend

**Auditor:** independent verifier. **Date:** 2026-12-25.
**Files audited (SHA256):**

```
FEE5B81B817998E565532C5C60E93495A57133628DD734EE0979AA8423AF5276  tmp/round26/tool/clipped_simplex_gram.py
CE8E37EDE687A4B9C53E4C098106A456FE1F829AA9F8B0643704B1EE3F1EF7F6  tmp/round26/tool/selftest_clipped_simplex.py
E9D1280E170AD4137A0253959CE8338A3F9C9B533962A0B5CDD8AF8C5AA15322  tmp/round26/tool/report.md
FB02C743E44340B09D040DBFEB09B6488DC03F17E6E1BE3B5D848EAA24A7D294  tmp/round26/tool/selftest_results.json
```

Wrote only under `tmp/round26/verifier/`.

## Verdict

**ACCEPT** for the implemented **M1/clipped-simplex exact integration backend**
as a small-k/fixed-active-set reference tool, and for the report's stated
scope. The active-set + inclusion-exclusion formula matches Stadlmann's
Definition 1 support, the exact kernel is right, the selftest passes, and the
reported k=2..5 final-cell Gram matrices and volumes reproduce by independent
exact calculation.

**Scope is correctly limited and everything I found is correctly labelled:**
this is not a k=49 computation, not an M2/J/K computation, and no rational
k=49 certificate is claimed. The report explicitly says all of this. There is
no finding of M1 being passed off as M2.

---

## 1. Source definition checked

Stadlmann arXiv:2608.31126v1, Definition 1:

```
T_k(delta,A,B,epsilon) = union over j of
  { t in [0,1]^k :
    sum_i t_i in [A_{j-1}+epsilon, A_j+epsilon),
    sum_{i in I} t_i <= B_{j,|I|} for I={i : t_i > delta} }.
```

Section 5.1 defines the M1 matrix exactly as

```
(M1)_{i,j} = integral_{T_k} G_i(t) G_j(t) dt.
```

That is precisely the single-cell/single-point integral implemented by
`gram_matrix`; it is **not** the M2 marginal `J` or the K term (which involve
two copies of the last coordinate, a max-condition on the first k-1
coordinates, and sums over `(m,m')`). The final fixture parameters also match
`tmp/round26/sieve/interface_fixture.json`: `delta=7/250`,
`A0+epsilon=0`, `A1+epsilon=521/2000`, `B1=B2=3/20`, `B_m=17/100 (m>=3)`.
`stadlmann_final_cell(49)` constructs exactly this object and is not passed to
the exponential integration routine.

---

## 2. Active-set + inclusion-exclusion formula check

For a cell with total interval `[L,H)`, threshold `delta` and caps `B_m`, fix
the active set `I={i:t_i>delta}`. Put

```
t_i = delta + u_i (i in I), u_i >= 0
t_j = v_j         (j not in I), 0 <= v_j <= delta.
```

The cap becomes `sum_{i in I} u_i <= C_m := B_m - m delta`; the total-sum
condition is shifted by `m delta`. For the small coordinates the code uses

```
1_{0<=v<=delta} = 1_{v>=0} - 1_{v>=delta}
```

over all subsets `J` of the small coordinates. For `j in J`, `v_j=delta+w_j`
(`w_j>=0`) gives sign `(-1)^|J|`, a factor `(delta+w_j)^{e_j}` for shifted
exponents, and shifts the total by `|J| delta`. Thus each term is
nonnegative-variable monomials over

```
sum u + sum w <= T := H - (m+|J|)delta,     sum u <= C_m.
```

I checked this algebra line-by-line against `_fixed_active_monomial`: the
signs, shifts, active/small exponent expansions and lower/upper slab
subtractions are all correct. Boundaries (`t_i=delta`, `t_i>delta` vs `>=`,
half-open total endpoint) are measure zero and do not affect the integral.
The condition `t_i<=1` is automatic here because the total upper bound is
`521/2000<1`; for general cells allowed by the class too, total<=1 implies
each `t_i<=1`. No constraint is omitted.

The remaining kernel used by `_cumulative_capped` is correct:

* `m=0`: ordinary Dirichlet integral `prod(b!)/(B+n)! T^(B+n)`;
* `n=0`: `prod(a!)/(A+m)! * min(T,C)_+^(A+m)`;
* `m,n>0, C>=T` (or no cap): full simplex Dirichlet integral;
* `m,n>0, 0<C<T`: with `P=A+m-1`, `Q=B+n`,
  `int_0^C rho^P (T-rho)^Q d rho` expanded by the finite binomial theorem,
  giving exactly the code's sum and prefactor `prod(a! b!)/((A+m-1)!(B+n)!)`;
* zero for `T<=0` or `C<=0`.

I also verified the kernel/expanded integration numerically and exactly on
small instances (see below), so this is not merely a reading of the code.

---

## 3. Independent checks performed

### 3.1 Selftest

`python tmp/round26/tool/selftest_clipped_simplex.py` exited 0 and printed
`ALL CLIPPED-SIMPLEX GRAM TESTS PASSED`:

* 52 monomials of degree<=2 for each k=2..5 recover the full Dirichlet integral
  through the active-set partition;
* 52 monomials reproduce the truncated-simplex slab formula;
* cap-limited k=2 volume `9/200`, with the four active blocks
  `1/100, 3/200, 3/200, 1/200`;
* QMC Sobol cross-check: 24 values, max abs error `5.520e-06 < 2e-5`;
* fixed-size active-set symmetry; adjacent-cell additivity k=2,3,4;
* final-parameter k=2..5 M1 Gram matrices symmetric with positive exact LDL
  pivots and exact Cauchy-Schwarz;
* final k=49 cell object parameters match the fixture (no integration done).

The rerun's elapsed time was 37.0 s (the original log: 27.4 s; timing only).
The selftest writes its own `selftest_results.json` timing field when rerun;
all deterministic fields were identical to the saved result (I verified this
fieldwise and restored the original elapsed value). No source file changed.

### 3.2 k=2 final-cell Gram — direct exact geometric integration

`tmp/round26/verifier/independent_k2_gram.py` uses SymPy exact integration
only, splitting the k=2 final cell directly into its three symmetric region
types:

* active set empty: square `[0,delta]^2`;
* one active: `[delta,B1] x [0,delta]` (two orientations);
* both active: `t1,t2>=delta, t1+t2<=B2`.

It computes all 16 entries of the 4x4 Gram matrix for `[1, s, s^2, p2]` and
**all 16 equal the stored selftest JSON exactly**. The first row is

```
G[0] = [ 6017/500000,
         468719/375000000,
         109875107/750000000000,
         37586089/375000000000 ].
```

For example `G[1][1]=109875107/750000000000=G[0][2]` and
`G[1][3]=2966361317/234375000000000` both match.

### 3.3 Final-cell volumes — independent exact calculation

`independent_volumes.py` independently evaluates the volume by active-set size
and inclusion-exclusion over small coordinates (with my own Dirichlet/
incomplete-Beta kernel). It reproduces all four reported values exactly:

```
k=2: 6017/500000
k=3: 589513/750000000
k=4: 4445407/100000000000
k=5: 1735156572941/768000000000000000
```

For k=2 the geometry can be checked by hand:
`delta^2 + 2(B1-delta)delta + (B2-2delta)^2/2
= 49/62500 + 2*427/125000 + 2209/500000 = 6017/500000`.
For the selftest cap-limited k=2 cell (`delta=1/10`, caps
`B1=1/4,B2=3/10`) the corresponding three region volumes are
`1/100, 3/200, 1/200` (total `9/200`), also matching the log.

### 3.4 Independent generic exact final-cell Gram check

`independent_final_gram_generic.py` reimplements from scratch the active-set /
inclusion-exclusion expansion for arbitrary monomials and the generic
`Phi(a,b;T;C)` kernel (four cases above), and computes the `[1,s,s^2,p2]`
Gram matrices for the final cell at k=2..5. **All 4x4 entries for all four k
match the selftest JSON exactly** (and hence the reported volumes too). This
checks the capped case and nontrivial exponents, not only the no-cap/slab
tests.

### 3.5 QMC scope

I use the selftest's QMC only as an additional sanity check; the conclusions
above are exact Fraction identities, not QMC tolerances. The report correctly
calls QMC only a sanity check.

---

## 4. M1 vs M2 and k=49 claims — explicitly checked

* `gram_matrix(weights,cells,k)` computes
  `G[i][j]=integral_T weight_i*weight_j` on one cell/union of cells: this is
  **M1** by Section 5.1. The implementation never constructs the paired
  marginal `J`, the `(m,m')` sums, `K`, or `M2=k(1-c1)J-kc2K`.
* `report.md` §"Not covered: M2 and J" explicitly states this and that
  `gram_matrix` must not be passed off as M2. The tests use only a degree-2
  basis, not the paper's B19 k=49 basis, and no k=49 M1/M2 matrix or
  rational eigenvector certificate is built. `selftest` only checks that the
  k=49 **cell object** can be constructed exactly.
* No claim of a new k=49 certificate or new H1 bound appears. The report says
  the exponential `2^k` active-set enumeration is a small-k reference, not a
  practical k=49 algorithm, and that the B19 basis, M2/J/K, distribution
  inputs and proposition checks are missing. This is accurate.
* All results in `selftest_results.json` are labelled as M1 Gram values or
  small-k cell volumes, not M2. No mislabelling was found.

---

## 5. Caveats (non-blocking, mostly restated by the report)

1. The backend is exponential in k (all active sets and inclusion-exclusion
   masks). It is valid as a reference for small k only; the k=49 cell object
   existing does not mean the k=49 integrals were computed or are feasible.
2. This is M1 only. M2/J/K, the actual B19 k=49 basis, the required
   distribution inputs and the Proposition-3 cover checks remain missing; no
   new prime-gap/H1 claim follows.
3. `integrate_polynomial` sums a supplied list of cells without checking that
   they are disjoint; the interface contract uses adjacent total-sum cells.
   Calling code is responsible for non-overlap (as in the tests).
4. Missing caps are treated as "no cap"; the class does not enforce
   Definition 1's monotonicity conditions `delta<B_{j,m}<=B_{j,m+1}<=B_{j,m}+delta`.
   That is acceptable for a general integration backend, and the final cells
   used in the tests satisfy the conditions; invalid caps would simply
   describe a different region.
5. The report's "max QMC error `5.520e-06`" and LDL/Cauchy-Schwarz checks are
   property tests, not proof of k=49 accuracy; the exact tests are the
   authoritative part.

---

## 6. Reproduce

```powershell
python tmp/round26/verifier/independent_k2_gram.py
python tmp/round26/verifier/independent_volumes.py
python tmp/round26/verifier/independent_final_gram_generic.py
```

Evidence: `independent_k2_gram_output.txt`,
`independent_final_gram_generic_output.txt` (all matrix matches),
`independent_volumes_output.txt`, `selftest_rerun_output.txt`,
`selftest_results_after_rerun.json` (copy of the rerun result before the
timing field was restored).

## Bottom line

**ACCEPT.** The clipped-simplex active-set + inclusion-exclusion exact backend
correctly integrates the Definition 1 region for the tested small-k cells;
its M1 Gram matrices and final-cell volumes reproduce independently by exact
rational arithmetic for k=2..5; M1, M2 and k=49 are not confused, and the
report's scope/no-record caveats are appropriate.
