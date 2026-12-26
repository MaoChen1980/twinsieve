# Round 26 tools: exact clipped-simplex integration and M1 Gram backend

## Scope and result

This directory implements an exact-arithmetic integration backend for the
clipped simplex cells used by Stadlmann's hybrid support
`T_k(delta,A,B,epsilon)` (arXiv:2608.31126v1, Definition 1 and Section 5).

The following are implemented and tested:

* exact integration of a polynomial over one clipped cell;
* exact decomposition by active set `I={i:t_i>delta}`;
* exact integration over a union of total-sum cells;
* exact Gram matrices `M1[i,j]=integral_T G_i G_j`;
* a small API adapter named `integrate_piecewise_simplex_clipped` in the
  Round 26 sieve interface specification.

The backend uses only `fractions.Fraction` for its return values and
coefficients.  The test suite runs exact checks for `k=2,3,4,5` and
linear/quadratic weights.  A numerical Sobol/QMC cross-check is used only as
an independent sanity check, not as proof.

This is **not** a k=49 M1/M2 computation.  The direct implementation
enumerates all `2^k` active sets and, inside a fixed active set, all
`2^(k-|I|)` inclusion-exclusion masks for the small coordinates.  It is a
correct small-k / fixed-active-set reference backend.  Its API is
parameterized by k, but a full k=49 run needs the more efficient recursion /
dynamic programming sketched in Stadlmann Section 5.2.  The k=49 cell object
with the final parameters is built exactly; no k=49 integral is attempted.

Only `tmp/round26/tool/` was written.  The existing Round 26 sieve notes and
public docs were read but not modified.

## Reading used

* `tmp/round26/sieve/interface_spec.md` (support-cell contract, M1/M2/K
  matrix contract, missing backend signature);
* `tmp/round26/sieve/stadlmann-2608.31126.txt`, Section 5 (`5.1` basis and
  matrices, `5.2` integration building blocks), and Definition 1;
* the final parameters already checked in `tmp/round26/sieve/hybrid_interface.py`.

The final one-layer cell has

```
k=49, low=A0+epsilon=0, high=A1+epsilon=521/2000,
delta=7/250,
B1=B2=3/20, B_m=17/100 for m>=3.
```

`stadlmann_final_cell(49)` constructs this cell exactly.  It is not passed to
the exponential integration routine.

## Exact algorithm

For a cell with total interval `[L,H)`, delta and caps `B_m`, the active set
`I={i:t_i>delta}` partitions the region into blocks (boundaries have
measure zero, so `>` versus `>=` and half-open total endpoints do not affect
the integral).

Fix `I` with `m=|I|`, `n=k-m`, and put

```
t_i = delta + u_i       (i in I),      u_i >= 0
t_j = v_j               (j not in I),  0 <= v_j <= delta
sum_{i in I} u_i <= C = B_m - m*delta   (if m>0; otherwise no cap).
```

For the box variables `v_j in [0,delta]` use inclusion-exclusion:

```
1_{0<=v_j<=delta} = 1_{v_j>=0} - 1_{v_j>=delta},
```

expanded over every subset `J` of the small coordinates.  For `j in J`
write `v_j = delta + w_j`; the other small coordinates remain `v_j=w_j`.
After expanding the shifted powers, every term is a monomial `u^a w^b` and
has the total interval

```
L - (m+|J|) delta <= sum(u)+sum(w) <= H - (m+|J|) delta.
```

The remaining canonical integral is

```
Phi_{a,b}(T;C)
  = integral_{u,w>=0, sum(u)+sum(w)<=T, sum(u)<=C} u^a w^b du dw.
```

Let `r=len(a)`, `s=len(b)`, `A=sum(a)`, `B=sum(b)`.  The kernel used in the
implementation is:

