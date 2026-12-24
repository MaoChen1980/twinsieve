# Verification Discipline for Machine-Assisted Experimental Number Theory: A Field Report from a Twin-Prime Sieve Project

**Mao Chen**
savy.ch@gmail.com
Independent researcher
Repository: https://github.com/MaoChen1980/twinsieve

---

## Abstract

Machine-assisted mathematical research has produced increasingly sophisticated artifacts—formal proofs, large-scale computations, statistical tests—yet the question of *how to verify empirical claims* in this setting remains underdeveloped. Formal verification (e.g., Lean) addresses the correctness of deductive proofs but says nothing about whether a statistical null distribution was appropriate, whether a numerical "law" is an artifact of finite sampling, or whether an earlier conclusion was silently discarded. We report on a twelve-line engineering project on the twin-prime problem (404 tests, 136 ledgered propositions) in which we adopted four verification disciplines: (i) expected values must come from sources independent of the implementation; (ii) new tests must be validated by mutation testing; (iii) superseded conclusions must be retained with an explicit old→new record rather than deleted; (iv) every proposition must carry one of four status words and an explicit range. We document four cases in which these disciplines caused the project to **falsify its own earlier conclusions**: the reversal of the "parity boundary at z" claim (J3), the retraction of the "density weight is contaminated" premise (E11), the revision of the "hard-core zero cannot explain the residual" conclusion (M1), and the voiding of the "HL 6-tuple overestimates by 2×" claim (E9). We argue that such *self-falsification records* are the missing evidence type in current discussions of machine-checked mathematics, and that they are structurally different from what formal verification can provide. We propose a lightweight, transferable framework and discuss its limits.

**Keywords:** verification discipline, experimental number theory, mutation testing, self-falsification, machine-assisted mathematics, twin primes

---

## 1. Introduction

The 2024–2026 period has seen a rapid rise in machine-assisted mathematical work: large-scale computations, statistical experiments on arithmetic data, and formal proofs checked by proof assistants. A parallel discussion has emerged about *what counts as verification* in this setting. Formal proof assistants such as Lean can certify that a deductive argument is valid relative to its axioms; they cannot certify that the *statement being formalized* is the intended one, that its definitions are faithful, or—crucially for empirical work—that a statistical test was correctly specified.

The gap is not hypothetical. In late 2026, discussion around machine-checked formalizations of the Riemann Hypothesis and the Generalized Riemann Hypothesis noted that a Lean certificate "passed machine checks only" and that "remaining human checks are definition faithfulness, kernel soundness of the toolchain, … and the absence of a peer-reviewed human-readable account." A concurrent essay observed that "the referee was right, and so was Lean"—meaning that formal and human verification answer different questions and neither subsumes the other.

This paper addresses a related but distinct gap: **verification of empirical claims in machine-assisted number theory**. Empirical work produces propositions of the form "under null model M, statistic S exceeds threshold T at rate R on data D." Such propositions can be wrong in ways formal verification cannot detect:

- **Null-model mismatch.** If M is inappropriate for the discrete structure of D, S may over-reject at rates far above nominal, but the test will still "pass" its own internal checks.
- **Numerical artifacts.** A finite-range "law" may be a sampling artifact, not a stable regularity.
- **Silent supersession.** An earlier, incorrect conclusion may be quietly replaced, erasing the record of how the field arrived at its current beliefs.
- **Implementation coupling.** If expected values are derived from the same implementation being tested, the test cannot fail by construction.

We report on a twelve-line project on the twin-prime problem that adopted four disciplines designed to catch exactly these failure modes. The project is not a mathematical advance—it does not prove or disprove the twin-prime conjecture. It is a *methodological* artifact: a worked example of how a small, non-specialist team can run empirical number theory in a way that leaves a falsifiable, auditable record.

The paper's contribution is threefold:

1. A **concrete case record** of four self-falsifications, each caused by a specific discipline, each with reproducible artifacts.
2. A **transferable framework** of four disciplines and one ledger schema, expressed in a form that does not depend on the twin-prime context.
3. A **discussion** of where this framework sits relative to formal verification and to the emerging methodology literature on machine-assisted mathematics.

