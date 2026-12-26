# Round 35 verifier audit — standalone 4D U-cap angular kernel prototype

**Auditor:** independent verifier. **Date:** 2026-12-26.
**Audited files (SHA256):**

```
290CEE22BDB010A90EC417297612434331ABAE09804F468A56EA167637B29DA6  tmp/round35/tool/ucap_kernel_4d.py
7BA1E46758B8310A0F82DA8F77A7590B58227FA3CFDB8DA7A727127F8C556C77  tmp/round35/tool/one_shell_ucap.py
26850D8B8F423984075926F2BB8DA8BBD705D7584878D5BA6B2D8C3AE719B04D  tmp/round35/tool/selftest_ucap.py
F6058E3D2636ECB3BFDE384001D4E99630C853F04A6F9B21ACC86B54EBE4A3B3  tmp/round35/tool/report.md
D654CDF5D4F4E438E41EEB1D7919C81ACED49A6BE9F20BA800EF10AC9463FB7E  tmp/round35/tool/selftest_results.json
```

Wrote only `tmp/round35/verifier/`. I backed up selftest results before
rerunning and restored the original after the run (timing changed only).

## Verdict

**ACCEPT the Round-35 U-cap kernel prototype and its exact arithmetic
recomputations.** The kernel normalization, active/small group split,
shift/IE signs, endpoints and aggregation are consistent with the accepted
one-shell J formula. k=2/k=3 full matrices and the selected k=4 entries
agree with the previously established exact references; the three k=5
entries agree exactly with the Round-34 rational candidate.

Accurate status wording:

* k=2,k=3: exact comparison against previously Round27-verified
  `one_shell_j` results;
* k=4 selected entries: exact against the stored Round27/33 reference;
* k=5 `(0,0),(0,1),(0,2)`: **independently exact-recomputed** by this
  different U-cap kernel route and exactly equal to the Round34 candidate
  matrix;
* Round34's full k5 matrix remains an **exact-arithmetic candidate**, not
  an externally exact-verified matrix. This round only recomputes three
  k5 entries; the other entries are still candidate/QMC-supported. The
  candidate was not mislabeled as a Round27 oracle.

---

## 1. Angular normalization / aggregation

For `r` active shared shifted variables and `s=k-1-r` small shared shifted
variables, write their sums `U` and `V`. The code computes the direct
aggregate polynomial expansion of

```
(shift1 + U + V + x)^p (shift2 + U + V + y)^q
```

with `_terms`/`_product_terms`, keyed by `(A,B,p,q)`. For `r,s>0`, the
Dirichlet identity

```
∫_{z_i>=0} U^A V^B dz = 1/((r-1)!(s-1)!)
    ∫ U^(A+r-1) V^(B+s-1) dU dV
```

is used. `ucap_kernel` returns the integral of
`U^(A+r-1)V^(B+s-1)x^p y^q`; `one_shell_ucap.j_ucap` supplies the
`1/((r-1)!(s-1)!)` factor in its `pref`. Both are present exactly once.
No extra `A!`/`B!` factor is missing because the expansion is in powers of
the sums U,V (not individual z_i monomials); this differs notationally
from the prover's W-aggregation but is the same integral. I verified the
identity by expanding `U^A` in monomials (the multinomial coefficients
cancel the Dirichlet factorials, leaving `1/(r-1)!`).

For `r=0`, the code omits U and its factorial and skips terms with A!=0;
for `s=0`, it omits V and skips B!=0. The test `r=0`/`s=0` cases pass, and
there is no negative-factorial use.

### Shift / inclusion-exclusion

`_terms(power,shift)` expands `(shift+U+V+x)^power` using
`binom(power,a) shift^(power-a)` and the trinomial
`a!/(lu! lv! px!)`; `_product_terms` correctly joins the two layers
(first has x, second has y) into `(A,B,px,py)` coefficients. The IE sum
over `j=0..s` has `comb(s,j)` and sign `(-1)^(j+eps_u+eps_v)`, with
`eps_u` allowed only if alpha=0 and `eps_v` only if beta=0; active last
coordinates (alpha=1 or beta=1) are shifted once, not IE'd. The global
multiplicity `C(k-1,r)` is present.

