# Round 27: exact paired-marginal J/M2 backend for the hybrid support

## Scope and outcome

This directory implements the `J`/`M2` paired-marginal layer of Stadlmann's
hybrid-support sieve (arXiv:2608.31126v1, Definition 5 and Section 5),
built on the exact Round 26 clipped-simplex `M1` backend.

It is implemented and strictly checked for `k=2,3` with the small basis
`[1, s, s^2]`, where `s=sum_i t_i`.  The checks include:

* exact agreement with the ordinary simplex `J` at `epsilon=0`;
* the exact difference from the ordinary simplex for `epsilon>0`;
* a cap-enabled J calculation checked against independent Sobol/QMC;
* exact positive-definite J Gram matrices for the final-parameter one-cell
  support restricted to k=2,3;
* exact `M2=k(1-c1)J` for `c2=0` and explicit refusal for `c2!=0`.

The distinction is maintained throughout: `M1` is the full-dimensional
`integral_T G_i G_j` from Round 26; `J` is the two-layer paired marginal;
`M2=k(1-c1)J-kc2K` is the Section 5 matrix.  This work does **not** build
M1/M2 for k=49, the B19 basis, any eigenvector certificate, or any
distribution input.  No public docs were modified.

## Definitions encoded

For a support `T_k(delta,A,B,epsilon)` with cells indexed by `j=1,...,n`,
the Definition 5 paired marginal is

```
J(F) = sum_{m=1}^n sum_{m'=1}^n integral over

    s := t_1 + ... + t_{k-1} <= max{A_m - epsilon, A_{m'} - epsilon},
    s + t_k   in [A_{m-1}+epsilon, A_m+epsilon),
    s + t'_k  in [A_{m'-1}+epsilon, A_{m'}+epsilon),

    F(t_1,...,t_{k-1},t_k) F(t_1,...,t_{k-1},t'_k)
    dt_1 ... dt_{k-1} dt_k dt'_k.
```

In addition, each point of a layer must belong to its support cell: with
`I = {i : t_i > delta}` (and similarly `I'` for the primed layer), the
corresponding caps

```
sum_{i in I} t_i <= B_{m,|I|},
sum_{i in I'} t_i <= B_{m',|I'|}
```

hold.  These cap conditions were implicit in Definition 5 through
`supp F subset T_k`; the backend makes them explicit.

For the final one-layer parameters there is one cell and one pair
`(m,m')=(1,1)`, but the implementation also stores the full `A` array and
supports general cell pairs.

### Active-set partition used by the code

For the pair `(m,m')` use variables

```
(x_1,...,x_{k-1}, t, t') = (t_1,...,t_{k-1}, t_k, t'_k).
```

The paired domain is partitioned, up to boundary faces of measure zero, by

* an active set `A_base subset {1,...,k-1}` of the shared base coordinates;
* a bit `l` indicating `t > delta`;
* a bit `l'` indicating `t' > delta`.

The first layer active set is `A_base union ({t} if l=1)`, and the second is
`A_base union ({t'} if l'=1)`.  For each such pattern every constraint is a
rational linear inequality in `k+1` variables:

* box bounds `0 <= x_i,t,t' <= 1`;
* `sum x <= max{A_m-epsilon,A_{m'}-epsilon}`;
* the two total-sum band intervals;
* `x_i >= delta` or `x_i <= delta` on active/inactive base coordinates, and
* `t >= delta`/`t <= delta`, `t' >= delta`/`t' <= delta`;
* the two active-set cap inequalities.

For k=2,3 the resulting domains are three- or four-dimensional rational
polytopes.

### Exact integration method

For each active-set pattern:

1. enumerate every vertex of the rational inequality system using exact
   `Fraction` Gaussian elimination and feasibility checks;
2. use SciPy/Delaunay only to choose the simplex incidences of a
   triangulation of the convex hull of those vertices;
3. integrate each polynomial over each simplex with exact Fraction
   arithmetic via the barycentric formula

```
integral_{standard d-simplex} lambda_1^a1 ... lambda_d^ad dlambda
    = prod_i a_i! / (d + |a|)! ,
```

multiplied by the exact absolute simplex Jacobian determinant.

The triangulation-incidence step uses floating-point Qhull coordinates; the
vertices, polynomial coefficients, determinants, simplex integrals and
sums are all exact Fractions after that combinatorial step.  This is not a
formal proof of the triangulation itself, but the resulting integrals are
checked below against independent exact standard-simplex formulas and
against independent QMC values.

The module also exposes the Round 26 `M1` routine as `m1_gram`; it is not
implemented by the Round 27 polytope code.

## Formula for M2 and the K-terminal

The Section 5 matrix identity is

```
M2 = k(1-c1) J - k c2 K.
```

For every tested case with `c2=0`,

```
m2_matrix(weights,support,c1,c2=0)
  = k(1-c1) * j_gram(weights,support)
```

was checked exactly, including a nontrivial `c1=1/3` case.

The K term cannot be encoded without an additional convention from the
printed definition.  In Definition 5, page 4 of the paper (included here as
the local rendering `pdf_page4.png`), the displayed K integral has

```
K(F) = sum_{m,m'} integral over
    s > max{A_m-epsilon, A_{m'}-epsilon},
    s+t_k in [A_{m-1}+epsilon,A_m+epsilon),
    s+t'_k in [A_{m'-1}+epsilon,A_{m'}+epsilon)
    F(t_1,...,t_k)^2 dt_1 ... dt_k.
```

