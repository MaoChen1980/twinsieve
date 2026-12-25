# Simultaneous small-shift divisor correlations in almost all short intervals

> **RETRACTED — 2026-12-25 (Round 70 / C-48).** The proofs of Theorems 1.1, 1.2 and 1.3 (and all abstract claims) depend on the dual-Gowers inequality P215, which is **false**. The proof misapplies Hausdorff–Young to \(p=4>2\); an explicit Rademacher counterexample family is proved in [ROUND70](../ROUND70-retraction-dual-gowers.md). The theorem statements here are withdrawn as unproved (not disproved). This file is retained for provenance.

**Mao Chen** (Twinsieve Working Group; software project: <https://github.com/MaoChen1980/twinsieve>)

**Keywords:** divisor correlation; short intervals; almost all x; simultaneous shifts; Gowers norm; dual norm; singular series

**2010 Mathematics Subject Classification:** 11N37 (primary); 11N25; 11P32 (context only).

**Status:** **RETRACTED** — Theorems 1.1–1.3 are withdrawn (C-48); see the notice above. Formerly an unreviewed preprint, no DOI. Companion Chinese round reports: `docs/ROUND67`–`docs/ROUND70`; the retraction is recorded in `docs/REPORT.md` §10.3 (C-48).

---

## Abstract

Let \(d_2(n)=\sum_{d\mid n}1\). We prove a simultaneous-in-shift version of the short-interval divisor correlation theorem. For every fixed \(\varepsilon>0\) and every \(\kappa>0\) there exist constants \(\delta=\delta(\varepsilon,\kappa)>0\) and \(\tau=\tau(\varepsilon,\kappa)>0\) such that, for all sufficiently large \(X\), all \(H\) with
\[
 X^{1/3+\varepsilon}\le H\le X^{1-\varepsilon},
\]
and all \(x\in[X,2X]\) outside one exceptional set \(E=E(X,\varepsilon,\kappa,H)\) of measure \(O_{\varepsilon,\kappa}(X^{1-\tau})\), one has, **uniformly for every integer \(1\le g\le X^{\delta}\)**,
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
   = \frac{\sigma_{-1}(g)}{\zeta(2)}\,H(\log X)^2\bigl(1+O(\kappa)\bigr),
 \qquad \sigma_{-1}(g)=\sum_{d\mid g}\frac1d .
 \tag{0.1}
\]
The proof produces an absolute implied constant in the last \(O(\kappa)\) error (equivalently, for every \(\kappa>0\) the relative error can be made at most \(\kappa\)). The constant is independent of \(x,H,g,X\). In earlier fixed-shift work the exceptional set was allowed to depend on \(g\); here the union bound is absorbed by a power-saving shift range \(g\le X^\delta\). The proof combines (i) the quantitative \(U^2\)-discorrelation estimate for the Matomäki–Radziwiłł–Shao–Tao–Teräväinen divisor approximant, (ii) a dual-Gowers bound \( \|w\|_{U^{2,*}(I)}\ll \|w\|_{L^4(I)}\), (iii) a uniform version of the exact model–model Euler sum, and (iv) Shiu's second/fourth moment bounds in short intervals. All inputs are unconditional. No result here proves or disproves the twin prime conjecture.

As a quantitative consequence, we prove a two-sided asymptotic for the **maximal** correlation over all \(1\le g\le X^\delta\): it is asymptotic to \((e^\gamma/\zeta(2))H(\log X)^2\log\log X\), whereas the minimum is \((1/\zeta(2))H(\log X)^2\) and the average over shifts is \((1+o(1))H(\log X)^2\). Thus the uniform shift range sees the full extremal range of the singular series.

The same proof gives an explicit rate-range trade-off. For example, for every \(0<\alpha<1\), the correlation formula holds uniformly for all \(1\le g\le \exp((\log X)^{1-\alpha})\) with relative error \(O_{\varepsilon,\alpha}((\log X)^{-\alpha})\); for every \(A>0\), it holds for all \(1\le g\le X^{1/(\log\log X)^A}\) with relative error \(O_{\varepsilon,A}((\log\log X)^{-A})\).

---

## 1. Introduction and statement

### 1.1 Context

For a fixed nonzero integer \(g\), the divisor-correlation conjecture predicts the full-range asymptotic
\[
 \sum_{n\le X}d_2(n)d_2(n+g)
 \sim \frac{\sigma_{-1}(g)}{\zeta(2)}X(\log X)^2.
\]
The short-interval version with a fixed shift \(g\) and almost all window positions \(x\) in the range \(H\ge X^{1/3+\varepsilon}\) was established in the companion preprint [P216]:
\[
 \sum_{x<n\le x+H} d_2(n)d_2(n+g)
 = \frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2(1+o(1)),
 \qquad |E_g|=O(X^{1-c}).
 \tag{1.1}
\]
The exceptional set in (1.1) is allowed to depend on the fixed shift \(g\). The main point of the present paper is that the quantitative \(U^2\) input holds after translation of the window, so a union bound upgrades (1.1) to one exceptional set that works for **all** \(g\) in a polynomial range.

