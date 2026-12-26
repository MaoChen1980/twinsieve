# Round 38 — quadratic divisor prime detector

Date: 2026-12-26.

Deliverable: `docs/papers/quadratic-divisor-prime-detector.md`
(independently audited by verifier4; final ACCEPT).

Main results:

1. For n = ∏ p_i^{a_i}, d_s(n) = ∏ binom(s+a_i−1, a_i) is a polynomial
   in s of degree Ω(n), with d_{−1}(n)=μ(n).
2. Let [s] be the coefficient of s. Then for every n≥2,
   `1_{n prime} = −d_{−1}(n) [s] d_s(n)`.
   The coefficient is 0 if ω(n)≥2 and 1/a if n=p^a.
3. On each layer n≥2, Ω(n)≤C, both functionals are rational linear
   combinations of d_1,...,d_C (interpolate the degree≤C polynomial from
   s=1,...,C, with zero constant). Hence the prime indicator is a product
   of two affine-linear forms—a quadratic factorization, NOT a rank-one
   quadratic form.
4. Its square is a quartic SOS detector. Minimal global SOS degree is 4
   for every C≥2 (lower bound from Ω≤2, companion note Theorem 5.1).
   Here global nonnegativity is on all R^C, not only realized vectors.
5. Twin-prime indicator is Q_C(n)Q_C(n+2), a four-factor correlation
   d_{k1}(n)d_{k2}(n)d_{l1}(n+2)d_{l2}(n+2), outside Walsh's bilinear
   theorem. Squarefree restriction collapses to a bilinear detector.

Also updated `docs/papers/algebraic-complexity-divisor-detectors.md` with
a pointer to the new paper (the univariate degree |D_C| is not an absolute
degree barrier once all d_k are allowed).

Site state after update: 24 papers, 25 doc pages, 73 URLs; 39 relevant tests
passed. No unconditional twin-prime or H1 result claimed.
