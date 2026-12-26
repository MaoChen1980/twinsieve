# Shareable interface spec: hybrid-support sieve certificate

## Scope and status

The full analytic proof in Stadlmann, arXiv:2608.31126v1, needs new
strongly-smooth-moduli estimates (Sections 3--4), not just linear algebra.
The local Round 20/24 code cannot by itself certify those estimates.  The
small executable layer in this directory is therefore an **interface
test**, not a new theorem checker.  It fixes the support algebra and gives
exact rational witness points; it deliberately says nothing about
distribution of primes.

The final paper parameters are copied into `interface_fixture.json`:

```
k=49, epsilon=0.0075, delta=0.028
A=(-epsilon, 0.253)
B[1]=B[2]=0.15, B[m]=0.17 (m>=3)
xi_1=0.38, xi_2=xi_3=0.4
```

For this final choice `c1=c2=0` in Proposition 1 (the paper uses the prime
indicator, not the Harman minorant).  The required inequality is therefore
a pure quadratic eigenvalue test `kJ(F)/I(F)>1`; the `K(F)` penalty is
absent.  The first useful integration task is nevertheless still a new
piecewise-polynomial integrator, not the old simplex Gram code.

## Data contract

A support is a finite union of one or more cells `(A_low,A_high,delta,B)`:

```
cell(t):  0 <= t_i <= 1,
          A_low <= sum_i t_i < A_high,
          for I={i: t_i > delta}: sum_{i in I} t_i <= B[|I|].
```

For the executed one-layer fixture this is implemented by
`in_final_T(t)` in `hybrid_interface.py`.  A pair of cells produces a list
of normalized log-exponents `y_i = log_x(f_i)`.  The interface to Section
3/4 is a function

```
cover(cell_i, cell_j, m_i, m_j, y_tuple, theta_profile)
    -> Covered(partition, inequalities, theorem_label)
     | Uncovered(reason)
```

The possible certificates are `BV` on the small-total arm, or the
partition inequalities (A)--(E) of Proposition 3 for Type I/II/III
moduli.  A checker must report the actual inequality witnesses rather than
a bare boolean.  It is important not to flatten these types into one
scalar `theta`: the paper gives restricted smooth-moduli theorems, not a
uniform `EH[theta]` theorem.

## Quadratic-form contract

For a chosen basis `G_1,...,G_N` and support `T`,

```
M1[i,j] = integral_T G_i(t) G_j(t) dt
M2[i,j] = k(1-c1) * integral_{marginal on T, pairs of layers}
             G_i(t',t_k) G_j(t',t'_k)
          - k c2 * K-terminal,
```

and a vector `n` is certified by exact integer/Fraction arithmetic if

```
n^T M2 n / n^T M1 n > 1.
```

In the final `c1=c2=0` route, the K-terminal disappears.  For comparison,
the existing `maynard_p1p2.py` can only produce `M1,M2` on a homothetic
simplex.  The new missing backend is

```
integrate_piecewise_simplex_clipped(polynomial, delta, B, interval)
```

i.e. exact integration over the sets `T_s(k)`, `T_b(k)` and their mixed
variants from Section 5.2.  The plain simplex/box formulas are not enough
because the active set `I={i:t_i>delta}` changes across cells.

## Exact arithmetic envelope from the final fixture

`hybrid_interface.py` checks these Fraction identities:

* support radius `A1+epsilon = 521/2000 = 0.2605`, 4.2% beyond `1/4`;
* Proposition 3 parameter `omega(1,1) = A1-1/4 = 3/1000`;
* nominal modulus exponent `1/2+2 omega = 253/500 = 0.506`, 0.006 above
  the Bombieri--Vinogradov ceiling `1/2`;
* if that were a *uniform* EH-type exponent, the scalar threshold
  `2/theta = 1000/253 = 3.952569...` would be below the plain `M>4`;
* after rescaling by the support radius, `epsilon' = 30/521 = 0.05758...`
  and the homothetic-simplex M threshold would be `2000/521=3.83877...`.
  This second number is only a geometric rescaling; it is not the
  paper's certified bound because the `B`-caps and the different marginal
  geometry remain.

Witness points in the test all have total `13/50 = 0.26`, hence lie outside
the motivating `S_BV={sum<=1/4}` arm but inside the final `T`.  The one-,
two- and three-large-coordinate witnesses attain the respective `B` caps
`0.15, 0.15, 0.17`.  A point with one coordinate `0.16` is rejected.
This only verifies the support algebra; it is **not** a distribution
theorem or a new M-value.

## Required analytic inputs before a real k=49 certificate

1. A proven Section 3 distribution theorem for the relevant
   `D_I,D_IIa,IIb,IIc,D_III` classes, with the chosen
   `(xi_1,xi_2,xi_3,delta,omega)` profile.
2. A verified Proposition 3 partition check for every
   `(y_1,...,y_{m+m'}) in Xi(B_jm,B_j'm',m,m',delta)` (the paper says it
   verifies the final simple shape by hand; a general checker needs a
   finite rational/interval enumeration).
3. A new exact integrator/matrix builder for `T_k` and the two-layer J
   marginal.  No such builder exists in the local strict-certificate code.
4. A rational vector `c` and an exact integer inequality
   `c^T M2 c - c^T M1 c > 0`.  The arXiv paper reports existence of c but
   does not print the matrix/vector; its code is promised in a later drop.

Until these are supplied, a claim of `H1<=240` from this implementation
would be unsupported.  The honest output of this round is the structural
fixture and this explicit missing-interface list.