The shifts are

```
q1 = r+j+alpha+(1-alpha)*eps_u,
q2 = r+j+beta +(1-beta)*eps_v,
L_i = -q_i*delta, H_i = a1 - q_i*delta, M0 = M-(r+j)*delta,
C1 = B_{r+alpha}-(r+alpha)*delta,
C2 = B_{r+beta} -(r+beta)*delta.
```

These match the prover's accepted (1.2)-(1.3). In particular the cap index
is `r+alpha` (not `r+e_u`), so IE shifting of an α=0 last coordinate does
not incorrectly change its cap; correct. `M0<0` terms are skipped (empty
by nonnegativity). The outer multiplicity/family sum matches the accepted
J active-pattern formula. No sign or factorial error was found.

---

## 2. Kernel polytope and integrator

`ucap_inequalities` builds exactly:

```
U,V,x,y >=0;  Z=U+V
L1 <= Z+x <= H1,  L2 <= Z+y <= H2,  Z <= M0
U+alpha*x <= C1,  U+beta*y <= C2
```

with U or V omitted (dimension 3) when r=0/s=0. Cap rows are added only when
the cap index is nonzero (`B_0=infinity`); `U+alpha*x` remains correct at
the boundary. Lower bounds are included as `-Z-x <= -L1`; nonnegativity rows
are `-variable <=0` (the corrected sign). There are no lost or extra
constraints. The endpoint conventions were checked against Round30's accepted
one-shell J formula.

Vertex enumeration is exact: every d-subset of boundary hyperplanes is solved
by rational Gaussian elimination and candidates are filtered with all
inequalities. The integrator uses Delaunay **only for simplex incidence**;
determinants, barycentric polynomial expansion, and Dirichlet integrals are
`Fraction`. The per-monomial denominator `d + sum(exp)` in `integrate_simplex`
is now applied term-by-term (the second bug fix), and the Jacobian is the
absolute determinant. Good.

I independently exercised the integrator on unit cubes and standard
simplices (not just through the J wrapper):

* 3D/4D unit cubes, monomials `(0,...,0)`, `(1,0,..)`, `(1,2,1[,0])`:
  all exact rational results matched `prod 1/(e_i+1)`;
* 3D simplex with exponents `(0,1,2)`: got `1/360`;
  4D simplex with `(0,1,2,3)`: got `1/302400`, matching the exact
  Dirichlet formula.

These checks specifically validate vertex enumeration, Delaunay simplex
coverage and the barycentric denominator logic.

---

## 3. Selftest / claims

`python tmp/round35/tool/selftest_ucap.py` rerun: exit 0. Output (same
deterministic results as the saved run):

```
PASS full k=2 [1,s,s^2]: 9/9 exact; 10.852s; kernel misses=729, hits=1395
PASS full k=3 [1,s,s^2]: 9/9 exact; 87.658s; kernel misses=2052, hits=3708
PASS k=4 entry (0,0): exact; 2.920s; cumulative kernel misses=90
PASS k=4 entry (0,1): exact; 8.036s; cumulative kernel misses=315
PASS k=4 entry (1,1): exact; 21.871s; cumulative kernel misses=942
PASS k=4 entry (0,2): exact; 2.449s; cumulative kernel misses=1032
PASS k=5 entry (0,0): candidate exact match; 3.592s; cumulative kernel misses=135
PASS k=5 entry (0,1): candidate exact match; 11.801s; cumulative kernel misses=486
PASS k=5 entry (0,2): candidate exact match; 26.360s; cumulative kernel misses=1134
ALL ROUND 35 4D U-CAP PROTOTYPE TESTS PASSED
```

