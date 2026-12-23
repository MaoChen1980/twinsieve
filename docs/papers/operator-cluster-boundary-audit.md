# Boundary Audit of Two Candidate Operator Clusters for Sieve-Obstacle Quantification

**Abstract.** We audit two operator clusters that were proposed for the
quantification of sieve obstacles on twin primes, and we settle both with
exact finite computations rather than with heuristic modelling.

*Cluster 3* (the arithmetic derivative and the Hasse–Schmidt derivatives)
is shown to be **incapable of adding discriminative power** to the parity
channel that the sieve already uses. On the integer side, the arithmetic
derivative satisfies `D(n) ≡ Ω(n) (mod 2)` for every odd `n`, and the
survivor set of any `z`-rough sieve is odd; the two channels coincide
*identically*, not merely on average. On the function-field side the
Hasse–Schmidt derivative `D^{(k)}` satisfies `ker D^{(1)} = F_p[T^p]`
exactly, is constant on the cosets of `F_p[T^p]`, and therefore is **blind
in the Frobenius direction** — the very direction that generates the
"flat grey zone" the operator was supposed to attack. The blindness has an
exact order: `D^{(p)}(h^p) = h'(T^p)`, so the elimination stops precisely at
order `p − 1`.

*Cluster 4* (a Ruelle-type residue transfer operator) is shown to be a
**re-encoding** rather than a new channel: the transfer matrix is a
deterministic function of the state-conditional gap-residue profile, so
its spectrum cannot carry information beyond that profile. Empirically its
stationary distribution is within `χ² = 3.6·10⁻⁵` (mod 30) and
`1.4·10⁻⁴` (mod 210) of the uniform distribution.

Finally we run the decisive experiment for the residual dispersion deficit
measured earlier by the same project: conditioning the twin-gap
dispersion on the admissible residue class. The global deficit is
`8.28 %` of variance; the mean conditional deficit is `78.9 %` of it at
mod 30 (verdict: *mixed*) and `97.4 %` of it at mod 210 (verdict:
*higher-order effect*). The deficit therefore survives the finest lattice
conditioning available at this scale: it is **not** a low-order lattice
artefact.

Along the way we correct a genuine mathematical error: the Hasse–Schmidt
derivative obeys the Leibniz rule **without** binomial coefficients,
`D^{(k)}(fg) = Σ_j D^{(j)} f · D^{(k−j)} g`. The frequently quoted form
with `C(k,j)` belongs to the *ordinary* derivative and fails already at
`f = g = T`, `k = 2`, in every characteristic. We keep the failing form in
the code as a permanent negative control.

**Scope.** Everything below is an exact algebraic identity, an exhaustive
finite computation, or a direct measurement on 58 980 twin pairs. Nothing
here is a proof or disproof of the twin prime conjecture, no sieve constant
is improved, and no claim of literature novelty is made.

---

## 1. Why these two clusters, and what "audit" means here

A recurring methodological question in sieve-obstacle work is: *given a
candidate new "channel" — an extra arithmetic function, an extra operator,
an extra dynamical system — does it actually see anything the existing
channels do not already see?* Merely exhibiting a coupling between two
quantities is not sufficient: a channel that is a function of the
factorisation of the survivor is, on the survivor set, a re-encoding of the
existing multiplicative closure.

This paper asks that question of two concrete candidates that were
proposed inside the `twinsieve` project (`docs/REPORT.md` §12.1.2) and had
previously been neither implemented nor tested:

* **Cluster 3** — the *arithmetic derivative* `D` on `ℤ`
  (`D(p) = 1`, `D(ab) = aD(b) + bD(a)`) together with the higher
  Hasse–Schmidt derivatives `D^{(k)}` on `F_p[T]`. The promised deliverable
  was an asymmetric coupling law between `D mod q` and the parity of
  `Ω(u)`, plus an exact order formula for how far a differential operator
  removes the flat grey zone of the function-field laboratory.
* **Cluster 4** — a Ruelle-type transfer matrix `T_M` on residue classes
  whose second eigenvalue was supposed to correspond quantitatively to the
  residual variance deficit (8.3 % at `x ≤ 10⁷`) left over after hard-core
  zero-mean calibration in the same project.

The audit has three parts: exact identities with exhaustive machine
verification (cluster 3), a structural redundancy argument with a spectral
measurement (cluster 4), and one decisive measurement that attributes the
residual deficit (both).

## 2. Cluster 3, integer side: `D` is inside the multiplicative closure

