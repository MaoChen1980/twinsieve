# round96 — Prover report: the infinite-moment-series problem (round42-delta §2.3(b) / hierarchy Problem 2.5)

> ## VERDICT: REJECTED (2026-12-26, independent referee audit `tmp/round96/audit.md`)
>
> **Theorem A is NOT established** — the headline claim ("Problem 2.5 / round42
> §2.3(b) CLOSED, answer NO") fails by a fatal **convention conflation** (audit
> finding 3). Step 2's ℓ¹ bound makes $F(z):=\sum_ka_kk^z$ bounded on
> $\{\operatorname{Re}z<0\}$, but the zero constraints
> ($\sum_ka_kk^n=\delta_{n,1}$, positive indices) pin $F$ at $+1,+2,+3,\dots$;
> under the only other reading $D(s):=\sum_ka_kk^{-s}$ (where $D(-n)=\delta_{n,1}$
> does hold) the ℓ¹ bound holds on $\{\operatorname{Re}s\ge0\}$ while the zeros
> $-2,-3,\dots$ lie in $\operatorname{Re}s<0$. **No reading makes Steps 2 and 3
> simultaneously true**: the mechanism proves only a sign-flipped chimera
> (Theorem A′, audit §3 — the negative-moment system, which no version of
> Problem 2.5 imposes). $1/\Gamma(s+2)$ shows the required zero pattern is
> realizable by an entire function bounded on every strip, so no
> half-plane/strip boundedness uniqueness can ever close the superpolynomial
> problem. Additionally **Corollary A.3 is FALSE**: the referee constructed an
> explicit counterexample (audit §4; ledger **P244**) — the Taylor coefficients
> $q_k$ ($k\ge1$) of $Q(w)=\exp(-(1-w)^{-1/2})$ are nonzero
> ($q_1=-e^{-1}/2$), rapidly decaying (a fortiori $\ell^1$), and satisfy
> $\sum_{k\ge1}q_kk^n=0$ for every $n\ge1$ (series absolutely convergent;
> flatness of $Q$ at $w=1$, verified analytically and numerically to
> $\sim10^{-38}$ at $r=1-10^{-4}$) — so the moment map on the
> $\ell^1$/rapid-decay class is **not injective**.
>
> **Problem 2.5 remains OPEN**; nothing in
> `docs/papers/detector-resolution-hierarchy.md` §2 becomes obsolete.
>
> **Survives (re-labeled below):** Step-1 reduction (one convergent moment at
> $n=2$ ⇒ ℓ¹; audit finding 1); Lemma A.1 with the audit's two-line repair
> (applied verbatim below); Lemma A.2 — true and self-contained but
> **inapplicable to Problem 2.5** (no function attached to the problem
> satisfies its hypothesis), recorded as a tool with that applicability
> boundary; the entire Action-1 regularization analysis (Props 2.1–2.10,
> verified exactly, re-run byte-identical; ledger **P245** — only its
> "consistent with Theorem A" verdict framing is withdrawn); the Carlson
> annotation (Props 3a.1/3a.2); Prop 3a.3 as a conditional; Props 3c.1,
> 3d.1, 3d.2; the §4 verification.
>
> **Falls with A:** Theorem A; Corollary A.3 (false, P244); Corollary A.4
> (unsupported — rested on A); Prop 3c.2 (injectivity clause false
> independently per P244; closure clause cited A); Prop 3d.3 (P244 satisfies
> the $n\ge2$ homogeneous subsystem with $c\not\equiv0$); the closing move of
> Prop 3b.3; the §1 Remark and "sharpness" paragraph; the "no solution kernel
> can exist" framing of Action 1's verdict paragraph.

- Round: #96, mode: pure theory (exact rational/symbolic only; all numerics in
  `verify_round96.py` run with `python -I`, `fractions.Fraction`, zero floats).
- Sources fetched per live-fetch gate: `sources/carlson-theorem.md`,
  `sources/phragmen-lindelof.md`, `sources/muntz-szasz.md`
  (verbatim quotes + URLs + raw files under `tmp/round96/raw/`; two author
  misattributions in the source records corrected per audit finding 9 —
  arXiv:2108.12846 = Armen Vagharshakyan sole; arXiv:2502.13282 = Andrew Fiori
  sole, fetched e-print is v3 not v1).
- **~~Headline (WITHDRAWN).**~~ The original headline claimed the problem
  CLOSED, answer NO (Theorem A). That claim is **rejected** — see the verdict
  banner above. The prescribed Actions 1–2 were executed in full; the
  per-item fate of every proposition is given in the banner and in the
  corrected table in §5.

---

## §0 Setting and reformulations

The problem (hierarchy §2.5 Problem 2.5 = round42 §2.3(b)):

> Does there exist $(a_k)_{k\ge1}$ with $\sum_k |a_k|k^R<\infty$ for every $R>0$
> and $\sum_k a_k k^n=\delta_{n,1}$ for all integers $n\ge1$?

Notation, throughout:

- $F(z):=\sum_{k\ge1}a_k k^{z}$ (frequencies $\lambda_k=\ln k$), so the required
  identity is $F(-n)=\delta_{n,1}$ for $n\ge1$, i.e. $F(-1)=1$ and
  $F(-n)=0$ for all $n\ge2$.
- $\nu:=\sum_{k\ge1}a_k\delta_k$, a discrete signed measure on $\{1,2,3,\dots\}$;
  the constraints say $\nu$ has polynomial moments $m_n=\int k^n\,d\nu=\delta_{n,1}$,
  $n\ge1$. (The task statement's measure $\mu=\sum a_k\delta_{\ln k}$ is the same
  object under $k=e^t$; its "moments" $\int e^{nt}d\mu(t)$ are exponential moments;
  nothing below depends on the choice of coordinate.)
- $\ell^1:=\{a:\sum_k|a_k|<\infty\}$; $M(\sigma):=\sum_k|a_k|k^{\sigma}\in[0,\infty]$.
- $\mathbb H:=\{z:\operatorname{Re}z<0\}$ (open left half-plane);
  $\varphi(z):=\frac{z+1}{z-1}$, a Möbius involution with
  $\varphi(\mathbb H)=\mathbb D$ (since $|\varphi(z)|<1\iff \operatorname{Re}z<0$).

Bedrock used (same status as round42's use of the identity theorem; not fetched,
not load-bearing as *named* citations): the mean-value property of harmonic
functions, Cauchy theory/identity theorem, $\ln(1+t)\le t$ and $\ln(1+t)\ge t/2$
for $t\in[0,1]$, divergence of the harmonic series, Weierstrass M-test.
Everything else — Jensen's formula and the half-plane zero-uniqueness — is
**proved in this file** (Lemma A.1, Lemma A.2).

---

## §1 Main result (WITHDRAWN): "the problem is closed — NO"

**[REJECTED — audit finding 3.** Theorem A is not established: its proof
conflates two sign conventions and proves at most the chimera Theorem A′
(negative moments) below, which Problem 2.5 does not impose. Kept verbatim
for the record.**]**

**Theorem A (main; local numbering — REJECTED).** *There is no sequence of complex numbers
$(a_k)_{k\ge1}$ such that*

1. *for every integer $n\ge1$ the series $\sum_{k\ge1}a_kk^n$ converges, and*
2. $\sum_k a_kk^n=\delta_{n,1}$ *for all $n\ge1$.*

*In particular there is no solution with $\sum_k|a_k|k^R<\infty$ for every $R>0$
(hierarchy Problem 2.5, round42 §2.3(b)): the answer is **NO**, and the residual
"superpolynomial decay" escape class does not exist.*

