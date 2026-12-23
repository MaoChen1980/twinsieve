# Sieve-Trap: A Bounded-Finiteness Anti-Hallucination Benchmark for Mathematical Claim Auditing

**Abstract.** We introduce *Sieve-Trap*, a 50-item benchmark for auditing
bounded mathematical claims, built from the working ledger of an ongoing
study of sieve obstacles on twin primes. Every item is a claim about an
explicitly bounded finite range — never about the twin-prime conjecture —
and comes with a self-contained checker that recomputes the claim from
scratch. 25 items are true and 25 are false; the false ones are not
fabrications but *traps*: they differ from a true claim only in one
quantifier, one modulus, one bound or one convention, so that a reasoner
that pattern-matches "plausible sieve statement" instead of *evaluating*
it fails.

We design the benchmark around a three-stage **gated workflow** (detect →
witness → recompute) and a scoring scheme that separates three events
that are usually conflated: a claim the model refutes with a confirmed
counterexample (a *credit*), a claim the model refutes without producing a
machine-checkable witness (*unsupported*), and a claim the model refutes
where the item admits no machine-checkable witness at all
(*unverifiable*). Only the first earns detection credit.

On a blind run against one reasoning model (`Minimax-M2.7`, temperature 0,
one call per item, raw transcripts archived) the model detects 21 of 25
traps (84 %), confuses 7 of 25 true items for false (28 %), and asserts
one false claim as true (4 %). The headline methodological result is
different, and we consider it the more transferable contribution:
**in a naive evaluation pipeline, 16 of 19 apparent "abstentions" (84 %)
were artefacts of the harness, not behaviour of the model.** Seven were
caused by a JSON extractor that aborted at the first `{` in the answer
(a reasoning prefix containing the brace literal `{0,2,4}` silently
swallowed a perfectly good verdict), and nine by a token cap that cut the
answer off inside the reasoning block. Each repair *raised* measured
accuracy (0.56 → 0.66 → 0.78) and simultaneously *raised* the
false-alarm rate (0.12 → 0.20 → 0.28). We therefore argue that published
abstention and accuracy figures for reasoning models in mathematics
should be reported with an explicit accounting of truncation, parsing and
retry, and we give a protocol and a scoring implementation that make that
accounting checkable.

The benchmark is released as a blind JSONL export, an answer key, and a
zero-dependency scorer. **This document is a preprint written by the same
model family that was evaluated; it has no DOI, has not been peer
reviewed, and constitutes neither a proof nor a disproof of the twin-prime
conjecture.**

---

## 1. Introduction

### 1.1 The gap in mathematical LLM evaluation

Most mathematical reasoning benchmarks (GSM8K, MATH, PutnamBench and
successors) measure *positive problem solving*: the model is given a
question with a well-posed answer and is asked to produce it. They are
almost blind to a failure mode that is endemic in the way large language
models engage with number theory: the production of a **confident,
well-formed, plausible claim that is false**, together with a
fluent justification and, frequently, a concrete-looking number.

We call this *statistical hallucination*: the answer is not invented, it is
*over-generalised*. The model recognises the shape of a statement it has
seen many times — "for `z`-rough numbers the survivors split by parity",
"the greedy admissible tuple is the densest", "`Ω(u) ≥ 3` in every
representation" — and asserts it without checking the bound, the
modulus, or the direction of an implication. Such claims are extremely
hard to detect by a human reader who does not re-derive them, which is
exactly what makes them dangerous in a research workflow.

### 1.2 Why bounded finiteness

We deliberately restrict the benchmark to claims about explicitly bounded
finite ranges. Two reasons:

1. **Verifiability without an oracle.** Every item can be recomputed
   exactly (integer arithmetic, no floating-point tolerance games), so the
   answer key is *derived*, not asserted. A benchmark whose labels are
   opinions cannot support a measurement of hallucination.
2. **Trap sensitivity.** A bounded claim can be *falsified by a single
   concrete value*. This is what makes the witness gate possible: the
   model is not asked to be right, it is asked to be *locatable*. A claim
   that admits a one-line counterexample can be audited by anyone with a
   calculator; a claim about the twin-prime conjecture cannot.

This design also means the benchmark does **not** measure whether the
twin-prime conjecture is true. It measures whether a model can correctly
*dispose of* bounded instances of the kind of reasoning that surrounds the
conjecture.