### 2.1 The closed form

For every `n ≥ 1`

```
D(n) = Σ_{p | n} v_p(n) · (n / p) .
```

This is immediate from the Leibniz rule applied to the prime
factorisation `n = Π p^{v_p(n)}`: `D(p^a) = a p^{a−1}`, and the rule is
additive across distinct primes. The implementation
(`twinsieve/arithderivative.py`) computes this closed form and compares it
against an *independent oracle* — the recursion
`D(ab) = aD(b) + bD(a)` applied to the factorisation tree — over the whole
square `1 ≤ a, b ≤ 200` and on a seeded random sample of 20 000 pairs.

**Result (machine-checked).** No mismatch anywhere: the closed form and
the recursion agree on every tested pair, and `D(n)/n = Σ_p v_p(n)/p`
holds exactly as a rational.

### 2.2 The parity statement

Write `n = 2^e · m` with `m` odd. Then

```
D(n) ≡ Ω(n)   (mod 2)   if n is odd,
D(n) ≡ 1      (mod 2)   if n = 2m with m odd  (v₂(n) = 1),
D(n) ≡ 0      (mod 2)   if 4 | n.
```

*Proof.* If `n` is odd, every `n/p` is odd, so `D(n) ≡ Σ_p v_p(n) = Ω(n)`
mod 2. If `n` is even, every term with `p | m` carries an even factor
`n/p` and vanishes mod 2; the only surviving term is `e·(n/2) = e·2^{e−1} m`,
which is odd exactly when `e = 1`. ∎

The audit classifies all `n ≤ 2000` into the three classes (1000 odd,
500 with `v₂ = 1`, 500 with `v₂ ≥ 2`) and finds **zero** odd integers
where `D mod 2` and `Ω mod 2` disagree. The disagreements are precisely the
even integers with `v₂(n) = 1` (20 explicit witnesses are recorded in the
result file, e.g. `n = 6`, `10`, `14`).

### 2.3 Consequence for sieving

For every `z ≥ 2` the `z`-rough survivor set consists of odd integers.
Therefore

> **Proposition 1.** On the survivor set of any `z`-rough sieve, the
> channel `D(n) mod 2` is *identical* to the channel `Ω(n) mod 2`. The
> arithmetic derivative adds **no incremental discriminative power** to
> the parity device.

This is the audit verdict for the integer side of cluster 3. The
arithmetic derivative is a classical and non-trivial object, but as a
sieving channel it lies strictly inside the multiplicative closure that
the sieve already uses. Note that `D` is *not* a multiplicative function —
it is a derivation — so the failure is not the trivial one; it is the
sharper statement that its *only* parity-level information is the parity
of the factor count on the set the sieve actually works on.

## 3. Cluster 3, function-field side: the Frobenius blind spot is exact

Let `p` be prime and let `D^{(k)}` be the Hasse–Schmidt derivative over
`F_p[T]`,

```
D^{(k)} ( Σ_i a_i T^i ) = Σ_{i ≥ k} a_i C(i,k) T^{i−k}.
```

### 3.1 Four exact statements

1. **`D^{(k)}(h^p) = 0` for `1 ≤ k ≤ p − 1`.** By Lucas' theorem
   `C(pj, k) = 0 (mod p)` for `0 < k < p`.
2. **`ker D^{(1)} = F_p[T^p]` exactly.** `D^{(1)} f = 0` iff every
   non-constant coefficient of `f` sits at a degree divisible by `p`.
3. **Coset constancy.** `D^{(k)}` is constant on the cosets of
   `F_p[T^p]` for `1 ≤ k ≤ p − 1`: if `f ≡ g (mod T^p)` then
   `D^{(k)} f = D^{(k)} g`.
4. **Exact failure order.** `D^{(p)}(h^p) = h'(T^p)`, which is non-zero for
   generic `h`. Hence the elimination of the `p`-th-power direction stops
   exactly at order `p − 1`.

Statement 2 is verified in *both* directions over the complete
enumeration of `F_p[T]` up to the stated degree. Statement 4 is the
"exact order formula" that the project asked for.

> **Proposition 2.** For every prime `p`, the Hasse–Schmidt derivative
> `D^{(k)}` is blind in the Frobenius direction for `1 ≤ k ≤ p − 1`, and
> the blindness has sharp order `p − 1`.

The consequence for the function-field laboratory is direct and negative:
the flat grey zone is generated precisely by the Frobenius direction, and
`D^{(k)}` cannot see that direction at all until order `p`, where it has
already stopped being useful (it acts as the ordinary derivative there).
An exact order formula exists, but it certifies the *failure* of the
proposed operator, not its power.

