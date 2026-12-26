# round98 — Prover report: Problem 2.5 is SOLVED (answer YES) — explicit
# superpolynomially-decaying solution via the P244 kernel's moment-shift

> ## VERDICT (self-assessed, pre-referee): HEADLINE PROVED
>
> **Theorem 98.3 (local numbering; orchestrator assigns P-numbers): the
> hierarchy's Problem 2.5 (`docs/papers/detector-resolution-hierarchy.md`
> (2.3), = round42 §2.3(b)) has the answer YES.** An explicit solution is
>
> $$a_k \;=\; -\,e\,\frac{q_k}{k} \;=\; -\,\frac{r_k}{k}\ \in\ \mathbb{Q}\qquad(k\ge1),$$
>
> where $q_k=[w^k]\,Q(w)$, $Q(w):=\exp\bigl(-(1-w)^{-1/2}\bigr)$ (the P244
> kernel function, $q_0=e^{-1}$), $e$ is Euler's number, and
> $r_k:=[w^k]\,R(w)$, $R(w):=\exp\bigl(1-(1-w)^{-1/2}\bigr)=e\,Q(w)$ — so the
> $r_k$ (and hence the $a_k$) are **exact rationals**:
> $a_1=\tfrac12,\ a_2=\tfrac18,\ a_3=\tfrac{7}{144},\ a_4=\tfrac{35}{1536},\dots$
> Then $\sum_k|a_k|k^R<\infty$ for every $R>0$, every series
> $\sum_ka_kk^n$ converges absolutely, and $\sum_ka_kk^n=\delta_{n,1}$
> for all $n\ge1$.
>
> The entire proof rests on **P244** (audited, ledgered, round-96 verified
> anchor) plus two lines of exact algebra (Lemma 98.1). Round-96's surviving
> landscape is fully consistent: Step-1/P245 ✓, P244 ✓ (now used
> constructively), Prop 2.4 (exponential decay impossible) ✓ — the solution is
> subexponential, as Prop 2.4 forces. The round-96 Abel-summability residue is
> likewise CLOSED (answer YES, Prop 98.6), and the round-96 "new open
> question" (can the kernel build a genuine solution?) is answered YES: the
> kernel-shift construction below *is* the solution.
>
> All four orchestrator leads verified (A, B, C, D — with one correction:
> Lead C(iii)'s premise "Q ∉ Wiener" is FALSE; $q\in\ell^1$, so $Q$ IS a
> Wiener-algebra function). See §4.

---

## §0 Setting, notation, anchors

Problem (hierarchy (2.3), verbatim): does there exist $(a_k)_{k\ge1}$ with

$$\sum_k|a_k|\,k^R<\infty\ \ \text{for every }R>0
 \qquad\text{and}\qquad
 \sum_k a_k\,k^{\,n}=\delta_{n,1}\ \ (n\ge1)\,?$$

Equivalent forms used below (both from the hierarchy paper): an entire
Dirichlet series $D(s)=\sum_ka_kk^{-s}$ vanishing at $s=-2,-3,\dots$ with
$D(-1)=1$; and the detector form $f(n)=\sum_{k\ge1}a_kd_k(n)=g(\Omega(n))$ on
squarefree integers, $g(r)=\sum_ka_kk^r$.

Notation: $s:=\{(c_k):\ \sum_k|c_k|k^R<\infty\ \forall R\ge0\}$ (rapid
decay); $(k)_m:=k(k-1)\cdots(k-m+1)$ falling factorial, $(k)_0:=1$;
$S(n,m)$, $s(n,m)$ Stirling numbers of the second and first kind;
$H_j:=\sum_{m\le j}1/m$ harmonic numbers, $H_0:=0$;
$T$ the moment map, $(T(a))_n:=\sum_ka_kk^n$.

Anchors taken from disk (per round rules, already verified):
- **P244** (round-96 ledger, PROVED; `tmp/round96/proof.md` Corollary-A.3
  refutation block + `docs/ROUND96-moment-kernel-counterexample.md`): the
  Taylor coefficients $q_k$ ($k\ge0$) of $Q(w)=\exp(-(1-w)^{-1/2})$ satisfy
  $q\in s$ and $\sum_{k\ge0}q_kk^n=0$ for **every** $n\ge0$ (the audited
  chain includes $n=0$: $\sum_{k\ge0}q_k=Q(1)=0$, with $q_0=Q(0)=e^{-1}$).
- **P245** (round-96): Step-1 reduction and the truncation escape laws.
- Bedrock (as in round96 §0): Cauchy theory/identity theorem, M-test,
  dominated convergence, $\ln(1+t)\le t$, divergence of the harmonic series,
  term-by-term differentiation of power series, elementary Stirling
  identities (proved in Lemma 98.5 below, same status as round96's
  self-contained Vandermonde).

**New fetched anchors this round** (`tmp/round98/sources/`): Abel's theorem
(summability form; used only for the round-96 erratum, Prop 98.6) — fetched
verbatim with URL; the Wiener algebra is used **as terminology only**: every
property of it invoked below is proved inline from the M-test (see the note
in `sources/wiener-algebra.md`; fetch status recorded there honestly).

---

## §1 The two reduction lemmas

**Lemma 98.0 (the decay hypothesis is redundant; sharpens P245/Step-1).**
*If $(a_k)$ is any sequence such that $\sum_ka_kk^n$ converges (classically)
for every $n\ge1$, then $(a_k)\in s$; in particular $\sum_k|a_k|k^R<\infty$
for every $R>0$.*

*Proof.* Convergence of $\sum_ka_kk^n$ forces $a_kk^n\to0$, i.e.
$|a_k|=o(k^{-n})$, for each $n\ge1$. Fix $R\ge0$ and pick an integer
$n_0>R+1$. Then eventually $|a_k|k^R=|a_k|k^{n_0}\,k^{R-n_0}\le k^{R-n_0}$
with $R-n_0<-1$, so $\sum_k|a_k|k^R$ converges by comparison. $\square$

