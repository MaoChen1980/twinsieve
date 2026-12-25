# P219 proof draft: simultaneous small shifts in P216

**Date:** 2026-12-25. **Status:** draft for adversarial audit; no novelty claim yet.

## 0. Statement

Write \(d_2(n)=\sum_{d\mid n}1\) and
\[
  C(g,2,2)=\prod_p c_p(g,2,2)=\frac{\sigma_{-1}(g)}{\zeta(2)},\qquad
  \sigma_{-1}(g)=\sum_{d\mid g}\frac1d .
\]
The last identity is the pointwise Euler-product computation recorded in
P212/Referee 14 (§1.3 of the P212 proof pack).

**Theorem P219 (draft).** For every fixed \(0<\varepsilon<1/10\) there exist
constants \(\delta(\varepsilon)>0\) and \(\tau(\varepsilon)>0\), depending only
on \(\varepsilon\), with the following property. For all sufficiently large
\(X\), all
\[
  X^{1/3+\varepsilon}\le H\le X^{1-\varepsilon},
\]
there is a set \(E\subset[X,2X]\) of measure \(O_\varepsilon(X^{1-\tau})\) such
that, uniformly for every integer \(1\le g\le X^{\delta}\) and every
\(x\in[X,2X]\setminus E\),
\[
  \sum_{x<n\le x+H} d_2(n)d_2(n+g)
   = C(g,2,2)\,H(\log X)^2\bigl(1+O(\varepsilon)\bigr).
 \tag{0.1}
\]
The implied constant is independent of \(g,x,H,X\); it depends only on
\(\varepsilon\).

This is the fixed-\(g\) theorem P216 upgraded to a single exceptional set that
works simultaneously for all positive shifts up to a power of \(X\). The power
\(\delta\) depends on the unspecified quantitative exponent in the input
(I1) below.

## 1. External inputs, quoted from local archives

Throughout put \(X\ge 2\) large and \(t=\log X\). We use the
probability-normalised Gowers norms \(\|\cdot\|_{U^s(I)}\) of
[MRTT-II, §1.2]. For an interval \(I\) of length \(H\),
\[
 \|w\|_{L^p(I)}:=\left(\frac1H\sum_{n\in I}|w(n)|^p\right)^{1/p},
\]
and the dual norm is
\[
 \|w\|_{U^{2,*}(I)}
 :=\sup_{\|h\|_{U^2(I)}\le1}
   \left|\frac1H\sum_{n\in I}h(n)w(n)\right|.
 \tag{1.0}
\]

### (I1) Quantitative \(U^2\) smallness

By MRSTT II (arXiv:2411.05770), the paragraph after Theorem 1.3 and before
Remark 1.4 (local `tmp/ref9/2411pdf.txt`, lines 653--656), for
\[
  X^{1/3+\varepsilon}\le H\le X^{1-\varepsilon}
\]
one has
\[
  \|d_2-d_2^\sharp\|_{U^2(x,x+H]}\le X^{-c}
 \tag{1.1}
\]
for some \(c=c(\varepsilon,\eta)>0\), for all \(x\in[X,2X]\) outside of a set
\(E_0\) of measure \(O_{\varepsilon,\eta}(X^{1-c})\).
Here \(d_2^\sharp\) is defined below.

### (I2) Definition of \(d_2^\sharp\), and the freedom in \(\eta\)

For any fixed
\[
  0<\eta\le \frac1{20},
 \tag{1.2}
\]
put
\[
  r=\eta\log X,\qquad R=X^\eta=e^r,
\]
and define, for \(m\ge1\),
\[
 P_m(t):=\begin{cases}
 2,&m\le R,\\
 \dfrac{t}{r}-2,&R<m\le R^2,\\
 0,&m>R^2,
 \end{cases}
 \qquad
 d_2^\sharp(n):=\sum_{\substack{m\mid n\\m\le R^2}}P_m(\log n).
 \tag{1.3}
\]
This is (1.2)--(1.3) of MRSTT I (arXiv:2204.03754) with \(k=2\).
MRSTT II attributes its \(k=2\), \(\theta=1/3\) discorrelation estimate to
MRSTT I. MRSTT I explicitly states (local `tmp/ref11/p10.txt`, lines
148--150) that its correlation estimates for \(d_k-d_k^\sharp\) work for any
fixed \(0<\eta\le1/(10k)\), with constants allowed to depend on \(\eta\).
For us \(k=2\), so (1.2) is the permitted range; this is the precise
justification for using \(\eta=\varepsilon/40\) later.

