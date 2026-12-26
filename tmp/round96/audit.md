# round96 — INDEPENDENT REFEREE AUDIT

## VERDICT: REJECT

The headline claim ("Problem 2.5 / round42 §2.3(b) is CLOSED, answer NO") is **not
established**. The proof of Theorem A contains a fatal half-plane/sign inconsistency
(Steps 2 and 3 use contradictory conventions for F; no function attached to the
actual problem is both bounded on a half-plane and vanishing at the constrained
points inside it). Moreover **Corollary A.3 is false** — this audit constructs an
explicit counterexample (Section 4 below) — so even the injectivity sub-claims
(Prop 3c.2, Prop 3d.3) fail. Problem 2.5 **remains open**; nothing in
docs/papers/detector-resolution-hierarchy.md §2 becomes obsolete. Two fetched
source files also carry author misattributions (Section 9).

Everything else was checked as instructed: verify_round96.py re-run under
`python -I` (output byte-identical to verification-output.txt; Fractions only,
zero floats — all PASS), all three arXiv IDs re-fetched, raw e-print LaTeX
diffed against the quoted blocks, and all reductions re-derived by hand.

---

## 1. The load-bearing reduction (Step 1) — CORRECT

proof.md, Step 1 verbatim: *"Convergence of $\sum_ka_kk^2$ forces $a_kk^2\to0$,
hence $|a_k|\le k^{-2}$ for all large $k$, hence $\sum_k|a_k|<\infty$ by
comparison with $\sum k^{-2}$."*

Verified: the terms of a classically convergent series tend to 0 (bedrock), so
$|a_k|k^2\le1$ eventually, $\sum|a_k|\le C+\sum k^{-2}<\infty$. Uses only the
$n=2$ moment's convergence; no unstated assumptions. The $F(-1)$ value
$\sum a_k/k$ also converges (absolutely, from ℓ¹). Step 1 survives. **But see
finding 3: the ℓ¹ it produces is used on the wrong half-plane.**

## 2. Lemmas A.1 / A.2 — A.1 has a one-line gap; A.2 is correct but INAPPLICABLE

**Lemma A.1 (Jensen).** The base case (zero-free ⇒ holomorphic log via
simple connectivity + winding 0; mean-value property) and the boundary-modulus
computation $|r^2-\bar a w|=r|w-a|$ on $|w|=r$, and $|\psi(0)|=|f(0)|(r/|a|)^m$,
are all correct. **Gap:** the sentence *"so $\psi$ is holomorphic and zero-free
on $|w|\le r$ (all other zeros are peeled later by induction)"* is
self-contradictory, and *"Applying the base case to $\psi$"* is invalid when $f$
has further zeros in $|w|<r$ ($\psi$ is not zero-free). The intended induction is
fine; as written the step proves the formula only when $a$ is the unique zero.

Exact replacement wording (two edits):
- Replace *"The factor cancels the zero at $a$, so $\psi$ is holomorphic and
  zero-free on $|w|\le r$ (all other zeros are peeled later by induction)."* with
  *"The factor cancels the zero at $a$, so $\psi$ is holomorphic on $|w|\le r$
  with exactly $J-1$ zeros there (all $a_j\ne a$ remain)."*
- Replace *"Applying the base case to $\psi$:"* with *"Applying the induction
  hypothesis to $\psi$:"* and the chain
  $\frac1{2\pi}\int\ln|f|=\frac1{2\pi}\int\ln|\psi|=\ln|\psi(0)|$ with
  $\frac1{2\pi}\int\ln|f|=\frac1{2\pi}\int\ln|\psi|
   =\ln|f(0)|+m\ln\frac r{|a|}+\sum_{a_j\ne a}\ln\frac r{|a_j|}$,
  closing the induction on $J$.

