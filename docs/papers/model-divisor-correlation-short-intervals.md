# Short-interval correlations of the two-fold divisor approximant, uniformly in small shifts

**Mao Chen** (Twinsieve Working Group; software project: <https://github.com/MaoChen1980/twinsieve>)

**Status:** unreviewed research note, 2026-12-25 (Round 71). Unconditionally proves a theorem about the explicit MRSTT approximant \(d_2^\sharp\), **not** about \(d_2\) itself. It does not use the withdrawn dual-Gowers estimate P215/P216 or the counterexample P222.

## Abstract

Let \(d_2(n)=\sum_{d\mid n}1\), and let \(d_2^\sharp(n)\) be the explicit two-fold divisor approximant of Matomäki–Shao–Tao–Teräväinen. We prove that, for every fixed \(\theta\in(0,1/2)\) and every \(\kappa>0\), there is \(\delta=\delta(\theta,\kappa)>0\) such that for all sufficiently large \(X\), all \(X^\theta\le H\le X/(\log X)^2\), all \(x\in[X,2X]\), and all integers \(1\le g\le X^\delta\),
\[
 \sum_{x<n\le x+H}d_2^\sharp(n)d_2^\sharp(n+g)
 =\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2\bigl(1+O(\kappa)\bigr).
 \tag{0.1}
\]
No exceptional set in \(x\) is needed. This is a completely unconditional statement about the model function alone; the proof uses only its definition, elementary divisor sums, Shiu's second-moment theorem, and a deterministic lattice count. It does not give an asymptotic for the true divisor function without a new estimate for the cross terms. However, because \(0\le d_2^\sharp\ll_\eta d_2\) on \(n\in[X,3X]\), it does yield an unconditional lower bound of the conjectured order for the true correlation \(\sum_I d_2(n)d_2(n+g)\), uniformly for all windows with \(H\ge X^\theta\) and all \(1\le g\le X^\delta\); see Corollary 1.2.

## 1. The approximant and the result

For \(0<\eta\le1/8\), write \(R=X^\eta\), \(r=\log R=\eta\log X\), and set
\[
 P_m(t):=
 \begin{cases}
 2,&m\le R,\\
 \dfrac{t}{r}-2,&R<m\le R^2,\\
 0,&m>R^2,
 \end{cases}
 \qquad
 d_2^\sharp(n):=\sum_{\substack{m\mid n\\m\le R^2}}P_m(\log n).
 \tag{1.1}
\]
This is the \(k=2\) formula in [MRTT-I, (1.2)–(1.3)], used here for any
fixed \(0<\eta\le1/8\); no correlation estimate for \(d_2^\sharp\) from
that paper is required.

**Theorem 1.1.** Fix \(\theta\in(0,1/2)\), \(\kappa>0\), and any
\(\eta>0\) satisfying \(0<\eta\le1/8\) and \(4\eta\le\theta\). Define
\(d_2^\sharp\) by (1.1) with this \(\eta\), and set
\[
 \delta:=\min\left\{\frac{\eta}{4},\frac{\kappa}{100}\right\}.
\]
Then for all sufficiently large \(X\), all
\(X^\theta\le H\le X/(\log X)^2\), all \(x\in[X,2X]\), and all integers
\(1\le g\le X^\delta\), (0.1) holds. The implied constant in the
\(O(\kappa)\) term is absolute.

The result is uniform in \(x\) and \(g\); no averaging or exceptional set is
involved. The price for shortening \(H\) is that the shift range
\(X^{\delta}\) shrinks with \(\theta\).

**Corollary 1.2 (unconditional lower bound for the true divisor correlation).**
For every \(\theta\in(0,1/2)\) and every \(0<\rho<1\), take
\(\eta=\theta/4\le1/8\) and set
\(c_{\theta,\rho}:=(1-\rho)\theta^2/16\). Then there is
\(\delta=\delta(\theta,\rho)>0\) such that,
for all sufficiently large
\(X\), all \(X^\theta\le H\le X/(\log X)^2\), all \(x\in[X,2X]\), and
all integers \(1\le g\le X^\delta\),
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 \ge c_{\theta,\rho}\,\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.
 \tag{1.2}
\]
Thus, for every fixed \(\theta\in(0,1/2)\), the expected-order lower bound
holds uniformly for all short windows and a polynomial range of shifts,
with a constant that can be made arbitrarily close to \(\theta^2/16\) by
taking \(\rho\to0\) (at the cost of shrinking \(\delta\)).

