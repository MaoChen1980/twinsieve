# Round 33 verifier audit — exact one-shell J/M2 extended to k=4

**Auditor:** independent verifier. **Date:** 2026-12-26.
**Audited files (SHA256):**

```
E16B5CCACE4310B655B35B50AD6533F25E7E6E39CFC7835693EE721B1B3AC6BE  tmp/round33/tool/one_shell_j.py
3F58F8B049B8F874D56CB8CF7DE7E6C2F5874C66C437F07B1288812D630D6DB7  tmp/round33/tool/selftest_one_shell_j.py
537A026EDE598FF6EB6918E389A4A7A57A5500D574317CB121F7BEB9697DFF8F  tmp/round33/tool/report.md
0977D59DFAC49559A34CD58713D6FC2C33ACA348FB891A77DC0EB1E2EF83130B  tmp/round33/tool/selftest_results.json
D63B801248ADC023921FF140D1F454877EBC9A962E250E40F059E2DDB64231C5  tmp/round33/tool/round27_k4_reference.json
```

Wrote only `tmp/round33/verifier/`. I backed up the original selftest
results before rerunning and restored them afterward (timing changed only).

## Verdict

**ACCEPT.** The k=4 one-shell J/M2 extension is correct, the k=4 reference
is a genuine Round-27 `hybrid_m2.j_gram` result, k=2/3 still pass, and the
code has no dependency on the Round-27 triangulation. `j_coefficients`
(degree<=2 general G,H) works; the supplied bilinear selftest is only a
tautological consistency check, so I supplied independent checks below.
No k=49 numerical/J/M2 result is claimed.

---

## 1. k=4 active-pattern reduction and endpoint audit

Final parameters (all used correctly):
`delta=7/250`, `a1=521/2000`, `B1=B2=3/20`, `B3=B4=17/100`.
For fixed shared `s_1,s_2,s_3`, the accepted Round-30 J formula allows the
last coordinate u by

```
SA = sum of active shared coords, r = #active shared coords,
alpha=0: u in [0, min(delta, a1-S)]        if SA <= B_r
alpha=1: u in [delta, min(a1-S, B_{r+1}-SA)].
```

The code's k=4 implementation agrees with this reduction in every branch:

### r=0: three small shared coordinates
`0<=s_i<=delta`, `SA=0`, all u allowed up to `B1` (against cap `B_{r+1}=B1`).
`A_p(W)=H_p(W,B1)`, triple integral over the small cube; weight 1.

### r=1: one active coordinate
Write `z=s_i-delta>=0`, `SA=delta+z`.
* `SA <= B1-delta` (z<=B1-2delta=47/500): allowed u `[0,B1-SA]`;
* `B1-delta<SA<=B1` (z up to B1-delta=61/500): allowed u `[0,delta]`;
* beyond: zero. Code's two z limits `0..B1-2delta` and
  `B1-2delta..B1-delta`, `H(p,S1,B1-S1A)` / `H(p,S1,delta)` with
  `S1=delta+z+w1+w2`, and factor 3 = C(3,1) are correct.

### r=2: two active shared coordinates
`SA=2delta+Z` where `Z` is the sum of two shifted active coordinates.
* `SA<=B3-delta`: allowed u `[0,B3-SA]`;
* `B3-delta<SA<=B2`: allowed u `[0,delta]`;
* beyond: zero.
Code uses `Z` from 0 to `B3-delta-2delta=43/500=0.086`, then to
`B2-2delta=47/500=0.094`; `SA2=2delta+Z`, `S2=SA2+w`, `H(p,S2,B3-SA2)` /
`H(p,S2,delta)`, the factor 3 = C(3,2), and the cross-section Jacobian **Z**
(=Z^{2-1}/(2-1)!) are correct.

### r=3: three active shared coordinates
`SA=3delta+Z`, `Z`=sum of three shifted active coordinates.
* `SA<=B4-delta`: allowed u `[0,B4-SA]`;
* `B4-delta<SA<=B3`: allowed u `[0,delta]`;
* beyond: zero.
Code uses the same value 17/100 for `B4` (B3=B4 final), limits
`0..B3-delta-3delta=29/500=0.058` then `..B3-3delta=43/500=0.086`,
`H(p,S3,B3-S3)` / `H(p,S3,delta)`, factor 1, and the correct measure
**Z²/2** (=Z^{3-1}/(3-1)!) for the 3-variable sum. No small shared variable
remains.

The code adds `r0 + 3*r1 + 3*r2 + r3`, so all active-set multiplicities are
correct. I checked the maxima to ensure the total bound `a1-S` never binds
for k=4: the largest allowed totals are `0.234` (r=0), `0.234` (r=1,
upper branch), `0.206` (r=2), and `0.198` (r=3), all below
`a1=0.2605`. Thus using `H` endpoints without an extra `min(a1-S,...)` is
correct for the final parameters, as the report says.

No sign, endpoint, factor, cross-section-measure or multiplicity error
was found in k=4. The retained k=2/k=3 branches are unchanged from the
previously accepted Round32 code.

---

## 2. k=4 reference provenance verified independently

I did **not** trust the stored JSON provenance string alone. I reran Round-27
`hybrid_m2.j_gram` myself with

```
weights = [monomial((0,0,0,0)), power_sum(4,1), power_sum^2]
support = hm.stadlmann_final_support(4)
```

