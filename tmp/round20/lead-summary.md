# Round 20 lead ledger summary

## Three parallel tool attempts

- graph-builder: `tmp/round20/graph/` -> BLOCKED. The local centered h=2
  graph high-trace estimate is provable but already subsumed by Guo's
  arbitrary-interval estimates. The missing local de-centering and the local
  Tao dilation tail are not controlled; direct local-to-short-interval
  `lambda(n)lambda(n+2)` assertion is false.
- spectral-builder: `tmp/round20/spectral/` -> BLOCKED. No epsilon advance over
  Deshouillers--Iwaniec/Motohashi; Kuznetsov/spectral averaging is shift-average,
  and determinant-surface boxes do not control the product slab. MRSTT U^s
  bounds do not control the fixed-shift unbounded divisor cross term.
- sieve-builder: `tmp/round20/sieve/` -> delivered new exact rational
  certificates at k=105, independently ACCEPTed by verifier:
  - Krylov 11-dimensional weight F=sum_{i=0}^{10} c_i L^i 1:
    M_105(F) = 4.094384567221712961... > 409/100.
  - P1/P2 D=16 family: M_105 = 4.014278664127642... > 401/100.
  - Original Maynard D=11 family: 4.002069761938047... (reproof).

## Verification

The independent verifier reconstructed m_0..m_21 exactly from the operator L
and the monomial-symmetric basis, rebuilt D11/D16 integral matrices, and
checked all integer quadratic form inequalities. All three certificates are
ACCEPT.

## Boundary

This is a stronger explicit rational lower bound at k=105 than Maynard's
printed 42-dimensional value, but it is not a new discovery that M_105>4
(Maynard 2013 already proved that) and not a world record: Polymath8b has
M_100>=4.46424 and other larger values. With the known diameter-600 admissible
105-tuple it only reproduces H_1<=600, not the published H_1<=246. No new
prime-gap or twin-prime conclusion follows.

## Next

To get a new H1 record one would need a new M_k>threshold at a smaller k or a
better admissible tuple/diameter; more k=105 certificate precision alone cannot
improve the global record.
