# Round 18 lead ledger summary

## Outcome

Three new exact rational Rayleigh certificates were independently audited and
accepted by the verifier. They are rigorous lower bounds for specific finite
symmetric-polynomial subspaces of the Maynard–Tao variational problem.

- M_4(c_8) = 13640560336473708915770995287286806632174 / 7391629365121803647351056033783639169271
  ≈ 1.845406427010282 > 9227/5000 = 1.84540
- M_5(c_10) = 1463874727722374721595798225057251843899859089 / 729332069456373437589719838511379360779999604
  ≈ 2.007144329761217 > 100357/50000 = 2.00714
- M_6(c_9) = 2886447306189604377963552102092406364801095714 / 1346459205150209308518044349217496089688902925
  ≈ 2.143731718828864 > 21437/10000 = 2.1437

For (4,8) and (5,10), these exceed the decimal values printed in Polymath8b
arXiv:1407.4897v4 Table 3 (k=4: 1.84540, k=5: 2.00714). This is a new explicit
lower bound relative to those printed entries, not a claim about the authors'
unprinted more precise internal computations and not a world record.

For (6,9), Table 3 does not list k=6; it improves our prior internal certified
lower bound from 15/7=2.142857... to 2.1437317....

## Verification

The independent verifier rebuilt the exact rational Gram matrices A=I, B=J_1
from the basis definitions and checked all 53^2, 113^2, 90^2 entries exactly.
The denominators, basis order, factor k, numerator/denominator coprimality and
cleared-denominator inequalities all passed. The audit files are under
tmp/round18/verifier/.

## Honest boundary

All values remain far below M_k>4, the strict threshold needed for a Maynard–Tao
prime-pair conclusion at BV levels. Thus no new bounded-gap or twin-prime
conclusion follows. We have not done an exhaustive literature search; no
priority claim beyond the printed Table 3 decimal values is made.

## Next

Use the accepted certificate pipeline to test larger k/d only if a realistic
chance to exceed published lower bounds or approach M_k>4 exists. Otherwise S3
on this finite-dimensional Maynard–Tao route is exhausted at this budget.
