# Referee audit of P219 proof draft

## Verdict

**ACCEPT WITH CORRECTIONS.** I found no fatal gap. The two substantive points that need the most care—the uniform model lemma and the shifted dual-Gowers estimate—are correct. The corrections below are normalization/formal-range clarifications, plus one clarification of the source license for changing the approximant parameter.

## Uniform model lemma (2.1)

Put \(z=A_d-2\log e\), \(A_d=t-2\log d+2\gamma\). For \(de\le R\),
\[
B_d(e)=e^{-1}(z+O_\eta(de/R)).
\]
The harmonic-sum error is indeed \(O(de/R)\), and this is uniform in \(e\) up to the boundary \(de=R\). Summing the square of the error over \(e\le R/d\) gives
\[
\sum_{e\le R/d}e^{-2}\{2|z|O_\eta(de/R)+O_\eta((de/R)^2)\}
\ll_\eta t^2d/R.
\]
For \(R<de\le R^2\), the draft's \(B_d(e)=O_\eta(t/e)\) (not an identity) is valid because \(v=t/r-2\asymp_\eta1\) and the remaining logarithm is \(O_\eta(t)\).

The tail \(e>R/d\) then costs \(O_\eta(t^2d/R)\). Extending the small-\(e\) sum to infinity also costs \(O(t^2d/R)\): for \(E=R/d\),
\[
\sum_{e>E}\frac{(A_d-2\log e)^2}{e^2}\ll \frac{t^2+\log^2E}{E}\ll t^2d/R.
\]
The full \(\mu\)-sum is \(A_d^2/\zeta(2)+O(t)\): the coefficients of \(1,\log e,(\log e)^2\) are absolutely convergent, and \(|A_d|\ll t\). The replacement error in the small-\(e\) sum is \(O_\eta(t^2d/R)\). Consequently
\[
S_g(t)=\zeta(2)^{-1}\sum_{d\mid g}\frac{A_d^2}{d}
O_\eta(t^2\sigma_0(g)/R)+O(t\sigma_{-1}(g)).
\]
Since \(\log d\le\delta t\),
\[
\sum_{d\mid g}\frac{A_d^2}{d}
=t^2\sigma_{-1}(g)(1+O(\delta))+O(t\sigma_{-1}(g)).
\]
Finally \(t^2/R=o(t)\), and \(\sigma_0(g)\le X^{o(1)}\) uniformly for \(g\le X^\delta\), so division by \((\sigma_{-1}(g)/\zeta(2))t^2\) gives exactly
\(1+O(\delta)+O_\eta(\sigma_0(g)/t)\). The \(\sigma_0(g)\) factor is real and is uniformly absorbed. This establishes all of (2.1).

The identity \(C(g,2,2)=\sigma_{-1}(g)/\zeta(2)\) in ref14 is also correct: for \(p^\gamma\Vert g\), its local factor is \((1+x)(1-x^{\gamma+1})=(1-x^2)(1+\cdots+x^\gamma)\), while for \(p\nmid g\) it is \(1-x^2\).

## Freezing, Shiu, and uniformity in \(g\)

For \(R<m\le R^2\), the only variation is \(|\log n-\log x|/r\), and for \(n\in I\) it is at most \(H/(xr)\). For \(n+g\), it is at most \(\log(1+(H+g)/x)/r\ll H/(Xr)\), since \(g\le X^\delta\le H\). Thus (3.9)-(3.10) are valid with \(r=\eta\log X\), uniformly in \(g\).