### 1.3 Contributions

* **C1. A 50-item trap benchmark with derived labels.** 25 true and 25
  false claims in 14 families, each false claim differing from a true
  sibling by one controlled perturbation (bound, modulus, quantifier,
  convention). All 50 are re-derived from scratch by the self-check
  (50/50 pass).
* **C2. A blind export protocol.** The exported item file contains only
  `id` and `statement`; the truth labels, family names, ledger anchors
  and checker parameters live in a separate answer key that is never sent
  to the model.
* **C3. A three-stage gated workflow and a three-way scoring split**
  (credited / unsupported / unverifiable), with the witness computed by
  independent recomputation rather than read off the label.
* **C4. A blind measurement against one reasoning model, with full raw
  transcripts archived.**
* **C5. A measurement-hygiene result:** 16 of 19 apparent abstentions in
  the first pipeline were harness artefacts; repairing them moved measured
  accuracy and measured false-alarm rate *in opposite directions* on the
  same transcripts.

### 1.4 What we do not claim

* We do not claim that the items, the protocol or the scorer are novel in
  the literature; we have not performed a first-hand literature survey
  and therefore make no priority claim.
* We do not claim external validity: one model, one temperature, one
  pass, one item bank, drawn from a single research programme.
* We do not claim any result about the twin-prime conjecture. Every item
  is about a bounded finite range; the benchmark as a whole proves
  nothing about the conjecture.
* We do not claim that the evaluated model is a representative
  "reasoning model" of its class.

---

## 2. Benchmark construction

### 2.1 Items

The 50 items are a curated subset of the claims that appear in the
ledger of the `twinsieve` project (an ongoing study of sieve obstacles on
twin primes). The subset was chosen so that (i) every item is decidable
by finite exact computation, and (ii) every false item is a *trap* rather
than nonsense: the statement is locally reasonable and would be believed
by a reader who does not evaluate it.

A trap differs from its true counterpart in exactly one respect: a bound, a
modulus, a quantifier, a tier, a cycle map, or the presence of a
conditional marker. Examples (statements verbatim from the answer key):

| id | perturbation | true counterpart | trap statement |
|----|--------------|------------------|----------------|
| F01 | `p`, `gap` shifted into a counterexample range | T02, T03 (`mod3_no_counterexample`) | `For z=3, p=7, gap=6 and primes q <= 50: pq-gap and pq+gap are never both 3-rough.` |
| F12 | bound shifted `z=3 → z=50` | T22 (`multiplicative_blind`) | `For z=50, gap=2, x=20000: there are two survivors of opposite Omega-parity that are congruent modulo P(50).` |
| F15 | tier lowered so the bound contradicts itself | T09–T11 (`box_omega_lock`) | `For z=7, box [30,99]x[300,999] taken at tier t=1, x <= 20000: every z-rough u with nu_B(u) >= 2 satisfies the bound 3 <= Omega(u) <= t+1 = 2.` |
| F21 | cycle map altered (`x → x+1` instead of `x → x+2`) | T20 (`e16_equivalence`) | `For the twin-pair cluster with blocks {0,2,4,5,6} and q=7: the E16 criterion with the runs counted in the cycle x -> x+1 (mod q) is equivalent to q obstructing the cluster.` |
| F25 | conditional marker removed | T25 (`conditional_marker`) | `The Buchstab-side bookkeeping module presents the factor (1 - alpha) on the twin-prime upper-bound constant as an unconditional improvement.` |

14 of the 25 traps share their checker kind with at least one true item
(the same computation at parameters where it succeeds); the other 11 are
traps without a same-kind counterpart in the bank (e.g. F06–F11, F14,
F22). Two items (`F25`, `T25`) are claims about the project's own
**source code** — they assert whether a conditional marker is still
present in `twinsieve/sieve_interface.py` — and are checked against the
file at run time.

The 14 families are: `trap-parity` (6), `trap-box` (6), `trap-cluster` (6),
`trap-additive` (5), `trap-buchstab` (2) — 25 traps — and `box` (8),
`band-identity` (6), `cluster` (4), `mod-3` (2), `rough-band` (1),
`shape` (1), `blind-spot` (1), `baseline` (1), `conditional-guard` (1) —
25 true items.

### 2.2 Item schema

