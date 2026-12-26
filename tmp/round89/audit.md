# Referee audit — Round 89, P237 (averaged middle-range divisor correlations)

> **ROUND91 note (number correction; verdict unchanged):** this audit's two occurrences of
> "printed 7/3" (lines 83 and 192 below) carry a wrong value. The correct printed-(4.18)
> counterexample value at (k,q0,q1)=(2,3,3) is **5/3 = (4/9)(15/4)**, since
> Σ_{j≥0}d(3^{1+j})/3^j = Σ_{j≥0}(j+2)/3^j = 15/4 (not 21/4, which corresponds to
> Σ(j+3)/3^j — an off-by-one in the divisor value d(3^{j+1}) = j+2). The misprint verdict
> is unaffected either way (residue-forced 8/9 ≠ 5/3 ≠ 7/3). Per round-91 policy the body
> below is left as the historical record; the number has been corrected in every live
> document (see docs/ROUND91-psw-all-order-averaged-constant.md, correction sweep C3).

## VERDICT: ACCEPT WITH CORRECTIONS

P237's main statement is correct as written, and its constant is now **proved directly**
(the referee closed the identification the Prover could not). Two corrections are mandatory:
(C1) the "all but o(XG) pairs" corollary must be restated with an explicit epsilon
quantifier (the Prover's "letting ε ↓ 0 through a sequence" inference is invalid as
written); (C2) the constant documentation (proof.md Step 2(a), "Honest caveat", §4 item 5,
sources/psw record) must be replaced — the true diagnosis is a **misprint in PSW's printed
eq. (4.18)**, not "lossy HTML", and with the correction forced by PSW's own residue
definitions, (4.22) evaluates exactly to σ_{−1}(g)/ζ(2). No correction weakens the
proposition; the math gets strictly stronger.

---

## 0. What this referee fetched (record, per checklist item 1)

- `https://arxiv.org/abs/2503.02962` (WebFetch, live): title "Local divisor correlations
  in almost all short intervals"; authors Javier Pliego, Yu-Chen Sun, Mengdi Wang; only v1,
  submitted 2025-03-04; no journal ref; comments "36 pages. Comments welcome."; not
  withdrawn. Abstract verbatim confirms H₁ ≥ (log x)^{Φ(x)},
  (log x)^{1000k log k} ≤ H₂ ≤ H₁^{1−ε}, "almost all x ∈ [X,2X] and almost all 1 ≤ h ≤ H₂".
- `https://arxiv.org/html/2503.02962v1` (curl, full HTML; saved OUTSIDE the repo in the
  system temp dir, tag `audit_fetch_psw.html`; extracted text `psw_text.txt`): verbatim
  extracts of the abstract, Theorem 1.2, the convention "x ∼ X : X < x ⩽ 2X", Conjecture
  1.1, the raw LaTeX annotations of (4.18) and (4.22), the definition of F_{k,q0,q1} (S4.Ex48),
  c_q(h) (Ramanujan sum), I_q(H₁) (4.16), the assembly (4.29)/(4.32)–(4.34), and bib [10]
  (= MRT-I). The arXiv API (`export.arxiv.org/api/query?id_list=2503.02962`) returned 503
  (rate-limited), consistent with the Prover's operational note.
- Disk-level verification of Prover's saved fetches (read-only):
  `tmp/round89/mrt1_full.html` contains MRT-I Remark 1.2 with raw LaTeX
  `(\frac{6}{\pi^{2}}\sum_{d|h}\frac{1}{d})t^{2}` — the source record's quote is verbatim.
  `tmp/round87/audit.md` §1 audited Walsh 2610.40439v2 eq. (1.2) and accepted the
  normalization (no missing factor, p = 2 valid).
- Exact computations run by the referee with `python -I` (all scripts in system temp, none
  in the repo): (i) the Prover's `tmp/round89/check_constants.py` — Part A all True
  (a = 1..8 + exact ground-truth spots), Part B all False for both readings, matching the
  Prover's report; (ii) the referee's own from-scratch evaluation of PSW (4.22) — see §2.

## 1. Re-fetch gate (checklist item 1) — PASS

