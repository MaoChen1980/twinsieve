# An elementary short-interval lower bound for additive divisor correlations

**Mao Chen** (Twinsieve Working Group; software project: <https://github.com/MaoChen1980/twinsieve>)

**Status:** unreviewed research note, 2026-12-25 (Rounds 78–79; corrected in Round 88; an imported averaged middle-range asymptotic added in Round 89). Unconditional short-interval lower bound for the true divisor function, a two-sided asymptotic in near-full intervals, and an imported averaged two-sided asymptotic in the middle range (Theorem 1.3). Does not prove or disprove the twin prime conjecture.

**Erratum (Round 88).** The range \(H\ge X^{1/2+\delta}\) in the previous Theorem 1.2 is not justified. With \(Y=2\sqrt X\), the CRT error in (3.8) is \(O(X)\), and
\[
 \frac{X}{H(\log X)^2}\le \frac{X^{1/2-\delta}}{(\log X)^2},
\]
which grows, rather than decays, as \(X\to\infty\). Thus the old Theorem 1.2 is withdrawn as stated. The corrected result, Theorem 1.2' below, uses the range \(H\ge X/(\log X)^{2-\eta}\); in that range the same error is \(O((\log X)^{-\eta})\).

## Abstract

Let \(d_2(n)=\sum_{d\mid n}1\). We prove an elementary, completely unconditional lower bound for the shifted additive divisor correlation in short intervals. For every fixed \(\theta\in(0,1)\) and \(0<\rho<1\), putting
\[
 \delta:=\frac{\theta\rho}{2}
\]
one has, for all sufficiently large \(X\), all
\[
 X^\theta\le H\le X,
\]
all \(x\in[X,2X]\), and all integers \(1\le g\le X^\delta\),
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 \ge (1-\rho)^2\frac{\theta^2}{4}\,
 \frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
 -o\!\left(H(\log X)^2\right).
 \tag{0.1}
\]
Letting \(\rho\to0\) makes the leading constant arbitrarily close to
\(\theta^2/(4\zeta(2))\) in front of \(\sigma_{-1}(g)H(\log X)^2\).
This improves the previous \(\theta^2/16\) constant and extends the allowed
exponent from \(\theta<1/2\) to every \(\theta<1\). The proof uses only the
pointwise minorant
\[
 g_Y(n):=\sum_{\substack{d\mid n\\d\le Y}}1\le d_2(n),
\]
the Chinese remainder theorem, and the elementary coprime-harmonic-sum
estimate
\[
 \sum_{\substack{a,b\le Z\\(a,b)=1}}\frac1{ab}
 =\frac{(\log Z)^2}{\zeta(2)}+O(\log Z).
\]
The method is a short-interval analogue of the minorant lower-bound method
of Andrade–Smith [AS], who treated the long-range problem \(\sum_{n\le x}\).

The same divisor-pairing argument (with two different cutoffs) gives a two-sided asymptotic
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 = \frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
 \left(1+O_\eta\!\left(\frac1{(\log X)^\eta}\right)\right)
\]
for every fixed \(0<\eta<1\), all
\(X/(\log X)^{2-\eta}\le H\le X\), every \(x\in[X,2X]\) and every
\(1\le g\le X\). This is a near-full-interval statement. It does not cover
\(H=X^{1/2+\delta}\) with fixed \(\delta>0\), and the former claim in that
range is withdrawn.

In the middle range the paper imports an averaged statement (Theorem 1.3,
§4): for \(X^{1/2+\delta}\le H\le X^{1-\varepsilon_1}\), the same two-sided
asymptotic with the same main term holds on average over both the interval
position \(x\in(X,2X]\) and the shift \(1\le g\le G\), with
\(G\le H^{1-\varepsilon_2}\). The source is an unrefereed preprint
[PSW2025], whose printed constant formula contains a documented misprint;
the main constant \(\sigma_{-1}(g)/\zeta(2)\) is nevertheless proved
directly in §4.3, independently of that printed formula. Nothing is
asserted at a prescribed interval position, and no fixed shift is covered.