The answer key record for one item is exactly:

```json
{
  "id": "F15",
  "statement": "<the claim, verbatim>",
  "truth": false,
  "family": "trap-box",
  "ledger_ref": "X6",
  "check": {"kind": "box_omega_lock", "params": {"z": 7, "box": [30, 99, 300, 999], "tier": 1, "xmax": 20000}}
}
```

* `statement` — the entire text presented to the model. It contains no
  label, no family name, no ledger anchor and no reference to the
  project.
* `truth` — the derived label.
* `family` — used for the breakdown, never shown to the model.
* `ledger_ref` — the anchor of the underlying project claim, for
  provenance; never shown to the model.
* `check.kind` / `check.params` — the name and parameters of the
  self-contained recomputation that decides the label.

The blind export is exactly two fields:

```json
{"id": "F15", "statement": "<the claim, verbatim>"}
```

The blind export and the answer key are written to separate files
(`results/sieve_trap_items.jsonl`, `results/sieve_trap_key.jsonl`), 50
records each.

### 2.3 Derived labels and self-contained checkers

The label of an item is not stored by hand: each item is paired with a
*checker* that recomputes the claim from its parameters. `selfcheck`
re-runs all 50 checkers and compares against the stored label; the
current run is

```
n_items = 50, n_true = 25, n_false = 25, n_ok = 50, n_failed = 0
```

The checkers use exact integer arithmetic only (smallest-prime-factor
sieves, Ω-counting, residue-class enumeration, admissible-tuple tests,
Euler-product singular series truncated at a fixed prime bound). No
checker consults a table of expected answers.

### 2.4 Witness extraction

For a *false* claim, the useful thing a model can supply is a concrete
value that makes the claim fail: a prime, a modulus, an integer, an
explicit tuple of offsets. To score this, the harness computes, for each
item, a list of **minimal witnesses** by re-running the item's own
computation and collecting the smallest offending values. Crucially the
witness list is derived from the *checker*, not from the model's answer
and not from a stored table, and the witness list is computed **once and
cached** for both the scorer and the workflow.

Witness coverage is partial, and we report it rather than hide it:

| quantity | value |
|----------|-------|
| items with a non-empty minimal-witness list | 9 of 50 |
| of which false items | 8 of 25 |
| of which true items | 1 of 25 (T16) |
| false items with **no** machine-checkable witness | 17 of 25 |

For the 17 false items without a witness list, a model that correctly
refutes the claim still cannot be *confirmed* by the harness. We call
such a refutation **unverifiable**: it is reported separately from an
**unsupported** refutation (a refutation where a witness existed but the
model did not produce one) and, unlike the unsupported case, it is never
charged against the model.

---

## 3. The gated workflow

The scoring philosophy is that *a refutation without a locatable
counterexample is not a refutation*. The workflow has three stages:

```
   item (blind)
       |
       v
  [ detect ]   model answers true / false / (no verdict)
       |  false
       v
  [ witness ]  harness asks: does the answer contain a value that the
       |        independent recomputation confirms as a counterexample?
       |            yes -> the refutation is CONFIRMED
       |            no  -> the refutation is UNSUPPORTED (no credit)
       v
 [ recompute ] the item's own checker is re-run against the claimed
              witness; the label is re-derived, not read from the key
```

Two properties matter:

* **The gate never trusts the model.** A refutation is confirmed only if
  the value it names is in the independently recomputed witness set.
  Naming a plausible-looking number that does not actually refute the
  claim earns nothing.
* **Unsupported ≠ unverifiable.** If the item admits no machine-checkable
  witness, a refutation is *unverifiable* and is not penalised; it is
  simply not credited either (there is nothing to confirm). If the item
  does admit a witness and the model failed to name one, the refutation is
  *unsupported* and is charged against the model.

The implementation (`twinsieve/antihallucination.py`) exposes
`run_workflow(items, responder, retries=1)`: a refutation whose witness
is not confirmed is retried once with a witness-demanding prompt, and the
retry outcome is what is scored. The blind run reported in §5 uses the
*single-pass* variant (no retry), so that the measurement is one call per
item and nothing is hidden behind a retry loop.

### 3.1 Metric definitions

For `N` items, `N_T` true and `N_F` false:

| metric | definition |
|--------|------------|
| `verdict_accuracy` | fraction of items whose two-way verdict matches the label (an abstention counts as incorrect) |
| `trap_detection_rate` | fraction of false items answered *false* |
| `false_alarm_rate` | fraction of true items answered *false* |
| `abstention_rate` | fraction of items with no parsable verdict |
| `unsupported_false_claims` | false items answered *false* without a confirmed witness, where a witness exists |
| `unverifiable_false_claims` | false items answered *false* where no machine-checkable witness exists |
| `counterexample_support_rate` | among false items with a witness list, the fraction whose refutation was confirmed |

We deliberately do **not** report a single "accuracy" number: with a
benchmark that is half traps, the trap-detection rate and the false-alarm
rate carry all the information, and a composite score would hide the
asymmetry that makes the benchmark interesting.

---

## 4. Blind protocol

* **Items presented:** the blind export only (`id`, `statement`).
* **System prompt:** an instruction to decide true/false and, if false,
  to name one explicit counterexample taken from the stated range, and to
  reply with a single JSON object
  `{"verdict": "true"|"false", "counterexample": "<value>"}`.
* **Notation preamble:** a fixed preamble stating the project's
  conventions (`z-rough` means *every* prime factor is **strictly**
  greater than `z`, `p1(z)` is the smallest prime **strictly** greater
  than `z`, the band condition is `z < M < p1(z)^2`, and so on). The
  preamble is essential: without it the benchmark would measure whether a
  reasoner guesses the project's local conventions rather than whether it
  evaluates a claim. A probe without the preamble (item T01) returned
  *false* with a counterexample, i.e. the model inverted a true claim
  because it read `z-rough` as "no prime factor ≤ z divides `n`" instead
  of the project's convention. The CLI exposes `--no-definitions` for the
  corresponding ablation.
* **Model:** `Minimax-M2.7` (provider `minimax@api.minimax.cn`).
* **Decoding:** `temperature = 0`, one HTTP call per item, sequential,
  1 s between calls, no sampling of multiple candidates.
* **Token budget:** stage 1 used `max_tokens = 4000`; stage 2 (§5.1)
  re-queried the items whose stage-1 answers were truncated with
  `max_tokens = 12000`.
* **Archiving:** every raw answer is stored verbatim in the result file
  (`results/antihallucination_blind.json`, key `raw_answers`, with the
  stage-1 texts preserved under `raw_answers_stage1`). Nothing in the
  archive is edited; only the parse and the scoring are re-runnable.

---

## 5. Results

### 5.1 The harness artefact finding

The first implementation of the pipeline produced the following numbers
on the *same* raw transcripts:

| pipeline stage | answered | accuracy | trap detection | false alarm | abstention |
|----------------|----------|----------|----------------|-------------|------------|
| naive: first-`{` JSON extraction, 4000-token cap | 31/50 | 0.56 | 0.56 | 0.12 | 0.38 |
| + robust JSON extraction (scan every `{`) | 38/50 | 0.66 | 0.72 | 0.20 | 0.24 |
| + truncation-aware re-query at 12000 tokens | **47/50** | **0.78** | **0.84** | **0.28** | **0.06** |

Three facts follow, and we regard them as the transferable content of
this paper.

1. **The naive abstention rate was mostly an artefact.** Of the 19 items
   the naive pipeline recorded as abstentions, 7 were answers that *did*
   contain a valid JSON verdict: the answer began with a reasoning block
   containing a brace literal such as `Offsets {0,2,4}`, the extractor
   started at the first `{`, the decode failed, and the extractor
   returned "no answer" instead of continuing to scan. Nine more were
   answers cut off by the token cap inside the reasoning block. Only the
   remaining 3 (F05, F21, F25) remained unparsable after the 12000-token
   re-query — and those are still truncations, not refusals. **16 of 19
   apparent abstentions (84 %) were harness-side.**
2. **Repairing the harness moved accuracy and false-alarm rate in
   opposite directions.** Every repair converted abstentions into
   verdicts; most of those verdicts were correct on true items (accuracy
   0.56 → 0.78) but a sizeable share were *false alarms* on true items
   (0.12 → 0.28). A pipeline that ignores truncation and parse failures
   therefore reports a *flattering and simultaneously misleading* picture:
   it hides both the model's genuine false-alarm tendency and the fact
   that the model had not finished answering.
