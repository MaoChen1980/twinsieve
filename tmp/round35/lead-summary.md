# Round 35 lead ledger summary

## Accepted result

The verifier ACCEPTed the standalone 4D U-cap angular-kernel prototype in
tmp/round35/tool. It recomputes the accepted one-shell active-pattern J via an
independent exact-arithmetic path:

- k=2,3: full 9-entry J Gram matches the existing Round27-verified one_shell_j;
- k=4: selected entries (0,0),(0,1),(1,1),(0,2) match stored reference;
- k=5: entries (0,0),(0,1),(0,2) exactly recompute the Round34 candidate:
  (0,0)=1135096063349239/7680000000000000000000,
  (0,1)=4939466267806000613/215040000000000000000000000,
  (0,2)=9171488122172281409/2457600000000000000000000000.

The shift/IE signs, q1/q2 indices, cap indices, (A,B,p,q) angular aggregation,
prefactor and r=0/s=0 special cases were checked. The prototype does not import
the Round27 triangulation engine.

## Boundary

Round34's complete k=5 matrix is still an exact-arithmetic candidate, not an
external exact oracle. There is no k=49 B19/M1/M2/eigenvector certificate and no
new H1 or twin-prime conclusion. Naive k49 counts remain about 40.6M/59.2M kernel
evaluations at D=19/21; 15-42 ms each implies 10-30 CPU-days and Python memory
infeasible. The caveat is that Delaunay simplex incidence is floating-point;
all arithmetic after incidence is exact.