- The Prover's verbatim quote of Theorem 1.2 (sources/psw-2503.02962.md lines 17–21) matches
  the live HTML word for word: "Then, whenever (log X)^{Φ(X)} ⩽ H₁ ⩽ X^{1−ε₁} and
  (log X)^{1000k log k} ⩽ H₂ ⩽ H₁^{1−ε₂} one has Σ_{x∼X} Σ_{0<|h|⩽H₂} |Σ_{x<n⩽x+H₁} d_k(n)
  d_l(n+h) − c_{k,l,h} (log X)^{k+l−2} H₁| = o(X H₁ H₂ log^{k+l−2} X), where c_{k,l,h} > 0
  is some explicit constant defined in (4.22)."
- **Both averages are real**: the theorem's LHS is a double L¹ sum over x ∼ X AND
  0 < |h| ≤ H₂ (not x-average then h-average in two steps). The window condition
  H₁ ≥ (log X)^{Φ(X)} with Φ(X) → ∞ arbitrarily slowly is verbatim in the theorem, not a
  paraphrase. H₂ ≥ (log X)^{1000·k·log k} is verbatim.
- Exact error term: o(XH₁H₂·(log X)^{k+l−2}). Exact main constant: unnamed in the theorem,
  defined by (4.22) — see §2. No coprimality/gcd condition is imposed on (n, n+h); the
  summand is the raw product d_k(n)d_l(n+h), with all p-adic packing encoded in c_{h,k,l}.
- The quotes of (4.18)/(4.22) in sources/psw-2503.02962.md (lines 27–29) also match the live
  raw LaTeX exactly. In particular the HTML is **not** lossy: the annotation
  `a_{k,q_{0},q_{1}}=\frac{1}{(k-1)!}\prod_{p|q_{0}q_{1}}(1-\frac{1}{p})^{k}
  \prod_{p|q_{0}, p^{i_{p}}||q_{0}}(\sum_{j=0}^{\infty}\frac{d_{k}(p^{i_{p}+j})}{p^{j}})`
  is unambiguous. The Prover's diagnosis that lossy HTML blocked the re-derivation is wrong;
  see §2.

## 2. Constant identification (checklist item 2) — CLOSED by the referee; corrections C2 required

