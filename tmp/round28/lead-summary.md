# Round 28 lead ledger summary

## Accepted result

The independent verifier ACCEPTed the Round 28 symmetric partition-state DP and
memoization layer in tmp/round28/tool/symmetric_partition_dp.py in its stated
scope: k=2,3, degree<=2, J/M2 with c1 arbitrary and c2=0.

The verifier checked:

- orbit-size compression d!/product multiplicities, projection/expansion,
  canonical active subsets with binom(k-1,a);
- exact equality of J/M2 with Round 27's polytope backend on all tested cases;
- memoization keys include the full support and (lambda,r,s);
- no k=49 values or H1 claims.

The verifier noted "states used" in the selftest was the union of ordered pairs
(27/38/27/9) while the actual i<=j triangulation uses 23/34/23/8; this is only a
reporting count issue, no matrix error.

## Boundary

This is still memoization/compression on top of the Round27 small-k polytope
integrator. It does NOT implement Stadlmann Section 5.2 C/D recursions, doesn't
remove the high-dimensional geometry, and does not compute B19 or any k=49
M1/M2/eigenvector/H1 quantity. k=49 state counts are just estimates.

## Next

Implement the actual C/D coefficient recursions and a feasible k=49 DP; until
then no hybrid-support certificate or new H1.
