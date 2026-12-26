# Round 42: three strict tools for the detector/sieve interface

> **2026-12-26 audit corrections (verifier3, `tmp/round42/verifier2/theorem-abc-audit.md`).**
> Three statements below are wrong as written and must not be cited in this form:
> (A.3) the inequality `Σ_{n≤x}w(n) ≥ #{R-rough n}` requires the hypothesis that `w`
> detects the primes on `[1,x]` (or at least `λ_1=1`); with `λ_d≡0` it is false.
> (A.4 / §1.3) the theorem covers `R ≤ √x/2`, not "below level √x"; counterexample
> `x=100, R=9.5`.
> (Remark A0) the displayed formula is wrong (`d_0≡1` makes `d_1=τ≠1`); the correct
> form is `λ(d)=a_0·1_{d=1}+Σ_k a_k d_{k−1}(d)`.
> (B.4 / Lemma B2) the statement needs **both** `n` and `n+2` to be `z`-rough;
> with only `n` rough it is false (counterexample: primes `n≤x`, `n>z`, `9∣n+2`,
> contributing `≫x/log x`). The corrected, published versions of these results are in
> `docs/papers/squarefree-collapse-layer-reduction.md`, where Lemma 2.1 and Theorem 4.1
> carry the correct hypotheses. The constants in (A.3) were independently confirmed.

**Scope.** Only `tmp/round42/sieve/` is written by this task; no `docs/`
file was touched.
No twin-prime or \(H_1\) claim is made. All statements below are proved or
explicitly labelled as classical input / numerical evidence.

The corpus already contains (read-only):

* **[Q26]** `docs/papers/quadratic-divisor-prime-detector.md`: on every layer
  \(\Omega(n)\le C\) the prime indicator equals a quadratic polynomial
  \(Q_C\) in \(d_1,\dots,d_C\), and \(Q_C=L_C M_C\) factorises as a product
  of two rational affine forms in \(d_1,\dots,d_C\);
* **[U26]** `docs/papers/unique-quadratic-prime-detector.md`: \(Q_C\) is unique
  up to scale among quadratics vanishing on the composites of the layer;
* **[AC]** `docs/papers/algebraic-complexity-divisor-detectors.md` §7: the
  Möbius–\(\omega\) square detector \(L(n)=\sum_{d\mid n}-\mu(d)\omega(d)\)
  equals \(1\) exactly on prime powers, and its *direct* truncation
  \(L_R\) satisfies \(L_R(p)=0\) for \(p>R\) (eq. (7.7)); the note explicitly
  leaves open whether "a modified truncation or a cancellation argument"
  could work;
* **Round 36 audit** (`tmp/round36/verifier2/resolution_audit.md`): the three
  gaps G1–G3 of a naive AP-Walsh reduction, including the exact constant
  discrepancy \(4e^{-2\gamma}\approx1.261\) of the naive local density for
  the rough **pair** count at \(z=\sqrt x\);
* **[F]** `docs/papers/mobius-reduction-fourfold-divisor-correlations.md`:
  the fourfold detector correlation reduces to bilinear correlations in APs;
  Walsh [W26] covers only the two-point case \(d_k(n)d_l(n+h)\).

The Round 42 audit (`tmp/round42/verifier/no-go-theorems-audit.md`) already
accepts the *algebraic* no-go theorems (candidate (a) of the request). The
present note therefore delivers candidates (b) and (c) as three strict
theorems:

1. **Theorem A (fixed-level impossibility).** *Every* Selberg-square weight
   of level \(R\le\sqrt x/2\) that detects all primes assigns value \(1\) to
   every \(R\)-rough integer, hence is not the prime indicator; its mass
   is at least \(1+\ln\frac{1-\eta}{\eta}+o(1)\) times \(\pi(x)\) for
   \(R=x^{\eta}\). This closes the
   "modified truncation" door left open in [AC] (7.7), for *all* coefficient
   choices \(\lambda_d\), not just the Möbius–\(\omega\) one.
