# Round 36 note: parity detection by divisor moments

> **2026-12-26 audit retraction.** Section 5 below is not a valid sufficient-input theorem.
> See `tmp/round36/verifier2/audit_round36.md`: the stated error fails already for a diagonal
> divisor moment, the bounded-\(\Omega\) restriction is lost in the unrestricted expansion, and
> Selberg weights are majorants rather than evaluations. The corrected public note is
> `docs/papers/divisor-moment-parity-detectors.md` (revised 2026-12-26).

## 1. Bottom line

There is a genuine algebraic detection phenomenon, but Walsh's theorem and
even its proposed short/arithmetic-progression extensions do not by themselves
supply what a Selberg/Maynard sieve needs.

More precisely:

1. **Pointwise detection is possible.** For every fixed \(C\) there is an
   explicit rational polynomial \(P_C\), in the single variable \(d_2\)
   (equivalently a polynomial in \(d_1,\dots,d_m\) for any \(m\ge2\)), such
   that
   \[
   P_C(d_2(n))=1 \quad\text{if \(n\) is prime},\qquad
   P_C(d_2(n))=0 \quad\text{if \(n\) is composite and }\Omega(n)\le C.
   \]
   Thus the classical parity objection is not a pointwise prohibition on
   the *values* of divisor functions.
2. **The detector must be nonlinear.** There is no affine-linear
   \(P=c_0+\sum_{k=1}^m c_kd_k\) with this property, already for \(C=2\).
   The obstruction is an elementary three-line identity involving primes,
   products of two distinct primes and prime squares.
3. **Walsh's hypothesis is only bilinear.** Walsh (arXiv:2610.40439v2)
   proves, for fixed \(k,l\ge1\) and fixed \(h\ne0\),
   \[
   \sum_n\Phi(n/x)d_k(n)d_l(n+h)
   =\frac{\mathfrak S_{k,l}(h)}{(k-1)!(l-1)!}
     x(\log x)^{k+l-2}\int\Phi(u)\,du
     +O\!\left(x(\log x)^{k+l-2-\eta}\right).
   \]
   It is an unweighted, global-scale average, with no arithmetic-progression
   uniformity and no short-interval uniformity.  It does not include
   \(d_k(n+h)^2\) (diagonal powers), \(d_k(n)d_l(n)\) at the same argument,
   three or more shifts, or arbitrary products.
4. **Exact missing input.** To expand \(P_C(\tau(n+h_i))\) in a Selberg or
   Maynard quadratic form, one needs a uniform theorem for *joint* shifted
   divisor moments/products, with repeated shifts allowed and with the
   Selberg divisor weights inserted.  A convenient precise hypothesis is
   \((\mathrm{JC}_{R,\eta,\theta})\) below.  Nothing in Walsh's paper proves
   this, nor do the "further results" paragraph's speculative extensions
   prove it.
5. **Verdict on parity.** The argument is not blocked by the usual parity
   theorem: it uses exact divisor values, not just small-prime divisibility,
   and \(\tau(p)=2\) differs from \(\tau(pq)=4\).  But it does not
   unconditionally break parity: it replaces the parity barrier with a
   much stronger higher-order divisor-correlation/distribution problem.
   No unconditional prime-gap consequence is claimed here.

## 2. Definitions and the pointwise detector

Let
\[
d_k(n)=\sum_{d_1\cdots d_k=n}1,\qquad
d_k(n)=\prod_{p^a\parallel n}\binom{a+k-1}{a}
\quad\text{for }k\ge1,
\]
and put \(\tau=d_2\).  In particular \(d_1=1\), \(d_k(p)=k\), and
\[
\tau(n)=\prod_{p^a\parallel n}(a+1).
\]
For \(n\ge2\) let \(\Omega(n)=\sum_{p^a\parallel n}a\), counted with
multiplicity.  "Rough" below means all prime factors of \(n\) are \(>y\);
the argument is independent of \(y\).

For \(C\ge1\), define
\[
P_C(X):=\prod_{j=3}^{2^C}\frac{X-j}{2-j}.
\]
(For \(C=1\) the empty product is \(1\).  If \(n=1\) is included in the
rough set, multiply by \(X-1\); this does not affect the value at \(2\).)
Then \(P_C(2)=1\) and \(P_C(j)=0\) for every integer \(3\le j\le2^C\).

### Lemma 1 (pointwise prime detector on bounded-\(\Omega\) rough numbers)