The Cauchy-Schwarz step in (3.12) is also valid uniformly in \(g\). Both \(\sum_I\tau(n)^2\) and \(\sum_{I+g}\tau(n+g)^2\) are bounded by Shiu applied to the multiplicative function \(\tau^2=d_2^2\), whose prime-power values satisfy \(\tau(p^j)^2=(j+1)^2\le4^j\). Shiu gives \(O(H(\log X)^3)\), uniformly on every relevant interval in \([X,3X]\). The hypothesis \(H\ge X^\varepsilon\) is satisfied here for a fixed small \(\varepsilon'>0\) because \(H\ge X^{1/3+\varepsilon}\). Also \(I+g\subset[X,3X]\). Hence
\[
\sum_I\tau(n)\tau(n+g)\ll H(\log X)^3,
\]
and the freezing error is \(O_\eta(H^2(\log X)^2/(X\eta))=o(H(\log X)^2)\), since \(H\le X^{1-\varepsilon}\). No unproved correlation bound is being assumed.

## Union bound and translations

For \(x\notin E\), the choice of \(E\) ensures \(x+g\in[X,2X]\setminus E_0\) for every \(0\le g\le X^\delta\). Translating \(E_0\) by an integer preserves Lebesgue measure, so
\[
|E|\ll X^\delta+(1+X^\delta)|E_0|
\ll X^\delta+X^{1-c+\delta}.
\]
The proof should formally choose \(c\le1/2\) (one may always replace the source exponent by \(\min(c,1/2)\)) or add \(\delta\le1-c/2\) to (3.2); then both terms are \(O(X^{1-c/2})\). This is the only range correction I regard as needed in (3.2)-(3.4).

## Dual-Gowers cross terms

The exact normalization is this: define
\[
\|w\|_{U^{2,*}(I)}=\sup_{\|h\|_{U^2(I)}\le1}\left|\frac1{|I|}\sum_{n\in I}h(n)w(n)\right|.
\]
Then \(| |I|^{-1}\sum_I h w|\le\|h\|_{U^2(I)}\|w\|_{U^{2,*}(I)}\), hence the single factor \(H\) in (3.7). The lemma proves \(\|w\|_{U^{2,*}(I)}\ll (H^{-1}\sum_{I}|w|^4)^{1/4}\), i.e. the \(L^4\) norm must be understood as the probability-average norm. With this convention the Fourier proof is correct.

For the first cross term take \(h=f\) and \(w(n)=d_2(n+g)\) on \(I\). For the second take \(h(n)=f(n+g)\) and \(w(n)=d_2^\sharp(n)\) on \(I\); translation invariance of the Gowers norm changes \(\|h\|_{U^2(I)}\) into \(\|f\|_{U^2(I+g)}\), which is exactly the estimate supplied at \(x+g\). There is no extra shift in the dual factor in the second term. The two bounds in (3.7), and their factor \(H\), are therefore correct.

## Changing the approximant parameter

Choosing \(\eta=\varepsilon/40\) is licensed, but the proof should cite the justification more precisely. MRSTT II defines \(R_k=X^{\varepsilon/(10k)}\) (so \(R_2=X^{\varepsilon/20}\)); its stated qualitative discorrelation result for \(k=2,\theta=1/3\) is explicitly attributed to MRSTT I (2411 text, lines 560-561). MRSTT I (p10 text, line 149) says its correlation estimates work for the approximant with **any fixed** \(0<\eta\le1/(10k)\), with constants depending on \(\eta\). Thus the k=2 estimate used in the paragraph yielding the quantitative \(U^2\) bound remains available at \(\eta=\varepsilon/40\), with \(c=c(\varepsilon,\eta)=c(\varepsilon)\) because \(\eta\) is fixed by \(\varepsilon\). Smaller \(\eta\) is not being smuggled in through a default-parameter statement.

## Remaining bookkeeping

The CRT error \(O(1)\) per pair in (3.14) sums to \(O_\eta(R^4)=O_\eta(X^{\varepsilon/10})\), which is \(o(H)\) because \(H\ge X^{1/3+\varepsilon}\). The harmless \(2R^2\) in (3.8), versus the original \(R^2\), changes nothing because \(P_m=0\) beyond \(R^2\). The \(O(1/\log X)\) replacement of \((\log x)^2\) by \((\log X)^2\) and \(O(\delta)\le O(\varepsilon)\) finish the relative error. No step loses uniformity in \(g\) or \(x\).

There is no fatal gap. Subject to the normalization, \(c\)-range, and source-citation clarifications above, the theorem and proof are sound.
