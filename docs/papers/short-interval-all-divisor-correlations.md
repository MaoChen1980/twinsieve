# Short-interval lower bounds for all fixed-order shifted divisor correlations

**Mao Chen** (Twinsieve Working Group; software project: <https://github.com/MaoChen1980/twinsieve>)

**Status:** unreviewed research note, 2026-12-25 (Round 83); §7 added 2026-12-26 (Round 91). Unconditional lower bounds for all fixed \(k,\ell\ge2\), all shifts \(g\ge1\); §7 evaluates the averaged constant for every fixed \((k,\ell,h)\) (average-quantifier only). No unproved hypothesis. It does not prove any asymptotic formula or the twin prime conjecture.

## Abstract

Let \(d_k\) denote the \(k\)-fold divisor function. For every fixed
\(k,\ell\ge2\) and \(0<\theta<1\), we prove that for all sufficiently
large \(X\), all
\[
 X^\theta\le H\le X,
\]
all \(x\in[X,2X]\), and every integer \(g\ge1\),
\[
 \sum_{x<n\le x+H}d_k(n)d_\ell(n+g)
 \ge
 c_{k,\ell}\,\theta^{k+\ell-2}
 H(\log X)^{k+\ell-2}(1-o(1)),
 \tag{0.1}
\]
where
\[
 c_{k,\ell}:=\frac1{2^{k+\ell-2}(k-1)!(\ell-1)!}
 \prod_p\Bigl(1-r_{p,k}r_{p,\ell}\Bigr)>0,
 \qquad
 r_{p,k}:=1-\Bigl(1-\frac1p\Bigr)^{k-1}.
 \tag{0.2}
\]
For \(g=1\) the constant is an exact leading constant for the
truncated minorant. The proof combines truncated convolution minorants,
CRT, Möbius inversion, Selberg–Delange asymptotics and absolute
convergence of an Euler product. For \(g=1\) the case \(k=\ell=2\)
recovers the sharp limiting constant of P227; for general \(g\), P227
has the extra factor \(\sigma_{-1}(g)\) and is stronger there.
The cases \(k=3,\ell=2\) and \(k=\ell=3\) improve P229 and P230.
For shifts restricted to \(1\le g\le X^{\varepsilon\theta}\) with
\(0<\varepsilon<1/2\), a gcd decomposition of the CRT main sum restores
the arithmetic factor \(\sigma_{-1}(g)\) for every fixed \(k,\ell\ge2\).

## 1. Statement and minorants

For \(k\ge2\) and \(Y\ge1\), define
\[
 g_{k,Y}(n):=\sum_{\substack{d\mid n\\d\le Y}}d_{k-1}(d).
 \tag{1.1}
\]
Since \(d_k=1*d_{k-1}\),
\[
 0\le g_{k,Y}(n)\le\sum_{d\mid n}d_{k-1}(d)=d_k(n).
 \tag{1.2}
\]

**Theorem 1.1.** Let \(k,\ell\ge2\) be fixed and let
\(0<\theta<1\). Then for all sufficiently large \(X\), all
\(X^\theta\le H\le X\), all \(x\in[X,2X]\) and all integers \(g\ge1\),
\[
 \sum_{x<n\le x+H}d_k(n)d_\ell(n+g)
 \ge c_{k,\ell}\theta^{k+\ell-2}
 H(\log X)^{k+\ell-2}
 -o\!\left(H(\log X)^{k+\ell-2}\right),
 \tag{1.3}
\]
with \(c_{k,\ell}\) as in (0.2).

In particular (0.1) holds. The result is uniform in \(x,H\) and
\(g\ge1\).

## 2. Weighted coprime sums

For \(k\ge2\) put
\[
 A_k(Y):=\sum_{a\le Y}\frac{d_{k-1}(a)}a.
 \tag{2.1}
\]
Then
\[
 A_k(Y)=\frac{(\log Y)^{k-1}}{(k-1)!}+O_k\bigl((\log Y)^{k-2}\bigr).
 \tag{2.2}
\]
For squarefree \(d\) put
\[
 A_{d,k}(Y):=\sum_{\substack{a\le Y\\d\mid a}}\frac{d_{k-1}(a)}a,
 \qquad
 c_{d,k}:=\prod_{p\mid d}r_{p,k}.
 \tag{2.3}
\]

**Lemma 2.1.** For each fixed squarefree \(d\),
\[
 A_{d,k}(Y)=\frac{c_{d,k}}{(k-1)!}(\log Y)^{k-1}
 +O_{d,k}\bigl((\log Y)^{k-2}\bigr).
 \tag{2.4}
\]

*Proof.* The Dirichlet series
\(\sum_{d\mid n}d_{k-1}(n)n^{-s}\) equals
\[
 \zeta(s)^{k-1}\prod_{p\mid d}
 \Bigl(1-(1-p^{-s})^{k-1}\Bigr).
\]
At \(s=1\) the product is \(c_{d,k}\). The standard Selberg–Delange
theorem for \(\zeta(s)^{k-1}\) and partial summation give (2.4). \(\square\)

For squarefree \(d\), using
\[
 \frac{d_{k-1}(pm)}{d_{k-1}(m)}
 =\frac{a+k-1}{a+1}\le k-1
 \quad\text{if }p^a\parallel m,
 \tag{2.5}
\]
we obtain
\[
 A_{d,k}(Y)\le\frac{(k-1)^{\omega(d)}}d\,A_k(Y).
 \tag{2.6}
\]

Define
\[
 S_{k,\ell}(Y):=
 \sum_{\substack{a,b\le Y\\(a,b)=1}}
 \frac{d_{k-1}(a)d_{\ell-1}(b)}{ab}.
 \tag{2.7}
\]
By Möbius inversion,
\[
 S_{k,\ell}(Y)=\sum_{d\le Y}\mu(d)A_{d,k}(Y)A_{d,\ell}(Y).
 \tag{2.8}
\]

**Lemma 2.2.** Uniformly as \(Y\to\infty\),
\[
 S_{k,\ell}(Y)=
 C_{k,\ell}\,A_k(Y)A_\ell(Y)(1+o(1)),
 \qquad
 C_{k,\ell}:=\prod_p(1-r_{p,k}r_{p,\ell})>0.
 \tag{2.9}
\]

*Proof.* Fix \(D\). By (2.4),
\[
 \sum_{d\le D}\mu(d)A_{d,k}(Y)A_{d,\ell}(Y)
 =
 \Bigl(\sum_{d\le D}\mu(d)c_{d,k}c_{d,\ell}\Bigr)
 A_k(Y)A_\ell(Y)(1+o_D(1)).
\]
For the tail, (2.6) gives
\[
 \Bigl|\sum_{d>D}\mu(d)A_{d,k}(Y)A_{d,\ell}(Y)\Bigr|
 \le A_k(Y)A_\ell(Y)
 \sum_{d>D}\frac{\mu^2(d)((k-1)(\ell-1))^{\omega(d)}}{d^2}.
\]
The last series converges, since its full Euler product is
\(\prod_p(1+(k-1)(\ell-1)/p^2)<\infty\). Given any \(\varepsilon>0\),
first choose \(D\) so large that this tail and the tail of the
\(c_{d,k}c_{d,\ell}\)-series are below \(\varepsilon\), and then let
\(Y\to\infty\). Since \(\varepsilon>0\) is arbitrary, the coefficient tends to
\[
 \sum_{d\ge1}\mu(d)c_{d,k}c_{d,\ell}
 =\prod_p(1-r_{p,k}r_{p,\ell})=C_{k,\ell}.
\]
Because \(r_{p,k}\le(k-1)/p\) and \(\sum_pp^{-2}<\infty\), the product
converges absolutely and is strictly positive (each factor is nonzero).
\(\square\)

## 3. Proof of Theorem 1.1

Let \(I=(x,x+H]\) and \(Y=\sqrt H\). By (1.2) and CRT,
\[
 \begin{aligned}
 \sum_{n\in I}d_k(n)d_\ell(n+g)
 &\ge\sum_{n\in I}g_{k,Y}(n)g_{\ell,Y}(n+g)\\
 &=H\sum_{\substack{a,b\le Y\\(a,b)\mid g}}
 \frac{(a,b)}{ab}d_{k-1}(a)d_{\ell-1}(b)
 +O_{k,\ell}\Bigl(\sum_{a,b\le Y}d_{k-1}(a)d_{\ell-1}(b)\Bigr).
 \end{aligned}
 \tag{3.1}
\]
The error is
\(O_{k,\ell}(Y^2(\log Y)^{k+\ell-4})=o_{k,\ell}(Y^2(\log Y)^{k+\ell-2})\).
The main sum contains every coprime pair \((a,b)=1\), so
\[
 \sum_{n\in I}d_k(n)d_\ell(n+g)
 \ge H S_{k,\ell}(Y)-O_{k,\ell}(Y^2(\log X)^{k+\ell-4}).
 \tag{3.2}
\]
By Lemma 2.2 and (2.2),
\[
 S_{k,\ell}(Y)=
 \frac{C_{k,\ell}}{(k-1)!(\ell-1)!}(\log Y)^{k+\ell-2}(1+o(1)).
 \tag{3.3}
\]
Since \(Y\ge X^{\theta/2}\), we have
\(\log Y\ge\frac\theta2\log X\). Inserting (3.3) into (3.2) gives
(1.3). \(\square\)

## 4. Corollaries and comparison

1. For \(k=\ell=2\), \(r_{p,2}=1/p\) and
   \(C_{2,2}=1/\zeta(2)\), so
   \(c_{2,2}\theta^2=\theta^2/(4\zeta(2))\), matching the limiting
   constant of P227 at \(g=1\). For general \(g\ge2\), P227 has the
   additional factor \(\sigma_{-1}(g)>1\); P232 does not claim to
   dominate it in that case.
2. For \(k=3,\ell=2\), the constant is
   \(c_{3,2}=\frac1{16}C_{3,2}\) with
   \(C_{3,2}=\prod_p(1-(2/p-1/p^2)/p)\), improving P229's
   \(1/200\).
3. For \(k=\ell=3\), \(c_{3,3}=C_{3,3}/64\), improving P230's
   \(1/640\); at \(g=1\) this equals the exact minorant constant
   of P231.
4. The lower bound (1.3) is one-sided. It gives no upper bound and no
   asymptotic formula for true \(d_kd_\ell\)-correlations, and does not
   imply any twin-prime statement.
5. Long-range minorant lower bounds for general \(k,\ell\) were given by
   Andrade–Smith [AS]; the present statement is the uniform
   short-interval version for every \(g\ge1\).

## 5. General shifts and the singular-series factor

For shifts \(g\) restricted to a smaller power range one can restore the
arithmetic factor \(\sigma_{-1}(g)\).

**Theorem 5.1.** Fix \(k,\ell\ge2\), \(0<\theta<1\) and
\(0<\varepsilon<1/2\), and put \(\delta:=\varepsilon\theta\). Then for
all sufficiently large \(X\), all \(X^\theta\le H\le X\), all
\(x\in[X,2X]\), and all \(1\le g\le X^\delta\),
\[
 \sum_{x<n\le x+H}d_k(n)d_\ell(n+g)
 \ge
 \left(c_{k,\ell}(1-2\varepsilon)^{k+\ell-2}\theta^{k+\ell-2}
 \sigma_{-1}(g)-o(1)\right)
 H(\log X)^{k+\ell-2}.
 \tag{5.1}
\]
Here \(c_{k,\ell}\) is the constant of (0.2). In particular, for
\(k=\ell=2\) this recovers (up to the harmless loss
\((1-2\varepsilon)^2\)) the singular-series factor \(\sigma_{-1}(g)\)
of P227, uniformly for all \(g\le X^{\varepsilon\theta}\). This now covers the whole P227 parameter range \(\rho=2\varepsilon<1\).
Letting \(\varepsilon\to0\) recovers the sharp limiting constant and
arbitrarily small subpower shift ranges.

*Proof.* Let \(I=(x,x+H]\), \(Y=\sqrt H\). In the CRT main sum of (3.1),
partition pairs \(a,b\le Y\) with \((a,b)\mid g\) according to
\((a,b)=d\mid g\). Writing \(a=da'\), \(b=db'\), so \((a',b')=1\), and
using monotonicity of the divisor function in a prime exponent,
\[
 d_{k-1}(da')\ge d_{k-1}(a'),\qquad
 d_{\ell-1}(db')\ge d_{\ell-1}(b'),
\]
the contribution of the pairs with gcd \(d\) is at least
\[
 \frac1d\, S_{k,\ell}(Y/d).
\]
Since \(d\le g\le X^\delta=Y^{2\varepsilon}\) and
\(\varepsilon<1/2\), we have \(Y/d\ge Y^{1-2\varepsilon}\to\infty\).
For every fixed \(\varepsilon<1/2\), the asymptotic of Lemma 2.2 is
uniform for \(Y^{1-2\varepsilon}\le Z\le Y\), so
\[
 S_{k,\ell}(Y/d)=
 C_{k,\ell}A_k(Y/d)A_\ell(Y/d)(1+o(1)).
\]
Moreover
\[
 \log(Y/d)\ge(1-2\varepsilon)\log Y
 \ge(1-2\varepsilon)\frac\theta2\log X.
\]
Hence
\[
 \sum_{d\mid g}\frac1d S_{k,\ell}(Y/d)
 \ge
 c_{k,\ell}(1-2\varepsilon)^{k+\ell-2}\theta^{k+\ell-2}
 \sigma_{-1}(g)(\log X)^{k+\ell-2}H,
\]
with the logarithmic power in the two \(A\)-factors included. Inserting
this into the CRT bound (3.1) and absorbing the two \(o\)-terms proves
(5.1). \(\square\)

The bound remains one-sided; restoring \(\sigma_{-1}(g)\) does not
produce a main term for the true correlation.

**Corollary 5.2 (maximal small-shift correlation).** Under the
hypotheses and notation of Theorem 5.1,
\[
 \max_{1\le g\le X^\delta}
 \sum_{x<n\le x+H}d_k(n)d_\ell(n+g)
 \ge
 c_{k,\ell}(1-2\varepsilon)^K\theta^K
 e^\gamma H(\log X)^K\log\log X(1+o(1)).
 \tag{5.2}
\]

*Proof.* Apply Theorem 5.1 to every \(g\le X^\delta\), take the maximum,
and use Gronwall's theorem
\(\max_{1\le g\le G}\sigma_{-1}(g)=(e^\gamma+o(1))\log\log G\)
with \(G=X^\delta\). \(\square\)

## 6. Identification of the \(g=1\) constant with the local singular series

Let, for \(h=1\) and \(k,\ell\ge2\),
\[
 \mathfrak S_{k,\ell}(1):=
 \prod_p(1-p^{-1})^{k+\ell-2}
 \int_{\mathbb Z_p}d_k(p^{v_p(u)})d_\ell(p^{v_p(u+1)})\,du,
 \tag{6.1}
\]
where \(du\) is normalized Haar measure. This is the local singular series at
shift \(1\) (in the normalisation of Walsh's preprint [W]).

**Proposition 6.1.** For every fixed \(k,\ell\ge2\),
\[
 \mathfrak S_{k,\ell}(1)
 =\prod_p(1-r_{p,k}r_{p,\ell})=C_{k,\ell}.
 \tag{6.2}
\]

*Proof.* Fix \(p\) and write \(x=1-1/p\). By the ultrametric partition of
\(\mathbb Z_p\),
\[
 \begin{aligned}
 I_{p}&:=\int_{\mathbb Z_p}d_k(p^{v_p(u)})d_\ell(p^{v_p(u+1)})\,du\\
 &=\sum_{a\ge1}d_k(p^a)p^{-a}x
   +(1-2/p)
   +\sum_{b\ge1}d_\ell(p^b)p^{-b}x.
 \end{aligned}
\]
Here the first sum is \(u\) divisible by \(p\), the second is \(u\) a
unit with \(p\mid u+1\), and the middle term is \(u\not\equiv0,-1\pmod p\).
Since \(d_k(p^a)=\binom{a+k-1}{k-1}\) and
\[
 \sum_{a\ge0}\binom{a+k-1}{k-1}p^{-a}=(1-1/p)^{-k},
\]
the first sum equals \(x(x^{-k}-1)=x^{1-k}-x\), and the second equals
\(x^{1-\ell}-x\). Therefore, using \(1-2/p=2x-1\),
\[
 I_p=x^{1-k}+x^{1-\ell}-1.
\]
Multiplication by \(x^{k+\ell-2}\) gives
\[
 x^{k+\ell-2}I_p=x^{\ell-1}+x^{k-1}-x^{k+\ell-2}
 =1-(1-x^{k-1})(1-x^{\ell-1})
 =1-r_{p,k}r_{p,\ell}.
\]
Taking the product over \(p\) gives (6.2). \(\square\)

Consequently, at \(g=1\) the **exact leading constant of the truncated minorant**
is \(\mathfrak S_{k,\ell}(1)/(2^{K}(k-1)!(\ell-1)!)\), i.e. a
\(2^{-K}\)-fraction of the expected singular-series main term. This
uses only the local \(p\)-adic integral definition, not any external
asymptotic theorem.

## 7. The averaged constant for every fixed \((k,\ell,h)\)

Sections 5–6 identified the \(g=1\) constant of the truncated minorant with the local
singular series. This section, added in Round 91 (2026-12-26), completes the picture on
the **averaged** side: Pliego–Sun–Wang's averaged singular series (4.22), computed with
the corrected coefficients of the round-89 misprint fix, evaluates **in closed form** to
exactly the Walsh/MRT normalization. Provenance: Prover round 90
(`tmp/round90/proof.md`, exact rational verification `tmp/round90/verify_constants.py`,
55/55 checks, `python -I`, Fractions only) with an independent referee audit
(`tmp/round90/audit.md`, verdict **ACCEPT WITH CORRECTIONS** — all corrections
documentation-level, applied here); the referee re-derived every step by hand and
re-verified everything in exact rational arithmetic with independently written code
(1650-point master-identity grid, three independent \(I\)-routes including exact
residue-class brute force, five closed-form residue spots, 16-row end-to-end check).

**Theorem 7.1 (all-order averaged constant; ledger P238).** Let \(k,\ell\ge2\) and
\(h\ge1\) be fixed, and let \(c_{h,k,\ell}\) denote the constant of PSW's averaged
asymptotic (4.22),
\[
 c_{h,k,\ell}=\sum_{q\ge1}c_q(h)\,A_k(q)\,A_\ell(q),\qquad
 A_k(q):=\sum_{q_0q_1=q}\frac{\mu(q_1)\,a_{k,q_0,q_1}}{q_0\varphi(q_1)},
\]
with \(a_{k,q_0,q_1}\) the leading coefficient of the residue-defined
\(P_{k,q_0,q_1}(x)=\operatorname{Res}_{s=1}x^sF_{k,q_0,q_1}(s)/s\) (i.e. PSW's printed
(4.18) **corrected** for the \((n,q_1)=1\) constraint). Then
\[
 c_{h,k,\ell}=\frac{\mathfrak S_{k,\ell}(h)}{\Gamma(k)\Gamma(\ell)},\qquad
 \mathfrak S_{k,\ell}(h):=\prod_p\Bigl(1-\frac1p\Bigr)^{k+\ell-2}I_{p,h},\qquad
 I_{p,h}=\int_{\mathbb Z_p}d_k\bigl(p^{v_p(u)}\bigr)\,d_\ell\bigl(p^{v_p(u+h)}\bigr)\,du,
\]
with \(du\) normalized Haar measure and \(c_q(h)\) the Ramanujan sum. This is,
term by term, the explicit constant
\(C_{k,\ell,h}:=\Gamma(k)^{-1}\Gamma(\ell)^{-1}\prod_p\mathfrak S_{k,\ell,p}(h)\)
of the peer-reviewed MRT-II Theorem 1.1(i), and equals the leading coefficient
predicted by MRT-I's display (11). Consequently:
(i) \(c_{h,2,2}=\sigma_{-1}(h)/\zeta(2)\) for every \(h\) (Theorem 1.3 above, P237);
(ii) \(c_{k,\ell,1}=C_{k,\ell}/((k-1)!(\ell-1)!)\) with \(C_{k,\ell}=\prod_p(1-r_{p,k}r_{p,\ell})\)
(Proposition 6.1, P235); (iii) \(c_{h,k,\ell}>0\) — analytically, since
\(I_{p,h}\ge\int 1\cdot1\,du=1\) pointwise (\(d_r(p^v)\ge1\)) and
\(\prod_p|F_p(h)-1|<\infty\).

**Derivation summary.** (a) The corrected coefficient is
\[
 a_{k,q_0,q_1}=(k-1)!^{-1}\prod_{p\mid q_0q_1}\Bigl(1-\frac1p\Bigr)^k
 \prod_{\substack{p\mid q_0,\ p\nmid q_1\\ p^i\|q_0}}\Bigl(\sum_{j\ge0}\frac{d_k(p^{i+j})}{p^j}\Bigr)
 \prod_{\substack{p\mid q_0q_1,\ p\mid q_1\\ p^i\|q_0}}d_k(p^i),
\]
forced by PSW's own residue definition (the printed (4.18) misprint drops the
\(p\mid q_1\) slots; spot check \(F_{2,3,3}(s)=2\zeta(s)^2(1-3^{-s})^2\Rightarrow8/9\),
against \(5/3=(4/9)(15/4)\) from the printed formula — the round-91 corrected value of
the \(7/3\) recorded at round 89; the misprint verdict itself is unchanged since
\(8/9\neq5/3\)). (b) The global factor makes
\(A_k(q)=B_k(q)/(k-1)!\) with \(B_k\) multiplicative — a **non-multiplicativity trap**:
\(A_k\) itself is multiplicative only for \(k=2\) (otherwise \((k-1)!^2=(k-1)!\) would be
forced; explicit counterexamples \(A_3(4)=1/4\neq9/64=A_3(2)^2\),
\(A_4(9)=11/162\neq361/26244=A_4(3)^2\), \(A_5(4)=13/384\neq25/16384\)), so per-prime
aggregation with \(A\) divides by \(\Gamma(k)\Gamma(\ell)\) once **per prime** and
converges to the wrong constant; \(B\)-normalization is the only correct Euler object.
(c) **Crux identity:** with \(t=1/p\), \(x=1-t\), \(K=k+\ell-2\), \(a=v_p(h)\),
\[
 F_p(h):=\sum_{e\ge0}c_{p^e}(h)\,B_k(p^e)\,B_\ell(p^e)=x^{K}\,I_{p,h},
\]
proved analytically (Tonelli \(d_k(p^v)=\sum_{i\le v}d_{k-1}(p^i)\), the hockey-stick
identity, and the coset measure
\(\mathrm{meas}\{v_p(u)\ge i,\ v_p(u+h)\ge j\}=t^{\max(i,j)}\mathbf 1_{\min(i,j)\le a}\))
and machine-exact on a 1650-point grid (\(k,\ell\in\{2,\dots,6\}\),
\(p\in\{2,3,5,7,11,13\}\), \(a\le10\)) with three independent routes for \(I_{p,h}\),
including an exact residue-class brute force over \(\mathbb Z/p^N\) (\(N\le16\)).
(d) \(|B_k(p^e)|\le C_k d_k(p^e)p^{-e}\) gives absolute convergence and
\(c_{h,k,\ell}=(\Gamma(k)\Gamma(\ell))^{-1}\prod_pF_p(h)\).
(e) \(\mathfrak S_{k,\ell,p}(h):=\mathbb E[d_{k,p}(n)d_{\ell,p}(n+h)]/(\mathbb E d_{k,p}\cdot\mathbb E d_{\ell,p})\)
with \(\mathbb E d_{k,p}=(1-1/p)^{1-k}\) (MRT-I's own footnote) equals
\(x^KI_{p,h}=F_p(h)\): Walsh's, MRT-I's and the corrected PSW local factors are the
same rational function.

**Normalization dictionary (PSW ↔ Walsh ↔ MRT-I/II ↔ Ingham).**

| object | normalization site | value |
|---|---|---|
| PSW (4.22) \(c_{h,k,\ell}\) | multiplies \(H_1(\log X)^{k+\ell-2}\) | \(\mathfrak S_{k,\ell}(h)/(\Gamma(k)\Gamma(\ell))\) |
| Walsh \(\mathfrak S_{k,\ell}(h)\) (Thm 1.1, smooth window, global) | multiplies the windowed main term | \(\prod_p(1-p^{-1})^{K}I_{p,h}\) |
| MRT-I (11) predicted leading coefficient (heuristic) | \(t^{k-1}/(k-1)!\cdot t^{\ell-1}/(\ell-1)!\cdot\prod\mathfrak S_p\) | \(\mathfrak S_{k,\ell}(h)/(\Gamma(k)\Gamma(\ell))\) |
| MRT-II Thm 1.1(i) \(C_{k,\ell,h}\) (published, \(h\)-averaged, global \(n\)-sum) | multiplies \(X(\log X)^K\) | \(\Gamma(k)^{-1}\Gamma(\ell)^{-1}\prod_p\mathfrak S_{k,\ell,p}(h)\) — same |
| Ingham (MRT-I Remark 1.2), \(k=\ell=2\) | \(t^2\) coefficient | \((6/\pi^2)\sigma_{-1}(h)=\sigma_{-1}(h)/\zeta(2)\) |
| \(g=1\) truncated minorant constant (Prop 6.1) | \(\mathfrak S_{k,\ell}(1)\) | \(\mathfrak S_{k,\ell}(1)/(2^K\Gamma(k)\Gamma(\ell))\) |

Dictionary rule: **PSW's averaged constant = the Walsh/MRT singular series ÷
\(\Gamma(k)\Gamma(\ell)\)**; the \(\Gamma\Gamma\) is exactly the trace of the
\((\log X)^K\) normalization (\(d_k(n)\sim(\log n)^{k-1}/(k-1)!\) on average).

**Consequences.**

1. *The averaged theory carries the full Walsh normalization — the \(2^{-K}\) gap is
   the large-divisor tail, now identified on average.* The truncated-minorant constant
   is a \(2^{-K}\)-fraction of \(\mathfrak S_{k,\ell}(1)/(\Gamma(k)\Gamma(\ell))\);
   Theorem 7.1 proves the latter is precisely what the averaged theory carries
   (anchored to the peer-reviewed MRT-II normalization). On average, the Selberg
   truncation loses exactly the large-divisor contribution (support constraint
   \((a,b)\le\sqrt H\)), not any defect of the singular-series normalization. Recovering
   the full constant pointwise would need the large-divisor cancellation — the same
   Kloosterman/spectral barrier that sank the near-full-range pointwise claim — and
   remains open.
2. *The \(\sigma_{-1}\) shift factor is a \(k=\ell=2\) special feature.* With
   \(\rho_p(a):=I_p(a)/I_p(0)\) (exactly the ratio of Walsh local integrals):
   \(\rho_p(a)=1+t+\cdots+t^a\) **only** for \(k=\ell=2\) (proved analytically there;
   falsified exactly at \((3,2),(3,3),(4,2),(2,3),(5,2)\) for \(p\in\{2,3,5\}\), \(a\le5\);
   e.g. \(\rho_2(1)=9/5\neq3/2\) at \((k,\ell)=(3,2)\)), while for \(k+\ell>4\), \(\rho_p\)
   **saturates per prime** at an explicit \(\rho_p(\infty)<\infty\) — far tamer than
   \(\sigma_{-1}(h)\), which grows like \(\log\log h\) (Gronwall). The P233-type
   \(\sigma_{-1}(g)\) factor therefore does not persist at higher orders.

Exact saturation values at \(p=2\) (Newton-series closed form for \(I(\infty)\), exact
via forward differences; referee-confirmed):

| \((k,\ell)\) | \(I_{2,1}\) | \(I_{2,\infty}\) | \(\rho_2(\infty)=I_{2,\infty}/I_{2,1}\) |
|---|---|---|---|
| \((2,2)\) | 3 | 6 | \(2\) |
| \((3,2)\) | 5 | 16 | \(16/5\) |
| \((3,3)\) | 7 | 52 | \(52/7\) |
| \((4,2)\) | 9 | 40 | \(40/9\) |
| \((5,5)\) | 31 | 5136 | \(5136/31\) |

**Limitations (what Theorem 7.1 does not prove).** (1) Nothing pointwise in \(x\): both PSW
Theorem 1.2 and MRT-II Theorem 1.1(i) are averaged statements; the leading coefficient
of PSW's Conjecture 1.1 at a fixed \((x,h)\) remains open, and MRT-I's (11) stays a
heuristic for the pointwise polynomial. (2) Nothing for a fixed shift: PSW averages over
\(h\); only the constant *indexed* by a given \(h\) is evaluated. (3) Shape/range risk
inherited from PSW arXiv:2503.02962v1 (unrefereed, one confirmed misprint in (4.18),
corrected here per PSW's own residue definitions); if further §4 misprints exist, the
averaged theorem behind \(c_{h,k,\ell}\) weakens — the constant evaluation itself
survives, being definition-based. (4) The monotonicity/saturation of \(\rho_p\) are
machine-verified facts on a grid (\(k,\ell\le5\), \(p\in\{2,3,5\}\), \(a\le30\)) plus an
explicit analytic gap formula checked on that grid; a general-\((k,\ell)\) analytic
proof of monotonicity is not written. (5) No prime, \(\Lambda\), or twin-prime content;
the near-full-range pointwise claim stays withdrawn.

## References

- [AS] J. C. Andrade and K. Smith, *The additive divisor problem and minorants of divisor functions*, arXiv:1903.01566.
- [P227] Twinsieve project, `docs/papers/short-interval-additive-divisor-minorant.md`.
- [P229] Twinsieve project, `docs/papers/short-interval-higher-divisor-minorant.md`.
- [P230/P231] Twinsieve project, `docs/papers/short-interval-triple-divisor-lower-bound.md`.
- [W] M. N. Walsh, *Shifted convolutions of divisor functions*, arXiv:2610.40439v2 (preprint, 12 Nov 2026), Theorem 1.1 and local singular series (1.2).
- [PSW] J. Pliego, Y.-C. Sun, M. Wang, *Local divisor correlations in almost all short intervals*, arXiv:2503.02962v1 (**unrefereed preprint**; Theorem 1.2, (4.16)–(4.22), and the (4.18) misprint documented at round 89) — used for the averaged theorem's shape/range and the constant's definition only; the constant evaluation of §7 uses PSW's residue definitions, not its proof.
- [MRT1] M. Matomäki, M. Radziwiłł, T. Tao, *An average rate of change estimate for multiplicative functions*, arXiv:1707.01315; Remark 1.2 (Ingham), display (11), and the \(\mathfrak S_{k,l,p}\) definition.
- [MRT2] M. Matomäki, M. Radziwiłł, T. Tao, *Correlations of the von Mangoldt and higher divisor functions I*, Math. Ann. (2019), arXiv:1712.08840; Theorem 1.1(i) with \(C_{k,l,h}:=\Gamma(k)^{-1}\Gamma(l)^{-1}\prod_p\mathfrak S_{k,l,p}(h)\) (peer-reviewed anchor for §7).
- [R91] Independent referee audit of Theorem 7.1 (2026-12-26, ACCEPT WITH CORRECTIONS, all corrections documentation-level): `tmp/round90/audit.md`; Prover derivation `tmp/round90/proof.md` + exact-rational verification `tmp/round90/verify_constants.py` (55/55, `python -I`, Fractions only).