If \(n\ge2\) is rough, \(\Omega(n)\le C\), and \(d_2(n)=\tau(n)\), then
\[
P_C(\tau(n))=\begin{cases}
1,&n\ \text{prime},\\
0,&n\ \text{composite}.
\end{cases}
\]

**Proof.**  A prime has \(\tau(p)=2\), so \(P_C(2)=1\).
If \(n\) is composite, then \(\tau(n)\ge3\).  Also, writing
\(n=\prod p_i^{a_i}\) with \(\sum a_i\le C\),
\[
\tau(n)=\prod_i(a_i+1)
\le \prod_i 2^{a_i}=2^{\sum_i a_i}\le 2^C.
\]
Thus \(\tau(n)\in\{3,\dots,2^C\}\), where \(P_C\) vanishes. ∎

This already answers the value-level question with \(m=2\) (or with
\(P_C\) viewed as a polynomial in \(d_1,\dots,d_m\)).  The higher divisor
functions are not needed pointwise.

For completeness, they do carry the whole exponent partition:
\[
d_k(n)=\prod_{a\ge1}
 \left(\frac{k(k+1)\cdots(k+a-1)}{a!}\right)^{e_a},
\qquad
e_a=\#\{p:v_p(n)=a\}.
\]
As a polynomial in \(k\), its root \(-j\) has multiplicity
\(\#\{a:a>j\}\), so the degree \(C\) polynomial is determined by
\(d_1(n),\dots,d_{C+1}(n)\) and recovers all \(e_a\).  This explains why
"multiple divisor moments" are informative, but it is not needed for
Lemma 1.

### Lemma 2 (no affine-linear detector)

For no \(m\ge1\) and rationals \(c_0,c_1,\dots,c_m\) can
\[
P=c_0+\sum_{k=1}^m c_kd_k
\]
satisfy \(P(d_1,\dots,d_m)=1\) at primes and \(0\) at all composite
rough numbers with \(\Omega\le2\).

**Proof.**  Write \(S_r=\sum_{k=1}^m c_kk^r\).  For a prime \(p\),
\(d_k(p)=k\), so the prime condition is
\[
c_0+S_1=1. \tag{1}
\]
For distinct primes \(p,q\), multiplicativity gives \(d_k(pq)=k^2\), so
\[
c_0+S_2=0. \tag{2}
\]
For a prime square, \(d_k(p^2)=\binom{k+1}{2}=\frac{k(k+1)}2\), so
\[
c_0+\frac{S_2+S_1}{2}=0. \tag{3}
\]
From (2), \(c_0=-S_2\).  Subtracting (2) from (3) gives
\((S_1-S_2)/2=0\), hence \(S_1=S_2\).  Then (1) gives
\(c_0+S_1=-S_2+S_1=0\), contradicting \(1\). ∎

For \(C=2\), a quadratic detector in \(\tau\) is
\[
P_2(\tau)=\frac{(\tau-3)(\tau-4)}{2},
\]
which equals \(1\) at \(\tau=2\) and \(0\) at \(\tau=3,4\).
Thus nonlinearity is not merely convenient; it is forced.

## 3. What Walsh actually supplies

Walsh, arXiv:2610.40439v2, Theorem 1.1, states the following.  For fixed
integers \(k,l\ge1\), fixed \(h\ne0\), and every
\(\Phi\in C_c^\infty((0,\infty))\), there is
\(\eta=\eta(k,l)>0\) such that
\[
\begin{aligned}
\sum_n\Phi(n/x)d_k(n)d_l(n+h)
={}&\frac{\mathfrak S_{k,l}(h)}{(k-1)!(l-1)!}
 x(\log x)^{k+l-2}\int_0^\infty\Phi(u)\,du\\
&\quad+O_{k,l,h,\Phi}\!\left(x(\log x)^{k+l-2-\eta}\right).
\end{aligned}
\tag{W}
\]
Here \(\mathfrak S_{k,l}(h)\) is the local Euler product in Walsh
(1.2).  The unweighted version follows with
\(\Phi=1_{(0,1]}\) (or by standard smoothing and summation by parts).

Scope matters:

* \(k,l\) are fixed; there is no uniformity when \(k,l\to\infty\).
* \(h\ne0\) is fixed.  There is no theorem here for \(h=0\), which is
  precisely the diagonal moment needed for \(d_2(n+h)^2\).
* The average is over \(n\lesssim x\) with a global smooth weight.  There
  is no arithmetic-progression uniformity \(n\equiv a\pmod q\), no
  \(q\)-average, and no short-interval estimate.
* It is a product of *one* \(d_k\) at each of two arguments.  It does not
  assert correlations of products
  \(d_{k_1}(n+h_1)\cdots d_{k_r}(n+h_r)\) with \(r\ge3\), nor powers
  \(d_k(n+h)^2\), nor a product together with a Selberg coefficient.
* The saving is a power of \(\log x\), not a power of \(x\).  In an
  AP-uniform theorem this would be far too weak without substantial new
  uniformity estimates.

The paper's "Further results" section suggests that the method may extend
to uniform shifts \(0<|h|\ll x^{1-\varepsilon}\) and to better error
terms.  These are stated as possibilities, not proved in the paper, and
none of them adds AP, short intervals, diagonal powers, or multi-point
products.

In particular, (W) with \(k=l=2\) gives the averaged shifted *square*
\(\tau(n)\tau(n+h)\), not \(\tau(n+h)^2\).

## 4. Why Walsh-type bilinear input cannot simply expand the detector

The expansion of \(P_C(\tau(n+h_i))\) contains \(\tau(n+h_i)^r\) for
\(r\) up to \(2^C-2\).  These are power moments at one argument, not a
product of two divisor values at distinct arguments.  They are also not a
finite linear combination of the functions \(d_k\): if a finite
combination matched \(\tau^2\) on all squarefree \(n\), evaluation at
squarefree \(n\) with \(r\) primes would require
\[
\sum_{k=1}^m c_k k^r=4^r\qquad\text{for all }r,
\]
forcing \(c_4=1\), all other \(c_k=0\) by Vandermonde; then at \(p^2\)
the values \(d_4(p^2)=10\) and \(\tau(p^2)^2=9\) disagree.
Thus diagonal products such as \(\tau^2\) genuinely introduce new
arithmetic functions.

If the proposed detection polynomial is used inside a Selberg weight,
the expansion is worse still.  A Selberg weight is a square of a divisor
sum, say
\[
w(n)=\Bigl(\sum_{d\mid n}\lambda_d\Bigr)^2,
\]
so one must also know sums of \(\tau(n+h_i)^r\) against the divisor
indicators \(1_{[d,e]\mid n}\), or equivalently non-multiplicative
twisted correlations.  Walsh's theorem has no such coefficient and no
AP summation.

Therefore: **"all fixed \(d_k\)" in the sense of bilinear Walsh
correlations is not enough.**  If by "all fixed divisor functions" one
means all *joint products/moments* uniformly in AP and short intervals,
then it includes the missing objects by definition; the rest of this note
specifies that version.

## 5. An exact sufficient missing-distribution statement

The following is a convenient formulation; it is *not* claimed to be
proved.  It isolates precisely the extra input needed by the
expansion-plus-sieve route.

### Hypothesis \(\mathrm{JC}_{R,\eta,\theta}\) (joint shifted divisor
correlations in AP and short intervals)

