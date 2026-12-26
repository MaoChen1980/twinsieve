# Divisor-moment detectors: squarefree interpolation, prime-power obstruction, and a sieve-constant barrier

**Twinsieve Working Group**

**Status:** unreviewed research note, revised 2026-12-26. This note records two
elementary algebraic detectors and explains why they do not close the
twin-prime sieve step. It does **not** prove the twin-prime conjecture, gives
no new \(H_1\) bound, and does **not** establish a conditional reduction from
the divisor-correlation theorem of Walsh to a twin-prime asymptotic. The
earlier version of §4 claimed such a reduction; that claim is withdrawn after
an independent audit.

## Abstract

Let \(\tau=d_2\). For every fixed \(C\ge1\), the polynomial
\(P_C(X)=\prod_{j=3}^{2^C}(X-j)/(2-j)\) equals \(1\) at \(\tau(n)\) for a
prime \(n\) and \(0\) for a composite \(n\) with \(\Omega(n)\le C\). On
squarefree integers there is a linear detector: with the Lagrange coefficients
\(c_k=\ell_k'(0)\) on the nodes \(1,\dots,C+1\),
\[
 \sum_{k=1}^{C+1}c_kd_k(n)=1_{\Omega(n)=1}
 \qquad(n\ \text{squarefree},\ \Omega(n)\le C).
\]
On all integers this fails: \(d_k(p)=2d_k(p^2)-d_k(pq)\), so no fixed
affine-linear combination of the \(d_k\)'s detects the primes even among
numbers with \(\Omega\le2\). The polynomial detector remains valid, but it is
pointwise only.

We then examine the step from such a detector to a global count. Walsh's
theorem does give the asymptotic of any fixed linear combination of the
products \(d_k(n)d_l(n+2)\) with a smooth cut-off, but that global sum is
dominated by \(\Omega>C\) integers and is of order \(x(\log x)^{2C}\), not
\(x/(\log x)^2\). On the thin set of rough squarefree integers the exact
double-moment identity is
\[
 \sum_{k,l=1}^{C+1}c_kc_l
 \sum_{\substack{n\le x\cr n,n+2\ \text{rough and squarefree}}}
 d_k(n)d_l(n+2)=N_{1,1},
\]
where \(N_{1,1}\) is the number of prime pairs in that set. Evaluating each
moment by its expected main term does not preserve this exact cancellation.
A Selberg weight is only a majorant off the rough set, and its density
constant is not the twin-prime constant. Thus an arithmetic-progression
uniform Walsh theorem, even if available, would leave a separate
sieve-constant/cancellation problem. We state that problem explicitly rather
than claim a conditional proof.

## 1. A pointwise polynomial detector on bounded-\(\Omega\) integers

Write \(\Omega(n)\) for the number of prime factors counted with multiplicity
and \(\tau(n)=d_2(n)\) for the divisor function.

**Lemma 1.1.** Fix \(C\ge1\) and put
\[
 P_C(X)=\prod_{j=3}^{2^C}\frac{X-j}{2-j}.
\]
If \(n\ge2\) and \(\Omega(n)\le C\), then
\[
 P_C(\tau(n))=
 \begin{cases}
 1,&n\text{ is prime},\\
 0,&n\text{ is composite}.
 \end{cases}
 \tag{1.1}
\]

*Proof.* If \(n\) is prime then \(\tau(n)=2\), and numerator and denominator
of \(P_C(2)\) agree. If \(n\) is composite then \(\tau(n)\ge3\), while
\[
 \tau(n)=\prod_i(a_i+1)\le\prod_i2^{a_i}=2^{\Omega(n)}\le2^C.
\]
Hence one numerator factor vanishes. \(\square\)

For \(C=1\) the product is empty and (1.1) is vacuous for composites; for
\(C\ge2\) the degree is \(2^C-2\). The hypothesis used is a bound on
\(\Omega(n)\), not roughness in a fixed prime range. This is a pointwise
identity only: it does not by itself provide a tractable mean value.

## 2. Squarefree linear detection and the prime-power obstruction

### 2.1. The squarefree case

If \(n\) is squarefree then \(d_k(n)=k^{\Omega(n)}\). Let
\(\ell_1,\dots,\ell_{C+1}\) be the Lagrange basis polynomials for the nodes
\(1,\dots,C+1\), and set
\[
 c_k:=\ell_k'(0)\qquad(1\le k\le C+1).
 \tag{2.1}
\]
For any polynomial \(Q\) of degree \(\le C\), interpolation gives
\(Q(t)=\sum_{k=1}^{C+1}Q(k)\ell_k(t)\); differentiating at \(t=0\) yields
\[
 \sum_{k=1}^{C+1}c_kQ(k)=Q'(0).
 \tag{2.2}
\]
Taking \(Q(t)=t^r\) gives \(\sum_kc_kk^r=\delta_{r,1}\). Consequently, for
squarefree \(n\) with \(\Omega(n)\le C\),
\[
 \sum_{k=1}^{C+1}c_kd_k(n)=1_{\Omega(n)=1}=1_{\{n\text{ prime}\}}.
 \tag{2.3}
\]
The first coefficients are
\[
 C=1:\quad (c_1,c_2)=(-1,1),\qquad
 C=2:\quad (c_1,c_2,c_3)=\Bigl(-\frac52,4,-\frac32\Bigr).
 \tag{2.4}
\]
The \(c_k\) are rational and depend only on \(C\); they are not bounded
independently of \(C\) and are not being proposed here as bounded Selberg
sieve coefficients. Off the squarefree set the same expression is not a
prime indicator: for \(C=2\) and \(n=p^2\),
\[
 \sum_{k=1}^{3}c_kd_k(p^2)
 =-\frac52\cdot1+4\cdot3-\frac32\cdot6=\frac12.
 \tag{2.5}
\]
Thus (2.3) must be used only where squarefreeness is already known or has
been imposed.

### 2.2. General integers: no fixed affine-linear detector

For every integer \(k\ge1\),
\[
 d_k(p)=k,\qquad d_k(pq)=k^2,\qquad d_k(p^2)=\frac{k(k+1)}2,
 \tag{2.6}
\]
and hence, identically in \(k\),
\[
 d_k(p)=2d_k(p^2)-d_k(pq).
 \tag{2.7}
\]
Suppose that a fixed finite affine-linear combination
\[
 Q(n)=c_0+\sum_{k=1}^{m}c_kd_k(n)
 \tag{2.8}
\]
were \(1\) at every prime and \(0\) at every composite \(n\) with
\(\Omega(n)\le2\). Put \(S_r=\sum_{k=1}^m c_kk^r\). Evaluating at a prime
\(p\), at a product \(pq\) of two distinct primes, and at \(p^2\) gives
\[
 c_0+S_1=1,\qquad c_0+S_2=0,\qquad
 c_0+\frac{S_1+S_2}{2}=0.
 \tag{2.9}
\]
The last two equations force \(S_1=S_2\), and the first then gives
\(c_0+S_1=-S_2+S_1=0\ne1\), a contradiction. Equivalently, (2.7) places the
value at a prime in the span of the values at numbers with \(\Omega=2\).

This is an algebraic degeneracy of the family \(\{d_k\}\): it concerns one
fixed finite linear functional on all integers. It says nothing about
coefficients depending on \(n\), nonlinear expressions, products of divisor
functions, or the squarefree identity (2.3). In particular, on squarefree
\(n\) one has \(\tau(n)^2=d_4(n)\) identically, so the following corollary is
again only a general-integer statement.

**Corollary 2.2.** For \(r\ge2\), \(\tau(n)^r\) is not a finite complex linear
combination of the functions \(d_k(n)\). Indeed, evaluating such an identity
at \(p,pq,p^2\) would require
\[
 \frac{4^r+2^r}{2}=3^r.
\]
But \((3+1)^r+(3-1)^r>2\cdot3^r\) for \(r\ge2\) (the \(j=2\) term in the
binomial sum is positive), so this fails. Also no fixed affine-linear
combination of \(d_k\)'s detects primes among all integers with
\(\Omega(n)\le2\), by (2.9).

## 3. What Walsh's theorem gives, and which global sum it gives it for

Walsh [W26, Theorem 1.1] proves, for fixed \(k,l\ge1\), fixed \(h\ne0\), and
fixed \(\Phi\in C_c^\infty((0,\infty))\),
\[
 \sum_n\Phi(n/x)d_k(n)d_l(n+h)
 =\frac{\mathfrak S_{k,l}(h)}{(k-1)!(l-1)!}
 x(\log x)^{k+l-2}\int_0^\infty\Phi(u)\,du
 +O_{k,l,h,\Phi}\!\left(x(\log x)^{k+l-2-\eta}\right)
 \tag{3.1}
\]
for some \(\eta=\eta(k,l)>0\). This is an asymptotic for a global smooth sum
with fixed \(k,l,h\). It gives no arithmetic-progression main term, no
uniformity in a modulus, no averaged error over moduli, no uniformity in
\(k,l\), and no control when \(\Phi\) degenerates to a sharp cut-off.

Let
\[
 A_C(n):=\sum_{k=1}^{C+1}c_kd_k(n).
 \tag{3.2}
\]
Expanding the product and applying (3.1) to each pair does give an asymptotic
for the smooth global sum
\[
 \sum_n\Phi(n/x)A_C(n)A_C(n+2)
 =\sum_{k,l\le C+1}c_kc_l\sum_n\Phi(n/x)d_k(n)d_l(n+2).
 \tag{3.3}
\]
So the obstruction is **not** that (3.1) cannot evaluate this finite linear
combination. It is that (3.3) is the wrong arithmetic object. By (2.3) the
summand equals \(1_{\{n,n+2\text{ prime}\}}\) only when \(n\) and \(n+2\)
are squarefree and have \(\Omega\le C\); outside that thin set \(A_C(n)\)
is not an indicator and can be negative or large. Indeed the \(k=l=C+1\)
term in (3.3) has main term of order
\[
 x(\log x)^{2C}
\tag{3.4}
\]
(it has the coefficient \(c_{C+1}^{2}>0\) and positive singular
series), so the global sum is dominated by unrestricted divisor correlations
and has size \(x(\log x)^{2C}\), not \(x/(\log x)^2\). Taking a sharp cutoff
\(n\le x\) instead of \(\Phi(n/x)\) is a separate smoothing issue, but it
cannot change this global main term.

Thus the global theorem, applied directly to the product of the two linear
detectors, does not count twin primes. The next section isolates the exact
identities which a successful restricted mean-value theorem would have to
respect.

## 4. The exact restricted-moment ledger

Let \(0<\alpha<1/2\) and put \(z=x^\alpha\). Take
\[
 C\ge\frac1\alpha,
 \tag{4.1}
\]
and define the rough squarefree set
\[
 \mathcal S_z(x)=\{\,n+2\le x:\ (n(n+2),P(z))=1,\quad
 n\text{ and }n+2\text{ squarefree}\,\}.
\tag{4.2}
\]
For \(n\in\mathcal S_z(x)\), every prime factor of \(n(n+2)\) is \(>z\);
hence \(\Omega(n)\) and \(\Omega(n+2)\) are both \(<1/\alpha\le C\). Define
\[
 N_{r,s}:=\#\{n\in\mathcal S_z(x):\ \Omega(n)=r,\ \Omega(n+2)=s\},
 \qquad
 M_{k,l}:=\sum_{n\in\mathcal S_z(x)}d_k(n)d_l(n+2).
\tag{4.3}
\]
Because both numbers are squarefree, \(d_k(n)d_l(n+2)=k^{\Omega(n)}l^{\Omega(n+2)}\).
Therefore, exactly,
\[
 M_{k,l}=\sum_{0\le r,s\le C}N_{r,s}k^r l^s.
 \tag{4.4}
\]
Applying the linear functional \(\sum_kc_k\) in both variables, and using
\(\sum_kc_kk^r=\delta_{r,1}\), gives the exact identity
\[
 \boxed{\ \sum_{k,l=1}^{C+1}c_kc_lM_{k,l}=N_{1,1}.\ }
 \tag{4.5}
\]
Here \(N_{1,1}\) is the number of twin-prime pairs \(n,n+2\) in
\(\mathcal S_z(x)\). Since all prime factors exceed \(z=x^\alpha\), this
differs from \(\pi_2(x)\) only by \(O(z)\) pairs with a prime factor \(\le z\)
(and an \(O(1)\) endpoint convention). Thus
\[
 N_{1,1}=\pi_2(x)+O(x^\alpha).
 \tag{4.6}
\]
These identities are exact; they are the reason a termwise "expected main
term" argument must be checked with care.

**The accuracy ledger.** Suppose one replaces each \(M_{k,l}\) by a predicted
value \(M^*_{k,l}\), with errors \(E_{k,l}=M_{k,l}-M^*_{k,l}\). Then
\[
 N_{1,1}=\sum_{k,l\le C+1}c_kc_lM^*_{k,l}
 +\sum_{k,l\le C+1}c_kc_lE_{k,l}.
 \tag{4.7}
\]
Since the \(c_k\) are fixed for fixed \(C\), a sufficient condition for the
first sum to determine the twin-prime asymptotic is
\[
 E_{k,l}=o\!\left(\frac{x}{(\log x)^2}\right)
 \quad\text{for every }k,l\le C+1,
 \tag{4.8}
\]
or at least the same bound for the combined error in (4.7). Relative
asymptotics for the unrestricted moments do not provide (4.8). For example,
the unrestricted second moment satisfies
\[
 \sum_n\Phi(n/x)d_2(n)d_2(n+2)\asymp x(\log x)^2
 \qquad(\Phi\ge0,\ \Phi\not\equiv0\text{ smooth}),
\tag{4.9}
\]
an error \(o(x(\log x)^2)\) is much larger than \(x/(\log x)^2\). (The
sharp-cutoff form of (4.9) would require a smoothing argument not supplied by
[W26].) The exact
algebraic cancellation in (4.5) is invisible to such a relative main-term
expansion, because the terms with \(r\ge2\) or \(s\ge2\) cancel only in the
exact integer identity. Obtaining (4.8) is precisely the difficult
sieve-accuracy requirement.

**A small elementary reduction.** The condition that \(n\) and \(n+2\) be
squarefree in (4.2) is not the main obstruction. In fact, for fixed \(k,l\)
and \(z=x^\alpha\), and summing over \(n\le x\) such that **both \(n\) and
\(n+2\) are \(z\)-rough** but \(n\) or \(n+2\) is not squarefree,
\[
 \sum_{\substack{n\le x;\ n,n+2\ z\text{-rough}\\ n\text{ or }n+2\text{ not squarefree}}}
  d_k(n)d_l(n+2)=o\!\left(\frac{x}{(\log x)^2}\right).
 \tag{4.10}
\]
The hypothesis that *both* \(n\) and \(n+2\) are \(z\)-rough is essential:
if only \(n\) is required to be \(z\)-rough the statement is false, as the
contribution of primes \(n\le x\), \(n>z\), \(9\mid n+2\) alone is
\(\gg x/\log x\) (Dirichlet). To see (4.10), consider first the contribution
of those \(n\) with \(p^2\mid n\) for some \(p>z\). Writing \(n=p^2m\), using
\(d_k(p^2m)\le d_k(p^2)d_k(m)\) and
\(\max_{N\le x+2}d_l(N)\le x^{o(1)}\), we obtain
\[
 \sum_{\substack{n\le x\\p^2\mid n}}
 d_k(n)d_l(n+2)
 \ll_{k,l}\sum_{\substack{m\le x/p^2}}d_k(m)\,x^{o(1)}
 \ll_{k,l}\frac{x}{p^2}(\log x)^{k-1+o(1)}.
 \tag{4.11}
\]
Summing over primes \(p>z\) gives
\[
 \ll_{k,l} x(\log x)^{k-1+o(1)}\sum_{p>z}\frac1{p^2}
 \ll_{k,\alpha}x^{1-\alpha+o(1)}=o\!\left(\frac{x}{(\log x)^2}\right).
 \tag{4.12}
\]
The case \(p^2\mid n+2\) is the same after shifting \(n=p^2m-2\) — here the
roughness of \(n+2\) is what guarantees \(p>z\) — and using, for fixed
coprime \(a,b\), the linear-progression first moment
\( \sum_{m\le X}d_k(am+b)\ll X(\log X)^{k-1}\). (This follows by writing
\(d_k(N)=\sum_{e\mid N}d_{k-1}(N/e)\) and using
\(\#\{m\le X:e\mid am+b\}\le X/e+O(1)\).) Thus only squarefree pairs
matter at the target scale. This justifies (4.2), but it does not supply the
required precision for the moments \(M_{k,l}\).

## 5. Three independent gaps in a naive AP-Walsh reduction

A natural candidate input would be a modulus-uniform version of (3.1).
For fixed \(\theta>0\), \(C\ge2\), and some \(\delta>0\), one might ask for all
\(1\le k,l\le C+1\), all \(q\le x^\theta\), and all reduced classes
\(a\bmod q\), an asymptotic
\[
 \sum_{\substack{n\le x\\ n\equiv a\pmod q}}d_k(n)d_l(n+2)
 =\mathfrak M_{k,l}(q,a)x(\log x)^{k+l-2}
 +O_{k,l,C,\theta,\varepsilon}\!\left(
 q^{-1+\varepsilon}x(\log x)^{k+l-2-\delta}\right),
 \tag{5.1}
\]
with a \(q\)-local main term, or an averaged quadratic-form version of it.
This is not a consequence of [W26]. Even granting (5.1) with unlimited
precision, however, the step to (4.5) has three independent defects.

**(G1) The error scale is insufficient.** The main term in (5.1) is of order
\(x(\log x)^{k+l-2}\), while (4.8) needs absolute error
\(o(x/(\log x)^2)\). Thus a fixed unspecified log-saving \(\delta>0\) is not
enough: already for \(k=l=1\) one needs \(\delta>2\), and for the displayed
\(k=l=2\) main term one needs \(\delta>4\). In general the requirement is
\(\delta>k+l\), before any additional smoothing or sieve analysis. A sieve
density factor lowers the main term and the error together; it does not
automatically produce absolute accuracy \(o(x/(\log x)^2)\).

**(G2) A Selberg weight is a majorant, not an evaluation, and the
constant is wrong.** Let \(W\) be a Selberg sieve weight for \(n(n+2)\).
It satisfies \(W(n)=1\) on the rough set and \(W(n)\ge0\) everywhere, so it
majorizes the rough indicator. For nonnegative test functions the Selberg
procedure gives an upper bound with a sieve constant; a lower-bound sieve
gives a smaller constant. Neither evaluates a restricted sum with the true
constant. The distinction is visible already for one variable. At
\(z=x^{1/2}\), the number of \(z\)-rough \(n\le x\) is
\(\pi(x)+O(1)\sim x/\log x\), whereas the naive local-density product is
\[
 x\prod_{p\le z}\Bigl(1-\frac1p\Bigr)\sim
 2e^{-\gamma}\frac{x}{\log x},
 \tag{5.2}
\]
a factor \(2e^{-\gamma}\approx1.123\) too large. For the pair \(n,n+2\) at
the same threshold, the analogous product differs from the true twin-prime
density by the factor \(4e^{-2\gamma}\approx1.261\). Thus a constant
computed from local densities is not automatically the twin-prime constant.
The detector is signed on non-rough integers, so a nonnegative majorant does
not even give a valid upper bound for its weighted sum without a separate
positivity argument.

**(G3) Termwise main terms destroy the exact cancellation.** Equations
(4.4)--(4.5) show that \(N_{1,1}\) is obtained from the \(M_{k,l}\) by an
exact cancellation of the contributions with \(r\ge2\) or \(s\ge2\). If one
only knows each unrestricted moment up to a relative \(o(1)\) error, the
combination of those errors is still much larger than \(x/(\log x)^2\)
(e.g. (4.9)). Moreover (4.4) says that \(M_{k,l}\) is a polynomial in
\((k,l)\) with integer coefficients \(N_{r,s}\); any substitution used to
extract \(N_{1,1}\) must reproduce this polynomial structure, whereas a
smooth local-density main term does not do so in general. The cancellation in (4.5) is an identity between exact
counts, not a consequence of the leading terms of the separate moment
asymptotics. Without an additional estimate meeting (4.8), the detector
does not turn an AP main-term theorem into a twin-prime theorem.

These gaps are not removed by the choice of parameters. In addition, taking
the Selberg level \(R\asymp z\) would put the sieve parameter
\(s=\log(R^2)/\log z=2\) at the boundary value. To move away from the
boundary one needs \(R>z\) while keeping \(R^2\le x^\theta\), for example
\(z=x^\alpha\) with \(\alpha<\theta/2\) and \(R\le x^{\theta/2}\).
This parameter adjustment does not repair (G1)--(G3). In particular,
"any positive \(\theta\)" would only be a parameter remark for a
hypothetical theorem; it cannot repair the three gaps.

## 6. Conclusion and status

The exact results of this note are:

1. a pointwise polynomial detector \(P_C(\tau(n))\) on \(\Omega(n)\le C\);
2. a squarefree linear detector \(c_k=\ell_k'(0)\), with the explicit
   off-squarefree warning (2.5);
3. the prime-power identity \(d_k(p)=2d_k(p^2)-d_k(pq)\) and the resulting
   no-go for fixed affine-linear detectors on all integers;
4. the exact restricted double-moment identity (4.5), the accuracy ledger
   (4.7)--(4.8), and the elementary squarefree reduction (4.10).

The conceptual conclusion is negative but precise. The global Walsh theorem
applied to the product detector yields a sum of order \(x(\log x)^{2C}\);
the thin rough-squarefree object relevant to twin primes is different. A
hypothetical AP-uniform Walsh theorem would have to be supplemented by
absolute accuracy at the twin-prime scale to preserve the exact cancellation
in (4.5). A Selberg majorant does not supply that accuracy, and its density
constant is not the twin-prime constant. Thus the proposed route does not
break the parity obstruction; it relocates it to the evaluation of sifted
divisor correlations.

We make no unconditional assertion about twin primes, bounded gaps, \(H_1\),
or short-interval twin correlations. In particular, no conditional
implication \(\mathrm{APW}\Rightarrow\pi_2(x)\sim C_{\mathrm{tw}}x/(\log x)^2\)
is claimed in this note.

## References

- [W26] M. N. Walsh, *Shifted convolutions of divisor functions*,
  arXiv:2610.40439v2 (preprint, 2026), Theorem 1.1 and §1.2.4.
- [S47] A. Selberg, *On an elementary method in the theory of primes*,
  Norske Vid. Selsk. Forh. Trondhjem **19** (1947), 64--67.
- [IK04] H. Iwaniec and E. Kowalski, *Analytic Number Theory*,
  AMS Colloquium Publications **53** (2004), sieve chapters.