Consequently Problem 2.5 **coincides** with: *find $a\in s$ with
$\sum_ka_kk^n=\delta_{n,1}$ ($n\ge1$)* — the two conditions of (2.3) are not
independent, and for $a\in s$ every moment series converges **absolutely**
(and the map $T$ is defined on all of $s$).

**Lemma 98.1 (moment shift — the whole mechanism).** *Let
$c=(c_k)_{k\ge1}\in s$ and define $a_k:=c_k/k$. Then $a\in s$, all moments of
$a$ converge absolutely, and for every $n\ge1$*

$$\sum_{k\ge1}a_kk^n\;=\;\sum_{k\ge1}c_k\,k^{\,n-1}
 \qquad\bigl(\text{the } n=1 \text{ value being } \textstyle\sum_k c_k\bigr).$$

*In particular, if $c$ is in the kernel of the $n\ge1$ moment system,
$\sum_kc_kk^m=0\ \forall m\ge1$, then $T(a)=(\sum_kc_k)\cdot\delta_{n,1}$:
the shifted sequence is a solution of Problem 2.5 after rescaling by
$1/\sum_kc_k$, provided $\sum_kc_k\ne0$.*

*Proof.* For $R\ge1$: $\sum_k|a_k|k^R=\sum_k|c_k|k^{R-1}\le\sum_k|c_k|k^R<\infty$;
for $0\le R<1$: $k^{R-1}\le1$ ($k\ge1$) so $\sum_k|a_k|k^R\le\sum_k|c_k|<\infty$.
Hence $a\in s$ and all series below converge absolutely, so termwise
manipulation is legitimate: $\sum_ka_kk^n=\sum_kc_kk^{n}/k=\sum_kc_kk^{n-1}$.
The final clause is the case $n-1\ge1$ giving $0$ and $n=1$ giving
$\sum_kc_kk^0=\sum_kc_k$. Rescaling a sequence multiplies every moment by the
same scalar. $\square$

The finitary model of Lemma 98.1 (exact, machine-checked, Section 2 of the
output): $c^{(N)}_k:=(-1)^{k+1}\binom Nk$ has $\sum_kc^{(N)}_k=1$ and
vanishing moments $m=1,\dots,N-1$ (finite differences), so
$a^{(N)}_k:=c^{(N)}_k/k=(-1)^{k+1}\binom Nk/k$ — round-96's truncation family
— satisfies $T(a^{(N)})=\delta_{n,1}$ for $1\le n\le N$ and fails at
$n=N+1$ with value $(-1)^{N+1}N!$, because $c^{(N)}$'s $N$-th moment is
$(-1)^{N+1}N!\ne0$. **The failure of the truncations (P245) is exactly the
failure of the finitary kernels' top moment; an infinite kernel element with
ALL moments zero turns the same construction into an exact solution.** This
is what P244 supplies.

---

## §2 Main theorem

**Lemma 98.2 (= P244, restated and re-proved self-containedly).** *Let
$Q(w):=\exp\bigl(-(1-w)^{-1/2}\bigr)=\sum_{k\ge0}q_kw^k$ (Taylor at $0$).
Then:*

1. *$Q$ is holomorphic on $\mathbb D$, continuous on $\overline{\mathbb D}$
   (value $Q(1):=0$), and $|Q|\le1$;*
2. *$q=(q_k)_{k\ge0}\in s$; in particular $\sum_k|q_k|<\infty$ and each
   $\sum_k|q_k|k^n<\infty$;*
3. *$\sum_{k\ge0}q_kk^n=0$ for every $n\ge0$ (absolute convergence; note
   $q_0=Q(0)=e^{-1}\ne0$).*

*Proof.* (This is the audited round-96 chain, written out in full so this
file stands alone.)

*Ad 1.* For $|w|<1$ we have $1-w$ in the right half-plane
$\mathbb H_r=\{\operatorname{Re}z>0\}$; the principal logarithm is holomorphic
there, so $z\mapsto z^{-1/2}:=\exp(-\tfrac12\Log z)$ is holomorphic on
$\mathbb H_r$, and $Q$ is holomorphic on $\mathbb D$ as a composition. For
$z\in\mathbb H_r$: $\arg z\in(-\pi/2,\pi/2)$, hence
$\arg z^{-1/2}\in(-\pi/4,\pi/4)$ and $\operatorname{Re}z^{-1/2}\ge
2^{-1/2}|z|^{-1/2}>0$; so $|Q(w)|=\exp(-\operatorname{Re}(1-w)^{-1/2})\le1$,
and as $w\to1$ within the disk, $\operatorname{Re}(1-w)^{-1/2}\ge
2^{-1/2}|1-w|^{-1/2}\to\infty$, so $Q(w)\to0$. Setting $Q(1):=0$ makes $Q$
continuous on the closed disk.

*Ad 2.* Write $f(\theta):=Q(e^{i\theta})$ for $\theta\in(0,2\pi)$ and
$f(0)=f(2\pi):=0$.

*Step 2a (derivative structure).* Let $X(\theta):=(1-e^{i\theta})^{-1/2}$.
Then $\partial_\theta X=\tfrac i2e^{i\theta}(1-e^{i\theta})^{-3/2}$, and by
induction on $N$: there are $j\in(1/2)\mathbb Z_{\ge0}$, $j\le3N$, and
constants $|c_{N,j}|\le C^N$ with

$$f^{(N)}(\theta)=\sum_{j}c_{N,j}\,(1-e^{i\theta})^{-j/2}e^{-X(\theta)} .$$

Base $N=0$ trivial. Step: each $\theta$-derivative sends
$(1-e^{i\theta})^{-j/2}e^{-X}$ to
$\tfrac{ji}2e^{i\theta}(1-e^{i\theta})^{-j/2-1}e^{-X}
-\tfrac i2e^{i\theta}(1-e^{i\theta})^{-j/2-3/2}e^{-X}$ (chain rule with
$\partial_\theta X$ above; $\partial_\theta(1-e^{i\theta})=-ie^{i\theta}$),
preserving the form with $j\to j+2,j+3$ and bounded coefficients.

