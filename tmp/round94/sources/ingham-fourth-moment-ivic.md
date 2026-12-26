# Anchor (live fetch 2026-12-26): Ingham's fourth moment of zeta (via Ivic's survey)

Source: A. Ivic, "The fourth moment of the zeta-function", arXiv:math/0312117
(full text via https://ar5iv.labs.arxiv.org/html/math/0312117, fetched 2026-12-26).

Fetched statements (Section 3 of the survey):

  integral_0^T |zeta(1/2 + it)|^4 dt = T * P_4(log T) + E_2(T),

where P_4 is a polynomial of degree 4, and (verbatim via the fetch):

  "A classical result of A.E. Ingham [8] from 1926 is that a_4 = 1/(2 pi^2)"

with the error bound

  E_2(T) << T log^3 T.

Consequence used in round94 (Lemma B-2): for every T >= 2,

  integral_0^T |zeta(1/2+it)|^4 dt << T (log(2T))^4 * C_abs

with an absolute C_abs; and, by partial summation on dyadic blocks, the same bound
with any fixed smooth log-power weight. This is the only zeta-moment input used in
the round-94 proof of ML-B2 (the continuous-spectrum term); no RH, no subconvexity.

Provenance note: Ingham 1926 ("Mean-value theorems for the Riemann zeta-function",
Proc. London Math. Soc.) is pre-arXiv and paywalled; it is anchored here through the
fetched Ivic survey (arXiv overview paper), per the same secondary-anchor policy used
for DI82a/82b in rounds 89/92/93. Corroborating in-disk anchor: Motohashi's own [25,
Theorem] local fourth moment (with Gaussian weight, "If 0 < Lambda < T(log T)^{-1}
..."), quoted right after Theorem 3 in motohashi1994.txt lines ~664-685 and PDF
pp.537-538 -- same moment family.