*Only the convergence of the single series $\sum_ka_kk^2$ (plus the constraint
values) is used from (1); the theorem thus covers, uniformly: exponential decay
(refreshing hierarchy Prop. 2.4 by a different method), superpolynomial decay,
and merely conditional convergence.*

*Proof.* Step 1 (absolute summability is automatic). **[This step SURVIVES
(audit finding 1): it uses only the $n=2$ moment's classical convergence and
no unstated assumptions; it is a ledgered component of P245. But see the
finding-3 note at Step 3 — the ℓ¹ it produces is used on the wrong
half-plane.]** Convergence of
$\sum_ka_kk^2$ forces $a_kk^2\to0$, hence $|a_k|\le k^{-2}$ for all large $k$,
hence $\sum_k|a_k|<\infty$ by comparison with $\sum k^{-2}$. So
$M(\sigma)\le M(0)=\sum_k|a_k|<\infty$ for every $\sigma\le0$.

Step 2 ($F$ is bounded holomorphic on the left half-plane). For $z$ with
$\operatorname{Re}z=\sigma<0$: $|a_kk^z|\le|a_k|k^{\sigma}\le|a_k|$, so
$\sum_ka_kk^z$ converges absolutely; uniformly on compacts of $\mathbb H$ (M-test
with $\sum|a_k|$). Hence $F$ is holomorphic on $\mathbb H$ and

$$|F(z)|\ \le\ \sum_k|a_k|k^{\operatorname{Re}z}\ \le\ \sum_k|a_k|\qquad(z\in\mathbb H).$$

Step 3 (zeros). **[FATAL DEFECT — audit finding 3.** For the $F$ defined in
Step 2, the constraints give $F(n)=\sum_ka_kk^{\,n}=\delta_{n,1}$ at the
*positive* integers $+1,+2,+3,\dots$ (which lie OUTSIDE $\mathbb H$) and say
nothing about $F(-n)$. The sentence below is false for this $F$. Under the
opposite convention $D(s):=\sum_ka_kk^{-s}$ the zeros $-2,-3,\dots$ do exist,
but Step 2's ℓ¹ bound then holds on $\{\operatorname{Re}s\ge0\}$ — the
opposite side. No reading makes Steps 2 and 3 simultaneously true.**]**
By the constraints, $F(-n)=0$ for every integer $n\ge2$, and
$F(-1)=1$. The points $-2,-3,-4,\dots$ lie in $\mathbb H$.

Step 4 (Lemma A.2 below: bounded holomorphic function on $\mathbb H$ vanishing at
$-2,-3,-4,\dots$ is identically zero). Hence $F\equiv0$ on $\mathbb H$, so by the
identity theorem $F\equiv0$ on $\mathbb C$, contradicting $F(-1)=1$.
**[Two further defects flagged even for the chimera reading (audit §3): the
identity-theorem sentence is unjustified ($F$ is not defined by the series
for $\operatorname{Re}z>0$) and unnecessary (already $F(-1)=1\ne0$ with
$-1\in\mathbb H$). What Steps 1–4 do prove, with the identity-theorem
sentence deleted, is Theorem A′: there is no $(a_k)$ with $\sum_ka_kk^2$
convergent and $\sum_ka_kk^{-n}=\delta_{n,1}$ for every $n\ge1$ — a true
statement about the sign-flipped constraint set, which no version of
Problem 2.5 imposes.]** $\square$