**Lemma A.2.** Statement and proof verified in full. Which Blaschke condition:
the **disk version after the Cayley transform** $\varphi(z)=\frac{z+1}{z-1}$
(a Möbius involution with $\varphi(\mathbb H)=\mathbb D$, verified
$|\varphi(z)|<1\iff\operatorname{Re}z<0$ and $\varphi\circ\varphi=\mathrm{id}$);
zeros $w_n=\varphi(-n)=\frac{n-1}{n+1}\in(0,1)$, and
$\sum_n(1-w_n)=\sum_n\frac{2}{n+1}=\infty$ (equality, not just $\ge$), and
$\sum_n\ln\frac1{w_n}\ge\sum_{n\ge3}\frac1{n-1}=\infty$ via the bedrock
$\ln(1+t)\ge t/2$ at $t=2/(n-1)\in(0,1]$, $n\ge3$. (The half-plane form
$\sum_n\frac{|\operatorname{Re}z_n|}{1+|z_n|^2}=\sum\frac{n}{1+n^2}$ is equally
divergent — equivalent through the transform.) Case 1 (Jensen at admissible
radii $\rho\to1$, LHS $\le\ln B$, RHS $\to\infty$) and Case 2 (peel the zero at
0, $|h_1|\le B$ by max-modulus + $\rho\to1$) are both correct. **A.1/A.2 cite no
unfetched theorem** — only the declared bedrock list; self-contained as claimed.
**Lemma A.2 is a true theorem. It is, however, vacuous for this problem** — no
function attached to Problem 2.5 satisfies its hypothesis (finding 3).

## 3. FATAL: the boundedness region and the zero set lie in opposite half-planes

proof.md §0 defines (verbatim): *"$F(z):=\sum_{k\ge1}a_k k^{z}$ (frequencies
$\lambda_k=\ln k$), so the required identity is $F(-n)=\delta_{n,1}$ for
$n\ge1$, i.e. $F(-1)=1$ and $F(-n)=0$ for all $n\ge2$."*

With **this** definition, $F(-n)=\sum_k a_k k^{-n}$. The problem's constraints are
$\sum_k a_k k^{\,n}=\delta_{n,1}$ for **positive** integers $n\ge1$ (hierarchy
eq. (2.3); round42 §2.3(b): $g(r):=\sum_k a_kk^r$, $g(1)=1$, $g(n)=0$, $n\ge2$).
They pin $F$ at $+1,+2,+3,\dots$ — i.e. $F(n)=\delta_{n,1}$ — and say **nothing**
about $F(-n)=\sum a_kk^{-n}$. Step 3 (*"By the constraints, $F(-n)=0$ for every
integer $n\ge2$, and $F(-1)=1$. The points $-2,-3,-4,\dots$ lie in $\mathbb H$."*)
is therefore false for the $F$ defined in Step 2.

Under the only other reading, $D(s):=\sum_ka_kk^{-s}$ (for which $D(-n)=\delta_{n,1}$
does hold), the ℓ¹ bound reads $|D(s)|\le\sum|a_k|k^{-\operatorname{Re}s}$, which is
uniform **on $\{\operatorname{Re}s\ge0\}$** — and the zeros $-2,-3,\dots$ lie in the
**left** half-plane, where $\sum|a_k|k^{|\sigma|}$ gives no bound (and, for the
superpolynomial class, only per-strip bounds $M(R)$ that grow with $R$).

So **no reading makes Step 2 and Step 3 simultaneously true**: the ℓ¹ mechanism
bounds one half-plane while the constrained zeros live in the other. The claimed
mechanism — "bounded on the left half-plane, vanishes at $-2,-3,-4,\dots$" — is
not instantiated by any function attached to the problem, and cannot be repaired
by rewording.

Diagnosis of what the proof *does* prove: a chimera. Take as hypotheses
(i) $\sum a_kk^2$ converges (⇒ ℓ¹, Step 1 ✓) **and** (ii) $\sum a_kk^{-n}=\delta_{n,1}$
for all $n\ge1$ (negative moments). Then $F(z)=\sum a_kk^z$ is bounded on $\mathbb H$
and vanishes at $-n$, $n\ge2$, with $F(-1)=1$; Lemma A.2 gives $F\equiv0$ on
$\mathbb H$, contradicting $F(-1)=1$ (with $-1$ interior to $\mathbb H$). That is a
valid theorem about the **sign-flipped constraint set** — which no version of
Problem 2.5 imposes. Additional defect even there: Step 4's *"by the identity
theorem $F\equiv0$ on $\mathbb C$"* is unjustified ($F$ is not defined by the
series for $\operatorname{Re}z>0$) and unnecessary (the contradiction is already
$F(-1)=1\ne0$ with $-1\in\mathbb H$).

Corrected statement of what the mechanism yields (for the writer, if kept at all):

