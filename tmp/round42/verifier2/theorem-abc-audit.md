# Round 42 verifier2 — audit of Theorems A, B, C (`tmp/round42/sieve/new-tool.md`)

Only `tmp/round42/verifier2/` was written; no `docs/` file was touched.

## Verdict summary

| item | verdict | issue |
|---|---|---|
| Theorem A(1) | **ACCEPT** | parenthetical edge case \(n=1\) when no prime lies in \((R,x]\) |
| Theorem A(2) | **ACCEPT** | proof must state the contradiction hypothesis explicitly |
| Theorem A(3) / Lemma A1 | **constant CORRECT; statement REJECT as written** | missing hypothesis “\(w\) detects all primes”; \(\lambda\equiv0\) is a counterexample as stated |
| §1.3 “no choice … below level \(\sqrt x\)” | **REJECT (overclaim)** | theorem only covers \(R\le\sqrt x/2\) |
| Remark A0 Selberg conversion formula | **REJECT (formula)** | \(d_0\equiv1\) and the constant term are wrong; conclusion survives with a one-line fix |
| Theorem B(i) collapse | **ACCEPT** | minor notation typo; already in [Q26] (4.3)–(4.4) |
| Lemma B2 / (B.4) | **REJECT as stated** | needs *both* \(n\) and \(n+2\) rough; counterexample below; [D26] (4.10) has the same shorthand |
| Theorem B3 | **ACCEPT after the B2 fix** | application already uses both-rough, so no proof change needed |
| Theorem B(iv) | **ACCEPT** | yes: two-point + rough layer + absolute accuracy; caveat = Thm C (conjecture-strength) |
| \((\mathrm{MI}_C)\), Theorem C1 | **ACCEPT** | — |
| (N1) | **ACCEPT** | \(\delta>\lambda+\mu\) arithmetic verified; wording: termwise/naive use only |
| (N2) | **ACCEPT** | wording nit (“a relative \(o(1)\) *bound* does not imply …”) |
| (N3) | **ACCEPT** | \((\mathrm{MI}_C)\Rightarrow\) conjecture; given (MI.1), (MI.2) \(\Longleftrightarrow\) conjecture |
| Framework correction to [F] | **YES, required** | [F] §1 “the analytic step that the detector framework requires” is superseded |

---

## 1. Theorem A

### A(1) — ACCEPT

If all prime factors of \(n\) exceed \(R\), every nontrivial divisor of \(n\) is
a product of primes \(>R\), hence \(>R\); so \(\sum_{d\mid n,d\le R}\lambda_d=\lambda_1\).
The witness prime \(p>R\) gives \(\lambda_1^2=1\), so \(w\equiv1\) on the whole
\(R\)-rough set. Correct.

*Minor:* the parenthetical “if \(w(p)=1\) for every prime \(p\le x\), (A.1) holds
for all such \(n\le x\)” needs a witness prime \(>R\) to conclude
\(\lambda_1^2=1\). If \(R\ge x\) there is no such prime and the only \(R\)-rough
\(n\le x\) is \(n=1\), whose value \(w(1)=\lambda_1^2\) is then not implied.
Harmless (outside (2),(3)), but add “for \(R<x\)” or exclude \(n=1\).

### A(2) — ACCEPT (quantifiers and boundary correct)

* Boundary: \(R\le\sqrt x/2\Rightarrow 2R\le\sqrt x\). Bertrand in the real form:
  for every real \(R\ge1\) there is a prime \(p\in(R,2R]\) (integer case by
  Bertrand; non-integer \(R\) by applying Bertrand to \(\lfloor R\rfloor\), which
  gives \(p\ge\lceil R\rceil>R\), \(p<2\lfloor R\rfloor<2R\); \(R\in[1,2]\) by
  \(p=2\)). Hence \(R<p\le\sqrt x\), \(p^2\le x\).