**Lemma A.1 (Jensen's formula; proved).** *Let $f$ be holomorphic on
$|w|\le r$, $f(0)\ne0$, with finitely many zeros $a_1,\dots,a_J$ in $|w|<r$,
none on $|w|=r$. Then*

$$\frac1{2\pi}\int_0^{2\pi}\ln|f(re^{i\theta})|\,d\theta
 =\ln|f(0)|+\sum_{j\le J}\ln\frac r{|a_j|}.$$

*Proof.* Base case: $f$ zero-free on $|w|\le r$. Then $f=e^g$ for a holomorphic
$g$ on a neighborhood of the disk (the disk is simply connected and $f$ has
winding number $0$ round the origin), so $\ln|f|=\operatorname{Re}g$ is harmonic,
and the formula is the mean-value property.

Inductive step: $f$ has a zero of order $m\ge1$ at $a$, $0<|a|<r$. Define

$$\psi(w):=f(w)\cdot\Big(\frac{r^2-\overline a w}{r(w-a)}\Big)^{\!m}.$$

The factor cancels the zero at $a$, so $\psi$ is holomorphic on $|w|\le r$
with exactly $J-1$ zeros there (all $a_j\ne a$ remain). On $|w|=r$ the factor
has modulus $1$: writing $w=re^{i\theta}$,
$r^2-\overline aw=re^{i\theta}\,(re^{-i\theta}-\overline a)$ has modulus
$r|re^{-i\theta}-\overline a|=r|w-a|$. Hence $|\psi|=|f|$ on the circle and
$\psi(0)=f(0)\,(r/|a|)^m$. Applying the induction hypothesis to $\psi$:

$$\frac1{2\pi}\int\ln|f|=\frac1{2\pi}\int\ln|\psi|
 =\ln|f(0)|+m\ln\frac r{|a|}+\sum_{a_j\ne a}\ln\frac r{|a_j|},$$

closing the induction on $J$. $\square$

**[Post-audit note (audit finding 2):** the original inductive step wrongly
claimed $\psi$ "zero-free" and applied the base case to it; the two repaired
sentences above are the referee's exact replacement wording. With them,
Lemma A.1 SURVIVES as stated.**]**

**Lemma A.2 (half-plane zero-uniqueness for the arithmetic zero set; proved).**
*Let $g$ be holomorphic and bounded on $\mathbb H=\{\operatorname{Re}z<0\}$. If
$g(-n)=0$ for every integer $n\ge2$, then $g\equiv0$ on $\mathbb H$.*

*Proof.* Suppose $g\not\equiv0$. Put $h:=g\circ\varphi^{-1}$, holomorphic and
bounded on $\mathbb D$. Its zeros include $w_n:=\varphi(-n)=\frac{n-1}{n+1}\in(0,1)$,
$n\ge2$, and $w_n\to1$. Since $\ln\frac1{w_n}=\ln\frac{n+1}{n-1}=\ln\!\bigl(1+\frac{2}{n-1}\bigr)
\ge\frac1{n-1}$ for $n\ge3$ (bedrock $\ln(1+t)\ge t/2$), we have
$\sum_{n\ge2}\bigl(1-w_n\bigr)\ge\sum_{n\ge2}\frac{2}{n+1}=\infty$ and likewise
$\sum_n\ln(1/w_n)=\infty$.

Case 1: $h(0)\ne0$. Fix $\rho<1$ with $\rho\notin\{w_n\}$ (possible: $\{w_n\}$ is
countable). Jensen (Lemma A.1) applied to $h$ on $|w|\le\rho$ — legitimate, $h$ is
holomorphic on $\mathbb D$ and only finitely many $w_n$ lie below $\rho$ — gives

$$\underbrace{\frac1{2\pi}\int_0^{2\pi}\ln|h(\rho e^{i\theta})|\,d\theta}_{\le\ \ln B}
 =\ \ln|h(0)|+\!\!\sum_{w_n<\rho}\ln\frac{\rho}{w_n},
 \qquad B:=\sup_{\mathbb D}|h|<\infty .$$

As $\rho\to1$ along admissible radii, the sum tends to
$\sum_n\ln(1/w_n)=\infty$, so the right side eventually exceeds the finite left
side — contradiction.

Case 2: $h(0)=0$. Let $m\ge1$ be the order of the zero at $0$ and write
$h=w^m h_1$. For $|w|\le\rho<1$ the maximum principle applied on $|w|=\rho$
(where $|w^m|=\rho^m$) gives $|h_1(w)|\le B/\rho^m$; fixing $w$ and letting
$\rho\to1$ yields $|h_1(w)|\le B$ on $\mathbb D$, so $h_1$ is bounded,
$h_1(0)\ne0$, and $h_1$ still vanishes at every $w_n$ ($w_n\ne0$). Case 1
applied to $h_1$ is a contradiction.

Both cases contradict $g\not\equiv0$. $\square$

**[Post-audit status of Lemma A.2 (audit finding 2/3):** statement and proof
verified in full (Cayley transform $\varphi(z)=\frac{z+1}{z-1}$, disk
Blaschke condition with the equalities $\sum_n(1-w_n)=\sum_n\frac2{n+1}=\infty$
and $\sum_n\ln\frac1{w_n}=\infty$ via $\ln(1+t)\ge t/2$; both cases correct;
no unfetched theorem load-bearing). Lemma A.2 is a TRUE theorem and SURVIVES
as a self-contained tool — **but it is vacuous for Problem 2.5**: no function
attached to the problem satisfies its hypothesis, because the ℓ¹ boundedness
and the constrained zero set lie in opposite half-planes (finding 3). Any
future use must carry this applicability boundary.**]**

**[Remark (why this was invisible to the Carlson route) — WITHDRAWN: the
mechanism described here ("ℓ¹ bounds F on the left half-plane for free, and
there the zero set violates Blaschke summability") is precisely the
convention-conflation chimera; audit finding 3. Text kept below for the
record.]** **Remark (why this was invisible to the Carlson route).** Round42's audit (§4.4)
correctly observed that superpolynomial decay provides no exponential-type bound,
which is what Carlson-type uniqueness consumes. Theorem A's mechanism needs *no*
growth control in the right half-plane at all: $\ell^1$ bounds $F$ on the **left**
half-plane for free, and there the zero set $\{-n\}_{n\ge2}$ marches to the
boundary point $\varphi^{-1}(1)=-\infty$ too slowly (harmonic rate), violating
Blaschke summability. In the coordinates of the task: the signed measure
$\nu=\sum a_k\delta_k$ cannot have all its "truncated exponential moments"
vanish, because that would force its Mellin transform to be a bounded
half-plane function with a divergent zero set.

**Corollary A.3 (injectivity — FALSE, refuted by the referee).** *If $a\in\ell^1$ and $\sum_ka_kk^n=0$ for every
$n\ge1$ (resp. every $n\ge2$), then $a\equiv0$.* Proof: the same Steps 2–4 give
$F\equiv0$ on $\mathbb H$, hence everywhere; $F(\sigma)=\sum_ka_kk^{\sigma}=0$ for
all real $\sigma\le0$; with $D(s):=F(-s)=\sum_ka_kk^{-s}$ holomorphic and
absolutely convergent on $\operatorname{Re}s>-1$ and vanishing on the ray
$(0,\infty)$, let $k_0$ be the smallest index with $a_{k_0}\ne0$ (if any):
$k_0^{s}\,D(s)=a_{k_0}+\sum_{k>k_0}a_k(k/k_0)^{-s}\to a_{k_0}\ne0$ as
$s\to+\infty$ real, contradicting $D\equiv0$ on the ray. Hence all $a_k=0$.
(The $n\ge2$-only variant: $F\equiv0$ gives in particular
$\sum a_kk^{0}=F(0)=0$ and the same argument runs unchanged.) $\square$

**[RETRACTED — Corollary A.3 is FALSE (audit finding 4; ledger P244).**
Counterexample: let $Q(w):=\exp(-(1-w)^{-1/2})=\sum_{k\ge0}q_kw^k$ and
$c_k:=q_k$, $k\ge1$. Then (i) $Q$ is holomorphic on $|w|<1$ with $|Q|<1$ and
$Q$ extends continuously to the closed disk with $Q(1)=0$; (ii) the boundary
function is $C^\infty$ and flat at $\theta=0$
($\operatorname{Re}(1-e^{i\theta})^{-1/2}\ge\frac{\sqrt2}2(2\sin\frac\theta2)^{-1/2}$),
so $q\in s$ (rapid decay, a fortiori $\ell^1$); (iii) each
$(w\partial_w)^nQ$ is a finite sum of terms $C(1-w)^{-m}Q$, so
$(w\partial_w)^nQ(r)\to0$ as $r\to1^-$; (iv) $(w\partial_w)^nQ(r)
=\sum_{k\ge0}q_kk^nr^k$ exactly with $\sum q_kk^nw^k$ converging uniformly on
$|w|\le1$, hence $\sum_{k\ge0}q_kk^n=0$ for every $n\ge0$. So
$c=(q_1,q_2,\dots)$ is nonzero ($q_1=Q'(0)=-e^{-1}/2$), $\ell^1$ with each
series $\sum c_kk^n$ absolutely convergent, and all its moments $n\ge1$
vanish — contradicting Corollary A.3 in both variants. The homogeneous
moment system has a nontrivial rapidly-decaying kernel: **ledger P244**
(proved). Referee's numerical confirmation at $r=1-10^{-4}$:
$(w\partial_w)^nQ(r)=-1.86\cdot10^{-38},\ 9.0\cdot10^{-33},\ -4.2\cdot10^{-27},
\ 1.9\cdot10^{-21}$ for $n=1..4$.**]**

**Corollary A.4 (conditional versions are also closed — UNSUPPORTED, retracted).** *Any formulation in
which the series $\sum_ka_kk^n$ converge classically (sign oscillation allowed,
no absolute weights) is covered by Theorem A: convergence alone forces
$\ell^1$ (Step 1). The only genuinely un-covered formulations are
summability-method versions (Abel/Cesàro/Borel limits of the divergent series);
see §5.* **[Corollary A.4 rested entirely on Theorem A and is unsupported
after the rejection; retracted (audit §4). What remains related: the Step-1
reduction itself and hierarchy Prop 2.4's genuinely different
exponential-decay argument (already verified in round42).]**

**Sharpness of the boundary — FALLEN WITH A.** $\sum_k|a_k|<\infty$ cannot be dropped to
"conditionally convergent", because convergence *at one moment* $n_0\ge2$
already implies $\ell^1$. So Theorem A is maximal for classically-convergent
readings; the theorem's hypothesis is not an extra assumption but a consequence
of the problem's own consistency requirement.
**[The Step-1 fact used here (one convergent moment ⇒ ℓ¹) SURVIVES as a
standalone reduction; the "Theorem A is maximal" framing falls with A.]**

---

## §2 Action 1 — exact regularization analysis of the truncations **[SURVIVING — ledger P245; all identities verified exactly, audit re-run byte-identical]**

Truncation solutions: $a_k^{(N)}=(-1)^{k+1}\binom Nk/k$, $1\le k\le N$ (zero
beyond $N$). Verified exactly for $N\le8$ moments $1..N+2$
(`verification-output.txt`, part 1).

**Prop 2.1 (exact moment profile).** *For $N\ge1$, with
$g_N(n):=\sum_{k\ge1}a_k^{(N)}k^n$:*
$$g_N(n)=\begin{cases}1,&n=1,\\ 0,&2\le n\le N,\\ (-1)^{N+1}N!,&n=N+1,\end{cases}$$
*by the finite-difference identity $\sum_{k=0}^N(-1)^k\binom Nkk^m=0$ for
$m<N$ and $=(-1)^NN!$ for $m=N$ (the $N$-th difference of $k^m$; induction on
degree). The truncation satisfies the constraints up to $n=N$ and fails the next
moment with factorial size. Exact checks: $N=3$: $g(4)=6$; $N=2$: $g(3)=-2$.*

**Prop 2.2 (pointwise blow-up, exact).** *For each fixed $k\ge1$,
$a_k^{(N)}=\frac{(-1)^{k+1}}{k\,k!}\,(N)_k
=\frac{(-1)^{k+1}}{k\,k!}\,N^k\prod_{j<k}\bigl(1-\tfrac jN\bigr)$, an exact
rational identity; so $|a_k^{(N)}|\sim N^k/(k\,k!)$ — polynomial blow-up of
degree $k$ in $N$ on every fixed coordinate. In particular no coordinate converges
and $a^{(N)}$ has no pointwise limit in $(\mathbb C^{\mathbb N})$.*

**Prop 2.3 (central profile, two-sided, elementary).** *For $k=\lfloor pN\rfloor$,
$p\in(0,1)$: $\binom Nk=\exp(N\,\mathrm{H}(p)+O(\ln N))$ two-sided, with
$\mathrm{H}(p)=-p\ln p-(1-p)\ln(1-p)$; proof by Hoeffding-type Chernoff
$P(X=k)\le e^{-2(k-N/2)^2/N}$ for $X\sim\mathrm{Bin}(N,\tfrac12)$ (three-line
proof: $\cosh(\lambda/2)\le e^{\lambda^2/8}$ + Markov + optimize
$\lambda=4t/\sqrt N$) plus the plateau ratio
$\binom N{k-j}\ge\binom Nk\,e^{-2j^2/N}$ from
$\binom N{k+1}/\binom Nk=(N-k)/(k+1)$. Consequently
$\max_k|a_k^{(N)}|=\exp(N\ln2+O(\ln N))/N$ — the round42 referee's
"~$2^N/N$" made precise.*

**Prop 2.4 (weighted total variations for power weights; exact + asymptotic).**
*For every fixed integer $R\in\mathbb Z$,
$V_R(N):=\sum_k|a_k^{(N)}|k^R=\sum_{k=1}^N\binom Nkk^{R-1}$ satisfies*
$$V_R(N)=2^N\Bigl(\frac N2\Bigr)^{R-1}\bigl(1+o(1)\bigr),$$
*and $V_R(N)\to\infty$ at exponential rate $\ln2$ for every $R$. Proofs:*
- *$R=1$: $V_1(N)=2^N-1$ exactly (binomial theorem; verified exactly).*
- *$R=2$: $V_2(N)=2^N\frac N2$ exactly ($E[X]=N/2$; verified exactly).*
- *$R\ge1$ integer: $V_R(N)=2^N E[X^{R-1}]$ with $X\sim\mathrm{Bin}(N,\frac12)$;
  factorial moments $E[(X)_j]=(N)_j2^{-j}$ are exact, and
  $E[X^j]=\sum_{i\le j}S(j,i)(N)_i2^{-i}$ gives
  $E[X^j]=(N/2)^j(1+O_j(1/N))$.*
- *$R\le0$: split $[1,N/4]\cup(N/4,3N/4)\cup[3N/4,N]$; the middle contributes
  $(N/2)^{R-1}(1+O(1/N))\,P(\text{middle})$ with $P\to1$ (Chernoff), tails are
  $2^{-N/2}$-small relative; the linear Taylor term drops out because
  $E[X-N/2]=0$.*
*Exact rational checks (part 2 of output): ratios
$V_R(N)/(2^N(N/2)^{R-1})$ for $R=0,1,2,3,-1$ at $N=12$:
$1.1158\ldots$, $1-2^{-12}$, $1$, $1+\frac1{12}$, $1.4816\ldots$ — all trending to $1$
(slow, $O(\ln N/N)$ for $R\le0$).*

**Prop 2.5 (exponential weight $e^{-ck}$ fails, with exact rate).** *For
$x=e^{-c}\in(0,1)$:*
$$W_x(N):=\sum_{k=1}^N\binom Nk\frac{x^k}{k}
 =\frac{(1+x)^{\,N+1}}{N x}\,\bigl(1+o(1)\bigr),$$
*so the exponential-in-$k$ weight only lowers the blow-up rate from $\ln2$ to
$\ln(1+e^{-c})>0$: divergence for every finite $c$. Proof: $W_x(N)=\int_0^x
\frac{(1+t)^N-1}{t}dt$ (exact: differentiate in $x$); split $[0,x(1-\frac1N)]$
(on which $(1+t)^N\le(1+x)^Ne^{-x/2(1+x)}$) against the last slab
$[x(1-\frac1N),x]$ (on which $(1+t)^N\ge(1+x)^Ne^{-x/(1+x)-o(1)}$); both endpoint
bounds are elementary algebra in $(1+x)^N/Nx$. Exact-rational confirmation: the
ratio $W_x(N)Nx/(1+x)^{N+1}\to1$ computed exactly at $x\in\{\frac14,\frac12,\frac34\}$,
$N\le40$ (part 5 of output).*

**Prop 2.6 (stretched-exponential weight $e^{-c\sqrt k}$ fails, rate still $\ln2$).**
*Lower bound: the central term alone gives
$W(N):=\sum_k|a_k^{(N)}|e^{-c\sqrt k}\ge\binom N{\lfloor N/2\rfloor}
e^{-c\sqrt{N/2+1}}/(N/2+1)\ge c_1\,2^Ne^{-c\sqrt{N/2}}/N^{3/2}\to\infty$.
Upper bound: split $|k-N/2|\le A\sqrt N$ (Gaussian bound
$\binom Nk\le 2^Ne^{-2(k-N/2)^2/N}C_0/\sqrt N$, weight
$e^{-c\sqrt k}\le e^{-c\sqrt{N/2}+c|k-N/2|/\sqrt{2N}}$, sum
$\le c_2\,2^Ne^{-c\sqrt{N/2}}e^{c^2/8}\,\mathrm{poly}(N)$) against
$|k-N/2|>A\sqrt N$ (Chernoff). So
$W(N)=2^Ne^{-c\sqrt{N/2}}\cdot N^{O(1)}$: divergence, exponential rate $\ln2$ —
the sublinear-in-$k$ weight barely dents the central binomial mass.*

**Prop 2.7 (universality — no weight space contains the truncations).**
*Let $w\not\equiv0$, $w(k)\ge0$. Pick $k_0\ge1$ with $w(k_0)>0$. Then
$\sum_kw(k)|a_k^{(N)}|\ge w(k_0)|a_{k_0}^{(N)}|\sim w(k_0)N^{k_0}/(k_0!k_0)\to\infty$.
So for every nonzero weight — including $e^{-ck}$ for all $c$, $e^{-c\sqrt k}$,
$k^{-R}$ for all $R$, and any combination — the truncation family diverges in
weighted $\ell^1$ norm; there is no weighted space in which a N→∞ limit of the
$a^{(N)}$ could even be attempted. This is the structural reason regularizations
must act through *smoothing sums* $\sum_ka_k^{(N)}m(k)$ (Props 2.8–2.9), not
through coefficient convergence.*

**Prop 2.8 (smoothing by $m(k)=x^k$, $x\in(0,1]$: exact limit identity).**
*With $S_N(x):=\sum_{k\ge1}a_k^{(N)}x^k=\sum_{k=1}^N(-1)^{k+1}\binom Nkx^k/k$ and
$R_N(x):=\int_x^1(1-t)^N\frac{dt}{t}\in\bigl[0,\frac{(1-x)^{N+1}}{x(N+1)}\bigr]$:*
$$S_N(x)=\mathrm H_N+\ln x+R_N(x),\qquad
\mathrm H_N=\ln N+\gamma+O(1/N),$$
*whence $S_N(x)-\ln N\to\gamma+\ln x$: the smoothed value diverges logarithmically
for every fixed $x>0$. Proof: $S_N(x)=\int_0^x\frac{1-(1-t)^N}{t}dt$ (exact;
$x=1$ gives the classical $\sum_{k=1}^N\binom Nk\frac{(-1)^{k+1}}k=\mathrm H_N$,
exact identity verified); subtract the $x=1$ identity. The $\gamma$ bracket:
$\mathrm H_N-\ln N\downarrow\gamma$ and $\mathrm H_N-\ln(N+1)\uparrow\gamma$
(integral comparison), so $0\le\mathrm H_N-\ln N\le\ln(1+1/N)\le1/N$. Exact
rational anchor at $x=\frac12$: $S_N(\frac12)=\mathrm H_N-\sum_{j\le N}2^{-j}/j$
(exact identity, verified), and $\sum_{j\ge1}2^{-j}/j=\ln2$, matching
$\gamma+\ln(1/2)$.*

**Prop 2.9 (smoothing by $m(k)=k^{-s}$: exact asymptotic).** *For every fixed
$s\in\mathbb C$ with $\operatorname{Re}s>-1$, $s\ne-1$ handled below:*
$$F_N(s):=\sum_{k\ge1}a_k^{(N)}k^{-s}
=\sum_{k=1}^N\frac{(-1)^{k+1}\binom Nk}{k^{s+1}}
=\frac{(\ln N)^{s+1}}{\Gamma(s+2)}\,\bigl(1+o_s(1)\bigr),$$
*so $|F_N(s)|\to\infty$ for $\operatorname{Re}s>-1$ (and $F_N(-1)=1$ exactly for
all $N$, consistent: $(\ln N)^0/\Gamma(1)=1$; and $F_N(-n)=0$ exactly for
$2\le n\le N$). Proof: $k^{-(s+1)}=\Gamma(s+1)^{-1}\int_0^\infty t^se^{-kt}dt$
($\operatorname{Re}s>-1$), interchange (absolute), sum the binomial:
$F_N(s)=\Gamma(s+1)^{-1}\int_0^\infty t^s\bigl[1-(1-e^{-t})^N\bigr]dt$; split the
integral at $L=\ln N$: main term $\int_0^Lt^sdt=\frac{L^{s+1}}{s+1}$; error 1:
$\int_0^Lt^s(1-e^{-t})^Ndt\le\int_0^Lt^\sigma e^{-Ne^{-t}}dt
=\int_1^N(\ln\frac Nu)^\sigma e^{-u}\frac{du}{u}=O_s((\ln N)^\sigma)$;
error 2: for $t>L$, Bernoulli gives $0\le1-(1-e^{-t})^N\le Ne^{-t}$, so the tail
is $O((\ln N)^\sigma)$ as well. Exact identities underwriting the model
(all verified, part 4 of output): $F_N(0)=\mathrm H_N$;
$F_N(1)=\tfrac12\bigl(\mathrm H_N^2+\mathrm H_N^{(2)}\bigr)$ — the Nielsen-type
identity whose asymptotic $(\ln N)^2/2$ matches the model
$(\ln N)^{s+1}/\Gamma(s+2)$ at $s=1$ ($\Gamma(3)=2$).*

**Prop 2.10 (the natural scaling limit exists — and is the WRONG interpolant).**
*On the half-plane $\{\operatorname{Re}s>-1\}$, fixed $s$:*
$$\frac{\Gamma(s+2)}{(\ln N)^{s+1}}\,F_N(s)\ \longrightarrow\ 1 .$$
*The limit object is the constant function $1$, whose (unique) Dirichlet-series
representation with superpolynomially decaying coefficients is
$\sum_kb_kk^{-s}\equiv1\iff b=\delta_{k,1}$ (uniqueness: let $\sigma\to+\infty$
real, the $k=1$ term dominates by $k^{-(\sigma)}\sum|b_k|k^R$; then induct) —
and $\delta_{k,1}$ gives $D(-n)=1$ for ALL $n\ge2$: it violates every required
zero. Meanwhile at the constraint points themselves the un-normalized limits
exist and are correct ($F_N(-n)=0$ for $N\ge n$, $F_N(-1)=1$), but the normalizing
factor has a pole at each $s=-n\le-2$, so the two limits cannot be glued: the
pointwise limits are $0$ at $s=-n$ and $1$ on $\operatorname{Re}s>-1$.*

**Verdict on Action 1(b)/(c).** *[FRAMING CORRECTED POST-AUDIT — the
truncation analysis itself stands (P245); the original closing inference
borrowed the rejected Theorem A and is withdrawn.]* Under every natural regularization examined —
fixed kernels $m(k)=x^k$, $m(k)=k^{-s}$, and the canonical $\Gamma$-scaling — the
limit either fails to exist (coefficient space: Prop 2.7), diverges
(un-normalized smoothing: Props 2.5–2.6, 2.8, 2.9), or converges to an object
that violates the moment conditions (normalized: Prop 2.10). **[Withdrawn:**
"No regularization limit survives that could serve as a solution kernel — and
§1 explains why none can: the target object does not exist at all (Theorem
A)". After P244 the homogeneous system is known to have nontrivial
rapidly-decaying kernel elements, and a formal particular solution, if one
exists in any class, can be shifted by kernel elements — so "no kernel exists"
is no longer claimed from this analysis; what survives is the precise
statement that no member of the examined regularization families converges to
a constraint-satisfying object.**]** For (c): the only
superpolynomially-decaying candidate attached to a limit is $\delta_{k,1}$
(finitely supported, trivially superpolynomial-decaying), and the gap is precisely
that it fails the constraints $D(-n)=0$, $n\ge2$ — the regularization loses
exactly the constraint content at the points $s=-n$ where the scaling weight
$\Gamma(s+2)(\ln N)^{-s-1}$ degenerates.*

---

## §3 Action 2 — rigorous complex-analytic attack

### 3(a) Carlson-type uniqueness **[SURVIVING — the annotation is mandatory and verified (audit §6)]**

Fetched statement: `sources/carlson-theorem.md` (arXiv:2108.12846v1, verbatim):
$g$ holomorphic on the closed right half-plane, vanishing on $\mathbb Z_+$,
implies $g\equiv0$ or $\limsup_{|y|\to\infty}\ln|g(iy)|/|y|\ge\pi$.

**Prop 3a.1 (the fetched literal form is false without an interior growth class).**
$g(z)=e^{z^2}\sin(\pi z)$ is entire, vanishes on all of $\mathbb Z_+$, and on the
imaginary axis $|g(iy)|=e^{-y^2}|\sinh\pi y|$, so
$\limsup\ln|g(iy)|/|y|=\limsup(-|y|+\pi+o(1))=-\infty<\pi$, yet $g\not\equiv0$.
The fetched paper's own machinery carries the missing hypothesis implicitly
(its $Exp_{a,b}$ classes, its Theorem 1.1.2, and its Luzin–Privalov derivation,
source lines 228–295); the classical textbook form requires global exponential
type $<\pi$. Recorded in the source file as a mandatory annotation.

**Prop 3a.2 (why Carlson does not apply here — proved, not asserted).**
The constraints $F(-n)=\delta_{n,1}$ provide no right-half-plane growth control:
the affine space of entire functions satisfying the interpolation constraints
(without any summability requirement) is invariant under adding
$W=(z+1)\sin(\pi z)e^{z^2}P(z)$ for arbitrary polynomials $P$ — check:
$W(-n)=(-n+1)\sin(-\pi n)e^{n^2}P(-n)=0$ for all $n\ge1$ — and $W$ has infinite
exponential type. Hence no implication of the form "constraints + decay ⇒
type $<\pi$" can hold. Moreover the natural approximants provably have
unbounded type: for the truncation $F_N(z)=\sum_{k\le N}a_k^{(N)}k^z$ one has
$|F_N(z)|\le(\sum_k|a_k^{(N)}|)N^{\operatorname{Re}z}$ and
$F_N(\sigma)=(\operatorname{sgn})\,N^{\sigma}/N\,(1+o(1))$ as $\sigma\to+\infty$
(ratio of the $k=N-1$ term to the $k=N$ term is
$\frac{N-1}2(1-\frac1N)^\sigma\to0$), so $\mathbf{type}(F_N)=\ln N\to\infty$
exactly. A Carlson argument would need a type bound the hypotheses do not and
cannot supply.

**Prop 3a.3 (conditional Carlson closure — recorded for robustness, now subsumed).**
If a solution $(a_k)$ of the original problem existed and additionally satisfied
$\limsup_{R\to\infty}\ln M(R)/R<\pi$ (e.g. all moments subexponential), then
$F$ would be entire of type $\le\limsup\ln M(R)/R<\pi$ (since
$|F(z)|\le M(|z|)$), vanish at $2,3,4,\dots$, and classical Carlson (the type
$<\pi$ form, per the fetched paper's §4 derivation from its Theorem 1.1.2 +
Luzin–Privalov) would force $F\equiv0$, contradicting $F(-1)=1$. Subsumed by
Theorem A (which needs no such hypothesis); kept because it shows the
impossibility does not hinge on the left-half-plane mechanism alone.
**[Post-audit: Theorem A is rejected, so nothing is "subsumed"; Prop 3a.3
survives as a valid CONDITIONAL statement (a solution with type $<\pi$ would
contradict the constraints), now the only closure route of this type on
record.]**

### 3(b) Phragmén–Lindelöf: what it gives and where it breaks

Fetched statement: `sources/phragmen-lindelof.md` (arXiv:2502.13282v1, verbatim
strip-interpolation form due to the Rademacher lineage).

**Prop 3b.1 (the only a-priori bounds; all of them, exactly).** For a solution,
$|F(\sigma+it)|\le M(\sigma)$ for every $\sigma$: in particular
- $F$ is bounded on EVERY vertical line (by $M(\sigma)<\infty$, superpolynomial
  decay), and
- $F$ is bounded by $\sum_k|a_k|$ on the entire left half-plane — the bound that
  drives Theorem A.

**Prop 3b.2 (strip PL is vacuous for $F$ itself).** PL bounds $|F|$ inside a
strip from boundary values; but $|F(z)|\le M(\operatorname{Re}z)$ bounds $F$
pointwise everywhere in the strip a priori, and is stronger than any
interpolation between the boundary bounds. So no log-convexity constraint on a
hypothetical solution is new.

**Prop 3b.3 (the effective "PL step" is the quotient + half-plane uniqueness — closing move FALLS with A).**
The nontrivial constraint extraction uses the zero set, not the boundary values:
$G:=F(\cdot+2)$ vanishes on $\mathbb Z_+$ and $|G(iy)|\le M(2)=\sum_k|a_k|k^2<\infty$
on the imaginary axis — the boundary behavior a Carlson/PL uniqueness argument
would want. What is missing on the right half-plane is interior growth control
(Prop 3a.2). Shifting the analysis to the LEFT half-plane — where $F$ is
automatically bounded (Prop 3b.1) — and applying the half-plane zero-uniqueness
Lemma A.2 (the Blaschke/PL-adjacent step, fully proved in §1) closes the problem.
**[Audit finding 3: this closing move inherits the fatal convention conflation
and is REJECTED — under the $z$-convention $F$ is bounded on the left
half-plane but the zeros sit at $+n$; under the $s$-convention the zeros
exist but the ℓ¹ bound holds on the other side. No function attached to
Problem 2.5 satisfies Lemma A.2's hypothesis. Props 3b.1/3b.2 are correct
and survive.]**
Conjugation symmetry: if the $a_k$ are real then $F(\overline z)=\overline{F(z)}$;
moot post-Theorem-A but recorded. Sign-pattern constraints: likewise moot — the
solution class is empty; there is no forced sign pattern because there is no
solution. **[Post-audit: the "moot" clauses premised on the empty solution
class are withdrawn together with Theorem A.]**

### 3(c) The functional-analytic question — formulated; the attempted closure FAILED (3c.1 survives; 3c.2 falls)

Let $T:\ \ell^1\ (\text{or } s=\text{rapidly decreasing}) \longrightarrow
\mathbb C^{\mathbb N_1}$, $T(a)_n=\sum_ka_kk^n$, $n\ge1$. The question
"$(1,0,0,\dots)\in T(s)$?" is the exact formulation of the round42 open residue.

**Prop 3c.1 (cheap density; the one-liners).**
(i) The column vectors $u_k:=(k^n)_{n\ge1}\in\mathbb C^{\mathbb N}$ are linearly
independent: $\sum_{k\le K}c_ku_k=0$ means the polynomial $p(k)=\sum c_kk^n$
vanishes at infinitely many integers, hence $p\equiv0$, hence all $c_k=0$. This
is the task's "finite signed combinations of $(\ln k)^m$ cannot vanish on all $k$"
(the transpose version: $\sum_mc_m(\ln k)^m=0$ for all $k$ has only the trivial
solution, since $\{\ln k\}$ is infinite).
(ii) $T(s)$ is dense in $\mathbb C^{\mathbb N}$ (product topology): finite
systems are solvable (Vandermonde
$\det[k^n]_{n,k=1..N}=N!\prod_{i<j}(j-i)\ne0$, exact values
$1,2,12,288,34560,24\,883\,200$ verified in round42 audit §12.3), and finitely
supported sequences lie in $s$; equivalently, a continuous functional
$\ell=\sum_{n\le N}c_n\langle\cdot,e_n\rangle$ on $\mathbb C^{\mathbb N}$
annihilating $T(s)$ gives $\sum_ka_kQ(k)=0$ for all finitely supported $a$,
where $Q(k)=\sum_{n\le N}c_nk^n$, forcing $Q\equiv0$, i.e. $\ell=0$.
Consequently every finite obstruction vanishes and any obstruction to
$(1,0,0,\dots)\in T(s)$ must be genuinely infinite-dimensional
(non-continuous on $\mathbb C^{\mathbb N}$).

**Prop 3c.2 (closure — FALLEN).** $(1,0,0,\dots)\notin T(s)$ for the whole rapid-decay
class $s$ (a fortiori $\ell^1$): Theorem A. Moreover $T|_{\ell^1}$ is injective
(Corollary A.3) with dense, proper image. **[REJECTED (audit §4/§7): the
closure clause cited Theorem A, and the injectivity clause is false
independently — the P244 counterexample $c=(q_1,q_2,\dots)$ lies in the
kernel of $T|_{\ell^1}$ (indeed of $T|_s$) with $c\not\equiv0$. Both halves
are retracted. What survives: 3c.1's density result, so $(1,0,0,\dots)\in T(s)$
is still not excluded by finite obstructions — and the kernel discovery shows
that if any particular solution exists in a summability sense, it can be
shifted by kernel elements.]** The open formulation of round42 is
therefore answered in the negative, and the "interpolation in weighted Fréchet
spaces / Ehrenpreis–Malgrange-type principles / biorthogonality" theory named in
the task is NOT NEEDED and NOT CITED (per fetch gate: skipped; the elementary
argument suffices). The only fetched density theorem (Müntz 1914,
`sources/muntz-szasz.md`) is used solely to justify, honestly, why density-type
results never decided this problem: they give approximation, never an exact
infinite solution.

**Prop 3c.3 (the genuinely remaining formulation — summability methods).**
Below the classical-convergence boundary Theorem A is silent. Precise residual
question: does there exist $(a_k)$ such that $A(t):=\sum_ka_kt^k$ converges on
$[0,1)$ and, as $t\to1^-$, $(t\partial_t)^nA(t)\to\delta_{n,1}$ for every
$n\ge1$? Theorem A does not reach this: no series convergence at any $n$ is
assumed, so no $\ell^1$ follows, and $|F|$ on the left half-plane is not
controlled (the Abel engine lives at the boundary singularity $t=1$, i.e. at
$z=-\infty$ in the $F$-plane, exactly where Lemma A.2's boundedness was used).
Recording this as the honest open residue (§5) without asserting any outcome.

### 3(d) The degree-of-freedom / constant-term analysis

**Prop 3d.1 (exact functional form of the constraints).** For any solution
($\ell^1$ suffices for the exchanges) and every polynomial $p$:
$$\sum_ka_kp(k)\ =\ p'(0)+\lambda\,p(0),\qquad\lambda:=F(0)=\sum_ka_k.$$
(Expand $p$; the constraints pin every monomial $k^n$, $n\ge1$, to $\delta_{n,1}$,
and $k^0$ to the free constant $\lambda$.) So the discrete measure
$\nu=\sum a_k\delta_k$ acts on polynomials exactly like the distribution
$p\mapsto p'(0)+\lambda p(0)$ supported at $\{0\}$ — a point outside
$\operatorname{supp}\nu=\{1,2,3,\dots\}$
.

**Prop 3d.2 (why no contradiction is immediate — made precise).** The system is
algebraically consistent for EVERY lambda: polynomials cannot localize (there is
no $p\in\mathbb C[k]$ equal to 1 near some $k_0\ge1$ and 0 elsewhere), so no
finite/algebraic test separates $\nu$ from the point-supported target functional.
The constraint set leaves exactly one free complex parameter ($\lambda=F(0)$) —
the precise sense in which the constant term is a genuine degree of freedom. The
contradiction is analytic, not algebraic: the zero set $\{-n\}_{n\ge2}$ of the
Mellin transform violates half-plane Blaschke summability (Lemma A.2), and this
does not even involve the free constant:
**[Post-audit: the "analytic contradiction" sentence quoted the broken
mechanism and is withdrawn — Props 3d.1/3d.2 themselves survive (audit §7:
both correct).]**

**Prop 3d.3 (the free constant is analytically irrelevant — FALLEN).** Already the
homogeneous subsystem $\{F(-n)=0\ \forall n\ge2\}+\ell^1$ forces $a\equiv0$
(Corollary A.3, second variant). So no choice of $\lambda=F(0)$ can rescue
existence; the unpinned $n=0$ value is why finite algebra sees no contradiction,
while the analytic obstruction acts on the sub-system $n\ge2$ alone.
**[RETRACTED: the P244 kernel element $c=(q_1,q_2,\dots)$ satisfies the
$n\ge2$ homogeneous subsystem with $c\not\equiv0$ and every series absolutely
convergent — the proposition is false (audit §7). The one-free-parameter
picture of 3d.1/3d.2 remains correct on polynomials.]**

---

## §4 Verification (pure theory; python -I, Fractions only) **[SURVIVING — audit re-ran the script under `python -I`: output byte-identical to `verification-output.txt`, all seven sections PASS]**

`verify_round96.py`, full exact output in `verification-output.txt`:
1. Truncation moment profile (Prop 2.1), N<=8, moments to N+2: PASS.
2. Weighted variations (Prop 2.4): $V_1=2^N-1$ and
   $V_0=\sum_{j\le N}(2^j-1)/j$ EXACT for N<=12; ratios
   $V_R/(2^N(N/2)^{R-1})$ exact for R in {0,1,2,3,-1} trending to 1
   (R=2 is exactly 1; R=3 exactly 1+1/N).
3. Smoothing identities (Prop 2.8): $S_N(1)=H_N$,
   $S_N(1/2)=H_N-\sum_{j\le N}2^{-j}/j$ EXACT for N<=12: PASS.
4. Dirichlet-side identities (Prop 2.9): $F_N(-1)=1$, $F_N(-2)=0$,
   $F_N(0)=H_N$, $F_N(1)=(H_N^2+H_N^{(2)})/2$ EXACT for N<=9: PASS.
5. Endpoint asymptotics (Prop 2.5): exact rational ratios
   $W_x(N)Nx/(1+x)^{N+1}\to1$ at x in {1/4,1/2,3/4}, N<=40.
6. Blaschke divergence: rational comparison recorded (bedrock ln(1+t)<=t;
   $\sum_{n\le K}2/(n+1)\ge2\ln\frac{K+2}{3}\to\infty$).

No floating-point computation appears anywhere; ln, gamma, Gamma enter only
through inequalities proved by hand.

## §5 Verdicts and the sharpened residue **[table corrected to the actual post-audit outcome, 2026-12-26]**

| Item | Verdict (post-audit) |
|---|---|
| Problem 2.5 / round42 2.3(b) (superpolynomial decay) | **OPEN (unchanged)** — round-96 closure claim REJECTED (convention conflation, audit finding 3) |
| Theorem A: no classically-convergent solution at all | **NOT ESTABLISHED** — proof establishes only the sign-flipped chimera Theorem A′ (negative moments), which Problem 2.5 does not impose |
| Step-1 reduction: Σ a_k k² convergent ⇒ (a_k) ∈ ℓ¹ | SURVIVES (audit finding 1; P245 component) |
| Lemma A.1 Jensen's formula | SURVIVES with the audit's two-line repair (applied verbatim in §1) |
| Lemma A.2 half-plane zero-uniqueness for zeros {−n}, n≥2 | TRUE (self-contained) but INAPPLICABLE to Problem 2.5 — recorded as a tool with its applicability boundary |
| Corollary A.3 injectivity of the moment map on ℓ¹ | **FALSE** — refuted by P244: the Taylor coefficients of exp(−(1−w)^{−1/2}) are nonzero, ℓ¹ (rapidly decaying), with all moments n≥1 vanishing |
| Corollary A.4 (conditional versions closed) | UNSUPPORTED (rested on Theorem A) — retracted |
| Action 1(a) blow-up + weight escape laws | SURVIVES (**P245**): V₁^{(N)} = 2^N−1 exact, V₂^{(N)} = N·2^{N−1} exact, V_R = 2^N(N/2)^{R−1}(1+o(1)); e^{−ck} escapes at rate ln(1+e^{−c}) > 0; e^{−c√k} at rate ln 2; Prop 2.7: every nonzero nonnegative weight fails |
| Action 1(b)/(c) smoothing limits | SURVIVES (**P245**): x^k ↦ ln N + γ + ln x (diverges); k^{−s} ↦ (ln N)^{s+1}/Γ(s+2) (diverges); Γ-normalized limit = constant 1 = Dirichlet series of δ_{k,1}, which violates the required zeros. The "no solution kernel can exist" framing is WITHDRAWN (borrowed Theorem A) |
| Action 2(a) Carlson | SURVIVES: literal fetched form refuted by e^{z²}sin(πz); annotation mandatory and present in the source record; type(F_N)=ln N exactly; Prop 3a.3 kept as a conditional |
| Action 2(b) Phragmén–Lindelöf | 3b.1/3b.2 SURVIVE (per-line bounds exact; strip PL vacuous here); 3b.3's closing move FALLS with A (convention conflation) |
| Action 2(c) moment-problem formulation | 3c.1 (Vandermonde density 1,2,12,288,34560,24 883 200; no finite obstruction) SURVIVES; 3c.2 FALLS (injectivity false per P244; closure cited Theorem A); 3c.3 Abel residue OPEN |
| Action 2(d) constant term | 3d.1/3d.2 SURVIVE (Σ a_k p(k) = p′(0) + λ p(0) on polynomials; one free parameter λ=F(0)); 3d.3 FALLS (P244 satisfies the n≥2 homogeneous subsystem with c ≢ 0) |
| NEW (referee, audit §4): moment map is not injective | **PROVED — ledger P244**: the homogeneous moment system has a nontrivial rapidly-decaying kernel on ℓ¹/rapid-decay class; Problem 2.5's status unchanged (open) but its landscape is reshaped — a formal particular solution, if one exists in any class, can be shifted by kernel elements |
| Residual open problem (summability methods / Abel) | OPEN (formulation unchanged below; Theorem A′ aside, nothing in this round touches it) |

**Sharpened open formulation (round96 residue — formulation unchanged; its
old premise "Theorem A proved" is void).** Abel-summability version:
does there exist $(a_k)_{k\ge1}$ with $A(t)=\sum_k a_k t^k<\infty$ on $[0,1)$ and
$\lim_{t\to1^-}(t\partial_t)^nA(t)=\delta_{n,1}$ for all $n\ge1$?
(Equivalently in F-coordinates: an Abel-type interpolation of the point set
$s=-n$ at the boundary. The referee's boundary-jet reformulation: the
constraints ⇔ the formal boundary Taylor series of $G(w)=\sum a_kw^k$ at
$w=1$ equals $\lambda+\log w$, i.e. $G-\lambda-\Log w$ has all radial jets
zero at the boundary point 1 — with $G$ in the Wiener algebra and $G(0)=0$.
Any classically convergent solution would still be ℓ¹ by Step 1 and then
killed by nothing in this file — Theorem A is gone — but the Abel variant
assumes no classical convergence, so Step 1 never fires and $|F_1|$ on the
left half-plane is uncontrolled.) Named obstacles: no half-plane boundedness is
available (the analytic object is controlled only at the boundary point t=1);
the n≥2 vanishing sits in iterated logarithmic derivatives at a singularity
rather than in point values. Recorded as OPEN; no verdict claimed.

> **ROUND98 annotation (2026-12-26).** This (first) copy of the block already
> omits the sentence retracted in the ROUND98 ERRATUM attached to the
> duplicate copy below ("necessarily $\sum_k|a_k|=\infty$" — the non-existent
> converse of Abel's theorem, false in fact). The residue itself is CLOSED,
> answer YES: round 98's explicit solution ($\sum_k|a_k|k^R<\infty$ for all
> $R$, $\sum_ka_kk^n=\delta_{n,1}$, ledger **P246**) satisfies the Abel form
> of every constraint simultaneously (ledger **P248**).

**NEW open question registered by the kernel discovery (ledger P244).** Can
the kernel $\{c\in s:\ \sum_kc_kk^n=0\ \forall n\ge1\}$ be used to build a
genuine solution of Problem 2.5 (or of the Abel variant)? Equivalently: is
there any class in which a formal particular solution exists, so that
kernel-shifting produces an actual one? OPEN; no verdict claimed.

**Dependencies on fetched sources: none for the surviving items.** The two
lemmas (A.1 repaired, A.2) are fully self-contained; the fetched anchors
(Carlson, PL, Müntz) are used only in §3 as context/conditional statements,
with the Carlson annotation (counterexample $e^{z^2}\sin(\pi z)$) mandatory
for anyone re-using that quote. Source-record corrections (audit finding 9):
arXiv:2108.12846 is by Armen Vagharshakyan (sole author), not
Mitkovski–Poltoratski; arXiv:2502.13282 is by Andrew Fiori (sole author,
v1–v3), not Fiori–Gafni–Simoni, and the fetched e-print is v3, not v1.

**Sharpened open formulation (round96 residue).** Abel-summability version:
does there exist $(a_k)_{k\ge1}$ with $A(t)=\sum_k a_k t^k<\infty$ on $[0,1)$ and
$\lim_{t\to1^-}(t\partial_t)^nA(t)=\delta_{n,1}$ for all $n\ge1$?
(Equivalently in F-coordinates: an Abel-type interpolation of the point set
$s=-n$ at the boundary. Any such sequence necessarily has
$\sum_k|a_k|=\infty$ — otherwise Theorem A applies once classical convergence is
restored by Abel's theorem.) Named obstacles: no half-plane boundedness is
available (the analytic object is controlled only at the boundary point t=1);
the n>=2 vanishing sits in iterated logarithmic derivatives at a singularity
rather than in point values. Recorded as OPEN; no verdict claimed.

> **ROUND98 ERRATUM (2026-12-26; round-98 audit §7; ledger P246/P248).** In
> this block — the second, un-annotated copy of the "Sharpened open
> formulation (round96 residue)" (lines ≈700–709 of this file) — the sentence
> "Any such sequence necessarily has $\sum_k|a_k|=\infty$ — otherwise
> Theorem A applies once classical convergence is restored by Abel's theorem"
> is **RETRACTED** (sentence retained above verbatim; do not quote it). Two
> defects: (i) it inverted the direction of Abel's theorem — Abel's theorem
> concludes the radial limit *from* classical convergence, and the inference
> needed the converse (Abel summability ⟹ convergence), which does not
> exist: "Converses to a theorem like Abel's are called Tauberian theorems:
> There is no exact converse, but results conditional on some hypothesis"
> (Wikipedia, *Abel's theorem*, fetched 2026-12-26;
> `tmp/round98/sources/abel-summability.md`; only Tauberian hypotheses such
> as Tauber's o(1/n) give conditional converses, none available here);
> ℓ¹ membership alone would not restore convergence of $\sum_ka_kk^n$
> ($n\ge1$) either. (ii) The necessity claim is **false in fact**: round 98's
> explicit solution (ledger **P246**) lies in ℓ¹ — indeed in the
> rapid-decay class — with every moment series absolutely convergent and all
> Abel jets correct simultaneously, so the Abel variant is CLOSED, answer
> YES (ledger **P248**). The first copy of this block above (lines ≈668–683)
> already omits the retracted sentence and needs no correction of its own.

**Dependencies of Theorem A on fetched sources: none.** The main theorem and its
two lemmas are fully self-contained; the fetched anchors (Carlson, PL, Muntz)
are used only in §3 as context/conditional statements, with the Carlson
annotation (counterexample $e^{z^2}\sin(\pi z)$) mandatory for anyone re-using
that quote.