## 1. Statement

For an integer \(Y\ge1\), define the divisor minorant
\[
 g_Y(n):=\sum_{\substack{d\mid n\\d\le Y}}1.
 \tag{1.1}
\]
Clearly \(0\le g_Y(n)\le d_2(n)\) for every \(n\ge1\).

**Theorem 1.1.** Fix \(0<\theta<1\) and \(0<\rho<1\), and put
\[
 \delta:=\frac{\theta\rho}{2}.
\]
Then there is \(X_0=X_0(\theta,\rho)\) such that for every \(X\ge X_0\),
every integer \(H\) with
\[
 X^\theta\le H\le X,
\]
every \(x\in[X,2X]\), and every integer \(1\le g\le X^\delta\), one has
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 \ge (1-\rho)^2\frac{\theta^2}{4}\,
 \frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
 -o\!\left(H(\log X)^2\right).
 \tag{1.2}
\]
The factor \((1-\rho)^2\) can be replaced by \(1-o(1)\) by choosing
\(\rho=\rho(X)\to0\) slowly; then \(\delta=\theta\rho(X)/2\) is a
subpower shift range. For fixed \(\rho>0\), \(\delta\) is a positive
constant depending only on \((\theta,\rho)\).

**Consequence.** For every fixed \(\theta\in(0,1)\),
\[
 \sup_{0<\rho<1}\ \liminf_{X\to\infty}
 \min_{\substack{X^\theta\le H\le X\\x,\;1\le g\le X^{\theta\rho/2}}}
 \frac{\sum_{x<n\le x+H}d_2(n)d_2(n+g)}
      {H(\log X)^2\sigma_{-1}(g)}
 \ge \frac{\theta^2}{4\zeta(2)}.
 \tag{1.3}
\]

Taking \(\rho=\rho(X)=1/\log\log X\to0\) gives a parameter-free form:
for every fixed \(\theta\in(0,1)\), for all sufficiently large \(X\),
all \(X^\theta\le H\le X\), all \(x\in[X,2X]\) and all
\(1\le g\le X^{\theta/(2\log\log X)}\),
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 \ge (1-o(1))\frac{\theta^2}{4}\,
 \frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.
\tag{1.4}
\]

**Theorem 1.2' (corrected near-full-interval asymptotic).**
For every fixed \(0<\eta<1\), all sufficiently large \(X\), all
\(x\in[X,2X]\), all
\[
 \frac{X}{(\log X)^{2-\eta}}\le H\le X,
\]
and all integers \(1\le g\le X\),
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 = \frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
 \left(1+O_\eta\!\left(\frac1{(\log X)^\eta}\right)\right).
 \tag{1.5'}
\]
The implied constant is independent of \(x,H,g\). This is an asymptotic
formula for the true shifted correlation, but only for intervals of length
at least \(X/(\log X)^{2-\eta}\). It does not assert anything for
\(H=X^{1/2+\delta}\) with fixed \(\delta>0\).

**Theorem 1.3 (averaged all-window asymptotic in the middle range; imported).**
Fix \(\delta\in(0,1/2)\) and \(\varepsilon_1,\varepsilon_2\in(0,1)\). For all
sufficiently large \(X\), all \(H\) with
\[
 X^{1/2+\delta}\le H\le X^{1-\varepsilon_1},
\]
and all \(G\) with
\[
 (\log X)^{2000\log 2}\le G\le H^{1-\varepsilon_2},
\]
one has
\[
 \sum_{X<x\le 2X}\ \sum_{1\le g\le G}
 \Bigl|\sum_{x<n\le x+H}d_2(n)d_2(n+g)
 -\frac{\sigma_{-1}(g)}{\zeta(2)}\,H(\log X)^2\Bigr|
 = o\bigl(XHG(\log X)^2\bigr).
 \tag{1.6}
\]
Consequently, for every fixed \(\varepsilon\in(0,1)\) there is a set
\(E_\varepsilon\subseteq(X,2X]\times[1,G]\) with
\(|E_\varepsilon|=o_{\delta,\varepsilon_1,\varepsilon_2,\varepsilon}(XG)\)
such that for every \((x,g)\notin E_\varepsilon\),
\[
 \Bigl|\sum_{x<n\le x+H}d_2(n)d_2(n+g)
 -\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2\Bigr|
 \le\varepsilon\cdot\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.
 \tag{1.7}
\]
(This is the standard "for all but \(o(XG)\) pairs, the asymptotic holds with
relative error \(o(1)\)"; the \(o(1)\) is quantified per tolerance
\(\varepsilon\), not along a sequence of exceptional sets.) Theorem 1.3 is
proved in §4 by importing [PSW2025, Theorem 1.2], an unrefereed preprint.
It is an averaged statement: nothing is asserted at a prescribed interval
position \(x\), no fixed shift \(g\) is covered, and the withdrawn former
Theorem 1.2 is not restored.