> **Theorem A′ (chimera; true, but not about Problem 2.5).** There is no sequence
> $(a_k)$ such that $\sum_ka_kk^2$ converges and $\sum_ka_kk^{-n}=\delta_{n,1}$
> for every $n\ge1$. *Proof:* Steps 1–2 of proof.md as written; the constraints
> give $F(-n)=\delta_{n,1}$ for $F(z)=\sum a_kk^z$; Lemma A.2 forces $F\equiv0$ on
> $\mathbb H$, hence $F(-1)=\sum a_k/k=0$, contradicting $F(-1)=1$. ∎
> (Delete the identity-theorem sentence. Theorem A′ says nothing about the
> hierarchy problem, whose moments sit at positive indices.)

Also note for the superpolynomial class specifically: even "entire $D$ with
$|D|\le M(R)$ on each strip $\{\operatorname{Re}s\ge-R\}$ + zeros at $-2,-3,\dots$"
admits nonzero interpolants — e.g. $D(s)=1/\Gamma(s+2)$ is entire, bounded on
every such strip, satisfies $D(-1)=1$ and $D(-n)=0$ for $n\ge2$. So no
strip/vertical-line boundedness uniqueness can ever close the superpolynomial
problem; any valid proof must engage the Dirichlet-coefficient structure
(σ→+∞ coefficient-uniqueness), which proof.md never does.

## 4. Corollary A.3 is FALSE — explicit counterexample (new referee result)

**Corollary A.3 claims:** $a\in\ell^1$ with $\sum_ka_kk^n=0$ for every $n\ge1$
(resp. $n\ge2$) ⇒ $a\equiv0$. **Refuted:**

Let $Q(w):=\exp\!\bigl(-(1-w)^{-1/2}\bigr)=\sum_{k\ge0}q_k w^k$ and $c_k:=q_k$,
$k\ge1$. Facts (each elementary; verified below):
1. $Q$ is holomorphic on $|w|<1$ ($1-w$ stays in $\{\operatorname{Re}>0\}$, where
   $z^{-1/2}$ is holomorphic), $|Q|<1$ there, and $Q$ extends continuously to the
   closed disk with $Q(1)=0$.
2. The boundary function $\theta\mapsto Q(e^{i\theta})$ is $C^\infty$ on the
   circle and flat at $\theta=0$: for $\theta\in(0,2\pi)$,
   $\operatorname{Re}(1-e^{i\theta})^{-1/2}=(2\sin\frac\theta2)^{-1/2}
   \cos(\frac\theta4-\frac\pi4)$ with $\cos(\frac\theta4-\frac\pi4)\ge\frac{\sqrt2}2$,
   so $|Q(e^{i\theta})|\le\exp(-\tfrac{\sqrt2}{2}(2\sin\frac\theta2)^{-1/2})$
   decays faster than any power of $|\theta|$, and every $\theta$-derivative is a
   polynomial in $\theta^{-1}$ times this exponential. Hence $q\in s$ (rapid
   decay): $\sum_{k\ge0}|q_k|k^R<\infty$ for every $R\ge0$.
3. Radial flatness: for every $n\ge0$, $(w\partial_w)^nQ(r)\to0$ as $r\to1^-$
   (each $(w\partial_w)^nQ$ is a finite sum of terms $C(1-w)^{-m}Q(w)$, and the
   exponential kills every power).
4. For $0<r<1$: $(w\partial_w)^nQ(r)=\sum_{k\ge0}q_kk^nr^k$ exactly, and
   $\sum q_kk^nw^k$ converges uniformly on $|w|\le1$ (Weierstrass, from 2), so
   letting $r\to1^-$: $\sum_{k\ge0}q_kk^n=0$ for **every** $n\ge0$.

