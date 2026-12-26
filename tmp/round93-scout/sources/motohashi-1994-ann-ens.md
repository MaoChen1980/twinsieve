# Anchor: Y. Motohashi, "The binary additive divisor problem", Ann. Sci. Ecole Norm. Sup. (4) 27 (1994), no. 5, 529–572

Fetch: full PDF downloaded live 2026-12-26 from numdam (open access):
https://www.numdam.org/article/ASENS_1994_4_27_5_529_0.pdf
Local: tmp/round93-scout/raw/motohashi1994.pdf (+ .txt via pdftotext; OCR imperfect
in formulas — quotes below cleaned minimally, artifacts marked).

## Problem shape (verbatim, from the introduction)

"Our aim in the present paper is to investigate the asymptotic behavior of the sums
  D(N; f) = sum_{n=1}^{N} d(n) d(n+f)   (f > 1),   D(N) = sum_{n=1}^{N-1} d(n) d(N-n)."

Both sums run over n = 1..N: **the n-range is global**. All error estimates below are
functions of (N, f) — there is no window-position parameter anywhere in the paper.

## Theorem 1 (the binary ADP asymptotic; verbatim, OCR-cleaned)

"THEOREM 1. — We have, uniformly for 1 <= f <= N^{2/(1+2\alpha)} [OCR: 'uniformly/or
1 < f < N 1 2' — range confirmed by Balkanova–Frolenkov's restatement of [Mot94,
Eq. 2.18]: 'uniformly for 1 <= f <= M^{2/(1+2\alpha)}'],
  D(N; f) = int m(x; f) dx + O{(N(N+f))^{1/3+\epsilon} + f^{1/8+\alpha/2}(N(N+f))^{1/4+\epsilon} + f^{1/2+\alpha}}."

Cross-anchor (clean restatement, from tmp/round89/bf_full.html, Balkanova–Frolenkov
arXiv:1612.01143, quoting [9, Eq. 2.18] of Motohashi):

  "For any \epsilon > 0, Motohashi [9, Eq. 2.18] showed that
   (1.2) E(M, f) << (M^2 + Mf)^{1/3+\epsilon} + f^{1/8+\alpha/2}(M^2+Mf)^{1/4+\epsilon}
   + f^{1/2+\alpha} M^{\epsilon}   uniformly for 1 <= f <= M^{2/(1+2\alpha)}."

For fixed f and M = X this is (X^2)^{1/3+\epsilon} = X^{2/3+\epsilon}: the same global
error scale as DI82a. **GLOBAL-ONLY** (uniformity is in the shift f, not in a window).

## Theorem 3 (Kuznetsov trace formula for the binary problem; verbatim, OCR-cleaned)

"THEOREM 3. — If W is a C^{\infty} function with a compact support on the positive real
axis, then we have, for any f > 1,
  sum_{n=1}^{\infty} d(n) d(n+f) W(n/...) = [main term: int m(x;f)W(x)dx, minus a
  diagonal delta-term] + [continuous spectrum] int_0^{\infty}
  |zeta(1/2+ir)|^4 / |zeta(1+2ir)|^2 · \Theta(r; W) dr
  + [discrete spectrum] f^{1/2} sum_{j=1}^{\infty} \alpha_j \overline{t_j(f)} H_j^2(1/2)
  \Theta(\kappa_j; W) + [holomorphic spectrum] ... "

Key structural fact for this inventory: the weight W here is an ARBITRARY C^{\infty}
compactly supported function on the positive real axis. Motohashi remarks (verbatim):

  "It should be remarked that in applications the requirement of the compactness of the
  supports of the respective weight functions is by no means restrictive than Kuznetsov's
  corresponding assumptions, and in fact it can be replaced by a condition more general
  than his."

So the Kuznetsov-type identity itself is **window-agnostic**: choosing W = a window of
length H supported near x gives an exact spectral decomposition of the windowed sum.
What the paper does NOT provide is any ERROR ESTIMATE for the spectral side at window
scale — the asymptotic (Theorem 1) is proven only for the global weight, and the error
bounds are functions of (N, f). The window-scale estimation of the three spectral terms
(continuous, discrete, holomorphic) is precisely the missing input (see report.md, ML-B).

Classification: identity **WINDOW-AGNOSTIC** (usable in principle at window scale);
published error bounds **GLOBAL-ONLY**.

## Historical note on Kuznetsov's Theorem 3.5 (verbatim)

"But Kuznetsov's argument in [22] is, unfortunately, highly sketchy, and does not seem
to suit the value of the results claimed there. Especially it lacks the proper procedure
of the analytic continuation of an intermediate spectral decomposition [formula (117)],
which in our view is the most crucial step to complete the proof of his remarkable
Theorem 3.5."

(i.e., even the rigorous standing of the general weighted Kuznetsov formula was settled
only here, 1994; no windowed error analysis exists in either paper.)
