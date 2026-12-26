# Anchor: Carlson's theorem (modern dichotomy form)

- Date fetched: 2026-12-26
- Fetch method: arXiv e-print source (curl, arxiv.org), single-file LaTeX source
  `CarlsonRefined_va1.tex`, extracted verbatim below.
- Source URL: https://arxiv.org/abs/2108.12846 (v1) — Armen Vagharshakyan,
  "A Refinement of Carlson's Theorem" (arXiv:2108.12846v1, 2021; sole author
  per abs page and e-print \author block). **[Correction, round96 audit
  finding 9: this record previously credited "M. Mitkovski, A. Poltoratski" —
  a misattribution; the actual sole author is Armen Vagharshakyan.]**
- Raw source kept at: tmp/round96/raw/carlson-ext-src/CarlsonRefined.tex
- Note: direct fetches of en.wikipedia.org failed from this environment (TLS reset);
  mathworld.wolfram.com renders formulas as images (not quotable). arXiv fetched fine.

## Verbatim quote (LaTeX, lines 64–80 of the source)

```latex
Carlson's theorem (see \cite{C}) estimates the growth of an analytic function along
the imaginary axis, provided that the function is zero at non-negative integers. Namely,
\begin{theorem}[Carlson]\label{tcarlson} Let $g$ be holomorphic in the closed right half plane,
\begin{equation}\label{chol}
    g\in Hol\left(Re(z)\geq 0\right),
\end{equation}
and let $g$ vanish at non-negative integers,
\begin{equation}\label{czeros}
    g(n)=0,\quad \text{for all } n\in \mathbb{Z}_+.
\end{equation}
Then the following dichotomy holds:
either $g\equiv 0$ or $g$ must grow substantially fast on the imaginary axis,
\begin{equation}\label{cgrowth}
    \limsup_{y\in \mathbb{R},|y|\to+\infty}
    \frac{\ln|g(iy)|}{|y|}\geq \pi.
\end{equation}
\end{theorem}
```

## Classical equivalent form used in round96 Action 2(a) (derived, not a separate source)

From the dichotomy form: if g is entire (hence holomorphic on Re z >= 0), vanishes at
all nonnegative integers, and ln|g(iy)|/|y| -> -infinity, i.e. |g(iy)| = o(e^{pi|y|})
along the imaginary axis (in particular if g has exponential type tau < pi as an
entire function), then g ≡ 0. This is the form round96 §2a applies; the paper cites
the original as F. Carlson's 1914 Uppsala dissertation (ref [C] in the paper:
"F. Carlson," bibliography line at source line 331) and notes the proof via
Luzin–Privalov boundary uniqueness (source line 293–295).

## round96 annotation (critical): the literal dichotomy form is FALSE without an
## interior growth condition

Read literally, the quoted Theorem 1.1.1 (holomorphic on closed right half-plane +
zeros at nonnegative integers, NO growth hypothesis inside the half-plane) is refuted
by:

    g(z) = e^{z^2} sin(pi z).

It is entire; g(n) = 0 for all n in Z_+; on the imaginary axis
|g(iy)| = e^{-y^2} |sinh(pi y)| ~ (1/2) e^{-y^2 + pi|y|}, so
limsup ln|g(iy)|/|y| = limsup(-|y| + pi) = -infinity < pi; and g is not identically
zero. Hence the fetched statement must be read inside a growth class (the paper's
own machinery: its Exp_{a,b} classes, its Theorem 1.1.2, and its Luzin–Privalov
derivation at source lines 228–295; the classical textbook form needs global
exponential type < pi). round96 §2a documents this and shows the type is NOT
controlled by superpolynomial decay (truncation types ln N -> infinity, exact).
round96's MAIN result does not use Carlson at all: it works on the LEFT half-plane
where absolute summability gives boundedness for free, and replaces the type-based
uniqueness by a Blaschke/Jensen zero-set uniqueness (self-contained, proof.md
Lemma A.1/A.2). **[Correction, round96 audit: the round-96 main result (Theorem
A) was REJECTED — convention conflation; the Blaschke/Jensen replacement
mechanism named here inherits that flaw and is inapplicable to Problem 2.5
(see proof.md banner, ledger P244/P245, docs/ROUND96-moment-kernel-counterexample.md).
The annotation itself — the literal dichotomy form is false without an interior
growth class, witnessed by e^{z^2} sin(pi z) — is verified and stands.]**
