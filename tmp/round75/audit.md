# Round 75 audit

**Verdict: ACCEPT.** Relaxing the cap to \(0<\eta\le1/8\) is valid.

## (a) Algebra and positivity

For every \(x\ge X\) and every \(0<\eta\le1/8\),
\[
v:=\frac{t}{r}-2\ge\frac1\eta-2\ge6>0,
\]
so the middle value \(P_m(t)=t/r-2\) and both harmonic blocks are
positive. The error estimates in (2.4)--(2.9) use only
\(v\asymp_\eta1\), \(0<\delta<\eta/2\), \(t^2/R=o(t)\), and the
harmonic-sum estimates; all remain valid with constants depending on
\(\eta\).

For \(n\in[X,3X]\), once \(\log X\ge1/\eta\),
\[
0\le P_m(\log n)
\le\max\left\{2,\frac{\log(3X)}{\eta\log X}-2\right\}
\le\frac1\eta.
\]
Here \(2\le1/\eta\) because \(\eta\le1/8\), and the second inequality
uses
\[
\frac{\log(3X)}{\eta\log X}-2
=\frac{1+\log3/\log X}{\eta}-2
\le\frac1\eta,
\]
equivalently \(\log3/\log X\le2\eta\), which follows from
\(\log X\ge1/\eta\) and \(\log3<2\). Hence
\[
0\le d_2^\sharp(n)\le\frac1\eta d_2(n).
\]
No use of \(\eta\le1/20\) occurs in Lemma 2.1 or in this pointwise bound.

## (b) No hidden MRTT-I input

The proof uses MRTT-I only as the source of the formula defining
\(P_m\). It never invokes that paper's correlation estimates or the
condition \(\eta\le1/20\) attached to those estimates. Thus extending the
same explicit formula beyond that correlation range is legitimate; the
note should merely be understood as using a generalized parameter in the
formula, not as applying an MRTT-I estimate outside its stated range.
(All needed properties are reproved directly.)

## (c) Ranges and freezing

Taking \(\eta=\theta/4\) gives \(4\eta=\theta\), so
\[
R^4=X^\theta\le H.
\]
The error is \(O_\eta(R^4)=O_\eta(H)=o_\eta(H(\log X)^2)\), hence
absorbed. Moreover
\[
\delta\le\eta/4\le\theta/16<\theta,
\]
so \(g\le X^\delta\le H\), and \(n+g\le2X+2H\le3X\) eventually. The
freezing bound (3.5) and Shiu's bound (3.4) require only
\(H\ge X^\theta\), \(H\le X/(\log X)^2\), and fixed \(\theta>0\); they
remain valid. The \(O_\eta(\sigma_0/R)\) constant is absorbed into the
choice of sufficiently large \(X\) as before.

## (d) Constant

With \(\eta=\theta/4\),
\[
d_2(n)d_2(n+g)\ge\eta^2 d_2^\sharp(n)d_2^\sharp(n+g)
\]
and the model lower bound with relative error at most \(1/2\) gives
\[
\frac{\eta^2}{2}=\frac{\theta^2}{32}
\]
for every fixed \(0<\theta<1/2\). There is no piecewise transition at
\(1/5\). Thresholds in \(X\) may depend on \(\theta\), which is allowed;
hence the single formula is valid throughout \((0,1/2)\).