### 3.2 The Leibniz rule — a correction

The Hasse–Schmidt derivative satisfies

```
D^{(k)} (f g) = Σ_{j=0}^{k} D^{(j)} f · D^{(k−j)} g          (no binomial coefficients)
```

This is Vandermonde's identity applied to the monomials
(`D^{(k)} T^n = C(n,k) T^{n−k}`), so it holds over `ℤ` and hence in every
characteristic.

The form

```
D^{(k)} (f g) = Σ_{j=0}^{k} C(k,j) D^{(j)} f · D^{(k−j)} g
```

is the **ordinary** Leibniz rule and is **wrong** for the Hasse–Schmidt
derivative. The smallest counterexample is `f = g = T`, `k = 2`:

```
D^{(2)}(T²) = C(2,2) = 1,
C(2,0)·D^{(0)}T·D^{(2)}T + C(2,1)·D^{(1)}T·D^{(1)}T + C(2,2)·D^{(2)}T·D^{(0)}T = 0 + 2 + 0 = 2,
```

a difference of `1`, which is non-zero in **every** characteristic
(in characteristic 2 the binomial form gives `0`, so the difference is
`−1 ≡ 1`).

> **Correction (old → new).** An earlier implementation of
> `hs_leibniz_residual` in this project used the binomial form. The
> negative control `hs_binomial_leibniz_residual((0,1), (0,1), 2, p)`
> exposed it; the implementation was corrected to the binomial-free form,
> and the failing form is retained in the code as a permanent negative
> control so that the error cannot silently return.

We report this correction explicitly because a wrong Leibniz rule would
have produced a wrong statement 3 in a paper, and because the audit
methodology — *always keep the failing variant as a test* — is what caught
it.

### 3.3 Exhaustive verification

`frobenius_audit(p, degree)` enumerates **all** polynomials of degree
`≤ degree` over `F_p` and checks statements 1–4, the general-pair Leibniz
rule, and the negative control. Results of the published run:

| `p` | degree | `#polys` | kernel size | expected | elimination order | Leibniz pairs | binomial form fails |
|---|---|---|---|---|---|---|---|
| 2 | 5 | 64 | 8 | 8 | 1 | 8 192 | yes |
| 3 | 3 | 81 | 9 | 9 | 2 | 12 288 | yes |
| 5 | 2 | 125 | 5 | 5 | 4 | 12 288 | yes |

All six claims per `p` (`pth_powers_killed_up_to_p_minus_1`,
`kernel_exactly_Fp_Tp`, `blind_in_frobenius_direction`,
`leibniz_rule_holds`, `binomial_form_fails_as_documented`,
`exact_failure_at_order_p`) hold. Exhaustive enumeration over a fixed
degree is a complete verification *in those degrees*, not a proof for all
degrees; the proofs are given in §3.1–§3.2 and the enumeration is their
machine guard.

## 4. Cluster 4: the transfer operator is a re-encoding

### 4.1 Construction

Fix `M ∈ {30, 210}` and let `𝒜_M` be the set of residue classes `r (mod M)`
that are *admissible* for twin pairs, i.e. `gcd(r, M) = 1` and
`gcd(r+2, M) = 1`. These are enumerated independently by the code:

* `M = 30`: `{11, 17, 29}` — 3 classes, matching the project's existing
  constant;
* `M = 210`: 15 classes `{11, 17, 29, 41, 59, 71, 101, 107, 137, 149, 167,
  179, 191, 197, 209}`.

The state of the chain is the residue class of a twin-pair *start*; a
transition is a step between consecutive twin-pair starts. With

```
C(a → b) = #{ i : u_i ≡ a (mod M), u_{i+1} ≡ b (mod M) },
```

the transfer matrix is `P_M = D^{-1} C`, which is row-stochastic.

### 4.2 The redundancy witness

> **Proposition 3.** `P_M` is a deterministic function of the
> state-conditional gap-residue profile. Consequently two chains with the
> same profile have the same matrix and the same spectrum, and the
> spectrum is invariant under a relabelling of the states.

The implementation verifies both halves mechanically:

* *same profile ⇒ same matrix* — the matrix is rebuilt from the profile
  and compared entry by entry;