Two adjacent results frame the quantifiers. Pliego–Sun–Wang [PSW] prove an asymptotic for almost all \(x\) **and** almost all shifts \(h\le H_2\le H_1^{1-\varepsilon}\); their conclusion does not assert control for every shift in a range at a given \(x\). Matomäki–Radziwiłł–Shao–Tao–Teräväinen [MRTT-II, Theorem 1.6] prove full-range divisor correlations for almost all shifts (or a proportion of shifts). Neither statement is simultaneous over all \(g\le X^\delta\) for a fixed window. Conversely, our window range is the same as [P216] and is much longer than that of [PSW]; we do not claim an improvement in window length, and we make no claim of priority beyond the searches recorded in §6.

### 1.2 Main theorem

**Theorem 1.1.** For every fixed \(0<\varepsilon<1/10\) and every
\(\kappa>0\) there exist
\(\delta=\delta(\varepsilon,\kappa)>0\) and
\(\tau=\tau(\varepsilon,\kappa)>0\) such that,
for all sufficiently large \(X\), for every
\[
 X^{1/3+\varepsilon}\le H\le X^{1-\varepsilon},
\]
there is a set \(E\subset[X,2X]\) of Lebesgue measure
\(O_{\varepsilon,\kappa}(X^{1-\tau})\) with the following property: for every
\(x\in[X,2X]\setminus E\) and every integer \(1\le g\le X^\delta\),
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
   =\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
     \bigl(1+O(\kappa)\bigr).
 \tag{1.2}
\]
The implied constant is absolute and independent of \(x,H,g,X\).

The power \(\delta\) is qualitative: it depends on the unspecified positive
exponent \(c(\varepsilon,\eta)\) in the quantitative \(U^2\) estimate (2.1).
No explicit numerical value of \(c\) is needed.

**Theorem 1.2 (extremal and average small-shift correlations).** For every
\(0<\varepsilon<1/10\) and every \(\kappa>0\) there exist
\(\delta,\tau>0\) such that, for all sufficiently large \(X\), all
\(X^{1/3+\varepsilon}\le H\le X^{1-\varepsilon}\), there is a set
\(E\subset[X,2X]\) of measure \(O_{\varepsilon,\kappa}(X^{1-\tau})\) such
that, for every \(x\in[X,2X]\setminus E\), writing
\(A_g(x,H):=\sum_{x<n\le x+H}d_2(n)d_2(n+g)\),
\[
 \begin{aligned}
 \min_{1\le g\le X^\delta} A_g(x,H)
   &=\bigl(1+O(\kappa)\bigr)\frac{H(\log X)^2}{\zeta(2)},\\
 \frac1{\lfloor X^\delta\rfloor}\sum_{g=1}^{\lfloor X^\delta\rfloor}A_g(x,H)
   &=\bigl(1+O(\kappa)\bigr)H(\log X)^2,\\
 \max_{1\le g\le X^\delta} A_g(x,H)
   &=\bigl(1+O(\kappa)\bigr)\frac{e^\gamma}{\zeta(2)}
     H(\log X)^2\log\log X .
 \end{aligned}
 \tag{1.3}
\]
The implied constants in the three \(O(\kappa)\) terms are absolute.
The theorem is an immediate but sharp corollary of Theorem 1.1:
Gronwall's theorem
\(\limsup_{m\to\infty}\sigma_{-1}(m)/(e^\gamma\log\log m)=1\)
gives \(\max_{g\le X^\delta}\sigma_{-1}(g)
\sim e^\gamma\log\log(X^\delta)
\sim e^\gamma\log\log X\), while
\(\sigma_{-1}(g)\ge1=\sigma_{-1}(1)\). The average uses
\(\sum_{g\le G}\sigma_{-1}(g)=\zeta(2)G+O(\log G)\). The parameter
\(\kappa\) may be chosen arbitrarily small (at the cost of shrinking the
power range \(\delta\)).

**Theorem 1.3 (rate-range trade-off).** Fix \(0<\varepsilon<1/10\), put
\(\eta=\varepsilon/40\), let \(c=c(\varepsilon,\eta)>0\) be the exponent in
(I1), and put \(c_*=\min(c,1/2)\). Then there is
\(c_0=c_0(\varepsilon)>0\) such that the following holds. Let
\(\delta:(1,\infty)\to(0,c_0]\) be any positive function with
\(\delta(X)\to0\) as \(X\to\infty\), and put \(G(X)=X^{\delta(X)}\). For
all sufficiently large \(X\), all
\(X^{1/3+\varepsilon}\le H\le X^{1-\varepsilon}\), there is a set
\(E\subset[X,2X]\) of measure \(O_\varepsilon(X^{1-c_*/2})\) such that,
uniformly for \(x\in[X,2X]\setminus E\) and \(1\le g\le G(X)\),
\[
 A_g(x,H)=\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
 \left(1+O\bigl(\delta(X)\bigr)+O_\varepsilon\!\left(\frac1{\log X}\right)\right).
 \tag{1.4}
\]
The implied constant in the \(O(\delta(X))\) term is absolute. In
particular:
\[
 \begin{aligned}
 0<\alpha<1:\quad &G(X)=\exp\{(\log X)^{1-\alpha}\},\\
 & A_g(x,H)=\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
   \left(1+O_{\varepsilon,\alpha}\!\left((\log X)^{-\alpha}\right)\right);\\[1mm]
 A>0:\quad &G(X)=X^{1/(\log\log X)^A},\\
 & A_g(x,H)=\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
   \left(1+O_{\varepsilon,A}\!\left((\log\log X)^{-A}\right)\right).
 \end{aligned}
 \tag{1.5}
\]
Thus the power-saving shift range of Theorem 1.1 can be traded for an
arbitrary logarithmic or log-logarithmic error rate.