*Step 2b (decay of $f^{(N)}$).* For $0<|\theta|\le\pi$:
$|1-e^{i\theta}|=2\sin(|\theta|/2)$ satisfies
$\tfrac2\pi|\theta|\le2\sin(|\theta|/2)\le|\theta|$, so
$\operatorname{Re}X(\theta)\ge2^{-1/2}(2\sin(|\theta|/2))^{-1/2}\ge
2^{-1/2}|\theta|^{-1/2}$ and
$|(1-e^{i\theta})^{-j/2}|\le C_N|\theta|^{-3N/2}$. With
$u:=|\theta|^{-1/2}\ge1$: $|f^{(N)}(\theta)|\le
C'_N u^{3N}e^{-u/\sqrt2}\le C''_Ne^{-u/4}$. The same bound holds near
$\theta=2\pi$ by periodicity, and $f^{(N)}$ is bounded (hence integrable)
away from $\theta\equiv0$. So $f\in C^\infty(\mathbb T)$ (all jets at $0$
vanish) and $\|f^{(N)}\|_{L^1}<\infty$ for every $N$.

*Step 2c (coefficient bound).* For $0<\rho<1$, Cauchy's formula gives
$q_k=\tfrac1{2\pi}\int_0^{2\pi}Q(\rho e^{i\theta})\rho^{-k}e^{-ik\theta}
\,d\theta$; letting $\rho\to1$ under dominated convergence ($|Q|\le1$,
pointwise convergence to $f$) yields $q_k=\tfrac1{2\pi}\int_0^{2\pi}
f(\theta)e^{-ik\theta}d\theta$. Integrating by parts $N$ times (all boundary
terms vanish: $f^{(j)}$ is continuous, $2\pi$-periodic, and
$f^{(j)}(0)=f^{(j)}(2\pi)=0$ by Step 2b):

$$q_k=\frac{1}{2\pi(ik)^N}\int_0^{2\pi}f^{(N)}(\theta)\,e^{-ik\theta}d\theta,
\qquad |q_k|\le\frac{\|f^{(N)}\|_{L^1}}{2\pi k^N}=\frac{C_N}{k^N}$$

for $k\ge1$. Hence $\sum_k|q_k|k^R<\infty$ for every $R\ge0$ (take $N>R$):
$q\in s$. (And $q_0=Q(0)=e^{-1}$.)

*Ad 3 (log-derivative recursion).* Set $x:=x(w):=(1-w)^{-1/2}$ (so
$w=1-x^{-2}$) and note $dx/dw=\tfrac12x^3$, hence

$$w\,\frac{d}{dw}=\Bigl(w\frac{dx}{dw}\Bigr)\frac{d}{dx}
 =\frac{(1-x^{-2})x^3}{2}\frac{d}{dx}=P_1(x)\frac{d}{dx},
 \qquad P_1(x):=\frac{x^3-x}{2}\in\mathbb Q[x],$$