There exist fixed \(R\ge2\), \(\eta>0\), \(\theta>0\) such that for every
fixed \(2\le r\le R\), every \(k_1,\dots,k_r\ge2\), every fixed integer
shift tuple \((h_1,\dots,h_r)\) (repetitions are allowed), every smooth
\(\Phi\), and every \(A>0\), the quantity
\[
\sum_{\substack{x<n\le x+x^\eta\\ n\equiv a\pmod q}}
 \Phi(n/x)\prod_{j=1}^{r}d_{k_j}(n+h_j)
\]
has the expected singular-series/Selberg–Delange main term with an error
\(O_{A,r,k_j,\Phi}(x^\eta(\log x)^{-A})\), uniformly for
\(q\le x^{\theta-\varepsilon}\), \((a,q)=1\), and for all fixed
\(|h_j|\le x^{1-\varepsilon}\).  The bound should hold after the usual
Bombieri–Vinogradov averaging over \(q\) (and in the \(q\)-max form or
the \(\ell^1_q\) form that the chosen Selberg weight requires).

For \(P_C\), a natural choice is
\[
R=2^C-2,\qquad k_1=\cdots=k_r=2,
\]
with repeated shifts used for the diagonal powers.  To insert a
Maynard/GPY Selberg weight, one also needs the twisted version
\[
\sum_{n\equiv a(q)}\lambda_{d_1,\dots}\cdots
 \prod_{j=1}^r d_{k_j}(n+h_j),
\]
or, equivalently, uniformity of JC after finite linear combinations of
divisor-condition weights with the same \(q\)-bound.  A clean formulation
is to require JC after multiplication by every fixed Selberg-sieve
coefficient of level at most \(x^{\theta-\varepsilon}\).

