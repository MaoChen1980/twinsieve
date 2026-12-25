# Independent adversarial audit: model-divisor-correlation-short-intervals.md

**Verdict: ACCEPT WITH CORRECTIONS.** The theorem is correct and unconditional; the corrections below are bookkeeping/notation needed for a fully rigorous constant statement, not changes to the proof mechanism.

## 1. Definition and MRTT-I compatibility

For $k=2$, the two values of $j$ in MRTT-I (1.3) give exactly
$P_m(t)=2$ for $m\le R$ and $P_m(t)=t/r-2$ for $R<m\le R^2$
(use $R_k^{k-j}$ with $k=2$, so $R^2$ occurs in the numerator when $j=0$).
For $0<\theta<1/2$, $\eta=\theta/16<1/20$, so the allowed range
$0<\eta\le1/20$ is respected. Also $t/r-2\asymp_\eta1$ and is positive.
No discorrelation theorem is needed for this definition or this model-only proof.

## 2. Lemma 2.1

The decomposition (2.3), the two ranges (2.4)--(2.5), the splitting at
$R/d$, and (2.6) are correct. Here $\delta<\eta/2$ gives
$d\le g\le X^\delta<R$ eventually, so $R/d\ge1$; also
$A_d\asymp t$ since $\log d\le\delta t$.

The tail and the $O_\eta(de/R)$ perturbation each contribute
$O_\eta(t^2d/R)$ before the outer $1/d$; after summing over $d\mid g$
this is $O_\eta(t^2\sigma_0(g)/R)$ (a factor $1/d$ must not be omitted:
this is exactly the displayed (2.8)). The $\mu(e)$ sums converge
absolutely, and the $e$-tail is bounded by
$O(t^2d/R)$. The expansion of $A_d^2$ and
$\sum_{d\mid g}1/d=\sigma_{-1}(g)$ give
$O(\delta)t^2\sigma_{-1}(g)+O(t\sigma_{-1}(g))$; since
$\delta\le\eta/4$, this is absorbed as stated. Finally $t^2/R=o(t)$,
so division by $t^2\sigma_{-1}(g)/\zeta(2)$ yields exactly
$1+O(\delta)+O_\eta(\sigma_0(g)/R)+O(1/t)$ uniformly in $x,g$.

## 3. Freezing and Shiu

The differences (3.2)--(3.3) are correct. For the shifted argument one
needs $g\le H$ to replace $\log((n+g)/x)$ by $O(H/X)$; here
$\eta\le\theta/16$ and $\delta\le\eta/4$ give
$\delta\le\theta/64<\theta$, hence $g\le X^\delta\le H$.
The additive $g$ term is absorbed since $H/X\to0$.

The upper bound $H\le X^{1-\theta}$ is needed in (3.5): it gives
$H/X\le X^{-\theta}$, so the freezing error is
$o(H(\log X)^2)$ uniformly. It also ensures $H\le y$ for starting points
$y\ge X$.

Shiu's bound applies for every fixed $\varepsilon>0$ with
$H\ge Y^\varepsilon$, not only for $H\ge Y^{1/3}$; there is no $1/2$
barrier. For $y\in[X,3X]$ one can take $\varepsilon=\theta/2$
(eventually $H\ge X^\theta\gg y^{\theta/2}$). For the shifted interval,
start at $y\asymp x+g\in[X,3X]$; its endpoint is $O(X)$ and the interval
still has length $H$. Applying Shiu to $f=\tau^2$
($f(p^\ell)=(\ell+1)^2\le4^\ell$) gives
$\sum_{y<n\le y+H}\tau(n)^2\ll_\theta H(\log X)^3$ uniformly in
$y\in[X,3X]$.

Cauchy--Schwarz then gives
$|\Delta|\ll_\eta\frac{H}{Xr}H(\log X)^3$, which is
$o(H(\log X)^2)$ by $r=\eta\log X$ and $H\le X^{1-\theta}$.

## 4. CRT and lattice count

The congruence pair is solvable iff $(m,m')\mid g$, with modulus
$mm'/(m,m')$, hence $H(m,m')/(mm')+O(1)$ solutions. Summing the $O(1)$
errors over $m,m'\le R^2$ gives $O(R^4)$ pairs. Since
$R^4=X^{4\eta}\le X^{\theta/4}=o(X^\theta)\le o(H)$, this is
absorbed. **Correction:** the coefficients $P_mP_{m'}$ are
$O_\eta(1)$, so the error should be written $O_\eta(R^4)$ (and the
final $R^4=o(H)$ comparison has the same harmless $\eta$-constant).

## 5. Final absorption and absolute constants

The algebra $\sigma_0(g)\le2\sqrt g$ and
$\delta\le\eta/4$ gives
$\sigma_0(g)/R\le2X^{-7\eta/8}\to0$.
It is not enough merely to write this is $\le\kappa$ and then retain
$O_\eta(\sigma_0/R)$ with an $\eta$-dependent implicit constant.
**Mandatory correction:** write instead, for the fixed $\eta$ and its
constant $C_\eta$ in (2.2),
$C_\eta\sigma_0(g)/R\le C_\eta\,2X^{-7\eta/8}\le\kappa$
for all sufficiently large $X$ (allowing the threshold to depend on
$\theta,\kappa$). Then the $O(\delta)$ term is absorbed using
$\delta\le\kappa/100$, and $O(1/\log X)\le\kappa$ eventually. Both
thresholds may depend on $\theta,\kappa$, so the implied constant in
$O(\kappa)$ is absolute. (An equivalent formulation for the last
constant is to take $X$ sufficiently large depending on
$\theta,\kappa$ to absorb $C_\eta$.)

## 6. Dependence and scope

The only external theorem used is Shiu's unconditional multiplicative
short-interval bound, plus elementary harmonic/Euler-sum estimates and
CRT. There is no use of P215, P216, P222, a Gowers norm estimate, or a
discorrelation theorem. The approximant identity is nonnegative and
the argument proves the displayed asymptotic about $d_2^\sharp$, not
about $d_2$. Thus the result is genuinely unconditional and positive.

**Required text corrections:** replace the two $O(R^4)$ in (3.6) by
$O_\eta(R^4)$; qualify the final absorption as above so that the
$O_\eta$ constant is explicitly absorbed into the choice of $X$ before
claiming an absolute $O(\kappa)$ constant. No mathematical gap remains
after these wording changes.