```
r=0:
    prod(b_j!) / (B+s)! * T^(B+s)

s=0:
    prod(a_i!) / (A+r)! * min(T,C)_+^(A+r)

r,s>0 and C>=T (or no cap):
    prod(a_i!) prod(b_j!) / (A+B+r+s)! * T^(A+B+r+s)

r,s>0 and 0<C<T:
    prod(a_i!) prod(b_j!) / ((A+r-1)! (B+s)!)
    * sum_{j=0}^{B+s} (-1)^j binom(B+s,j)
        T^(B+s-j) C^(A+r+j) / (A+r+j)
```

and is zero for `T<=0` or `C<=0`.  The last line is the finite binomial
expansion of

```
integral_0^C rho^(A+r-1) (T-rho)^(B+s) d rho.
```

No square roots, floating tolerances, incomplete beta functions or numerical
quadrature occur in this kernel.  The code sums
`Phi(H-shift;C)-Phi(L-shift;C)` over all terms.

The backend exposes both the fully summed integral and the per-active-set
blocks:

```
integrate_monomial(exponents, cells, k)
integrate_polynomial(poly, cells, k)
integrate_fixed_active_set(poly, active_set, cell, k)
integrate_by_active_set(poly, cell, k)
gram_matrix(weights, cells, k)
integrate_piecewise_simplex_clipped(poly, delta, B, interval, k)
```

A polynomial is a dict `{exponent_tuple: Fraction coefficient}`; helper
functions construct monomials, sums, products and power sums.  A cell is
`make_cell(low, high, delta, caps)`, where `caps` is a dict `m -> B_m` (a
missing cap is treated as no cap).  The final small-k Gram matrix is exactly
`M1` in the interface contract.

## Tests actually run

Command:

```powershell
python tmp/round26/tool/selftest_clipped_simplex.py
```

Exit code 0; the output ended with `ALL CLIPPED-SIMPLEX GRAM TESTS PASSED`.
The run took about 27.4 s.  The full output is in `selftest_output.txt`; all
matrices, pivots and QMC rows are in `selftest_results.json`.

Exact tests:

* **Full-simplex partition.** For k=2..5, `delta=1/7`, no caps and
  `[0,1)`, all 52 monomials of total degree <=2 (including nonsymmetric
  linear and quadratic monomials) reproduce exactly
  `prod a_i!/(k+|a|)!`.  This checks that the active-set sum and the
  shifted/inclusion-exclusion expansions recover the ordinary simplex.
* **Truncated simplex slab.** For k=2..5, `[1/5,1/2)`, `delta=1/8`, no caps,
  the same 52 monomials reproduce the exact Dirichlet slab formula.
* **A real cap-limited cell.** `delta=1/10`, total `[0,1/2)`,
  `B1=1/4, B2=3/10, B3=B4=B5=2/5`.  For k=2 the exact volume is
  `9/200`; the four active-set volumes are
  `1/100, 3/200, 3/200, 1/200`.  The k=4/k=5 cap tests are covered by the
  QMC cross-check below.
* **Active-set symmetry.** For symmetric weight `s=sum t_i`, blocks of the
  same active-set size have exactly equal integrals (checked for k=3).
* **Cell-unions.** Splitting `[0,1/2)` into `[0,1/4)` and `[1/4,1/2)` gives
  exactly the same integral as the merged cell for k=2,3,4 (`s^2` weight).
* **M1 Gram matrices.** For k=2..5, on `stadlmann_final_cell(k)`, the exact
  Gram matrix of `[1, s, s^2, p2]`, where `s=sum_i t_i` and
  `p2=sum_i t_i^2`, is symmetric, has all exact rational LDL pivots positive,
  and satisfies the Cauchy-Schwarz checks `G_ij^2<=G_ii G_jj`.  The identities
  `G[0][1]=integral s`, `G[0][2]=G[1][1]=integral s^2`,
  `G[0][3]=integral p2` are exact.

The final-parameter cell volumes from these exact Gram calculations are:

```
k=2: 6017/500000                  = 0.012034
k=3: 589513/750000000             = 0.000786017333...
k=4: 4445407/100000000000         = 0.00004445407
k=5: 1735156572941/768000000000000000 = 0.000002259318454...
```

These are small-dimensional tests with the final parameter values, not
statements about the actual k=49 integral.

The independent numerical check used `2^18` scrambled Sobol points in
`[0,1/2]^k` and the cap-limited cell above.  It evaluated 24 weights
(`1`, `s`, `s^2`, `p2`, and nonsymmetric linear/quadratic weights
`1+2t_0-t_1` and its square) over k=2..5.  The maximum absolute discrepancy
from the exact backend was `5.520e-06`, below the declared tolerance
`2e-5`.  This is an independent sanity check only; the exact assertions are
the Fraction identities above.

## M1/M2/K interface status and remaining gaps

### Covered: M1

For a chosen polynomial basis `G_i`, `gram_matrix` returns the exact
symmetric matrix

```
M1[i,j] = integral_{T_k} G_i(t) G_j(t) dt
```

for one cell or a union of cells.  This is the complete M1 block of the
interface contract, for arbitrary polynomial weights over rational
coefficients.

### Not covered: M2 and J

Section 5.1 of Stadlmann defines M2 through the two-layer marginal `J` (and,
for general parameters, the K-terminal integral):

```
M2 = k(1-c1) J - k c2 K.
```

`J` involves `t_1,...,t_{k-1}` together with two copies `t_k,t'_k` and the
extra conditions

```
t_1+...+t_{k-1} <= max{A_m-epsilon, A_{m'}-epsilon},
t_1+...+t_{k-1}+t_k   in [A_{m-1}+epsilon,A_m+epsilon),
t_1+...+t_{k-1}+t'_k in [A_{m'-1}+epsilon,A_{m'}+epsilon).
```

The present backend integrates a single point `(t_1,...,t_k)` over T_k.  It
does **not** implement the paired two-layer marginal, the sums over
`(m,m')`, or the respective active-set/cap decomposition.  The exact
single-layer kernel is a useful building block, but `gram_matrix` must not
be passed off as an M2 matrix.

### Not covered: K

The K-terminal integral is not implemented.  In the final route of
Stadlmann Section 6.2, the prime-indicator minorant has `c1=c2=0`, so the K
term is absent and `M2=kJ`.  That structural reduction is recorded in the
interface spec, but it does not supply the missing `J` computation above.
For any general minorant with `c2 != 0`, K is a real missing block.

### Not covered: the k=49 B19 basis and certificate

The tests use a small degree-2 basis.  The paper's actual k=49 basis is
`B19` (symmetric polynomials `p(t)^2(1-s)^b`, with `2 deg(p)+b<=19` per
Section 5.1).  Its expansion, the exact M1/M2 matrices for k=49, and the
rational eigenvector certificate are not built here.  Also absent are the
new analytic distribution inputs and Proposition 3 cover checks; those are
not finite linear-algebra tasks for this backend.

### Complexity warning

The default sum over all active sets has `2^k` terms.  For each active block
with `n` small coordinates, inclusion-exclusion has `2^n` masks and each
mask expands powers of `delta+w`.  The current exact tests finish quickly
for k<=5, but this growth is not a practical k=49 algorithm and no
high-dimensional matrix may be inferred from these tests.  A k=49
implementation must replace the exponential small-coordinate sum by the
recursion of Stadlmann Section 5.2 (or an equivalent dynamic program for
symmetric basis functions).

## Files

* `clipped_simplex_gram.py` -- exact backend and public API.
* `selftest_clipped_simplex.py` -- exact/QMC test suite.
* `selftest_output.txt` -- actual test output.
* `selftest_results.json` -- exact Gram matrices, LDL pivots, QMC rows and
  final small-k cell volumes.
* `report.md` -- this report.
