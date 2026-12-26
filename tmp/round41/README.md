# Round 41 — Alpöge transplant obstruction + fourfold-correlation Möbius reduction

Date: 2026-12-26. (DSH configuration task cancelled by user; no DSH files were modified.)

## Deliverables

1. `docs/papers/alpoge-transplant-profile-obstruction.md` (new, proved):
   - Profile constancy: any Ψ(n)=ψ(λ(n)) is constant on primes, since λ(p)=(1).
   - Hence every polynomial combination of d_k(n), d_l(n+2) is constant on
     twin prime pairs; Gram matrix rank ≤ 1, det = 0 for R ≥ 2.
   - Covers the entire class of shifted divisor correlations evaluated by
     Walsh-type theorems. So divisor-moment coordinates cannot serve in an
     Alpöge-type covolume transplant; coordinates depending on the primes
     themselves would be required.

2. `docs/papers/mobius-reduction-fourfold-divisor-correlations.md` (new, proved):
   - R_{k1,k2}(x)(1−x)^{k1+k2} is a polynomial (e.g. 1−x², 1+x−2x²).
   - d_{k1}d_{k2}(n)=Σ_{m²|n}μ(m)h(n/m²), h multiplicative with Dirichlet series
     ζ(s)^{k1+k2}ζ(2s)G(s), G abs. conv. for σ>1 and nonzero for σ>0.
   - Fourfold correlation = Σ_{m,m'}μ(m)μ(m')·(bilinear correlation of h,h'
     restricted to n≡0 mod m², n≡−h mod m'²); nonempty iff gcd(m,m')²|h.
   - Verified exactly: (k1,k2)∈{(2,2),(2,3),(3,3),(2,4)}, n<2000, 0 mismatches;
     full reduction for (2,3,2,2), h=3, Φ=1_{(0,200]}: both sides 1,041,289.
   - Consequence: an AP-uniform Walsh-type theorem for this family yields the
     fourfold asymptotic. This isolates the precise missing input.

3. Corrections recorded earlier this session:
   - [s]d_s(n)=Λ(n)/log n and 1_prime=−μΛ/log are classical; the Round 38
     identity is a re-derivation. Papers Q26 and U26 updated to say so.
   - U26 (uniqueness of the quadratic prime detector) is proved and published.

## Status

Site: 27 papers, 28 doc pages, 76 URLs; 39 relevant tests pass.
No twin-prime or H1 progress claimed.