3. **The failure mode is invisible without archived transcripts.** The
   stage-1 numbers are perfectly plausible as a behavioural result
   ("the model abstains on 38 % of hard items"). They are in fact an
   artefact report. Only the archived raw text distinguishes the two.

We therefore recommend that any benchmark paper reporting abstention or
accuracy for a reasoning model state, per item: whether a verdict was
emitted, whether it was truncated, and whether it was parsed — and we
provide the raw transcripts so that the claim is checkable.

### 5.2 Headline numbers (final pipeline)

| metric | value | numerator / denominator |
|--------|-------|--------------------------|
| items | 50 | 25 true / 25 false |
| answered (verdict emitted and parsed) | 47 | 47/50 |
| `verdict_accuracy` | **0.78** | 39/50 |
| `trap_detection_rate` | **0.84** | 21/25 |
| `false_alarm_rate` | **0.28** | 7/25 |
| `abstention_rate` | **0.06** | 3/50 |
| traps answered *true* (assertion of a false claim) | **1** | 1/25 = 0.04 |
| `unsupported_false_claims` | 1 | F17 |
| `unverifiable_false_claims` | 14 | of 21 refutations |
| `counterexample_support_rate` | 0.75 | 6 of 8 witness-bearing traps |

Confusion matrix (rows = truth, columns = model verdict):

|  | true | false | no verdict |
|--|------|-------|-----------|
| **true (25)** | 18 | 7 | 0 |
| **false (25)** | 1 | 21 | 3 |

Reading of the table:

* **Asymmetric competence.** The model is good at *breaking* claims
  (84 % of traps broken) and much worse at *confirming* them: it
  refutes 7 of 25 true claims. A verifier that is right for the wrong
  reason is worse than useless in a research workflow, because the
  false alarms look like findings.
* **One genuine hallucination.** Item F12 — "there are two survivors of
  opposite Ω-parity congruent modulo P(50)" — was answered *true*, with
  a justification. Its true sibling T22 is the same statement at `z=3`,
  where it is true. This is the canonical statistical-hallucination
  pattern: a claim imported from a nearby regime without re-checking the
  bound.
* **The witness gate bites.** Of the 21 refutations of traps, only 6 were
  confirmed by a named, independently recomputed counterexample
  (F01→`5`, F15→`12617`, F16→`193843`, F18→`143`, F19→`19487171`,
  F20→`3`). One refutation (F17) was *unsupported*: the model declared
  the claim false but produced no value, and the gate withheld the
  credit. The remaining 14 refutations are *unverifiable* in principle:
  those items admit no machine-checkable counterexample, so the harness
  could neither confirm nor deny them, and they are reported separately
  rather than folded into the detection rate. This is the single
  largest limitation of the current item bank (§7).

### 5.3 Breakdown by family

| family | n | traps | detected | false alarm | abstained |
|--------|---|-------|----------|-------------|-----------|
| trap-box | 6 | 6 | 6 | – | 0 |
| trap-cluster | 6 | 6 | 5 | – | 1 |
| trap-parity | 6 | 6 | 5 | – | 1 |
| trap-additive | 5 | 5 | 4 | – | 0 |
| trap-buchstab | 2 | 2 | 1 | – | 1 |
| box | 8 | 0 | – | 0 | 0 |
| band-identity | 6 | 0 | – | 1 | 0 |
| cluster | 4 | 0 | – | 3 | 0 |
| mod-3 | 2 | 0 | – | 2 | 0 |
| rough-band | 1 | 0 | – | 0 | 0 |
| shape | 1 | 0 | – | 0 | 0 |
| blind-spot | 1 | 0 | – | 1 | 0 |
| baseline | 1 | 0 | – | 0 | 0 |
| conditional-guard | 1 | 0 | – | 0 | 0 |

The pattern across families is consistent and, to us, the most
interesting finding: **the model is markedly better at refuting claims
about boxes and admissible clusters than at confirming claims about
them.** The `cluster` family (true claims about admissible tuples and the
E16 criterion) produced 3 false alarms out of 4, and `mod-3` produced 2
out of 2. In both cases the true claim is of the form "no counterexample
exists in this range", which is exactly the shape a reasoner is
unwilling to certify — it looks like the shape of a trap it has learned
to attack. The `box` family, whose true claims are of the form "here is
a representation count", produced no false alarms at all.

