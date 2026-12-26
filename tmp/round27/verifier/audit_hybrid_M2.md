# Round 27 verifier audit — Stadlmann K-terminal / hybrid-support M2 formulas

**Auditor:** independent verifier. **Date:** 2026-12-25.
**Primary sources checked:** Stadlmann, *Bounded gaps between primes*,
arXiv:2608.31126v1, local TeX
`tmp/round27/prover/sources/stadlmann-src/Bounded_Gaps_2.0.tex`
(SHA256 `C0D5D2317C77F4DE7EACDEF6E1D4B1EB6433E6240B5C09273B3D4EEE99E6C3BA`)
and the local PDF/TXT under `tmp/round26/stadlmann/sources/`.

**Prover files audited:**
`tmp/round27/prover/hybrid_M2_formulas.md` (SHA256
`639BA23E144D69F225E2F96E2CF9AD4BBBE31D02CB3AFEA8E2B71E9BABD63609`),
`tmp/round27/prover/degeneration_check.py` (SHA256
`CC490DD71AE7FC0233FDE5D94D81B1D81E0251ECA15CCB7F4F9C39737F1D9FCD`).

Wrote only under `tmp/round27/verifier/`.

## Verdict

**ACCEPT** for the prover's central finding and proposed proof-consistent
repair.

The printed Definition 5 formula for `K(F)` is literally not a well-formed
integral: its integration domain contains `t'_k` but the measure/integrand
contain only `t_1,...,t_k`. This is a real formal defect in the displayed
formula, but it is a **coordinate/subscript typo**, not a deep mathematical
obstruction. The proof (Lemma 1's `K_i`, which is diagonal and has no primed
variable) uniquely points to the minimal repair `t'_k -> t_k`, i.e. the
prover's `K_∂`. Adding `dt'_k` instead would not agree with the proof.

The prover's threefold re-write of the paired marginal `J`, the M2 matrix
identity, and the epsilon/zero-cap degeneration are correct. The final route
`c_1=c_2=0` does not use `K`, so this typo does not affect the final `H_1<=240`
argument. A couple of small transcription/scope issues in the prover text are
listed in §5; they do not change the verdict.

---

## 1. Literal source statements (TeX and PDF agree)

`Bounded_Gaps_2.0.tex` lines 214–215, Definition 5:

* `J(F)` has both `t_k` and `t'_k`, and its measure is
  `dt_1...dt_{k-1} dt_k dt'_k` — well-formed.
* `K(F)` has a domain condition containing `t'_k`
  (`t_1+...+t_{k-1}+t'_k in [A_{m'-1}+eps,A_{m'}+eps]`),
  integrand `F(t_1,...,t_k)^2`, and measure
  `dt_1...dt_k` only.

The arXiv PDF/TXT (`stadlmann-2608.31126.txt`, Definition 5) shows the same.
It is therefore not an HTML-extraction artifact.

Section 5.1 `(M_2)_{i,j}` (TeX lines 1765–1766):

* first (J) line: conditions involve `t_i, t'_i`, while the integrand and
  measure involve `t_k, t'_k` and `dt_k dt'_k dt_1...dt_{k-1}`;
* second (K) line: uses `t'_k` in the condition and measure `dt_1...dt_k`.

So the source has one more index inconsistency than the prover noted: the J
line's inner condition uses `t_i,t'_i` while the integrand/measure use
`t_k,t'_k` (a clash between the basis index `i` and its use as a coordinate
index). The obvious reading is that the conditions should also use the fixed
last coordinate `k` (or consistently use a coordinate `i` in the integrand and
measure). By symmetry of the basis functions, the coordinate chosen does not
change the matrix. The prover's (2.3)/(2.4) consistently uses the last
coordinate and is the right object. See §5 for a wording correction to the
prover's report.

`Lemma 1` proof (p.6, TeX lines 300–301) defines

```
J_i(F,G;B) = int_{sum_{s!=i} t_s < B} F(t_1,..,t_i,..,t_k)
             G(t_1,..,t'_i,..,t_k) dt'_i dt_1...dt_k
K_i(F,G;B) = int_{sum_{s!=i} t_s > B} F(t_1,..,t_k) G(t_1,..,t_k)
             dt_1...dt_k .
```

