# Referee audit: ROUND70 / P222

**Verdict: ACCEPT WITH CORRECTIONS.**

The mathematical core is correct. The scope labels for P215 need correction.

## Counterexample

Let \(w(a)\) be independent Rademacher signs on \(I=\{1,\ldots ,H\}\), and use the stated zero-extension normalization
\[
\|w\|_{U^2(I)}^4=\frac{\sum_{a+b=c+d}w(a)w(b)w(c)w(d)}
{\sum_{a+b=c+d}1}.
\]
For \(2\le s\le H+1\), \(r(s)=s-1\), so
\(N=\sum_s r(s)^2\ge\sum_{s=2}^{H+1}(s-1)^2=H(H+1)(2H+1)/6\ge H^3/3\).

The expectation of a product of four signs is 1 exactly when every distinct
index occurs an even number of times (not merely when the total number of
minus signs is even). With \(a+b=c+d\), the four-index parity possibilities
are: all four equal, or two distinct indices each occurring twice. The latter
forces \(\{a,b\}=\{c,d\}\). Both ordered possibilities
\((c,d)=(a,b),(b,a)\) give \(2H^2\) tuples; the diagonal
\(a=b=c=d\) is counted twice, hence \(M=2H^2-H\). Therefore
\[
\mathbb E\|w1_I\|_{U^2(\mathbb Z)}^4=M,\qquad
\mathbb E\|w\|_{U^2(I)}^4=M/N\le6/H.
\]
By averaging, some sign \(w\) satisfies \(\|w\|_{U^2(I)}^4\le6/H\).
It has \(\|w\|_{L^4(I)}=1\). Put \(U=\|w\|_{U^2(I)}\) and
\(h=w/U\); homogeneity gives \(\|h\|_{U^2(I)}=1\). For the dual norm
\(\sup_{\|g\|_{U^2(I)}\le1}|\mathbb E_I(gw)|\),
\[
\|w\|_{U^{2,*}(I)}\ge |\mathbb E_I(hw)|
=\frac{\mathbb E_I(w^2)}{U}=\frac1U\ge(H/6)^{1/4}\to\infty.
\]
Thus the stated universal \(L^4\) bound is false, with no possible absolute
constant. All small-\(H\) endpoint conventions also work (\(H=1\) gives
\(U=1\)).

## Hausdorff--Young

Hausdorff--Young on \(\mathbb Z\to\mathbb T\) applies for \(1\le p\le2\):
\(\ell^p\to L^{p'}\). The proof uses \(p=4>2\) to assert
\(\|\widehat w\|_{L^{4/3}}\ll\|w\|_{\ell^4}\), which is invalid. The legal
\(p=4/3\) input gives only \(\|\widehat w\|_{L^4}\ll\|w\|_{\ell^{4/3}}\).
By embeddings it can still be paired, but gives only
\(\|w\|_{U^{2,*}(I)}\ll H^{1/4}\|w\|_{L^4(I)}\), which is sharp in order.
Hence “cannot pair” is slightly too strong, but the retraction is unaffected.

## Retraction scope

The original proofs of P216, P219, P220 and P221 all used the false universal
bound (P219 explicitly via ROUND67 §2.2); P220/P221 depend on P219. Their
proofs are therefore invalid. P222 gives no counterexample to their
\(d_2\)-correlation statements, so those statements remain not disproved.

**Mandatory wording correction.** P215 as originally stated in ROUND59 §0
has a \(d_2\)-specific (U): a polylog upper bound for
\(\|d_2(\cdot+g)\|_{U^{2,*}(I)}\). P222 refutes only the universal Lemma B
/(0.1), not that \(d_2\)-specific bound. Accordingly ROUND70's table and
REPORT's P215 row should say “原证撤回/未证” for P215(U), reserving
“已证伪” for the universal lemma (and C-48). Also P215(L) was not validly
disproved by ROUND59: its “independent” \(U^{2,*}\le L^\infty\) argument is
false by Referee #15's own counterexample in the same report, and its other
argument used the now-refuted universal bound. Thus P215(U) and P215(L), as
statements about \(d_2\), are both open after withdrawal; only universal
Lemma B is disproved.
