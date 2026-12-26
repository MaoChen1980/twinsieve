# Anchor: A. Ivić, Wenguang Zhai, "On the Dirichlet divisor problem in short intervals", Ramanujan J. 33 (2014), 447–465; arXiv:1209.0872

Fetch date 2026-12-26: abstract via arXiv API; full text via ar5iv
(https://ar5iv.labs.arxiv.org/html/1209.0872, local tmp/round93-scout/raw/ivic_zhai_full.html).

Role in this inventory: the UNARY sibling of the windowed divisor-correlation problem.
It is the existence proof that POINTWISE-IN-x window error bounds beating the main term
are provable in the unary case — and the repository of the known unary Omega/large-value
limitations (which, at H >= X^{1/2+\delta}, are sub-main-term and do NOT obstruct the
binary analogue).

## Theorem 1 (pointwise window bounds; verbatim)

"Theorem 1. We have
  (3.1) \Delta(x+U) - \Delta(x) <<_{\varepsilon} x^{1/4+\varepsilon} U^{1/4}
        (1 << U << x^{3/5}),
  (3.2) \Delta(x+U) - \Delta(x) <<_{\varepsilon} x^{2/9+\varepsilon} U^{1/3}
        (1 << U << x^{2/3})."

with \Delta(x) := sum_{n<=x} d(n) - x log x - (2\gamma-1)x. So for the window
sum_{x<n<=x+U} d(n) the error is bounded POINTWISE in x for windows as short as
U ~ x^{1/3+...}: at U = X^{1/2+\delta}, bound (3.1) gives X^{3/8+\delta/4+\varepsilon}
against main scale U log X = X^{1/2+\delta} log X — a genuine pointwise asymptotic
(relative error -> 0) at every fixed delta > 0.

Their tool (verbatim): "we need the following well-known truncated form of the
Voronoï formula for \Delta(x)":
"Lemma 3.1. For 1 << N << x we have
  \Delta(x) = x^{1/4}/(\sqrt{2}\pi) sum_{n<=N} d(n) n^{-3/4} cos(4\pi\sqrt{nx} - \pi/4)
  + O_{\varepsilon}(x^{1/2+\varepsilon} N^{-1/2})."
— i.e. the unary case is handled by a window-scale dispersion of the Voronoï/Kloosterman
expansion that the binary case lacks (there is no analogous pointwise handle on the
binary spectral sum).

## Theorem 2 and Jutila's Theorem B (mean-square window dispersion; verbatim)

"Theorem 2. Suppose log^2 T << U <= T^{1/2}/2, T^{1/2} << H <= T, then we have
  int_T^{T+H} max_{0<=u<=U} |\Delta(x+u) - \Delta(x)|^2 dx << H U L^5 + T L^4 log L
  + H^{1/3} T^{2/3} U^{2/3} L^{10/3} (log L)^{2/3}, where L := log T."

And the classical mean-square formula they attribute to Jutila:

"Theorem B. If T >= 2 and 1 <= U << T^{1/2} << H <= T, then
  int_T^{T+H} (\Delta(x+U) - \Delta(x))^2 dx
  = (1/4\pi^2) sum_{n <= T/(2U)} d^2(n) n^{-3/2} int_T^{T+H} x^{1/2}
    |exp(2\pi i (n/x)^{1/2} U) - 1|^2 dx + O_{\varepsilon}(T^{1+\varepsilon} + H U^{1/2} T^{\varepsilon})."

Note the O-term H U^{1/2} T^{\varepsilon}: for the square of the window error
of natural scale ~ U^{1/2}... this is a second-moment statement over x — the unary
analogue of round 92's fixed-g L² computation — NOT pointwise.

## Omega / large values (limitations; verbatim fragments)

- Large values exist: "in [T, 2T] there are >> T^{1/2} log^5 T subintervals of length
  >> T^{1/2} log^{-5} T where the difference attains large values" (search-level
  summary of the paper's content; the paper's Theorem A environment quotes Heath-Brown–Tsang:
  "| \Delta(x) | >= c_3 T^{1/4} in each subinterval" — the global-scale Omega).
- Their large-value hypothesis in Theorem 1's part (3.3): "| \Delta(x_r + U) -
  \Delta(x_r) | >= V >> U^{1/2}" — i.e. the natural Omega-scale of the windowed unary
  error is V ~ U^{1/2} (log factors). At U = X^{1/2+\delta}: Omega-scale X^{1/4+\delta/2}
  vs main X^{1/2+\delta}: relative Omega X^{-1/4-\delta/2} -> 0. **No unary barrier at
  H >= X^{1/2+\delta}**: the known Omega results leave the pointwise window asymptotic
  fully consistent.

## Consequence for the binary question

The unary precedent shows: (a) pointwise window asymptotics at H ~ X^{1/2} are not
blocked by any known Omega phenomenon; (b) the tool that achieves them is a window-scale
dispersion of the Voronoï (Kloosterman) expansion, uniform in the window position. The
binary analogue of (b) is exactly the missing lemma named in report.md (ML-A/ML-B).
