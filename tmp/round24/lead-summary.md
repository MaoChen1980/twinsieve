# Round 24 lead summary

## Two components

- The k=49 admissible tuple of diameter 240 was independently verified
  (tmp/round24/verifier/audit_round24_tuple.md). It is a known OEIS A008407
  value (a(49)=240), not a new optimality result.
- sieve-builder computed exact Krylov certificates at k=49,50,51,60. The k=50
  bound is M_50(F)=3.8392124125..., below the printed Polymath8b value 3.93586;
  k=60 is 3.8861258795..., below 4.09101. Hence no new M_k record and no
  improvement over H1<=246.

## Combination failure

For k=49, M_49=3.7768368118... gives the formal threshold theta_min=2/M_49
~=0.52955. No known unconditional distribution level reaches that. BV only
gives theta<1/2. Thus the admissible diameter-240 tuple cannot be promoted to
H1<=240. The H1<=246 proof uses enlarged-simplex M_{50,1/25}>4.0043, not plain
M_50.

## Next

Need either a strictly larger M_49/k=49 (or enlarged-simplex analogue) enough
to work at an actually available unconditional theta, or a new distribution
theorem beyond BV. More plain Krylov moments at k=50 may be expensive and are
not guaranteed to close the 0.09665 gap.