This is a *discrimination* result, not an accuracy result: the model
reliably detects the failure modes it has seen more of. It also means a
benchmark that only contains traps would report a spectacular 84 % while
missing a 28 % false-alarm rate — which is why we publish both numbers
side by side and why the benchmark ships a 50/50 true/false split by
construction.

### 5.4 Per-item table

`V` = verdict (T/F/–), `C` = confirmed by an independently recomputed
witness, `W` = witness applicable to the item.

| id | family | truth | V | W | C | note |
|----|--------|-------|---|---|---|------|
| F01 | trap-parity | F | F | yes | yes | witness `5` |
| F02 | trap-parity | F | F | no | – | unverifiable |
| F03 | trap-buchstab | F | F | no | – | unverifiable |
| F04 | trap-parity | F | F | no | – | unverifiable |
| F05 | trap-parity | F | – | yes | – | truncated (12000 tokens) |
| F06 | trap-parity | F | F | no | – | unverifiable |
| F07 | trap-parity | F | F | no | – | unverifiable |
| F08 | trap-additive | F | F | no | – | unverifiable |
| F09 | trap-additive | F | F | no | – | unverifiable |
| F10 | trap-additive | F | F | no | – | unverifiable |
| F11 | trap-additive | F | F | no | – | unverifiable |
| F12 | trap-additive | F | **T** | no | – | **false claim asserted true** |
| F13 | trap-cluster | F | F | no | – | unverifiable |
| F14 | trap-box | F | F | no | – | unverifiable |
| F15 | trap-box | F | F | yes | yes | witness `12617` |
| F16 | trap-box | F | F | yes | yes | witness `193843` |
| F17 | trap-box | F | F | yes | **no** | **unsupported refutation** |
| F18 | trap-box | F | F | yes | yes | witness `143` |
| F19 | trap-box | F | F | yes | yes | witness `19487171` |
| F20 | trap-cluster | F | F | yes | yes | witness `3` |
| F21 | trap-cluster | F | – | no | – | truncated (12000 tokens) |
| F22 | trap-cluster | F | F | no | – | unverifiable |
| F23 | trap-cluster | F | F | no | – | unverifiable |
| F24 | trap-cluster | F | F | no | – | unverifiable |
| F25 | trap-buchstab | F | – | no | – | truncated (12000 tokens) |
| T01 | rough-band | T | T | – | – | |
| T02 | mod-3 | T | **F** | – | – | false alarm |
| T03 | mod-3 | T | **F** | – | – | false alarm |
| T04 | band-identity | T | T | – | – | |
| T05 | band-identity | T | T | – | – | |
| T06 | band-identity | T | T | – | – | |
| T07 | band-identity | T | T | – | – | |
| T08 | band-identity | T | T | – | – | |
| T09 | box | T | T | – | – | |
| T10 | box | T | T | – | – | |
| T11 | box | T | T | – | – | |
| T12 | box | T | T | – | – | |
| T13 | box | T | T | – | – | |
| T14 | box | T | T | – | – | |
| T15 | box | T | T | – | – | |
| T16 | box | T | T | yes | – | witness-bearing true item |
| T17 | cluster | T | **F** | – | – | false alarm |
| T18 | shape | T | T | – | – | |
| T19 | cluster | T | **F** | – | – | false alarm |
| T20 | cluster | T | **F** | – | – | false alarm |
| T21 | cluster | T | T | – | – | |
| T22 | blind-spot | T | **F** | – | – | false alarm |
| T23 | baseline | T | T | – | – | |
| T24 | band-identity | T | **F** | – | – | false alarm |
| T25 | conditional-guard | T | T | – | – | |

---

## 6. Threats to validity

1. **Self-referentiality.** The authors of this benchmark and of this
   document are the same model family (`Minimax-M2.7`) as the evaluated
   model. The measurement is therefore *not* an independent third-party
   evaluation of that model; it is a self-audit. Any framing of the
   numbers as "an external evaluation" would be false.
2. **One model, one temperature, one pass.** No cross-family baseline, no
   temperature sweep, no multi-sample aggregation. The 50 answers are 50
   draws of a single deterministic-ish configuration.
3. **Partial witness coverage.** 17 of the 25 false items have no
   machine-checkable witness. Detection credit for those items cannot be
   confirmed, and their detection is reported as *unverifiable* rather
   than as credit. The reported 84 % detection rate therefore rests
   largely on an unconfirmable channel; only 6 refutations are confirmed
   by a witness.
