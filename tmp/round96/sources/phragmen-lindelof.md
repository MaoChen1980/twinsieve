# Anchor: Phragmén–Lindelöf principle (strip interpolation form)

- Date fetched: 2026-12-26
- Fetch method: arXiv e-print source (curl), `main.tex` extracted verbatim below.
- Source URL: https://arxiv.org/abs/2502.13282 — Andrew Fiori (sole author,
  v1–v3), "A Note on the Phragmén–Lindelöf Theorem" (arXiv:2502.13282,
  v1 2025-02-18, v3 2026-01-06; **the fetched e-print is v3, not v1 as
  previously stated**). **[Corrections, round96 audit finding 9: this record
  previously credited "A. Fiori, N. Gafni, A. Simoni" — a misattribution; the
  actual sole author across v1–v3 is Andrew Fiori (abs pages for v1 and v3;
  raw `main.tex` line 72: `\author[A. Fiori]{Andrew Fiori}`). The earlier
  "published J. Number Theory / ScienceDirect S0022247X26000168" claim was
  unverified and is dropped.]** The theorem below is attributed in-text to
  Rademacher (cite[Theorem 2]{Rademacher}) as its classical ancestor.
- Raw source kept at: tmp/round96/raw/pl-src/main.tex (v3, file dated
  2026-01-07 — consistent with v3, not v1).

## Verbatim quote (LaTeX, source lines 106–130)

```latex
\begin{theorem}[Phragm\'en-Lindel\"of principle]\label{thm:phrag}
Let $a$ and $b$ be real numbers and let $G_1,\ldots, G_r$ be complex functions that are
holomorphic for ${\rm Re}(s)\in [a,b]$, have $\overline{G_i(s)}=G_i(\overline{s})$, and
satisfy the following growth condition for all $\sigma\in[a,b]$
\[ C_1\exp \left(-C_2 e^{C_3|t|}\right) < |G_i(\sigma + it)|\]
for some  $C_1,C_2>0$ and $0<C_3<\frac{\pi}{b-a}$.
Suppose that $f$ is a holomorphic function for ${\rm Re}(s)\in [a,b]$ and satisfies the
growth condition
\[
|f(\sigma + it)|<C_1\exp \left(C_2 e^{C_3|t|}\right)
\]
for $\sigma\in[a,b]$.
 Suppose that we have real numbers $\alpha_1,\ldots, \alpha_r\ge 0$ and
$\beta_1,\ldots,\beta_r \ge 0$ such that
\[
|f(a+it)| \leq
\prod_{i=1}^r \left|G_i(a+it) \right|^{\alpha_i}  \]
and
\[
|f(b+it)| \leq
\prod_{i=1}^r \left| G_i(b+it)\right|^{\beta_i}.  \]
Finally, suppose that for $\sigma\in[a,b]$ and for all $t$ the function
$|G_i(\sigma+it)|$ is increasing in $\sigma$ if $\alpha_i>\beta_i$ and decreasing if
$\beta_i>\alpha_i$.
Then for $a \leq \sigma \leq b$, we have
\[|f(\sigma+it)| \leq
\bigg(\prod_{i=1}^r \left|G_i(\sigma+it)\right|^{\alpha_i}
\bigg)^{\frac{b-\sigma}{b-a}}
\bigg(\prod_{i=1}^r \left|G_i(\sigma+it)\right|^{\beta_i}
\bigg)^{\frac{\sigma-a}{b-a}} .
\]
\end{theorem}
```

## Usage note for round96 §2b

Round96 only uses the ELEMENTARY special case (two boundary lines, no auxiliary
G_i): if f is holomorphic on a <= Re s <= b, |f(a+it)| <= M_a e^{A_a}·(t-growth) and
|f(b+it)| <= M_b ..., and |f| <= C_ε e^{ε|t|} in the strip for every ε>0 with the
right order vs the interpolation exponent, then the log-convex interpolation bound
holds on the whole strip. In round96 §2b this elementary form is REPROVED BY HAND
(the e^{-εz²}-damping + maximum modulus on truncated rectangles argument is
self-contained and quoted only for the principle's name), because our f fails the
hypotheses in an instructive way — see proof.md Prop (2b.1)–(2b.3).
