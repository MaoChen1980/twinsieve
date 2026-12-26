# Round 27 verifier audit — exact J/M2 small-k hybrid-support backend

**Auditor:** independent verifier. **Date:** 2026-12-25.
**Audited files (SHA256):**

```
C6FF0B6819F136424C8F951F26B212F579763281D68E4287084F75DA6C83E4B4  tmp/round27/tool/hybrid_m2.py
4575283EA695E4A72D0496780E016DC70C068EB03E8749553245EC849E99A77C  tmp/round27/tool/polytope_triangulation.py
B8798C443B99C324D6FA38225828EE5CF72962B61DDEA52A5333DC29AC8533D9  tmp/round27/tool/selftest_hybrid_m2.py
0E5C1D6913F5A668B39425A785298379AB3D0096B7A215BF3A1C9AD3C1BAE354  tmp/round27/tool/selftest_results.json
EC5BB219502827C9FDE2EFC45D2A4A909404F52D5128707B6196B14D3BA679EE  tmp/round27/tool/report.md
```

Wrote only under `tmp/round27/verifier/`.

## Verdict

**ACCEPT** for the exact paired-marginal J / M2 (c2=0) small-k backend, as
scoped by the report.

No error was found in the active-set/constraint construction, the rational
vertex enumeration, the exact simplex integration, the M2=`k(1-c1)J` formula,
or the c2!=0 refusal. The two degenerate/slab exact tests, the cap-enabled
QMC check, the final-parameter one-cell case, and the multi-cell sum are all
consistent with independent calculations. M1 is kept distinct from J/M2, and
the report makes no k=49 claim.

---

## 1. Region and active-set construction

For a pair of cells `(m,m')`, the implementation uses the variables

```
(x_1,...,x_{k-1}, t, t') = (t_1,...,t_{k-1}, t_k, t'_k)
```

and partitions by

* active base set `A_base ⊆ {1,...,k-1}` (`x_i ≥ δ` vs `x_i ≤ δ`),
* `t > δ` vs `t ≤ δ`,
* `t' > δ` vs `t' ≤ δ`.

The resulting system (`_pair_inequalities`) contains exactly:

* box bounds `0 ≤ x_i,t,t' ≤ 1`;
* `Σ x_i ≤ max(A_m−ε,A_{m'}−ε)`;
* total-band pairs `Σx_i+t ∈ [cell_m.low,cell_m.high)` and
  `Σx_i+t' ∈ [cell_{m'}.low,cell_{m'}.high)`;
* the active/inactive threshold inequalities for every base coordinate and
  both last coordinates;
* the cap
  `Σ_{i∈A_base} x_i + (t if t>δ else 0) ≤ B_{m,|A_base|+1_{t>δ}}`, and the
  analogous cap for the primed layer.

This is exactly Definition 5's paired marginal restricted to the two support
layers. The shared base coordinates are correctly the same in both layers;
the active set for each layer is the common base part plus its own last bit.
`t_i≤1` is included in the box. The active-set boundaries `x_i=δ` are counted
in both adjacent blocks (measure zero); this is harmless. All four last-bit
combinations and all `2^{k−1}` base masks are enumerated, so the partition is
complete for k=2,3. I compared these inequalities line-by-line with the
mixed sums: no missing cap, wrong `m` index, or switched first/second layer
was found.

### Vertex enumeration and triangulation

`rational_vertices` enumerates every intersection of d inequality
hyperplanes using exact Fraction Gaussian elimination, checks feasibility
exactly, and deduplicates. For a full-dimensional bounded rational polytope
this gives all vertices (degenerate vertices with >d active facets are still
obtained from some independent d-subset). Lower-dimensional pieces are
correctly skipped (measure zero).

`triangulate_polytope` converts the exact vertices to float only for
`scipy.spatial.Delaunay`, then returns the exact Fraction vertices according
to those simplex incidences. It checks all vertices are used. The
triangulation incidence is therefore a floating-point combinatorial choice;
the report explicitly calls this out, and it is not a formally certified
triangulation. For the tested instances it agrees with independent exact
calculations and QMC (below), but this remains a numerical-topology caveat,
not a proof.

`simplex_measure` and `integrate_polynomial_over_simplex` use exact Fraction
determinants and the exact barycentric Dirichlet integral
`∏β_i!/(d+|β|)!`, with the exact absolute Jacobian determinant. I checked the
matrix orientation/transposed convention and the barycentric linear forms;
both are correct. No float enters these integrals. Polynomial powers in
barycentric coordinates are formed exactly. There is no missing `d!` or
Jacobian issue.