**Corollary 1.3 (maximal small-shift correlation: lower bound).** With the
same notation and a sufficiently large \(X\), outside no exceptional set
and uniformly for all \(x\in[X,2X]\), \(X^\theta\le H\le X/(\log X)^2\),
\[
 \max_{1\le g\le X^\delta}\sum_{x<n\le x+H}d_2(n)d_2(n+g)
 \ge c_{\theta,\rho}\frac{H(\log X)^2}{\zeta(2)}
   \max_{1\le g\le X^\delta}\sigma_{-1}(g)
 =c_{\theta,\rho}\frac{e^\gamma}{\zeta(2)}
   H(\log X)^2\log\log X\,(1+o(1)).
 \tag{1.3}
\]
This is a lower bound for the true-divisor correlation; no matching upper
bound is asserted.

## 2. A uniform model Euler sum

For \(t=\log x\), \(x\in[X,2X]\), and \(1\le g\le X^\delta\), put
\[
 S_g(t):=\sum_{\substack{m,m'\le R^2\\(m,m')\mid g}}
 P_m(t)P_{m'}(t)\frac{(m,m')}{mm'}.
 \tag{2.1}
\]

**Lemma 2.1.** Let \(0<\eta\le1/8\) and \(0<\delta<\eta/2\). Uniformly in
\(x\in[X,2X]\) and \(1\le g\le X^\delta\),
\[
 S_g(t)=
 \frac{\sigma_{-1}(g)}{\zeta(2)}t^2
 \left(1+O(\delta)+O_\eta\!\left(\frac{\sigma_0(g)}{R}\right)
       +O\!\left(\frac1t\right)\right),
 \qquad \sigma_j(g):=\sum_{d\mid g}d^j.
 \tag{2.2}
\]

### Proof

Write \(m=da\), \(m'=db\) with \((a,b)=1\). Then \(d=(m,m')\mid g\), and
\[
 S_g(t)=\sum_{d\mid g}\frac1d\sum_{e\ge1}\mu(e)B_d(e)^2,
 \qquad
 B_d(e):=\sum_{a\ge1}\frac{P_{dea}(t)}{a}.
 \tag{2.3}
\]
Put \(v:=t/r-2\asymp_\eta1\). If \(de\le R\), the harmonic-sum estimates give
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
 \tag{2.4}
\]
If \(R<de\le R^2\), there is no first harmonic block and
\[
 B_d(e)=\frac{v}{e}
 \left(\log\frac{R^2}{de}+\gamma+O(de/R^2)\right)
 =O_\eta\!\left(\frac{t}{e}\right).
 \tag{2.5}
\]
The sums terminate at \(de\le R^2\).

Fix \(d\), put \(A_d:=t-2\log d+2\gamma\), and split the \(e\)-sum at
\(e=R/d\). From (2.4)--(2.5),
\[
 \sum_{e\ge1}\mu(e)B_d(e)^2
 =\sum_{e\le R/d}\frac{\mu(e)}{e^2}
   \left(A_d-2\log e+O_\eta(de/R)\right)^2
   +O_\eta\!\left(\frac{t^2d}{R}\right).
 \tag{2.6}
\]
Extending the finite sum to all \(e\ge1\) costs \(O(t^2d/R)\). Using the
absolutely convergent sums
\[
 \sum_{e\ge1}\frac{\mu(e)}{e^2}=\frac1{\zeta(2)},\quad
 \sum_{e\ge1}\frac{\mu(e)\log e}{e^2}
   =-\frac{\zeta'(2)}{\zeta(2)^2},\quad
 \sum_{e\ge1}\frac{\mu(e)(\log e)^2}{e^2}<\infty,
\]
and \(|A_d|\ll t\), the main part is
\[
 \frac{A_d^2}{\zeta(2)}+O(t).
 \tag{2.7}
\]
The \(O_\eta(de/R)\) perturbation contributes at most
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
 \tag{2.8}
\]
Since \(d\le g\le X^\delta\), we have \(\log d\le\delta t\), so
\[
 A_d^2=t^2-4t(\log d-\gamma)+O(\delta^2t^2),
\]
and therefore
\[
 \sum_{d\mid g}\frac{A_d^2}{d}
 =t^2\sigma_{-1}(g)\{1+O(\delta)\}
  +O(t\sigma_{-1}(g)).
 \tag{2.9}
\]
As \(R=X^\eta\) and \(\delta<\eta/2\), \(t^2/R=o(t)\). Dividing (2.8)
by \(t^2\sigma_{-1}(g)/\zeta(2)\), using
\(\sigma_0(g)\ge\sigma_{-1}(g)\ge1\) and \(\sigma_0(g)\ge1\), yields
(2.2). \(\square\)

