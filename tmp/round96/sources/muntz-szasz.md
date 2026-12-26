# Anchor: Müntz theorem (Müntz–Szász)

- Date fetched: 2026-12-26
- Fetch method: arXiv e-print source (curl), `SATPAPERFINAL.tex` verbatim below.
- Source URL: https://arxiv.org/abs/0710.3570 — J. M. Almira, "Müntz Type
  Theorems I" (survey, arXiv:0710.3570v1, 2007).
- Raw source kept at: tmp/round96/raw/muntz-src/SATPAPERFINAL.tex

## Verbatim quote (LaTeX, source lines 276–290)

```latex
\begin{theorem}[M\"{u}ntz, 1914]\label{muntzproof} Let\textbf{\ }$\Lambda =(\lambda _{i})_{k=0}^{\infty
}$, $0=\lambda _{0}<\lambda _{1}<\cdots $, be an increasing
sequence of non-negative real numbers. Then
$\Pi (\Lambda )={\rm span}\{x^{\lambda _{k}}:k=0,1,\ldots\}$, the
\dword{M\"{u}ntz space associated to $\Lambda$}, is a dense subset
of $C[0,1]$ if and only if
\begin{equation}\label{harmonic}
\sum_{k=1}^{\infty }\frac{1}{\lambda _{k}}=\infty .
\end{equation}
\end{theorem}
```

## Usage note for round96

Müntz–Szász with Λ = ℕ (λ_k = k) gives density of polynomials in C[0,1]
(Weierstrass, since Σ 1/k = ∞) — this is DENSITY only: it says finite
linear combinations of monomials can approximate, never that a single
superpolynomially decaying sequence (a_k) solves the infinite interpolation
system exactly. Round96 §2c uses this anchor to justify why "known
dense-subspace results give approximation, not exact solutions" (round42
referee audit §4.4 already made the same honest disclaimer). The convergence
side (Σ 1/λ_k < ∞ ⇒ proper closed span, Clarkson–Erdős 1943; not fetched)
is NOT used in any proof.
