# Round 30 verifier addendum — active-pattern J assembly

**Auditor:** independent verifier. **Date:** 2026-12-25.
**Audited files (SHA256):**

```
6B4F20CBC6AEAF222EF483CEEFEEB9491D1A73D818AF595285AC3175E495DC97  tmp/round30/prover/round30_j_assembly.md
228A801076F941A188A8162D3F0B22B4C3CEC134C1220AF180A182F14D660744  tmp/round30/prover/check_j_pattern.py
```

Wrote only under `tmp/round30/verifier/`.

## Verdict

**ACCEPT** for the final one-shell active-pattern J formula (1.3)–(1.4),
its max-condition handling, its active-cap groups, its reduction
(4.1)–(4.4) for G=H=1, and the k=2,k=3 checks. **This conclusion is
independent of the disputed T_{b,s} cap interpretation**: the J formula
uses Definition 5 directly with the Definition-1 active caps and does not
use the `(2.6)` "U-cap T_{b,s}" object.

One correction is needed in the wider report: §2.3's claim that the paper's
`T_{b,s}` should have the cap on the u-group is not supported by the source
(see `audit_tbs_assembly.md`). That issue does not contaminate this J
assembly.

---

## 1. Definition 5 specialization to the final one-shell support

Definition 5 (arXiv:2608.31126v1) has

```
J(G,H) = sum_{m,m'=1}^n int_{|s| <= max(A_m-eps,A_m'-eps)}
           [ int_{|s|+u in [A_{m-1}+eps,A_m+eps)} G(s,u) du ]
           [ int_{|s|+v in [A_{m'-1}+eps,A_{m'}+eps)} H(s,v) dv ] ds.
```

For the final one-shell case `m=m'=1`,
`M = A_1-eps = 253/1000 - 3/400 = 491/2000 = 0.2455`, and the bands are
`[a_0,a_1) = [0, 521/2000)`. The prover's (1.1) uses exactly these values,
with `|s|<=M`, **not** `|s|<=A_1+eps`. This is correct.

Since `G,H` are supported on `T_k`, each inner integral also has the active
set cap of Definition 1. Writing `s=(t_1,...,t_{k-1})`, for each fixed
`(s,u)` the active set is

```
I(s,u) = {i<=k-1 : s_i>delta} union ({k} if u>delta),
sum_{i in I} t_i <= B_{|I|} .
```

The active-pattern partition by

* `r = #{i<=k-1 : s_i>delta}`,
* `alpha = 1_{u>delta}`,
* `beta = 1_{v>delta}`,

with canonical shared active set `{1,...,r}` and multiplicity
`C(k-1,r)`, is exactly the permutation-orbit partition. The resulting
`D_{r,alpha,beta}` conditions in (1.3):

```
|s|<=M,  a_0<=|s|+u<a_1, a_0<=|s|+v<a_1,
sum_{i<=r}s_i + alpha*u <= B_{r+alpha},
sum_{i<=r}s_i + beta*v  <= B_{r+beta}
```

are exactly the Definition-5 bands plus the two independent layer caps.
No cap factors are missing, and the shared part is common to both layers.
The `s_i` active/inactive split is correctly `>delta` vs `<=delta` up to
measure-zero boundaries; `t_i<=1` is automatic from `|s|+u<a_1<1`.
The `r+alpha,r+beta<=6` clipping is valid for the final parameters: for the
final caps `B_m=17/100 (m>=3)`, if `m>=7` then every active coordinate is
`>delta=7/250`, so the active sum is `>7 delta=49/250=0.196>17/100`; such a
block is empty. This explains the cutoff; no nonzero block is omitted.
For general n the formula requires summing `(m,m')` and replacing `M`, bands
and `B` by the corresponding shell data; the text says this correctly and
does not claim to have done a multi-shell numerical calculation.

Thus (1.3)–(1.4) is a correct exact rewriting of Definition 5 for the final
one-shell case, and the claim "max condition is M=A_1-eps" is correct.

---

## 2. Finite-sum / C-D wiring

The coordinate shifts

```
s_i=delta+z_i (i<=r),   u=delta+x if alpha=1,  v=delta+y if beta=1
```

and the box inclusion-exclusion
`1_{0<=t<=delta}=1_{t>=0}-1_{t>=delta}` on the remaining small coordinates,
with signs `(-1)^{|J|+eps_u+eps_v}`, correctly turn each pattern into
nonnegative monomial integrals over a rational cone. The shift counts

```
q1 = r+|J| + alpha + (1-alpha)eps_u,
q2 = r+|J| + beta  + (1-beta)eps_v
```

are correct (shared active coordinates count for both layers; a shifted last
coordinate counts once for its own layer). The conditions in (2.2) correctly
distribute the `q_i delta` shifts into both total bands, into
`|s|<=M`, and into both active caps; the cap index stays `alpha`/`beta`
(not affected by eps_u/eps_v, which are only range-enforcement masks). The
binomial expansion and signs in (2.3) are the standard exact expansion.

The kernel in (2.8)-(2.9) is the same exact capped-simplex kernel as
Round 26's `Phi`:

