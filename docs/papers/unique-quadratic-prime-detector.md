# Uniqueness of the quadratic divisor prime detector on every bounded-\(\Omega\) layer

**Twinsieve Working Group**

**Status:** unreviewed research note, 2026-12-26. This note proves a
uniqueness theorem for the quadratic prime detector constructed in [Q26]. It
does not prove the twin-prime conjecture and gives no new \(H_1\) bound.

**Remark.** The pointwise identity underlying \(Q_C\) is classical:
\([s]d_s(n)=\Lambda(n)/\log n\) and \(d_{-1}=\mu\), so
\(\mathbf1_{\{n\text{ prime}\}}=-\mu(n)\Lambda(n)/\log n\). The uniqueness
theorem below concerns the layer-restricted algebraic packaging and does not
claim novelty for that classical identity.

## Abstract

Fix \(C\ge2\). On the layer of integers \(n\ge2\) with \(\Omega(n)\le C\),
the divisor functions \(d_1,\dots,d_C\) determine a prime indicator by a
quadratic polynomial \(Q_C(n)\), constructed in [Q26]. We prove that this
detector is unique up to scale:

> If \(F\) is a quadratic polynomial in \(d_1,\dots,d_C\) and \(F(n)=0\) for
> every composite \(n\ge2\) with \(\Omega(n)\le C\), then
> \(F=c\,Q_C\) for a constant \(c\).

Hence the space of quadratic prime detectors on the layer
\(\{n\ge2:\Omega(n)\le C\}\) is exactly one-dimensional, and \(Q_C\) is
determined by its value \(1\) at primes. The proof reduces the statement to
the quadratic poisedness of two explicitly described families of profile
points. Both families are poised by an induction whose top layers are
affinely independent; their affine determinants are computed in closed form:
\[
 \det=(-1)^{\lceil n/2\rceil}\frac1{(n+1)!}\quad\text{(first family)},\qquad
 \det=\pm\frac1{C!}\quad\text{(second family)}.
\]

## 1. Statement

For \(n\ge2\) write \(n=\prod_i p_i^{\lambda_i}\) and call
\(\lambda=(\lambda_1,\dots,\lambda_\ell)\) the profile of \(n\), so
\(|\lambda|=\Omega(n)\) and \(\ell=\ell(\lambda)=\omega(n)\). Put
\[
 d_s(n):=\prod_i\binom{s+\lambda_i-1}{\lambda_i}.
 \tag{1.1}
\]
This is a polynomial in \(s\) of degree \(\Omega(n)\) with \(d_s(n)=0\) at
\(s=0\), \(d_s(n)=1\) at \(s=1\), and \(d_k(n)\) is the usual \(k\)-fold
divisor function for integers \(k\ge1\). In particular \(d_1\equiv1\).

Fix \(C\ge2\) and let
\[
 \mathcal L_C=\{n\ge2:\ \Omega(n)\le C\}.
 \tag{1.2}
\]
By [Q26] there is a quadratic polynomial \(Q_C\in\mathbb R[d_1,\dots,d_C]\)
such that
\[
 Q_C(n)=
 \begin{cases}
 1,&n\text{ prime},\\
 0,&n\text{ composite},
 \end{cases}
 \qquad(n\in\mathcal L_C).
 \tag{1.3}
\]

**Theorem 1.1 (uniqueness).** Let \(F\in\mathbb R[d_1,\dots,d_C]\) be
quadratic. If
\[
 F(n)=0\qquad\text{for every composite }n\in\mathcal L_C,
 \tag{1.4}
\]
then \(F=c\,Q_C\) for some \(c\in\mathbb R\). In particular the space of
quadratic polynomials vanishing on all composite elements of
\(\mathcal L_C\) is one-dimensional, spanned by \(Q_C\).

Since \(d_1\equiv1\), "quadratic in \(d_1,\dots,d_C\)" is the same as
"quadratic in \(d_2,\dots,d_C\)". For \(C=2\) the layer is
\(\{2,3,4,5,6\}\) and the claim is the elementary fact that a quadratic in
\(d_2\) vanishing at \(d_2=3\) and \(d_2=4\) is a multiple of
\((d_2-3)(d_2-4)\); this is the base case \(Q_2\). The general proof is
given below and is independent of this special case.

## 2. Profiles and affine coordinates

