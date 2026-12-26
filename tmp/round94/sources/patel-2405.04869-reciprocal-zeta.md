# Anchor (live fetch 2026-12-26): explicit |1/zeta(1+it)| bound on sigma = 1

Source: "Explicit estimates for the logarithmic derivative and the reciprocal of the
Riemann zeta-function", arXiv:2405.04869 (https://arxiv.org/html/2405.04869,
fetched 2026-12-26; published in J. Number Theory).

Fetched verbatim (Corollary 4, Section 2.3 "Bounds on |1/zeta(s)|"):

  "while for sigma = 1 and t >= 2,"   |1/zeta(1+it)| <= 29.388 log t.

(Companion Corollary 5: |1/zeta(1+it)| <= 81.900 (log t)^{11/12} for t >= 2.)

Consequence used in round94 (Lemma B-1): |1/zeta(1+2ir)|^2 <= C log^2(2+|r|) for all
|r| >= 1, with an absolute C. This is the only reciprocal-zeta input used in the
round-94 ML-B2 proof; it is the classical de la Valllee Poussin zero-free-region
consequence, here anchored with explicit constants.