### 1.3 Scope

Theorem 1.1 concerns \(d_2\), not the prime indicator. The factor
\(\sigma_{-1}(g)/\zeta(2)\) is the standard singular-series constant of the
divisor correlation. Having a uniform main term for all small shifts does not
create a lower bound for twin primes, and no parity-breaking assertion is made.

---

## 2. Notation and external inputs

For an interval \(I\) of length \(H\), set
\[
 \|w\|_{L^p(I)}:=\left(\frac1H\sum_{n\in I}|w(n)|^p\right)^{1/p},
\]
and use the probability-normalised Gowers norms \(\|\cdot\|_{U^s(I)}\) and the dual norm
\[
 \|w\|_{U^{2,*}(I)}
 :=\sup_{\|h\|_{U^2(I)}\le1}
   \left|\frac1H\sum_{n\in I}h(n)w(n)\right|
 \tag{2.0}
\]
from [MRTT-II, §1.2]. All logarithmic powers in estimates are in base \(e\).
Put \(\tau(n)=\sum_{d\mid n}1=d_2(n)\) when convenient.

### 2.1 The divisor approximant

For any fixed
\[
 0<\eta\le\frac1{20},
\]
put
\[
 r=\eta\log X,\qquad R=X^\eta=e^r,
 \tag{2.1}
\]
and define
\[
 P_m(t):=
 \begin{cases}
 2,&m\le R,\\[2mm]
 \dfrac{t}{r}-2,&R<m\le R^2,\\[2mm]
 0,&m>R^2,
 \end{cases}
 \qquad
 d_2^\sharp(n):=\sum_{\substack{m\mid n\\m\le R^2}}P_m(\log n).
 \tag{2.2}
\]
This is the \(k=2\) case of [MRTT-I, (1.2)–(1.3)]. In particular, for
\(n\in[X,3X]\),
\[
 0\le d_2^\sharp(n)\ll_\eta d_2(n),\qquad
 P_m(t)\asymp_\eta1\quad(m\le R^2,\ t\asymp\log X).
 \tag{2.3}
\]
[MRTT-I] states after (1.3) that its correlation estimates for
\(d_k-d_k^\sharp\) remain valid for a general fixed
\(0<\eta\le1/(10k)\), with implied constants depending on \(\eta\). For
\(k=2\), this gives the range (2.1). [MRTT-II] attributes its
\(k=2\), \(\theta=1/3\) discorrelation estimate to [MRTT-I].

### 2.2 Quantitative \(U^2\) input

We use the following consequence of [MRTT-II, Theorem 1.1(iii) and the
paragraph after Theorem 1.3].

**(I1)** Fix \(\varepsilon>0\), \(0<\eta\le1/20\), and let \(d_2^\sharp\) be as
in (2.2). There is \(c=c(\varepsilon,\eta)>0\) such that for
\[
 X^{1/3+\varepsilon}\le H\le X^{1-\varepsilon}
\]
there is a set \(E_0=E_0(X,\varepsilon,H,\eta)\subset[X,2X]\) with
\[
 |E_0|=O_{\varepsilon,\eta}(X^{1-c})
 \tag{2.4}
\]
and, for every \(x\in[X,2X]\setminus E_0\),
\[
 \|d_2-d_2^\sharp\|_{U^2(x,x+H]}\le X^{-c}.
 \tag{2.5}
\]
The locality of (2.5) in the interval is essential below: it will be applied
at both \(x\) and \(x+g\).

### 2.3 Shiu's moment bounds

We use Shiu's theorem in the following immediate forms. If
\(X\le y\le3X\) and \(X^{1/3+\varepsilon}\le H\le X^{1-\varepsilon}\), then
\[
 \sum_{y<n\le y+H}d_2(n)^2\ll H(\log X)^3,\qquad
 \sum_{y<n\le y+H}d_2(n)^4\ll H(\log X)^{15}.
 \tag{2.6}
\]
These are Shiu's bound applied to the nonnegative multiplicative functions
\(f=d_2^2\) and \(f=d_2^4\), using
\(f(p)=4\), respectively \(16\), and
\(\sum_{p\le x}1/p=\log\log x+O(1)\). The condition
\(H\ge X^{1/3+\varepsilon}\) is well inside Shiu's permitted range.

---

## 3. Two auxiliary lemmas

