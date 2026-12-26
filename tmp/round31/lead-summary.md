# Round 31 lead ledger summary

## Correction accepted

The Round31 revision of Stadlmann T_{b,s} is ACCEPTED. The prior Round30
implementation was REJECTED because it imposed both U<D and V<D; the correct
interpretation of the printed v1+...+v_r<D typo is V=sum v_j<D.

The corrected tbs_integral:

- enforces only U+V<A and V<D;
- splits at U=A-D: inner V<A-U when U>A-D, inner V<D when U<=A-D;
- reproduces verifier counterexample volume 13/4800 and the U-cap M1 cell 1/400;
- passes 84 exact comparisons, 10 SymPy exponent/slack cases, and 19 separate
  U-cap M1 comparisons.

The U-cap block is now explicitly separated from the paper T_{b,s}.

## Still missing

No J/M2 reconnection in the tool; no k=49 B19 basis, matrix, eigenvector,
certificate, or H1 result. The independently ACCEPTed active-pattern J formula
still needs a feasible implementation with the corrected Tbs.

## Next

Use the accepted Tbs backend plus the accepted J active-pattern formula to
implement the final one-shell J and compare to Round27 on k=2,3, then estimate
k=49 complexity.