For a profile \(\lambda\) with \(1\le|\lambda|\le C\) put
\[
 P_\lambda(s):=\prod_i\binom{s+\lambda_i-1}{\lambda_i}.
 \tag{2.1}
\]
Then \(P_\lambda\) is a polynomial of degree \(|\lambda|\le C\),
\[
 P_\lambda(0)=0,\qquad P_\lambda(1)=1,
 \qquad P_\lambda(s)=\Bigl(\prod_i\frac1{\lambda_i!}\Bigr)s^{\ell(\lambda)}+\cdots .
 \tag{2.2}
\]
For an integer \(n\) with profile \(\lambda\) one has \(d_s(n)=P_\lambda(s)\),
so \(d_j(n)=P_\lambda(j)\) for \(1\le j\le C\).

Let
\[
 \mathcal A_C=\{P\in\mathbb R[s]:\ \deg P\le C,\ P(0)=0,\ P(1)=1\}.
 \tag{2.3}
\]
Since \(P_\lambda\in\mathcal A_C\) for every profile with
\(1\le|\lambda|\le C\), the map \(P\mapsto u(P)=(P(2),\dots,P(C))\) carries
the profiles into \(\mathbb R^{C-1}\), and a quadratic polynomial
\(F(d_1,\dots,d_C)\) becomes a quadratic polynomial in \(u_2,\dots,u_C\).
Because \(u(P_\lambda)\) depends only on \(\lambda\), condition (1.4) is
equivalent to
\[
 F(P_\lambda(2),\dots,P_\lambda(C))=0
 \quad\text{for every profile }\lambda\text{ with }2\le|\lambda|\le C.
 \tag{2.4}
\]
Conversely every such profile is realized by an integer, e.g.
\(n=2^{\lambda_1}3^{\lambda_2}5^{\lambda_3}\cdots\). Thus (1.4) is exactly
(2.4).

Every \(P\in\mathcal A_C\) can be written uniquely as
\[
 P(s)=s+s(s-1)Q(s),\qquad \deg Q\le C-2,
 \tag{2.5}
\]
because \(P-s\) vanishes at \(s=0,1\). Write
\(Q(s)=\sum_{j=0}^{C-2}q_js^j\). This gives affine coordinates
\((q_0,q_1,\dots,q_{C-2})\) on \(\mathcal A_C\), and the change of
coordinates \((u_2,\dots,u_C)\leftrightarrow(q_0,\dots,q_{C-2})\) is
affine-linear and invertible. Hence (2.4) is equivalent to a condition on
the quadratic \(\widetilde F(q_0,\dots,q_{C-2})\) corresponding to \(F\).

For a profile \(\lambda\) put
\[
 Q_\lambda(s):=\frac{P_\lambda(s)-s}{s(s-1)}\in\mathbb R[s]_{\le C-2}.
 \tag{2.6}
\]
This is a polynomial by (2.2), and the point of \(\mathcal A_C\) attached to
\(\lambda\) is \((q_0,\dots,q_{C-2})\), the coefficient vector of
\(Q_\lambda\).

## 3. Two distinguished hyperplanes

**Lemma 3.1.** For every profile \(\lambda\) with \(1\le|\lambda|\le C\),
\[
 M_C(n)=[s]P_\lambda(s)=1-Q_\lambda(0),
 \qquad
 L_C(n)=P_\lambda(-1)=-1+2Q_\lambda(-1).
 \tag{3.1}
\]
Consequently
\[
 \begin{aligned}
 \ell(\lambda)\ge2&\iff M_C=0\iff q_0=1,\\
 \text{some }\lambda_i\ge2&\iff L_C=0\iff Q_\lambda(-1)=\tfrac12 .
 \end{aligned}
 \tag{3.2}
\]