## 2. The coprime harmonic sum

For \(Z\ge1\), put
\[
 S(Z):=\sum_{\substack{a,b\le Z\\(a,b)=1}}\frac1{ab},
 \qquad L:=\log Z.
 \tag{2.1}
\]

**Lemma 2.1.** There is an absolute constant \(C>0\) such that
\[
 S(Z)=\frac1{\zeta(2)}L^2+O(1+L).
 \tag{2.2}
\]

*Proof.* Let \(\mathcal H(M):=\sum_{m\le M}1/m\). By Möbius inversion,
\[
 S(Z)=\sum_{n\le Z}\frac{\mu(n)}{n^2}\mathcal H\bigl(Z/n\bigr)^2.
\]
Using \(\mathcal H(y)=\log y+\gamma+O(1/y)\) and
\(\sum_{n\ge1}\mu(n)n^{-2}=1/\zeta(2)\), together with absolute convergence of
\(\sum_{n\ge1}\mu(n)(\log n)n^{-2}\), gives
\[
 S(Z)=\sum_{n\ge1}\frac{\mu(n)}{n^2}
   (L+\gamma-\log n)^2+O(L)
 =L^2\sum_{n\ge1}\frac{\mu(n)}{n^2}+O(L)
 =\frac{L^2}{\zeta(2)}+O(L).
\]
The extension of the finite sum to \(n\ge1\) costs
\(O(\sum_{n>Z}(\log n)^2/n^2)=O(L^2/Z)\). \(\square\)

## 3. The short-interval minorant correlation

Let \(I=(x,x+H]\), \(x\in[X,2X]\), and take
\[
 Y:=\sqrt H.
 \tag{3.1}
\]
Since \(H\ge X^\theta\), \(\log Y\ge\frac\theta2\log X\). Also
\(g\le X^\delta=X^{\theta\rho/2}\le Y^\rho\).

By CRT, for \(a,b\le Y\) the congruence
\(n\equiv0\pmod a,\ n\equiv g\pmod b\) is solvable if and only if
\((a,b)\mid g\); in that case it has
\[
 H\frac{(a,b)}{ab}+O(1)
 \tag{3.2}
\]
solutions in \(I\). Hence
\[
 \sum_{n\in I}g_Y(n)g_Y(n+g)
 =H\sum_{\substack{a,b\le Y\\(a,b)\mid g}}\frac{(a,b)}{ab}
 +O(Y^2).
 \tag{3.3}
\]
Write the double sum as
\[
 T_g(Y):=\sum_{\substack{a,b\le Y\\(a,b)\mid g}}\frac{(a,b)}{ab}
 =\sum_{d\mid g}\frac1d
   \sum_{\substack{a',b'\le Y/d\\(a',b')=1}}\frac1{a'b'}
 =\sum_{d\mid g}\frac1d S(Y/d).
 \tag{3.4}
\]
For \(d\mid g\) we have \(d\le g\le Y^\rho\), so
\(\log(Y/d)\ge(1-\rho)\log Y\). Lemma 2.1 therefore yields
\[
 \begin{aligned}
 T_g(Y)
 &\ge \frac1{\zeta(2)}\sum_{d\mid g}\frac{(\log(Y/d))^2}{d}
     -C\sum_{d\mid g}\frac{\log(Y/d)}d\\
 &\ge \frac{(1-\rho)^2}{\zeta(2)}(\log Y)^2\sigma_{-1}(g)
     -C\sigma_{-1}(g)\log Y.
 \end{aligned}
 \tag{3.5}
\]
The estimate \(g_Y(n)\le d_2(n)\) and (3.3) now give
\[
 \sum_{I}d_2(n)d_2(n+g)
 \ge \frac{(1-\rho)^2}{\zeta(2)}
   (\log Y)^2\sigma_{-1}(g)H
 -C\sigma_{-1}(g)H\log Y-C H.
 \tag{3.6}
\]
Here we used \(Y^2=H\). Since
\[
 \log Y=\tfrac12\log H\ge\tfrac\theta2\log X,
 \qquad
 \sigma_{-1}(g)\le\prod_{p\mid g}\frac1{1-1/p}\ll1+\log g\ll\log X,
\]
the last two terms are \(o(H(\log X)^2)\), uniformly in
\(x,g,H\). This proves (1.2).

