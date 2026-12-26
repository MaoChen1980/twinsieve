# Source record: Drappeau, arXiv:1504.05549 — "Sums of Kloosterman sums in arithmetic progressions, and the error term in the dispersion method"

- **arXiv ID/version:** 1504.05549v4
- **Author:** Sary Drappeau
- **Published:** Proc. Lond. Math. Soc. (3) 114 (2017), 684–732
- **Fetched:** 2026-12-26 (abs page + full text via ar5iv, saved locally as tmp/round89/drappeau_full.html / .txt)
- **URLs read:**
  - https://arxiv.org/abs/1504.05549
  - https://ar5iv.labs.arxiv.org/html/1504.05549

## Verbatim quote — Abstract

> We prove a bound for quintilinear sums of Kloosterman sums, with congruence conditions on the "smooth" summation variables. This generalizes classical work of Deshouillers and Iwaniec, and is key to obtaining power-saving error terms in applications, notably the dispersion method. As a consequence, assuming the Riemann hypothesis for Dirichlet L-functions, we prove a power-saving error term in the Titchmarsh divisor problem of estimating Σ_{p≤x} τ(p−1). Unconditionally, we isolate the possible contribution of Siegel zeroes, showing it is always negative. Extending work of Fouvry and Tenenbaum, we obtain power-saving in the asymptotic formula for Σ_{n≤x} τ_k(n)τ(n+1), reproving a result announced by Bykovskiĭ and Vinogradov by a different method. The gain in the exponent is shown to be independent of k if a generalized Lindelöf hypothesis is assumed.

## Verbatim quote — "Theorem B" (introduction; restatement of prior art for the global binary problem)

> Theorem B. There holds:
>
> 𝒯_2(x) = xP_2(log x) + O_ε(x^{2/3+ε}),   ([DI82a]),
>
> 𝒯_3(x) = xP_3(log x) + O(x^{1−δ}),   ([Des82], [Top15]),
>
> 𝒯_k(x) = xP_k(log x) + O_k(x e^{−δ√(log x)}) for fixed k ≥ 4,   ([FT85]).
>
> Here ε > 0 is arbitrary, δ > 0 is some constant depending on k, and P_k is an explicit degree k polynomial.

## Verbatim quote — bibliography entry for DI82a

> J.-M. Deshouillers and H. Iwaniec, An additive divisor problem, J. London Math. Soc. (2) 26 (1982), no. 1, 1–14.

## Assessment for round 89

- This is the mission's named "dispersion-method" anchor. It is a **tool paper** (quintilinear Kloosterman bounds generalizing DI's spectral estimates). Its applications (Titchmarsh, τ_k·τ global) are all **global** sums; a full-text search for "short interval" finds only the Shiu-lemma remark and an unrelated bibliography entry — there is **no short-interval binary additive divisor statement** in this paper.
- Its Theorem B is used here as a fetchable secondary restatement of DI82a's global result (see sources/di82a-record.md).