Also \(d_2^\sharp(n)\ll_\eta d_2(n)\) pointwise (MRSTT I (3.14); quoted in
P212 (S11)).

### (I3) The two dual-norm bounds

For every finite integer interval \(I\),
\[
  \|w\|_{U^{2,*}(I)}\ll \|w\|_{L^4(I)}
 \tag{1.4}
\]
with an absolute implied constant (P215; its four-line proof is reproduced in
§4 below). For \(1\le g\le X^{\delta}\), with \(\delta\le1\), and any interval
\(I_+\) of length \(H\) whose points lie between \(X\) and \(3X\),
Shiu's fourth-moment bound gives
\[
  \sum_{n\in I_+} d_2(n+g)^4
   \ll_\eta H(\log X)^{15}.
 \tag{1.5}
\]
Consequently the right-hand side of (1.4) for \(w=d_2(\cdot+g)\) is
\(\ll_\eta(\log X)^{15/4}\), uniformly in such \(g\) and \(I_+\). The same
bound holds for \(d_2^\sharp\) because \(0\le d_2^\sharp\le d_2\).

## 2. The new uniform model lemma

Let \(t=\log x\) with \(X\le x\le2X\), let \(0<\eta\le1/20\), and let
\(0<\delta<\eta/2\). Then, uniformly for \(X\le x\le2X\) and
\(1\le g\le X^\delta\),
\[
 S_g(t):=
 \sum_{\substack{m,m'\le R^2\\(m,m')\mid g}}
 P_m(t)P_{m'}(t)\frac{(m,m')}{mm'}
 =
 \frac{\sigma_{-1}(g)}{\zeta(2)}t^2
 \left(1+O(\delta)+O_\eta\!\left(\frac{\sigma_0(g)}{t}\right)\right).
 \tag{2.1}
\]
Here \(\sigma_0(g)=\sum_{d\mid g}1\) and all implied constants are absolute
except for the explicitly indicated \(\eta\)-dependence in the last term.

### Proof of (2.1)

In the notation of the P212 proof pack, the Euler sum is
\[
 S_g(t)=\sum_{d\mid g}\frac1d\sum_{\substack{a,b\ge1\\(a,b)=1}}
          \frac{P_{da}(t)P_{db}(t)}{ab}
 =\sum_{d\mid g}\frac1d\sum_{e\ge1}\mu(e)B_d(e)^2,
 \tag{2.2}
\]
where
\[
 B_d(e):=\sum_{\substack{m\ge1\\de\mid m}} \frac{P_m(t)}{m}
          =\frac1e\sum_{a\ge1}\frac{P_{dea}(t)}{a}.
 \tag{2.3}
\]
The sums are supported on \(de\le R^2\).

Put \(v=t/r-2\). The same dyadic harmonic-sum calculation as in P212 §1.2
gives the following two asymptotic forms. In the first region \(de\le R\),
\[
 \begin{aligned}
 B_d(e)
 &=\frac1e\left(
   2\sum_{a\le R/(de)}\frac1a
   +v\sum_{R/(de)<a\le R^2/(de)}\frac1a
   \right)\\
 &=\frac1e\left(
   2\{\log(R/(de))+\gamma+O(de/R)\}
   +v\{\log R+O(de/R)\}
   \right)\\
 &=\frac1e\left(t-2\log(de)+2\gamma
             +O_\eta(de/R)\right).
 \end{aligned}
 \tag{2.4}
\]
In the second region \(R<de\le R^2\), there is no first block and
\[
   B_d(e)=\frac{v}{e}\left(\log\frac{R^2}{de}+\gamma+O(de/R^2)\right)
          =O_\eta\!\left(\frac{t}{e}\right).
 \tag{2.5}
\]
The last equality uses \(v\asymp_\eta1\) and
\(0\le\log(R^2/(de))=O(\log R)\).

