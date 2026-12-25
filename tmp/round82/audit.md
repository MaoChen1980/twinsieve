# Referee report, Round 82: fixed-shift two-sided improvement

**Verdict: ACCEPT WITH CORRECTIONS (wording only).** Theorem 5.1 and the constant are correct.

## Mathematical checks

- **Two-sided Möbius expansion.** With \(S(Y)=\sum_{d\le Y}\mu(d)A_d(Y)^2\), the decomposition into \(d\le D\) and \(d>D\) is exact. The tail is bounded in absolute value by
  \(A(Y)^2\sum_{d>D}\mu^2(d)4^{\omega(d)}/d^2\), which tends to \(0\) as \(D\to\infty\). For fixed \(D\), (2.7) gives the main term with relative error \(o_D(1)\). Choosing \(D\) first and then \(Y\) therefore yields
  \(S(Y)=C_3A(Y)^2(1+o(1))\). This is genuinely two-sided; absolute convergence of \(\sum\mu(d)c_d^2\) permits the limit. No sign or alternating-term obstruction remains.
- **\(g=1\) is special but correct.** Here \((a,b)\mid1\) is equivalent to \((a,b)=1\), so (3.2) has main term exactly \(H S(Y)\), with no extra non-coprime contribution. There is no symmetry issue: coprimality of \(n\) and \(n+1\) matches the coprimality condition on divisor pairs. For other \(g\) only the lower-bound direction was available.
- **Error.** The CRT error is \(O(Y^2\log^2Y)=O(H\log^2H)=O(H\log^2X)\), which is negligible compared with \(H(\log X)^4\). It is absorbed in the stated \(o(1)H(\log X)^4\).
- **Constants.** \(A(Y)^2\sim\frac14(\log Y)^4\), so \(S(Y)\sim\frac{C_3}{4}(\log Y)^4\). With \(Y=\sqrt H\),
  \[
  H S(Y)\sim\frac{C_3}{4}H\Bigl(\frac{\log H}{2}\Bigr)^4
  \ge \frac{C_3\theta^4}{64}H(\log X)^4
  \]
  for \(H\ge X^\theta\). Numerically \(0.18/64=0.0028125=9/3200\). This improves \(\theta^4/640\) by the factor \(1.8\), as claimed. The fact that \(C_3>0.18\) was already established in (2.8)–(2.9), and the same Euler-product/tail estimate applies.

## Correction

The heading “Sharp constant” is too strong if it is meant globally. \(C_3/64\) is the exact leading constant of the particular truncated minorant correlation with both cutoffs \(Y=\sqrt H\), not known to be sharp for \(d_3d_3\). In the full-range case \(H\asymp X\), Andrade–Smith's Corollary 1.5 with \(\theta_3=21/41\) already gives a larger lower-bound constant (about \(C_3\theta_3^2/4\approx0.0122\), versus \(C_3/64\approx0.0029\)). Rename the section, e.g. “Improved constant for the fixed shift \(g=1\),” or explicitly qualify “sharp” as sharp for this minorant. The theorem itself only claims a lower bound, and that claim is valid.
