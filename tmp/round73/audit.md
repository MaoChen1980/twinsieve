# Round 73 audit: arbitrary eta, Corollary 1.3 / P225

**Verdict: ACCEPT.** No mathematical correction is required.

## 1. Generalization of the model theorem

The proof works for every fixed \(0<\eta\le1/20\) with \(4\eta<\theta\).
The only places where the relation of \(\eta\) to \(\theta\) is needed are:

- \(\delta\le\eta/4<\eta/2\), hence \(d\le g\le X^\delta<R\) in
  Lemma 2.1 and the finite range \(R^4=o(H)\);
- \(\delta<\theta\), hence \(g\le X^\delta\le H\), used both for the
  shifted freezing error and for \(n+g\le3X\) eventually;
- \(R^4=X^{4\eta}<X^\theta\le H\), so the CRT error is absorbed.

All other assertions in Lemma 2.1 and Sections 3--4 require only
\(\eta\le1/20\) and \(\delta<\eta/2\). Constants are allowed to depend on
\(\eta\), and thresholds in \(X\) may depend on \(\theta,\kappa,\eta\).
The absolute \(O(\kappa)\) constant is still obtained by first weighting
the \(O_\eta(\sigma_0/R)\) term with its fixed constant \(C_\eta\), then
choosing \(X\) large enough that \(C_\eta\sigma_0/R\le\kappa\). Thus
\(4\eta<\theta\) is sufficient.

## 2. Improved pointwise bound

For \(n\in[X,3X]\), the only positive values of \(P_m(\log n)\) are
\(2\) (for \(m\le R\)) and \(\log n/(\eta\log X)-2\) (for
\(R<m\le R^2\)). Assuming \(\log X\ge1/\eta\),
\[
\frac{\log n}{\eta\log X}-2
\le \frac{1+\log3/\log X}{\eta}-2
\le \frac1\eta,
\]
the last inequality following from
\(\log3/\log X<2/\log X\le2\eta\); trivially \(2\le1/\eta\) since
\(\eta\le1/20\). This proves
\[
0\le P_m(\log n)\le\frac1\eta,\qquad
0\le d_2^\sharp(n)\le\frac1\eta d_2(n)
\quad(n\in[X,3X]).
\]
Thus \(d_2(n)d_2(n+g)\ge\eta^2d_2^\sharp(n)d_2^\sharp(n+g)\).
The restriction \(\log X\ge1/\eta\) is harmless because it is eventually
satisfied for fixed \(\eta\). As noted in Round 72, \(n+g\le3X\)
eventually follows from \(2X+2X^{1-\theta}\le3X\), i.e. \(X^\theta\ge2\).

Applying the model lower bound with relative error \(\le1/2\) therefore
gives prefactor \(\eta^2/2\), exactly the stated
\(c_{\theta,\rho}=\eta_\rho^2/2\).

## 3. Choice of eta and constants

For \(\theta\in(0,1/2)\), \(M_\theta=\min\{\theta/4,1/20\}\le1/20\).
For \(0<\rho<1\),
\[
\eta_\rho=(1-\rho)M_\theta
\]
satisfies \(0<\eta_\rho\le1/20\). If \(M_\theta=\theta/4\), then
\(4\eta_\rho=(1-\rho)\theta<\theta\); if \(M_\theta=1/20<\theta/4\),
then \(4\eta_\rho=(1-\rho)/5<\theta\). Hence the theorem applies.
The limiting best constant from this method is
\[
\lim_{\rho\to0^+}\frac{\eta_\rho^2}{2}=\frac{M_\theta^2}{2},
\]
as claimed. If one requires strict inequality \(\eta<\theta/4\) even
when \(\theta\le1/5\), the factor \((1-\rho)\) already supplies it.

The absorption argument remains valid: let \(C_{\rm abs}\) be the
absolute constant in Theorem 1.1; choose fixed \(\kappa_0>0\) with
\(C_{\rm abs}\kappa_0\le1/2\). The resulting
\(\delta=\delta(\theta,\rho)>0\) may depend on \(\rho\) (through
\(\eta_\rho\) and the choice of \(\kappa_0\)); this is allowed.

## 4. Maximum over shifts and Gronwall

Corollary 1.2 is uniform in every \(1\le g\le X^\delta\), so taking the
maximum over the finite set of admissible \(g\) gives
\[
\max_{g\le X^\delta}\sum_I d_2(n)d_2(n+g)
\ge c_{\theta,\rho}\frac{H(\log X)^2}{\zeta(2)}
   \max_{g\le X^\delta}\sigma_{-1}(g).
\]
Gronwall's theorem gives
\[
\max_{g\le G}\sigma_{-1}(g)=(e^\gamma+o(1))\log\log G.
\]
With \(G=X^\delta\), \( \log\log G=\log\log X+\log\delta\), and the
additive constant is \(o(\log\log X)\). Hence the resulting leading
constant is
\[
\frac{c_{\theta,\rho}e^\gamma}{\zeta(2)}
H(\log X)^2\log\log X(1+o(1)),
\]
exactly as in (1.3). No uniformity in \(g\) is lost, since the maximum is
over the same polynomial range covered by Corollary 1.2.

## Caveats

This remains a one-sided lower bound for the true-divisor correlation;
no matching upper bound or asymptotic for \(d_2\) is asserted. The
thresholds in \(X\) depend on the fixed parameters \(\theta,\rho\), and
on \(C_{\theta,\rho}\) in the usual way. No additional hypothesis or
unproved lemma is introduced.