If such a theorem were available, the algebraic expansion would be
legitimate: \(P_C(\tau(n+h_i))\) would put the prime detector on the same
footing as a usual \(\theta(n+h_i)\)-weight in the GPY/Maynard
quadratic form.  Completing the positivity/optimization step would still
be a separate theorem; this note does not claim it, nor any numerical
\(H_1\) consequence.

What Walsh proves is only (W): \(r=2\), one factor at each argument,
\(h_1\ne h_2\), no diagonal, no \(q\)-uniformity, no short interval, and
no Selberg weight.  Hence (W) is far from \(\mathrm{JC}_{R,\eta,\theta}\).

### A slightly weaker one-coordinate version

For a one-coordinate or one-prime detector one does not need all
multi-shift products; the following diagonal-moment version would already
be enough to average \(P_C(\tau(n+h))\) in AP:

\[
\sum_{\substack{x<n\le x+x^\eta\\n\equiv a(q)}}
 \Phi(n/x)\tau(n+h)^r
\]
uniform for \(q\le x^{\theta-\varepsilon}\), \(r\le R\), with the
expected main term and a power saving.  Classical global mean values of
\(\tau^r\) do not supply this AP/short uniformity, and Walsh's theorem
does not either.  A full bounded-gap/Maynard sieve needs the multi-shift
version above.

## 6. Is this a parity-barrier issue or a real escape route?

The classical Selberg parity obstruction concerns weights whose only
arithmetic information is which residue classes an integer avoids.  Under
that restriction primes and products of two large primes are not
distinguishable.  The detector \(P_C(\tau(n))\) uses different
information:
\[
\tau(p)=2,\qquad \tau(pq)=4,\qquad \tau(p^2)=3.
\]
So it is not a function of local small-prime divisibility alone, and the
classical parity theorem does not rule it out.  In this precise sense the
proposal is *not just* the old parity barrier.

There are two caveats:

1. It uses a new arithmetic statistic, so a proof with it would not be a
   purely Selberg-sieve proof; it would be a theorem about distribution
   of divisor moments combined with a sieve.  That is an escape from the
   *scope* of the parity theorem, not a refutation of it.
2. The required joint distribution statement is much stronger than
   Walsh's current theorem, and includes diagonal powers and
   multi-shift products.  In particular, knowing all fixed bilinear
   shifted correlations does not imply the needed nonlinear moments.
   Until \(\mathrm{JC}_{R,\eta,\theta}\) (or an equivalent weighted
   version) is proved, the construction does not give an unconditional
   parity detection or a bounded-gap improvement.

Thus the honest verdict is:

* **Yes**: finite prime-detector polynomials \(P_C(d_2)\) exist; multiple
  divisor values carry enough information; the old pointwise parity
  objection does not apply.
* **No, not from Walsh alone**: the given bilinear shifted correlations
  are not enough to expand such a polynomial in a Selberg weight.
* **Exact missing theorem**: a uniform short-interval,
  arithmetic-progression joint divisor-moment correlation theorem (with
  repeated shifts and allowed Selberg divisor weights), as formulated in
  §5.  This is currently an open/strong input, not a consequence of
  arXiv:2610.40439v2.

## 7. Short reference scope check

Walsh, *Shifted convolutions of divisor functions*,
arXiv:2610.40439v2:

* Theorem 1.1: fixed \(k,l\ge1\), fixed \(h\ne0\), smooth global average,
  leading term (W) and a logarithmic saving.
* §1.2.4: suggests, but does not prove, uniformity
  \(0<|h|\ll x^{1-\varepsilon}\) and a sharper error
  \(O_\varepsilon(x(\log x)^{\max\{k,l\}-2+\varepsilon})\).
* No arithmetic-progression theorem, no short-interval theorem, no
  arbitrary-product correlation, and no Selberg-weight theorem are
  stated.

## 8. Small algebraic checks

For \(C=2\):

```
n prime:       tau=2    -> P_2(2) = ((2-3)(2-4))/2 = 1
n=p^2:         tau=3    -> P_2(3) = 0
n=pq (p!=q):   tau=4    -> P_2(4) = 0
```

For an affine-linear polynomial in arbitrary \(d_1,\dots,d_m\), the
three equations (1), (2), (3) above are inconsistent.  Thus the
existence lemma cannot be reduced to a linear combination of the
available two-point bilinear terms.

No code, public-document edit, or numerical prime-gap claim is part of
this note.