and $\partial_x\bigl[A(x)e^{-x}\bigr]=(A'(x)-A(x))e^{-x}$. Since
$Q(w)=e^{-x}$, induction gives **rational polynomials** $P_n\in\mathbb Q[x]$
($P_0=1$) with

$$(w\partial_w)^nQ(w)=P_n(x)\,Q(w),\qquad
 P_{n+1}=P_1\,(P_n'-P_n),\qquad \deg P_n=3n$$

(the degree claim: $\deg(P_n'-P_n)=\deg P_n$ because the leading term of
$P_n$ survives in $-P_n$; multiply by $\deg P_1=3$). $P_1,\dots,P_6$ are
printed exactly in the verification output, Section 1. Now fix $n\ge0$:

- for $0\le r<1$, term-by-term differentiation of the power series gives
  $(w\partial_w)^nQ(r)=\sum_{k\ge0}q_kk^nr^k$;
- by 2, $\sum_kq_kk^nw^k$ converges uniformly on $|w|\le1$ (M-test), so its
  sum is continuous on the closed disk and
  $\lim_{r\to1^-}\sum_kq_kk^nr^k=\sum_{k\ge0}q_kk^n$;
- while the right side is $P_n\bigl((1-r)^{-1/2}\bigr)e^{-(1-r)^{-1/2}}\to0$
  as $r\to1^-$: with $x=(1-r)^{-1/2}\to\infty$ this is
  $|P_n(x)|e^{-x}\le C_nx^{3n}e^{-x}\to0$ (elementary limit).

Hence $\sum_{k\ge0}q_kk^n=0$ for every $n\ge0$ (for $n=0$: $P_0=1$ and the
left side is $Q(r)\to Q(1)=0$, so $\sum_{k\ge0}q_k=0$). $\square$

**Theorem 98.3 (MAIN — Problem 2.5 solved, answer YES).** *Define*

$$R(w):=\exp\bigl(1-(1-w)^{-1/2}\bigr)=e\,Q(w)=\sum_{k\ge0}r_kw^k,\qquad
 a_k:=-\frac{r_k}{k}\quad(k\ge1).$$

*Then:*

1. *$r_k\in\mathbb Q$ for every $k$ (exactly computable rationals), so
   $a\in\mathbb Q^{\mathbb N}\subset\mathbb R^{\mathbb N}$;
   $a_1=\tfrac12,\ a_2=\tfrac18,\ a_3=\tfrac{7}{144},\ a_4=\tfrac{35}{1536}$;*
2. *$a\in s$: $\sum_k|a_k|k^R<\infty$ for every $R\ge0$;*
3. *for every $n\ge1$ the series $\sum_ka_kk^n$ converges absolutely and*

$$\sum_{k\ge1}a_kk^n=\delta_{n,1}\qquad(n\ge1).$$

*So the hierarchy's Problem 2.5 (2.3) has answer **YES**, in the strongest
form: an explicit, exactly-rational, superpolynomially-decaying solution.*

*Proof.* (2) $r=eq$, so $r\in s$ by Lemma 98.2(2); then
$\sum_k|a_k|k^R=\sum_k|r_k|k^{R-1}<\infty$ exactly as in Lemma 98.1.
(3) All series are absolutely convergent ($a\in s$), so termwise algebra is
legitimate: for $n\ge1$,
$\sum_ka_kk^n=-\sum_kr_kk^{n-1}=-e\sum_{k\ge1}q_kk^{n-1}$. If $n\ge2$ then
$n-1\ge1$ and Lemma 98.2(3) gives
$\sum_{k\ge1}q_kk^{n-1}=\sum_{k\ge0}q_kk^{n-1}-q_0\cdot0^{n-1}=0-0=0$.
If $n=1$: $\sum_ka_kk=-e\sum_{k\ge1}q_k=-e\bigl[\sum_{k\ge0}q_k-q_0\bigr]
=-e\,[0-e^{-1}]=1$. (1) Directly, $(1-w)^{-1/2}-1=w\Psi(w)$ with
$\Psi(w)=\sum_{j\ge0}\psi_jw^j$, $\psi_j=\binom{2j+2}{j+1}/4^{j+1}\in\mathbb Q$
(binomial series); so $R(w)=\exp(-w\Psi(w))$ is the exponential of a
$\mathbb Q$-coefficient power series, and formal power-series arithmetic
over $\mathbb Q$ (truncated products and $\sum S^j/j!$) produces
$\mathbb Q$-coefficients: $r_k\in\mathbb Q$. The displayed initial values are
the machine output (Section 3). $\square$

**Remark 98.3a (the mechanism in one line).** $Q$ has ALL moments zero
(including the $0$-th: $\sum_{k\ge0}q_k=0$), but dropping its constant term
gives $c=(q_k)_{k\ge1}\in s$ with all $n\ge1$ moments zero and
$\sum_kc_k=-q_0=-e^{-1}\ne0$ (this is P244's kernel element as recorded).
By Lemma 98.1, $a:=c/\sum c=-e\,(q_k/k)$ has moment profile
$(-e^{-1})\cdot(-e)\cdot\delta_{n,1}=\delta_{n,1}$. **Dividing coefficients
by $k$ shifts the moment sequence down by one; a kernel element with nonzero
sum therefore becomes a solution, and the rescaling by $-e$ normalizes the
first moment to 1.**

**Remark 98.3b (exact rationality and first values).** $r_1,\dots,r_8$ =
$-\tfrac12,\ -\tfrac14,\ -\tfrac{7}{48},\ -\tfrac{35}{384},
-\tfrac{113}{1920},\ -\tfrac{1769}{46080},\ -\tfrac{16003}{645120},
-\tfrac{79999}{5160960}$; $a_1,\dots,a_8$ =
$\tfrac12,\ \tfrac18,\ \tfrac{7}{144},\ \tfrac{35}{1536},
\tfrac{113}{9600},\ \tfrac{1769}{276480},\ \tfrac{16003}{4515840},
\tfrac{79999}{41287680}$ — all exact (verification output Section 3). The
first-moment partial sum at cutoff $39$ is within $1.2\cdot10^{-2}$ of its
limit ($|S_{39}(1)-1|=1.14\cdot10^{-2}$, exact Fraction, Section 4); the
higher-moment partial sums at this cutoff are still far from their (proved)
limits — $S_{39}(2)\approx0.364$, $S_{39}(3)\approx72.5$,
$S_{39}(4)\approx2315$ — since the tail decays only on the
$e^{-\Theta(\sqrt k)}$-scale (asymptotics open, §5 OPEN 3). The convergence
itself is not a numerical claim — it is Lemma 98.2(3).
*(Corrected post-audit, referee C-1: an earlier version claimed the cutoff-39
partial sums were all "within $\approx1.1\cdot10^{-2}$ of the limits
$(1,0,0,0)$", which is false for $n\ge2$.)*

**Remark 98.3c (the free constant).** $\lambda:=\sum_ka_k=-\sum_{k\ge1}r_k/k
=\int_0^1\frac{1-R(t)}{t}\,dt$ (uniform convergence on $[0,1]$, $r\in s$).
Since $R(t)=\exp(1-(1-t)^{-1/2})<1$ on $(0,1)$, $\lambda>0$. No closed form
is known; the integral/series is the exact specification.

**Remark 98.3d (consistency with Prop 2.4).** The hierarchy's Proposition
2.4 (exponential decay impossible) is untouched: since $a$ is a solution,
it is *logically forced* to be non-exponentially-decaying, and indeed the
mechanism ($e^{-x}$-flatness of $Q$ at $w=1$, i.e. $|q_k|$ decaying only
subexponentially by the $C_Nk^{-N}$ bounds) is subexponential. Likewise
P245 (no weighted-$\ell^1$ space contains the truncation family $a^{(N)}$)
is untouched — those truncations were simply the wrong approximants; the
true solution is not a limit of them.

**Corollary 98.3e (Dirichlet form).** $D(s):=\sum_ka_kk^{-s}$ converges
absolutely on all of $\mathbb C$ ($|a_kk^{-s}|\le|a_k|k^{|\operatorname{Re}s|}$),
and $D(-1)=1$, $D(-n)=0$ for all $n\ge2$: the hierarchy's "equivalently"
form is answered YES with explicit coefficients. (No growth/unique-
continuation input is needed anywhere — the coefficients are verified
directly; cf. the round-96 audit's dictum that any valid closure must use
coefficient structure.)

**Corollary 98.3f (a continuum of solutions; first coefficient = parameter).**
The same proof works verbatim for every $\alpha\in(0,1)$: with
$Q_\alpha(w):=\exp(-(1-w)^{-\alpha})$ (same branch; now
$\operatorname{Re}(1-e^{i\theta})^{-\alpha}\ge\cos(\alpha\pi/2)\,
|1-e^{i\theta}|^{-\alpha}>0$ gives the decay; $(w\partial_w)^nQ_\alpha
=P_n^{(\alpha)}(x)Q_\alpha$ where $P_n^{(\alpha)}$ is a finite sum of powers
of $x$, still killed by $e^{-x}$), $a^{(\alpha)}_k:=-e\,q^{(\alpha)}_k/k$ is
a solution, and $a^{(\alpha)}_1=\alpha$ exactly (since
$q^{(\alpha)}_1=Q_\alpha'(0)=-\alpha e^{-1}$). Hence the solution set
contains a continuum, with $a_1$ ranging over $(0,1)$; for $\alpha\ge1$ the
construction fails, consistently with the flatness mechanism being the
engine: for $\alpha=1$, $\operatorname{Re}(1-e^{i\theta})^{-1}=\tfrac12$
identically (direct computation), so $|Q_1(e^{i\theta})|=e^{-1/2}$ has NO
decay, and moreover $Q_1(e^{i\theta})=e^{-1/2}e^{i\cot(\theta/2)/2}$ has no
limit at $\theta\to0$, i.e. the boundary function is discontinuous —
impossible for a uniform $\ell^1$ sum — so $q^{(1)}\notin\ell^1$; for
$\alpha>1$ the argument
$-\alpha\arg(1-e^{i\theta})$ ranges outside $(-\pi/2,\pi/2)$, so
$\operatorname{Re}(1-e^{i\theta})^{-\alpha}$ is $\le0$ on arcs of $\theta$
and $|Q_\alpha|\ge1$ there. (Machine output confirms $a_1=\tfrac12$ for
$\alpha=\tfrac12$.)

**Corollary 98.3g (detector consequence).** On squarefree $n$,
$d_k(n)=k^{\Omega(n)}$ (ordered factorizations). Hence
$f(n):=\sum_{k\ge1}a_kd_k(n)$ is absolutely convergent for every squarefree
$n$ ($\sum_k|a_k|k^{\Omega(n)}<\infty$) and

$$f(n)=\sum_ka_kk^{\Omega(n)}=g(\Omega(n))=\delta_{\Omega(n),1}
 =\mathbf 1_{\{n\text{ prime}\}}\qquad(\text{squarefree }n\ge2).$$

So a moment-series prime detector on the squarefree integers exists with
exactly-rational, superpolynomially (subexponentially) decaying signed
coefficients. (Whether any computationally useful detector follows is a
separate question — evaluating $f(n)$ needs all $k$, and the $a_k$ decay
superpolynomially — proved: $|a_k|\le C_Nk^{-N}$ for every $N$ — while the
precise asymptotics (presumably a $\sqrt k$-scale) are open, §5 OPEN 3;
nothing in the hierarchy's polynomial-time program is affected.)

**Corollary 98.4 (the solution set; λ-freedom).** *Let
$\mathrm{Sol}:=\{a\in s:\ T(a)=\delta_{n,1}\ \forall n\ge1\}\ne\emptyset$
and $\ker:=\{c\in s:\ \sum_kc_kk^n=0\ \forall n\ge1\}$ (P244:
$c=(q_k)_{k\ge1}\in\ker$, $\sum_kc_k=-e^{-1}\ne0$). Then
$\mathrm{Sol}=a^0+\ker$ for any $a^0\in\mathrm{Sol}$, and **for every
$\lambda\in\mathbb C$ there is $a\in\mathrm{Sol}$ with $\sum_ka_k=\lambda$**;
equivalently the "sum" functional attains every value on $\ker$.*

*Proof.* Linearity gives the affine structure. Given $\lambda'$ and $a^0$,
set $\tau:=(\lambda'-\sum_ka^0_k)/(-e^{-1})$ and $a:=a^0+\tau c$: then
$T(a)=T(a^0)+\tau T(c)=\delta$ and $\sum_ka_k=\lambda'$. $\square$

*Structural note.* The FULL moment kernel
$\ker_0:=\{c\in s:\ \sum_kc_kk^n=0\ \forall n\ge0\}$ strictly contains the
shift orbit of $q$: for $j\ge0$, the shifted sequence
$q^{(j)}_k:=q_{k-j}$ ($k>j$, else $0$) lies in $\ker_0$, since
$\sum_kq^{(j)}_kk^n=\sum_{m\ge0}q_m(m+j)^n
=\sum_i\binom ni j^{\,n-i}\underbrace{\sum_mq_mm^i}_{=0}=0$ for every
$n\ge0$ (binomial theorem + Lemma 98.2(3) at every $i\ge0$). Meanwhile
$c=(q_k)_{k\ge1}\in\ker\setminus\ker_0$ (its sum is $-e^{-1}$): so
$\ker_0\subsetneq\ker$, and the round-96 free parameter
$\lambda$ (Prop 3d.1) is precisely "which kernel element's sum the /k-shift
uses".

*Second structural note (forced fill — a bijection).* The "drop the constant
term" map $D:\ker_0\to\ker$, $\hat c=(\hat c_0,\hat c_1,\dots)\mapsto
(\hat c_1,\hat c_2,\dots)$, is a **bijection**: given $c\in\ker$, the unique
fill is $\hat c_0:=-\sum_{k\ge1}c_k$ (forced by the $n=0$ constraint; the
filled sequence is in $s$), and $D$ is injective since $(t,0,0,\dots)\in
\ker_0$ forces $t=0$. So $\ker_{n\ge1}\cong\ker_{n\ge0}$ as vector spaces
(the bijection does not preserve sums: everything in $\ker_0$ sums to $0$,
while sums on $\ker$ fill $\mathbb C$). What is genuinely open (§5 OPEN 1)
is whether these kernels are the (closed) linear spans of the known
supplies — the shift orbit of $Q$ inside $\ker_0$.

---

## §3 The dictionary (jets ⇄ Abel jets ⇄ moments) and the Wiener form

**Lemma 98.5 (dictionary).** *Let $a\in s$ and $G(w):=\sum_{k\ge1}a_kw^k$.*

1. *For every $m\ge0$ the derivative series
   $\sum_ka_k(k)_mw^{k-m}$ converges uniformly on $|w|\le1$
   (M-test: $|(k)_m|\le k^m$); hence $G$ extends $C^\infty$ to
   $\overline{\mathbb D}$ with boundary derivatives
   $G^{(m)}(1)=\sum_ka_k(k)_m$.*
2. *For every $n\ge0$:
   $(w\partial_w)^n=\sum_{m=0}^nS(n,m)\,w^m\partial_w^m$
   (Stirling, 2nd kind), so the Abel jets exist and*

$$\lim_{r\to1^-}(w\partial_w)^nG(r)\;=\;\sum_mS(n,m)\,G^{(m)}(1)
 \;=\;\sum_ka_kk^n\quad(\text{the moments}).$$

3. *Conversely $(x)_m=\sum_js(m,j)x^j$ (signed Stirling, 1st kind), and
   $G^{(m)}(1)=\sum_js(m,j)\,m_j$ where $m_j:=\sum_ka_kk^j$ (with
   $m_0:=G(1)=\sum_ka_k$). The matrices $(S(n,m))$ and $(s(m,j))$ are
   triangular with $1$'s on the diagonal, so moments ⇄ boundary jets ⇄ Abel
   jets is a bijection (on the class $\{a\in s\}$).*
4. *For the target moments $m_0=\lambda,\ m_1=1,\ m_n=0\ (n\ge2)$:*

$$G^{(m)}(1)=s(m,1)=(-1)^{m-1}(m-1)!\;=\;\partial_w^m(\log w)\big|_{w=1}
 \quad(m\ge1),\qquad G(1)=\lambda.$$

*I.e., in the jet dictionary the target of Problem 2.5 is exactly the
boundary jet of $\lambda+\Log w$ at $w=1$ — the round-96 referee's
boundary-jet formulation.*

*Proof.* (1) M-test with $\sum_k|a_k|k^m<\infty$; the $C^1$-extension step
(uniformly convergent derivative series ⟹ derivative extends continuously
to the boundary) is elementary and iterated. (2, 3) The two Stirling
identities are proved by induction on $n$ (resp. $m$) from the recursions
$S(n,m)=mS(n-1,m)+S(n-1,m-1)$, $s(n,m)=s(n-1,m-1)-(n-1)s(n-1,m)$ — the
families $\{(x)_m\}$ and $\{x^m\}$ are triangular bases of the polynomials;
then $(w\partial_w)w^k=kw^k$ forces the operator identity on monomials, and
absolute convergence exchanges the sums. (4) $s(m,1)=(-1)^{m-1}(m-1)!$
(only the cycle $(1\cdots m)$ contributes), and $\partial_w^m\log w|_{w=1}
=(-1)^{m+1}(m-1)!$: equal. Machine-checked: Sections 5–6 of the output.
$\square$

**Proposition 98.6 (explicit Wiener realization; round-96 Abel residue
CLOSED).** *With the solution of Theorem 98.3 define*

$$G(w):=\sum_{k\ge1}a_kw^k\;=\;\int_0^w\frac{1-R(t)}{t}\,dt
 \;=\;\int_0^w\frac{1-e\,Q(t)}{t}\,dt .$$

*Then $G$ is holomorphic on $\mathbb D$, $C^\infty$ on
$\overline{\mathbb D}$, $G(0)=0$, $G\in$ Wiener algebra with rapidly
decaying coefficients, the residue of $(1-R(w))/w$ at $w=0$ cancels exactly
($R(0)=1$), and:*

1. *(Abel form)* for every $n\ge1$,
   $\lim_{r\to1^-}(w\partial_w)^nG(r)=\delta_{n,1}$, while
   $G(r)\to\lambda$;
2. *(jet form)* the full boundary $C^\infty$ jet of $G$ at $w=1$ equals that
   of $\lambda+\Log w$: $G^{(m)}(1)=(-1)^{m+1}(m-1)!\ (m\ge1)$, $G(1)=\lambda$.

*Consequently the round-96 sharpened residue (Abel-summability variant:
find $(a_k)$ with $A(t)=\sum_ka_kt^k$ convergent on $[0,1)$ and
$(t\partial_t)^nA(t)\to\delta_{n,1}$ for all $n\ge1$) is **CLOSED, answer
YES** — the same $a\in s$ converges on all of $[0,1]$ and satisfies both
forms.*

*Proof.* $G'=\sum_ka_kkw^{k-1}=-\sum_{k\ge1}r_kw^{k-1}=(1-R(w))/w$, where the
constant-term bookkeeping uses $R(0)=r_0=1$ exactly (the apparent $w^{-1}$
residue cancels: $1-R(0)=0$; machine-checked Section 7). $R=eQ$ gives the
second integral form. (1): the Abel jets of $G$ are the moments of $a$ by
Lemma 98.5(2), and $T(a)=\delta_{n,1}$ by Theorem 98.3. (2): Lemma 98.5(4).
$\square$

**Erratum to round-96 `proof.md` (the "necessarily $\sum_k|a_k|=\infty$"
line).** The sharpened-residue paragraph asserted that any Abel-variant
solution must have divergent $|a|$-sum, "otherwise Theorem A applies once
classical convergence is restored by Abel's theorem". That inference used
the **converse** of Abel's theorem (Abel summability of
$\sum_ka_kk^n$ ⟹ convergence), which does not exist: Abel's theorem states
convergence ⟹ radial limit, and "converses to a theorem like Abel's are
called Tauberian theorems: there is no exact converse" (fetched anchor
`sources/abel-summability.md`, verbatim). With Theorem A already rejected,
the necessity claim is void — and in fact FALSE: the present solution lies
in $\ell^1$ (indeed $s$) with all moments classically (absolutely)
convergent and all Abel jets correct simultaneously.

**Proposition 98.7 (Wiener null-jet functions; Lead C(iii) premise
CORRECTED).** *$Q$ belongs to the Wiener algebra: $q\in s\subset\ell^1$, so
$Q=\sum_{k\ge0}q_kw^k$ converges absolutely on $|w|\le1$ (M-test). $Q\not\equiv0$
($q_0=e^{-1}$), $Q(1)=0$, and ALL boundary jets of $Q$ at $w=1$ vanish:
by Lemma 98.5(3) (read with $m_j=0\ \forall j$),
$Q^{(m)}(1)=\sum_js(m,j)\cdot0=0$ for every $m\ge0$. The same holds for every
shift $w^jQ(w)$ ($j\ge0$): multiplication by the smooth nonvanishing factor
$w$ preserves the vanishing jets, and its coefficient sequence lies in
$\ker_0$ (Corollary 98.4 note).*

*So the orchestrator's Lead C(iii) premise — "check whether
$Q\notin$ Wiener; if $Q\notin$ Wiener, the kernel does NOT give a Wiener
null-jet function" — resolves the other way: $q\in\ell^1$ (P244's own (ii)),
$Q$ IS a Wiener function, and the P244 kernel **does** give a Wiener
null-jet function. The Wiener problem was never harder than the $\ell^1$
problem: by Lemma 98.5 they are the same problem, and both are now solved
for the target $\delta_{n,1}$ (Prop 98.6).*

*(Terminology note: this round uses "Wiener algebra" only as the name of
$\{f=\sum_kc_kw^k:\ \sum_k|c_k|<\infty\}$ on the closed disk; the only
properties used are the M-test (bedrock). No Wiener–Lévy theorem or other
classical Wiener-algebra theorem is load-bearing anywhere; see
`sources/wiener-algebra.md` for fetch status.)*

---

## §4 Lead verification records (orchestrator leads A–D)

**Lead A (functional form) — VERIFIED, and realized.** For $a\in s$ with
$T(a)=\delta_{n,1}$: for every polynomial $p$, $L(p):=\sum_ka_kp(k)
=p'(0)+\lambda p(0)$, $\lambda=\sum_ka_k$ (expand in monomials; Prop 3d.1 —
re-confirmed). Our solution realizes this with the exact
$\lambda=\int_0^1(1-R(t))dt/t>0$ (Remark 98.3c), and every $\lambda\in\mathbb C$
is realized (Corollary 98.4). The "distribution $-\delta'_0+\lambda\delta_0$
mimicked on polynomials by an $s$-measure on ℕ" is achieved.

**Lead B (annihilator/duality) — VERIFIED (record), superseded for the
target.** With the right spaces — $T:s\to\mathbb C^{\mathbb N}$ continuous
linear between Fréchet spaces (each coordinate functional is bounded by the
seminorm $p_n$) — the round-96 facts stand: finite-support annihilators
vanish (Vandermonde), so $T(s)$ is product-topology dense (3c.1), while
infinite-support annihilators (e.g. the coefficient sequence of $\sin\pi x$)
are not continuous on $\mathbb C^{\mathbb N}$ and say nothing about
product-topology closure. For the specific target $\delta_{n,1}$, membership
is now **constructive**, so no topological fine-print is needed. What
remains genuinely open in this direction: is $T(s)$ closed in
$\mathbb C^{\mathbb N}$ — equivalently, is $T$ **surjective** (every
moment target, not just ours) — see §6.

**Lead C (Wiener/boundary-jet) — VERIFIED with one correction.**
(i) True (Lemma 98.5(1)): $a\in s$ ⟹ $C^\infty$-boundary extension, and the
Abel jets exist and are matched by the jets. (ii) The ansatz $A(w)=(1-w)g(w)$
forces the $0$-jet $A(1)=0$, i.e. $\lambda=0$; reachable (Corollary 98.4:
$\lambda$ is free), so even inside the ansatz the target is attained.
(iii) **Correction**: $Q$ IS in the Wiener algebra ($q\in\ell^1$ — P244(ii)),
so the kernel does give a Wiener null-jet function (Prop 98.7); the
anticipated dichotomy ("Wiener harder/easier than $\ell^1$") does not arise:
the two are the same problem and both are now closed for this target.

**Lead D (Newton/binomial basis) — VERIFIED (exact formulas), moot for the
closure.** For any solution and $\lambda=\sum_ka_k$, the binomial moments
are

$$c_j:=\sum_{k\ge1}a_k\tbinom{k-1}{j}
 =\Bigl[\tfrac{d}{dx}\tbinom{x-1}{j}\Bigr]_{x=0}+\lambda\tbinom{-1}{j}
 =(-1)^{j+1}H_j+(-1)^j\lambda
 =(-1)^j(\lambda-H_j)\qquad(j\ge0),$$

using $\binom{-1}{j}=(-1)^j$ and
$\frac{d}{dx}\binom{x-1}{j}\big|_{x=0}=(-1)^{j+1}H_j$ (both exact; the
derivative of $\prod_{m\le j}(x-m)$ at $0$ is $\prod_m(-m)\cdot(-H_j)$).
Conversely an $a\in s$ with these binomial moments for all $j\ge0$ is a
solution (the $\binom{k-1}{j}$ are a triangular polynomial basis of
$\mathbb C[k]$). Machine-verified on the truncation family:
$\sum_ka^{(N)}_k\binom{k-1}{j}=(-1)^j(H_N-H_j)$ for $0\le j\le N\le10$
(Section 5 of the output) — consistent, since $\lambda_N=H_N$ for the
truncations (round-96 Prop 2.8). Deciding the Newton inversion's convergence
for the target $(c_j)$ would have settled Problem 2.5; the kernel-shift
route settled it first, so the inversion analysis is not needed — the exact
formula above stands as the deliverable.

---

## §5 What changed on the landscape; honest residue

**CLOSED (PROVED):**
1. Hierarchy Problem 2.5 / round42 §2.3(b): **YES**, explicit exactly-rational
   superpolynomially-decaying solution (Theorem 98.3). The hierarchy paper's
   §2.5 statement ("we record that the problem is open") and its abstract
   line ("Whether superpolynomial decay suffices is open") are now answered;
   the Postscript to §2 needs a dated addendum. The paper's Prop 2.4
   (exponential impossible) stands; §2.5 sharpens to "exponential NO,
   superpolynomial YES".
2. Round-96 Abel-summability residue: **YES** (Prop 98.6), with an erratum
   to the "necessarily $\sum_k|a_k|=\infty$" line (false converse of Abel's
   theorem).
3. Round-96 new open question ("can the kernel build a genuine solution?"):
   **YES** — the kernel-shift construction *is* the solution (Remark 98.3a).

**PROVED structural additions:** solution set $=a^0+\ker T_{n\ge1}$; sums of
kernel elements fill $\mathbb C$; $\ker_0\supsetneq$ … (shift orbit of $q$
in the full kernel; $c=(q_k)_{k\ge1}\in\ker_{n\ge1}\setminus\ker_0$); a
continuum family $a^{(\alpha)}$ ($\alpha\in(0,1)$, $a_1=\alpha$ exact);
explicit Wiener function $G$ with the log jet at $w=1$; exact binomial-moment
formula $c_j=(-1)^j(\lambda-H_j)$.

**OPEN (honest residue):**
1. Structure of $\ker T_{n\ge1}$ (equivalently $\ker_{n\ge0}$ under the
   forced-fill bijection of Corollary 98.4, second note): is it the linear
   span — or the closed linear span in $s$ — of the shift orbit of $Q$?
   (round-96 interface #2, refined.)
2. General surjectivity: is $T:s\to\mathbb C^{\mathbb N}$ onto (every target
   moment sequence, not just $\delta_{n,1}$)? Equivalently: is every linear
   functional on $\mathbb C[x]$ vanishing-at-0-compatible an $s$-moment
   functional? ($T(s)$ closed in $\mathbb C^{\mathbb N}$?) — the precise
   topological home Lead B asked for.
3. Exact asymptotics of $r_k$ (Stirling/saddle-point type; presumably
   $\Theta(k^{-3/4}e^{-2\sqrt k})$-ish) — not proved here; only
   $|r_k|\le C_Nk^{-N}$ is on record.
4. A closed form (if any) for $\lambda=\int_0^1(1-R)/t\,dt$.
5. Consequences for actual detector computation (none claimed this round).

**No twin-prime content:** this round touches the divisor-moment hierarchy
only; it neither proves nor refutes any twin-prime statement nor improves
any $H_1$ bound.

---

## §6 Verification (pure theory; python -I, Fractions only; zero floats)

`verify_round98.py` (run: `python -I verify_round98.py`), full exact output
in `verification-output.txt`, all sections PASS:

1. **P_n recursion** ($P_0=1$, $P_{n+1}=P_1(P_n'-P_n)$, $P_1=(x^3-x)/2$):
   exact rational polynomials printed to $n=6$; $\deg P_n=3n$; the operator
   identity $w\,dx/dw=P_1(x)$ verified as a rational identity. (Exact face of
   Lemma 98.2(3)'s engine.)
2. **Finitary kernel-shift model** (N ≤ 12): $c^{(N)}_k=(-1)^{k+1}\binom Nk$:
   $\sum c^{(N)}_k=1$, moments $1..N-1$ vanish; $a^{(N)}=c^{(N)}/k$ has
   moments $\delta_{n,1}$ up to $n=N$ and $(N+1)$-st moment
   $(-1)^{N+1}N!$ (exact face of Lemma 98.1 + P245 Prop 2.1).
3. **Rational parametrization** ($\psi_j$, $R=\exp(S)$, exact truncated
   series): $\psi_j$ matches $(1-w)^{-1/2}$; $R(0)=1$; $r_1=-1/2$,
   $r_2=-1/4$, $r_3=-7/48$; ODE $R'=-\tfrac12(1-w)^{-3/2}R$ verified
   identically to order 40; first $a_k$ printed (all exact rationals).
4. **Exact partial sums** of the solution's moments at cutoff 39 (Fractions;
   display only — convergence is Lemma 98.2, not numerics).
5. **Lead D formulas**: $\sum_ka^{(N)}_k\binom{k-1}j=(-1)^j(H_N-H_j)$ for
   $0\le j\le N\le10$; $\binom{-1}j=(-1)^j$;
   $\frac{d}{dx}\binom{x-1}j|_0=(-1)^{j+1}H_j$ (j ≤ 12).
6. **Stirling dictionaries**: $x^n=\sum_mS(n,m)(x)_m$;
   $s(n,1)=(-1)^{n-1}(n-1)!$; $(w\partial_w)^nw^k=k^nw^k$ (n ≤ 8).
7. **$G'$ coefficient identity**: $(1-R(w))/w=-\sum_{k\ge1}r_kw^{k-1}$ to
   order 39 (residue cancellation $R(0)=1$).
8. **Kernel-shift λ-freedom** (finite model, N = 10).

No floating-point computation appears anywhere; all displayed values are
`fractions.Fraction`.

## §7 Sources

- `sources/abel-summability.md` — Abel's theorem (summability form) +
  "no exact converse (Tauberian)" statement, fetched verbatim (Wikipedia;
  URL + date inside). Used ONLY in the Prop 98.6 erratum.
- `sources/wiener-algebra.md` — Wiener-algebra terminology note + fetch
  status. **Load-bearing content: none** (M-test bedrock suffices); the
  record documents the fetch attempts honestly.
- Round-96 disk anchors (P244, P245, Prop 3d.1/3d.2, 3c.1): verified
  records, cited not re-fetched.