---

## 2. Selftest run

Re-ran

```
python tmp/round27/tool/selftest_hybrid_m2.py
```

It exited 0 and printed

```
PASS degenerate epsilon=0 simplex: k=2,3 ...
PASS epsilon=1/100 one-cell k=2,3 ...
PASS capped J/QMC: k=2,3, 18 entries, max abs error 1.628e-06 < 1e-05
PASS final-parameter support k=2,3 ...
PASS multi-cell J sum ...
ALL HYBRID M2/J TESTS PASSED
```

All deterministic fields of `selftest_results.json` were identical to the
saved result before the rerun; only the wall-clock `elapsed_seconds` changed
(59.98s versus the saved 67.12s). I restored the original elapsed value, so
the audited result file still has its original SHA256. (Running the selftest
necessarily rewrites that timing field; no source code was changed.)

---

## 3. Independent verification

### 3.1 Degenerate epsilon=0 simplex vs Round17 grams

`standard_scaled_grams` uses the accepted Round17 exact symmetric-monomial
Grams. I checked its change of basis and scaling algebra:
`[1,s,s^2]` corresponds to `[1,m_(1), 2 m_(1,1)+m_(2)]`, and under
`t=H u` the coefficients scale by `H^deg`, `I` by `H^k`, and `J` by
`H^{k+1}`. This is correct. The selftest verifies both M1 and J equality and
`M2=kJ`; the recorded ratio identities are the expected exact values.

As an independent check, I did not use Round17's code but integrated directly
with SymPy over the ordinary simplex:
`J(F)=∫_{|s|≤H}(∫_0^{H−|s|}F(s,u)du)^2 ds` for basis `[1,s,s^2]`.
The resulting two 3x3 matrices for k=2 and k=3 match the stored
`degenerate_standard_simplex[k].J_matrix` **entry by entry** (all 18 entries).
For example k=2 first row is
`[8/375, 2/375, 24/15625]`, and k=3 first row is
`[4/1875, 28/46875, 128/703125]`.

### 3.2 epsilon>0 shifted one-cell J

The setup `H=2/5, epsilon=1/100, A=(-epsilon,H−epsilon), delta=1/10`, no caps
gives ordinary support `H Delta_k` but the Definition-5 outer bound
`|s|≤H−2epsilon`. I independently integrated the same three-dimensional
polynomial formula with SymPy using the cutoff `L=H−2epsilon` and obtained
**all 18 stored shifted entries exactly** (for k=2,3), including the constant
entries `7999/375000` (k=2) and `159923/75000000` (k=3). The exact differences
from the ordinary matrices are nonzero and match the stored entries.
Thus the selftest is not merely comparing the code to itself: the shifted
truncation is an actual `O(epsilon)` effect and is correctly implemented.

### 3.3 Cap-enabled J: independent QMC

I wrote a separate Sobol sampler (different seed, `2^19` points) that samples
`(x_1,...,x_{k-1},t,t')`, applies the same Definition-1/5 support predicates
(active-count caps, both total bands, base-sum max), and evaluates the
`[1,s,s^2]` matrix. For both k=2 and k=3 the 3x3 J matrices agree with the
exact stored values within about `4.5e-7` (k=2) and `1.63e-6` (k=3); the
values are in `independent_qmc_J_output.txt`. This independently reproduces
the cap-enabled exact matrices and their numerical cross-check; QMC is only
supporting numerical evidence, not the proof.

### 3.4 Final-parameter one-cell J

For k=2, I derived `J(1)` directly from the piecewise Definition-5 domain by
hand:

* for `0≤s≤delta`: the inner length is `B1=3/20`;
* for `delta≤s≤B1−delta`: it is `B1−s`;
* for `B1−delta≤s≤B1`: it is `delta`;
* beyond `B1`: zero (with the base bound `B1=3/20`, `delta=7/250`,
  `B1−2delta>0`).

Integrating the square gives exactly `468719/375000000`, which matches
`final_support["2"].J_matrix[0][0]`. I also ran the independent QMC sampler
for the final k=2 and k=3 supports; all 18 entries agree with the stored exact
matrices within about `1.9e-7` (k=2) and `7.9e-8` (k=3). The exact `J` is
symmetric and selftest verifies all exact LDL pivots are positive. (M1 for the
same supports was already independently audited in Round 26; `m1_gram`
delegates to that backend.)

### 3.5 Multi-cell sum