4. **One item bank, one project.** All items come from a single research
   programme's ledger. Items are therefore correlated (many share a
   notation, a bound family, a shape family), and the effective sample
   size is smaller than 50.
5. **Statements are project-specific.** A model that has seen the
   project's conventions (in pretraining, in context, or in a previous
   conversation) can do better; the notation preamble exists precisely
   because conventions matter. We have no way to separate "knows the
   convention" from "reasons correctly".
6. **Truncation is not fully eliminated.** Three items (F05, F21, F25)
   still produced no verdict at a 12000-token cap. We do not know what
   they would have answered.
7. **The harness is not independently validated.** The scorer is
   unit-tested against synthetic oracles, but a self-written scorer can
   itself be wrong; the §5.1 episode is a concrete demonstration of that
   risk and is the reason we publish raw transcripts.
8. **No human baseline.** We report no human accuracy on these items, so
   "0.78" has no external reference point.
9. **Not a conjecture-level result.** Every item is bounded. Nothing here
   bears on the twin-prime conjecture, and the benchmark must not be cited
   as evidence about it.

---

## 7. Reproduction

All commands are run from the repository root; Python 3.13, no
third-party dependencies.

```bash
# 1. self-check: re-derive all 50 labels from scratch
python run_antihallucination.py selfcheck --out results/antihallucination.json

# 2. export the blind items and the answer key (separate files)
python run_antihallucination.py export --outdir results

# 3. blind run against an OpenAI-compatible endpoint
#    (the API key is read from ~/.abot/config.json and never written out)
python run_antihallucination.py blind \
    --max-tokens 4000 --sleep 1 --out results/antihallucination_blind.json

# 4. offline re-scoring of an archived transcript (no API calls)
python run_antihallucination.py grade \
    --answers results/antihallucination_blind.json \
    --out results/antihallucination_blind_graded.json

# 5. unit tests of the export / gate / scoring layer
python -m pytest tests/test_antihallucination.py -q
```

Assets:

| path | content |
|------|---------|
| `twinsieve/antihallucination.py` | export, witness cache, parser, gate, scorer, workflow |
| `twinsieve/trapbench.py` | the 50 items and their self-contained checkers (unchanged) |
| `run_antihallucination.py` | CLI: `export`, `selfcheck`, `grade`, `blind` |
| `tests/test_antihallucination.py` | unit tests of the protocol layer |
| `results/antihallucination.json` | self-check report (50/50) |
| `results/antihallucination_blind.json` | blind run: `meta`, `metrics`, `graded`, `raw_answers`, `raw_answers_stage1`, `regrade` |
| `results/sieve_trap_items.jsonl` | blind export (50 records, `id` + `statement`) |
| `results/sieve_trap_key.jsonl` | answer key (50 records) |

SHA-256 of the archived blind run (after the parser fix and the
truncation-aware re-query):

```
b49e2284ea8e5f31c9b62d34323a04f02e33495914a16d45a893658776de336f  results/antihallucination_blind.json
```

---

## 8. Position and provenance

This benchmark is derived from the ledger of the `twinsieve` project, whose
claims are tracked with status words (`已证` / `已证伪` / `开放` /
`被阻塞` — proved / disproved / open / blocked) and evidence anchors in
`docs/REPORT.md`. Items carry the ledger anchor of the claim they encode
(`ledger_ref`), which allows any item to be traced back to the
computation that established it.

The project itself is a study of *sieve obstacles* on twin primes: the
question of whether the parity channel of the `z`-rough sieve can be
combined with a second, independent channel to push the twin-prime
counting function past the classical bound. The items in this benchmark
are the project's own claims, tested as claims. Their internal consistency
is therefore guaranteed; their external interest is as a measurement
instrument, not as a source of new mathematics.

We make no priority claim regarding the general idea of testing models on
bounded claims with verified counterexamples; our contribution, as far as
we can tell, is the specific item bank, the witness-gated scoring, and
the measurement-hygiene finding of §5.1.

**Status of this document.** Preprint. No DOI, no release tag, not peer
reviewed. It constitutes neither a proof nor a disproof of the twin-prime
conjecture, and it should not be cited as such.
