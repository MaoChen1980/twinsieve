# Referee report: short-interval \(d_3d_3\) lower bound

**Verdict: ACCEPT WITH CORRECTIONS (minor, exposition only).**

The main theorem is correct with the stated constants, and I found no gap in the Möbius step, the tail control, the Selberg–Delange input, or the quantifiers.

## Checks

- **Minorant and CRT.** \(g_{3,Y}(n)=\sum_{d\mid n,\,d\le Y}d_2(d)\le d_3(n)\) is the correct convolution identity. Expanding the product and counting solutions of \(n\equiv0\pmod a\), \(n\equiv g\pmod b\) gives \(H(a,b)/(ab)+O(1)\) exactly when \((a,b)\mid g\). Hence (3.2) and the error \(O(Y^2\log^2Y)=O(H\log^2X)\) are correct. Restricting to \((a,b)=1\) is legitimate since \(1\mid g\) for every \(g\).
- **Selberg–Delange.** For fixed squarefree \(d\),
  \[
  F_d(s)=\zeta(s)^2\prod_{p\mid d}\bigl(1-(1-p^{-s})^2\bigr)
  =\zeta(s)^2\prod_{p\mid d}\bigl(r_p+O(p^{-s})\bigr)
  \]
  has a double pole at \(s=1\) with finite analytic factor. Perron plus partial summation (equivalently, the standard Selberg–Delange theorem for a double pole) gives \(A_d(Y)=\frac{c_d}{2}(\log Y)^2+O_d(\log Y)\), and \(A(Y)=\frac12(\log Y)^2+O(\log Y)\). Only fixed \(d\) is used, so \(d\)-uniformity is not needed.
- **Squarefree / \(d_2\) inequality.** \(d_2(pm)\le2d_2(m)\) is valid in both cases: if \(p\nmid m\) equality holds; if \(p^a\Vert m\), \(a\ge1\), the ratio is \((a+2)/(a+1)\le3/2\). Iteration gives (2.5), and the tail bound (2.6) follows. The series \(\sum\mu^2(d)4^{\omega(d)}/d^2=\prod_p(1+4/p^2)\) converges absolutely.
- **Möbius lower bound and quantifiers.** For fixed \(D\), (2.7) is valid, with error \(O_D(\log^3Y)\); the alternating finite sum is handled exactly, and the infinite tail is bounded absolutely by \(A(Y)^2\) times a convergent series. Thus one chooses \(D\) (depending only on the desired loss) and then \(Y\ge Y_0(D)\). Since \(Y=\sqrt H\ge X^{\theta/2}\to\infty\), this is sufficient for all \(H\ge X^\theta\) once \(X\) is large. No uniformity in \(d\) across the Selberg–Delange range is hidden.
- **Constant \(C\).** Numerically \(\prod_{p\le23}(1-r_p^2)=0.225097\ldots>0.225\), and
  \(\prod_{p>23}(1-r_p^2)\ge1-4\sum_{n>23}n^{-2}>1-4/23>0.826\).
  Hence \(C>0.1859>0.18\); the paper's cruder \(4/22\) estimate also works. Taking the losses below \(0.08\) gives \(S(Y)\ge0.1A(Y)^2\); since \(A(Y)^2\sim\frac14(\log Y)^4\), this is \((\frac1{40}-o(1))(\log Y)^4\).
- **Final constants.** \(Y=\sqrt H\) gives \(\log Y\ge\frac{\theta}{2}\log X\), and
  \[
  \frac1{40}\Bigl(\frac{\theta}{2}\Bigr)^4=\frac{\theta^4}{640}.
  \]
  The CRT error \(O(H\log^2X)\) is absorbed in \(O_\theta(H(\log X)^3)\). The main terms have signs and orders as claimed; the result is uniform in \(x\) and \(g\).

## Corrections needed

1. **(2.9) should retain its \(O((\log Y)^3)\) error.** From the displayed proof one actually has
   \[
   S(Y)\ge \tfrac1{40}(\log Y)^4-O((\log Y)^3),
   \]
   not merely \((\frac1{40}-o(1))(\log Y)^4\). The latter alone does not visibly imply absorption into \(O_\theta(H(\log X)^3)\); the explicit error does. This is a presentation gap, not a mathematical one.
2. In (2.5), briefly verify \(d_2(pm)\le2d_2(m)\) also when \(p\mid m\).
3. The prime-tail estimate may be sharpened from \(4\sum_{n>23}n^{-2}<4/22\) to \(<4/23\); both suffice.

## Literature and scope

Andrade–Smith ([arXiv:1903.01566](https://arxiv.org/abs/1903.01566)) treats long-range sums \(\sum_{n\le x}d_k(n+h)d_\ell(n)\) with fixed shift \(h\), using minorants \(d_\ell(n,A)\) with \(A<\theta_k\); for \(k=\ell=3\), \(\theta_3=21/41\). Their Corollary 1.5 gives a positive liminf for the full-range \(d_3d_3\) sum, stronger than the present theorem in the special case \(H\asymp X\) and fixed \(g\), but it does **not** give short intervals \(H=X^\theta\), uniform \(x\), or uniform \(g\). A difference of long-range asymptotics does not help for arbitrary \(\theta\), because the known error and the lack of an upper bound prevent controlling the short interval. Thus the short-interval/uniform version is not trivially implied by that paper.

The scope statements are honest: this is one-sided, with a small explicit constant; no upper bound, asymptotic formula, parity-breaking result, or twin-prime consequence is claimed. The \(O_\theta(H(\log X)^3)\) error is consistent with the lower-bound-only claim.