The multi-cell test uses no caps and `epsilon=0`, splitting the total interval
into two adjacent cells. Since the `(m,m')` sum covers all four ordered cell
pairs and the outer bound for epsilon=0 is automatic on the standard support
(as in the degeneration argument), additivity over disjoint cells is exact.
The selftest's `multi_cell_J_equals_merged` assertion passed; this is the
correct object for the `(m,m')` sum. I found no indication of missing
off-diagonal ordered pairs (`j_gram` loops over all ordered cell pairs).

---

## 4. M1/M2 distinction, K refusal, and k=49 scope

* `m1_gram` calls Round 26's `gram_matrix`, i.e.
  `M1[i,j]=∫_T G_iG_j dt_1...dt_k`; it is not reused as J.
* `j_gram` computes the paired two-layer integral
  `∫ F(t_1,...,t_{k-1},t_k) F(t_1,...,t_{k-1},t'_k)` and is a distinct
  object (for the same weights, `m1_gram[0][0]=2/25` while
  `j_gram[0][0]=8/375` in the standard H=2/5 test).
* `m2_matrix(...,c1,c2)` returns exactly `k(1−c1)J` only after checking
  `F(c2)==0`. I independently called it with `c2=1`, `1/3`, `−1/7`; all
  three raised `NotImplementedError` ("K-terminal integral is not
  implemented; only c2=0 is available"). It does not silently treat K as
  zero. With `c1=1/3,c2=0`, the returned matrix equals
  `k(1−1/3)J` exactly.
* The report repeatedly says M2/J/K for k=49, the B19 basis and any
  eigenvector certificate are not built, and states "No M2 value or inequality
  at k=49, and no H1 bound, is claimed." I found no contradictory k=49 claim
  or use of k=49 in the selftest; `stadlmann_final_support` is merely a
  parameterized constructor and the tests call it only with k=2,3.

---

## 5. Caveats

1. **Floating triangulation topology.** Rational vertices and all integrals
   are exact, but which simplices triangulate their convex hull is chosen by
   SciPy/Qhull in floats. The code checks vertex coverage but not overlap or
   a formal exact triangulation certificate. For k≤3 test instances, the
   independent exact (Round17/sympy) and QMC results agree; this remains a
   numerical-combinatorics caveat, correctly disclosed by the report.
2. **Small-k only.** Tests use k=2,3, basis `[1,s,s^2]`. Vertex enumeration
   and Delaunay are not viable at k=49; no k=49 M1/M2, B19, eigenvector or
   H1 claim is made. This is stated accurately.
3. **QMC is not proof.** Its tolerance `1e-5` and observed error ~`1.6e-6`
   are sanity checks; exact Fraction identities are the evidence.
4. **`m2_matrix` is incomplete for c2≠0 by design**; it raises rather than
   computing K. The final route c1=c2=0 is unaffected, but the general M2
   interface is not complete without the proof-consistent K convention
   discussed in the Round-27 prover audit.
5. **Selftest timing field.** Rerunning the selftest rewrites its own
   `selftest_results.json` elapsed time; deterministic content was identical
   and original elapsed value restored as noted in §2.
6. **J symmetry for arbitrary weights.** `j_gram` fills the symmetric entry
   from one product. This is justified because summing over all ordered cell
   pairs makes the paired integral symmetric (swapping `(layer1,u)` and
   `(layer2,v)` gives the transposed entry). I found no missing ordering for
   the tested symmetric weights.

## 6. Reproduce

```powershell
python tmp/round27/tool/selftest_hybrid_m2.py          # re-run: exit 0
python tmp/round27/verifier/independent_standard_shifted_J.py
python tmp/round27/verifier/independent_qmc_J.py
python tmp/round27/verifier/hand_final_k2_J1_fixed.py
python tmp/round27/verifier/verify_api_behavior.py
```

Evidence outputs are in `tmp/round27/verifier/`:
`independent_standard_shifted_J_output.txt`, `independent_qmc_J_output.txt`,
`selftest_rerun_output.txt`, `verify_api_behavior_output.txt`.

## Bottom line

**ACCEPT.** The Round-27 small-k J/M2 backend correctly implements the
Definition-5 paired marginal on the hybrid support (with active-set caps) in
the tested k=2,3 cases; its exact values agree with independent SymPy
integration for the degenerate and epsilon-shifted supports and with
independent QMC for the capped/final supports. M1 and J/M2 are properly
distinguished, `c2≠0` raises `NotImplementedError`, and no k=49/eigenvector/H1
claim is made. The main residual caveat is that the Delaunay triangulation
incidence is chosen in floating point, though all arithmetic after that
topology choice is exact.