## 3. Freezing the logarithm and lattice count

For \(n\in I=(x,x+H]\), define
\[
 d_{2,x}^\sharp(n):=
 \sum_{\substack{m\mid n\\m\le R^2}}P_m(\log x).
 \tag{3.1}
\]
Only the range \(R<m\le R^2\) contributes to the difference, and
\(P_m(\log n)-P_m(\log x)=(\log n-\log x)/r\). Hence
\[
 |d_2^\sharp(n)-d_{2,x}^\sharp(n)|
 \le\frac{\log(n/x)}r\sum_{\substack{m\mid n\\R<m\le R^2}}1
 \ll_\eta\frac{H}{Xr}\tau(n).
 \tag{3.2}
\]
For the shifted factor, \(g\le X^\delta\le H\) (because \(\delta<\theta\)),
so \(\log((n+g)/x)\le2H/X\), and therefore
\[
 |d_2^\sharp(n+g)-d_{2,x}^\sharp(n+g)|
 \ll_\eta\frac{H}{Xr}\tau(n+g).
 \tag{3.3}
\]
Also \(0\le d_2^\sharp(n),d_{2,x}^\sharp(n)\ll_\eta\tau(n)\). Shiu's
second-moment bound gives, for \(y\in[X,3X]\) and \(H\ge X^\theta\),
\[
 \sum_{y<n\le y+H}\tau(n)^2\ll_\theta H(\log X)^3.
 \tag{3.4}
\]
By Cauchy--Schwarz and (3.4),
\[
 \begin{aligned}
 &\left|\sum_{n\in I}
   d_2^\sharp(n)d_2^\sharp(n+g)
   -d_{2,x}^\sharp(n)d_{2,x}^\sharp(n+g)\right|\\
 &\qquad\ll_\eta
   \frac{H}{Xr}\sum_{n\in I}\tau(n)\tau(n+g)
   \ll_\eta\frac{H^2(\log X)^3}{X\eta\log X}
   =o\bigl(H(\log X)^2\bigr),
 \end{aligned}
 \tag{3.5}
\]
uniformly in \(x,g\), because \(H\le X/(\log X)^2\).