```
Phi_{p,q}(T;C) = int_{|z|+|w|<=T, |z|<=C} z^p w^q dz dw
```

with the correct two cases (C>=T/full simplex Dirichlet, 0<C<T finite
binomial expansion) and the correct factors
`prod(p_i!)prod(q_j!)/((P+r-1)!(Q+s)!)`. The degenerate `r=0`/`s=0`
Dirichlet and `T<=0`/`C<=0` zero conventions are right. The C/D interface
identities (2.10) are the same as the verified Round-29 scaling identities
`Fs(...;delta/B)` and `Fb(...;delta/B)`; `ell=floor(B/delta)` matches
`m=floor(1/(delta/B))`. Thus the stated "C/D wiring" is mathematically
consistent where it uses the true C/D integrals.

**Caveat:** the §2.3 `(2.6)` object with the cap on the u-group is not the
paper's T_{b,s} (the paper's displayed formula and its two-region bounds
correspond to V=sum v < D; see the separate T_{b,s} audit). This does not
affect the active-pattern J formula, but the report's "proof-consistent Tbs"
claim must be corrected. Also, no explicit C/D-only implementation of the
general two-layer sum is supplied; the document gives the finite-sum
blueprint, not a new executable J backend. It says so.

---

## 3. Reduction for G=H=1: L(s) and the k=2,k=3 values

For fixed `s`, with `r=#{s_i>delta}`, `S_A=sum_{i<=r}s_i`, `t=a_1-|s|`
and `B_0=+infty`, the allowable u-length is

```
L(s) = 1_{S_A<=B_r} min(delta,t)
       + 1_{t>delta} [min(t, B_{r+1}-S_A)-delta]_+ .
```

This is correct: the `0<=u<=delta` part keeps active count r and requires
`S_A<=B_r`; the `delta<u<=min(t,B_{r+1}-S_A)` part has active count r+1 and
requires `S_A+u<=B_{r+1}`. Both layers use the same `L(s)` for G=H=1, so

```
J(1,1)=int_{s in [0,1]^{k-1}, |s|<=M} L(s)^2 ds.
```

I checked the k=2 piecewise reduction:
`L=3/20` on `[0,delta]`, `3/20-s` on `[delta,61/500]`, `delta` on
`[61/500,3/20]`, and 0 on `[3/20,M]`. Here `61/500=B_1-delta` and
`M=491/2000`. Integrating the piecewise square gives
`468719/375000000`, exactly the Round-27 final-support value and the
independent Round-27 hand check. The arithmetic in (4.4) is correct.

I re-ran `check_j_pattern.py`: exit 0 (SciPy emitted a max-subdivisions
warning on the 2D quadrature, but returned within the requested tolerance).
It prints

```
k=2 exact J(1,1)=468719/375000000  equal: True
k=3 quadrature J(1,1)=6.63140096247997e-05
Round27=9947101/150000000000=6.631400666666667e-05
diff=2.9581330332310862e-12
```

The k=3 value also agrees with Round-27's accepted exact final-support
`J[0][0]=9947101/150000000000` (I independently cross-checked Round-27's final
J matrices by QMC in the previous audit). The k=3 comparison is numerical
only, as the prover correctly states; the k=2 assertion is exact. This is a
shape check of the L(s) reduction, not a k=49 computation.

---

## 4. Does the J formula conflict with the Tbs cap issue?

No. The J formula (1.3)–(1.4) uses **both** layer caps from Definition 1
directly on the active set (shared active sum plus own last coordinate when
that layer's last coordinate is active). It never uses the disputed
"U<D-only T_{b,s}" block. Therefore the active-pattern J correctness is
independent of that correction.

The prover's §2.3/§3 prose that calls the u-cap `T_{b,s}` proof-consistent
should nonetheless be corrected alongside the tool-builder's report: the
paper's displayed T_{b,s} formula is the V<D version (minimal typo
r->s), and the author's intent should be confirmed rather than asserted.
The (2.6)–(2.9) formula may be a valid new mixed block with a U-cap, but it
is not the paper's T_{b,s} as printed. This is a correction to the
justification/naming, not to (1.3)–(1.4).

---

## 5. Scope

The report explicitly says no k=49 numerical J/M2/eigenvector/H1 result is
computed and that the final k=49 numerical certificate is not verified. It
does not claim to have finished the multi-shell or B19 case. I found no
contradictory k=49 or H1 claim. The handedness/route note `final c2=0` is
consistent with the known K-terminal ambiguity (Round 27).

---

## 6. Reproduce

```powershell
python tmp/round30/prover/check_j_pattern.py
```

Output: `prover_check_j_pattern_rerun.txt` (plus the original
`prover_check_j_pattern_output_before.txt`).

## Bottom line

**ACCEPT** for the prover's final one-shell active-pattern J formula,
max-condition value `M=A_1-eps`, the two Definition-1 active caps, the
finite shift/IE/C-D-kernel blueprint, the G=H=1 reduction, and the k=2,k=3
checks. The report should be corrected where it repeats the unsupported
claim that the paper's `T_{b,s}` has its cap on the large `u` group; the
actual J formula does not rely on that claim.
