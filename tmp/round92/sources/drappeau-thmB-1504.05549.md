# Source record (round 92): Drappeau arXiv:1504.05549 — Theorem B (global binary ADP error x^{2/3+eps})

- **Role in round 92:** supplies the external exponent E(X) = O_eps(X^{2/3+eps}) that enters
  P239's corollary (the differencing barrier instantiated at the best known global error).
- **Provenance:** NOT re-downloaded (rule 1: archives already committed on disk are parsed locally).
  Original fetch: round 89, 2026-12-26 (abs page + ar5iv full text; see committed record
  `tmp/round89/sources/drappeau-1504.05549.md`; raw text `tmp/round89/drappeau_full.txt`).
- **URLs (original fetch):** https://arxiv.org/abs/1504.05549 ; https://ar5iv.labs.arxiv.org/html/1504.05549
- **Bibliographic:** Sary Drappeau, "Sums of Kloosterman sums in arithmetic progressions, and the
  error term in the dispersion method", Proc. Lond. Math. Soc. (3) 114 (2017), 684–732. arXiv:1504.05549v4.

## Local re-verification (round 92, 2026-12-26)

Grep hit in the committed full text: `tmp/round89/drappeau_full.txt` line 249 — `Theorem B`,
followed verbatim (raw HTML-math extraction, spacing artifacts as on disk):

> There holds:
>
> 𝒯 2 ​ ( x ) = ⁠ \displaystyle{\mathcal{T}}_{2}(x)= x ​ P 2 ​ ( log ⁡ x ) + O ε ​ ( x 2 / 3 + ε ) , \displaystyle\ xP_{2}(\log x)+O_{\varepsilon}(x^{2/3+{\varepsilon}}),
>
> ( [ DI82a ] ) , \displaystyle(\text{\cite[cite]{[\@@bibref{}{DI-BinDiv}{}{}]}}),

Cleaned form (identical to the round-89 committed record's verbatim quote):

> Theorem B. There holds:
> 𝒯_2(x) = xP_2(log x) + O_ε(x^{2/3+ε}),   ([DI82a]),
> 𝒯_3(x) = xP_3(log x) + O(x^{1−δ}),   ([Des82], [Top15]),
> 𝒯_k(x) = xP_k(log x) + O_k(x e^{−δ√(log x)}) for fixed k ≥ 4,   ([FT85]).
> Here ε > 0 is arbitrary, δ > 0 is some constant depending on k, and P_k is an explicit degree k polynomial.

Bibliography entry (same committed record, verbatim): "J.-M. Deshouillers and H. Iwaniec,
An additive divisor problem, J. London Math. Soc. (2) 26 (1982), no. 1, 1–14."

## Round-92 usage note

- Only the k=2 line is used, with E(t) := C_ε t^{2/3+ε} (monotone in t), as the input
  `|A_g(t) − M_g(t)| ≤ E(t)` to P239(ii). The paper contains **no** short-interval binary
  additive divisor statement (full-text survey recorded in the round-89 committed record).
- The paper's own applications (Titchmarsh divisor problem, τ_k(n)τ(n+1) global with k ≥ 3)
  are not used in round 92.
