# Round 4 boundary audit: fixed-shift short-interval divisor correlations remain blocked

**Date:** 2026-12-25  
**Status:** blocked; no new theorem; the goal should not be marked complete.

## 1. What is actually proved after Round 88

P236 gives, for every fixed \(0<\eta<1\), uniformly in
\(x\in[X,2X]\), \(1\le g\le X\), and
\[
\frac{X}{(\log X)^{2-\eta}}\le H\le X,
\]
the asymptotic
\[
\sum_{x<n\le x+H}d_2(n)d_2(n+g)
=
\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
\left(1+O_\eta((\log X)^{-\eta})\right).
\]
Its CRT error is \(O(X)\). For fixed \(0<\theta<1\) and \(H=X^\theta\),
\[
\frac{X}{H(\log X)^2}\ge\frac{X^{1-\theta}}{(\log X)^2}\to\infty.
\]
Thus the two-cutoff divisor-pairing argument cannot reach power-length short
intervals. P228's former claim for \(H\ge X^{1/2+\delta}\) was withdrawn in
Round 88 because its error estimate had the monotonicity direction reversed.

## 2. The precise missing object

For the density model \(d_2^\sharp\) of Matomäki–Radziwiłł–Shao–Tao–Teräväinen,
the fixed-shift short-interval proof would require
\[
\sum_{x<n\le x+H}
\bigl(d_2(n)-d_2^\sharp(n)\bigr)d_2(n+g)
=o_g\!\left(H(\log X)^2\right)
\tag{1}
\]
for almost all \(x\in[X,2X]\), say in the range
\(X^{1/3+\varepsilon}\le H\le X^{1-\varepsilon}\).
Condition (1) is not available from the one-factor discorrelation theorem
MRSTT Theorem 1.1(v), because the shifted factor \(d_2(n+g)\) is not fixed in
that theorem.

MRSTT Theorem 1.6 averages the shift \(h\) over an interval and its main
constant contains the shift-dependent singular series \(C(h,k,\ell)\).
Consequently an average over \(h\) does not isolate the fixed value \(h=2\);
positivity and the size of the average give no pointwise fixed-shift estimate.

Walsh's Theorem 1.1 (arXiv:2610.40439v2) is a global \(n\)-sum with error
\(O(x(\log x)^{k+l-2-\eta})\); differencing it cannot yield an error below
\(H(\log X)^2\) with \(H=X^\theta<X\).

## 3. Verdict

No available unconditional input proves (1), and no new Kloosterman,
spectral-large-sieve, or fixed-shift windowing estimate was obtained in this
project. Trying further minorant cutoffs or constants only returns to P236 or
to the withdrawn P228 range. Therefore the present branch is blocked at (1).
The twin-prime conjecture itself remains open and is not claimed to be
advanced.