### 3.1 Dual-Gowers bound

**Lemma 3.1.** For every finite integer interval \(I\) and every function
\(w:I\to\mathbb C\),
\[
 \|w\|_{U^{2,*}(I)}
 \ll \left(\frac1{|I|}\sum_{n\in I}|w(n)|^4\right)^{1/4}
 =\|w\|_{L^4(I)} .
 \tag{3.1}
\]

*Proof.* Let \(\|h\|_{U^2(I)}\le1\), extend \(h\) by zero to \(\mathbb Z\),
and put \(H=|I|\), \(Hh=h1_I\). By Plancherel on \(\mathbb Z\),
Hölder, the Fourier identity
\(\|\widehat{Hh}\|_{L^4(\mathbb T)}=\|Hh\|_{U^2(\mathbb Z)}\), and
Hausdorff–Young (\(4/3\)),
\[
 \begin{aligned}
 \left|\frac1H\sum_{n\in I}h(n)w(n)\right|
 &=\frac1H\left|\int_{\mathbb T}
   \widehat{Hh}(\alpha)\,
   \overline{\widehat{w1_I}(\alpha)}\,d\alpha\right|\\
 &\le\frac1H\|\widehat{Hh}\|_4\,
            \|\widehat{w1_I}\|_{4/3}\\
 &\le\frac1H\|Hh\|_{U^2(\mathbb Z)}
            \left(\sum_{n\in I}|w(n)|^4\right)^{1/4}\\
 &\ll H^{-1}\cdot H^{3/4}\cdot
     \left(\sum_{n\in I}|w(n)|^4\right)^{1/4}.
 \end{aligned}
\]
Taking the supremum over \(h\) gives (3.1). \(\square\)

### 3.2 Uniform model–model Euler sum

Let \(t=\log x\) with \(X\le x\le2X\), let \(0<\eta\le1/20\), and let
\(0<\delta<\eta/2\). Define
\[
 S_g(t):=\sum_{\substack{m,m'\le R^2\\(m,m')\mid g}}
 P_m(t)P_{m'}(t)\frac{(m,m')}{mm'},
 \qquad \sigma_0(g):=\sum_{d\mid g}1.
 \tag{3.2}
\]

**Lemma 3.2 (uniform model lemma).** Uniformly for \(X\le x\le2X\) and
\(1\le g\le X^\delta\),
\[
 S_g(t)=
 \frac{\sigma_{-1}(g)}{\zeta(2)}\,t^2
 \left(1+O(\delta)+O_\eta\!\left(\frac{\sigma_0(g)}{R}\right)
 +O\!\left(\frac1t\right)\right).
 \tag{3.3}
\]

