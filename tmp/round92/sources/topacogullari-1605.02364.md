# Source record (round 92): Topacogullari arXiv:1605.02364 — LIVE fetch, closes the round-89 scouting gap

- **Fetched:** 2026-12-26 (round 92), two endpoints:
  1. https://arxiv.org/abs/1605.02364 (WebFetch: metadata + abstract excerpts)
  2. arXiv API `https://export.arxiv.org/api/query?id_list=1605.02364` via curl (verbatim abstract;
     raw XML saved as `tmp/round92/src_1605.02364.xml`, 1844 bytes). Single sequential API call
     (round 89's rate-limit incident was caused by a 5-call parallel burst; avoided here).
- **Why fetched now:** round 89's scouting (`tmp/round89/sources/failed-leads.md`) checked
  Topacogullari's 1506.02608 (d₃·d) and 1512.05770 (linear-factors variant) but NOT 1605.02364 —
  the one remaining title that could plausibly have improved the global binary (k=l=2) error
  exponent behind P239's corollary. This record closes that gap.

## Verbatim (arXiv API, `<summary>` field, raw file `src_1605.02364.xml`)

> We prove an asymptotic formula for the shifted convolution of the divisor functions $d_k(n)$
> and $d(n)$ with $k \geq 4$, which is uniform in the shift parameter and which has a power-saving
> error term, improving results obtained previously by Fouvry and Tenenbaum and, more recently,
> by Drappeau.

## Metadata (same API response, verbatim fields)

- TITLE: The shifted convolution of generalized divisor functions
- PUBLISHED: 2016-05-08T20:25:41Z
- ARXIV:JOURNAL_REF: Int. Math. Res. Not. 2018 (2018), no. 24, 7681-7724
  (DOI, from the abs page: https://doi.org/10.1093/imrn/rnx111)
- MSC: 11N37 (Primary), 11N75 (Secondary)

## Round-92 verdict

- The paper treats **d_k(n)·d(n) with k ≥ 4** — NOT the binary k=l=2 problem, and NOT any
  short-interval statement. It therefore does **not** change the best known global error for
  𝒯₂(x), which remains O_ε(x^{2/3+ε}) (DI82a via Drappeau Theorem B; see
  `sources/drappeau-thmB-1504.05549.md` and `sources/binary-adp-global-error-landscape.md`).
- Combined with the round-89 committed author search (exactly 5 Topacogullari papers on arXiv,
  none binary-k=2 and none short-interval), the scouting of this author is now complete.