`K_i` has no primed variable and no missing measure. This is the proof-level
object.

---

## 2. Assessment of the defect and of `K_∂`

I confirm the literal `K(F)` is not a standard integral: `t'_k` appears only
in a condition and is neither integrated nor determined. It cannot be coded
literally as stated.

The natural, minimal repair is to replace `t'_k` by `t_k` in the third
condition of Definition 5 (equivalently delete that redundant condition).
Then the two total-sum interval conditions require the same total to belong
to two shells. Since the shells `[A_{m-1}+eps,A_m+eps)` are disjoint up to
endpoints, only `m=m'` survives (up to measure zero). This gives exactly

```
K_∂(F) = sum_m int_{S_m cap {|(t_1,...,t_{k-1})| > A_m-eps}} F(t)^2 dt,
```

with the symmetric bilinear version `K_∂(G_i,G_j)` obtained by replacing
`F^2` with `G_i G_j`. Adding `dt'_k` instead is not the right repair: the
proof's `K_i` depends on a single coordinate variable and would not match a
two-layer integral with an extra independent coordinate (moreover the
integrand is independent of `t'_k`, producing a spurious interval length).

The factor is also right. Replacing `F` by its shell pieces `F_j=F 1_{S_j}`,
`K_i(F_j,F_j';B)` vanishes for `j!=j'` because the supports are disjoint; for
`j=j'` its threshold is `B^*(j,j)=(1-eps_0)(A_j-eps)`. With the Definition-5
normalization `eps_0=0`, summing over `i` and using symmetry of `F` and `S_j`
gives

```
sum_i sum_j K_i(F_j,F_j; B^*) = k * K_∂(F).
```

Hence the term `-k c_2 K` in the M2 formula is exactly
`-k c_2 K_∂`, i.e. `(M_2)_K = -k c_2 K_∂`; there is no missing `k` or
`1/k`. The prover's (2.10)–(2.12) are correct. If the proof-level
`(1-eps_0)` factor is kept, replace `A_m-eps` by
`(1-eps_0)(A_m-eps)` in `K_∂`, as the prover notes.

**Status:** this is a *proof-consistent correction*, not an erratum published
by the author. The prover's caution about needing author confirmation for a
general `c_2 != 0` minorant is appropriate. The theorem's final route
(`c_1=c_2=0`, prime indicator) sets the coefficient of `K` to zero, so the
literal defect cannot invalidate that route.

---

## 3. Paired marginal J and M2 formula

The prover's threefold form (2.3)/(2.4) is exactly Definition 5's `J` after
writing `s=(t_1,...,t_{k-1})`, `u=t_k`, `v=t'_k`:

```
J(G,H) = sum_{m,m'} int_{|s|<=max(A_m-eps,A_{m'}-eps)}
         [ int_{|s|+u in [a_{m-1},a_m)} G(s,u) 1_{S_m}(s,u) du ]
         [ int_{|s|+v in [a_{m'-1},a_{m'})} H(s,v) 1_{S_{m'}}(s,v) dv ] ds.
```

Here `a_m=A_m+eps`, the outer condition is `<= max(A_m-eps,A_{m'}-eps)` (not
`+eps`), and the shell condition is on the total `|s|+u`, not on `u` alone.
The indicator `1_{S_m}` correctly supplies the active-set caps; `[0,1]`
bounds are harmless since `F` is supported on T_k and total<1. The bilinear
form and summation order are correct.

Consequently (2.13) is the correct M2:

```
(M2)_{i,j} = k(1-c1) sum_{m,m'} J_{m,m'}(G_i,G_j)
             - k c2 sum_m int_{S_m cap {|t_hat k|>A_m-eps}} G_i G_j .
```

At `c1=c2=0` this reduces to `M2 = kJ`, and
`c^T M2 c / c^T M1 c = k J(F)/I(F)>1`; the factor k is on both J and K
terms as in the paper, and `M1` has no factor k. Equations (2.13)–(2.15) are
correct.

I did not find any sign/factor error in the prover's M2 formula.

---

## 4. Degeneration check