* *spectrum invariant under state relabelling* — the spectrum of `P_M`
  and of the matrix built with the classes in reversed order agree
  (complex spectra compared through `numpy.sort_complex`, so the comparison
  is on the multiset of eigenvalues, not on an arbitrary ordering).

Therefore the spectral data of `T_M` cannot be an *independent*
explanation of anything: it is a re-encoding of the profile, and the
profile is itself a finite statistic of the gap residues. Any
correspondence between "the spectral gap" and a dispersion statistic must
be re-examined for the possibility that it is an artefact of the
re-encoding.

### 4.3 Spectrum and stationary distribution

Published run, `x ≤ 10⁷` (58 980 twin pairs, 58 979 gaps):

| `M` | states | `γ` (gap to 1) | `γ₂` (2nd modulus) | unit-modulus eigenvalues | `χ²` vs uniform | max deviation |
|---|---|---|---|---|---|---|
| 30 | 3 | `−6.7·10⁻¹⁶` | 0.93886 | 1 | `3.63·10⁻⁵` | 2.58·10⁻³ |
| 210 | 15 | `1.6·10⁻¹⁵` | 0.80523 | 1 | `1.44·10⁻⁴` | 2.36·10⁻³ |

The leading "gap" `γ` is numerically zero (at the level of the
double-precision eigenvalue computation), i.e. the chain is essentially
unmixed; the stationary distribution is indistinguishable from uniform at
the `10⁻⁵`–`10⁻⁴` level in the `χ²` statistic, and no state is
unvisited.

So the empirical content of cluster 4 is: **there is no class-mixing
structure to be found at mod 30 or mod 210**, and the spectrum of the
transfer operator is a re-encoding (Proposition 3). The proposal that
`γ₂` "corresponds quantitatively" to the dispersion deficit is therefore
unsupported: the quantity is both redundant (Proposition 3) and, at this
scale, uninformative (near-uniform stationary distribution).

## 5. The decisive experiment: where does the residual deficit live?

The project had measured a residual deficit of the twin-gap dispersion
after hard-core zero-mean calibration: **8.3 % of the variance**
(`std_z` ratio 0.95771 ⇒ `1 − ratio = 4.23 %` of the standard deviation,
`1 − ratio² = 8.28 %` of the variance). Two competing explanations were
open: a *low-order lattice effect* (the mod-30 / mod-210 grid structure
distorting the gap statistics) or a *higher-order effect*.

The test: **condition on the admissible residue class.** Inside one
admissible class mod `M`, the twin-pair starts form their own renewal
process living on the `M`-grid, with conditional mean gap

```
μ_r = (#classes) · log²(x) / (2 C₂),
```

and the correct null for such a sub-process is the same hard-core
(Hardy–Littlewood second order) null with **spacing `M`** rather than
spacing 6. We therefore extended the dispersion machinery with an
optional `spacing` parameter (default 6, so that the pre-existing
behaviour is bit-identical — verified by an A/B comparison against the
previous revision) and computed, for each class, the ratio of the
observed standard deviation to the null standard deviation.

Attribution rule (fixed in advance, thresholds `0.5` / `0.8` of the global
deficit): a conditional deficit below half of the global one means a
low-order lattice effect; above `0.8` means a higher-order effect;
otherwise mixed.

Published run (`x ≤ 10⁷`, 58 979 gaps):

| `M` | classes used | global variance deficit | mean conditional deficit | median | ratio (conditional / global) | verdict |
|---|---|---|---|---|---|---|
| 30 | 3 | 0.08280 | 0.06535 | 0.06877 | 0.7892 | **mixed** |
| 210 | 15 | 0.08280 | 0.08063 | 0.08899 | 0.9738 | **higher-order effect** |

Per-class variance deficits at mod 30: `0.08151` (class 11, 19 796 gaps),
`0.04576` (class 17, 19 673 gaps), `0.06877` (class 29, 19 506 gaps).
At mod 210 the fifteen classes range from `0.00576` (class 101, 3 905 gaps)
to `0.15815` (class 11, 4 071 gaps).

> **Proposition 4 (measurement).** The residual dispersion deficit is not
> explained by the mod-30 or mod-210 lattice structure. At mod 210 the
> mean conditional deficit retains `97.4 %` of the global deficit; at
> mod 30 it retains `78.9 %`.

