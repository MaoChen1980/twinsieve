# Round 29: symmetric C/D coefficient DP for the Section 5.2 building blocks

## Outcome

The Round 29 work implements the first symmetric-coefficient part of the
Stadlmann Section 5.2 recursion:

* exact `C_{m,i}` coefficient arrays for the small-coordinate block
  `T_s(k)`, for arbitrary exponents, slack `b>=0`, and pole index
  `m=floor(1/delta)`;
* exact `D_{m,i}` coefficient arrays for the large-coordinate block
  `T_b(k)`, under the proof-consistent condition `m>=k`;
* an exact symmetric subset/reduction DP for those arrays (instead of
  enumerating `2^k` coordinate masks);
* the explicit `b>0` change-of-variables transform from the `b=0`
  coefficient arrays;
* a single-state pilot timing at k=49 and memory/state-count assessment.

The C arrays match the independently written closed-form verifier of the
Round 29 prover exactly, and their evaluated values match direct
Definition-1 integrals.

**Not completed yet:** the C/D arrays have not been assembled into the
two-layer `T_{b,s}`/J/M2 integral.  Round 28's `j_gram_dp` still bottoms out
in the Round 27 rational-polytope triangulation.  Thus the Round 29 target
“replace that k+1-dimensional vertex integration by the C/D recurrence” is
only partly reached.  No k=49 J/M2 matrix, B19 matrix, or H1 bound is
claimed.

Only `tmp/round29/tool/` was written.  Public docs and the earlier modules
were not modified.

## C/D definitions and proof-consistent conventions

Stadlmann Section 5.2.1 defines

```
F_s(k,a,b;delta)
  = integral_{[0,delta]^k, sum t_i<=1} t^a (1-sum t_i)^b dt
  = sum_i C_{m,i}(k,a,b) delta^i,      m=floor(1/delta),

F_b(k,a,b;delta)
  = integral_{[delta,1]^k, sum t_i<=1} t^a (1-sum t_i)^b dt
  = sum_i D_{m,i}(k,a,b) delta^i,      m=floor(1/delta).
```

### C: inclusion-exclusion/symmetric reduction DP

For `k` exponents `a=(a_1,...,a_k)`, put `A=sum a_i` and
`A_fact=prod_i a_i!`.  For a coordinate in the selected
inclusion-exclusion mask write `beta_i=a_i-delta_i`; let `j` be the number
of selected coordinates and `d=sum delta_i`.  Define

```
W_C(j,d)
  = sum_{choices with |J|=j, sum delta_i=d}
      (-1)^j / prod_{i in J} (delta_i!).
```

For fixed `m=floor(1/delta)`, drop terms with `j>m` because their shifted box
is empty.  Then, with

```
N = A - d + b + k,
```

the coefficient contribution is

```
C_{m,d+r}(k,a,b) +=
    A_fact * b! * W_C(j,d) / N!
    * binom(N,r) * (-j)^r ,         r=0,...,N.
```

This is the prover's direct closed form rewritten as a convolution over the
exponent multiset.  The implementation does the convolution over the sorted
exponents; it never enumerates `2^k` subsets.  The state is `(j,d)` and a
coordinate of exponent `a` offers either:

```
unselected: (j,d) unchanged, weight 1;
selected:   (j+1,d+u), weight -1/u!,  u=0,...,a.
```

### D: shift to the large-coordinate block

For `T_b(k)`, shift `t_i=delta+u_i`.  The upper bounds `t_i<=1` are
automatic from `sum t_i<=1` and `t_i>=delta>0`; the remaining simplex is
`u_i>=0`, `sum u_i<=1-k delta`.  With `beta_i=a_i-delta_i` and `d=sum
delta_i`, define

```
W_D(d) = sum_{0<=delta_i<=a_i, sum delta_i=d} 1/prod_i(delta_i!).
```

Then, with `N=A-d+b+k`,

```
D_{m,d+r}(k,a,b) +=
    A_fact * b! * W_D(d) / N!
    * binom(N,r) * (-k)^r ,          r=0,...,N.
```

For `k>m`, `delta in (1/(m+1),1/m]` implies `k delta>1`, so the entire
`T_b(k)` block is empty and all D coefficients are returned as zero.  This
is the convention used by the prover's direct formula and is checked here.

### b>0 C transform

The b=0 coefficient arrays are related to b>0 arrays by the Section 5.2.1
substitution.  With `theta=1-s^{1/b}` and `K=k+sum a_i`,

```
C^{b>0}(k,a;delta)
 = sum_{ell=0}^{m} sum_i C_{ell,i}(k,a,0) delta^i
     * b * integral_{ell*delta}^{min((ell+1)*delta,1)}
             theta^(K-i) (1-theta)^(b-1) dtheta.
```