For fixed \(d\) set
\[
 A_d:=t-2\log d+2\gamma.
\]
Splitting the \(e\)-sum at \(e=R/d\) and using (2.4)--(2.5), one obtains
\[
 \sum_{e\ge1}\mu(e)B_d(e)^2
 =\sum_{e\le R/d}\frac{\mu(e)}{e^2}
   \bigl(A_d-2\log e+O_\eta(de/R)\bigr)^2
   +O_\eta\!\left(\frac{t^2d}{R}\right).
 \tag{2.6}
\]
Extending the first sum to all \(e\ge1\) costs
\(O(t^2d/R)\). Indeed
\(\sum_{e>R/d} e^{-2}\bigl(A_d-2\log e\bigr)^2\ll t^2d/R\).
Using the absolutely convergent sums
\[
 \sum_{e\ge1}\frac{\mu(e)}{e^2}=\frac1{\zeta(2)},\quad
 \sum_{e\ge1}\frac{\mu(e)\log e}{e^2}=-\frac{\zeta'(2)}{\zeta(2)^2},\quad
 \sum_{e\ge1}\frac{\mu(e)(\log e)^2}{e^2}<\infty,
\]
and \(|A_d|\ll t\), it follows that the main sum in (2.6) equals
\[
  \frac{A_d^2}{\zeta(2)}+O(t).
 \tag{2.7}
\]
The error term \(O(t)\) here is an absolute constant times \(t\) because
\(|A_d|\ll t\), while the replacement error in (2.4) contributes at most
\[
 O_\eta\!\left(t\frac dR\sum_{e\le R/d}\frac1e\right)
 =O_\eta\!\left(\frac{t^2d}{R}\right).
\]
Combining (2.6)--(2.7),
\[
 S_g(t)
 =\frac1{\zeta(2)}\sum_{d\mid g}\frac{A_d^2}{d}
  +O_\eta\!\left(\frac{t^2}{R}\sum_{d\mid g}1\right)
  +O\!\left(t\sum_{d\mid g}\frac1d\right).
 \tag{2.8}
\]
Since \(d\le g\le X^\delta\), we have \(\log d\le\delta t\) and
\[
 A_d^2=t^2-4t(\log d-\gamma)+O(t^2\delta^2).
\]
Therefore
\[
 \sum_{d\mid g}\frac{A_d^2}{d}
 =t^2\sigma_{-1}(g)\{1+O(\delta)\}+O(t\sigma_{-1}(g)).
 \tag{2.9}
\]
Because \(R=X^\eta\) and \(\delta<\eta/2\), \(t^2/R=o(t)\).
Finally \(\sigma_0(g)\ge\sigma_{-1}(g)\ge1\). Inserting (2.9) into (2.8)
gives (2.1). \(\square\)

**Uniform divisor-function bound.** For \(g\le X^\delta\),
\[
 \sigma_0(g)\le \exp\!\bigl(O(\log X/\log\log X)\bigr)=X^{o(1)}.
 \tag{2.10}
\]
Thus \(O_\eta(\sigma_0(g)/t)=o(1)\) uniformly in \(1\le g\le X^\delta\).

## 3. Proof of P219

Let \(\varepsilon\in(0,1/10)\) be fixed. Choose
\[
 \eta:=\varepsilon/40\quad(\le1/20)
 \tag{3.1}
\]
and let \(c=c(\varepsilon,\eta)>0\) be the exponent supplied by (I1) for this
choice of \(\eta\). Put \(c_*:=\min(c,1/2)\). Choose
\[
 \delta:=\min\left\{\frac {c_*}8,\frac\eta4,\frac{\varepsilon}{100}\right\}>0,
 \qquad \tau:=\frac {c_*}2.
 \tag{3.2}
\]
Let \(E_0\subset[X,2X]\) be the exceptional set in (I1). Put
\[
 E:=\left([2X-X^\delta,2X]\right)
 \ \cup\
 \bigcup_{\substack{0\le g\le X^\delta\\g\in\mathbb Z}}(E_0-g)\cap[X,2X].
 \tag{3.3}
\]
Then, using \(\delta<c_*/2\) and \(\delta\le1-c_*/2\),
\[
 |E|\ll X^\delta+(1+X^\delta)|E_0|
       \ll X^{1-c+\delta}+X^\delta
       =O_\varepsilon(X^{1-\tau}).
 \tag{3.4}
\]
Let \(x\in[X,2X]\setminus E\), let \(I=(x,x+H]\), and let
\(1\le g\le X^\delta\). Both \(x\) and \(x+g\) belong to \([X,2X]\) and avoid
\(E_0\), by construction. Write
\[
 f:=d_2-d_2^\sharp,\qquad
 \sum_I d_2(n)d_2(n+g)
   =\sum_I d_2^\sharp(n)d_2^\sharp(n+g)
    +\sum_I f(n)d_2(n+g)
    +\sum_I d_2^\sharp(n)f(n+g),
 \tag{3.5}
\]
using \(d_2=(d_2-d_2^\sharp)+d_2^\sharp\). (No \(f(n)f(n+g)\) term remains
because the \(f\)-part of the second factor was put in the last sum.)

### 3.1 The two cross terms

By (1.1), at the starting points \(x\) and \(x+g\),
\[
 \|f\|_{U^2(x,x+H]}\le X^{-c},\qquad
 \|f(\cdot+g)\|_{U^2(x+g,x+g+H]}\le X^{-c}.
 \tag{3.6}
\]
Therefore, by the definition of the dual norm on \(I\) and by (I3),
\[
 \begin{aligned}
 \left|\sum_I f(n)d_2(n+g)\right|
 &\le H\|f\|_{U^2(I)}\|d_2(\cdot+g)\|_{U^{2,*}(I)}
   \ll_\eta H X^{-c}(\log X)^{15/4},\\
 \left|\sum_I d_2^\sharp(n)f(n+g)\right|
 &\le H\|d_2^\sharp\|_{U^{2,*}(I)}
     \|f\|_{U^2(I+g)}
   \ll_\eta H X^{-c}(\log X)^{15/4}.
 \end{aligned}
 \tag{3.7}
\]
In the second line we also used
\(d_2^\sharp\ll_\eta d_2\) and (1.2)--(1.4). Both right-hand sides are
\(O_{\varepsilon,\eta}(H X^{-c/2})\) for large \(X\), hence, since
\(H\ge X^{1/3+\varepsilon}\), they are \(o(H)\). They are negligible
compared with the error in (0.1).

### 3.2 Freezing the model at the left endpoint

Define
\[
 d_{2,x}^\sharp(n):=\sum_{\substack{m\mid n\\m\le2R^2}}P_m(\log x)
 \quad(n\ge1).
 \tag{3.8}
\]
Since \(P_m=2\) for \(m\le R\) and \(P_m(t)=t/r-2\) for \(R<m\le R^2\), for
\(n\in I\) we have
\[
 \bigl|d_2^\sharp(n)-d_{2,x}^\sharp(n)\bigr|
 \le \frac{\log(n/x)}r\sum_{\substack{m\mid n\\R<m\le R^2}}1
 \ll_\eta \frac{H}{Xr}\,\tau(n)=
 \frac{H}{X\eta\log X}\tau(n).
 \tag{3.9}
\]
Similarly, for \(n\in I\), since \(g\le X^\delta\le H\),
\(\log((n+g)/x)\le2H/X\), and hence
\[
 \bigl|d_2^\sharp(n+g)-d_{2,x}^\sharp(n+g)\bigr|
 \ll_\eta \frac{H}{X\eta\log X}\tau(n+g).
 \tag{3.10}
\]
Also \(0\le d_2^\sharp(n)\ll_\eta\tau(n)\) and
\(0\le d_{2,x}^\sharp(n)\ll_\eta\tau(n)\).

Using Cauchy--Schwarz and the short-interval second-moment bound
\[
 \sum_{y<n\le y+H}\tau(n)^2\ll H(\log X)^3
 \quad (X\le y\le3X)
 \tag{3.11}
\]
(Shiu), we obtain from (3.9)--(3.10)
\[
 \begin{aligned}
 &\left|\sum_{n\in I}
   d_2^\sharp(n)d_2^\sharp(n+g)
   -d_{2,x}^\sharp(n)d_{2,x}^\sharp(n+g)\right|\\
 &\qquad\ll_\eta
   \frac{H}{X\eta\log X}\sum_{n\in I}\tau(n)\tau(n+g)
   \ll_\eta \frac{H^2(\log X)^3}{X\eta\log X}\\
 &\qquad=O_\eta\!\left(\frac{H^2(\log X)^2}{X\eta}\right)
   =o(H\log^2X),
 \end{aligned}
 \tag{3.12}
\]
because \(H\le X^{1-\varepsilon}\). Thus the left endpoint can replace
\(\log n\) inside \(d_2^\sharp\) with a negligible error, uniformly in
\(g\le X^\delta\).

### 3.3 The frozen model term

Put \(M_g(x):=\sum_{n\in I}d_{2,x}^\sharp(n)d_{2,x}^\sharp(n+g)\). Expanding
the two divisor sums,
\[
 M_g(x)=\sum_{m,m'\le R^2}P_m(\log x)P_{m'}(\log x)
 \ \#\{n\in I:m\mid n,\ m'\mid n+g\}.
 \tag{3.13}
\]
The congruence \(n\equiv0\pmod m,\ n\equiv g\pmod{m'}\) is solvable iff
\((m,m')\mid g\), and then its solutions have density
\((m,m')/(mm')\). Hence
\[
 \#\{n\in I:\ldots\}
 =H\frac{(m,m')}{mm'}+O(1)
 \quad\text{if }(m,m')\mid g,
 \tag{3.14}
\]
and it is \(0\) otherwise. Inserting (3.14) into (3.13),
\[
 M_g(x)=H\,S_g(\log x)+O(R^4),
 \qquad R^4=X^{4\eta}=X^{\varepsilon/10}.
 \tag{3.15}
\]
Since \(H\ge X^{1/3+\varepsilon}\), the error is
\(O(X^{\varepsilon/10})=o(H)\).
Apply (2.1) with \(t=\log x\), and use
\(\sigma_0(g)=X^{o(1)}\) uniformly (2.10), together with
\(\log x=\log X+O(1)\). This yields
\[
 M_g(x)
 =C(g,2,2)\,H(\log X)^2
   \bigl(1+O(\delta)+o(1)+O(1/\log X)\bigr).
 \tag{3.16}
\]
The \(o(1)\) is uniform in \(g\le X^\delta\).

### 3.4 Conclusion

Combining (3.5), (3.7), (3.12), (3.15)--(3.16), and
\(\delta\le\varepsilon/100\), we obtain (0.1) for all sufficiently large
\(X\) with the asserted uniformity. \(\square\).

## 4. Reproduction of the dual-norm lemma (P215)

For completeness, let \(I\) be an interval and let
\(\|w\|_{U^{2,*}(I)}\) be the dual of the probability-normalised
\(U^2(I)\)-norm, as specified in (1.0); \(L^4(I)\) is likewise the
probability-normalised \(L^4\)-norm.
For \(\|g\|_{U^2(I)}\le1\), extend \(g\) by zero to \(\mathbb Z\) and put
\(G=g1_I\), \(\widehat G(\alpha)=\sum_n g(n)1_I(n)e(-\alpha n)\). Then
\[
 \begin{aligned}
 \left|\mathbb E_{n\in I}[g(n)w(n)]\right|
 &=\frac1H\left|\int_\mathbb T
   \widehat G(\alpha)\widehat{w1_I}(\alpha)^*\,d\alpha\right|\\
 &\le\frac1H\|\widehat G\|_{L^4(\mathbb T)}
       \|\widehat{w1_I}\|_{L^{4/3}(\mathbb T)}\\
 &\le\frac1H\|G\|_{U^2(\mathbb Z)}
     \|w1_I\|_{\ell^4}\\
 &\le\frac1H\cdot H^{3/4}\cdot
     \left(\sum_{n\in I}|w(n)|^4\right)^{1/4}.
 \end{aligned}
\]
In the third line we used the Fourier identity
\(\|\widehat G\|_4=\|G\|_{U^2(\mathbb Z)}\) and Hausdorff--Young.
The elementary bound \(\|1_I\|_{U^2(\mathbb Z)}^4\ll H^3\) gives the last
line. Taking the supremum over \(g\) proves (1.4).

## 5. Consequences for the audit

1. **New range.** P216 is the special case of a fixed shift. The new point is
   that one exceptional set works for every \(1\le g\le X^\delta\), with
   \(\delta>0\) absolute for each fixed \(\varepsilon\). This is not a
   consequence of averaging P216 over \(g\): the union bound is only possible
   because the cross-term estimate is uniform after shifting its interval.
2. **Not a twin-prime theorem.** The theorem is about divisor correlations,
   not about primes. It does not produce a lower bound for pairs of primes.
3. **Status of the claimed new lemma.** The constants in (0.1) depend on
   \(\varepsilon\); \(\delta\) also depends on the unspecified positive
   constant \(c(\varepsilon,\eta)\) from MRSTT. This is a qualitative power
   range, not an explicit numerical exponent.
4. **Possible corollary.** Taking a shift \(g\le X^\delta\) maximizing
   \(\sigma_{-1}(g)\) and using Gronwall's classical bound gives, for almost
   all \(x\), a short-interval correlation at least
   \[
     \left(\frac{e^\gamma}{\zeta(2)}+o(1)\right)
     H(\log X)^2\log\log X.
   \]
   This is only a corollary and is not claimed as the main novelty.

## 6. Questions for adversarial referee

1. Is (2.1) uniform in \(g\le X^\delta\)? Check especially the errors in
   (2.4)--(2.9): the factor \(\sigma_0(g)\), the loss \(t^2/R\), and the use
   of \(\delta<\eta/2\).
2. Is the truncation in (2.6) legitimate with the approximate \(B_d(e)\)?
   Check the \(|A_d|\ll t\) bound and the \(\eta\)-dependence.
3. Does (I1) remain valid when \(\eta=\varepsilon/40\) is changed from the
   paper's default \(1/20\), on the strength of the sentence after (1.3) in
   MRSTT I?
4. Is (3.12) uniform in \(g\le X^\delta\) and valid for all intervals
   \(I+g\subset[X,3X]\)? Are the moments in (3.11) available for
   \(H\ge X^{1/3+\varepsilon}\)?
5. Does (1.4), applied to \(w=d_2(\cdot+g)\) on \(I\), give the exact
   \(H\)-factor and no hidden shift problem in the last term of (3.5)?
6. Does the union bound (3.3)--(3.4) require restricting the range of \(x\)?
   Is the loss \(X^\delta\) negligible against \(O(X^{1-\tau})\)?
7. Are there any known prior results that give the simultaneous range
   \(1\le g\le X^\delta\) (rather than averaged over \(g\))? If yes, give a
   reference and reformulate the novelty claim.
8. Final verdict: accepted / accepted with corrections / rejected, with a
   list of mandatory corrections.