2. **Theorem B (squarefree collapse).** On squarefree integers the detector
   correlation collapses from a **fourfold** to a **two-point** shifted
   divisor correlation with parameters \(\lambda,\mu\le C^{2}\); the
   non-squarefree part of the layer sum is \(o(x/\log^{2}x)\). Hence the
   fourfold barrier of [F] dissolves *on the layer*, and the analytic input
   that is actually needed is of Walsh's correlation type (two-point), only
   with a rough-layer restriction and absolute accuracy.
3. **Theorem C (minimal missing input).** A precise hypothesis
   \((\mathrm{MI}_{C})\) is stated; it implies the twin-prime asymptotic
   (proved); and the two natural candidate inputs — Walsh-type log-saving
   theorems and naive local-density main terms — are proved **not** to imply
   it. Moreover \((\mathrm{MI}_{C})\) is shown to be at least as strong as
   the conjecture itself, so the route cannot simplify the analytic
   difficulty; what it does simplify is the *type* of correlation required.

---

## 1. Tool A: fixed-level Selberg squares cannot be prime detectors

**Remark A0 (the formal Selberg conversion, and where it breaks).**
Every divisor function is itself a divisor sum, because
\(d_a*d_b=d_{a+b}\) (Dirichlet convolution, \(\zeta^{a}\zeta^{b}=\zeta^{a+b}\)):
\[
 d_k(n)=\sum_{d\mid n}d_{k-1}(d),\qquad d_0\equiv1 .
\]
Hence any affine form \(L(n)=a_0+\sum_{k\le C}a_kd_k(n)\) — in particular
each factor of the detector \(Q_C=L_CM_C\) of [Q26] — is a genuine Selberg
divisor sum
\[
 L(n)=\sum_{d\mid n}\lambda(d),\qquad
 \lambda(d)=a_0+\sum_{k\le C}a_k\,d_{k-1}(d),
\]
but with **infinite support** (\(d_{k-1}(d)>0\) for all \(d\) once
\(k\ge2\)). So the conversion of \(Q_C\) into Selberg shape exists at the
formal level, and its pair correlation is exactly the fourfold sum of [F].
To make it a *usable* sieve weight one must either truncate \(\lambda\) to
\(d\le R\) — which Theorem A below rules out for every \(R\le\sqrt x/2\) —
or evaluate the infinite-support correlation directly, which is the
correlation problem of Theorem C. The constant question is then precisely
condition (MI.2) of §3.1. Thus the conversion fails at the analytic level,
not the algebraic one.

### 1.1 Statement

**Theorem A.** Let \(R\ge1\) and \(x\ge 1\), and let
\[
 w(n)=\Bigl(\sum_{\substack{d\mid n\\ d\le R}}\lambda_d\Bigr)^{2},
 \qquad \lambda_d\in\mathbb C .
\]
1. If \(w(p)=1\) for at least one prime \(p>R\), then
   \[
   w(n)=1\quad\text{for every }n\text{ all of whose prime factors exceed }R.
   \tag{A.1}
   \]
   (In particular, if \(w(p)=1\) for *every* prime \(p\le x\), (A.1) holds
   for all such \(n\le x\).)
2. If \(R\le\sqrt x/2\), then \(w\) is **not** the prime indicator on
   \([1,x]\): there is a prime \(p\) with \(R<p\le\sqrt x\) (Bertrand:
   a prime in \((R,2R]\), and \(2R\le\sqrt x\)) for which
   \(w(p^{2})=1\ne0=\mathbf 1_{\{p^{2}\text{ prime}\}}\).
