# Round 89 — P237: divisor correlations in the middle range (import-based)

**Prover round:** 89 (2026-12-26). **Mode:** pure theory; exact rational spot-checks only
(tmp/round89/check_constants.py). **Mission:** restore a two-sided asymptotic for
Σ_{x<n≤x+H} d₂(n)d₂(n+g) at H ≥ X^{1/2+δ} (the withdrawn P228) by importing the
strongest external theorem.

## 0. Scouting verdict (what the import can and cannot do)

Every candidate anchor was fetched live this round (records in sources/). The outcome
changes the shape of what can be proved:

* The strongest fetchable statement about Σ_{x<n≤x+H} d₂(n)d₂(n+h) as a function of the
  interval location x is **Pliego–Sun–Wang, arXiv:2503.02962v1, Theorem 1.2**. Its
  quantifiers are **averaged over both x ∈ (X,2X] and the shift h** (almost all x, almost
  all 0<|h|≤H₂), with H down to a power of log X — far below X^{1/2+δ}.
* No pointwise-in-x short-interval asymptotic for this correlation exists in any fetched
  source: DI 1982 is cited by Drappeau (Theorem B) and by PSW (introduction) only as a
  **global** result with error O(x^{2/3+ε}); Walsh 2610.40439 Theorem 1.1 is a smooth-window
  global statement whose error constant depends on the fixed window Φ (it cannot be
  evaluated on sharp intervals of length o(X)); MRT-II "short ranges" means short **shift**
  ranges with the n-sum global; Wang 2402.18342 is uniformity of a single divisor function
  on average over x. A global error bound cannot be localized (differencing two global sums
  does not isolate [x,x+H]), and trap (a) of the mission forbids interpolating smooth-window
  statements onto sharp intervals. Hence the pointwise middle-range claim of the old P228 is
  **not** reachable by import. P237 below is the strongest statement the verified imports
  support, with the gap stated explicitly (§4).

## 1. Statement

Let d₂ = d be the divisor function and σ_{−1}(g) = Σ_{d|g} 1/d.

> **P237 (middle-range divisor correlations, locally in x and on average in g).**
> Fix δ ∈ (0, 1/2) and small fixed ε₁, ε₂ ∈ (0,1). For all sufficiently large X, all H with
> X^{1/2+δ} ≤ H ≤ X^{1−ε₁}, and all G with (log X)^{2000 log 2} ≤ G ≤ H^{1−ε₂},
> > Σ_{X<x≤2X} Σ_{1≤g≤G} | Σ_{x<n≤x+H} d₂(n)d₂(n+g) − (σ_{−1}(g)/ζ(2)) H (log X)² |
> > = o(X H G (log X)²).
> Consequently, for every fixed ε ∈ (0,1) there is a set E_ε ⊆ (X,2X] × [1,G] with
> |E_ε| = o_{δ,ε₁,ε₂,ε}(XG) such that for every (x,g) ∉ E_ε,
> > | Σ_{x<n≤x+H} d(n)d(n+g) − (σ_{−1}(g)/ζ(2)) H (logX)² | ≤ ε·(σ_{−1}(g)/ζ(2)) H (logX)².
> (This is the standard "for all but o(XG) pairs, the asymptotic holds with relative error
> o(1)"; the o(1) is quantified per tolerance ε, not along a sequence of exceptional sets.)

The H-range is the mission's middle range; the theorem behind it in fact reaches down to
H ≥ (log X)^{Φ(X)} for any Φ → ∞, so the restriction to H ≥ X^{1/2+δ} is a weakening, not
a limit of the method. The shift-average length G may be taken up to H^{1−ε₂} ≈
X^{(1/2+δ)(1−ε₂)}.

## 2. Proof

**Step 1 (import and hypothesis check).** Apply [PSW2503, Theorem 1.2] with k = l = 2,
H₁ = H, H₂ = G. Hypotheses: k, l ≥ 2 ✓; (log X)^{Φ(X)} ≤ H, valid because
X^{1/2+δ} ≥ (log X)^{Φ(X)} for large X for any fixed δ > 0 and any Φ(X) = o(log X);
H ≤ X^{1−ε₁} ✓; (log X)^{1000·k·log k} = (log X)^{2000 log 2} ≤ G ✓; G ≤ H^{1−ε₂} ✓.
With the paper's convention x ∼ X : X < x ≤ 2X, the conclusion is
  Σ_{x∼X} Σ_{0<|h|≤G} | S(x,h) − c_{h,2,2} (log X)² H | = o(X H G (log X)²),   (2.1)
where S(x,h) = Σ_{x<n≤x+H} d₂(n)d₂(n+h) and c_{h,2,2} > 0 is their explicit singular
series (their eq. (4.22)). Restricting to h ∈ [1,G] only shrinks the left side.

**Step 2 (constant identification).** c_{g,2,2} = σ_{−1}(g)/ζ(2) for every fixed g ≥ 1.
The constant is **proved directly from PSW's own residue definitions** (see the Constant
paragraph below); the independent corroborations, in increasing order of directness:

(a) For k = l = 2 the leading constant is classical: MRT-I, Remark 1.2 (fetched,
sources/mrt1-1707.01315.md) quotes Ingham: the leading term of P_{2,2,h}(t) is
(6/π²)·(Σ_{d|g} 1/d)·t² = (σ_{−1}(g)/ζ(2)) t².

(b) The same normalization is carried by the two anchors verified end-to-end this round:
Walsh [W2610, Theorem 1.1] gives the global asymptotic with constant
𝔖_{2,2}(h) = ∏_p (1−p^{−1})²I_{p,h} (round 87 audited the normalization for h = 1; the
statement is quoted verbatim in sources/walsh-2610.40439.md), and the peer-reviewed
MRT-II [MRT2-1712, Theorem 1.1(i)] gives C_{2,2,h} = ∏_p 𝔖_{2,2,p}(h) with the identical
local factors (MRT-I defines 𝔖_{k,l,p}(h) = 𝔼[d_{k,p}(n)d_{l,p}(n+h)]·(1−1/p)^{k+l−2},
which is Walsh's (1−p^{−1})^{k+l−2}I_{p,h} term by term).

(c) Lemma 2 below evaluates the product exactly: ∏_p (1−t_p²)·(1+t_p+⋯+t_p^{a_p}) =
σ_{−1}(g)/ζ(2).

**Constant (proved directly).** PSW's printed (4.18) contains a misprint: its second
product ignores the constraint (n,q1)=1 in F_{k,q0,q1}. The leading coefficient forced by
PSW's own definition P_{k,q0,q1} = Res_{s=1} x^sF_{k,q0,q1}(s)/s is
a_{k,q0,q1} = (k−1)!⁻¹ ∏_{p|q0q1}(1−1/p)^k ∏_{p|q0, p∤q1, p^i||q0}(Σ_{j≥0}d_k(p^{i+j})/p^j)
∏_{p|q0q1, p|q1, p^i||q0} d_k(p^i)
(check: F_{2,3,3}(s) = 2ζ(s)²(1−3^{−s})² gives leading coefficient 8/9, vs 5/3 from the
printed (4.18) — value corrected 7/3 → 5/3 in round 91: Σ_{j≥0}d(3^{1+j})/3^j = 15/4,
not 21/4). With this correction — which is the constant PSW's proof actually
produces, since their argument evaluates the residue-defined P — the sums in (4.22)
satisfy A₂(q) := Σ_{q0q1=q} μ(q1)a_{2,q0,q1}/(q0φ(q1)) = 1/q exactly, whence
c_{g,2,2} = Σ_{q≥1} c_q(g)/q² = σ_{−1}(g)/ζ(2) (classical Ramanujan-sum identity
Σ_q c_q(g)q^{−s} = σ_{s−1}(g)/ζ(s) at s = 2). Verified in exact rational arithmetic
(independent Referee computations, tmp/round89/audit.md §2(c)): local identity
(1−p^{−2})(1+p^{−1}+⋯+p^{−a}) for a ≤ 20 at eleven primes, and full Euler
products equal to σ_{−1}(h)·∏_{p≤300}(1−p^{−2}) for h ≤ 720. Independent corroboration:
Walsh Thm 1.1 / MRT-I–II normalization (Lemma 2; round-87 audit; Ingham leading term
(6/π²)Σ_{d|h}1/d). PSW nowhere assert in their text that c_{h,k,l} equals the (unnamed)
leading coefficient of Conjecture 1.1; that indirect route is dropped. For the ledger this
means: the *shape and range* of P237 come from [PSW2503] as quoted (unrefereed preprint);
the *constant* is proved outright as above.

**Lemma 2 (exact; the local computation).** For h = ∏_p p^{a_p} (a_p ≥ 0), put
t = 1/p. Then
  (1−t)² I_{p,h} = (1−t²)(1 + t + ⋯ + t^{a}),  I_{p,h} = ∫_{Z_p} d(p^{v_p(u)}) d(p^{v_p(u+h)}) du,
and hence 𝔖_{2,2}(h) = ∏_p (1−t²)(1+t+⋯+t^{a}) = ζ(2)^{−1} σ_{−1}(h).

*Proof.* Partition Z_p by the pair (v_p(u), v_p(u+h)) = (s,t') ∈ ℕ². The congruences
u ≡ 0 (p^s), u ≡ −h (p^{t'}) are compatible iff min(s,t') ≤ a; solutions form a coset mod
p^{max(s,t')}, and k ↦ u₀ + p^{max}k shifts only the valuations that equal max. Counting
surviving digits of k mod p gives:

* a = 0: (0,0): (p−2)/p; (s,0),(0,t') s,t' ≥ 1: t^{s}(1−t), weight (s+1); (s,t') both ≥ 1:
  impossible. So I = (1−2t) + 2(1−t)Σ_{s≥1}(s+1)t^s = (1+t)/(1−t), and
  (1−t)²I = (1−t²)(1) ✓.
* a ≥ 1: (0,0): 1−t (only u ≡ 0 mod p is excluded, since −h ≡ 0); (s,0),(0,t'): impossible;
  (s,s), s < a: t^s(1−t), weight (s+1)²; (a,a): t^a(1−2t) (two distinct excluded digit
  classes since p ∤ h/p^a), weight (a+1)²; (s,a) s>a and (a,t') t'>a: t^{max}(1−t), weight
  (s+1)(a+1); all other pairs: 0. Summing the measures gives 1, and
  I(a) = (1−t) + (1−t)Σ_{s<a}(s+1)²t^s + (a+1)²t^a(1−2t) + 2(a+1)(1−t)Σ_{s>a}(s+1)t^s.
  A short manipulation (done symbolically for a ≤ 8 in check_constants.py, Part A) yields
  (1−t)²I(a) = (1−t²)(1+t+⋯+t^a). Independent exact checks: the table evaluates to the
  direct residue computation I_{2,2} = 9/2 at p = 2, h = 2 (local factor 9/8 =
  (1−2^{−2})(1+2^{−1})), and the table was re-verified against a capped-valuation
  enumeration of residues at 8 (p,h) pairs (exact fractions; residual mass ≤ p^{−30}).

Multiplying over p: ∏_p (1−t_p²) · ∏_{p^a‖h} (1+t+⋯+t^a) = ζ(2)^{−1} · σ_{−1}(h), since
1+t+⋯+t^a = Σ_{i=0}^{a} p^{−i}. ∎

**Step 3 (two-sidedness by Markov).** Fix ε ∈ (0,1). The main term in (2.1) with
Step 2's constant is m(x,g) = (σ_{−1}(g)/ζ(2)) H (log X)² ≥ H(log X)²/ζ(2). The number of
pairs with |S(x,g) − m(x,g)| ≥ ε·m(x,g) is at most
  o(XHG(log X)²) / (εH(log X)²/ζ(2)) = o(XG).
Hence, for this fixed ε, all but o_{δ,ε₁,ε₂,ε}(XG) pairs satisfy
|S(x,g) − m(x,g)| ≤ ε·m(x,g) — exactly the corollary as stated in §1. (One must not
diagonalize: a countable union of o(XG) exceptional sets need not be o(XG), so the
relative-error form o(1) is kept with ε as a fixed per-statement tolerance, not obtained
along a sequence of exceptional sets.) ∎

**Remark (no numerics used).** Every check above is exact rational algebra
(check_constants.py, run with python -I); the only "numerics" are exact Fractions used as
spot evaluations of identities already verified symbolically.

## 3. External dependencies

| ID | Source | What is used | Fetched |
|---|---|---|---|
| [PSW2503] | Pliego–Sun–Wang, arXiv:2503.02962v1, Theorem 1.2 | the averaged two-sided asymptotic (shape, ranges, error) | 2026-12-26, https://arxiv.org/html/2503.02962v1 |
| [W2610] | Walsh, arXiv:2610.40439v2, Theorem 1.1 | singular-series normalization 𝔖_{2,2} | 2026-12-26, https://arxiv.org/html/2610.40439v2 (also round 87 audit) |
| [MRT1-1707] | Matomäki–Radziwiłł–Tao, arXiv:1707.01315, Remark 1.2 + local factors | Ingham's leading constant (6/π²)Σ_{d‖g}1/d; 𝔖_{k,l,p} ≡ Walsh local factor | 2026-12-26, https://arxiv.org/html/1707.01315v2 |
| [MRT2-1712] | Matomäki–Radziwiłł–Tao, arXiv:1712.08840, Theorem 1.1(i) | peer-reviewed C_{2,2,h} = ∏_p𝔖_{2,2,p}(h) | 2026-12-26, https://arxiv.org/html/1712.08840v2 |
| [D1504] | Drappeau, arXiv:1504.05549v4, Theorem B + bibliography | secondary restatement of DI82a (global only) | 2026-12-26, https://ar5iv.labs.arxiv.org/html/1504.05549 |
| [DI82a] | Deshouillers–Iwaniec, JLMS (2) 26 (1982), 1–14 | bibliographic only; contents cited solely via the fetched restatements above | not on arXiv |

In-house consistency: P236 (round 88, accepted) produces the same main constant
σ_{−1}(g)/ζ(2) for near-full H with all x and uniform g ≤ X; P237 extends the range of H
but weakens the quantifiers to almost-all (x,g).

Failed leads: Topacogullari "additive divisor problem in short intervals" (does not
exist on arXiv); Sahay dispersion/twin-prime paper (not found; guessed ID is a quantum
optics paper). Full log: sources/failed-leads.md.

## 4. 限定 (what P237 does NOT prove)

1. **Not pointwise in x.** The conclusion holds for all but o(XG) pairs (x,g); the
   asymptotic at a *prescribed* x, or at *all* x ∈ [X,2X], is not proved. The withdrawn
   P228 claimed exactly the pointwise middle-range statement; that claim remains open
   after this round.
2. **Not for a fixed shift.** A fixed g is a measure-zero slice of the h-average in
   [PSW2503, Thm 1.2]; no L¹ control over the (x,h)-box restricts to a single shift. In
   particular P237 does not upgrade the shift-uniformity of P227/P232/P233/P236.
3. **Not a twin-prime result.** Nothing here concerns primes, Λ, or prime gaps; it is a
   divisor-correlation statement. Its ledger use is limited to contexts that tolerate
   exceptional sets of density o(1) in both the interval position and the shift.
4. **Preprint risk.** [PSW2503] is arXiv v1 (March 2025), not known to be refereed; the
   peer-reviewed anchors ([MRT2-1712], [MRT1-1707], [W2610]) carry the constant but not
   the short-interval range.
5. **Constant (proved directly).** PSW's printed (4.18) contains a misprint: its second
   product ignores the constraint (n,q1)=1 in F_{k,q0,q1}; the leading coefficient forced
   by PSW's own residue definition is d_k(p^i)(1−1/p)^k in the p|q1 slots (counterexample
   (k,q0,q1)=(2,3,3): true 8/9 vs printed 5/3). With this correction — the constant PSW's
   proof actually produces — A₂(q) = 1/q exactly and
   c_{g,2,2} = Σ_q c_q(g)/q² = σ_{−1}(g)/ζ(2) (Ramanujan-sum identity at s = 2); exact
   rational verification in audit.md §2(c) (local identity a ≤ 20 at eleven primes; full
   Euler products to h ≤ 720), corroborated by Walsh/MRT-I–II normalization (Lemma 2,
   round-87 audit, Ingham's (6/π²)Σ_{d|h}1/d). PSW nowhere assert c_{h,k,l} equals the
   (unnamed) leading coefficient of their Conjecture 1.1; that indirect route is dropped.
6. **What would close the pointwise gap.** A dispersion/Kloosterman-type estimate yielding,
   pointwise in x and for fixed g, an error o(H(log X)²) at H ≥ X^{1/2+δ} — i.e. a localized
   form of the divisor-correlation conjecture error term. The best fetched global error is
   O(X^{2/3+ε}) (DI 1982, via [D1504, Thm B]), two powers of X short of what localization
   at X^{1/2+δ} demands; no published improvement of the localized problem is known to
   this round's fetches.
