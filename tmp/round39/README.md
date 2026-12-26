# Round 39 — uniqueness of the quadratic divisor prime detector (proved)

Date: 2026-12-26.

## Main new theorem

`docs/papers/unique-quadratic-prime-detector.md` (U26):

**Theorem.** For every C≥2, if F is a quadratic polynomial in d_1,...,d_C and
F(n)=0 for all composite n≥2 with Ω(n)≤C, then F=c·Q_C. Hence the space of
quadratic prime detectors on {n≥2: Ω(n)≤C} is exactly one-dimensional,
spanned by Q_C=-L_C M_C.

This closes the uniqueness conjecture left open in
`docs/papers/quadratic-divisor-prime-detector.md` §5 (updated there).

## Proof structure

- Profiles λ ↔ polynomials P_λ(s)=d_s(n), affine space A={P: P(0)=0,P(1)=1};
  P = s+s(s−1)Q, q-coordinates.
- M_C=1−q_0, L_C=−1+2Q(−1); S_M={ℓ(λ)≥2}={q_0=1}, S_L={some λ_i≥2}={Q(−1)=1/2};
  composites = S_M ∪ S_L.
- Two families of profiles with at most one part ≥2:
  A_C={(a,1^m): a≥1,m≥1} ⊂ S_M,  B_C={(a,1^m): a≥2,m≥0} ⊂ S_L.
  Each has C(C−1)/2 points, equal to dim Quad in the reduced space.
- Poisedness of both by induction on C:
  * nesting: points with a+m≤C−1 have last coordinate 0 and first C−3
    coordinates = family for C−1;
  * top layer affinely independent.
- Closed forms for the top-layer affine determinants:
  * A: det = (−1)^{⌈n/2⌉}/(n+1)!,  n=C−2;
    proof via (1−s)g_a(s)=1−s^{n+1−a}binom(s+a−1,a) and linear independence of
    {1,φ_0,…,φ_n}, φ_m=s^m e_{n+1−m}, by evaluation at s=0,−1,…,−n.
  * B: det = ±1/C!;
    proof via Ψ_a(t)=Q_{(a,C−a)}(t−1)=[(t−1)^{C−a−1}binom(t+a−2,a)−1]/(t−2),
    Λ_a(u)=u^{C−a−1}binom(u+a−1,a), η_a(u+1)=[2Λ_a(u)+u−3]/(2(u−1)),
    and evaluation at u=−j.

## Verification

- Poisedness determinants computed exactly for C=3..7 (A and B Veronese
  matrices nonzero).
- Full uniqueness statement verified directly for C=2..7: the quadratic
  kernel on composite profiles is 1-dimensional and equals span{Q_C}.
- Nesting lemmas verified for C=4..7.
- Top-layer determinants verified for C=3..8.

## Status

Site: 25 papers, 26 doc pages, 74 URLs. 39 relevant tests pass.
No twin-prime or H1 progress claimed; the analytic barrier (four-factor
correlation outside Walsh's bilinear theorem) is unchanged.