*Proof.* Write \(m=da\), \(m'=db\) with \(a,b\) coprime, so that
\(d=(m,m')\mid g\). Using
\(1_{(a,b)=1}=\sum_{e\mid(a,b)}\mu(e)\), we obtain, exactly as in the
\(k=2\) model computation,
\[
 S_g(t)=\sum_{d\mid g}\frac1d\sum_{e\ge1}\mu(e)B_d(e)^2,
 \qquad
 B_d(e):=\sum_{a\ge1}\frac{P_{dea}(t)}{a}.
 \tag{3.4}
\]
The sums terminate at \(de\le R^2\). Put \(v:=t/r-2\asymp_\eta1\).
If \(de\le R\), the standard harmonic-sum bound gives
\[
 \begin{aligned}
 B_d(e)
 &=\frac1e\left[
   2\sum_{a\le R/(de)}\frac1a
   +v\sum_{R/(de)<a\le R^2/(de)}\frac1a
   \right]\\
 &=\frac1e\left[
   2\{\log(R/(de))+\gamma+O(de/R)\}
   +v\{\log R+O(de/R)\}
   \right]\\
 &=\frac1e\left[t-2\log(de)+2\gamma+O_\eta(de/R)\right].
 \end{aligned}
 \tag{3.5}
\]
Here we used \(2r+vr=t\). If \(R<de\le R^2\), there is no first harmonic
block, and
\[
 B_d(e)=\frac{v}{e}
 \left(\log\frac{R^2}{de}+\gamma+O(de/R^2)\right)
 =O_\eta\!\left(\frac{t}{e}\right).
 \tag{3.6}
\]

Fix \(d\) and set \(A_d:=t-2\log d+2\gamma\). Splitting the \(e\)-sum at
\(e=R/d\), using (3.5) in the first range and (3.6) in the second, gives
\[
 \sum_{e\ge1}\mu(e)B_d(e)^2
 =\sum_{e\le R/d}\frac{\mu(e)}{e^2}
   \left(A_d-2\log e+O_\eta(de/R)\right)^2
   +O_\eta\!\left(\frac{t^2d}{R}\right).
 \tag{3.7}
\]
Extending the finite first sum to all \(e\ge1\) changes it by
\(O(t^2d/R)\), because
\(\sum_{e>R/d}e^{-2}(A_d-2\log e)^2\ll t^2d/R\). By the absolutely
convergent sums
\[
 \sum_{e\ge1}\frac{\mu(e)}{e^2}=\frac1{\zeta(2)},\quad
 \sum_{e\ge1}\frac{\mu(e)\log e}{e^2}
   =-\frac{\zeta'(2)}{\zeta(2)^2},\quad
 \sum_{e\ge1}\frac{\mu(e)(\log e)^2}{e^2}<\infty,
\]
and \(|A_d|\ll t\), the main part of the first sum equals
\[
 \frac{A_d^2}{\zeta(2)}+O(t).
 \tag{3.8}
\]
The \(O_\eta(de/R)\) perturbation in (3.7) contributes at most
\[
 O_\eta\!\left(\sum_{e\le R/d}
   \frac{(|A_d|+\log e)de/R+(de/R)^2}{e^2}\right)
 =O_\eta\!\left(\frac{t^2d}{R}\right).
\]
Consequently,
\[
 S_g(t)=\frac1{\zeta(2)}\sum_{d\mid g}\frac{A_d^2}{d}
 +O_\eta\!\left(\frac{t^2}{R}\sum_{d\mid g}1\right)
 +O\!\left(t\sum_{d\mid g}\frac1d\right).
 \tag{3.9}
\]
Since \(d\le g\le X^\delta\), we have \(\log d\le\delta t\), and hence
\[
 A_d^2=t^2-4t(\log d-\gamma)+O(\delta^2t^2).
\]
It follows that
\[
 \sum_{d\mid g}\frac{A_d^2}{d}
 =t^2\sigma_{-1}(g)\{1+O(\delta)\}
  +O(t\sigma_{-1}(g)).
 \tag{3.10}
\]
Since \(R=X^\eta\) and \(\delta<\eta/2\), \(t^2/R=o(t)\). Dividing (3.9)
by \(t^2\sigma_{-1}(g)/\zeta(2)\) and using
\(\sigma_0(g)\ge\sigma_{-1}(g)\ge1\) gives
\(1+O(\delta)+O_\eta(\sigma_0(g)/R)+O(1/t)\), which is (3.3). \(\square\)

Finally, the divisor-function bound
\[
 \sigma_0(g)\le
 \exp\!\bigl(O(\log X/\log\log X)\bigr)=X^{o(1)}
 \quad(1\le g\le X^\delta)
 \tag{3.11}
\]
makes \(O_\eta(\sigma_0(g)/t)=o(1)\) uniform in \(g\le X^\delta\).

---

## 4. Proof of Theorem 1.1

Let \(0<\varepsilon<1/10\) and \(\kappa>0\). Choose
\[
 \eta:=\frac{\varepsilon}{40}\quad\left(\le\frac1{20}\right),
 \tag{4.1}
\]
let \(c=c(\varepsilon,\eta)>0\) be the exponent in (I1) for this \(\eta\),
and put \(c_*:=\min(c,1/2)\). Define
\[
 \delta:=\min\left\{
   \frac{c_*}{8},\,\frac{\eta}{4},\,\frac{\kappa}{100}
 \right\}>0,
 \qquad
 \tau:=\frac{c_*}{2}.
 \tag{4.2}
\]
Let \(E_0\subset[X,2X]\) be the exceptional set in (2.4). Set
\[
 E:=\Bigl([2X-X^\delta,2X]\Bigr)
 \ \cup\
 \bigcup_{\substack{0\le g\le X^\delta\\g\in\mathbb Z}}
   \bigl((E_0-g)\cap[X,2X]\bigr).
 \tag{4.3}
\]
Translation preserves Lebesgue measure. From \(\delta<c_*/2\) and
\(\delta\le1-c_*/2\),
\[
 |E|\ll X^\delta+(1+X^\delta)|E_0|
       \ll X^\delta+X^{1-c+\delta}
       =O_{\varepsilon,\kappa}(X^{1-\tau}).
 \tag{4.4}
\]

Fix \(x\in[X,2X]\setminus E\), \(X^{1/3+\varepsilon}\le H\le X^{1-\varepsilon}\),
and \(1\le g\le X^\delta\). Put \(I=(x,x+H]\). By (4.3), both \(x\) and
\(x+g\) lie in \([X,2X]\) and avoid \(E_0\). Write \(f:=d_2-d_2^\sharp\).
Then
\[
 \sum_{n\in I}d_2(n)d_2(n+g)
 =\sum_{n\in I}d_2^\sharp(n)d_2^\sharp(n+g)
  +\sum_{n\in I}f(n)d_2(n+g)
  +\sum_{n\in I}d_2^\sharp(n)f(n+g).
 \tag{4.5}
\]

### 4.1 The two cross terms

By (2.5) at the starting points \(x\) and \(x+g\),
\[
 \|f\|_{U^2(I)}\le X^{-c},\qquad
 \|f(\cdot+g)\|_{U^2(I)}=\|f\|_{U^2(I+g)}\le X^{-c}.
 \tag{4.6}
\]
Shiu's fourth moment (2.6) and (2.3) show that
\[
 \|d_2(\cdot+g)\|_{L^4(I)}\le
 \left(\frac1H\sum_{n\in I}d_2(n+g)^4\right)^{1/4}
 \ll(\log X)^{15/4},
\]
and similarly \(\|d_2^\sharp\|_{L^4(I)}\ll(\log X)^{15/4}\). Lemma 3.1
therefore gives
\[
 \begin{aligned}
 \left|\sum_{n\in I}f(n)d_2(n+g)\right|
 &\le H\|f\|_{U^2(I)}\|d_2(\cdot+g)\|_{U^{2,*}(I)}
   \ll H X^{-c}(\log X)^{15/4},\\
 \left|\sum_{n\in I}d_2^\sharp(n)f(n+g)\right|
 &\le H\|d_2^\sharp\|_{U^{2,*}(I)}
      \|f(\cdot+g)\|_{U^2(I)}
   \ll H X^{-c}(\log X)^{15/4}.
 \end{aligned}
 \tag{4.7}
\]
Both are \(o(H\log^2X)\) for large \(X\), uniformly in \(g\le X^\delta\).

### 4.2 Freezing the approximant at the left endpoint

Define
\[
 d_{2,x}^\sharp(n):=
 \sum_{\substack{m\mid n\\m\le R^2}}P_m(\log x)
 \qquad(n\ge1).
 \tag{4.8}
\]
For \(n\in I\), only the range \(R<m\le R^2\) contributes to the
difference \(d_2^\sharp(n)-d_{2,x}^\sharp(n)\), and
\(P_m(\log n)-P_m(\log x)=(\log n-\log x)/r\). Thus
\[
 |d_2^\sharp(n)-d_{2,x}^\sharp(n)|
 \le\frac{\log(n/x)}r\sum_{\substack{m\mid n\\R<m\le R^2}}1
 \ll_\eta\frac{H}{Xr}\,\tau(n).
 \tag{4.9}
\]
For the shifted factor, \(g\le X^\delta\le H\), so
\(\log((n+g)/x)\le2H/X\), and hence
\[
 |d_2^\sharp(n+g)-d_{2,x}^\sharp(n+g)|
 \ll_\eta\frac{H}{Xr}\,\tau(n+g).
 \tag{4.10}
\]
Also \(0\le d_2^\sharp(n),d_{2,x}^\sharp(n)\ll_\eta\tau(n)\).
Using Cauchy–Schwarz, (2.6) for both moment sums, and symmetry of the
shifted interval,
\[
 \begin{aligned}
 &\left|\sum_{n\in I}
   d_2^\sharp(n)d_2^\sharp(n+g)
   -d_{2,x}^\sharp(n)d_{2,x}^\sharp(n+g)\right|\\
 &\qquad\ll_\eta
   \frac{H}{Xr}\sum_{n\in I}\tau(n)\tau(n+g)
   \ll_\eta
   \frac{H}{Xr}\left(\sum_{n\in I}\tau(n)^2\right)^{1/2}
                \left(\sum_{n\in I}\tau(n+g)^2\right)^{1/2}\\
 &\qquad\ll_\eta\frac{H^2(\log X)^3}{X\eta\log X}
   =O_\eta\!\left(\frac{H^2(\log X)^2}{X\eta}\right)
   =o\bigl(H(\log X)^2\bigr),
 \end{aligned}
 \tag{4.11}
\]
uniformly in \(g\le X^\delta\), because \(H\le X^{1-\varepsilon}\) and
\(\eta=\varepsilon/40\).

### 4.3 The frozen model term

Let \(M_g(x):=\sum_{n\in I}d_{2,x}^\sharp(n)d_{2,x}^\sharp(n+g)\). Expanding,
\[
 M_g(x)=
 \sum_{m,m'\le R^2}
   P_m(\log x)P_{m'}(\log x)\,
   \#\{n\in I:m\mid n,\ m'\mid n+g\}.
 \tag{4.12}
\]
The congruence \(n\equiv0\pmod m,\ n\equiv g\pmod{m'}\) is solvable if and
only if \((m,m')\mid g\). In that case the number of its solutions in an
interval of length \(H\) is
\[
 H\frac{(m,m')}{mm'}+O(1),
 \tag{4.13}
\]
and it is zero otherwise. Inserting (4.13) into (4.12),
\[
 M_g(x)=H\,S_g(\log x)+O(R^4)
 \qquad(R^4=X^{4\eta}=X^{\varepsilon/10}).
 \tag{4.14}
\]
Since \(H\ge X^{1/3+\varepsilon}\), the boundary term \(O(X^{\varepsilon/10})\)
is \(o(H)\).

Apply Lemma 3.2 with \(t=\log x\) and use
\(\sigma_0(g)=X^{o(1)}\) uniformly, (3.11), together with
\(\log x=\log X+O(1)\). We obtain
\[
 M_g(x)=
 \frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
 \bigl(1+O(\delta)+o(1)+O(1/\log X)\bigr),
 \tag{4.15}
\]
where the \(o(1)\) is uniform in \(g\le X^\delta\).

### 4.4 Conclusion

Insert (4.7), (4.11) and (4.15) into (4.5). Since
\(\delta\le\kappa/100\), the term \(O(\delta)\) is \(O(\kappa)\) with an
absolute implied constant. The remaining \(o(1)\) terms in (4.7), (4.11),
(4.15) and in the divisor-function bound (3.11) can be made at most
\(\kappa\) by taking \(X\) sufficiently large (for the fixed
\(\varepsilon,\kappa\)). Hence all error terms are bounded by
\(C\kappa H(\log X)^2\) for some absolute \(C\), for all sufficiently large
\(X\). This proves (1.2), with one exceptional set \(E\) of measure (4.4).
\(\square\)

### 4.5 Proof of Theorem 1.2

Apply Theorem 1.1 with the same \(\varepsilon\) and with
\(\kappa/4\) in place of \(\kappa\); let \(\delta,\tau,E\) be the resulting
parameters. Then, for every \(x\in[X,2X]\setminus E\) and every
\(1\le g\le G:=\lfloor X^\delta\rfloor\),
\[
 A_g(x,H)=C(g)H(\log X)^2\left(1+O(\kappa)\right),
 \qquad C(g):=\frac{\sigma_{-1}(g)}{\zeta(2)}.
 \tag{4.16}
\]
Since \(\sigma_{-1}(g)\ge1\) with equality at \(g=1\), we have
\(\min_{g\le G}C(g)=1/\zeta(2)\). Taking the minimum in (4.16) gives the
first assertion of (1.3).

For the average, use
\[
 \sum_{g\le G}\sigma_{-1}(g)
 =\sum_{d\le G}\frac1d\left\lfloor\frac Gd\right\rfloor
 =G\sum_{d\le G}\frac1{d^2}+O(\log G)
 =\zeta(2)G+O(\log G).
\]
Thus \(G^{-1}\sum_{g\le G}C(g)=1+O(\log G/G)\), and averaging (4.16)
gives the second assertion.

Finally, Gronwall's theorem gives
\[
 \max_{g\le G}\sigma_{-1}(g)
 =(e^\gamma+o(1))\log\log G
 =e^\gamma\log\log X\,(1+o(1)),
 \qquad G=X^\delta,
\]
because \(\delta>0\) is fixed and
\(\log\log G=\log\log(X^\delta)=\log\log X+O(1)\).
Taking the maximum in (4.16) therefore
gives the third assertion of (1.3). The same exceptional set \(E\) works
for all three assertions. \(\square\)

### 4.6 Proof of Theorem 1.3

Put \(c_0:=\min(c_*/8,\eta/4)\). Let \(\delta_X=\delta(X)\le c_0\) with
\(\delta_X\to0\), and repeat the decomposition (4.5) and the estimates
(4.7), (4.11), (4.14)–(4.15) with \(\delta=\delta_X\). The union bound is
unchanged:
\[
 |E|\ll X^{\delta_X}+X^{\delta_X}|E_0|
 \le X^{\delta_X}+X^{1-c+\delta_X}
 =O_\varepsilon(X^{1-c_*/2}),
\]
since \(\delta_X\le c_*/8\). The cross terms and the freezing error are
\(o(H/\log X)\), as before and uniformly in \(g\le X^{\delta_X}\).

The only new point is to bound the \(\sigma_0(g)\)-term in the refined
model lemma (3.3). We use the elementary uniform bound
\(\sigma_0(g)\le2\sqrt g\). Since \(g\le X^{\delta_X}\) and
\(\delta_X\le c_0\le\eta/4\),
\[
 \sigma_0(g)\le2X^{\delta_X/2}\le2X^{\eta/8},
 \qquad
 \frac{\sigma_0(g)}{R}\le2X^{-7\eta/8}\le \frac1{\log X}
\]
for all sufficiently large \(X\). This bound does not require
\(\delta_X\log X\to\infty\) and is uniform down to \(\delta_X\to0\);
note that the divisor estimate \(\sigma_0(g)\le
\exp(O(\log g/\log\log g))\) would not be uniform for very small \(g\).
The \(O(1/t)\) in (3.3) is also \(\ll1/\log X\), and the CRT boundary term
\(R^4=X^{4\eta}=o(H/\log X)\). The remaining non-absorbed model error is
\(O(\delta_X)\) with an absolute implied constant. This proves (1.4).

For the first line of (1.5), take \(\delta_X=(\log X)^{-\alpha}\) with
\(0<\alpha<1\): then \(X^{\delta_X}=\exp((\log X)^{1-\alpha})\) and
\(O(\delta_X)+O_\varepsilon(1/\log X)
=O_{\varepsilon,\alpha}((\log X)^{-\alpha})\).
For the second line take \(\delta_X=(\log\log X)^{-A}\), \(A>0\): then
\(X^{\delta_X}=X^{1/(\log\log X)^A}\) and
\(O(\delta_X)+O_\varepsilon(1/\log X)
=O_{\varepsilon,A}((\log\log X)^{-A})\). \(\square\)

---

## 5. Remarks on the proof

1. **Why one exceptional set can cover all shifts.** The quantitative
   \(U^2\) estimate (2.5) is local and holds at every starting point outside
   \(E_0\) within \([X,2X]\). For a given \(g\le X^\delta\) it is applied at
   \(x\) and at \(x+g\); the bad set is a translate \(E_0-g\). Taking the
   union over at most \(X^\delta\) shifts costs \(X^\delta|E_0|\), which is
   still \(o(X)\) because \(\delta<c_*/2\). The model computation in Lemma
   3.2 is deterministic and already uniform in \(g\le X^\delta\); its error
   has an explicit dependence on \(\sigma_0(g)\) and \(\delta\).
2. **Why \(\eta=\varepsilon/40\) is legitimate.** [MRTT-I] permits any fixed
   \(0<\eta\le1/(10k)\); [MRTT-II] attributes the \(k=2\), \(\theta=1/3\)
   discorrelation estimate to [MRTT-I]. Thus the implied constants and the
   positive exponent \(c\) may depend on the chosen \(\eta\); this is exactly
   what (4.2) accommodates.
3. **No averaging in \(g\).** The theorem states that at a fixed \(x\) outside
   one \((H,\varepsilon)\)-dependent exceptional set, the formula holds for
   **every** \(g\) in the range. It cannot be obtained by averaging a
   fixed-\(g\) theorem over \(g\).
4. **No effect on twin primes.** The singular series
   \(\sigma_{-1}(g)/\zeta(2)\) is a divisor-correlation constant. The theorem
   neither assumes nor implies the Hardy–Littlewood twin-prime conjecture.

---

## 6. Positioning and limits of the search

A literature check was run on arXiv metadata (query terms included
`divisor correlations` + `almost all`, `shifted divisor` + `almost all x`,
`uniformly` + `divisor correlations` + `short intervals`). The closest hits
were [PSW] and [MRTT-II]. [PSW] averages over both \(x\) and \(h\) (with
\(h\le H_2\le H_1^{1-\varepsilon}\)); [MRTT-II] is full-range in \(n\) and
averages over a proportion of shifts. No prior statement located in this
search has the quantifier “one exceptional set in \(x\), simultaneously all
\(1\le g\le X^\delta\)” in a short interval. This is a search-limited
statement, not a priority claim. General web searches and citation-network
checks were not exhaustive. The fixed-\(g\) theorem itself is the companion
preprint [P216] of this project, not a published result at the time of
writing.

The exponent range \(H\ge X^{1/3+\varepsilon}\) is inherited unchanged from
[MRTT-II]/[P216]. The new contribution is the uniformity in \(g\), not an
extension below the \(1/3\) barrier. The range \(H<X^{1/3+\varepsilon}\)
remains a separate open problem about quantitative \(U^2\) smallness for
divisor approximants.

---

## References

- **[MRTT-I]** K. Matomäki, X. Shao, T. Tao, J. Teräväinen, *Higher uniformity of arithmetic functions in short intervals I. All intervals*, Forum Math. Pi **11** (2023), e29; arXiv:2204.03754. Definition (1.2)–(1.3) of \(d_k^\sharp\); statement that the estimates allow any fixed \(0<\eta\le1/(10k)\); (3.14) \(d_k^\sharp\ll d_k\).
- **[MRTT-II]** K. Matomäki, M. Radziwiłł, X. Shao, T. Tao, J. Teräväinen, *Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*, arXiv:2411.05770 (2024; published in *Invent. Math.* **244** (2026), 967–1091, doi:10.1007/s00222-026-01408-6). Theorem 1.1(iii), the paragraph after Theorem 1.3 giving quantitative \(U^2\)-discorrelation at \(H\ge X^{1/3+\varepsilon}\), and §1.2 norms.
- **[PSW]** J. Pliego, Y.-C. Sun, M. Wang, *Local divisor correlations in almost all short intervals*, arXiv:2503.02962 — double average over \(x\) and \(h\).
- **[Shiu]** P. Shiu, *A Brun–Titchmarsh theorem for multiplicative functions*, J. reine angew. Math. **313** (1980), 161–170 — short-interval moment bounds (2.6).
- **[P216]** Twinsieve Working Group, *Fixed-shift divisor correlations in almost all short intervals, a dual Gowers bound, and a sieve closure for the Cramér model*, repository preprint `docs/papers/short-interval-fixed-shift-correlations.md` — the fixed-\(g\) predecessor, and the source of the dual-Gowers lemma and the k=2 model computation.
- **[P212 proof pack]** unpublished project proof archive `tmp/ref14/lmm_proof.md` — the model–model computation in the fixed-\(g\) case, extended here to the uniform range.

---

## 7. Scope statement

This preprint proves Theorem 1.1 unconditionally. It does not prove or disprove
the twin prime conjecture, does not give a lower bound for twin primes, and
does not improve the best known upper bound for prime gaps. The value of the
result is a new simultaneous small-shift range for an explicit, unconditional
short-interval divisor correlation theorem. The proof was checked for logical
completeness by an independent fresh-context referee; all mandatory corrections
from that report have been incorporated. The paper is not externally peer
reviewed and has no DOI.
