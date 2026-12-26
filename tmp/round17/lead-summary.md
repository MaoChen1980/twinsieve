# Round 17 lead ledger: Maynard-Tao certificate pipeline

## Status

No new M_k record yet. No public docs/paper modified. The lead dispatched three
independent agents:

- `tmp/round17/tool/`: exact Gram construction + stabilized generalized eigen solver;
- `tmp/round17/prover/certificate.md`: exact Rayleigh-certificate lemma and threshold audit;
- `tmp/round17/verifier/audit.md`: independent ACCEPT of formulas and thresholds.

## Accepted facts

1. For symmetric polynomial F on Delta_k,
   \(I_k(F)=\int_{\Delta_k}F^2\), \(J_k(F)=J_k^{(k)}(F)\), and
   \(M_k(F)=k J_k(F)/I_k(F)\) for symmetric F.
2. Exact rational Gram matrices are available; a rational vector c and rational
   threshold T give a rigorous proof of \(M_k(F)>T\) via
   \(c^TAc>0\), \(k c^TBc-T c^TAc>0\).
3. Maynard's θ=1/2 threshold: M_k>4 gives at least two primes; M_k>8 gives at
   least three. Equality is insufficient. BV only provides θ<1/2, but strict
   M_k>4 permits a θ in (4/M_k,1/2), so the conclusion remains unconditional.
4. The verifier independently confirmed the formulas, the constant-function
   check, and the tool's Gram matrices for test cases. The tool's numeric values
   are evidence only; k<=6, d<=5 gives M<2.15, far below 4, so no new record.

## Final Round 17 ledger outcome

tool-builder produced rational certificates for `(k,d)=(6,5)` and `(5,5)`.
verifier independently rebuilt the exact rational Gram matrices from the basis
definitions and confirmed:

- `M_6(c) > 15/7` (and > 107/50), exact positive cleared-denominator integer;
- `M_5(c) > 2`, exact positive cleared-denominator integer;
- the certificate matrices are exactly `D_I A` and `D_J B`, with `B=J_1`, and
  the factor `k` in `M_k=kJ/I` is correctly included;
- this is a rigorous finite-dimensional result, not a floating-point claim.

It is **not a new record**: the published Polymath8b lower bound `M_5>=2.00714`
is above the certified `M_5(c)=2.006794...`; both certified values are far below
the `M_k>4` threshold needed for a new prime-pair conclusion. Public docs were
not modified for this finite-dimensional tool validation.