I ran

```
python tmp/round27/prover/degeneration_check.py
```

It exited 0 and printed

```
J_hybrid_shells = 162/15625
J_standard      = 162/15625
exact equality PASS
```

I also evaluated the standard integral independently:
`S=3/5`, `int_0^S ((S^2-s^2)/2)^2 ds = 162/15625`. The script's shell
enumeration is correct for this aligned partition.

Mathematically, after dropping caps `delta` no longer appears; as `eps -> 0`
the outer condition `|s| <= max(A_m-eps,A_{m'}-eps)` becomes automatic for
all relevant `u,v>0` because a shell with `|s|+u < A_m+eps` has `|s|<A_m`
(and the shell sum covers `[0,S)`), so `J` becomes
`int_{|s|<=S}(int_0^{S-|s|}F(s,u)du)^2 ds`, the ordinary `J_1`. For finite
`eps>0` this equality is not exact: the outer cutoff removes an `O(eps)`
boundary strip and `K_∂` lives there; dominated convergence gives
`K_∂ -> 0` for `F in L^2`. The prover's statements are correct. Note the
numerical instance `S=3/5` (and the formal `S=1` limit) lies outside
Definition 1's allowed `A_n<1/2-eps` and `delta>0`; it is a formal limiting
check, not an admissible theorem parameter, which is how the report presents
it.

---

## 5. Specific corrections / caveats (do not change ACCEPT)

1. **Prover's p.31 quote is inaccurate.** `hybrid_M2_formulas.md` lines 45 and
   210 say the `(M2)_{i,j}` *second* (K) line contains `t'_i`. The actual TeX
   line 1766 K line uses `t'_k`, not `t'_i`. The `t'_i` appears in the
   **first** (J) line's conditions, where it is accompanied by a `t_i` vs
   `t_k` mismatch between condition and integrand/measure. The prover should
   fix this attribution and add the first-line index mismatch to its list of
   typos. The main diagnosis for Definition 5 and the repair `K_∂` are
   unaffected.
2. The `t'_k -> t_k` correction for Definition 5's `K` is strongly supported
   by Lemma 1, but it is not a correction the author has printed. For a
   general `c_2 !=0` argument it should be confirmed or declared explicitly
   as a proof-consistent reading. The final `c_2=0` result is independent of
   it. The prover states this caveat correctly.
3. `K_∂` is the diagonal boundary contribution from the proof-level `K_i`.
   It is not a literal algebraic complement such as `J_std-J_finite`; the
   text should avoid suggesting an exact `J+K=J_std` identity for finite
   eps. Both the missing outer strip of J and `K_∂` are `O(eps)` and vanish
   as eps->0, which is all the proof needs.
4. `B^*(j,j')=(1-eps_0)max(A_j-eps,A_{j'}-eps)` is the proof-level threshold;
   Definition 5 has no `(1-eps_0)`. The prover's remark about this is correct.
5. The `state_space_counts.py` numbers in §4 of the prover report, and the
   final k=49 numerical claims, were not part of this audit. The report
   explicitly says there is no certified k=49 M1/M2 vector; that scope
   statement is correct.
6. No public docs were modified by me; only `tmp/round27/verifier/` was
   written.

---

## 6. Reproduce

```powershell
python tmp/round27/prover/degeneration_check.py
python tmp/round27/verifier/independent_degeneration.py
```

Outputs: `degeneration_check_output.txt`,
`independent_degeneration_output.txt`.

## Bottom line

**ACCEPT.** The prover correctly identifies a literal undefined-`t'_k` defect
in Stadlmann's Definition 5 `K` (and the missing `dt'_k` in the printed
`K`-part of `(M2)`). It is a coordinate/subscript typo, not a deep
mathematical failure: the proof's diagonal `K_i` gives the natural repair
`K_∂` with the correct factor `k` and threshold `A_m-eps`; the paired `J`
threefold formula and the `eps->0` degeneration are correct. The final
`c_2=0` route is unaffected, and the report's caution/scope is appropriate.
The prover should fix its misattribution of `t'_i` to the p.31 second line
and add the p.31 first-line `t_i/t_k` mismatch to the correction list.
