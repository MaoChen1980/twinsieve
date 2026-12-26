# Source record: Walsh, arXiv:2610.40439 — "Shifted convolutions of divisor functions"

- **arXiv ID/version:** 2610.40439v2 (abs page shows v1/v2; HTML fetched: v2)
- **Author:** Miguel N. Walsh
- **Fetched:** 2026-12-26 (abs page + full HTML, saved locally as tmp/round89/walsh_full.html / .txt)
- **URLs read:**
  - https://arxiv.org/abs/2610.40439
  - https://arxiv.org/html/2610.40439v2
- **Status:** already verified in round 87 (tmp/round87/audit.md, equation (1.2) normalization); re-fetched and re-read this round.

## Verbatim quote — Theorem 1.1 (from arxiv.org/html/2610.40439v2, Introduction; LaTeX-stripped text)

> Theorem 1.1. Given integers k, l ≥ 1, h ≠ 0, there exists η = η(k,l) > 0 such that, for every Φ ∈ C_c^∞((0,∞)),
>
> Σ_n Φ(n/x) d_k(n) d_l(n+h) = (𝔖_{k,l}(h)/((k−1)!(l−1)!)) x (log x)^{k+l−2} ∫_0^∞ Φ(u) du + O_{k,l,h,Φ}(x (log x)^{k+l−2−η}),
>
> where the singular series is given by the constant
>
> 𝔖_{k,l}(h) = ∏_p (1−p^{−1})^{k+l−2} I_{p,h},  I_{p,h} = ∫_{Z_p} d_k(p^{v_p(u)}) d_l(p^{v_p(u+h)}) du,
>
> with the normalized Haar measure over Z_p. In particular, for every h, k, l ≥ 1 we have
>
> Σ_{1≤n≤x} d_k(n) d_l(n+h) ∼ (𝔖_{k,l}(h)/((k−1)!(l−1)!)) x (log x)^{k+l−2}.

## Verbatim quote — prior-work sentence (§1.1)

> For k = l = 2, the leading asymptotic was obtained in 1927 by Ingham [20], with Estermann [12] later providing the full quadratic main term (see also [8, 35]).

(bib [8] = "J.-M. Deshouillers and H. Iwaniec, An additive divisor problem, J. London Math. Soc. (2) 26 (1982)" — cited by Walsh only for the global main term, not for short intervals.)

## Assessment for round 89

- This theorem is **global (smooth window Φ(n/x))**, with the error's implied constant depending on the **fixed** window Φ. It does **not** give sharp intervals [x, x+H] with H = o(X): approximating 1_{[x,x+H]} by shrinking bumps makes the O_{k,l,h,Φ}-constant non-uniform. It is therefore used **only** as the constant anchor (𝔖-normalization), not as a short-interval input.
- For k = l = 2 the main factor is 𝔖_{2,2}(h) (the (k−1)!(l−1)! denominator is 1).
- Constant identification 𝔖_{2,2}(h) = σ_{−1}(h)/ζ(2): proven exactly this round — see tmp/round89/proof.md, Lemma 2, and tmp/round89/check_constants.py (exact rational algebra, verified symbolically for a = v_p(h) ≤ 8 and numerically-exactly at 8 (p,h) pairs; independent hand check at p=2, h=2: I_{2,2} = 9/2, local factor 9/8 = (1−2^{−2})(1+2^{−1})).