* Quantifier: the conclusion “\(w\) is **not** the prime indicator on \([1,x]\)”
  is a proof by contradiction; the property “\(w(p)=1\)” used to invoke (1) comes
  from *assuming* \(w\) is the indicator. The written proof says “by (1)
  \(w(p^2)=1\)” without restating this — logic is right, wording should be:
  “suppose \(w\) were the indicator; then \(w(p)=1\); by (1) \(w(p^2)=1\), but
  \(p^2\) composite forces \(w(p^2)=0\).”
* \(R=1\) needs no special case (\(2\in(1,2]\)).

### A(3) — the constant is strictly correct; the statement is missing a hypothesis

**Constant (Lemma A1) — verified.** \(T(x,\eta)=\sum_{x^\eta<p\le\sqrt x}
(\pi(x/p)-\pi(p)+1)=S_1-S_2+\pi(\sqrt x)-\pi(x^\eta)\).

* \(S_1\): uniformly for \(t\le\sqrt x\), \(\log(x/t)\ge\frac12\log x\), so
  \(\pi(x/t)=\frac{x/t}{\log(x/t)}\bigl(1+O(1/\log x)\bigr)\) (PNT with
  \(\pi(u)=\frac u{\log u}(1+O(1/\log u))\)). Partial summation over primes
  (\(d\pi(t)=\frac{dt}{\log t}+o(dt/\log t)\) uniformly for
  \(t\ge x^\eta\to\infty\)) gives
  \[
  S_1=\int_{x^\eta}^{\sqrt x}\frac{x}{t\log(x/t)}\frac{dt}{\log t}(1+o(1));
  \quad t=x^u:\ \frac{x}{\log x}\int_\eta^{1/2}\frac{du}{u(1-u)}
  =\frac{x}{\log x}\ln\frac{1-\eta}{\eta}.
  \]
  Boundary terms: \(f(\sqrt x)\pi(\sqrt x)\asymp x/\log^2x\) and
  \(f(x^\eta)\pi(x^\eta)\asymp x/\log^2x\), both \(o(x/\log x)\); the PNT
  error term contributes \(o(x/\log x)\).
* \(S_2\le\sum_{p\le\sqrt x}\pi(p)=\pi(\sqrt x)(\pi(\sqrt x)+1)/2
  =O(x/\log^2x)=o(x/\log x)\); endpoints \(o(x/\log x)\).
* Hence \(T=\bigl(\ln\frac{1-\eta}{\eta}+o(1)\bigr)x/\log x\) — constant strict,
  for fixed \(\eta\in(0,1/2)\).
* Numerics: re-ran `semiprime_check.py` — all four rows reproduce exactly
  (`139833/1167762/52743/478728`, both routes agree); finite-\(x\) ratios
  \(0.857\)–\(0.911\) are consistent with the stated \(o(1)\) (the \(S_2\)
  subtraction alone is \(-8.9\%\) at \(10^6,\eta=0.1\)).