There is a `t'_k` in the constraint but no `dt'_k` in the measure, and the
integrand is independent of `t'_k`.  As printed, K is therefore not a
well-defined integral without an extra convention.  The backend does **not**
silently treat it as zero: `m2_matrix(..., c2!=0)` raises
`NotImplementedError`.  The final route has `c1=c2=0`, so `K` drops out
there and `M2=kJ`; this is only a conditional algebraic reduction, not an
implementation of K.

## Tests actually run

Command:

```powershell
python tmp/round27/tool/selftest_hybrid_m2.py
```

Exit code `0`; elapsed about `67.1 s`.  Full output is in
`selftest_output.txt`; matrices, differences, pivots and QMC rows are in
`selftest_results.json`.

### 1. Degenerate ordinary simplex (`epsilon=0`, no caps)

For k=2,3 take `delta=1/7`, `A=(0,2/5)`, one cell, no caps.  Then
`T_k=(2/5) Delta_k` and `max{A_1}=2/5` is nonbinding.  Using basis
`[1,s,s^2]`:

* `m1_gram` equals the exact Round 17 scaled `M1` after the change
  `s^2=2m_(1,1)+m_(2)`;
* `j_gram` equals the exact Round 17 scaled `J` in the same basis;
* `m2_matrix(c1=0,c2=0)` equals `k J`;
* for the rational vector `c=(1,1,1)`, the exact ratio equals
  `k (c^T J c)/(c^T I c)`:

```
k=2:  183836/360885
k=3:  6451/11300
```

These are equality identities, not approximations.

### 2. `epsilon>0`: exact difference from the ordinary simplex

Take `H=2/5`, `epsilon=1/100`, `A=(-epsilon,H-epsilon)`, one cell, no caps,
and `delta=1/10`.  The support is still `H Delta_k`, but the `J` domain has
the extra boundary `s <= H-2 epsilon=19/50` from Definition 5.

The constant entry equals the closed form

```
k=2:
    J(1) = (H^3-(H-2eps)^3)/3 = 7999/375000
k=3:
    J(1) = H^2 L^2/2 - 2 H L^3/3 + L^4/4 = 159923/75000000,
    L=H-2eps.
```

The exact difference matrices `J_shifted - J_ordinary` for `[1,s,s^2]` are
nonzero and negative entrywise; they are recorded in `selftest_results.json`
under `epsilon_shifted_simplex`.  Selected constant-entry differences are

```
k=2: 7999/375000 - 8/375 = -1/375000
k=3: 159923/75000000 - 4/1875 = -77/75000000.
```

Thus `epsilon=0` is exactly the ordinary simplex formula, while `epsilon>0`
has a genuine extra base-sum truncation.

### 3. Cap-enabled J check

Take `delta=1/10`, `epsilon=0`, one cell `[0,2/5)`,
`B_1=1/4`, `B_2=3/10`, `B_3=...=2/5` for k=2,3.  For the same three basis
weights, all 18 J entries (both triangular directions for the two k values)
were compared with an independent Sobol/QMC estimator (2^18 points, fixed
seed).  The maximum absolute error was `1.628e-06` against a declared
tolerance `1e-5`; this check exercises the active-set caps, which the no-cap
degeneracy tests cannot test.

### 4. Final-parameter one-cell support

For `stadlmann_final_support(k)` restricted to k=2,3 (same final delta,
epsilon, A and B rules as k=49), the 3x3 J Gram matrix in `[1,s,s^2]` was
computed exactly.  It is symmetric and has all exact rational LDL pivots
strictly positive.  `M2=kJ` at `c1=c2=0` was checked.  The full J matrices
and pivots are in `selftest_results.json`.

### 5. Multi-cell J sum

At k=2, delta=1/7, epsilon=0, no caps, splitting `[0,2/5)` into
`[0,1/5)` and `[1/5,2/5)` gave exactly the same J matrix for `[1,s,s^2]`
as the single merged cell.  This checks the `(m,m')` cell-pair sum in the
paired marginal.

## What remains for k=49

1. **k=49 DP.**  The current J calculation enumerates active sets and builds
   a rational polytope in `k+1` dimensions.  Its vertex enumeration and
   triangulation are not viable for k=49.  A k=49 implementation needs the
   Section 5.2 recursion/dynamic program over the `C_{m,i}` and `D_{m,i}`
   coefficients (and a stable way to sum the `(m,m')` cell pairs).
2. **B19 basis and M1/M2 assembly.**  The tests use degree<=2 weights.
   The paper's k=49 basis is `B19={p(t)^2(1-s)^b: 2deg(p)+b<=19}`.  Its exact
   expansion, M1 and M2 matrices, and rational eigenvector certificate are
   not built here.
3. **K.**  Not encoded, for the ambiguity above.  The final route only needs
   `c2=0`, but the general M2 interface is incomplete without K.
4. **Analytic inputs.**  The new smooth-moduli distribution theorem and the
   Proposition 3 cover checks are outside this finite algebra/geometry
   backend.

No M2 value or inequality at k=49, and no H1 bound, is claimed.

## Files

* `hybrid_m2.py` -- Support data, active-set J/M2 construction, and public
  API (`j_gram`, `m2_matrix`, `m1_gram`, `make_hybrid_support`,
  `stadlmann_final_support`).
* `polytope_triangulation.py` -- exact rational vertex enumeration,
  triangulation incidence, and exact simplex integration.
* `selftest_hybrid_m2.py` -- self-tests.
* `selftest_output.txt` -- actual output.
* `selftest_results.json` -- exact matrices, ratios, differences, pivots and
  QMC rows.
* `pdf_page4.png` -- local rendering of Definition 5 used to check the
  K-term ambiguity.
* `report.md` -- this report.
