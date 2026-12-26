# Failed / empty leads (live checks, 2026-12-26) — with raw files in tmp/round93-scout/raw/

1. abs:"additive divisor" AND abs:"short interval" (arXiv API): exactly 1 hit — Rudnick's
   ICM 2014 survey "Some problems in analytic number theory for polynomials over a finite
   field" (1501.01769), where the additive divisor problem is merely LISTED among function-field
   problems. No integer-side paper has both phrases in its abstract. (raw/q_adp_short.xml)
   Confirms the round-89 finding; still true at the end of 2026.

2. all:"divisor problem" AND all:"short intervals" AND all:"Omega": 0 hits. (raw/q_omega.xml)
   The Omega-limitation side had to be anchored via Ivić–Zhai 1209.0872 (fetched; see
   ivic-zhai-1209.0872.md) and via web search (Ivić, "Large Values of the Error Term in
   the Divisor Problem", Invent. Math. 71 (1983), 513–520; not on arXiv, not fetched).

3. ti:"Titchmarsh divisor" (8 hits, raw/q_titchmarsh.xml): all are global sums over
   primes p <= x (Titchmarsh = sum over PRIMES of divisor shifts), several uniform in
   the shift (Assing–Blomer–Li 2005.13915 "Uniform Titchmarsh divisor problems": verbatim
   abstract — "Asymptotic formulae for Titchmarsh-type divisor sums are obtained with
   strong error terms that are uniform in the shift parameter"; authors verified:
   Edgar Assing, Valentin Blomer, Junxian Li). NONE is a short-interval (in the prime
   position x) version. The Drappeau combinatorial-identities paper (1807.09569) is
   likewise a global sum. Conclusion: no published "Titchmarsh divisor problem in short
   intervals" with pointwise-in-x content.

4. au:"Kumar" AND abs:divisor AND abs:short: 0 hits. au:"Kirimlioglu": not searched by
   name in this round; not present in any of the targeted searches (the prompt's guess).

5. all:"Estermann zeta" (9 hits, raw/q_estermann.xml): all are cotangent-sum /
   Nyman–Beurling papers (Bettin–Conrey type) or convolution identities — the Estermann
   zeta literature contains NO short-interval Omega machinery for the binary ADP on arXiv.
   (Estermann's 1931 Kloosterman relation is of course cited via Motohashi 1994's
   introduction; the Dirichlet series pole structure is not translated into any
   window-scale Omega result anywhere fetchable.)

6. abs:"Kloosterman" AND abs:"short intervals" (18 hits, raw/q_kloo_short.xml): every hit
   concerns Kloosterman sums whose OWN arguments run over short intervals (bilinear forms
   with Kloosterman sums: 1601.05123 "Cancellations Amongst Kloosterman Sums", 1608.06160
   "Bilinear Forms with Kloosterman and Gauss Sums" — algebraic-geometry bounds improving
   Blomer–Fouvry–Kowalski–Michel–Milićević; 1612.05905 prime powers; 1801.05880 primes;
   function-field analogues; modular inverses). These are cancellation statements for
   Kloosterman sums as objects, NOT spectral (no Kuznetsov/trace-formula content, no
   cusp-form spectrum) and NOT pointwise statements about the shifted convolution.
   Adjacent toolbox only; none applicable to fixed-g pointwise window ADP as published.
   Notably 2607.07710 ("A problem of D. H. Lehmer in short intervals. I", 2026) uses
   arithmetic exponent pairs for incomplete Kloosterman sums — again object-level.

7. "Sums of Kloosterman sums" pointwise/short-sum literature: Fouvry–Kowalski–Michel-type
   results (Petersson/Kloosterman algebraic family bounds) are L²/algebraic; no published
   sup_x window-scale spectral dispersion bound exists. (Also checked: 2508.18666 Hecke
   eigenvalues over quadratic polynomials on short intervals — average over a FAMILY of
   forms, square-root cancellation, not the divisor correlation problem.)

8. "spectral large sieve" recent papers (40 hits, raw/q_sls.xml): all L²; the only title
   containing "short intervals" is Qi–Qiao 2608.29558 where the intervals are in the
   SPECTRAL parameter (see kuznetsov-spectral-large-sieve-modern.md).

9. PSW method check: tmp/round89/psw_full.html contains ZERO occurrences of "Kuznetsov"
   and ZERO of "spectral" — their almost-all result is pure circle method (major arcs +
   long-short comparison per frequency), consistent with round 89/92 classification.

10. Motohashi's D(N) = sum_{n<N} d(n)d(N-n) "dual" problem (1994, Theorem 2): also global
    (fixed N). Round-92's P239 barrier is a statement about window functionals of fixed
    shape and applies to both directions equally; no spectral dual with window content exists.