**Statement defect.** As written, (3) only adds “\(\lambda_d\) real”, yet its
first inequality \(\sum_{n\le x}w(n)\ge\#\{P^-(n)>R\}\) uses \(w\equiv1\) on the
\(R\)-rough set, i.e. hypothesis (1). Counterexample: \(\lambda_d\equiv0\) (real)
gives \(w\equiv0\), \(\sum w=0<\#\{P^-(n)>R\}\). **Fix:** prepend to (3)
“*assuming \(w\) detects all primes on \([1,x]\) (so (1) applies)*”, and say
\(\eta\) is fixed independent of \(x\). With that hypothesis
\(\lambda_1^2=w(p)=1\) for a prime \(p\in(R,x]\) (Bertrand, \(2R\le x\) for
\(\eta<1/2\)), and (A.2) follows from \((\pi(x)-\pi(R))+T(x,\eta)\).

Numeric constants quoted are right: \(1+\ln 9=3.197\) at \(\eta=0.1\);
\(1+\ln1.5=1.405\) at \(\eta=0.4\).

### §1.3 overclaim — REJECT as written

Line “Theorem A(2) shows that **no** choice of \(\lambda_d\) can fix this below
level \(\sqrt x\)” must read **below level \(\sqrt x/2\)** (as the abstract and
Remark A0 correctly say). For \(R\in(\sqrt x/2,\sqrt x)\) the interval
\((R,\sqrt x]\) can be empty of primes (prime gap), then no composite
\(R\)-rough number exists in \([1,x]\) and an indicator is not obstructed by
this argument. Example: \(x=100\), \(R=9.5\): no prime in \((9.5,10]\) and no
composite \(R\)-rough \(n\le100\).

### Remark A0 — formula wrong, conclusion survives

“\(d_k(n)=\sum_{d\mid n}d_{k-1}(d)\), \(d_0\equiv1\)” is inconsistent:
\(d_0\equiv1\) gives \(d_1(n)=\tau(n)\ne1\). And
\(\sum_{d\mid n}\lambda(d)\) with \(\lambda(d)=a_0+\sum_k a_kd_{k-1}(d)\)
equals \(a_0\tau(n)+\sum_k a_kd_k(n)\ne L(n)\). **Fix:** take
\(d_0=\delta\) (\(d_0(1)=1\), else \(0\)) and
\[
\lambda(d)=a_0\,\mathbf 1_{\{d=1\}}+\sum_{k\le C}a_k d_{k-1}(d),
\]
then \(\sum_{d\mid n}\lambda(d)=a_0+\sum_k a_kd_k(n)=L(n)\) exactly. The
“infinite support for \(k\ge2\)” conclusion still holds ( \(d_{k-1}\ge1\) and
\(\{1,d_1,\dots,d_{C-1}\}\) are linearly independent as functions).

---

## 2. Theorem B

### (i) Collapse — ACCEPT

Squarefree \(n=\prod_{i\le r}p_i\): \(d_k(n)=k^r\) (multiplicativity,
\(d_k(p)=k\)), so \(\prod_k d_k(n)^{\alpha_k}=\lambda^r\) with
\(\lambda=\prod_k k^{\alpha_k}\), and \(d_\lambda(n)=\lambda^r\); grouping equal
\(\lambda\)'s gives (B.1), multiplying the two expansions gives (B.2), and
\(d_{k_1}d_{k_2}=(k_1k_2)^r=d_{k_1k_2}\) is (B.3). For a quadratic in
\(d_1,\dots,d_C\): \(\Lambda_C=\{1\}\cup\{k\}\cup\{k^2,kl\}=\{kl:k,l\le C\}
\subseteq\{1,\dots,C^2\}\); \(C=3\Rightarrow\{1,2,3,4,6,9\}\), \(|\Lambda_3|^2
=36\). All correct. Minor: line 221 typo “\(\lambda_\alpha=\lambda\)” →
“\(\lambda(\alpha)=\lambda\)”. Attribution: this identity is already [Q26]
(4.3)–(4.4) (with exact \(C=3\) coefficients); Lemma B1 is the general-\(Q\)
restatement.

### (ii) Lemma B2 / (B.4) — REJECT as stated; fix is one condition

As written the hypothesis is only \((n,P(z))=1\), but the proof of the
\(p^2\mid(n+2)\) case needs \(p>z\), i.e. **\(n+2\) must also be \(z\)-rough**.

Counterexample (all four \(k_i=1\), so \(d_1\equiv1\)): take \(z=x^\alpha\),
\(\alpha>0\) fixed, and count primes \(n\le x\), \(n>z\), with \(9\mid n+2\)
(\(n\equiv7\pmod9\), \(\gcd(7,9)=1\)). Dirichlet gives
\(\sim\frac{1}{6}x/\log x\) such \(n\), each with \(n+2\) not squarefree and
\(n\) \(z\)-rough, so the left side of (B.4) is \(\ge c\,x/\log x=x^{1-o(1)}\),
which is \(\not\ll x^{1-\alpha+o(1)}\) for any fixed \(\alpha>0\).
Numerically (`counterexample_b2.py`): \(13{,}098\) at \(x=10^6\) and
\(110{,}679\) at \(x=10^7\) (both \(\asymp x/(6\log x)\)).

**Fix:** replace \((n,P(z))=1\) by \((n(n+2),P(z))=1\). With both sides rough,
\(p^2\mid n\) or \(p^2\mid(n+2)\) forces \(p>z\), and the proof goes through
unchanged:
\(\sum_{p>z}p^{-2}\ll1/(z\log z)\ll x^{-\alpha}\),
first moment \(\sum_{m\le y}d_{k_1}d_{k_2}\ll y(\log y)^{k_1+k_2-2}\),
\(d_k(p^{2+b})\ll_k(\log x)^{k-1}\) since \(2+b\le\log x/\log2\), and the
AP first moment \(\sum_{m\le X}d_k(am+b)\ll X(\log X)^{k-1}\) for coprime
\(a,b\) (as in [D26] (4.11)). Cross-check: [D26] (4.10)–(4.12) proves exactly
this bound and its proof (“\(p>z\)” in both cases) confirms the intended
both-rough reading — [D26] (4.10)'s statement has the same shorthand and
should be tightened the same way (docs fix, reported only).

### (iii) Layer exactness — ACCEPT

* Roughness: all prime factors \(>x^{1/C}\Rightarrow n>x^{\Omega(n)/C}\) and
  \(n\le x\Rightarrow\Omega(n)\le C\); same for \(n+2\). Hence
  \(Q_C=\mathbf 1_{\{n\ \mathrm{prime}\}}\) on the layer (by [Q26], for
  \(n\ge2\)).
* Excluded twin pairs: both prime \(\Rightarrow\) both rough iff
  \(\min(n,n+2)>z\) i.e. \(n>z\); excluded count \(\le\pi(z)=O(z/\log z)
  =O(x^{1/C})=o(x/\log^2x)\) for \(C\ge2\).
* \(n=1\): either excluded (\(3\le z\) for large \(x\)) or contributes the fixed
  value \(Q_C(1)Q_C(3)=O(1)\). Correct.

### (iv) Does the reduction really lower fourfold → two-point + rough + absolute accuracy? — ACCEPT

Yes. Off-layer (non-squarefree) part is \(o(x/\log^2x)\) (fixed B2), on the
layer the product collapses to \(\sum_{\lambda,\mu}c'_\lambda c'_\mu
d_\lambda(n)d_\mu(n+2)\) with \(\lambda,\mu\le C^2\) — Walsh's *type*. The
required input is therefore: two-point correlations restricted to the
both-rough squarefree layer with **absolute** \(o(x/\log^2x)\) accuracy and
main terms combining to \(C_2\). Caveat (proved in Tool C): that input is at
least twin-prime-conjecture strength, so the reduction simplifies the *type*
of correlation, not the difficulty.

---

## 3. Theorem C

### \((\mathrm{MI}_C)\) and C1 — ACCEPT

B3 gives \(\pi_2=\sum c'_\lambda c'_\mu M^{(z)}_{\lambda,\mu}+o(x/\log^2x)\);
(MI.1) is a finite set of \(o(x/\log^2x)\) errors, so substitution keeps the
error \(o(x/\log^2x)\); (MI.2) then gives
\(\pi_2\sim C_2x/\log^2x\). \(C_2=\prod_p(1-2/p)(1-1/p)^{-2}\) is the correct
twin constant. No gap.

### (N1) — ACCEPT (both failures verified)

* **Accuracy arithmetic:** error \(O(x(\log x)^{\lambda+\mu-2-\delta})\) is
  \(o(x/\log^2x)\) iff \(\lambda+\mu-2-\delta<-2\), i.e.
  \(\boxed{\delta>\lambda+\mu}\) — matches [D26] G1 and the Round 36 audit
  (`resolution_audit.md` line 25). For \(C=3\), \(\max(\lambda+\mu)=9+9=18\)
  (since \(c'_9=\frac13\neq0\), the \(\lambda=\mu=9\) terms are genuinely
  present), so \(\delta>18\) is required; Walsh supplies an unspecified
  \(\eta(\lambda,\mu)>0\).
* **Layer failure:** at \(z=\sqrt x\), \(z\)-rough \(n\le x\) are \(1\) and
  primes \(>\sqrt x\), so \(\#\{n,n+2\ z\text{-rough}\}=\pi_2(x)+O(\sqrt x)\);
  the naive density is
  \(\frac12\prod_{3\le p\le\sqrt x}(1-2/p)
  =4e^{-2\gamma}C_2x/\log^2x(1+o(1))\) using Mertens
  \(\prod_{p\le z}(1-1/p)\sim e^{-\gamma}/\log z\) and
  \(\prod_p(1-2/p)(1-1/p)^{-2}=C_2\); \(4e^{-2\gamma}=1.261\) — matches Round 36.
* Wording nit: what is proved is that the *naive/termwise* use of such inputs
  fails; state it as “as usually formulated (unrestricted theorem + local
  density restriction + termwise bounds)”, since cancellation across the finite
  combination is not excluded by the termwise argument (the layer failure
  independently blocks the density step).

### (N2) — ACCEPT, wording nit

Main term \(x(\log x)^{\lambda+\mu-2}\); after rough density
\(\asymp(\log z)^{-2}\asymp(\log x)^{-2}\): \(x(\log x)^{\lambda+\mu-4}\);
\(\lambda=\mu=9\Rightarrow x(\log x)^{14}\). A *relative* \(o(1)\) bound is
\(o(x(\log x)^{14})\), which does **not** imply \(o(x/\log^2x)\). Suggested
wording: “a relative \(o(1)\) bound does not imply the required absolute
bound”, instead of “any relative \(o(1)\) error is \(\gg o(x/\log^2x)\)”.

### (N3) — ACCEPT

Identity (N3.1) is exact, so any theorem computing all \(M^{(z)}_{\lambda,\mu}\)
to \(o(x/\log^2x)\) with explicit main terms determines \(\pi_2\)
asymptotically: \((\mathrm{MI}_C)\Rightarrow\) conjecture. Conversely, given
(MI.1), \(\sum c'c'M^*=\pi_2+o(x/\log^2x)\), so (MI.2) holds **iff**
\(\pi_2\sim C_2x/\log^2x\): given (MI.1), (MI.2) \(\Longleftrightarrow\) the
conjecture. “At least as strong as the conjecture” and
“difficulty-preserving; it simplifies only the correlation *type*” are correct.

---

## 4. Framework correction — YES

* **[F] (`mobius-reduction-fourfold-divisor-correlations.md`) §1** says
  “Evaluating (1.1) is therefore the analytic step that the detector framework
  requires”. This is superseded: the detector framework requires the *layer*
  sums, which Theorem B3 reduces to two-point rough-layer correlations; the
  unrestricted fourfold sum is one possible route, not the required one.
  **Correct** that sentence (e.g. “is one natural analytic route; on the
  squarefree layer needed for detection the object collapses to two-point
  correlations [Q26 §4, Tool B]”).
* **[F]'s technical content stays true**: the unrestricted fourfold sum
  \(S(x)\) is outside Walsh's bilinear theorem, and its Möbius reduction to
  AP-bilinear correlations is unaffected.
* **[Q26] §4 needs no correction** — it already states the collapse
  (4.3)–(4.4), “Walsh's theorem does concern correlations of the right shape
  once the squarefree reduction is applied”, and lists the real obstructions
  (rough layer, absolute precision, exact cancellation). Tool B is the
  rigorous global-identity upgrade (with the \(o(x/\log^2x)\) off-layer bound)
  of that observation.

---

## 5. Reproducibility

* `counterexample_b2.py` — Dirichlet-count counterexample to (B.4) as stated.
* `semiprime_check.py` re-run: all four table rows reproduce exactly.
* Lemma A1 constant verified analytically (PNT + partial summation, uniform on
  \(t\le\sqrt x\)); boundary terms and \(S_2\) are \(o(x/\log x)\).
