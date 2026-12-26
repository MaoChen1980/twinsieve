# Anchor: Wiener algebra — terminology record (load-bearing content: NONE)

- Date fetched: 2026-12-26
- Fetch method: arXiv API query (`all:"Wiener algebra" AND all:"absolutely
  convergent Fourier"`), raw XML kept at `tmp/round98/raw/raw-arxiv-wiener-search.xml`.
- URLs: https://arxiv.org/abs/1310.3496 (Biswas–Jolly–Martinez–Titi, v1,
  2013-10-13); https://arxiv.org/abs/1108.2890 (Grishin–Skoryk, v1,
  2011-08-14); https://arxiv.org/abs/2603.03908 (Auxemery–Borichev–Zarouf,
  v1, 2026-03-04).
- Direct-to-Wikipedia attempts (WebFetch ×3, MCP reader ×2, curl ×~40 with
  retries) all failed this session with TLS/ECONNRESET or rate-limit errors;
  the three independent arXiv definitional quotes below were fetched instead
  and suffice, because the round-98 proofs use the Wiener algebra **as
  terminology only** (see Usage note).

## Verbatim definitional quotes (arXiv abstracts, fetched 2026-12-26)

arXiv:1310.3496v1 (Biswas, Jolly, Martinez, Titi — abstract, verbatim):

> "A key feature in the approach taken here is the choice of the Wiener
> algebra as the phase space, i.e., the Banach algebra of functions with
> absolutely convergent Fourier series, whose structure is suitable for the
> use of the so-called Gevrey norms."

*(Correction 2026-12-26, round-98 writer, post-audit C-2: an earlier version
of this record spliced a non-verbatim tail — "…suitable for the use of the
s[tandard iterative schemes]" — which does not appear in the abstract. The
tail above now matches the v1 abstract verbatim, checked against the raw
XML at `tmp/round98/raw/raw-arxiv-wiener-search.xml`. The load-bearing part
(the definition "Banach algebra of functions with absolutely convergent
Fourier series") was verbatim throughout; nothing mathematical changes.)*

arXiv:1108.2890v1 (Grishin, Skoryk — abstract, verbatim):

> "Let F(R^n) be the algebra of Fourier transforms of functions from L_1(R^n),
> K(R^n) be the algebra of Fourier transforms of bounded complex Borel
> measures in R^n and W be Wiener algebra of continuous 2pi-periodic
> functions with absolutely convergent Fourier series."

arXiv:2603.03908v1 (Auxemery, Borichev, Zarouf — abstract, verbatim):

> "…for rational functions $f$ in the Wiener algebra of absolutely convergent
> Fourier series … this inequality tells that the Wiener norm of such
> functions is bounded by their H^2-norm …"

## Usage note for round98 (mandatory)

Round-98 uses "Wiener algebra" ONLY as the name of the space
$W_{\mathrm{disc}}:=\{f=\sum_{k\ge0}c_k w^k:\ \sum_k|c_k|<\infty\}$ on the
closed unit disk (the Taylor-coefficient / disc variant of the above
fourier-series definition — the one-sided series version of the same
class; the boundary identification is the standard parametrization
$f(e^{i\theta})=\sum_kc_ke^{ik\theta}$). The ONLY properties of this space
used anywhere in `tmp/round98/proof.md` are:

1. $\sum_k|c_k|<\infty$ ⟹ the series converges absolutely and uniformly on
   $|w|\le1$, hence $f$ is continuous on $\overline{\mathbb D}$ — this is the
   Weierstrass M-test, listed as bedrock (round-96 §0 practice), proved by
   nothing fetched;
2. pointwise sums/products of absolutely convergent series are absolutely
   convergent (algebra property) — stated for context in proof.md Prop 98.7's
   discussion but NOT load-bearing there (flatness is transported by
   multiplication with $w$ via the ordinary product rule for the jets, not
   via Banach-algebra theory).

No Wiener–Lévy theorem, no Wiener norm inequality, no classical
Wiener-algebra theorem is load-bearing in round-98. The three quotes above
are recorded only to justify the terminology per the live-fetch gate.

## Related round-98 facts that SUPERSEDE the orchestrator's conjecture

- $Q(w)=\exp(-(1-w)^{-1/2})$ has $q\in s\subset\ell^1$ (P244(ii), audited),
  hence $Q\in W_{\mathrm{disc}}$: the orchestrator's Lead C(iii) premise
  "check whether Q ∉ Wiener" resolves OPPOSITE — proof.md Prop 98.7.
- The round-98 solution's $G(w)=\int_0^w(1-R)/t$ is a Wiener-algebra
  function ($a\in s$) with the exact boundary $C^\infty$-jet of
  $\lambda+\Log w$ at $w=1$ — proof.md Prop 98.6.
