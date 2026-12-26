# Round 36 — resolution audit of the revised paper (verifier2, second pass)

**Object:** `docs/papers/divisor-moment-parity-detectors.md` (revised 2026-12-26), plus the
retraction banners now present in `tmp/round36_theory/prover.md` and
`tmp/round36/sieve/parity_divisor_moments_note.md`.
**Verdict:** the rewrite fixes every defect of the first audit. One genuine new error
(E1) and four minor items (E2–E5) remain. No over-claim survives.

---

## 1. What is now correct (spot-checked)

| Item | Status |
|---|---|
| §2.1 (2.2)–(2.4): `Σ_k c_k Q(k)=Q'(0)` by differentiating the interpolation formula; explicit `c=(-1,1)` (C=1), `c=(-5/2,4,-3/2)` (C=2) | **correct** (recomputed for C=1..8) |
| (2.5): `Σ_k c_k d_k(p²)=1/2` for C=2 | **correct** (`-5/2 + 12 - 9 = 1/2`) |
| §2.2 (2.7), (2.9), Corollary 2.2 incl. `(4^r+2^r)/2 > 3^r` (r≥2) | **correct** |
| §2.2 "on squarefree `n` one has `τ(n)²=d_4(n)`" caveat | **correct**, and it fixes audit D-item on Corollary 2.2 |
| §3: Walsh *does* give the smooth global combination (3.3); the obstruction is that (3.3) is the wrong object; the `k=l=C+1` term has main term `x(log x)^{2C}` | **correct** (that term is the unique one with maximal log power `k+l-2 = 2C`, coefficient `c_{C+1}²ℳ_{C+1,C+1}(2) > 0`) |
| §4 (4.4)–(4.5): exact restricted double-moment identity `Σ_{k,l}c_kc_lM_{k,l}=N_{1,1}` | **correct** (`M_{k,l}=Σ_{r,s}N_{r,s}k^rl^s`, then `Σ_kc_kk^r=δ_{r,1}`) |
| (4.6): `N_{1,1}=π₂(x)+O(x^α)` | **correct** (excluded pairs are `(p,p+2)` with `p≤z`, i.e. `O(z/log z)`) |
| (4.7)–(4.8) accuracy ledger: `E_{k,l}=o(x/log²x)` suffices because the `c_k` are fixed for fixed `C` | **correct** |
| (4.9): unrestricted second moment `≍ x(log x)²` | **correct** (Walsh main term with `k=l=2`) |
| (4.10)–(4.12): squarefree reduction via the **first-moment** bound `Σ_{m≤X}d_k(m)≪X(log X)^{k−1}` and `max d_l ≤ x^{o(1)}` → `x^{1−α+o(1)} = o(x/log²x)` | **correct** — this is exactly the repair the audit demanded (the old Cauchy–Schwarz route gave `x/p`, not `x/p²`) |
| §5 G1 threshold `δ > k+l` (⇒ `δ>2` for `k=l=1`, `δ>4` for `k=l=2`) | **correct** — error `x(log)^{k+l−2−δ}` must be `o(x(log)^{−2})` ⇔ `k+l−2−δ < −2` ⇔ `δ>k+l` |
| §5 G2 / G3: majorant-vs-evaluation, `2e^{−γ}` and `4e^{−2γ}` constant gaps, exact cancellation invisible to termwise main terms | **correct** and now the core of the note |
| Status line, abstract, §6: no conditional implication claimed; retraction banners in both tmp files | **consistent** |