**Interpretation, and its limits.** The deficit survives conditioning on
the finest lattice partition available at this scale, so it must be
attributed to a mechanism that is *not* a low-order congruence effect. The
candidates that remain — Maier-type irregularities of the sieve, higher
order correlations between gaps, or the local-mean model itself being
slightly mis-specified — are **not distinguished by this experiment**; the
experiment only removes one class of explanations. In particular, the
mod-30 verdict "mixed" indicates that the coarse partition still leaves
some class-level heterogeneity (the three mod-30 classes differ by a
factor `≈ 1.8` in their deficit), while the finer mod-210 partition shows
that this heterogeneity does not simply accumulate into a lattice-level
explanation.

The natural next step, which this audit does **not** perform, is to push
the conditioning to `M = 2310` and beyond, where the class sizes at
`x ≤ 10⁷` (≈ 300–400 gaps per class) are still large enough to estimate
the conditional dispersion.

## 6. A general-purpose ingredient: the twin-gap singular series

To build the class-conditional nulls above, we needed the Hardy–Littlewood
singular series of the *general* twin-gap constellation
`{0, 2, Mk, Mk+2}` as a function of `k`. We implemented a closed-form
local rule (`twin_gap_singular_series_many`) and validated it three ways:

* at `M = 6` it reproduces the quadruplet series **bit-for-bit**
  (max absolute difference `0.0`);
* at `M = 30` and `M = 210` it agrees with a brute-force product over
  local densities with relative error `≤ 2.71·10⁻¹⁴`;
* the local factors follow the rule `ν₂ = 1`; `ν₃ = 2`; `ν_p = 2` for
  `p ≥ 5` with `p | M`; `ν_p = 2` when `k ≡ 0 (mod p)`; `ν_p = 3` when
  `Mk ≡ ±2 (mod p)`; and `ν_p = 4` otherwise — and the rule is
  **translation invariant**, so it applies unchanged to the class-local
  shape `{r, r+2, r+Mk, r+Mk+2}`.

This ingredient is reusable: it gives the class-conditional null for
*any* modulus `M`, which is what a finer lattice study would need.

## 7. What this audit does and does not establish

**Established (exact or exhaustive).**

1. The closed form for `D` and its agreement with the Leibniz recursion
   (§2.1).
2. The parity theorem `D(n) ≡ Ω(n) (mod 2)` for odd `n`, hence Proposition 1
   (§2.2–§2.3).
3. `ker D^{(1)} = F_p[T^p]` exactly, coset constancy, and the sharp
   elimination order `p − 1`, verified exhaustively for `p = 2, 3, 5` in
   bounded degree (§3.1, §3.3).
4. The binomial-free Leibniz rule, with the smallest counterexample to the
   binomial form and the correction it forced (§3.2).
5. Proposition 3: the transfer matrix is determined by the profile and its
   spectrum is relabelling-invariant (§4.2).
6. Proposition 4: the residual deficit survives class-conditional
   decomposition (§5).

**Not established, and explicitly out of scope.**

* No proof or disproof of the twin prime conjecture; no statement about
  the parity barrier beyond the narrow, channel-level statement of
  Proposition 1.
* No improvement of any sieve constant (in particular nothing here bears
  on the unconditional upper bound for the twin-prime counting function).
* No asymptotic claim: all conditional-deficit numbers are measurements at
  `x ≤ 10⁷`, and the class-conditional sample sizes (3 889 – 4 071 gaps
  per mod-210 class) limit the resolution of the per-class deficits.
* No claim of literature novelty. The arithmetic derivative and the
  Hasse–Schmidt derivatives are classical objects; the questions asked
  here are project-specific and are stated as such.
* The identity `D(n) ≡ Ω(n) (mod 2)` on odd `n` is a one-line
  consequence of the closed form and is not claimed as new.

## 8. Reproduction

Single process, single thread (the machine is shared):

```
python run_operaudit.py --collect-max 10000000 --workers 1 \
    --k-max 1000 --out results/operaudit.json
```

Runtime on the reference machine (Python 3.13.13, numpy 2.5.2): 139 s
wall clock, of which 0.03 s is the twin-pair collection (58 980 pairs).
The published result file is `results/operaudit.json`
(SHA-256 `ac806c8e0f33a8624015d9d59af1767ba0f21f6ddc5bb48def5c56666187cb89`).
All nine top-level claims in that file are `true`.

Code: `twinsieve/arithderivative.py` (cluster 3),
`twinsieve/transfer.py` (cluster 4 and the conditional decomposition),
`twinsieve/singular.py` (the general twin-gap series),
`twinsieve/dispersion.py` (the `spacing` generalisation of the null
models). Tests: `tests/test_operaudit.py` (64 items, including the
negative controls and the boundary cases).
