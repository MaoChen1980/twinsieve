# Round 37 — algebraic complexity of divisor-moment detectors

Date: 2026-12-26.

## Delivered

- Corrected/retracted the Round 36 AP-Walsh conditional reduction; final public
  note: `docs/papers/divisor-moment-parity-detectors.md` (after verifier2
  resolution audit; all E1–E6 items addressed).
- New note: `docs/papers/algebraic-complexity-divisor-detectors.md`.

Main exact results in the new note:

1. `V_r = span{k,...,k^r}` for the values `d_k(n)` on `Ω(n)=r`; hence an
   affine-linear combination vanishing on any fixed `Ω=r≥2` layer vanishes
   at primes.
2. No single fixed homogeneous bilinear form `∑B_{kl}d_k(n)d_l(n+2)` equals
   the twin-prime indicator pointwise on `Ω≤2`; explicit witness n=2,3,13
   (`B(a,b)=1/2` while n=2 forces 0). This does NOT rule out nonlinear
   combinations of several bilinear values (τ(n),τ(n+2) suffice on Ω≤2).
3. Sharp univariate degree in τ: `|D_C|` with values 0,2,4,8,12,19,26,37 for
   C=1..8, instead of 2^C−2.
4. Minimal globally nonnegative SOS degree of a detector on Ω≤2 is 4
   (`P_2(τ)^2` attains it; no nonnegative quadratic works).
5. Exact l1 norm identity for the Lagrange squarefree detector and exponential
   error amplification `||c||_1^2 ≍ 4^{C+1}(log(C+1))^2`.
6. Möbius–ω exact square detector `L=L²` for prime powers; direct truncation
   at `d≤R<x` misses every twin pair above R (modified truncations not ruled out).

## Audit status

`tmp/round37/verifier/` contains the independent verification and final ACCEPT.
Site update: 23 papers, 24 doc pages, 72 URLs. Relevant tests: 39 passed.

No unconditional twin-prime or H1 progress claimed.