**(a) PSW's stated constant, verbatim, does NOT name σ_{−1}(g)/ζ(2).** The theorem says only
"some explicit constant defined in (4.22)". Moreover the Prover's chain point (a)
(proof.md lines 60–63: "PSW state c_{k,l,h} to be the divisor-correlation constant of the
conjecture they record ([2, Conjecture 3]...)") is an overstatement: PSW's Conjecture 1.1
(live text) asserts only "for some polynomial P_{k,l,h} of degree k+l−2" with **no leading
coefficient**, and nowhere in the fetched text do PSW assert that c_{h,k,l} equals that
coefficient. Point (a) must be dropped or rephrased (C2).

**(b) The printed (4.18) is a misprint in PSW's paper — and this, not HTML lossiness, is why
every re-derivation from it fails.** (4.18) claims a single formula for p | q0 regardless of
whether p | q1, namely (1−1/p)^k·Σ_{j≥0}d_k(p^{i+j})/p^j. But PSW's own definition
(F_{k,q0,q1}(s) = Σ_{(n,q1)=1} d_k(q0n)/n^s, P = Res_{s=1} x^sF(s)/s, both verbatim in the
live HTML) forces a different local factor when p | q1: the constraint (n,q1)=1 kills
v_p(n) ≥ 1, so d_k(q0n) contributes d_k(p^i)·(rest) there, and the true leading coefficient is
- p|q1, p^i||q0: a = d_k(p^i)·(1−1/p)^k   (k=2: (i+1)(1−1/p)²),
- p∤q1, p^i||q0: a = (1−1/p)^k·Σ_{j≥0}d_k(p^{i+j})/p^j.
Counterexample to the printed formula: (k,q0,q1) = (2,3,3). Then
F_{2,3,3}(s) = Σ_{(n,3)=1}d(3n)/n^s = 2ζ(s)²(1−3^{−s})² (since d(3n) = 2d(n) there), whose
residue expansion gives P(x) = (8/9)x·log x + O(x); the printed (4.18) instead gives
(1−1/3)²·Σ_{j≥0}d(3^{1+j})/3^j = (4/9)(21/4) = 7/3. These differ. (The referee also verified
(4.18) positively at (1,1) [a=1] and (p,1) [a=(1−1/p)²Σ_m], so the misprint is localized to
the p|q1 slots.) The misprint is harmless to PSW's proof: their argument evaluates the true
residue-defined P (the bound (4.27), P ≪ (log x)^{k−1}d_k(q0), stays true for the corrected
coefficient), so **the constant their theorem actually produces is the corrected-(4.22) one**.

**(c) The referee's independent evaluation of (4.22) with the corrected (4.18).** All
quantities are multiplicative, so (4.22) factors prime by prime: with A₂(q) := Σ_{q0q1=q}
μ(q1)a_{2,q0,q1}/(q0φ(q1)) and c_q(h) the Ramanujan sum,
c_{h,2,2} = Σ_{q≥1} c_q(h)A₂(q)². Exact rational computation from the definitions gives
**A₂(p^e) = p^{−e} identically** (analytic proof: for e ≥ 2,
A₂(p^e) = (1−1/p)²[S_e/p^e − e/(p^{e−1}(p−1))] = 1/p^e with
S_e = ((e+1)p−e)p/(p−1)²; e = 1 similar), hence

  c_{h,2,2} = Σ_{q≥1} c_q(h)/q² = σ_{−1}(h)/ζ(2),

the last step being the classical identity Σ_q c_q(h)q^{−s} = σ_{s−1}(h)/ζ(s) at s = 2.
Machine-checked exactly (`python -I`, Fractions only): local factor of (4.22) equals
(1−p^{−2})(1+p^{−1}+⋯+p^{−a}) for all a ≤ 20 at p ∈ {2,3,5,7,11,13,17,19,23,29,31}, and the
assembled Euler products equal σ_{−1}(h)·∏_{p≤300}(1−p^{−2}) exactly for every
h ∈ {1,…,100, 120, 180, 240, 360, 720}. Evaluation with the **printed** (4.18), by contrast,
mismatches from a = 1 (e.g. p=3, a=1: 1187/972 vs 32/27), confirming the misprint diagnosis.

**(d) The Prover's own evidence is sound but no longer load-bearing.** check_constants.py
Part A (Lemma 2, the Walsh/MRT local factor (1−t)²I_{p,h} = (1−t²)(1+⋯+t^a)) passes for
a = 1..8 plus exact ground-truth spots — the referee also re-derived the p-adic class table
by hand (measures t^s(1−t), t^a(1−2t), weights (s+1)², (s+1)(a+1) all confirmed) and finds
Lemma 2 correct. The MRT-I Ingham quote ((6/π²)Σ_{d|h}1/d)t² is verbatim on disk. Part B of
the Prover's script fails because it implements the printed (4.18) and additionally has a
normalization bug (their `S_rat(i) = (i+1−it)/(1−t)` should be /(1−t)²); notably the
Prover's "version B" reading already guessed the corrected local factor (1−t)²(i+1), so
their final constant conclusion was right even though their scripts did not close.

**Consequence:** P237's constant σ_{−1}(g)/ζ(2) is CORRECT and its attribution is upgraded
from "rests on chain (b)–(d)" to "proved directly from PSW's own residue definitions plus
the classical Ramanujan-sum identity". Correction C2 replaces the caveat accordingly.

## 3. Reduction logic (checklist item 3) — PASS, one wording correction (C1)

- **Both averages, one L¹ box:** verified verbatim (§1). P237's LHS
  Σ_{X<x≤2X}Σ_{1≤g≤G}|…| is a sub-sum of PSW's LHS with h = g ∈ [1,G] ⊂ (0,G] and all
  summands nonnegative (proof.md line 56 "Restricting to h ∈ [1,G] only shrinks the left
  side" — correct). Summing over g ≤ G is legitimate.
- **Upper restrictions are PSW's own hypotheses, not imported conservatism:** H₁ ≤ X^{1−ε₁}
  and H₂ ≤ H₁^{1−ε₂} appear verbatim in Theorem 1.2. The lower bound
  G ≥ (logX)^{2000·log2} is exactly PSW's (logX)^{1000·k·log k} at k = 2
  (proof.md line 52) — correctly derived.
- **Lower bound H ≥ X^{1/2+δ} is a weakening, honestly documented** (proof.md lines 42–45):
  a single fixed Φ with Φ(X) = o(log X) (e.g. Φ(X) = log log X) satisfies
  (log X)^{Φ(X)} ≤ X^{1/2+δ} for all large X, so one application of PSW's theorem covers
  every H in the stated range simultaneously; the Prover's Step 1 argument (lines 49–52) is
  correct.
- **Corollary:** the Markov step (proof.md lines 115–118) is correct: with
  m(x,g) = (σ_{−1}(g)/ζ(2))H(logX)² ≥ H(logX)²/ζ(2), #{|S−m| ≥ εm} ≤
  o(XHG(logX)²)·ζ(2)/(εH(logX)²) = o(XG) for each FIXED ε. But the final sentence
  "letting ε ↓ 0 through a sequence gives S = m(1+o(1)) for all but o(XG) pairs" is
  technically invalid — a countable union of o(XG) sets need not be o(XG). The intended and
  standard statement is the ε-quantifier form; correction C1 restates it. (The displayed
  first-moment bound itself needs no change.)

## 4. Scope honesty (checklist item 4) — PASS

- The displayed proposition (proof.md lines 33–40) claims only the averaged first-moment
  bound and an almost-all corollary; no pointwise-in-x, no fixed-g, no prime content. The
  statement as written contains no overclaim relative to PSW Theorem 1.2 (after C1).
- proof.md §4 item 1 (lines 147–150) explicitly documents that the withdrawn P228's pointwise
  middle-range claim is NOT restored; summary.md line 12 says "keep P228 withdrawn; do NOT
  upgrade P227/P232/P233/P236". Consistent.
- §4 items 2–4 (fixed shift, no twin primes, preprint risk) are accurate. §4 item 5 (constant
  caveat) is superseded by §2 of this audit and must be rewritten (C2) — the new text is
  strictly stronger.
- Minor nit, no action forced: "small fixed ε₁, ε₂ ∈ (0,1)" mirrors PSW's decorative "small";
  the mathematically operative condition is ε₁,ε₂ ∈ (0,1).

## 5. Ledger consistency (checklist item 5) — PASS, complementary

- **P236** (docs/LEDGER-COVERAGE-MAP.md line 42; round88 audit): near-full
  H ≥ X/(logX)^{2−η}, pointwise in ALL x, uniform g ≤ X, same constant σ_{−1}(g)/ζ(2).
  Overlap with P237's H-range (up to X^{1−ε₁}) is consistent: both give the same main term;
  P236 is strictly stronger where it applies (pointwise), P237 extends far below. No conflict.
- **P227/P233** (ledger lines 33, 39): pointwise ONE-SIDED lower bounds with constants
  strictly below σ_{−1}(g)/ζ(2) (θ²/4 factor etc.) at ALL x — consistent with an
  almost-all asymptotic whose exceptional o(XG) pairs may be atypical. No contradiction.
- P237 does not overlap-claim P233's uniformity in g, nor P234, nor P235. The proposed
  ledger action (summary.md line 12: insert P237 as averaged middle-range companion of P236,
  keep P228 withdrawn) is the right one. House style (row format of P227–P236) is matched by
  the summary; the eventual ledger row should state: import PSW2503 Thm 1.2 (unrefereed),
  constant σ_{−1}(g)/ζ(2) verified directly, averaged over (x,g), not pointwise.

## 6. Precise corrections

**(C1 — corollary quantifier.** Replace proof.md lines 38–40 and summary.md item 2's
corollary clause by:

> Consequently, for every fixed ε ∈ (0,1) there is a set E_ε ⊆ (X,2X] × [1,G] with
> |E_ε| = o_{δ,ε₁,ε₂,ε}(XG) such that for every (x,g) ∉ E_ε,
> | Σ_{x<n≤x+H} d(n)d(n+g) − (σ_{−1}(g)/ζ(2)) H (logX)² | ≤ ε·(σ_{−1}(g)/ζ(2)) H (logX)².
> (This is the standard "for all but o(XG) pairs, the asymptotic holds with relative error
> o(1)"; the o(1) is quantified per tolerance ε, not along a sequence of exceptional sets.)

**(C2 — constant attribution.** Replace Step 2(a) (proof.md lines 60–63), the "Honest
caveat" (lines 80–86), and §4 item 5 (lines 159–163), and the constant caveat in
sources/psw-2503.02962.md, by:

> **Constant (proved directly).** PSW's printed (4.18) contains a misprint: its second
> product ignores the constraint (n,q1)=1 in F_{k,q0,q1}. The leading coefficient forced by
> PSW's own definition P_{k,q0,q1} = Res_{s=1} x^sF_{k,q0,q1}(s)/s is
> a_{k,q0,q1} = (k−1)!⁻¹ ∏_{p|q0q1}(1−1/p)^k ∏_{p|q0, p∤q1, p^i||q0}(Σ_{j≥0}d_k(p^{i+j})/p^j)
> ∏_{p|q0q1, p|q1, p^i||q0} d_k(p^i)
> (check: F_{2,3,3}(s) = 2ζ(s)²(1−3^{−s})² gives leading coefficient 8/9, vs 7/3 from the
> printed (4.18)). With this correction — which is the constant PSW's proof actually
> produces, since their argument evaluates the residue-defined P — the sums in (4.22)
> satisfy A₂(q) := Σ_{q0q1=q} μ(q1)a_{2,q0,q1}/(q0φ(q1)) = 1/q exactly, whence
> c_{g,2,2} = Σ_{q≥1} c_q(g)/q² = σ_{−1}(g)/ζ(2) (classical Ramanujan-sum identity
> Σ_q c_q(g)q^{−s} = σ_{s−1}(g)/ζ(s) at s = 2). Verified in exact rational arithmetic:
> local identity (1−p^{−2})(1+p^{−1}+⋯+p^{−a}) for a ≤ 20 at eleven primes, and full Euler
> products equal to σ_{−1}(h)·∏_{p≤300}(1−p^{−2}) for h ≤ 720. Independent corroboration:
> Walsh Thm 1.1 / MRT-I–II normalization (Lemma 2; round-87 audit; Ingham leading term
> (6/π²)Σ_{d|h}1/d). PSW nowhere assert in their text that c_{h,k,l} equals the (unnamed)
> leading coefficient of Conjecture 1.1; that indirect route is dropped.

The referee's verification scripts are (outside the repo, system temp dir `r89audit`):
`audit_psw_constant.py` (printed (4.18): mismatch table), `audit_psw_constant_v2.py`
(corrected (4.18): all identities pass). The repo was not modified except this audit file.

## 7. What P237 (as corrected) does NOT prove, and the exact gap to withdrawn P228

- NOT pointwise in x: the asymptotic at a prescribed x, or at all x ∈ [X,2X], is not proved;
  the exceptional set can concentrate arbitrarily in x.
- NOT for any fixed shift g: a single g is a measure-zero slice of PSW's h-average; no L¹
  control on the (x,h)-box restricts to a slice. So P227/P232/P233/P236's pointwise or
  shift-uniform claims are untouched.
- NOT a twin-prime / Λ statement; and it inherits preprint risk from [PSW2503] (v1,
  unrefereed, with at least one confirmed misprint in a displayed formula).
- **The precise gap vs withdrawn P228:** P228 claimed, for every x ∈ [X,2X] and every
  1 ≤ g ≤ X at H ≥ X^{1/2+δ}, the pointwise asymptotic Σ_{x<n≤x+H}d(n)d(n+g) =
  (σ_{−1}(g)/ζ(2))H(logX)²(1+o(1)). P237 delivers exactly this only for all but o(XG) pairs
  with g ≤ H^{1−ε₂} ≤ X^{(1/2+δ)(1−ε₂)}. The missing object is a **localized dispersion
  bound**: sup_{x∈[X,2X]} |Σ_{x<n≤x+H}d(n)d(n+g) − m(x,g)| = o(H(logX)²) for fixed g.
  PSW's method controls only the L¹/L² mass over the (x,h)-box (major–arc comparison plus a
  Plancherel-transferred minor-arc second moment), which by design cannot exclude
  concentration of the error on a sparse set of window positions. Converting the global
  binary additive-divisor asymptotic (best error O(X^{2/3+ε}), DI 1982, per Drappeau Thm B)
  into windowed information by differencing loses O(X^{2/3+ε}) against a main term of size
  H(logX)² ≈ X^{1/2+δ}log²X — two powers of X short; the large-divisor (Kloosterman/
  spectral) cancellation that would recover it on every interval of length X^{1/2+δ} is
  exactly the open problem P228's proof foundered on. No fetched source (PSW intro; Drappeau
  full text; MRT-I/II; Walsh; failed-leads log) states or implies such a pointwise result;
  P228 remains withdrawn and open after this round.