3. Quantitatively, if in addition the \(\lambda_d\) are **real** (so that
   \(w\ge0\) pointwise), for \(R=x^{\eta}\) with \(0<\eta<1/2\),
   \[
   \sum_{n\le x}w(n)\;\ge\;\#\{n\le x:\ P^{-}(n)>R\}
   \;\ge\;\Bigl(1+\ln\tfrac{1-\eta}{\eta}+o(1)\Bigr)\frac{x}{\log x},
   \tag{A.2}
   \]
   where the second inequality keeps only the \(\Omega\le2\) layers of the
   \(R\)-rough count.  I.e. any level-\(R\) Selberg square that detects all primes overcounts
   the prime count by the factor \(1+\ln\frac{1-\eta}{\eta}+o(1)>1\)
   (\(\ge 3.197\) at \(\eta=0.1\), \(\ge1.405\) at \(\eta=0.4\)).

### 1.2 Proof

(1) If all prime factors of \(n\) exceed \(R\), then every divisor \(d\mid n\)
with \(d\le R\) is \(d=1\): any nontrivial divisor is a product of primes
\(>R\) and hence \(>R\). Thus \(\sum_{d\mid n,\,d\le R}\lambda_d=\lambda_1\)
and \(w(n)=\lambda_1^{2}\). The hypothesis supplies a prime \(p>R\); for
that \(p\) the same divisor argument gives \(w(p)=\lambda_1^{2}=1\).

(2) Take the prime \(p\in(R,2R]\subseteq(R,\sqrt x]\) from Bertrand's
postulate (for \(R=1\) take \(p=2\)). Then \(p>R\), so by (1)
\(w(p^{2})=1\), while \(p^{2}\) is composite. ∎

(3) For real \(\lambda_d\) one has \(w(n)=(\sum\lambda_d)^2\ge0\) for every
\(n\), and by (1) \(w=1\) on every \(R\)-rough integer, so the sum is at
least the \(R\)-rough count. Split that count by \(\Omega\); its
\(\Omega=1\) and \(\Omega=2\) layers are disjoint and nonnegative, so the
total is at least their sum. The \(\Omega=1\) layer is \(\pi(x)-\pi(R)\),
and the \(\Omega=2\) layer is the number
\[
 T(x,\eta):=\#\{n\le x:\ n=pq,\ p\le q\ \text{primes},\ p,q>x^{\eta}\}.
\]
**Lemma A1 (semiprime layer).**
\(T(x,\eta)=\bigl(\ln\frac{1-\eta}{\eta}+o(1)\bigr)x/\log x\) for fixed
\(0<\eta<1/2\).

*Proof.* Write
\[
 T=\sum_{x^{\eta}<p\le\sqrt x}\Bigl(\pi(x/p)-\pi(p)+1\Bigr)
   =S_{1}-S_{2}+\pi(\sqrt x)-\pi(x^{\eta}).
\]
By the prime number theorem, uniformly for \(t\le\sqrt x\)
(\(\log(x/t)\ge\frac12\log x\)),
\(\pi(x/t)=\frac{x}{t\log(x/t)}\bigl(1+O(1/\log x)\bigr)\), and partial
summation over the primes \(p\) gives
\[
 S_{1}=\int_{x^{\eta}}^{\sqrt x}\frac{x}{t\log(x/t)}\,\frac{dt}{\log t}\,(1+o(1))
 =\Bigl(\ln\tfrac{1-\eta}{\eta}+o(1)\Bigr)\frac{x}{\log x},
\]
after \(t=x^{u}\), since
\(\int_{\eta}^{1/2}\frac{du}{u(1-u)}=\ln\frac{1-\eta}{\eta}\).
Also \(S_{2}\le\sum_{p\le\sqrt x}\pi(p)
=\pi(\sqrt x)\bigl(\pi(\sqrt x)+1\bigr)/2=O(x/\log^{2}x)=o(x/\log x)\)
(counting pairs \(q\le p\)), and
\(\pi(\sqrt x)-\pi(x^{\eta})=o(x/\log x)\). ∎

Adding \(\pi(x)-\pi(R)=(1+o(1))x/\log x\) to Lemma A1 yields (A.2). ∎

### 1.3 What Theorem A does and does not settle