Now expand the frozen product:
\[
 \begin{aligned}
 \sum_{n\in I}d_{2,x}^\sharp(n)d_{2,x}^\sharp(n+g)
 &=\sum_{m,m'\le R^2}
   P_m(\log x)P_{m'}(\log x)\,
   \#\{n\in I:m\mid n,\ m'\mid n+g\}\\
 &=H\,S_g(\log x)+O_\eta(R^4).
 \end{aligned}
 \tag{3.6}
\]
Here we used that \(n\equiv0\pmod m\), \(n\equiv g\pmod{m'}\) is solvable
iff \((m,m')\mid g\), and then has \(H(m,m')/(mm')+O(1)\) solutions in an
interval of length \(H\). Also \(R^4=X^{4\eta}\le X^\theta\le H\), so
\(R^4=O(H)=o(H(\log X)^2)\).

Combining (3.5)--(3.6), Lemma 2.1 and
\(\log x=\log X+O(1)\) gives
\[
 \sum_{n\in I}d_2^\sharp(n)d_2^\sharp(n+g)
 =\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
 \left(1+O(\delta)+O_\eta\!\left(\frac{\sigma_0(g)}R\right)
       +O\!\left(\frac1{\log X}\right)\right).
 \tag{3.7}
\]
Let \(C_\eta\) be the implied constant in the
\(O_\eta(\sigma_0(g)/R)\)-term of (2.2). Finally,
\(g\le X^\delta\le X^{\eta/4}\) and the elementary bound
\(\sigma_0(g)\le2\sqrt g\) give
\[
 C_\eta\frac{\sigma_0(g)}R
 \le 2C_\eta X^{\delta/2-\eta}\le2C_\eta X^{-7\eta/8}
 \le\kappa
\]
for all sufficiently large \(X\) (the threshold depends on
\(\theta,\kappa\)). The \(O(\delta)\) term is
\(\le C\kappa\) with an absolute \(C\) because \(\delta\le\kappa/100\);
the \(O(1/\log X)\) term is also \(\le\kappa\) for large \(X\). This proves
Theorem 1.1. \(\square\)

### 3.1 Proof of Corollary 1.2

For \(n\in[X,3X]\) and \(\eta\le1/8\), every coefficient in (1.1)
satisfies, once \(X\) is so large that \(\log X\ge1/\eta\),
\[
 0\le P_m(\log n)\le
 \max\left\{2,\frac{\log(3X)}{\eta\log X}-2\right\}
 \le\frac1\eta
 \tag{3.8}
\]
(the first entry is \(\le1/\eta\), and for the second one
\(2/\log X\le2\eta\)). Hence
\[
 0\le d_2^\sharp(n)\le\frac1\eta\sum_{m\mid n}1
 =\frac1\eta\,d_2(n).
 \tag{3.9}
\]
Consequently, for \(n\in I\), since \(n,n+g\in[X,3X]\) for all
sufficiently large \(X\) (using \(g\le H\le X/(\log X)^2\), so
\(n+g\le2X+2X/(\log X)^2\le3X\)),
\[
 d_2(n)d_2(n+g)\ge \eta^2\,
 d_2^\sharp(n)d_2^\sharp(n+g).
 \tag{3.10}
\]
Now take \(\eta=\theta/4\le1/8\), so \(4\eta=\theta\), and apply
Theorem 1.1
with this \(\eta\) and an error parameter \(\kappa_0>0\) so small that its
absolute implied constant (call it \(C_0\)) times \(\kappa_0\) is at most
\(\rho\). Then for
all sufficiently large \(X\),
\[
 \sum_{n\in I}d_2^\sharp(n)d_2^\sharp(n+g)
 \ge (1-\rho)\,\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.
\]
Combining this with (3.10) gives (1.2) with
\(c_{\theta,\rho}=(1-\rho)\eta^2=(1-\rho)\theta^2/16\). \(\square\)

**Proof of Corollary 1.3.** Corollary 1.2 applies with the same
\(\delta=\delta(\theta,\rho)\). Taking the maximum over
\(1\le g\le X^\delta\) yields
\[
 \max_{1\le g\le X^\delta}\sum_{n\in I}d_2(n)d_2(n+g)
 \ge c_{\theta,\rho}\frac{H(\log X)^2}{\zeta(2)}
    \max_{1\le g\le X^\delta}\sigma_{-1}(g).
\]
By Gronwall's theorem,
\(\max_{g\le G}\sigma_{-1}(g)=(e^\gamma+o(1))\log\log G\).
Here \(G=X^\delta\), so \(\log\log G=\log\log X+O(1)\), and the
right-hand side is \(c_{\theta,\rho} e^\gamma/\zeta(2)\,
H(\log X)^2\log\log X(1+o(1))\). This proves (1.3). \(\square\)

## 4. Scope and relation to the retracted divisor theorem

The theorem uses only that \(d_2^\sharp\) is explicitly defined by (1.1);
no discorrelation estimate is used. Thus the
proof is independent of the refuted universal dual-Gowers bound of P215 and
of the counterexample P222. It proves a genuine theorem about
\(d_2^\sharp\); Corollary 1.2 then gives a genuine one-sided (lower-bound)
statement about \(d_2\) by positivity, without controlling the upper side.

To pass from (0.1) to a theorem for \(d_2(n)d_2(n+g)\), one still has to
estimate
\[
 \sum_{n\in I}(d_2(n)-d_2^\sharp(n))d_2(n+g)
 \quad\text{and}\quad
 \sum_{n\in I}d_2^\sharp(n)(d_2-d_2^\sharp)(n+g).
\]
The withdrawn proof used P215 for these terms; no valid replacement is
known. In particular this note does **not** restore P216 or P219.

The uniformity over all \(1\le g\le X^\delta\) and all \(x\in[X,2X]\) is the
new part relative to the fixed-shift model calculation in the project's
P212. The range \(H\ge X^\theta\) for every fixed \(\theta>0\) is possible
here because the proof only needs a deterministic lattice count for the
model, not a Gowers estimate for the original divisor function.

## References

- [MRTT-I] K. Matomäki, X. Shao, T. Tao, J. Teräväinen, *Higher uniformity of arithmetic functions in short intervals I. All intervals*, Forum Math. Pi **11** (2023), e29; arXiv:2204.03754 — definition (1.2)–(1.3) of \(d_k^\sharp\), \(k=2\).
- [Shiu] P. Shiu, *A Brun–Titchmarsh theorem for multiplicative functions*, J. reine angew. Math. **313** (1980), 161–170 — second-moment bound (3.4).
- [P212] Twinsieve project, `tmp/ref14/lmm_proof.md` — the fixed-\(g\) model Euler sum; re-proved uniformly above.
- [ROUND70] Twinsieve project, `docs/ROUND70-retraction-dual-gowers.md` — retraction of the unrelated dual-Gowers route to \(d_2\).
