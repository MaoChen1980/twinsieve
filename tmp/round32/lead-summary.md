# Round 32 lead ledger summary

The verifier ACCEPTed the exact one-shell J/M2 implementation at k=2,3:

- k=2 J(1,1)=468719/375000000
- k=3 J(1,1)=9947101/150000000000
- all 9 entries of the [1,s,s^2] J Gram match Round27 exactly
- M2=k(1-c1)J matches for c1=0 and c1=1/3, with c2=0
- c2 != 0 still raises NotImplementedError.

The implementation one_shell_j.py computes the accepted active-pattern formula
by analytic u-integration and exact piecewise polynomials, without importing the
Round27 triangulation or hybrid_m2 module. It does NOT use Round31 V-cap Tbs,
because the J active cap is an U/large-group cap whereas the paper Tbs cap is the
small-group V<D; these are different regions. The one-shell J result is
therefore independently valid.

Scope: only k=2,3 and quadratic basis; k=49 J/M2, B19, eigenvector, H1 remain
uncomputed. Tbs+C/D-only backend was not achieved; the active-pattern exact
piecewise route is a different valid small-k route.