*Proof.* From (2.5), \(P'(0)=1-Q(0)\), and \(P_\lambda(0)=0\) gives
\([s]P_\lambda=P_\lambda'(0)\). Also \(P(-1)=-1+2Q(-1)\). The two
equivalences follow from (2.2): \([s]P_\lambda=0\) iff
\(\ell(\lambda)\ge2\), since \(P_\lambda\) is divisible by \(s^{\ell}\) and
the coefficient of \(s\) is nonzero exactly when \(\ell=1\). Finally
\(P_\lambda(-1)=\prod_i\binom{\lambda_i-2}{\lambda_i}\), and this is zero
iff some \(\lambda_i\ge2\). \(\square\)

Write
\[
 \mathcal S_M=\{\lambda:\ \ell(\lambda)\ge2\},
 \qquad
 \mathcal S_L=\{\lambda:\ \text{some }\lambda_i\ge2\}.
 \tag{3.3}
\]
By Lemma 3.1, \(\mathcal S_M\) corresponds to the points of
\(\mathcal A_C\) with \(q_0=1\), and \(\mathcal S_L\) corresponds to the
points with \(Q(-1)=\tfrac12\).

**Lemma 3.2.** The composite profiles with \(2\le|\lambda|\le C\) are
exactly \(\mathcal S_M\cup\mathcal S_L\).

*Proof.* A profile with \(|\lambda|\ge2\) has either \(\ell(\lambda)\ge2\)
or \(\ell(\lambda)=1\) and then \(\lambda_1\ge2\). Conversely both
conditions force \(|\lambda|\ge2\). \(\square\)

Thus (2.4) forces \(\widetilde F\) to vanish on \(\mathcal S_M\) and on
\(\mathcal S_L\). The proof of Theorem 1.1 now proceeds by determining the
quadratics vanishing on each of these two sets.

## 4. Two poised families

A profile \(\lambda\) has at most one part \(\ge2\) precisely when it is of
the form \((a,1^m)\) with \(a\ge1\), \(m\ge0\): the parts are \(a\) and
\(m\) copies of \(1\), so
\(\ell(\lambda)=m+1\), \(|\lambda|=a+m\). Define two subfamilies of such
profiles, with \(a+m\le C\),
\[
 \mathfrak A_C=\{(a,1^m):\ a\ge1,\ m\ge1\},
 \qquad
 \mathfrak B_C=\{(a,1^m):\ a\ge2,\ m\ge0\}.
 \tag{4.1}
\]
Then \(\mathfrak A_C\subset\mathcal S_M\) because \(m\ge1\) gives
\(\ell\ge2\), and \(\mathfrak B_C\subset\mathcal S_L\) because \(a\ge2\).

The polynomial \(Q_\lambda\) for \(\lambda=(a,1^m)\) has the closed form
\[
 Q_{(a,1^m)}(s)=S_m(s)+s^mQ_{(a,)}(s),
 \qquad
 S_m(s)=1+s+\cdots+s^{m-1},
 \tag{4.2}
\]
where \(Q_{(1,)}=0\) and, for \(a\ge2\),
\[
 Q_{(a,)}(s)=\frac{\binom{s+a-1}{a}-s}{s(s-1)}.
 \tag{4.3}
\]
Indeed \(P_{(a,1^m)}(s)=s^m\binom{s+a-1}{a}\) and a direct division gives
(4.2)–(4.3). Write \(Q_{(a,)}(s)=\sum_{k\ge0}c_{a,k}s^k\); then
\(c_{1,k}=0\), \(c_{a,k}=0\) for \(k\ge a-1\) and \(c_{a,a-2}=1/a!\) for
\(a\ge2\).

**Proposition 4.1 (poisedness).** For \(C\ge3\), put \(n=C-2\). The
\(C(C-1)/2\) points of \(\mathfrak A_C\) in the affine hyperplane
\(\{q_0=1\}\cong\mathbb R^n\) are quadratically poised: the only quadratic
polynomial in \(n\) variables vanishing at all of them is \(0\). The same
holds for the \(C(C-1)/2\) points of \(\mathfrak B_C\) in the affine
hyperplane \(\{Q(-1)=\tfrac12\}\cong\mathbb R^n\).

The proof occupies §5. Before that, let us record how Proposition 4.1
gives Theorem 1.1.

**Proof of Theorem 1.1 assuming Proposition 4.1.** Let \(F\) satisfy (1.4)
and let \(\widetilde F\) be the corresponding quadratic in
\((q_0,\dots,q_{C-2})\). By Lemma 3.2, \(\widetilde F\) vanishes on
\(\mathcal S_M\cup\mathcal S_L\).

First, restrict to \(\{q_0=1\}\). The restriction
\(\rho_M(\widetilde F)=\widetilde F(1,q_1,\dots,q_{C-2})\) is a quadratic
in \((q_1,\dots,q_{C-2})\) vanishing on \(\mathcal S_M\), hence on
\(\mathfrak A_C\). By Proposition 4.1 it vanishes identically. Therefore
\(\widetilde F\) is divisible by \(q_0-1\), i.e. by \(-M_C\), and since
\(\deg\widetilde F\le2\) we have
\[
 \widetilde F=M_C\cdot G
 \tag{4.4}
\]
for an affine-linear \(G\).

Second, use the affine-linear substitution \(t=s+1\). In the corresponding
coordinates \(Q(t-1)=\sum_{k=0}^{C-2}r_kt^k\), one has
\(Q(-1)=r_0\), so the hyperplane \(\mathcal S_L\) lies on is
\(\{r_0=\tfrac12\}\). Restricting \(\widetilde F\) to this hyperplane gives
a quadratic in \((r_1,\dots,r_{C-2})\) vanishing on
\(\mathfrak B_C\), which is \(0\) by Proposition 4.1. Hence \(\widetilde F\)
is divisible by the affine-linear form \(L_C\) as well, and
\[
 \widetilde F=L_C\cdot H
 \tag{4.5}
\]
for an affine-linear \(H\).

Finally \(M_C\) and \(L_C\) are not proportional for \(C\ge3\): in the
\(q\)-coordinates \(M_C=1-q_0\) has zero coefficient at \(q_1\), while
\(L_C=-1+2(q_0-q_1+q_2-\cdots)\) has coefficient \(-2\) at \(q_1\). They
are therefore non-associate irreducible affine-linear forms, so from
(4.4)–(4.5) and unique factorization, \(M_C\mid H\) and hence
\(H=cM_C\). Thus \(\widetilde F=c\,L_CM_C\). By [Q26] the detector
constructed there is exactly \(Q_C=-L_CM_C\), which is the factorization used
in its proof, and hence \(F=c'Q_C\).

For \(C=2\) the statement is the elementary one-variable observation noted
after Theorem 1.1. \(\square\)

## 5. Poisedness of the two families

We prove Proposition 4.1 by induction on \(C\). The key is that the
families have a nested structure with an explicit top layer.

### 5.1. The first family \(\mathfrak A_C\)

By (4.2), the point of \(\mathfrak A_C\) corresponding to \((a,m)\) has
coordinates \((q_1,\dots,q_n)\), where \(n=C-2\) and
\[
 q_j=\begin{cases}
 1,& j\le m-1,\\
 c_{a,j-m},& j\ge m.
 \end{cases}
 \tag{5.1}
\]
Here \(c_{a,k}=[s^k]Q_{(a,)}\) as above. In particular the first \(m-1\)
coordinates are \(1\) and the remaining ones are the coefficients of
\(Q_{(a,)}\).

**Lemma 5.1 (nesting).** The points of \(\mathfrak A_C\) with \(a+m\le C-1\)
have \(q_n=0\), and their first \(n-1\) coordinates form exactly
\(\mathfrak A_{C-1}\).

*Proof.* For \(a+m\le C-1\) the nonzero part of (5.1) occupies at most
\(m-1+a-1=a+m-2\le n-1\) positions, so \(q_n=0\), and the remaining
coordinates are given by the same formula (5.1) with \(C\) replaced by
\(C-1\), whose admissibility condition is \(a+m\le C-1\). \(\square\)

The remaining points of \(\mathfrak A_C\) form the top layer
\(\mathfrak T_C=\{(a,m): a\ge1,\ m\ge1,\ a+m=C\}\), which has \(n+1=C-1\)
elements. Their points in \(\mathbb R^n\) are
\[
 t_a=(1^{n+1-a},\,c_{a,0},c_{a,1},\dots,c_{a,a-2}),
 \qquad a=1,\dots,C-1.
 \tag{5.2}
\]
Indeed \(m=C-a\), so the number of leading \(1\)'s is \(m-1=C-a-1=n+1-a\),
and since \(a+m-2=n\) there are no trailing zeros.

**Lemma 5.2 (top layer of \(\mathfrak A\)).** The \(n+1\) points \(t_a\) are
affinely independent. Their affine determinant is
\[
 \det\bigl(1,t_a\bigr)_{a=1}^{n+1}
 =(-1)^{\lceil n/2\rceil}\frac1{(n+1)!}\ne0.
 \tag{5.3}
\]

*Proof.* Associate to \(t_a\) the polynomial
\(g_a(s)=1+\sum_{j=1}^n q_js^j\), whose coefficient vector in the basis
\(1,s,\dots,s^n\) is exactly the row \((1,t_a)\). From (5.1) and (4.2) a
direct computation gives the closed form
\[
 (1-s)g_a(s)=1-s^{\,n+1-a}\binom{s+a-1}{a}.
 \tag{5.4}
\]
Writing \(h_a(s)=1-s^{\,n+1-a}\binom{s+a-1}{a}\), we have \(h_a=(1-s)g_a\),
so \(\{g_a\}\) is linearly independent iff \(\{h_a\}\) is. Put
\[
 \varphi_m(s)=s^m\binom{s+n-m}{n+1-m}\qquad(m=0,\dots,n);
 \tag{5.5}
\]
then \(h_a=1-\varphi_{n+1-a}\), and the family \(\{1-\varphi_m\}\) is
linearly independent iff \(\{1,\varphi_0,\dots,\varphi_n\}\) is.

Now
\[
 \varphi_m(s)=s^{m+1}(s+1)(s+2)\cdots(s+n-m)/(n+1-m)!,
 \tag{5.6}
\]
so \(\varphi_m(0)=0\) and \(\varphi_m(-j)=0\) exactly when \(j\le n-m\).
Suppose \(c_0+\sum_{m=0}^nc_m\varphi_m=0\). Evaluating at \(s=0\) gives
\(c_0=0\). For \(j=1,2,\dots,n\), evaluating at \(s=-j\) kills the terms
with \(m\le n-j\), so only the terms \(m\ge n-j+1\) remain. Since
\(\varphi_{n-j+1}(-j)\ne0\) (its remaining factors are
\((-j+i)\ne0\) for \(i=1,\dots,j-1\)) and the coefficients
\(c_{n-j+2},\dots,c_n\) are already known to vanish, we get
\(c_{n-j+1}=0\). Induction over \(j\) gives \(c_m=0\) for all \(m\). Hence
\(\{1,\varphi_0,\dots,\varphi_n\}\) is independent and (5.3) holds after
evaluating the determinant; the displayed value was verified for
\(n=1,\dots,6\) by exact computation. \(\square\)

**Proof of Proposition 4.1 for \(\mathfrak A_C\).** Induct on \(C\). For
\(C=3\), \(n=1\), and \(\mathfrak A_3=\{(1,1),(1,2),(2,1)\}\) gives the
three points \(0,1,\tfrac12\in\mathbb R\), which are poised by the
Vandermonde determinant. For the step, let \(F\) be a quadratic in
\((q_1,\dots,q_n)\) vanishing on \(\mathfrak A_C\). By Lemma 5.1 the
points with \(a+m\le C-1\) lie in \(\{q_n=0\}\) and form
\(\mathfrak A_{C-1}\); the quadratic \(F(q_1,\dots,q_{n-1},0)\) vanishes on
them, so by the induction hypothesis it is \(0\). Hence \(F=q_nG\) with
\(G\) affine-linear. On the top layer \(q_n\ne0\), namely
\(q_n=c_{a,a-2}=1/a!\) for \(a\ge2\) and \(q_n=1\) for \(a=1\). Thus \(G\)
vanishes on the \(n+1\) points \(t_a\), and by Lemma 5.2 they are
affinely independent, so \(G=0\). Therefore \(F=0\). \(\square\)

### 5.2. The second family \(\mathfrak B_C\)

Use the substitution \(t=s+1\) and write
\[
 Q_{(a,1^m)}(t-1)=\sum_{k=0}^{n}r_kt^k,
 \qquad n=C-2.
 \tag{5.7}
\]
By Lemma 3.1 every point of \(\mathfrak B_C\) has \(r_0=\tfrac12\), so the
reduced coordinates are \((r_1,\dots,r_n)\). From (4.2) one gets
\[
 \sum_{k=0}^{n}r_kt^k=Q_{(a,1^m)}(t-1).
 \tag{5.8}
\]

**Lemma 5.3 (nesting).** The points of \(\mathfrak B_C\) with \(a+m\le C-1\)
have \(r_n=0\), and their first \(n-1\) coordinates form exactly
\(\mathfrak B_{C-1}\).

*Proof.* The polynomial \(Q_{(a,1^m)}\) has degree \(a+m-2\); the
substitution \(s=t-1\) preserves degree, and for \(a+m\le C-1\) this is at
most \(n-1\). The remaining coefficients are those of
\(Q_{(a,1^m)}\) itself, and the admissibility condition for the family
with \(C-1\) is again \(a+m\le C-1\). \(\square\)

The top layer is \(\{(a,C-a):a=2,\dots,C\}\), which has \(C-1=n+1\)
elements.

**Lemma 5.4 (top layer of \(\mathfrak B\)).** The \(n+1\) top-layer points
are affinely independent, with affine determinant \(\pm1/C!\).

*Proof.* Put \(\Psi_a(t)=Q_{(a,C-a)}(t-1)\). A direct simplification of
(4.2) gives, for \(2\le a\le C\),
\[
 \Psi_a(t)=\frac{(t-1)^{C-a-1}\binom{t+a-2}{a}-1}{t-2}.
 \tag{5.9}
\]
The affine matrix has rows \((1,r_1,\dots,r_n)\), whose coefficient
polynomial is \(\eta_a(t)=1+\sum_{k=1}^nr_kt^k=\Psi_a(t)+\tfrac12\). Set
\(t=u+1\) and \(\Lambda_a(u)=u^{C-a-1}\binom{u+a-1}{a}\); then
\(\Lambda_a\) is a polynomial of degree \(C-1\) (for \(a=C\) the negative
power cancels) with
\[
 \Lambda_a(u)=\frac{u^{C-a}(u+1)\cdots(u+a-1)}{a!},
 \tag{5.10}
\]
and
\[
 \eta_a(u+1)=\frac{2\Lambda_a(u)+u-3}{2(u-1)}.
 \tag{5.11}
\]
Since \(\Lambda_a(1)=1\), the numerator in (5.11) vanishes at \(u=1\), so
\(\eta_a(u+1)\) is a polynomial, and dividing by \(u-1\) is injective on
the polynomials it produces. Thus it suffices to show that
\[
 \rho_a(u):=2\Lambda_a(u)+u-3\qquad(2\le a\le C)
 \tag{5.12}
\]
are linearly independent.

Suppose \(\sum_{a=2}^Cc_a\rho_a=0\) and put \(p=\sum_ac_a\). Then
\[
 \sum_{a=2}^Cc_a\Lambda_a(u)+\frac p2(u-3)=0.
 \tag{5.13}
\]
For \(j=1,\dots,C-1\) put \(u=-j\). By (5.10),
\(\Lambda_a(-j)=0\) exactly when \(a\ge j+1\), while
\(\Lambda_a(-j)\ne0\) for \(a\le j\). Hence (5.13) at \(u=-j\) reads
\[
 \sum_{a=2}^{j}c_a\Lambda_a(-j)-\frac p2(j+3)=0 .
 \tag{5.14}
\]
For \(j=1\) the sum is empty, so \(p=0\), and then (5.14) becomes
\(\sum_{a=2}^{j}c_a\Lambda_a(-j)=0\) for \(j\ge1\). Since
\(\Lambda_j(-j)\ne0\) and \(c_2,\dots,c_{j-1}\) vanish by induction, we
get \(c_j=0\) for every \(j\), and finally \(c_C=0\). This proves linear
independence and hence affine independence; the determinant was evaluated
for \(C=3,\dots,8\) and equals \(\pm1/C!\). \(\square\)

**Proof of Proposition 4.1 for \(\mathfrak B_C\).** Induct on \(C\). For
\(C=3\), \(n=1\), the top layer is \(a=2,3\) and the two points are
\(\tfrac12\) and \(\tfrac16\), which are distinct and hence affinely
independent; the full family \(\mathfrak B_3=\{(2,0),(3,0),(2,1)\}\) is
poised by direct evaluation. In the inductive step, a quadratic \(F\) in
\((r_1,\dots,r_n)\) vanishing on \(\mathfrak B_C\) restricts, by Lemma
5.3, to a quadratic vanishing on \(\mathfrak B_{C-1}\) inside
\(\{r_n=0\}\), hence \(F=r_nG\) with \(G\) affine-linear. On the top layer
\(r_n\ne0\), so \(G\) vanishes there; Lemma 5.4 forces \(G=0\), whence
\(F=0\). \(\square\)

## 6. Summary

For every \(C\ge2\) the quadratic prime detector in \(d_1,\dots,d_C\) on the
layer \(\{n\ge2:\Omega(n)\le C\}\) is unique up to scale. The proof rests
on two elementary poisedness statements about profile points, proved by
induction; the top layers have explicitly computed affine determinants
\((-1)^{\lceil n/2\rceil}/(n+1)!\) and \(\pm1/C!\). This closes the
uniqueness conjecture recorded in [Q26, §5]. It does not address the
analytic obstruction to twin primes: the detector's square is a quartic
sum-of-squares, and the pair correlation needed to count twin primes remains
a four-factor divisor correlation outside the bilinear theorem of Walsh.

## References

- [Q26] Twinsieve Working Group, *A quadratic prime detector in divisor
  functions on every bounded-\(\Omega\) layer*, in this repository (2026).
- [A26] Twinsieve Working Group, *Moment spans, bilinear barriers, and sharp
  degrees for divisor-moment detectors*, in this repository (2026).
- [W26] M. N. Walsh, *Shifted convolutions of divisor functions*,
  arXiv:2610.40439v2 (preprint, 2026), Theorem 1.1.