---

## 2. Background and Related Work

### 2.1 Empirical number theory and its verification practices

Empirical work on prime gaps, twin primes, and \(k\)-tuples has a long history of careful statistical analysis. Yamasaki & Yamasaki (1995) noted that prime gaps are even and therefore do not follow a continuous exponential distribution on \([0,\infty)\); Wolf (2014) introduced rescaling specifically to handle the discreteness. These observations establish that *null-model mismatch in prime-gap statistics is a known issue*, not a new discovery.

What is less well documented is *what happens when the mismatch is not corrected*—i.e., the quantitative consequences of using a continuous null model on discrete data, and the failure of standard negative controls to detect this. Our project's contribution here is a calibration: continuous Exp(1) nulls over-reject lattice-generated "perfect" data at 90.5%, while the same test calibrated on true exponential data over-rejects at only 4%. This is a *measurement* of a known mismatch, not the discovery of the mismatch.

### 2.2 Formal verification and its boundary

Formal proof assistants verify deductive validity. They do not verify:

- **Definition faithfulness**: whether the formal statement captures the intended mathematical object.
- **Axiom acceptability**: whether the axioms used are those the community accepts.
- **Empirical adequacy**: whether a statistical claim's null model, data range, and test statistic are appropriate.
- **Record integrity**: whether superseded conclusions are retained or erased.

The 2026 discussion around Lean-checked GRH formalizations made the first two boundaries explicit. The last two are the territory of this paper.

### 2.3 Methodology literature

A small but growing literature addresses *research methodology* for machine-assisted mathematics. Proposals include tiered epistemic gates, control disciplines, pre-registration, and claim ledgers. Our framework overlaps with these in spirit but differs in emphasis: we treat *self-falsification records* as the primary evidence, and the disciplines as the machinery that makes them possible.

---

## 3. The Project in Brief

The project (`twinsieve`) is an independent, non-commercial effort to make the twin-prime problem *computable, reproducible, and falsifiable* in its empirical aspects. It is not a proof attempt. Its scope is explicitly stated in the project report:

> This report covers the **computational / experimental / sieve-obstruction-quantification** branch of twin-prime research, **not** a survey of analytic number theory. Bounded gaps (GPY / Maynard–Tao), distribution levels (BV / BFI / EH), parity-breaking methods, automorphic forms, and the circle method are not systematically covered.

At the time of writing, the project comprises:

- **404 passing tests** (of which 21 are documentation-consistency guards, 383 are mathematical/engineering tests);
- **136 ledgered propositions**, each with one of four status words (`已证` / `已证伪` / `开放` / `被阻塞` — proved / falsified / open / blocked), an explicit range, and a reproducible anchor (test name, JSON field path, or external source);
- **Twelve lines of work** (labeled A, B, C, E, F, G, H, I, J, K, M, R), each with its own coordinate in a unified "sieve state" object;
- **Mutant testing** on every new test module (typically 4–7 mutants per module, all expected to be killed by the suite; equivalent mutants are recorded as such rather than forced to RED);
- A **repository** publicly available at https://github.com/MaoChen1980/twinsieve, with no DOI and no external peer review at the time of writing.

The project's self-description is candid about its limits: it does not prove or disprove the twin-prime conjecture; several of its "findings" are restatements or quantifications of known results; and its novelty claims are conservative.

---

## 4. Four Verification Disciplines

We adopted four disciplines, each targeting a specific failure mode. We state them in a form intended to be transferable to other empirical mathematical projects.

### D1. Independent expected values

**Rule.** Every expected value used in a test must come from a source independent of the implementation being tested: an external database (OEIS), a different algorithm (e.g., trial division vs. segmented sieve), a first-principles derivation (e.g., an identity proved by hand), or a published table (with a citable source).

**Failure mode targeted.** Tests that pass by construction because the expected value is derived from the same code that produces the actual value.