(the equivalent of `tmp/round33/verifier/recompute_round27_k4.py`). It took
164.52 s in my run and returned exactly the stored matrix
`round27_k4_reference.json` entry-by-entry (all 9 rational entries),
including `J(1,1)=6084275149/1875000000000000`. The stored reference JSON
is therefore congruent with Round-27's actual `j_gram`; its stated
provenance is valid. (The reported 159 s runtime is consistent with my
165 s rerun.)

The Round33 selftest compares k=2,k=3 live to Round27 and correctly matches
all 9 entries for each; k=4 is compared to this stored reference. My
independent comparison also confirmed the stored selftest k4 matrix equals
the reference and is symmetric.

M2: `m2_gram_basis(k,c1,c2=0)=k(1-c1)J`; the selftest checks `c1=0` against
Round27 for k=2,3 and against `4*J_ref` for k4, and `c2!=0` raises
`NotImplementedError`. I additionally checked k4 `c1=1/3` equals
`4*(2/3)*J_ref` exactly; the formula is correct. Round27's own m2_matrix
indeed is the same scalar factor times j_gram for c2=0.

---

## 3. General degree<=2 G,H check — independent check supplied

The selftest's "general degree<=2 G,H bilinear checks" define

```
value = oj.j_coefficients(k,cg,ch)
J = oj.j_gram_basis(k)
rebuilt = sum(cg[i]*ch[j]*J[i][j])
```

and compare these. Since `j_coefficients` itself simply forms that same sum
from the same `j_gram_basis`, this is a **tautological consistency check**;
it would not catch a wrong `j_coefficients` implementation. It should not
be cited as independent validation.

I supplied independent checks with nontrivial rational coefficient vectors
`cg=[1/2,3/5,2/7]`, `ch=[2/3,-1/4,5/9]`:

* for k=2 and k=3 I explicitly built the combined polynomials G,H and called
  Round-27 `hm.j_gram([G,H], final_support)`; its off-diagonal entry equals
  `j_coefficients(k,cg,ch)` exactly (and is symmetric);
* for k=4 I checked the same value against the independently regenerated
  Round-27 k4 J matrix via exact bilinearity. The `j_coefficients` code is
  the straightforward correct bilinear form; no indexing/coefficient error
  was found.

So the general degree<=2 path is valid, but the selftest's specific
comparison is only a smoke test and should be strengthened (e.g. compare to
combined-weight Round27 j_gram or to the stored reference matrix).

---

## 4. Independence from the triangulation / Tbs

AST import inspection of `one_shell_j.py` shows only
`__future__`, `fractions`, `math`, `typing`, `sympy`; no `hybrid_m2`, no
`polytope_triangulation`, no Round31 Tbs import. The selftest imports
Round27 only as its live k=2,3 comparison oracle, as stated. Therefore the
new J/M2 computation itself uses no rational-polytope triangulator. Its
approach also remains the accepted Definition-5 active-pattern J formula,
not the paper's V<D `T_{b,s}`; the cap distinction from Round31 is
correct.

---

## 5. Selftest and scope

`python tmp/round33/tool/selftest_one_shell_j.py` exited 0:

```
PASS k=2: J11=468719/375000000, all 9 J entries and M2 equal Round27; one-shell 0.468s
PASS k=3: J11=9947101/150000000000, all 9 J entries and M2 equal Round27; one-shell 1.772s
PASS k=4: J11=6084275149/1875000000000000, all 9 J entries and M2 match the stored Round27 exact reference; one-shell 3.747s
PASS general degree<=2 G,H bilinear checks for k=2,3,4
PASS one_shell_j.py has no Round27 triangulation import
ALL ROUND 33 ONE-SHELL J/M2 TESTS PASSED
```

The report explicitly says k=5 not implemented, k=49 not run, and no k49
J/M2/B19/eigenvector/H1 claim; `j_gram_basis` raises `NotImplementedError`
for k not in {2,3,4}. The k49 paragraphs are only complexity counts, not
results. K-terminal/c2!=0 remains unimplemented, c2=0 only. No overclaim
found.

## 6. Caveats

* Exactness relies on SymPy symbolic integration (all outputs converted to
  `Fraction`; no floating point in results). This is acceptable for these
  low-degree exact polynomials, but is not a formal proof assistant check.
* The selftest "general degree<=2" comparison is tautological (§3);
  independent combined-polynomial checks pass for k=2,3 and bilinearity
  through the regenerated k4 reference passes.
* The source uses the symbol `b3` for B4 in the r=3 branch because
  B3=B4=17/100. The value is correct for final parameters; a future
  generalization to parameters with B3!=B4 should add a separate B4.
* No k>=5 or general-parameter implementation; the fixed final one-shell,
  degree<=2 basis scope is exactly as the report states.
* Selftest timing changed on rerun (37.62s vs saved 33.75s); deterministic
  matrices/counts identical and original result file restored.

## 7. Reproduce

```powershell
python tmp/round33/tool/selftest_one_shell_j.py
python tmp/round33/verifier/recompute_round27_k4.py
python tmp/round33/verifier/verify_general_bilinear.py
python tmp/round33/verifier/check_imports_reference.py
```

Evidence: `selftest_rerun_output.txt`, `recompute_round27_k4_output.txt`,
`verify_general_bilinear_output.txt`, `check_imports_reference_output.txt`.

## Bottom line

**ACCEPT.** The k=4 one-shell exact J/M2 formula is correct and reproduces
Round27's genuine k4 j_gram reference entry-for-entry; k2/3 still match,
no triangulation or Tbs import is used, the degree<=2 coefficient path is
valid (though its selftest should be made independent), and no k49 result
is claimed.