* **It closes the open door in [AC].** [AC] (7.7) shows only that the
  *specific* Möbius–\(\omega\) truncation misses large primes
  (\(L_R(p)=0\) for \(p>R\)). Theorem A(2) shows that **no** choice of
  coefficients \(\lambda_d\) can fix this below level \(\sqrt x\): any
  modified truncation that does detect all primes is forced to value \(1\)
  on \(p^{2}\), and on *all* \(R\)-rough integers (A.1).
* **It quantifies the constant cost.** The mass overcount in (A.2) carries
  an explicit constant; numerically (check in `semiprime_check.py`) the raw counts
  are

  | \(x\) | \(\eta\) | \(T(x,\eta)\) exact | \(\ln\frac{1-\eta}{\eta}\,x/\log x\) | ratio |
  |---:|---:|---:|---:|---:|
  | \(10^{6}\) | 0.1 | 139 833 | 159 040 | 0.879 |
  | \(10^{7}\) | 0.1 | 1 167 762 | 1 363 204 | 0.857 |
  | \(10^{6}\) | 0.3 | 52 743 | 61 329 | 0.860 |
  | \(10^{7}\) | 0.3 | 478 728 | 525 681 | 0.911 |

  (two independent exact computations agree at \(x=10^{6},\eta=0.1\):
  direct pair count \(=139\,833\), and
  \(S_1-S_2+\#\{p\}=153\,860-14\,193+166=139\,833\)). The finite-\(x\)
  deficit is explained term by term: the subtraction
  \(S_{2}\approx\pi(\sqrt x)^{2}/2\) alone is \(-8.9\%\) at \(x=10^{6}\),
  and the remainder is the oscillatory PNT density error in
  \(\sum_p f(p)\). The \(o(1)\) in Lemma A1 is proved, not fitted.
* **Honest boundary.** The rigorous obstruction is on the *prime-counting /
  detector* side. In the **twin** direction the forced identity (A.1) gives
  only
  \(\sum_{n\le x}w(n)w(n+2)\ge\#\{n:\,n,n+2\ R\text{-rough}\}
  \ge \pi_2(x)-O(R)\), which is consistent with \(\pi_2\) and yields no
  contradiction: pinning down the *composite* rough-pair count at constant
  precision is a twin-prime-strength problem. So Theorem A is a strict
  impossibility for bounded-level detector weights, not a refutation of
  upper-bound sieves (those live at the parity-barrier constants).
* **The boundary \(R=\sqrt x\)** is exactly where the obstruction vanishes:
  the \(R\)-rough set becomes \(\{1\}\cup\{\text{primes}\}\), with no
  composite forced to \(1\). But \(R=\sqrt x\) is the sieve level
  \(s=\log D/\log z=2\) boundary recorded as defect E1 of the Round 36
  audit, where the fundamental lemma gives no saving. For \(R>\sqrt x\) the
  argument of (A.2) is void (semiprimes then have all divisors \(\le R\)).

---

## 2. Tool B: the squarefree collapse — fourfold becomes two-point

### 2.1 The collapse lemma

**Lemma B1 (collapse).** Let \(Q\) be any polynomial in
\(d_1,\dots,d_m\) of total degree \(\Delta\), with expansion
\(Q=\sum_{|\alpha|\le\Delta}c_{\alpha}\prod_k d_k^{\alpha_k}\). On
squarefree \(n\) with \(r=\Omega(n)\),
\[
 Q(n)=\sum_{\lambda\in\Lambda}c'_{\lambda}\,\lambda^{r}
     =\sum_{\lambda\in\Lambda}c'_{\lambda}\,d_{\lambda}(n),
 \qquad
 \Lambda=\Bigl\{\prod_k k^{\alpha_k}:|\alpha|\le\Delta\Bigr\}
 \subseteq\{1,\dots,m^{\Delta}\},
 \tag{B.1}
\]
where \(c'_\lambda=\sum_{\alpha:\lambda_\alpha=\lambda}c_\alpha\).
Consequently
\[
 Q(n)Q(n+2)=\sum_{\lambda,\mu\in\Lambda}c'_{\lambda}c'_{\mu}\,
 d_{\lambda}(n)\,d_{\mu}(n+2)
 \qquad(n,n+2\ \text{squarefree}),
 \tag{B.2}
\]
a **two-point** shifted correlation; and for two divisor functions at the
same argument the collapse reads
\[
 d_{k_1}(n)d_{k_2}(n)=d_{k_1k_2}(n)\qquad(n\ \text{squarefree}).
 \tag{B.3}
\]

*Proof.* For squarefree \(n=\prod_{i\le r}p_i\), multiplicativity gives
\(d_k(n)=\prod_i d_k(p_i)=k^{r}\). Hence
\(\prod_k d_k(n)^{\alpha_k}=\prod_k k^{\alpha_k r}=\lambda^{r}\) with
\(\lambda=\prod_k k^{\alpha_k}\); grouping equal \(\lambda\)'s gives
(B.1). Multiplying the two expansions at \(n\) and \(n+2\) gives (B.2), and
(B.3) is the case \(k_1k_2\) of the same identity. ∎

For the corpus detector \(Q_C\) (quadratic in \(d_1,\dots,d_C\), [Q26]):
\(\Lambda_C=\{k,l,kl,k^{2}:k,l\le C\}\subseteq\{1,\dots,C^{2}\}\); for
\(C=3\), \(\Lambda_{3}=\{1,2,3,4,6,9\}\) — **at most \(|\Lambda_C|^{2}
\le C^{4}\) two-point correlations**, 36 for \(C=3\).

### 2.2 The non-squarefree part is negligible

**Lemma B2.** Fix \(k_1,k_2,l_1,l_2\ge1\) and \(\alpha>0\), \(z=x^{\alpha}\).
Then
\[
 \sum_{\substack{n\le x:\ (n,P(z))=1\\ n\ \text{or}\ n+2\ \text{not squarefree}}}
 d_{k_1}(n)d_{k_2}(n)d_{l_1}(n+2)d_{l_2}(n+2)
 \ \ll_{k_i,\alpha}\ x^{1-\alpha+o(1)}=o\Bigl(\frac{x}{\log^{2}x}\Bigr).
 \tag{B.4}
\]

*Proof.* First, \(\max_{M\le x+2}d_{l}(M)\le x^{o(1)}\) for fixed \(l\).
Consider \(p^{2}\mid n\) with \(p>z\) (roughness excludes \(p\le z\)).
If \(p\nmid m\) then \(d_k(p^{2}m)=d_k(p^{2})d_k(m)\le\binom{k+1}{2}d_k(m)\);
if \(p\mid m\), write \(n=p^{2+b}m'\) with \(p\nmid m'\), and
\(d_k(p^{2+b})=\binom{2+b+k-1}{k-1}\ll_k(\log x)^{k-1}\). With the classical
first-moment bound \(\sum_{m\le y}d_{k_1}(m)d_{k_2}(m)\ll y(\log y)^{k_1+k_2-2}\),
\[
 \sum_{\substack{n\le x\\ p^{2}\mid n}}d_{k_1}(n)d_{k_2}(n)
 \ \ll\ (\log x)^{O(1)}\,\frac{x}{p^{2}}(\log x)^{k_1+k_2-2}.
\]
Summing over \(p>z\) uses \(\sum_{p>z}p^{-2}\ll 1/(z\log z)\ll x^{-\alpha}\),
giving \(x^{1-\alpha+o(1)}\); multiplied by the \(x^{o(1)}\) bound on the
\(n+2\) side this is (B.4). The case \(p^{2}\mid(n+2)\) is symmetric:
apply the multiplicativity argument to the \(n+2\) side (where the number
is divisible by \(p^{2}\)) and the \(x^{o(1)}\) bound to the \(n\) side. ∎

### 2.3 The detector reduction

**Theorem B3 (exact layer reduction).** Fix \(C\ge2\), \(z=x^{1/C}\), and
let \(Q_C\) be the quadratic detector of [Q26] on \(\Omega\le C\). Then
\[
 \pi_2(x)=\sum_{\lambda,\mu\in\Lambda_C}c'_{\lambda}c'_{\mu}\,
 M^{(z)}_{\lambda,\mu}(x)\;+\;o\Bigl(\frac{x}{\log^{2}x}\Bigr),
 \tag{B.5}
\]
where
\[
 M^{(z)}_{\lambda,\mu}(x):=
 \sum_{\substack{n\le x-2:\ (n(n+2),P(z))=1\\ n,\,n+2\ \text{squarefree}}}
 d_{\lambda}(n)\,d_{\mu}(n+2),
 \tag{B.6}
\]
and \(\Lambda_C\subseteq\{1,\dots,C^{2}\}\) is from Lemma B1. For \(C=3\)
this is a finite list of at most \(36\) **two-point** rough-layer
correlations.

*Proof.*
(i) *Layer validity.* If \(n\le x\) has all prime factors
\(\ge x^{1/C}\), then \(x\ge n\ge x^{\Omega(n)/C}\), so
\(\Omega(n)\le C\); hence \(Q_C(n)=\mathbf 1_{\{n\text{ prime}\}}\) on the
whole \(z\)-rough layer, for \(n\) and \(n+2\) alike.
(ii) *Exact detector identity.* Therefore
\[
 \sum_{\substack{n\le x-2:\ (n(n+2),P(z))=1\\ n,n+2\ \mathrm{sf}}}
 Q_C(n)Q_C(n+2)=\#\{n:\,n,n+2\ \text{prime},\ \min(n,n+2)>z\}.
\]
A twin pair is excluded only when \(\min(n,n+2)\le z\), i.e. \(n\le z\);
there are \(O(z)=O(x^{1/C})=o(x/\log^{2}x)\) such pairs, so the right side
is \(\pi_2(x)+o(x/\log^{2}x)\). (The single term \(n=1\) in the left sum
contributes \(Q_C(1)Q_C(3)=O(1)\), absorbed in the error; [Q26] defines
\(Q_C\) for \(n\ge2\).)
(iii) *Split off the non-squarefree part* using Lemma B2: expanding
\(Q_C(n)Q_C(n+2)\) into its \(\bigl(\frac{(C+1)(C+2)}{2}\bigr)^{2}\)
product terms (at most two divisor functions per argument; shorter terms
are padded with \(d_1\equiv1\)) and applying (B.4) to each costs
\(o(x/\log^{2}x)\) in total (fixed finite sum).
(iv) *Collapse* the remaining squarefree layer sum by Lemma B1, which turns
\(\sum Q_C(n)Q_C(n+2)\) into \(\sum_{\lambda,\mu}c'_\lambda c'_\mu
M^{(z)}_{\lambda,\mu}\). ∎

### 2.4 Why this is a genuine simplification

The fourfold object \(d_{k_1}(n)d_{k_2}(n)d_{l_1}(n+2)d_{l_2}(n+2)\) of [F]
is outside Walsh's bilinear theorem [W26]. Theorem B3 shows that, **for the
detector application**, the fourfold structure is an artefact of expanding
off the squarefree layer:

* on the layer, (B.2)–(B.3) reduce it to two-point correlations
  \(d_\lambda(n)d_\mu(n+2)\) with \(\lambda,\mu\le C^{2}\) — exactly Walsh's
  correlation *type*;
* off the layer it is \(o(x/\log^{2}x)\) by Lemma B2.

So the analytic input that is genuinely needed is **not** the
AP-bilinear fourfold theorem of [F], but a **rough-layer two-point
correlation theorem with absolute accuracy**. That is Theorem C's target.

---

## 3. Tool C: the minimal missing input, and why the natural candidates fail

### 3.1 The input

**Hypothesis \((\mathrm{MI}_{C})\)** (with \(C\), \(z=x^{1/C}\),
\(\Lambda_C\) as in Theorem B3):

1. there are **explicit** main terms \(M^{*}_{\lambda,\mu}(x)\) such that
   \[
   M^{(z)}_{\lambda,\mu}(x)=M^{*}_{\lambda,\mu}(x)
      +o\Bigl(\frac{x}{\log^{2}x}\Bigr)
   \quad\text{for every }\lambda,\mu\in\Lambda_C ;
   \tag{MI.1}
   \]
2. the finite explicit combination satisfies
   \[
   \sum_{\lambda,\mu\in\Lambda_C}c'_{\lambda}c'_{\mu}M^{*}_{\lambda,\mu}(x)
      =C_{2}\frac{x}{\log^{2}x}+o\Bigl(\frac{x}{\log^{2}x}\Bigr),
   \tag{MI.2}
   \]
   where \(C_2=\prod_p(1-2/p)(1-1/p)^{-2}\).

**Theorem C1 (implication).** \((\mathrm{MI}_{C})\)\(\Rightarrow\)
\(\pi_2(x)\sim C_2 x/\log^{2}x\).

*Proof.* By Theorem B3,
\(\pi_2(x)=\sum c'_\lambda c'_\mu M^{(z)}_{\lambda,\mu}
+o(x/\log^{2}x)\). Substitute (MI.1): the error is a finite sum of
\(o(x/\log^{2}x)\) terms, hence \(o(x/\log^{2}x)\). Apply (MI.2). ∎

### 3.2 The natural candidates do **not** imply \((\mathrm{MI}_{C})\)

**(N1) Walsh-type log-saving does not suffice — two independent failures.**
Suppose an input gives, for the *unrestricted* sums,
\[
 \sum_{n\le x}d_{\lambda}(n)d_{\mu}(n+2)
 =M^{\mathrm{unr}*}_{\lambda,\mu}(x)
  +O\bigl(x(\log x)^{\lambda+\mu-2-\delta}\bigr).
 \tag{N1.1}
\]
*Failure (layer).* \((\mathrm{MI}_{C})\) concerns the **rough** sum (B.6);
(N1.1) does not restrict to \(z\)-rough, squarefree \(n\). Performing that
restriction by the naive local density is provably wrong at constant size:
the Round 36 audit computes exactly that at \(z=\sqrt x\),
\(\#\{n\le x:\,n,n+2\ z\text{-rough}\}=\pi_2(x)+O(\sqrt x)\) whereas the
density product is \(4e^{-2\gamma}\approx1.261\) times the twin constant —
a *constant*-factor error on a main term of size \(x/\log^{2}x\) is
\(\gg o(x/\log^{2}x)\). So the layer step cannot be supplied by densities;
it needs genuine rough-layer correlation asymptotics.
*Failure (accuracy).* Even granting the layer, (N1.1)'s error is
\(o(x/\log^{2}x)\) only if
\[
 \lambda+\mu-2-\delta<-2,\qquad\text{i.e.}\qquad \delta>\lambda+\mu .
 \tag{N1.2}
\]
For \(C=3\), \(\max_{\lambda,\mu\in\Lambda_3}\lambda+\mu=18\), so
\(\delta>18\) is required; Walsh [W26] supplies an unspecified
\(\eta(\lambda,\mu)>0\) with no such guarantee (and his theorem is
unrestricted anyway). This is Round 36's defect G1 with the concrete
threshold filled in for the detector's finite parameter set.

**(N2) Relative accuracy does not suffice.** The main term in (N1.1) has
size \(x(\log x)^{\lambda+\mu-2}\); after the rough density
\(\asymp(\log z)^{-2}\) it is \(\asymp x(\log x)^{\lambda+\mu-4}\), which
for \(\lambda=\mu=9\) is \(x(\log x)^{14}\). Any relative \(o(1)\) error is
\(\gg o(x/\log^{2}x)\). This is Round 36's defect G3, quantified on
\(\Lambda_3\).

**(N3) Difficulty preservation.** Theorem B3's identity is *exact*:
\[
 \sum_{\lambda,\mu}c'_\lambda c'_\mu M^{(z)}_{\lambda,\mu}
 =\pi_2(x)+o(x/\log^{2}x).
 \tag{N3.1}
\]
Hence any theorem computing all the \(M^{(z)}_{\lambda,\mu}\) to
\(o(x/\log^{2}x)\) with explicit main terms **determines**
\(\pi_2(x)\) asymptotically; in particular \((\mathrm{MI}_{C})\) is at
least as strong as the twin-prime conjecture. Equivalently: given (MI.1),
condition (MI.2) is *equivalent* to the conjecture — all of the difficulty
sits in the constant check, and none of it is removed by the detector
algebra. This is the strict sense in which the route **cannot (不能推出)
yield** a simplification: it is difficulty-preserving, not difficulty-reducing. In
particular the implication direction is one-way: the natural inputs do not
entail \((\mathrm{MI}_C)\), and \((\mathrm{MI}_C)\) itself cannot be
obtained from them without solving the conjecture.

### 3.3 Summary verdict on the three candidate directions

| direction | verdict | proved here |
|---|---|---|
| (a) strengthen the global algebraic no-go | already done and audited ([U26], Round 42 audit); no duplication attempted | — |
| (b) convert \(Q_C\) into a usable Selberg weight with a better constant | **formal conversion exists but is infinite-level; every bounded level \(R\le\sqrt x/2\) is impossible**; the constant question equals (MI.2) | Theorem A (universal, any \(\lambda_d\)), (A.2) |
| (c) minimal missing input + implication | **input stated, implication proved, both natural candidates disqualified**; input is at least as strong as the conjecture | Theorems B3, C1, (N1)–(N3) |

The positive content is Theorem B3: the fourfold barrier dissolves on the
squarefree layer, the required input shrinks to at most \(C^{4}\)
two-point rough-layer correlations (36 for \(C=3\)), and the exact
failure modes of the natural inputs are now quantified
(\(\delta>\lambda+\mu=18\) for \(C=3\); constant density error
\(4e^{-2\gamma}\); relative errors \(\gg\) target).

The negative content is Theorem A: the "modified truncation" escape hatch
left open in [AC] is closed for all Selberg coefficients below level
\(\sqrt x\), with an explicit mass-overcount constant bound.

---

## 4. Reproducibility

* `semiprime_check.py` — exact sieve counts of \(T(x,\eta)\) by two
  independent routes (direct pair enumeration and
  \(S_1-S_2+\#\{p\}\)); output in `semiprime_check_output.txt`.
  It reproduces the four rows of the table in §1.3.
* All proofs above are self-contained except for three explicitly invoked
  classical inputs: Bertrand's postulate, and the prime number theorem
  (with partial summation) in Lemma A1; plus the classical first-moment
  bound \(\sum_{m\le y}d_{k_1}d_{k_2}\ll y(\log y)^{k_1+k_2-2}\) in Lemma
  B2.
* Corpus files were read only; `docs/` was not modified.

## References (local corpus)

* [Q26] `docs/papers/quadratic-divisor-prime-detector.md`
* [U26] `docs/papers/unique-quadratic-prime-detector.md`
* [AC] `docs/papers/algebraic-complexity-divisor-detectors.md`
* [F] `docs/papers/mobius-reduction-fourfold-divisor-correlations.md`
* [D26] `docs/papers/divisor-moment-parity-detectors.md`
* Round 36 audit: `tmp/round36/verifier2/resolution_audit.md`
* Round 42 audit: `tmp/round42/verifier/no-go-theorems-audit.md`
* [W26] M. N. Walsh, *Shifted convolutions of divisor functions*,
  arXiv:2610.40439v2
