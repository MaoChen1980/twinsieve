# Anchor: Abel's theorem (summability form) and its non-converse

- Date fetched: 2026-12-26
- Fetch method: MCP web reader (page text capture), en.wikipedia.org.
- Source URL: https://en.wikipedia.org/wiki/Abel%27s_theorem
- Raw page text kept at: this file (extract below); no separate raw file (the
  captured text of the relevant section is quoted in full).
- Round-98 usage: ONLY for the erratum to round-96 `proof.md`'s
  "necessarily Σ_k|a_k| = ∞" line in the sharpened-residue paragraph
  (round98 proof.md Prop 98.6). Not load-bearing in any proof of the main
  theorem (Theorem 98.3), which uses only dominated convergence
  (absolute convergence at every moment).

## Verbatim quotes (page text, 2026-12-26)

On the theorem itself:

> "In mathematics, **Abel's theorem** for power series relates a limit of a
> power series to the sum of its coefficients. It is named after Norwegian
> mathematician Niels Henrik Abel, who proved it in 1826.
>
> Let the Taylor series G(x)=Σ_{k=0}^∞ a_k x^k be a power series with real
> coefficients a_k with radius of convergence 1. Suppose that the series
> Σ_{k=0}^∞ a_k converges. Then G(x) is continuous from the left at x=1,
> that is, lim_{x→1^-} G(x) = Σ_{k=0}^∞ a_k."

*(Correction 2026-12-26, round-98 writer, post-audit C-3 (cosmetic): the
formal statement above originally omitted the hypothesis clause "with
radius of convergence 1"; it has been inserted to match the source page
verbatim.)*

On the (non-)converse — the load-bearing quote for the erratum:

> "Converses to a theorem like Abel's are called Tauberian theorems: There
> is no exact converse, but results conditional on some hypothesis."

Also captured (Stolz-sector refinement, Ahlfors attribution):

> "The same theorem holds for complex power series G(z)=Σ a_k z^k, provided
> that z→1 entirely within a single Stolz sector, that is, a region of the
> open unit disk where |1−z| ≤ M(1−|z|) for some fixed finite M>1."

## Usage note for round98

Round-96 `proof.md`'s sharpened-residue paragraph claimed any Abel-variant
solution "necessarily has Σ_k|a_k| = ∞ — otherwise Theorem A applies once
classical convergence is restored by Abel's theorem". That inference needs
the CONVERSE direction (Abel-summability of Σ a_k k^n ⟹ convergence of
Σ a_k k^n, for an ℓ¹ sequence), which does not exist in general: per the
quoted passage, only Tauberian hypotheses (e.g. Tauber's o(1/n) condition)
give converses, and no such hypothesis is available for the moment series.
Hence the round-96 necessity claim is unsupported; round-98's solution
(Theorem 98.3) is an explicit ℓ¹ (indeed rapid-decay) sequence whose moment
series converge absolutely AND whose Abel jets are correct — no contradiction
with anything, because the converse was never a theorem.