The beta integral is evaluated by a finite binomial expansion (b is an
integer); no quadrature or floating point is used.  This transform is
implemented and tested.  It reproduces the direct C formula with b>0, as
well as the prover's SymPy check.

## Conventions and remaining ambiguity

* The PDF/TeX definition of the mixed region `T_{b,s}` prints
  `v_1+...+v_r<D` although the subsequent derivation uses an upper bound on
  the large variables `u_1+...+u_r<D`.  The latter is the only
  proof-consistent reading (`v` has only `s` coordinates, not `r`).  This is
  a transcription/patch convention, not something implemented in this
  round.
* The printed `K`-terminal definition still has a free `t'_k` without a
  matching measure; Round 27's ambiguity is unchanged.  The final route has
  `c2=0`, so K is absent there, but no general K implementation is claimed.
* C is a direct inclusion-exclusion formula from Definition 1; D is the
  shifted-box formula; both are labeled proof-consistent where they differ
  from printed notation.

## Tests actually run

Command:

```powershell
python tmp/round29/tool/selftest_cd.py
```

Exit code `0`; elapsed `4.14s`; output:

```
PASS C/D coefficient DP vs independent prover formulas: 68 C arrays, 40 D arrays
PASS evaluated C/D values at delta=1/10 match Definition integrals
PASS b>0 C transform from b=0 coefficients: 5 exact cases
...
ALL C/D SYMMETRIC DP TESTS PASSED
```

* 68 C coefficient arrays over k=1,2,3, degree<=3 exponent partitions,
  b=0..3 and m=10 match `verify_cd_formula.C_coeffs` **exactly as
  Fraction arrays**.
* 40 D arrays (k=1,2) match `D_coeffs` exactly.
* Evaluated at `delta=1/10`, C values (including b=2) and D values match the
  direct Definition-1 integral values checked in the prover file.
* Five b>0 transform values, for k=1,2,3 including b=2,3 and
  `delta=1/8,1/9,1/10`, equal the direct C_{m,i}(b>0) polynomial evaluation.
* The projection/coefficient algebra uses only `Fraction`; no floating
  arithmetic occurs in the coefficient path.

## k=49 cost estimate

For one fixed `(lambda,b=0,m=35)` state at k=49, using our symmetric DP
(without computing all states):

| partition representative | C array length | one-state time |
|---|---:|---:|
| `1^38` | 88 | 0.633 s |
| `(19,19)` | 88 | 1.042 s |
| `(20,10,8)` | 88 | 1.278 s |
| `(38)` | 88 | 1.131 s |

These are per-state calls on this machine, not a complete table timing.
For D=19 the prover's count of `(lambda,b)` states is 785,350 and the
full `(m,i)` rational coefficient table is about 2.26e9 entries.  A crude
lower extrapolation from one state per `m` is already days of CPU time for
the `(lambda,b)` set at one `m`, and tens of CPU-days for all 36 `m` values;
the actual table also needs all m-independent recurrence/coefficient
combinations.  This is consistent with the paper's “can still take days”
remark, but it is **not** a performance claim for the full B19 matrix
calculation.

The symmetric DP state dictionary at one call is small: keys `(j,d)` only,
with `j<=m`, `d<=A`; the coefficient arrays themselves have length at most
`k+A+b+1` (88 in the sampled k=49 states).  The full coefficient table, not
the temporary DP state, is the memory blocker.

## What remains

1. **T_{b,s} assembly.**  The paper's next step expresses the mixed
   large/small block integral in terms of C and D coefficient vectors and
   matrix multiplications.  That formula has not been implemented here, so
   the C/D DP has not yet been wired into the Round 28 J/M2 state integral.
2. **J two-layer coupling.**  `J` still requires the paired base/last
   variables and the `max{A_m-epsilon,A_{m'}-epsilon}` base-sum condition;
   no C/D-only replacement for the Round 27 vertex integration is claimed.
3. **B19 expansion and M1/M2 matrices for k=49**, the rational eigenvector
   certificate, and the analytic distribution/Proposition 3 inputs remain
   absent.
4. K remains unencoded (c2=0 final route).

No k=49 J/M2, B19, or H1 result is produced or implied.

## Files

* `cd_coefficients.py` -- symmetric `(j,d)`/reduction DP for C and D
  coefficient arrays, value helpers, and the b>0 C transform.
* `selftest_cd.py` -- exact comparisons and single-state k=49 benchmark.
* `selftest_output.txt`, `selftest_results.json` -- actual outputs and
  numerical timing data.
* `report.md` -- this report.
