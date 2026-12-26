# Round 27 lead ledger summary

## Accepted tool result

The independent verifier ACCEPTed the small-k exact J/M2 paired-marginal backend
(tmp/round27/tool/hybrid_m2.py) in its declared M1/J/M2(c2=0) scope.

It implements the two-level constraints from Stadlmann Definition 5:

    s=t1..t_{k-1}, t=t_k, t'=t'_k,
    |s| <= max(A_m-eps, A_m'-eps),
    |s|+t in [a_{m-1},a_m),
    |s|+t' in [a_{m'-1},a_{m'}),

with active-set caps. Rational vertices are enumerated exactly; SciPy/Delaunay
only chooses the triangulation topology, all simplex integrals and sums are
Fraction-exact. The verifier independently recomputed the k=2,3 [1,s,s^2]
Gram matrices by SymPy and checked QMC/cap tests.

M1 and M2 are distinct: M1 is the Round26 I-Gram, J is paired-marginal, and
M2=kJ when c1=c2=0. A c2!=0 call raises NotImplementedError; K-terminal is
not implemented.

## Boundary

Only k=2,3 and quadratic basis were independently checked. No k=49 B19 basis,
no k=49 M1/M2 matrices or eigenvector certificate, no K terminal, no
smooth-moduli distribution proof, and no new H1/twin-prime result.

## Next

Implement/inspect the feasible k=49 recursion from Stadlmann Section 5.2. Until
then this is a verified foundation component, not a numerical theorem.
