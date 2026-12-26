# Round 26: testing the Stadlmann hybrid-support interface

## Bottom line

I read arXiv:2608.31126v1 and extracted its final support parameters.  A
small exact support-interface test is implemented in
`hybrid_interface.py`; it passes its Fraction-only assertions.  A
**genuine enlarged-simplex/hybrid-support M value for k=49 was not
computed** in this round.

The honest reason is structural, not a numerical near miss:

1. Stadlmann's final proof uses the piecewise support
   \(T_{49}(\delta,A,B,\epsilon)\), whose domain is not a homothetic
   simplex.  The existing Round 20/24 code computes exact integrals only
   over homothetic simplices and their one-variable marginals.
2. The analytic distribution inputs are new smooth-moduli estimates
   (Sections 3--4 and Propositions 2--3), not consequences that the
   rational-certificate code can verify.
3. The arXiv paper reports that a vector \(c\) with
   \(c^T M_2c/c^T M_1c>1\) exists for \(k=49\), but does not print
   \(M_1,M_2,c\); it says the full code will be uploaded later.

Thus the result of this round is a verified **interface fixture** and a
minimal missing-backend specification, not a new \(H_1\) or \(M_k\)
certificate.

## What Stadlmann's construction changes

The motivating split in Section 1.1 is

\[
S_{BV}=\{t\in[0,1]^k:\textstyle\sum_i t_i\le1/4\},
\]

\[
S_Z(\delta,\omega,\underline b)=
\{t:\sum_i t_i\in(1/4,1/4+\omega],\
\sum_{i\in I}t_i\le b_{|I|}\ \text{for }I=\{i:t_i>\delta\}\}.
\]

For a pair of exponent vectors \(t,s\in S_{BV}\times S_{BV}\), the total
Bombieri--Vinogradov modulus exponent is at most \(1/2\).  Outside that
box, the restriction on \(I=\{i:t_i>\delta\}\) provides a large
\(x^\delta\)-smooth factor, allowing the type I/II/III smooth-moduli
estimates.  This is a **profile** of distribution estimates: small-total
pairs use BV, and the rest use restricted smooth-moduli estimates.  It is
not a single uniform EH-type exponent.

The final proof uses the more general one-layer support (Definition 1)

\[
T_k(\delta,A,B,\epsilon)=
\bigcup_j\left\{t\in[0,1]^k:
\sum_i t_i\in[A_{j-1}+\epsilon,A_j+\epsilon),\
\sum_{i\in I}t_i\le B_{j,|I|}
\ \text{for }I=\{i:t_i>\delta\}\right\}.
\]

The values in Section 6.2 are exactly

```
k=49, epsilon=0.0075, delta=0.028,
A=(-epsilon, 0.253),
B[1]=B[2]=0.15, B[m]=0.17 for m>=3,
xi_1=0.38, xi_2=xi_3=0.4.
```

For these values the theorem uses \(\rho(n)=1_{\mathbb P}-1\) directly,
so \(c_1=c_2=0\).  The required quadratic inequality is

\[
\frac{kJ(F)}{I(F)}>1.
\]

The paper says the matrices \(M_1,M_2\) are evaluated for \(k=49\) and a
vector \(c\) satisfying \(c^TM_2c/c^TM_1c>1\) is obtained.  It does not
publish the matrices, vector, or a numeric eigenvalue beyond this
inequality.

## What was actually executable here

`hybrid_interface.py` performs exact `Fraction` checks of the final
one-layer support:

* membership \(t\in T\), including the active-set condition
  \(t_i>\delta\) and the caps \(B_1=B_2=0.15,B_{m\ge3}=0.17\);
* exact witness points in \(T\) that are outside
  \(S_{BV}\times S_{BV}\), including boundary witnesses for the one-,
  two-, and three-large-coordinate \(B\)-caps;
* exact support arithmetic.

The final arithmetic envelope printed by the test is:

```
support radius  A1+epsilon = 521/2000 = 0.2605
omega(1,1) = A1 - 1/4 = 3/1000
nominal modulus exponent 1/2+2omega = 253/500 = 0.506
nominal scalar threshold 2/theta = 1000/253 = 3.952569170...
plain BV scalar threshold = 4
renormalized epsilon 2epsilon/(A1+epsilon) = 30/521
1/(A1+epsilon) = 2000/521 = 3.838771593...
```

The first comparison is the intended “weaker threshold” reading: the
hybrid proof can use moduli up to the exponent envelope \(0.506\), which
would nominally lower \(2/\theta\) from \(4\) to \(3.95257\).  **This is
only the nominal envelope from \(\omega(j,j')\) in Proposition 3.**  The
paper proves distribution estimates only for its restricted classes of
partly smooth moduli; it does not prove a uniform EH theorem at
\(\theta=0.506\).  The second number \(2000/521\) is a geometric rescaling
of a full simplex of radius \(0.2605\); the actual \(T\) also has the
\(B\)-caps and different marginal geometry, so it is not used as a
certified threshold.

The exact executable output is in `hybrid_interface_output.txt`.  The
generated rational witness fixture is in `interface_fixture.json`.

## Why the real k=49 certificate is blocked

1. **New exact integration backend.**  The definitions require integrals
   over the clipped sets
   \(\{t:t_i>\delta\text{ for }i\in I\}\) with extra linear constraints,
   and a squared marginal over the support.  The current
   `maynard_p1p2.py` / `krylov_explore.py` formulas are for
   \((1+\epsilon)R_k\) or the standard simplex.  No reduction to rounded
   Dirichlet integrals is available in the local code.
2. **New analytic distribution theorem.**  The proof needs the type
   I/IIa/IIb/IIc/III estimates and the partition inequalities
   (A)--(E) of Proposition 3.  These are not rational-arithmetic
   statements and cannot be verified by a finite certificate script.
3. **No published matrix/vector.**  Without the authors' matrix entries
   or coefficient vector, one cannot merely re-run a vector checker; one
   must rebuild the whole exact matrix workflow of Section 5.

This is a genuine blocker for producing a k=49 \(H_1\le240\) claim in this
round.  It does not indicate that a future implementation is impossible:
the paper gives the required support formulas and a clear decomposition
for the missing integrator.

## Shareable interface

`interface_spec.md` records the proposed small common interface:

```
SupportCell = (A_low,A_high,delta,B)
cell membership: 0<=t_i<=1, total interval, sum over {t_i>delta} <= B[|I|]
cover(cell_i,cell_j,m_i,m_j,y_tuple,profile) -> partition inequality witness
```

and the matrix contract

```
M1[i,j] = integral_T G_i G_j
M2[i,j] = k(1-c1) J-gram - k c2 K-gram
strict test: n^T M2 n / n^T M1 n > 1
```

It also lists the missing exact backend
`integrate_piecewise_simplex_clipped(polynomial, delta, B, interval)` and
the exact four analytic dependencies for a future implementation.

## Files and boundaries

* `stadlmann-2608.31126.pdf`, `stadlmann-2608.31126.txt` -- downloaded
  source used for the read.
* `hybrid_interface.py`, `hybrid_interface_output.txt`,
  `interface_fixture.json` -- exact structural test and its output.
* `interface_spec.md` -- shareable interface/missing-requirements spec.
* `manifest.json` -- this round's machine-readable summary.

No public docs or files outside `tmp/round26/sieve/` were edited.  No new
world record, \(H_1\) improvement, or new \(M_k\) claim is made.