**Example.** The twin-prime constant \(2C_2\) is used in Hardy–Littlewood predictions. An early version of the project conflated \(2C_2\) with \(C_2\), producing predictions off by a factor of 2. The fix retained both constants (`C2_REFERENCE`, `TWO_C2_REFERENCE`) and cross-checked against OEIS A005597. A later defect—a truncated asymptotic branch in \(li_2(x)\)—was caught by comparing the computed \(10^7\) prediction against an independent recomputation; the old table entry ("predicted 52,823, +11.66%") was voided and replaced ("predicted 58,753.817, +0.385%").

### D2. Mutation testing as a gate

**Rule.** A new test module is accepted as a verification asset only after mutation testing: deliberately injected defects must be caught (test suite goes RED), and equivalent mutants (defects indistinguishable from correct behavior on all reachable inputs) must be *recorded as equivalent* rather than forced to RED.

**Failure mode targeted.** Test suites that are green but have no discriminative power.

**Example (J-line).** A mutant `M5` hardcoded `parity_determined = False` in an audit layer. It was found to be *observationally equivalent* to the correct behavior on all reachable inputs, because the relevant data vectors are identically zero for all \(d \mid P(z)\). Rather than claim a false RED, the project extracted the decision into a helper `parity_flag(data_even, data_odd)` with a positive-control unit test; the hardcoded mutant was then killed at the helper layer (`M5b` RED). The equivalence of `M5` at the audit layer was recorded explicitly.

**Example (R-line).** Of 6 mutants, 4 were RED, 1 was equivalent, and **1 survived**—and the surviving mutant was *recorded as surviving* rather than papered over. This is the discipline in its strongest form: a test suite that reports its own gaps.

### D3. Old→new retention

**Rule.** When a conclusion is superseded, the old conclusion is retained in the record with an explicit `old → new` annotation and the evidence that caused the change. It is not deleted.

**Failure mode targeted.** Silent supersession, in which a field's current beliefs are recorded but its error history is not—making it impossible to see which disciplines caught which errors, and impossible for later workers to learn from the record.

**Example (E11).** The project's ledger entry E11 originally read: "`model_fractions`'s weight integral from \(t_0 = 5\) is the source of \(K_n\) contamination; recompute under `li_n_asympt`." A first-principles re-derivation (E17) showed that the derivative of the truncated asymptotic expansion telescopes to \(1/\log^n x\) minus a final term—so \(K_n\) lives entirely in the counting-function layer and does not enter any density weight. The premise of E11 was **false**. The ledger retains E11 with an explicit `old → new` annotation: the original premise is marked as superseded, and the "real gap" (that the conditional gap-factor model had never been tested) is recorded as the operative content, subsequently tested by E18.

**Example (M1).** An earlier conclusion—"the residual variance deficit cannot be explained by hard-core or quadruple singular series"—was **reversed** after a mean-calibration step. Uncalibrated, the null family's mean was off by 6% (1.0605); after Newton calibration on the rate parameter (`dE/dr = −Var(gap)`, residual \(7.0 \times 10^{-13}\)), the null's pooled standard deviation was \(0.94873 < 0.95\), and the conclusion became: "the hard-core null explains about half of the deficit relative to Exp(1); a residual of \(\approx 8.3\%\) variance (\(\approx 4.2\%\) standard deviation) remains unexplained." The record retains both the old and the new conclusion.

### D4. Four status words, explicit range, reproducible anchor

**Rule.** Every ledgered proposition carries exactly one of four status words (`已证` / `已证伪` / `开放` / `被阻塞`), an explicit range (e.g., "\(x \le 10^7\)", "\(k = 2\ldots12\)"), and at least one reproducible anchor (a test name, a JSON field path, or an external source). Propositions without an anchor are treated as undecided.

**Failure mode targeted.** Vague status claims ("looks true," "seems consistent") and range-free assertions that silently extend finite-range evidence to universal claims.

**Example.** The project's ledger includes entries like:

- `H1` (identity \(M_{11}(z) = A(x) - P_2(\min(z,x))\)): **proved**, range \(z \ge 3\), anchor `tests/test_certcount.py::test_identity_holds_all_16_levels`.
- `B9.1` (true twin gaps remain under-dispersed relative to the lattice null): **proved**, range \(x \le 10^7\), anchor `results/lattice.json → real_vs_lattice_null.variance_pvalue_lower`.
- `E13` (\(K_n\) analytic expression): **open**, no range (universal), no anchor (undecided).
- `C7` (GEH-2 implies twin prime conjecture): **blocked**, because the premise GEH-2 is unproved and the arXiv preprint is unreviewed.