Consequently $c=(q_1,q_2,\dots)$ satisfies: $\sum|c_k|<\infty$ (ℓ¹ ✓, indeed
superpolynomial decay), $\sum_{k\ge1}c_kk^n=0$ for every $n\ge1$ with each series
**absolutely** convergent, and $c\not\equiv0$ ($q_1=Q'(0)=-\tfrac{e^{-1}}2\ne0$).
This contradicts Corollary A.3 in both variants, Prop 3c.2's "$T|_{\ell^1}$ is
injective", and Prop 3d.3 ("homogeneous subsystem $n\ge2$ + ℓ¹ forces $a\equiv0$").

Numerical confirmation (referee's own `python -I` run):
$q_1=-0.18393972058572117=-e^{-1}/2$ exactly; $(w\partial_w)^nQ(r)$ at
$r=1-10^{-4}$ equals $-1.86\cdot10^{-38},\ 9.0\cdot10^{-33},\ -4.2\cdot10^{-27},\
1.9\cdot10^{-21}$ for $n=1..4$ (flatness); partial sums
$\sum_{k\le1200}q_kk^nr^k$ at $r=0.9$ match the closed forms
$(-0.602355,\ -0.162486)$ to 6 decimals.

**Corollary A.4** ("conditional versions closed") rests entirely on Theorem A and
is unsupported. The only surviving related statement is the reduction itself
(finding 1) plus Prop 2.4's genuinely different exponential-decay argument
(hierarchy Prop 2.4, already verified in round42).

## 5. Action 1 exact computations — ALL PASS (independently re-derived)

`verify_round96.py` re-run with `python -I`: output identical to
`verification-output.txt`; all seven sections PASS; `fractions.Fraction`
throughout, zero floats (ln/γ enter only via hand-proved inequalities).
Independent exact re-derivation by the referee:
- Weight convention consistent: proof.md Prop 2.4 defines
  $V_R(N):=\sum_k|a_k^{(N)}|k^R=\sum_{k=1}^N\binom Nkk^{R-1}$ (since
  $|a_k^{(N)}|=\binom Nk/k$). Hence $V_1^{(N)}=\sum_k\binom Nk=2^N-1$ (binomial
  theorem) and $V_2^{(N)}=\sum_k\binom Nkk=N\,2^{N-1}$ — both re-verified exactly
  for $N\in\{1,2,3,5,8,10\}$; $R=2$ ratio exactly 1 ∀N and $R=3$ ratio exactly
  $1+1/N$ (via $E[X^2]=N(N+1)/4$); $V_0=\sum_{j\le N}(2^j-1)/j$ re-proved via
  $(1+x)^N-1=\sum_j[(1+x)^j-(1+x)^{j-1}]$.
- Truncation profile (Prop 2.1): re-derived; the $n=1$ case needs the $k=0$
  convention $0^0=1$ and comes out $1$ correctly; $g_N(N+1)=(-1)^{N+1}N!$ ✓.
- $e^{-ck}$ rate: $W_x(N)=\int_0^x\frac{(1+t)^N-1}t\,dt\sim\frac{(1+x)^{N+1}}{Nx}$
  (one-term Laplace at $t=x$; error $O(\ln N/N)$), rate $\ln(1+e^{-c})>0$ ∀
  finite $c$ ✓; ratios $W_xNx/(1+x)^{N+1}$ trending to 1 confirmed at
  $x\in\{\tfrac14,\tfrac12,\tfrac34\}$, $N\le40$.
- $e^{-c\sqrt k}$ rate: central-term lower bound
  $\ge c_1 2^Ne^{-c\sqrt{N/2}}/N^{3/2}$ and Gaussian/Chernoff upper bound give
  $\lim\ln W/N=\ln2$ ✓.
- Prop 2.7: hypothesis is $w:\mathbb N_{\ge1}\to[0,\infty)$, $w\not\equiv0$; the
  single-coordinate bound $\ge w(k_0)\binom N{k_0}/k_0\sim w(k_0)N^{k_0}/(k_0\,k_0!)$
  makes the proof complete for exactly that class, and the proposition is honestly
  scoped to the truncation family. No defect.
- Prop 2.8 identities ($S_N(x)=H_N+\ln x+R_N$, $0\le R_N\le\frac{(1-x)^{N+1}}{x(N+1)}$,
  $S_N(1)=H_N$, $S_N(1/2)=H_N-\sum_{j\le N}2^{-j}/j$) re-proved ✓.
- Prop 2.9/2.10: $\Gamma$-integral derivation correct; model
  $(\ln N)^{s+1}/\Gamma(s+2)$ consistent ($w=s+1$ case of
  $\sum(-1)^{k+1}\binom Nkk^{-w}\sim(\ln N)^w/\Gamma(w+1)$); spot-checked
  $F_2(1)=7/4=(H_2^2+H_2^{(2)})/2$ ✓; Dirichlet-coefficient uniqueness argument
  (σ→+∞) correct.

Caveat: Action 1's *verdict paragraph* ("consistent with Theorem A… no
regularization limit survives… §1 explains why none can") borrows the broken
Theorem A. The truncation analysis itself stands; the framing must go.

## 6. Action 2a Carlson annotation — correct and present

Counterexample verified: $g(z)=e^{z^2}\sin(\pi z)$ is entire, vanishes on all of
$\mathbb Z_+$, and $|g(iy)|=e^{-y^2}|\sinh\pi y|\sim\tfrac12e^{-y^2+\pi|y|}$ —
bounded on the imaginary axis (max $\approx\tfrac12e^{\pi^2/4}$ at $|y|=\pi/2$,
decaying to 0), with $\limsup\ln|g(iy)|/|y|=-\infty<\pi$, yet $g\not\equiv0$.
So the literal quoted dichotomy (no interior growth class) is false; the
annotation is mandatory and **is present** in sources/carlson-theorem.md. The
claimed internal machinery exists in the raw source: `\label{trefined}` carries
"of (at most) exponential type in the open right half plane"; the
Luzin–Privalov derivation sits at source lines ≈289–295; theorem numbering
(\numberwithin{theorem}{subsection}) makes the quoted statement Theorem 1.1.1 and
the refined one 1.1.2 — the annotation's references are accurate. (Authorship of
the file's header is wrong — finding 9.)

## 7. Actions 2b / 2c / 2d

- **2b.** Prop 3b.1 (per-line bounds $M(\sigma)$, valid for the superpolynomial
  class) and Prop 3b.2 (strip-PL vacuity: the pointwise bound $|F|\le
  M(\operatorname{Re}z)$ beats any log-convex interpolation) are correct.
  Prop 3b.3 correctly diagnoses the missing right-half-plane interior growth
  control — but its closing move ("shifting to the LEFT half-plane … closes the
  problem" via Lemma A.2) inherits the fatal finding 3. Symmetry/sign remarks
  moot — fine.
- **2c.** Prop 3c.1 correct (columns $u_k=(k^n)_{n\ge1}$ independent; Vandermonde
  $\det[k^n]_{n,k=1..N}=N!\prod_{i<j}(j-i)$ with exact values
  $1,2,12,288,34560,24\,883\,200$ re-verified; continuous functionals on
  $\mathbb C^{\mathbb N}$ are finitely supported ⇒ density). **Circularity
  check:** Prop 3c.2 explicitly cites Theorem A for $(1,0,0,\dots)\notin T(s)$ —
  honestly derivative, stated as such — but it falls with A; its injectivity half
  is false independently (finding 4). The Ehrenpreis–Malgrange skip is properly
  disclosed.
- **2d.** Prop 3d.1 correct: for $a\in\ell^1$ and every polynomial $p$,
  $\sum_ka_kp(k)=p'(0)+\lambda p(0)$ with $\lambda=F_1(0)=\sum a_k$ (expansion in
  monomials; all series converge). Prop 3d.2 (no polynomial localizes ⇒ no
  algebraic obstruction; one free parameter λ) correct. **Prop 3d.3 is false**
  (counterexample of finding 4 satisfies the $n\ge2$ homogeneous subsystem with
  $c\not\equiv0$).

## 8. Sharpened residue (Abel version) — formulation precise, correctly out of reach

$A(t)=\sum a_kt^k$ on $[0,1)$, $(t\partial_t)^nA(t)\to\delta_{n,1}$ as $t\to1^-$:
well-posed, and Theorem A genuinely does not reach it — Abel summability assumes
no classical convergence of any $\sum a_kk^n$, so Step 1 (ℓ¹) never fires and
$|F_1|$ on the left half-plane is uncontrolled ($a_k$ may grow
subexponentially). Equivalent boundary-jet formulation (referee's derivation):
the constraints ⇔ the formal boundary Taylor series of $G(w)=\sum a_kw^k$ at
$w=1$ equals $\lambda+\log w$, i.e. $G-\lambda-\Log w$ has all radial jets zero
at the boundary point 1 — with $G\in$ Wiener algebra, $G(0)=0$. This section
stands (its premise "Theorem A proved" does not).

## 9. Fetch-gate compliance — quotes verbatim; TWO author misattributions

All three IDs real and quotable; quotes diffed against the raw e-prints:
- Carlson: quote matches `raw/carlson-ext-src/CarlsonRefined.tex` lines 64–80
  verbatim; paper contains the theorem; abs page confirms title "A Refinement of
  Carlson's Theorem", v1 2021-08-29.
- PL: quote matches `raw/pl-src/main.tex` lines 106–130 verbatim (attributed
  in-paper to Rademacher, as the note says); abs page confirms title "A Note on
  the Phragmén–Lindelöf Theorem".
- Müntz: quote matches `raw/muntz-src/SATPAPERFINAL.tex` ≈ lines 276–290;
  author J. M. Almira correctly stated.

**Misattribution 1 (carlson-theorem.md):** file credits *"M. Mitkovski,
A. Poltoratski"*. Actual: **Armen Vagharshakyan, sole author** (abs page v1 and
the e-print's `\author{Armen Vagharshakyan}` block). Exact replacement:
`— Armen Vagharshakyan, "A Refinement of Carlson's Theorem" (arXiv:2108.12846v1, 2021; sole author per abs page and e-print \author block).`

**Misattribution 2 (phragmen-lindelof.md):** file credits *"A. Fiori, N. Gafni,
A. Simoni"*. Actual: **Andrew Fiori, sole author** across v1–v3 (abs pages for
v1 and v3; raw `main.tex` line 72: `\author[A. Fiori]{Andrew Fiori}`). Exact
replacement: `— Andrew Fiori (sole author, v1–v3), "A Note on the Phragmén–Lindelöf Theorem" (arXiv:2502.13282, v1 2025-02-18, v3 2026-01-06; the fetched e-print is v3, not v1 as stated).`

Minor: the PL note's "(v1)" label is wrong (raw file dates 2026-01-07 match v3);
the claim "published J. Number Theory … ScienceDirect S0022247X26000168" is
unverified — drop or confirm. The Carlson note's page/line references
(bibitem[C] line ≈331, Exp classes, Theorem 1.1.2, Luzin–Privalov 228–295) all
check out.

## 10. Ledger fit — NOTHING in the paper §2.5 becomes obsolete

Since the closure fails, `docs/papers/detector-resolution-hierarchy.md` §2.5
stays verbatim: Proposition 2.4, the Vandermonde/truncation remarks, and the
sentence "We record that the problem is open" all remain correct. The writer must
NOT mark Problem 2.5 closed, must not cite "Theorem A", and should treat round96
as a rejected attempt. If a provenance note is added, suggested wording:

> *Round 96 claimed a closure via a left-half-plane Blaschke/Jensen argument;
> the round96 audit rejected it (the ℓ¹ bound and the constrained zero set lie in
> opposite half-planes for every function attached to the problem; the claimed
> Corollary A.3 is refuted by an explicit counterexample). Problem 2.5 remains open.*

Surviving round96 material worth P-numbers (orchestrator assigns; P242 is
reserved by round 94, new numbers P243+): (i) Step-1 reduction lemma
(one convergent moment at n=2 ⇒ ℓ¹); (ii) Lemma A.1 (with the audit's two-line
repair) and Lemma A.2 as a standalone half-plane uniqueness lemma; (iii) Action-1
Props 2.1–2.10 (truncation profile, blow-up, weighted rates ln 2 /
ln(1+e^{−c}) / ln 2, Prop 2.7 universality, smoothing asymptotics); (iv) **new
negative result: the moment map on the rapid-decay/ℓ¹ class is not injective**
(counterexample §4) — this kills the injectivity hopes and shows the homogeneous
system has nontrivial superpolynomially-decaying solutions; (v) the Carlson
annotation Prop 3a.1; (vi) Prop 3c.1 density + Prop 3d.1/3d.2.

## 11. Scope honesty — moot but noted

Had Theorem A been true, its scope statements were correctly limited (no claims
about Abel variants, μ-positive measures, or twin-prime content; the Abel
residue was explicitly left open). The overclaim is the headline "CLOSED" itself,
plus the false Corollary A.3 / Prop 3c.2-injectivity / Prop 3d.3, plus summary.md
lines 1–3 which propagate the broken mechanism ("zeros at −2,−3,−4,… ⇒ F≡0 ⇒
F(−1)=0≠1").

## 12. Required corrections (summary)

1. Withdraw Theorem A as a statement about Problem 2.5; either delete it or
   restate as Theorem A′ (chimera, finding 3) with the identity-theorem sentence
   deleted and an explicit disclaimer that it does not touch the hierarchy
   problem.
2. Retract Corollary A.3, Prop 3c.2's injectivity clause, Prop 3d.3, and
   Corollary A.4; replace with the referee counterexample (finding 4) if a
   proposition on non-injectivity is wanted.
3. Repair Lemma A.1 (two edits, finding 2); keep Lemma A.2 with an explicit
   "not applicable to Problem 2.5" remark (or keep it purely as a cited lemma
   with scope note).
4. Fix the two source-file author lines (finding 9); relabel PL raw as v3;
   drop the unverified JNT/ScienceDirect claim.
5. Adjust summary.md items 1–3 and the §2 verdict-table rows that cite
   Theorem A / Corollary A.3 / Prop 3d.3.
6. Strip "consistent with Theorem A" framing from Action 1 and Action 2b/2c.

---

## Ledger-facing paragraph (for the writer)

> Round 96 (pure theory) claimed to close hierarchy Problem 2.5 /
> round42 §2.3(b) with answer NO via a left-half-plane Blaschke–Jensen
> uniqueness argument (locally numbered Theorem A, Lemmas A.1/A.2,
> Corollaries A.3/A.4). The independent audit REJECTS the claim. The proof's
> Step 2 (ℓ¹ ⇒ boundedness of $F(z)=\sum a_kk^z$ on $\{\operatorname{Re}z<0\}$)
> and Step 3 (constraints ⇒ zeros at $-2,-3,\dots$) use contradictory sign
> conventions: the constraints $\sum_ka_kk^n=\delta_{n,1}$ sit at positive $n$,
> pinning $F$ at $+2,+3,\dots$ in the half-plane where $F$ is not bounded;
> under the opposite convention $D(s)=\sum a_kk^{-s}$ the zeros exist but the
> ℓ¹ bound holds only on $\{\operatorname{Re}s\ge0\}$. No function attached to
> the problem satisfies the hypothesis of Lemma A.2; moreover $1/\Gamma(s+2)$
> shows the zero pattern is realizable by an entire function bounded on every
> vertical strip. The audit further refutes Corollary A.3 by an explicit
> counterexample — the Taylor coefficients $q_k$ ($k\ge1$) of
> $Q(w)=\exp(-(1-w)^{-1/2})$ form a nonzero ℓ¹ (indeed rapidly decaying)
> sequence with $\sum_{k\ge1}q_kk^n=0$ for every $n\ge1$, series absolutely
> convergent — so the moment map on the ℓ¹/rapid-decay class is **not
> injective** and the homogeneous system has nontrivial superpolynomially
> decaying solutions. What survives from round 96: the Step-1 reduction
> (convergence of $\sum a_kk^2$ alone ⇒ ℓ¹), Lemma A.1 (repaired) and Lemma A.2
> as standalone self-contained lemmas, the Action-1 truncation analysis
> (profile $g_N(n)=\delta_{n,1}$ for $n\le N$, $g_N(N+1)=(-1)^{N+1}N!$;
> weighted-variation rates $V_R(N)=2^N(N/2)^{R-1}(1+o(1))$ with exact
> $V_1=2^N-1$, $V_2=N2^{N-1}$; $e^{-ck}$-weight rate $\ln(1+e^{-c})$;
> $e^{-c\sqrt k}$-weight rate $\ln2$; Prop 2.7 no-nonzero-weight universality;
> smoothing asymptotics $S_N(x)=\ln N+\gamma+\ln x+o(1)$,
> $F_N(s)\sim(\ln N)^{s+1}/\Gamma(s+2)$; normalized limit $=\delta_{k,1}$
> Dirichlet series), the Carlson literal-form counterexample
> $e^{z^2}\sin(\pi z)$ with mandatory annotation, density of $T(s)$
> (Prop 3c.1), and the polynomial-functional identity
> $\sum_ka_kp(k)=p'(0)+\lambda p(0)$. The falsified items (Theorem A as claimed,
> Corollaries A.3/A.4, Prop 3c.2 injectivity, Prop 3d.3) are retracted.
> **Problem 2.5 remains open; no sentence of
> docs/papers/detector-resolution-hierarchy.md §2.5 becomes obsolete.** Source
> corrections: arXiv:2108.12846 is by Armen Vagharshakyan (sole), not
> Mitkovski–Poltoratski; arXiv:2502.13282 is by Andrew Fiori (sole, v1–v3), not
> Fiori–Gafni–Simoni. The Abel-summability residue stays open and untouched.
