# Round 90 summary — P238 (verdict: PROVED, all four gates closed)

1. **Verdict**: P238 **proved**. `verify_constants.py` (python -I, Fractions only): **55/55 checks pass, 0 fail**.
2. **Statement**: PSW's (4.22) constant, with the round-89-corrected a_{k,q0,q1}, evaluates in closed form to
   **c_{h,k,l} = 𝔖_{k,l}(h)/(Γ(k)Γ(l)) = ∏_p (1−1/p)^{k+l−2} I_{p,h} / ((k−1)!(l−1)!)**, all k,l ≥ 2, h ≥ 1.
3. **Identification**: this is exactly MRT-II Thm 1.1(i)'s C_{k,l,h} and MRT-I (11)'s predicted leading coefficient;
   PSW and MRT-II provably carry the same explicit singular series for every fixed (k,l,h).
4. **Key algebra**: A_k(q) = B_k(q)/(k−1)! with B_k multiplicative (A_k is NOT multiplicative for k ≥ 3);
   A_k(p^e) = (1−1/p)^{k−1} Σ_{j≥e} C(j+k−2,k−2) p^{−j}/(k−1)!; master local identity
   F_p(h) = Σ_e c_{p^e}(h)B_k(p^e)B_l(p^e) = (1−1/p)^K I_{p,h} — proved analytically (Tonelli + hockey stick +
   coset measure) and machine-exact vs 3 independent I-routes incl. exact residue-class brute force.
5. **Gate a** (k=l=2 → σ_{−1}(h)/ζ(2), P237): CLOSED (local a ≤ 20 at 11 primes; full h ≤ 240 exact).
6. **Gate b** (h=1 → P235): c_{k,l,1} = C_{k,l}/((k−1)!(l−1)!) exactly. **CLOSED.**
7. **Gate c** (Euler product vs independent partial Dirichlet sums — truncated with
   slack-dominated error, certified rigorously end-to-end by the Referee's independent
   exact check, 16 rows Q=600): CLOSED.
   **Gate d** (MRT-I/II constants): CLOSED — identical object after Step-5 normalization lemma
   (the script's own gate-d assertion is a vacuous marker; content carried by Step 5 + the
   Step-4 grid).
8. **Consequences**: P235's 2^{−K} minorant gap = large-divisor tail, now identified on average
   (averaged theory carries the full 𝔖-normalization). h-dependence for k+l > 4 is NOT σ_{−1}-like
   nor σ_{3−K}-like: ρ_p(a) = I(a)/I(0) saturates per prime at explicit ρ_p(∞) < ∞
   (p=2 exact: 2, 16/5, 52/7, 40/9, 5136/31 for (2,2),(3,2),(3,3),(4,2),(5,5)); σ_{−1} collapse ⟺ k=l=2.
9. **Number fix (non-load-bearing)**: printed-(4.18) counterexample value is 5/3, not the 7/3 recorded in round-89 docs
   (Σ_{j≥0}d(3^{1+j})/3^j = 15/4); misprint verdict unchanged (8/9 ≠ 5/3).
10. **限定**: PSW is unrefereed v1 (shape/range risk; constant evaluation independent of its proof);
    averaged-only — nothing pointwise in x or fixed-h; P228 stays withdrawn/open; P233-type σ_{−1}(g)
    factor does not persist at higher orders (saturating ρ_p instead).
