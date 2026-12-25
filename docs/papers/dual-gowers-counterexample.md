# A counterexample to the dual-Gowers bound for local \(U^2\)

**Mao Chen** (Twinsieve Working Group; software project: <https://github.com/MaoChen1980/twinsieve>)

**Status:** short correction note, 2026-12-25 (Round 70). Unreviewed; no DOI. This note refutes the universal auxiliary lemma used in the proof of P215 in the withdrawn preprint `short-interval-fixed-shift-correlations.md`.

## Abstract

Let \(I\subset\mathbb Z\) be an interval of length \(H\), let \(U^2(I)\) be the local Gowers norm obtained by zero-extension, and let \(U^{2,*}(I)\) be its dual norm. We prove that there is **no absolute constant** \(C\) such that
\[
 \|w\|_{U^{2,*}(I)}\le C\|w\|_{L^4(I)}
\]
for all intervals and all \(w:I\to\mathbb C\). In fact, for every \(H\ge1\) there is \(w:I\to\{\pm1\}\) with
\[
 \|w\|_{U^2(I)}^4\le \frac6H,\qquad
 \|w\|_{L^4(I)}=1,\qquad
 \|w\|_{U^{2,*}(I)}\ge (H/6)^{1/4}.
\]
The proof is a four-line fourth-moment computation for independent Rademacher variables. The erroneous in-repository proof applied Hausdorff–Young outside its range \(1\le p\le2\). This note records the counterexample and the resulting withdrawal of the proofs of P215/P216/P219–P221 in this repository. The \(d_2\)-specific estimate stated as P215(U) is **not** refuted by this counterexample; it loses its proof and is now open.

## 1. Definitions

For a finitely supported \(f:\mathbb Z\to\mathbb C\), following [MRTT-I, §1.2], put
\[
 \|f\|_{U^2(\mathbb Z)}^4
 :=\sum_{\substack{n_1,n_2,n_3,n_4\in\operatorname{supp}f\\
                   n_1+n_2=n_3+n_4}}
   f(n_1)f(n_2)\overline{f(n_3)f(n_4)}.
\]
For an interval \(I\) of length \(H\) and \(w:I\to\mathbb C\), extend \(w1_I\) and \(1_I\) by zero to \(\mathbb Z\), and define
\[
 \|w\|_{U^2(I)}:=\frac{\|w1_I\|_{U^2(\mathbb Z)}}{\|1_I\|_{U^2(\mathbb Z)}},
 \qquad
 \|w\|_{L^4(I)}^4:=\frac1H\sum_{n\in I}|w(n)|^4,
\]
\[
 \|w\|_{U^{2,*}(I)}
 :=\sup_{\|h\|_{U^2(I)}\le1}
   \left|\frac1H\sum_{n\in I}h(n)\overline{w(n)}\right|.
\]
The proof of P215 used the universal assertion that \(\|w\|_{U^{2,*}(I)}\le C\|w\|_{L^4(I)}\) with an absolute \(C\) for all finite \(I,w\). We refute this universal assertion.

## 2. The counterexample

**Theorem.** For every \(H\ge1\), let \(I=\{1,\dots,H\}\). There exists \(w:I\to\{\pm1\}\) such that
\[
 \|w\|_{U^2(I)}^4\le\frac6H,
 \qquad
 \|w\|_{U^{2,*}(I)}\ge\left(\frac H6\right)^{1/4}.
 \tag{2.1}
\]

*Proof.* Let \(w(n)\) be independent random signs \(\mathbb P(w(n)=\pm1)=1/2\). Put
\[
 T:=\{(a,b,c,d)\in I^4:a+b=c+d\},\qquad N:=|T|.
\]
For \(2\le s\le H+1\), the equation \(a+b=s\) has \(s-1\) solutions in \(I\).
Therefore
\[
 N=\sum_{s=2}^{2H}r(s)^2
 \ge\sum_{s=2}^{H+1}(s-1)^2
 =\frac{H(H+1)(2H+1)}6
 \ge \frac{H^3}{3}.
 \tag{2.2}
\]
By definition,
\[
 \|w1_I\|_{U^2(\mathbb Z)}^4
 =\sum_{(a,b,c,d)\in T}w(a)w(b)w(c)w(d).
\]
For independent signs, the expectation of this product is \(1\) precisely when
each index occurs an even number of times. Under \(a+b=c+d\), this is
equivalent to the multiset equality \(\{a,b\}=\{c,d\}\). The number of such
quadruples is
\[
 M=2H^2-H,
 \tag{2.3}
\]
because either \((c,d)=(a,b)\) or \((c,d)=(b,a)\), and the intersection
\(a=b=c=d\) has been counted twice. Consequently,
\[
 \mathbb E\|w1_I\|_{U^2(\mathbb Z)}^4=M,\qquad
 \|1_I\|_{U^2(\mathbb Z)}^4=N,
\]
and hence
\[
 \mathbb E\|w\|_{U^2(I)}^4
 =\frac{M}{N}\le\frac{2H^2}{H^3/3}=\frac6H.
\]
Since a nonnegative random variable has expectation at most \(6/H\), some
sign vector \(w\) satisfies \(\|w\|_{U^2(I)}^4\le6/H\). It also satisfies
\(\|w\|_{L^4(I)}=1\). Put \(h:=w/\|w\|_{U^2(I)}\). Then
\(\|h\|_{U^2(I)}=1\), so
\[
 \|w\|_{U^{2,*}(I)}
 \ge\left|\frac1H\sum_{n\in I}h(n)w(n)\right|
 =\frac1{\|w\|_{U^2(I)}}
 \ge\left(\frac H6\right)^{1/4}.
\]
This proves (2.1). \(\square\)

For \(H=3,4,5\), exhaustive enumeration of all \(2^H\) sign vectors confirms
\(\mathbb E\|w\|_{U^2(I)}^4=M/N=15/19,28/44,45/85\), respectively.

## 2.1 The sharp-order valid dual bound

The failure of the absolute \(L^4\)-bound leaves a correct dual estimate
with an explicit loss of \(H^{1/4}\). With probability-normalised \(L^2\),

**Theorem 2.1.** For every finite interval \(I\) of length \(H\ge1\) and
every \(w:I\to\mathbb C\),
\[
 \|w\|_{U^{2,*}(I)}\le H^{1/4}\|w\|_{L^2(I)}.
 \tag{2.4}
\]
Moreover, the exponent \(1/4\) and the factor \(H^{1/4}\) are sharp up to
an absolute constant: the sign vector from §2 has
\(\|w\|_{L^2(I)}=1\) and
\(\|w\|_{U^{2,*}(I)}\ge(H/6)^{1/4}\).

*Proof.* Let \(\|h\|_{U^2(I)}\le1\), and let \(G=h1_I\), \(W=w1_I\).
The definition of the local Gowers norm gives
\[
 \|\widehat G\|_{L^4(\mathbb T)}
 =\|G\|_{U^2(\mathbb Z)}
 \le\|1_I\|_{U^2(\mathbb Z)}
 \le H^{3/4}.
\]
By Plancherel, Hölder and the monotonicity of \(L^p\)-norms on the
probability space \(\mathbb T\),
\[
 \begin{aligned}
 \left|\frac1H\sum_{n\in I}h(n)\overline{w(n)}\right|
 &=\frac1H\left|\int_{\mathbb T}
   \widehat G(\alpha)\overline{\widehat W(\alpha)}\,d\alpha\right|\\
 &\le\frac1H\|\widehat G\|_{L^4(\mathbb T)}
              \|\widehat W\|_{L^{4/3}(\mathbb T)}\\
 &\le\frac1H H^{3/4}\|\widehat W\|_{L^2(\mathbb T)}\\
 &=\frac1H H^{3/4}\left(\sum_{n\in I}|w(n)|^2\right)^{1/2}
 =H^{1/4}\|w\|_{L^2(I)}.
 \end{aligned}
\]
Taking the supremum over \(h\) proves (2.4). \(\square\)

The bound is too weak to restore P216 blindly: for \(w=d_2(\cdot+g)\),
Shiu's upper bound gives \(\|w\|_{L^2(I)}\ll(\log X)^{3/2}\), so (2.4)
only gives a dual bound \(O(H^{1/4}(\log X)^{3/2})\); a matching
\(\asymp\) is not asserted (it would require a uniform short-interval
lower second moment not supplied by Shiu). Thus (2.4) loses a factor
\(H^{1/4}\), whereas the withdrawn argument claimed a polylogarithmic
dual norm.

## 3. Where the former proof failed

The argument for P215 reached
\[
 \left|\mathbb E_{I}h w\right|
 \le H^{-1}\|\widehat{h1_I}\|_{L^4(\mathbb T)}
       \|\widehat{w1_I}\|_{L^{4/3}(\mathbb T)}
\]
and then claimed
\[
 \|\widehat{w1_I}\|_{L^{4/3}(\mathbb T)}\ll \|w\|_{\ell^4(I)}.
 \tag{3.1}
\]
The Hausdorff–Young theorem on \(\mathbb Z\) is valid only for
\(1\le p\le2\) and gives \(\widehat f\in L^{p'}\) for \(f\in\ell^p\),
\(p'=p/(p-1)\). At \(p=4\) it yields the opposite-direction statement
\(\ell^{4/3}\to L^4\), not \(\ell^4\to L^{4/3}\). Thus (3.1) is invalid.
The counterexample above shows that no possible constant \(C\) repairs it.


## 4. Consequences

1. The universal dual-Gowers assertion used in the proof of P215 is false. (The \(d_2\)-specific estimate recorded as P215(U) is not refuted by this counterexample; its former proof is withdrawn and the estimate is open.)
2. The proof of P215 used this assertion as the sole estimate for the two
   cross terms in P216; accordingly P216 and its corollaries P219, P220 and
   P221 are withdrawn as unproved. Their stated conclusions have not been
   disproved by this note; they are open.
3. The model computation P212, the \(U^2\)-discorrelation input of
   Matomäki–Radziwiłł–Shao–Tao–Teräväinen, and unrelated results such as
   P213, P214 and P218 are not affected by this particular error.
4. A replacement estimate for
   \(\sum_{n\in I}(d_2(n)-d_2^\sharp(n))d_2(n+g)\)
   must use arithmetic structure (for instance divisor/hyperbola
   decompositions, Type I/II estimates, or maximal Gowers estimates), not a
   bound by \(\|d_2(\cdot+g)\|_{L^4}\).

## References

- [MRTT-I] K. Matomäki, X. Shao, T. Tao, J. Teräväinen, *Higher uniformity of arithmetic functions in short intervals I. All intervals*, Forum Math. Pi **11** (2023), e29; arXiv:2204.03754 — local \(U^s\) normalisation.
- [P215] Twinsieve project, Round 59 audit, `docs/ROUND59-cross-term-and-triage.md` — the now-refuted dual-Gowers argument.
- [ROUND70] Twinsieve project, `docs/ROUND70-retraction-dual-gowers.md` — full retraction record and ledger changes.
