# Exact active-set integration for Stadlmann-type hybrid-support sieve weights

**Twinsieve Working Group**

**Status:** unreviewed research note, 2026-12-26. This is a methods note on
exact finite formulas and small-\(k\) checks for the hybrid-support sieve
functional of Stadlmann (arXiv:2608.31126v1). It does not prove the
twin-prime conjecture, does not claim a new bound for \(H_1\), and does not
claim priority for the underlying sieve method.

## Abstract

For the one-shell hybrid support used in Stadlmann's bounded-gap argument we
record an exact active-set decomposition of the paired marginal \(J_k(F)\).
The decomposition makes the cutoff structure explicit:
\[
 J_k(G,H)=\sum_{r=0}^{k-1}\binom{k-1}{r}
 \sum_{\alpha,\beta\in\{0,1\}}
 \int_{D_{r,\alpha,\beta}}G(s,u)H(s,v)\,ds\,du\,dv,
\]
where \(r\) counts the coordinates of the shared \((k-1)\)-tuple exceeding
\(\delta\), and \(\alpha,\beta\) indicate whether the last two coordinates
exceed \(\delta\).  We also record exact closed forms for the two clipped
simplices used in evaluating the integrals, and small-\(k\) exact checks.
The final parameters of the preprint give \(B_1=B_2=0.15\),
\(B_m=0.17\) for \(m\ge3\) and \(\delta=0.028\); in particular
\(m\delta\le0.17\) forces at most six large coordinates.  No \(k=49\)
\(L\)-function or sieve certificate is produced here.

## 1. One-shell hybrid support and its paired marginal

Let \(0<\delta<1\), \(A>\varepsilon>0\), and let
\(B_1,\ldots,B_k\) be nondecreasing positive bounds, with \(B_0=+\infty\).
Set
\[
 \mathcal T_k=\Bigl\{t\in[0,1]^k:
 A-\varepsilon\le |t|<A+\varepsilon,\quad
 \sum_{i\in I(t)}t_i\le B_{|I(t)|}\Bigr\},
 \qquad I(t)=\{i:t_i>\delta\}.
 \tag{1.1}
\]
This is the \(n=1\) shell of the definition in Stadlmann [S26], Definition 1:
the general support is a finite union of shells with parameters
\(\delta,A,B,\varepsilon\).  The final parameter set in [S26, §6.2] is
\[
 k=49,\qquad
 \varepsilon=\frac{3}{400},\qquad
 A=\frac{253}{1000},\qquad
 \delta=\frac{7}{250},
\]
\[
 B_1=B_2=\frac{3}{20},\qquad B_m=\frac{17}{100}\quad(m\ge3).
 \tag{1.2}
\]
Since \(m\delta\le17/100\) forces \(m\le6\), the condition
\(|I(t)|\le6\) is a direct consequence of (1.2).

For a symmetric polynomial \(F\) supported on \(\mathcal T_k\), put
\[
 I_k(F)=\int_{\mathcal T_k}F(t)^2\,dt,
\]
\[
 J_k(F)=\int_{\mathbb R^{k-1}}
 \Bigl(\int_0^1F(s,u)\mathbf 1_{\mathcal T_k}(s,u)\,du\Bigr)
 \Bigl(\int_0^1F(s,v)\mathbf 1_{\mathcal T_k}(s,v)\,dv\Bigr)\,ds,
 \tag{1.3}
\]
and \(M_k(F)=kJ_k(F)/I_k(F)\).  The functions in (1.3) are symmetric, so
\(J_k(F)\) is the same paired marginal as in Definition 5 of [S26].

## 2. Active-pattern decomposition

Write \(s=(t_1,\ldots,t_{k-1})\), let
\[
 r\in\{0,\ldots,k-1\},\qquad
 \alpha,\beta\in\{0,1\},
\]
and define \(D_{r,\alpha,\beta}\) by
\[
 \begin{gathered}
 s_i\in[\delta,1]\ (i\le r),\qquad s_i\in[0,\delta]\ (i>r),\\
 u\in[\delta,1]\ \text{if }\alpha=1,\quad u\in[0,\delta]\ \text{if }\alpha=0,\\
 v\in[\delta,1]\ \text{if }\beta=1,\quad v\in[0,\delta]\ \text{if }\beta=0,\\
 |s|\le A-\varepsilon,\qquad
 A-\varepsilon\le |s|+u<A+\varepsilon,\qquad
 A-\varepsilon\le |s|+v<A+\varepsilon,\\
 \sum_{i\le r}s_i+\alpha u\le B_{r+\alpha},\qquad
 \sum_{i\le r}s_i+\beta v\le B_{r+\beta}.
 \end{gathered}
 \tag{2.1}
\]
The two cap conditions are precisely the active-set cap in (1.1) for
\((s,u)\) and \((s,v)\); empty-index \(B_0\) is interpreted as \(+\infty\).
For \(r+\alpha>6\) or \(r+\beta>6\) the corresponding domain is empty by
(1.2).