**Correction to my own first audit.** My first report wrote, in the *unsieved* setting,
"the requirement is `δ > k+l−2`". That was off by two: the unsieved threshold is `δ>k+l`
(the `k+l−2` threshold applies only *after* a sieve density factor `log^{−2}`, as in the
prover's §4.2). The revised paper's G1 states the correct `δ>k+l`; no change needed there.

---

## 2. Remaining defects

### E1 (real error — §5, last paragraph)

> "taking the Selberg level \(R\asymp z\) would put the sieve parameter at a boundary value;
> one should choose a smaller level such as \(R=z^{1/3}\)."

This is backwards. With the Selberg convention (`λ_d` supported on `d ≤ R`, so the moduli in
the quadratic form are `[d,e] ≤ R²`, effective level `D=R²`), the sieve parameter is
`s = log D/log z = 2 log R/log z`:

| level | `s` | usable? |
|---|---|---|
| `R = z` | `2` | boundary (as the paper says) |
| `R = z^{1/3}` | `2/3` | **far worse** — fundamental lemma vacuous |
| `R = z^{1+ε/2}` | `2+ε` | usable (fundamental lemma) |
| `R = z^{1.22}` | `2.44` | usable (β-sieve) |

So one needs a **larger** level (`D > z²`, i.e. `R > z`), or a smaller `z` relative to the
level — not a smaller level.

**Suggested replacement.** "Taking the Selberg level \(R\asymp z\) would put the sieve parameter
at the boundary value \(s=\log D/\log z=2\) (with effective level \(D=R^2\)). To stay away
from the boundary one needs \(R>z\) (equivalently \(D>z^{2}\)), while keeping the moduli
\([d,e]\le R^2\) inside the hypothesized range \(q\le x^\theta\); e.g. take \(z=x^\alpha\) with
\(\alpha<\theta/2\) and \(z<R\le x^{\theta/2}\). In any case this does not repair
(G1)–(G3)."

### E2 (minor — §5 G2)

> "At \(z=x^{1/2}\), the number of \(z\)-rough \(n\le x\) is \(\pi(x)+O(1)\sim x/\log x\)"

`+O(1)` is false: the count is \(1+\pi(x)-\pi(x^{1/2})=\pi(x)+O(x^{1/2})\). The asymptotics
used (\(\sim x/\log x\) versus the density model \(2e^{-\gamma}x/\log x\)) are unaffected, so
this is a slip in the error term only. Fix to "\(=1+\pi(x)-\pi(x^{1/2})=\pi(x)+O(x^{1/2})\)".

### E3 (internal inconsistency — §4 (4.9) versus §3)

(4.9) is stated with the **sharp cutoff** `∑_{n≤x}`, while §3 correctly records that Walsh
gives "no control when `Φ` degenerates to a sharp cut-off". Either write (4.9) with the smooth
weight, or append "(the sharp-cutoff form requires a standard smoothing argument, which is
not supplied by [W26])".

### E4 (nitpick — §4 (4.10)–(4.12), second case)

> "The case \(p^2\mid n+2\) is the same after shifting \(n\mapsto p^2m-2\) and using the
> first-moment bound for \(d_l(m)\)."

The bound actually needed is the first moment in a linear progression,
\(\sum_{m\le X}d_k(p^2m-2)\ll X(\log X)^{k-1}\), with `k` and `l` playing opposite roles;
it follows by writing \(d_k(N)=\sum_{e\mid N}d_{k-1}(N/e)\) and counting
\(\#\{m\le X: e\mid p^2m-2\}\le X/e+O(1)\). Worth one more sentence, since the whole point of
(4.10)–(4.12) is that the *first-moment* (not Cauchy–Schwarz) route is the correct one.

### E5 (nitpick — §3 (3.4))

"it has the positive coefficient \(c_{C+1}^2\)" — \(c_{C+1}\) itself alternates sign
(`c_2=1`, `c_3=-3/2`, `c_4=11/6`, `c_5=-25/12`, …), so write "the coefficient \(c_{C+1}^{2}>0\)".
If one wants full rigour: `c_{C+1}\ne0` for `C=1,\dots,8` (checked), and in the exceptional
hypothetical case `c_{C+1}=0` the dominant log power would be `2C-1` instead of `2C`; the
qualitative conclusion (global sum `≫ x/log²x`) is unaffected.

### E6 (optional strengthening — G3)

One sentence would make G3 self-contained: from (4.4), `M_{k,l}` is a **polynomial in
(k,l) with integer coefficients** `N_{r,s}`; hence any usable predicted main term
`M*_{k,l}` must reproduce that polynomial structure, not a smooth function of `k,l` — which
is what a "local density" main term does not do.

---

## 3. Status after these edits

With E1–E5 fixed, the paper is a correct, appropriately hedged research note:
algebraic detectors (§1–§2), the precise description of what Walsh does and does not give
(§3), an exact restricted-moment ledger and a correct elementary squarefree reduction
(§4), and an explicit statement of the three gaps that block any AP-Walsh route (§5).
It claims no twin-prime implication, no `H_1` bound, and no conditional reduction — and
that is now the mathematically defensible position.
