# Referee report, Round 83: all fixed-order divisor correlations

**Verdict: ACCEPT WITH CORRECTIONS.** The main leading-order lower bound is correct. One error term in Theorem 1.1 is stronger than the proof supplies.

## Correct steps

- **Minorants.** \(g_{k,Y}\le d_k\) follows from \(d_k=1*d_{k-1}\) and nonnegativity. The CRT main term and its error \(O_{k,\ell}(Y^2(\log Y)^{k+\ell-4})=O_{k,\ell}(H(\log X)^{k+\ell-4})\) are correct.
- **Selberg–Delange.** For fixed squarefree \(d\),
  \[
  \sum_{d\mid n}\frac{d_{k-1}(n)}{n^s}=\zeta(s)^{k-1}\prod_{p\mid d}\bigl(1-(1-p^{-s})^{k-1}\bigr),
  \]
  so its pole has order \(k-1\) and leading factor \(c_{d,k}=\prod_{p\mid d}r_{p,k}\). Partial summation gives \(A_{d,k}(Y)=c_{d,k}(\log Y)^{k-1}/(k-1)!+O_{d,k}((\log Y)^{k-2})\). Only fixed \(d\) is used, so no uniformity in \(d\) is asserted.
- **The bound (2.5) and tail.** If \(p^a\parallel m\), then \(d_{k-1}(pm)/d_{k-1}(m)=(a+k-1)/(a+1)\le k-1\) (for \(k=2\) it equals \(1\)). Iteration gives (2.6). The tail of the Möbius sum is absolutely bounded by
  \[
  A_k(Y)A_\ell(Y)\sum_{d>D}\frac{\mu^2(d)((k-1)(\ell-1))^{\omega(d)}}{d^2},
  \]
  whose full Euler product is \(\prod_p(1+(k-1)(\ell-1)/p^2)<\infty\). The finite-\(D\) main term and absolute tail therefore give \(S_{k,\ell}=C_{k,\ell}A_kA_\ell(1+o(1))\). Absolute convergence also justifies the Euler product \(C_{k,\ell}>0\); \(r_{p,k}<1\) makes every factor positive.
- **Constants.** \(Y=\sqrt H\) gives
  \[
  \frac{C_{k,\ell}}{(k-1)!(\ell-1)!}\Bigl(\frac{\theta}{2}\Bigr)^{k+\ell-2}
  =c_{k,\ell}\theta^{k+\ell-2}.
  \]
  Numerically: \(C_{2,2}=1/\zeta(2)=0.607927\ldots\), \(c_{2,2}=0.151982\ldots=1/(4\zeta(2))\); \(C_{3,2}=0.428250\ldots\), \(c_{3,2}=C_{3,2}/16=0.026766\ldots>1/200\); \(C_{3,3}=0.217779\ldots\), \(c_{3,3}=C_{3,3}/64=0.0034028\ldots>1/640\). (The value \(0.18595\) used in my Round 82 report was only the crude union-bound estimate, not the true product; the true \(C_{3,3}\) is \(0.217779\ldots\), consistent with \(>0.18\).) The comparison claims are correct.

## Corrections

1. **The \(O_{k,\ell,\theta}(H(\log X)^{k+\ell-3})\) error in (1.3) does not follow from the displayed argument.** Lemma 2.2 only gives \(S_{k,\ell}=C_{k,\ell}A_kA_\ell(1+o(1))\). With fixed \(D\), the proof gives, for every \(\varepsilon>0\), \(S_{k,\ell}\ge(C_{k,\ell}-\varepsilon)A_kA_\ell\) for all sufficiently large \(Y\), but gives no rate for \(\varepsilon\to0\). Hence it yields
   \[
   \sum_{x<n\le x+H}d_k(n)d_\ell(n+g)
   \ge c_{k,\ell}\theta^{k+\ell-2}H(\log X)^{k+\ell-2}\,(1-o(1)),
   \]
   i.e. (0.1), not an error \(O(H(\log X)^{k+\ell-3})\). A one-log shorter error would require a quantitative version: for example, a uniform Selberg–Delange expansion for \(d\) up to a suitable \(D(Y)\), together with a quantitative tail estimate. Neither is present. Replace the error in (1.3) by \(o_{k,\ell}(H(\log X)^{k+\ell-2})\), or add that missing estimate.
2. In the proof of Lemma 2.2, “Letting first \(Y\to\infty\), then \(D\to\infty\)” exhibits the wrong order for a uniform \(o(1)\). Choose \(D\) large (using the absolute tail), then \(Y\) large (using (2.4)); the ingredients do support the lemma after this rewrite.

## Scope

The one-sided claim is honest: the result gives no upper bound, no asymptotic for the true correlations, and no twin-prime implication. The statement that for \(g=1\) the constant is the exact leading constant applies to the truncated minorant, not to the true \(d_kd_\ell\) correlation.