Notes:

* k=2,k=3 comparison reference is Round33 `one_shell_j.j_gram_basis`, whose
  k2/k3 exactness was verified directly against Round27 in Round33; this
  selftest does not rerun Round27 live.
* k=4 compares to `round33/.../round27_k4_reference.json` (provenance was
  independently recomputed from Round27 `j_gram` in the Round33 audit).
* k=5 compares to `round34/.../computed_k5_j.json` and the record field is
  correctly `"candidate exact match"`. I checked that the file values for
  `(0,0),(0,1),(0,2)` are
  `1135096063349239/7680000000000000000000`,
  `4939466267806000613/215040000000000000000000000`,
  `9171488122172281409/2457600000000000000000000000`);
  these are exactly what `one_shell_ucap.j_ucap(5,p,q)` produced. So the
  match is real and exact, but it is an independent **recomputation of the
  candidate**, not an external exact oracle for k5.

---

## 4. Independence, performance, scope

AST import check: `ucap_kernel_4d.py` imports only `__future__`,
`fractions`, `functools`, `itertools`, `math`, `numpy`, `scipy.spatial`;
`one_shell_ucap.py` imports only `__future__`, `fractions`, `functools`,
`math`, and `ucap_kernel_4d`. Neither contains `hybrid_m2` or
`polytope_triangulation`; this is a genuinely separate kernel path. SciPy
Delaunay is used for simplex incidence only. The selftest's substring test
is weak, but my AST check confirms the imports.

`state_counts_ucap.py` rerun reproduces exactly:

```
legal shifted IE patterns: 363
D=19: (A,B,p,q)=111930, worst pattern*quad=40630590
D=21: (A,B,p,q)=163185, worst pattern*quad=59236155
```

The timing/counts in the report are the observed selftest timings:
k2 `729 misses/10.694s ~14.7ms`, k3 `2052 misses/85.846s ~41.8ms`;
k4/k5 cumulative misses are as recorded above. The "10-30 CPU-days"
extrapolation at 40.6M/59.2M pattern-states is arithmetic plausible but
only a rough projection; no k49 run was done. The report explicitly states
no k49 J/M2/B19/H1 result is claimed. `j_ucap` does not accept k=49 as a
result claim and no execution exists; state counts are only counts.

Caveats:

* Exactness after triangulation still depends on SciPy/Qhull's floating-point
  Delaunay incidence. All arithmetic subsequent to incidence is exact, and
  all exact reference comparisons pass, but a formal guarantee for arbitrary
  degenerate rational vertex sets is not supplied.
* Only selected k=4 (4 entries) and k=5 (3 entries) were tested; the full
  k5 matrix is not re-issued exact here.
* The "full k2/k3 exact" labels mean against already-verified
  `one_shell_j`, not a fresh Round27 triangulation in this process.
* The selftest's substring "no round27 import" test is weaker than an
  import audit; I independently checked imports and found none.
* Selftest rerun timing changed (178.47s vs saved 207.36s); deterministic
  records (misses/hits/matches) identical. Original result restored.

## 5. Reproduce

```powershell
python tmp/round35/tool/selftest_ucap.py
python tmp/round35/tool/state_counts_ucap.py
python tmp/round35/verifier/test_kernel_cube_simplex.py
```

Evidence: `selftest_rerun_output.txt`, `state_counts_rerun.txt`,
`test_kernel_cube_simplex_output.txt`.

## Bottom line

**ACCEPT.** The standalone 4D U-cap angular-kernel prototype is a correct
exact-arithmetic recomputation of the accepted one-shell J formula in the
tested cases. k=2,k=3 full matrices and the selected k=4 entries match
their verified exact references; k=5 `(0,0),(0,1),(0,2)` match the Round34
candidate exactly. The k5 overall matrix is still an exact-arithmetic
candidate, not an externally verified exact oracle; the report's wording
is consistent with that distinction. No k49 result is claimed.
