# Round 26 lead ledger summary

## Foundation-tool direction

Following the Stadlmann/Alpoge principle, this round did not chase a new
constant record. Instead it built and verified the exact clipped-simplex
integration backend needed for Stadlmann's hybrid-support sieve weights.

## Accepted tool result

tool-builder implemented tmp/round26/tool/clipped_simplex_gram.py and selftests.
The independent verifier ACCEPTed the M1/small-k/fixed-active-set scope:

- active-set split I={i:t_i>delta}, inclusion-exclusion on small coordinates,
  beta/incomplete-beta exact rational integrals;
- exact k=2..5 final-cell Gram matrices with basis [1,s,s^2,p2] (16 elements per
  k) matched independent SymPy integration;
- final-cell volumes matched exactly for k=2..5;
- LDL positivity, Gram symmetry, cell additivity and QMC sanity checks passed.

## Scope and gaps

This is an M1 backend only. M2/J (paired marginal, (m,m') sum), K-terminal,
k=49 basis/matrix/eigenvector and the clipped-simplex DP for k=49 were not
implemented. The full active-set enumeration is exponential and only a small-k
reference. No k=49 hybrid-support certificate, no new H1 and no new prime-gap
result exists. The analytic smooth-moduli distribution input (Stadlmann
Lemmas 3-8) is separate and not provided by this code.

## Next

Implement the k=49-feasible active-set DP or clipped-simplex recursion from
Stadlmann Section 5.2, then M2/J/K; without those, no numerical or theorem claim
is admissible.