**Proposition 2.1 (active-pattern decomposition).** For symmetric \(G,H\)
supported on \(\mathcal T_k\),
\[
 J_k(G,H)=
 \sum_{r=0}^{k-1}\binom{k-1}{r}\sum_{\alpha,\beta\in\{0,1\}}
 \int_{D_{r,\alpha,\beta}}G(s,u)H(s,v)\,ds\,du\,dv.
 \tag{2.2}
\]
*Proof.*  The map \(t\mapsto (t_1,\ldots,t_{k-1},t_k)\) is one-to-one.
Order the first \(k-1\) coordinates so that the set \(I(t)\cap\{1,\ldots,k-1\}\)
becomes the first \(r\) positions; there are \(\binom{k-1}{r}\) such choices
and symmetry removes the ordering.  The two last-coordinate cases are
\(\alpha,\beta\).  The total-sum condition in (2.1) is the condition
\(|t|\in[A-\varepsilon,A+\varepsilon)\) for both variables; \(|s|\le
A-\varepsilon\) follows from the lower bound for \(|s|+u\) and \(u\ge0\).
The two cap inequalities are the two copies of (1.1).  \(\square\)

At \(G=H=1\), (2.2) reduces to a finite sum of volumes of polytopes in
\(k+1\) variables.  For \(k\le4\), these volumes give the exact values in
§4.

## 3. Exact clipped-simplex integrals

The active set splits the support at \(t_i=\delta\).  All integrals below are
exact rational numbers; no numerical quadrature is involved.

The basic Dirichlet integral is
\[
 \int_{\Delta_k}t^a\,dt=\frac{\prod_i a_i!}{(k+|a|)!}.
 \tag{3.1}
\]
Let \(m=\lfloor1/\delta\rfloor\), and put
\[
 T_s(k)=\{t\in[0,\delta]^k:\ |t|\le1\}.
\]
For a multi-index \(a\in\mathbb N^k\), \(b\in\mathbb N\), and
\(J\subseteq\{1,\ldots,k\}\), let
\[
 P_J=\sum_{i\in J}\beta_i+\sum_{i\notin J}a_i.
\]
An inclusion-exclusion over the upper faces \(t_i\le\delta\) and the
Dirichlet integral (3.1) give
\[
 \begin{aligned}
 \int_{T_s(k)}t^a(1-|t|)^b\,dt
 &=
 \sum_{\substack{J\subseteq[k]\\ |J|\le m}}(-1)^{|J|}
 \sum_{\substack{0\le\beta_i\le a_i\\ i\in J}}
 \Bigl[\prod_{i\in J}\binom{a_i}{\beta_i}\Bigr]
 \delta^{\sum_{i\in J}(a_i-\beta_i)}\\
 &\qquad\qquad
 \times
 \frac{\bigl(\prod_{i\in J}\beta_i!\bigr)
      \bigl(\prod_{i\notin J}a_i!\bigr)b!}
      {(P_J+b+k)!}
 (1-|J|\delta)^{P_J+b+k}.
 \end{aligned}
 \tag{3.2}
\]
This is the polynomial \(F_s(k,a,b;\delta)\) obtained by box
inclusion-exclusion; it covers both \(b=0\) and \(b>0\).  Similarly, for
\[
 T_b(k)=\{t\in[0,1]^k:\ t_i\ge\delta,\ |t|\le1\}
\]
one has, for \(k\le m\),
\[
 \int_{T_b(k)}t^a(1-|t|)^b\,dt
 =
 \sum_{0\le\beta\le a}
 \prod_{i=1}^k\binom{a_i}{\beta_i}
 \delta^{|a|-|\beta|}
 \frac{\beta!\,b!}{(|\beta|+b+k)!}
 (1-k\delta)^{|\beta|+b+k},
 \tag{3.3}
\]
and \(T_b(k)=\varnothing\) for \(k>m\).  These are the coefficients denoted
\(C_{m,i}\) and \(D_{m,i}\) in [S26, §5.2]; (3.2)–(3.3) make the
\(b=0\) case explicit.

The active-pattern domains (2.1) reduce to (3.2)–(3.3) by
\(u=\delta+z\) on the large-coordinate part, inclusion-exclusion on the
small coordinates, and a finite binomial expansion of the total-sum
constraint.  This gives a finite rational expression for every
\((r,\alpha,\beta)\)-term in (2.2).  The transformation is exact, but its
direct implementation is exponential in \(k\) unless one uses the angular
reduction described below.

## 4. Exact small-\(k\) values and checks

For the final parameter set (1.2) and \(G=H=1\), the decomposition (2.2)
gives the following exact rational values of \(J_k(1)\):
\[
 J_2(1)=\frac{468719}{375000000},
 \qquad
 J_3(1)=\frac{9947101}{150000000000},
 \qquad
 J_4(1)=\frac{6084275149}{1875000000000000}.
 \tag{4.1}
\]
For the basis \([1,s,s^2]\) on \(\mathcal T_k\), the full \(3\times3\)
Gram matrices \(J_k(m_\lambda,m_\mu)\) at \(k=2,3,4\) were independently
computed by:

1. direct exact active-pattern piecewise polynomial integration;
2. exact polytope triangulation with `Fraction` arithmetic;
3. at \(k=2,3\), an independent U-cap angular-kernel implementation.

The three computations agree entry by entry.  At \(k=5\), the active-pattern
piecewise computation gives
\[
 J_5(1)=\frac{1135096063349239}{7680000000000000000000}
 =1.4779896658193219\ldots\times10^{-7},
 \tag{4.2}
\]
and the independent angular-kernel calculation reproduces the entries
\((0,0),(0,1),(0,2)\) of its Gram matrix exactly.  We do not claim an
independent full-matrix oracle for \(k=5\): an attempt to run the generic
polytope reference for \(k=5\) did not finish within one hour, while the
piecewise calculation took about 21 seconds.  The full \(k=5\) matrix is
therefore an exact-arithmetic candidate, not a fully independently confirmed
\(k=5\) reference.

The exact small-\(k\) checks also verify the active-set and cap endpoints
of (2.1): for \(r=1\) one has a tail correction after the
\(A-\varepsilon\) cutoff; for \(r=2,3\) the \(B_3,B_4\) endpoints are
different; and for \(r=4\) the bounds \(B_4,B_5\) must be kept distinct
even when their numerical values coincide at the final parameters.  A
direct pseudorandom quadrature is consistent with the exact values but is
not part of the proof.

## 5. An angular reduction and the size of the problem

For large \(k\), direct enumeration of (2.2) is not practical.  Write
\(Z=|s|\), let \(A_0=|a_{\le r}|\), \(B_0=|a_{>r}|\),
\(s=k-1-r\), and let \(x,y\) denote the last two coordinates.  Integrating
over the uniform distributions of the large and small \(s\)-coordinates
gives a four-dimensional kernel
\[
 \int_{\mathcal R_{r,s}^{\alpha,\beta}}
 U^{A_0+r-1}V^{B_0+s-1}x^p y^q\,dU\,dV\,dx\,dy,
 \tag{5.1}
\]
with
\[
 L_1\le U+V+x<H_1,\quad L_2\le U+V+y<H_2,\quad U+V\le M_0,
\]
\[
 U+\alpha x\le C_1,\quad U+\beta y\le C_2,\quad U,V,x,y\ge0,
\]
and the coefficients \(1/((r-1)!(s-1)!)\) from the Dirichlet angle
integrals.  The parameters \(L_i,H_i,M_0,C_i\) are the shifted shell
endpoints.  For the final data, the shifted inclusion-exclusion indices
satisfy \(r+j\le8\), and \((A,B,p,q)\) takes values in
\(\binom{2D+4}{4}\) states: \(111{,}930\) at \(D=19\) and \(163{,}185\)
at \(D=21\).  The resulting worst-case kernel count is about
\(40.6\times10^6\) (D19) or \(59.2\times10^6\) (D21).  Each kernel is
an exact two-dimensional polygon integral after integrating \(x,y\);
this is still far beyond the present Python implementation.  No \(B_{19}\)
basis, matrix, eigenvector or \(D\)-certificate for \(k=49\) is claimed.

## 6. Consistency notes on the preprint

Two transcription points in [S26] are worth recording; neither is used as a
new theorem about the published final bound.

1. In Definition 5 and on p.31 the \(K\)-terminal expression contains
   \(t'_k\) although the displayed measure is \(dt_1\cdots dt_k\), with no
   \(dt'_k\).  The proof (Lemma 1, p.6) uses a diagonal \(K_i\), which has no
   primed variable.  A proof-consistent diagonal reading is
   \[
   K_\partial(F)=
   \sum_m\int_{S_m\cap\{|(t_1,\ldots,t_{k-1})|>A_m-\varepsilon\}}
   F(t)^2\,dt.
   \tag{6.1}
   \]
   The final \(c_1=c_2=0\) route of [S26] does not use the \(K\)-term, so
   (6.1) does not affect the certificate discussed here.
2. The mixed block on p.33 has \(v_1+\cdots+v_r<D\) where only
   \(v_1,\ldots,v_s\) occur; the derivation in the same and following page
   uses \(V=\sum_{j\le s}v_j<D\).  This is the natural
   proof-consistent reading.  We do not use the mixed-block formula in the
   exact one-shell computations above.

## References

- [S26] J. Stadlmann, *Bounded gaps between primes*, arXiv:2608.31126v1
  (preprint, 2026), Definition 1, Definition 5, Lemma 1, §5.2 and §6.2.
- [M15] J. Maynard, *Small gaps between primes*, Ann. of Math. (2) **181**
  (2015), 383–413.
- [P14b] D. H. J. Polymath, *Variants of the Selberg sieve, and bounded
  intervals containing many primes*, Res. Math. Sci. **1** (2014), Art. 12.