### 3.1 Proof of the corrected theorem (Theorem 1.2')

Set
\[
 D_-:=\sqrt X,\qquad D_+:=2\sqrt X.
 \tag{3.7}
\]
For \(n\in I=(x,x+H]\) with \(x\ge X\), both \(n\) and \(n+g\) exceed
\(X\), so every divisor \(d\le D_-\) of either number is strictly below
its square root. Pairing \(d\) with \(m/d\) shows
\[
 d_2(m)\ge2g_{D_-}(m)\qquad(m=n\text{ or }n+g).
\]
On the other hand, \(n+g\le4X=D_+^2\). Divisors \(d>D_+\) map injectively
to \(m/d\le D_+\), so
\[
 d_2(m)\le2g_{D_+}(m)\qquad(m=n\text{ or }n+g).
\]
Consequently,
\[
 4g_{D_-}(n)g_{D_-}(n+g)
 \le d_2(n)d_2(n+g)
 \le4g_{D_+}(n)g_{D_+}(n+g).
 \tag{3.8}
\]

For \(D\in[D_-,D_+]\) and \(g\le X\), the CRT identity (3.3) gives
\[
 \sum_{I}g_D(n)g_D(n+g)=H\,T_g(D)+O(D^2),
 \qquad
 T_g(D)=\sum_{d\mid g}\frac1d S(D/d).
 \tag{3.9}
\]
The error is \(O(X)\). We evaluate \(T_g(D)\) uniformly in
\(D_-\le D\le D_+\). Put \(L_d:=\log(D/d)\). By (2.2), for \(d\le D\),
\[
 S(D/d)=\frac{L_d^2}{\zeta(2)}+O(1+L_d),
\]
while \(S(D/d)=0\) for \(d>D\). Hence
\[
 T_g(D)=\frac1{\zeta(2)}
 \sum_{\substack{d\mid g\\d\le D}}\frac{L_d^2}{d}
 +O\bigl(\sigma_{-1}(g)(1+\log X)\bigr).
 \tag{3.10}
\]
The sum is at most \((\log D)^2\sigma_{-1}(g)\). Fix an absolute
constant \(C\) such that \(\tau(g)\le\exp(C\log X/\log\log X)\) for
\(g\le X\). For the lower bound, choose \(K>2C\) and put
\(\delta:=K/\log\log X\). If
\(d\le D^\delta\), then \(L_d\ge(1-\delta)\log D\). Moreover,
\[
 \sum_{\substack{d\mid g\\d>D^\delta}}\frac1d
 \le\frac{\tau(g)}{D^\delta}=o(1),
\]
because \(\log D\ge\tfrac12\log X\), \(\log\tau(g)\le
C\log X/\log\log X\), and \(K>2C\). Therefore
\[
\begin{aligned}
 \sum_{\substack{d\mid g\\d\le D}}\frac{L_d^2}{d}
 &\ge(1-\delta)^2(\log D)^2
   \sum_{\substack{d\mid g\\d\le D^\delta}}\frac1d\\
 &=(1-o(1))(\log D)^2\sigma_{-1}(g).
\end{aligned}
\]
Combining the upper and lower bounds, uniformly for
\(D_-\le D\le D_+\) and \(g\le X\),
\[
 T_g(D)=\frac{\sigma_{-1}(g)}{\zeta(2)}(\log D)^2(1+o(1))
 +O\bigl(\sigma_{-1}(g)\log X\bigr).
 \tag{3.11}
\]
Since \(\log D=\tfrac12\log X+O(1)\),
\[
 4(\log D)^2=(\log X)^2(1+O(1/\log X)).
\]
Inserting (3.11) into (3.9), with \(D=D_-\) for the lower bound and
\(D=D_+\) for the upper bound, yields
\[
 \sum_{I}d_2(n)d_2(n+g)
 =\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2(1+o(1))
 +O(X).
\]
Finally, \(H\ge X/(\log X)^{2-\eta}\) implies
\[
 \frac{X}{H(\log X)^2}\le(\log X)^{\eta-2}.
\]
Since \(0<\eta<1\), this is \(O_\eta((\log X)^{-\eta})\). This proves
(1.5'), uniformly in \(g\le X\). \(\square\)

## 4. The averaged middle-range asymptotic (imported)

The two-sided asymptotic of Theorem 1.2' covers only near-full intervals;
in the middle range the two-cutoff pairing of §3.1 loses. This section
records the strongest statement the verified literature supplies there. The
shape and range come from an external theorem, quoted below; the main
constant is proved directly from the source's own residue definitions,
independently of a misprint in its printed constant formula.

### 4.1 The external theorem

We use [PSW2025, Theorem 1.2] (unrefereed preprint), quoted verbatim:

> Theorem 1.2. Let k, l ⩾ 2 be natural numbers and 0 < ε₁, ε₂ < 1 be small constants. Suppose that Φ(X) → ∞ arbitrarily slowly as X → ∞. Then, whenever (log X)^{Φ(X)} ⩽ H₁ ⩽ X^{1−ε₁} and (log X)^{1000k log k} ⩽ H₂ ⩽ H₁^{1−ε₂} one has
>
> Σ_{x∼X} Σ_{0<|h|⩽H₂} | Σ_{x<n⩽x+H₁} d_k(n) d_l(n+h) − c_{k,l,h} (log X)^{k+l−2} H₁ | = o(X H₁ H₂ log^{k+l−2} X),
>
> where c_{k,l,h} > 0 is some explicit constant defined in (4.22).

with the convention "we shall henceforth write x ∼ X to denote X < x ⩽ 2X".
The left side is a single double \(L^1\) sum over the \((x,h)\)-box
\((X,2X]\times(0,H_2]\); both averages are genuine.

**Hypothesis check.** Apply the theorem with \(k=l=2\), \(H_1=H\),
\(H_2=G\). The lower window bound is met because
\((\log X)^{\Phi(X)}\le X^{1/2+\delta}\) for all large \(X\) for any fixed
\(\delta>0\) and any \(\Phi(X)=o(\log X)\) (e.g. \(\Phi(X)=\log\log X\));
one application of the theorem therefore covers every \(H\) in the range
of Theorem 1.3 simultaneously. The upper bounds
\(H\le X^{1-\varepsilon_1}\) and \(G\le H^{1-\varepsilon_2}\) are the
theorem's own hypotheses, and
\((\log X)^{1000k\log k}=(\log X)^{2000\log 2}\le G\) is its lower bound
at \(k=2\). The theorem in fact reaches down to
\(H\ge(\log X)^{\Phi(X)}\), far below \(X^{1/2+\delta}\); the restriction
to the middle range is a weakening, not a limit of the method.

**Reduction.** The left side of (1.6) is the sub-sum of the theorem's left
side obtained by restricting \(h\) to \([1,G]\); every summand is
nonnegative, so the restriction only shrinks it. This gives (1.6) with
\(c_{g,2,2}\) in place of the main coefficient.

### 4.2 Two-sidedness by Markov

Fix \(\varepsilon\in(0,1)\) and put
\(m(x,g)=\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2\ge H(\log X)^2/\zeta(2)\)
(the constant is that of §4.3). By (1.6),
\[
 \#\{(x,g):|S(x,g)-m(x,g)|\ge\varepsilon\, m(x,g)\}
 \le\frac{o(XHG(\log X)^2)}{\varepsilon H(\log X)^2/\zeta(2)}
 = o_{\delta,\varepsilon_1,\varepsilon_2,\varepsilon}(XG),
\]
which is exactly (1.7) for this fixed \(\varepsilon\). One must not
diagonalize: a countable union of \(o(XG)\) exceptional sets need not be
\(o(XG)\), so the relative-error form is kept with \(\varepsilon\) as a
fixed per-statement tolerance.

### 4.3 The constant, proved directly (a misprint in [PSW2025])

PSW's printed eq. (4.18) contains a misprint: its second product ignores
the constraint \((n,q_1)=1\) in
\(F_{k,q_0,q_1}(s)=\sum_{(n,q_1)=1}d_k(q_0n)/n^s\). The leading coefficient
forced by PSW's own definition
\(P_{k,q_0,q_1}=\operatorname{Res}_{s=1}x^sF_{k,q_0,q_1}(s)/s\) is
\[
 a_{k,q_0,q_1}=(k-1)!^{-1}
 \prod_{p\mid q_0q_1}\Bigl(1-\frac1p\Bigr)^k
 \prod_{\substack{p\mid q_0,\ p\nmid q_1\\ p^i\|q_0}}
 \Bigl(\sum_{j\ge0}\frac{d_k(p^{i+j})}{p^j}\Bigr)
 \prod_{\substack{p\mid q_0q_1,\ p\mid q_1\\ p^i\|q_0}}d_k(p^i).
\]
(Check: \(F_{2,3,3}(s)=2\zeta(s)^2(1-3^{-s})^2\) has leading coefficient
\(8/9\), against \(5/3=(4/9)(15/4)\) from the printed (4.18) — the value \(7/3\) recorded
at round 89 mis-evaluated \(\sum_{j\ge0}d(3^{1+j})/3^j\) as \(21/4\) (the correct sum is
\(15/4\); corrected in the round-91 sweep, misprint verdict unchanged since
\(8/9\neq5/3\)). The all-order analogue of this constant evaluation — PSW's averaged
singular series \(c_{h,k,\ell}\) in closed form at every fixed \((k,\ell,h)\) — is
Theorem 7.1 of the companion paper
`docs/papers/short-interval-all-divisor-correlations.md` (§7).) With this correction —
which is the constant PSW's proof actually produces, since their argument
evaluates the residue-defined \(P\) — the sums in their (4.22) satisfy
\(A_2(q):=\sum_{q_0q_1=q}\mu(q_1)a_{2,q_0,q_1}/(q_0\varphi(q_1))=1/q\)
exactly, whence, with \(c_q(g)\) the Ramanujan sum,
\[
 c_{g,2,2}=\sum_{q\ge1}\frac{c_q(g)}{q^2}
 =\frac{\sigma_{-1}(g)}{\zeta(2)},
\]
the last step being the classical identity
\(\sum_q c_q(g)q^{-s}=\sigma_{s-1}(g)/\zeta(s)\) at \(s=2\). This was
verified in exact rational arithmetic (independent referee computation):
the local identity \((1-p^{-2})(1+p^{-1}+\cdots+p^{-a})\) holds for all
\(a\le20\) at the eleven primes
\(p\in\{2,3,5,7,11,13,17,19,23,29,31\}\), and the assembled Euler products
equal \(\sigma_{-1}(h)\prod_{p\le300}(1-p^{-2})\) exactly for every
\(h\le720\). Evaluation with the printed (4.18) mismatches from \(a=1\)
(e.g. \(p=3\), \(a=1\): \(1187/972\) against \(32/27\)), confirming the
misprint diagnosis.

Independent corroboration of the same normalization: Walsh's Theorem 1.1
[W2610] carries the singular series
\(\mathfrak S_{k,l}(h)=\prod_p(1-p^{-1})^{k+l-2}I_{p,h}\) with
\(I_{p,h}=\int_{\mathbb Z_p}d_k(p^{v_p(u)})d_l(p^{v_p(u+h)})\,du\); the
peer-reviewed [MRT2, Theorem 1.1(i)] gives
\(C_{k,l,h}=(\Gamma(k)\Gamma(l))^{-1}\prod_p\mathfrak S_{k,l,p}(h)\) with
the identical local factors, and [MRT1, Remark 1.2] quotes Ingham's
leading term \((6/\pi^2\sum_{d\mid h}1/d)\,t^2\) for \(P_{2,2,h}\) — that
is, \((\sigma_{-1}(g)/\zeta(2))t^2\). The \(p\)-adic local computation
\((1-t)^2I_{p,h}=(1-t^2)(1+t+\cdots+t^a)\) for \(p^a\|h\) (round-87 audit;
exact rational algebra) agrees prime by prime. PSW nowhere assert in their
text that \(c_{h,k,l}\) equals the (unnamed) leading coefficient of their
Conjecture 1.1; that indirect route is not used here.

### 4.4 Relation to the withdrawn Theorem 1.2

Theorem 1.3 delivers the withdrawn Theorem 1.2's asymptotic — same main
term, middle range — but only for all but \(o(XG)\) pairs
\((x,g)\), with \(g\le H^{1-\varepsilon_2}\le X^{(1/2+\delta)(1-\varepsilon_2)}\).
The missing object is a **localized dispersion bound**:
\[
 \sup_{x\in[X,2X]}\Bigl|\sum_{x<n\le x+H}d_2(n)d_2(n+g)-m(x,g)\Bigr|
 =o\bigl(H(\log X)^2\bigr)\qquad(\text{fixed } g).
\]
PSW's method controls only the \(L^1\)/\(L^2\) mass over the
\((x,h)\)-box (major-arc comparison plus a Plancherel-transferred
minor-arc second moment), which by design cannot exclude concentration of
the error on a sparse set of window positions. Differencing the global
binary additive-divisor asymptotic — best error \(O(X^{2/3+\varepsilon})\),
DI 1982, per [D1504, Theorem B] — against a main term of size
\(H(\log X)^2\approx X^{1/2+\delta}\log^2X\) leaves an exact gap of one
\(X\)-exponent \(1/6+\varepsilon-\delta\) plus a \((\log X)^2\) factor
(erratum, Round 92: this paragraph previously said the differencing route
"loses two powers of \(X\)", a quantitatively misleading phrase — at
\(\delta=1/8,\ \varepsilon=1/50\) the gap is only \(37/600\approx1/16\) of
an exponent; the correction is registered as C-49 in the report's
change-history section);
the Kloosterman/spectral large-sieve cancellation that would recover it on
every interval of length \(X^{1/2+\delta}\) is exactly the open problem on
which the former Theorem 1.2 foundered. No fetched source states a
pointwise result. The former Theorem 1.2 therefore remains withdrawn, and
Theorem 1.3 does not restore it; neither Theorem 1.3 nor Theorem 1.2'
approaches the twin-prime problem. The barrier statement itself — that no
inference from the global size bound \(|A_g-M_g|\le E\) alone can produce
pointwise window asymptotics in this range, with the exact class
supremum \(B^*=E(2X)+E(2X+H)\) attained by square-wave witnesses, and the
sharp Wigert trivial baselines — is proved in the companion note
[differencing-barrier.md](differencing-barrier.md) (Round 92, P239/P240).

## 5. Comparison with previous bounds and literature

1. The earlier model-based lower bound P224 gave
   \(c=\theta^2/16\) in front of
   \(\sigma_{-1}(g)/\zeta(2)\,H(\log X)^2\) for \(\theta<1/2\). The minorant
   argument above gives \((1-\rho)^2\theta^2/4\), i.e. up to four times
   the constant, and allows every fixed \(\theta\in(0,1)\). It is also
   elementary: no MRSTT approximant or second-moment input is needed.
2. Andrade–Smith [AS] study the long-range sums \(\sum_{n\le x}\) and use
   the minorants \(d_k(n,A)=\sum_{m\mid n,m\le n^A}d_{k-1}(m)\); in
   particular their Corollary 1.5 yields full-range lower bounds. The
   present theorem concerns arbitrary short intervals and uniform
   polynomial shift ranges, and uses the fixed-cutoff minorant \(g_Y\).
3. The short-interval lower bound (1.2) is one-sided. The corrected
   Theorem 1.2' is a two-sided asymptotic, but only for near-full
   intervals \(H\ge X/(\log X)^{2-\eta}\). Neither result approaches the
   twin-prime problem.
4. The constant \(\theta^2/4\) is the natural limit of the minorant
   argument with \(Y=H^{1/2}\): the mean of \(g_Y\) is about
   \(\log Y=\frac12\log X\), so its square gives \(1/4\). Taking
   \(Y>H^{1/2}\) makes the CRT error \(Y^2\) dominate for fixed
   \(H=X^\theta\) with \(\theta<1\). The corrected Theorem 1.2' uses
   the two cutoffs \(D_-=\sqrt X\) and \(D_+=2\sqrt X\), which is
   legitimate only in the near-full range where \(X=o(H(\log X)^2)\).
5. Theorem 1.3 extends the two-sided asymptotic into the middle range
   \(H\ge X^{1/2+\delta}\) (in fact far below), but its quantifiers are
   averaged over both the interval position and the shift, and its shape
   and range rest on an unrefereed preprint [PSW2025]. It is complementary
   to Theorem 1.2' (pointwise, near-full) and to the one-sided pointwise
   lower bounds (1.2): in the overlap region all give the same main term
   \(\sigma_{-1}(g)\zeta(2)^{-1}H(\log X)^2\).

## References

- [AS] J. C. Andrade and K. Smith, *The additive divisor problem and minorants of divisor functions*, arXiv:1903.01566; in particular Theorem 1.4 and Corollary 1.5 for the long-range minorant method.
- [PSW2025] J. Pliego, Y.-C. Sun and M. Wang, *Local divisor correlations in almost all short intervals*, arXiv:2503.02962v1 (2025). **Unrefereed preprint** (v1, submitted 2025-03-04); used only as the shape-and-range source for Theorem 1.3, with the misprint in its printed eq. (4.18) documented in §4.3.
- [W2610] M. N. Walsh, *Shifted convolutions of divisor functions*, arXiv:2610.40439v2; Theorem 1.1, the singular-series normalization anchor.
- [MRT1] K. Matomäki, M. Radziwiłł and T. Tao, *Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges*, Proc. Lond. Math. Soc. (3) 118 (2019), 284–350; Remark 1.2 (Ingham's leading term \((6/\pi^2\sum_{d\mid h}1/d)t^2\)).
- [MRT2] K. Matomäki, M. Radziwiłł and T. Tao, *Correlations of the von Mangoldt and higher divisor functions II. Divisor correlations in short ranges*, Math. Ann. 374 (2019), 793–840; Theorem 1.1(i), the peer-reviewed anchor for \(C_{k,l,h}\).
- [DI82a] J.-M. Deshouillers and H. Iwaniec, *An additive divisor problem*, J. London Math. Soc. (2) 26 (1982), no. 1, 1–14; cited bibliographically, via the fetched restatement [D1504, Theorem B] (global error \(O_\varepsilon(x^{2/3+\varepsilon})\)).
- [D1504] S. Drappeau, *Sums of Kloosterman sums in arithmetic progressions, and the error term in the dispersion method*, Proc. Lond. Math. Soc. (3) 114 (2017), 684–732.