The four status words are fixed; introducing a fifth ("probably," "looks likely") is treated as a sign that the proposition has not been decided and must be rewritten or given an anchor.

---

## 5. Four Self-Falsifications

We now document the four cases in which the disciplines above caused the project to falsify its own earlier conclusions. These are the paper's central evidence.

### Case 1: The parity boundary at z (J3 → R)

**Initial claim (J3, round #25).** The project claimed that for moduli containing a prime factor \(> z\), the parity of \(\Omega\) among survivors becomes *immediately distinguishable*: "10/10 extended moduli all distinguishable." This was presented as a new regularity and used to argue that "what is missing is not the distribution level but the sieve depth."

**Falsification (R-line, round #34).** The R-line introduced a finer classification of moduli: *trivial* (one survivor), *separating* (even and odd counts differ), and *flat* (even and odd counts equal with \(n \ge 2\) survivors). Testing the extended-modulus claim, the project found a flat witness: for \(x = 10^6\), \(z = 30\), gap 2, modulus \(p = 8219\), there are 6 survivors, with even = 3 and odd = 3. This is an *indistinguishable* modulus containing a prime factor \(> z\).

**What was retained.** The J3 entry now reads: "**positive half proved** — moduli whose prime factors are all \(\le z\) satisfy \(A_d \equiv 0\) on survivors (Zero Theorem R1, gcd argument, does not require \(d\) squarefree); **negative half falsified** — moduli containing a \(>z\) prime factor include indistinguishable grey zone (witness \(p = 8219\))."

**Why this matters.** Without D3 (old→new retention), the "10/10 distinguishable" claim would have been quietly replaced by "there exists a grey zone," and the field would have lost the record that a single-point regularity was over-generalized and then corrected. The record now shows the *pattern* of error: a 10-point check was treated as universal, then a targeted search found a counterexample, and the claim was tightened.

### Case 2: The density-weight contamination premise (E11 → E17)

**Initial claim (E11).** "The weight integral from \(t_0 = 5\) is the source of \(K_n\) contamination; recompute under the `li_n_asympt` convention."

**Falsification (E17).** A first-principles derivation showed that the truncated asymptotic expansion \(F_n(x) = \sum_{j=0}^{J} (n)_j x / \log^{n+j} x\) has derivative

\[
F_n'(x) = \frac{1}{\log^n x} - \frac{(n)_{J+1}}{\log^{n+J+1} x},
\]

because adjacent terms telescope: \((n)_j (n+j) = (n)_{j+1}\). Hence \(K_n\), which lives in the *counting* function, has zero derivative and does not enter any *density* weight. The premise of E11 is **false**.

**What was retained.** E11's ledger entry now records the false premise as superseded and identifies the real gap: "the conditional gap-factor model has never been tested in this repository." That test (E18) subsequently found that the arithmetic-dependence model is compatible with the data (\(\max|z| = 2.74\)) while a constant-rate model is strongly rejected (\(\max|z| = 10.82\), 32/39 rows \(|z| > 2\)).

**Why this matters.** The falsification was not of a numerical claim but of a *modeling premise*. D1 (independent expected values) forced the derivation to be checked against the closed form, and D3 forced the false premise to be retained. Without these, E11's "recompute under `li_n_asympt`" would have looked like a neutral methodological preference, and the *reason* for it would have been lost.

### Case 3: The hard-core zero calibration (M1)

**Initial claim.** "The residual variance deficit cannot be explained by hard-core or quadruple singular series."

**Falsification.** A calibration step showed that the null family's mean was off by 6% (1.0605) before calibration. Newton calibration on the rate parameter (`dE/dr = −Var(gap)`, residual \(7.0 \times 10^{-13}\)) brought the pooled standard deviation to \(0.94873 < 0.95\), and the conclusion changed to: hard-core null explains about half of the deficit, with \(\approx 8.3\%\) variance (\(\approx 4.2\%\) std) remaining unexplained.

**What was retained.** Both conclusions are recorded, with the calibration step as the cause of the change.

**Why this matters.** This is a *reversal* of a substantive conclusion, not a refinement. The discipline that caught it was, in effect, a version of D1: the null family's expected mean was checked against an independent calculation, found to be off, and recalibrated. The record makes it possible to see that the earlier conclusion was an artifact of an uncalibrated null—a failure mode that would be invisible in a silent-supersession regime.

### Case 4: The HL 6-tuple "2× overestimate" (E9)

**Initial claim.** "The HL 6-tuple formula overestimates by about 2×" (predicted 141, observed 35).

**Falsification.** The original prediction used \(\int_2^x dt/\log^6 t\) (raw \(li_6\)), which is contaminated by a constant \(K_6 \approx 3.08\) that is negligible for \(n = 2\) but dominates for \(n \ge 6\). Under the correct convention \(S \cdot li_6^{\text{asympt}} = 34.72\), the prediction matches the observed 35 and 34 almost exactly. The "2× overestimate" was a **prediction-convention artifact**, not a data anomaly.

**What was retained.** E9 is marked as **falsified** with the old conclusion preserved.

**Why this matters.** This case shows that a *convention error* can masquerade as a *substantive finding*. D1 (independent expected values) is what caught it: the same arithmetic was recomputed under an independent (asymptotic) convention and produced a different answer. The record now warns any future worker: "when \(n \ge 6\), replace `li_n` with `li_n_asympt` before drawing conclusions."

---

## 6. A Transferable Framework

The four disciplines and the ledger schema can be stated independently of the twin-prime context.

### 6.1 The four disciplines

| # | Discipline | Failure mode targeted | Minimal artifact |
|---|---|---|---|
| D1 | Independent expected values | Tests that pass by construction | Source-anchored expected value; cross-algorithm check where possible |
| D2 | Mutation testing gate | Green suites with no discriminative power | Mutant list with RED/EQUIVALENT/SURVIVED labels |
| D3 | Old→new retention | Silent supersession | Superseded entries retained with explicit old→new and cause |
| D4 | Four status words + range + anchor | Vague status claims; range-free universalization | Ledger with fixed status vocabulary and mandatory anchors |

### 6.2 The ledger schema

Each proposition is a row:

| Field | Required | Content |
|---|---|---|
| ID | yes | Stable identifier (e.g., `H1`, `B9.1`, `R3`) |
| Statement | yes | One sentence, falsifiable, no hedging words |
| Status | yes | One of four words |
| Range | yes (unless universal) | Explicit interval and convention |
| Anchor | yes (if proved/falsified) | Test name, JSON field path, or external source |
| History | when superseded | `old → new` with cause |

A proposition without an anchor is **not** treated as proved or falsified, regardless of how it reads.

### 6.3 What the framework does not claim

- It does not claim that disciplined empirical work is *sufficient* for mathematical advance.
- It does not claim that formal verification is unnecessary; it claims that formal verification addresses a *different* question.
- It does not claim that these four disciplines are exhaustive; they are the four we found most productive in this project, and other projects may need others (e.g., pre-registration of statistical tests).

---

## 7. Discussion

### 7.1 Relationship to formal verification

Formal verification certifies *deductive validity relative to axioms and definitions*. It cannot certify:

- whether a statistical null distribution is appropriate for a discrete lattice;
- whether a finite-range "law" is a sampling artifact;
- whether an earlier conclusion was correctly superseded or silently deleted;
- whether a test suite has discriminative power (a Lean proof does not "run" on data).

The four disciplines here are aimed at exactly these questions. They are complementary to formal verification, not competitive with it. A project could in principle do both: formalize the deductive core in Lean and apply D1–D4 to the empirical periphery.

### 7.2 The self-falsification record as evidence

The methodological literature on machine-assisted mathematics has begun to articulate frameworks (tiered epistemic gates, pre-registration, claim ledgers). What it lacks is *worked examples* of these frameworks catching specific errors in real projects. The four cases above are such examples. Their value is not that the project was "rigorous"—it is that the *record itself* shows errors being caught and retained. A project that claimed to be rigorous but had no self-falsification record would have no such evidence.

We suggest that *self-falsification rate* — the number of ledgered propositions that a project has itself superseded—may be a more useful indicator of verification discipline than test count or proof length. A project with zero self-falsifications is either very small, very lucky, or not recording its history.

### 7.3 Limits

The project is not a mathematical advance. It does not prove or disprove the twin-prime conjecture; its own scope statement says so explicitly. Its empirical claims are mostly restricted to \(x \le 10^7\) or \(k \le 12\). Several of its "findings" are restatements or quantifications of known results (the parity barrier, the Hardy–Littlewood 6-tuple formula, the \(2/\theta\) linear-sieve bound). Its novelty claims should be read in that light.

The disciplines are also not free: mutation testing is laborious, old→new retention requires maintaining a growing ledger, and independent expected values are sometimes unavailable (in which case the proposition must remain *open*, not "probably true").

---

## 8. Conclusion

We have reported on a twelve-line engineering project on the twin-prime problem that adopted four verification disciplines—independent expected values, mutation testing, old→new retention, and status-word + range + anchor ledgering—and documented four cases in which these disciplines caused the project to falsify its own earlier conclusions. The cases include a reversal of a "regularity" (J3), a retraction of a modeling premise (E11), a reversal of a substantive conclusion about variance deficits (M1), and the voiding of a "2× overestimate" claim (E9).

We do not claim that this is mathematics. We claim that it is a *record* of how machine-assisted empirical mathematics can be made falsifiable and auditable, and that such records are the missing evidence type in current discussions of machine-checked mathematics. A Lean certificate can tell you that a proof is valid; it cannot tell you that a null distribution was appropriate, that a numerical law was not an artifact, or that an old conclusion was not silently deleted. Those are the questions this project's disciplines were designed to answer—and, in four recorded cases, they answered by falsifying the project's own claims.

The repository, ledger, and 404 tests are publicly available. The record is open for inspection, for reuse, and—most importantly—for falsification.

---

## Reproducibility

- Repository: https://github.com/MaoChen1980/twinsieve
- First commit: `9f982c5`
- Test suite: `python -m pytest tests/ -q` (404 passing at time of writing)
- Ledger: `docs/REPORT.md` §9 (136 propositions)
- Mutation scripts: `mutation_leftover.py`, and mutant lists in each test module's docstring
- Scope statement: `docs/REPORT.md` §0

No DOI, no external peer review, no release tag at time of writing. The repository is public; the record is offered in that form.

---

## References (selected; see repository for full ledger anchors)

- OEIS A007508 (twin prime counting function), A005597 (twin prime constant), A065421 (Brun's constant), A036061, A007530, A005250, A000230, A008407.
- Franze, C. S. (2010). *Sifting Limits for the \(\Lambda^2\Lambda^-\) Sieve*. arXiv:1012.3809v1.
- Booker, A. & Browning, T. D. (2016). *Square-free values of reducible polynomials*. Discrete Analysis 2016:8.
- Lichtman, J. D. (2025). *A modification of the linear sieve, and the count of twin primes*. Algebra & Number Theory 19:1.
- Sawin, W. & Shusterman, M. (2022). *Möbius function and twin primes over function fields* (and related).
- Yamasaki, Y. & Yamasaki, Y. (1995). On the gap distribution of prime numbers. (Discrete-gap correction.)
- Wolf, M. (2014). *Some heuristics on the gaps between consecutive primes*. (Rescaling for discreteness.)
- Smith, T. (2025). *A Generalized Elliott-Halberstam Conjecture Implying the Twin Prime Hypothesis*. arXiv:2511.14810v1 (unreviewed preprint; recorded as "claim" only).
- Project report: `docs/REPORT.md`, §0–§13, especially §4.4 (verification criteria), §9 (ledger), §11.4 (discipline list).

---

*Correspondence: Mao Chen, savy.ch@gmail.com. The author thanks the open-source community for the tools used (Python, NumPy, SciPy, pytest) and acknowledges that this work was produced with substantial assistance from AI language models, with all empirical claims anchored in reproducible tests and JSON artifacts as described.*