# Auditable AI4Math: Adversarial Verification, Mutation-Guarded Ledgers, and Measurement Hygiene in Analytic Number Theory

**Mao Chen** (Twinsieve Working Group; repository: <https://github.com/MaoChen1980/twinsieve>; project site: <https://maochen1980.github.io/twinsieve/>)

**Keywords:** AI for Mathematics (AI4Math); adversarial auditing; falsification-first workflow; mutation testing; measurement hygiene; analytic number theory; sieve barriers; Gowers uniformity

**2010 Mathematics Subject Classification:** 68T20 (problem solving in artificial intelligence); 68V15 (theorem proving); 11Y99 (computational number theory); 11N37 (asymptotic results on arithmetic functions)

**Status:** Unreviewed methodological preprint accompanying the open-source Twinsieve repository (777 automated tests; 248-entry atomic proposition ledger; companion audit logs ROUND45–ROUND64).

---

## Abstract

Large language models and automated reasoning agents in mathematics frequently fail not from a lack of formal fluency, but from subtle quantifier slips, inverted inequalities, uncalibrated statistical nulls, and pipeline-induced measurement artifacts. We present an engineering audit methodology for AI-assisted mathematical research (AI4Math), developed and stress-tested across 64 iterative research rounds in computational and analytic number theory (twinsieve). Rather than pursuing unverified end-to-end proofs of open conjectures, our architecture decomposes an intractable problem—sieve barriers and short-interval correlations surrounding the Twin Prime Conjecture—into 248 atomic propositions governed by a strict four-state taxonomy (Proved, Refuted, Open, Blocked).
The methodology rests on four operational pillars: (1) Independent-Oracle & Mutation-Guarded Verification, enforcing that every computational claim is tested against mathematically independent oracles and subjected to deliberate fault injection (741 mathematical tests plus 36 document-consistency guards); (2) Fresh-Context Adversarial Refereeing, decoupling conjecture synthesis (Prover) from isolated, zero-trust verification agents (Referees #1–#24) whose verbatim verdicts and infrastructure failures are permanently logged; (3) Explicit Negative-Result & Terminal-Wall Accounting, preserving refuted drafts (C-01 through C-46) and formally proving route obstructions rather than silently pruning dead ends; and (4) Benchmark Measurement Hygiene, demonstrated on the 50-item Sieve-Trap Benchmark, where separating JSON parsing failures and token truncation from model abstentions revealed that 16 of 19 apparent abstentions (84%) in a naive evaluation harness were pipeline artifacts.

1. Introduction: The Verification Bottleneck in AI4Math

Modern AI systems can rapidly generate plausible-looking derivations in analytic number theory, combinatorics, and harmonic analysis. However, in domains where constants, logarithmic exponents, and quantifier orderings determine truth or vacuity, a single silent error invalidates an entire chain of reasoning. Common failure modes include:
1. Quantifier Transposition: Conflating "almost all shifts \(h\) on average" with "a fixed prescribed shift \(g\)," or confusing \(\forall \alpha\, \exists E_\alpha\) (fixed-phase exceptional sets) with \(\exists E\, \forall \alpha\) (uniform maximal bounds).
2. Direction Inversion in Functional Inequalities: Applying Hölder or dual-norm inequalities in the wrong direction when bounding unbounded arithmetic weights.
3. Uncalibrated Null Hypotheses: Applying continuous statistical distributions (such as \(\mathrm{Exp}(1)\) or \(\chi ^{2}\)) to discrete arithmetic lattices, producing false-positive rejections.
4. Harness-Induced Benchmark Artifacts: Attributing token-limit truncations and brittle structured-output parsing failures to model "abstention" or reasoning behavior.
To counter these failure modes without relying solely on heavy formal proof assistants (such as Lean 4) for exploratory analytic estimates, we constructed an evidence-driven engineering audit workflow. Every theoretical deduction and numerical experiment is treated as a falsifiable software artifact bound by automated regression guards and adversarial peer review.

1.1 Honesty Boundary

We state upfront what this framework does and does not claim: none of our mathematical or computational artifacts proves or refutes the Twin Prime Conjecture. The conjecture remains open. The contribution of this work is a reproducible, self-correcting research engine that quantifies exact obstruction boundaries, isolates irreducible logical bottlenecks, and prevents hallucinated closures from entering the permanent record.

2. The Four-State Atomic Ledger and Verification Discipline

When a mathematical goal cannot be closed in a single leap, unstructured exploration leads to drift and narrative overclaiming. We replace narrative progress reports with a coupled Proposition Ledger (docs/REPORT.md §9, comprising 248 atomic entries across 27 thematic groups).

2.1 Strict Four-State Taxonomy

Every proposition \(P_{i}\) in the ledger must carry a single sentence of falsifiable mathematical content, an explicit domain of validity (interval, modulus, parameter regime), a machine-verifiable evidence anchor, and exactly one of four status labels:

Status	Operational Definition	Mandatory Evidence Requirement
Proved
	Established unconditionally within its stated scope via deductive proof or exhaustive exact computation.	Line-by-line derivation audited by an independent referee, or automated tests verified against an independent oracle.
Refuted
	Shown to be false as stated.	An explicit minimal counterexample (with exact coordinates) or a calibrated statistical rejection with verified power.
Open
	Neither proved nor refuted; remains an active target with no known structural obstruction.	Explicit specification of the missing lemma, analytic input, or computational budget required for resolution.
Blocked
	Depends on an external conjecture, an unproved prerequisite in the ledger, or a proved framework barrier.	Pointer to the exact blocking proposition or theorem (e.g., parity barrier equivalence or Turán–Kubilius collapse).

Ambiguous labels ("plausible," "numerically supported," "partially proved") are prohibited. When a compound statement holds in one regime and fails in another, it is split into separate atomic rows (for example, splitting short-interval divisor correlations into the large-window regime \(H \ge X^{1/3+\varepsilon}\), which is Proved as P216, and the small-window regime \(X^\varepsilon \le H < X^{1/3+\varepsilon}\), which is Blocked under P196.1/P217).

2.2 Independent Oracles and Mutation-Guarded Testing

A test suite that derives its expected values from the code under test provides zero protection against implementation bugs. Our verification discipline enforces two rules across all 777 automated tests (741 mathematical tests and 36 document-consistency guards):
1. Oracle Independence: Expected values must originate outside the module being tested—specifically from published OEIS sequences (A007508, A007530, A005597, A065421, A008407), primary literature tables (e.g., Booker–Browning's 20-decimal DHR sifting limit \(\beta_2 = 4.26645028414864191641\)), brute-force trial division, or symbolic closed-form identities.
2. Mutation Testing & Honest Logging of Equivalent Mutants: Passing tests (GREEN) only demonstrate consistency, not discriminative power. For every major pipeline, we run isolated mutation scripts that inject deliberate faults (off-by-one bounds, dropped prime factors, flipped inequality signs, hardcoded booleans) and require the test suite to turn RED. When a mutant produces identical outputs across all reachable inputs—such as hardcoding parity_determined = False when testing moduli \(d \mid P(z)\) where sieve data is identically zero—we do not fake a test failure. Instead, we log it transparently as an observationally equivalent mutant and extract the core predicate into a standalone helper (parity_flag) tested with positive and negative controls.

2.3 Document-to-Disk Consistency Guards

In multi-round AI workflows, prose summaries frequently desynchronize from actual code and data files. The 36 tests in tests/test_report_consistency.py enforce programmatic invariants between the Markdown documentation and the filesystem:
• Declared proposition counts and status distributions must match the exact row count in the ledger tables.
• Every library module (twinsieve/*.py), CLI runner (run_*.py), result artifact (results/*.json), and paper draft (docs/papers/*.md) must be registered in the inventory and exist on disk.
• Every external literature entry in §4.2 must contain a verifiable primary source identifier (arXiv, doi, http, or OEIS) and explicitly distinguish peer-reviewed publications from preprints or unverified claims.

3. Fresh-Context Adversarial Referee Architecture

Self-correction within a single LLM context window suffers from confirmation bias: the model rationalizes its own notation shortcuts and overlooks subtle gaps in its own derivations. To eliminate shared-context blind spots, we split execution into two distinct roles:
• Prover (Main Session): Formulates candidate bridges, executes symbolic or numerical derivations, and drafts structured proof packets.
• Adversarial Referees (Fresh-Context Subagents, #1–#24): Spawned with clean context windows, restricted tool permissions (often offline/local-archive-only to prevent web-search hallucination), and explicit instructions to falsify the Prover's claims.

3.1 Audit Protocol and Verbatim Preservation

Each referee receives a self-contained task specification and local primary-source text dumps (with exact line numbers). The referee must audit every step, construct explicit counterexamples where possible, and return a structured verdict. Crucially:
• Verbatim Archiving: Referee verdicts are embedded verbatim into the round reports (ROUND45–ROUND64) without editorial smoothing.
• Infrastructure Failure Disclosure: When subagents stall, hit out-of-memory limits on multi-megabyte HTML files, or return empty outputs (e.g., Referees #13, #16, #20, #23), the failure mode is logged explicitly in the round report, and the task is either narrowed to a single lemma or escalated to a disclosed Prover self-proof backed by a secondary lightweight referee.

4. Empirical Case Studies in Self-Correction (C-01 to C-46)

The effectiveness of an audit methodology is measured by the severity of the errors it catches before publication. Across 64 rounds, our ledger recorded 46 formal conclusion revisions (C-01–C-46), preserving the invalidated claim alongside its refutation. Four representative cases illustrate the system in action:

Case 1: Correcting Statistical Null Calibration (C-07, B10, B11.5)

Early statistical tests of normalized twin prime gaps \(z_n = (p_{n+1}-p_n)/\mu(x)\) against a continuous exponential null \(\mathrm{Exp}(1)\) yielded a Kolmogorov–Smirnov \(p\)-value of \(3.94 \times 10^{-138}\), superficially indicating massive structural deviation. Furthermore, applying the normal-theory \(\chi ^{2}\) variance law to exponential samples underestimated sample variance volatility by a factor of \(4.2\times\), causing a 50% false-positive rate (10/20 seeds) on pure synthetic exponential data.
• Audit Fix: Because every twin prime pair above \((3,5)\) satisfies \(p \equiv 5 \pmod 6\), consecutive twin prime gaps live strictly on the lattice \(6\mathbb{Z}\). A \(2\times 2\) calibration matrix demonstrated that a continuous \(\mathrm{Exp}(1)\) null falsely rejects synthetic 6-lattice geometric data 90.5% of the time (181/200 seeds). Replacing the continuous null with a lattice geometric null calibrated the test (9.5% rejection at \(\alpha=0.05\)) and isolated the true second-order underdispersion (\(\mathrm{std}(z) = 0.9086\) vs. lattice null \(0.9813\), a \(13.9\sigma\) separation).

Case 2: Catching an Inverted Gowers Dual-Norm Inequality (C-44 \(\rightarrow \) P215/P216)

To establish fixed-shift divisor correlations \(\sum_{x < n \le x+H} d_2(n)d_2(n+g)\) in short intervals \(H \ge X^{1/3+\varepsilon}\), an initial Prover draft (ROUND58) bounded the cross-term against the unbounded weight \(w(n) = d_2(n+g)\) by asserting \(\Vert{}w\Vert{}_{U^{2,*}(I)} \le \Vert{}w\Vert{}_{L^{4/3}(I)}\).
• Audit Fix: Referee #14 refuted the inequality immediately: by AM–GM, \(\Vert{}g\Vert{}_{U^2} \le \Vert{}g\Vert{}_{L^4}\), so duality runs in the opposite direction (\(\Vert{}w\Vert{}_{U^{2,*}} \ge \Vert{}w\Vert{}_{L^{4/3}}\)). On \(I = \{1,2,3,4\}\) with \(w = \mathbf{1}_{\{1,2\}}\), direct cube counting gives \(U^{2,*}(w) \ge 0.903 > 0.595 = \Vert{}w\Vert{}_{L^{4/3}}\), with failure ratio \(\sim k^{1/2} \to \infty\) on sparse indicators. The claim was retracted (C-44). In ROUND59, Referee #16-R established the valid upper bound \(\Vert{}w\Vert{}_{U^{2,*}(I)} \ll \Vert{}w\Vert{}_{L^4(I)}\) in four lines via Plancherel on \(\mathbb{Z}\), Hölder, the identity \(\Vert{}f\Vert{}_{U^2(\mathbb{Z})}^4 = \int_{\mathbb{T}} \vert{}\hat{f}\vert{}^4\), and Hausdorff–Young (\(p=4 \to 4/3\)). Combined with Shiu's theorem (\(\Vert{}d_2\Vert{}_{L^4(I)} \ll (\log X)^{15/4}\)), this validly proved the partial-range fixed-shift theorem (P216).

Case 3: Parameter Renormalization in Model-Model Lattice Sums (P212)

When evaluating the two-point correlation of the Matomäki–Radziwiłł–Shao–Tao–Teräväinen (MRSTT) divisor approximant \(d_{2}^{\sharp }\) with truncation scale \(R = X^\eta\) and \(M_0 = R^2\), using their default fixed parameter \(\eta = 1/20\) produced a lattice boundary error of \(O(M_0^2) = O(X^{1/5})\), which completely swamped the main term \(H(\log X)^2\) for short windows \(H = X^\varepsilon\) (\(\varepsilon < 1/300\)).
• Audit Fix: Auditing the primary source (arXiv:2204.03754, line 149) verified that the correlation estimates hold for any fixed \(0 < \eta \le 1/(10k)\). Re-parameterizing to \(\eta = \varepsilon/20\) compressed the boundary error to \(O(X^{\varepsilon/5}) = o(H)\) while preserving the exact Euler-product main term \((\sigma_{-1}(g)/\zeta(2))(\log X)^2 H(1+o(1))\) via a third-finite-difference identity.

Case 4: Triage of Claimed Unconditional Twin Prime Proofs (C-45, P214)

When external literature searches surfaced arXiv:2612.25640v1 (titled as an unconditional proof of the Twin Prime Conjecture via Chen/BFI/BV sieves), our protocol prohibited either ignoring it or expending multi-referee cycles on a full line-by-line audit before checking its logical status.
• Audit Fix: A single bounded Stage-0 fetch and regex extraction inspected Theorem A and the introduction verbatim. Theorem A established only a Chen-type lower bound (\(C_{\text{Chen}} = 0.15387\)) conditional on an open parity-encapsulating hypothesis (Hypothesis 7.11), and the introduction explicitly disclaimed an unconditional proof over \(\mathbb{Z}\). The claim was closed as "title overselling / conditional reduction" (P214), preserving referee budget for active research.

5. Terminal-Wall Reduction and Negative-Result Accounting

In standard mathematical writing, failed proof strategies are discarded without trace. In AI4Math, discarding failed strategies causes agents to repeatedly rediscover and re-attempt dead ends across sessions. Our methodology requires terminal-wall reduction: proving why a family of approaches fails and reducing disparate obstacles to a single named bottleneck.
In ROUND60–ROUND64, we attempted to extend the fixed-shift divisor theorem (P216) from \(H \ge X^{1/3+\varepsilon}\) down to \(X^\varepsilon \le H < X^{1/3+\varepsilon}\) by making MRSTT's fixed-phase \(\theta=0\) estimate (Theorem 1.8, bound \(HX^{-\varepsilon /1000}\) outside an exceptional set of measure \(O_\varepsilon(X^{1-\varepsilon/1000})\)) uniform across all \(\alpha \in \mathbb{R}\) (L_uni, P217). Across five rounds, four distinct routes were audited and closed:
1. Naive Net + Union Bound (ROUND60): Discretizing \(\alpha \) on a \(2H\)-point net multiplies the per-\(\alpha \) exceptional measure by \(2H \approx X^h\), yielding \(X^{1+h-\varepsilon/1000} \gg X\) for all \(h \ge \varepsilon\).
2. Smoothness / Piecewise Abel Drift (ROUND61–ROUND62): Let \(Q = X^{\gamma\varepsilon}\) with normalized exponent \(\gamma = (\log_X Q)/\varepsilon\). Suppressing deterministic Abel drift near rationals \(a/q\) requires \(\gamma \ge 1.0\), whereas taking a union bound over \(Q^2 = X^{2\gamma\varepsilon}\) rational pairs in the \(L^{2}\)-over-\(x\) budget requires \(\gamma \le 0.4985\). This creates an irreconcilable \(\varepsilon/2\) exponent gap (\(\gamma \ge 1.0\) vs. \(\gamma \le 0.499\)).
3. Zero-Exceptional-Set / Joint-Max \(L^{2}\) (ROUND63, Route a): Deterministic Cauchy bounds hit an \(X^{0.25}\) wall; pulling \(\max _{q\le Q,a}\) inside the \(x\)-integral requires sub-Gaussian tails or high \(L^{p}\) moments (\(p > (h + c_{\text{exc}})/(h/2 - c_L)\)) for short-interval divisor exponential sums.
4. Literature & Decomposition Fallback (ROUND64, Routes C, A, and B): Bounded arXiv API queries confirmed zero precedent for uniform-\(\Delta \), linearly phased four-point divisor correlations (Route C/A blocked). Turning to Route B ([L_dec]), Referee #24 verified from 2411.05770 (lines 831, 3521, 4320) that Turán–Kubilius is the unique \(\theta=0\) decomposition entry in that framework, and its Type-II lower cutoff \(\kappa = \exp(-\eta^{-2})\) collapses doubly exponentially due to a single Cauchy–Schwarz fluctuation bound (4.14).
By formally marking P217 and P196.1 as Blocked (C-46) with these three named obstructions, the ledger prevents any future agent from retrying net-union, Abel-drift, or Turán–Kubilius quantification routes unless a genuinely new decomposition bypassing Lemma 4.5 is supplied.

6. Measurement Hygiene in AI Math Benchmarks (Y3 / Y3b)

To test whether reasoning models can resist mathematical traps generated during our research, we packaged 50 self-contained propositions (25 true, 25 false across 14 families) into the Sieve-Trap Benchmark (twinsieve/trapbench.py, twinsieve/antihallucination.py). Evaluating a model (Minimax-M2.7, temperature \(0\), 50 items) exposed critical methodological pitfalls in how AI4Math benchmarks are scored:

6.1 Blind Export and Witness Gating

• Structural Blindness: Problem prompts (sieve_trap_items.jsonl) export strictly {"id", "statement"}, isolating ground-truth labels, family tags, and checker specifications in a separate key file (sieve_trap_key.jsonl).
• Separating unsupported from unverifiable: Among the 25 false propositions, 8 possess explicit, machine-verifiable counterexamples checked by standalone arithmetic routines (Z4, 32% witness coverage), while 17 are universal negative statements without finite counterexample witnesses. Grading separates false claims that omit an existing witness (unsupported_false_claims = 1) from those where no finite witness exists (unverifiable_false_claims = 14), avoiding false penalties.

6.2 Truncation-Aware Two-Stage Evaluation

Evaluating the exact same 50 model responses under three progressively cleaner harness protocols transformed the apparent behavioral metrics (Z5):

Evaluation Protocol	Valid Verdicts	Accuracy	Trap Detection	False Positive Rate	Apparent Abstention
Naive Harness (first { JSON parse, 4,000 token cap)
	31 / 50	0.56	0.56	0.12	0.38 (19/50)
+ Robust JSON Extraction (scan all { blocks)
	38 / 50	0.66	0.72	0.20	0.24 (12/50)
+ Truncation-Aware Regrade (12,000 token retry on missing verdict)
	47 / 50	0.78	0.84	0.28	0.06 (3/50)

In the naive harness, 16 of the 19 apparent "abstentions" (84%) were pipeline artifacts: 7 responses contained valid JSON verdicts preceded by LaTeX braces in the reasoning trace that broke naive first-{ parsing, and 9 responses were cut off mid-derivation by the 4,000-token ceiling. Moreover, fixing the harness raised both accuracy (\(0.56 \to 0.78\)) and the false-positive rate on true statements (\(0.12 \to 0.28\)), proving that naive truncation selectively hides false positives and distorts benchmark reporting. Any AI4Math benchmark reporting abstention or accuracy rates must archive raw transcripts and disaggregate token truncation from model refusal.

7. Meta-Structure Navigation and Operator Orthogonality

Beyond verification hygiene, our methodology operationalizes a meta-structure paradigm (docs/REPORT.md §2.12, §11.1): embedding isolated observations into a shared coordinate system so that deductive gaps become visible as missing coordinates.
1. Seven-Layer Unified Sieve State (M0): Maps obstruction primes (L1), truncated singular series (L2), admissible residue classes (L3), leftover ratios (L4), certified counts (L5), parity blindness (L6), and sifting horizons (L7) onto a single object across seven tuple families.
2. Operator Closure Auditing (X1–X5, O1–O8): Before investing analytic effort in new candidate observables, we test whether they escape the multiplicative closure of standard sieve data \(A_d = \#\{u \in U : d \mid u(u+g)\}\). Using this filter, we proved that Kloosterman phase differences (X1), modular residue partitions excluding zero classes (X3), integer arithmetic derivatives \(D(n) \equiv \Omega(n) \pmod 2\) on odd survivors (O2), and transfer matrix spectra (O6) all collapse back into existing closures. Conversely, Type-II bilinear representation multiplicity \(\nu_B(u)\) (X4, X6) escapes multiplicative closure and yields one-sided parity locks (X14.1–X14.4).

8. Conclusion and Reproducibility

AI-assisted mathematical research becomes reliable when treated as an adversarial, test-driven engineering discipline. By binding every mathematical claim to a four-state ledger, enforcing oracle independence and mutation testing, isolating Prover synthesis from fresh-context Referees, and auditing benchmark pipelines for truncation artifacts, researchers can extract durable, verifiable results—even on problems whose ultimate conjectures remain out of reach.
All code, test suites (777 tests), JSON data artifacts (40 files with SHA-256 checksums), and verbatim referee reports are publicly archived in the MaoChen1980/twinsieve repository (docs/REPORT.md and docs/REPRODUCE.md).

References

1. A. Booker and T. D. Browning, Square-free values of reducible polynomials, Discrete Analysis 2016:8, doi:10.19086/da.732 (ancillary data file dhr.html).
2. C. S. Franze, Sifting limits for the \(\Lambda^2\Lambda^-\) sieve, J. Number Theory 131 (2011), 1962–1982, arXiv:1012.3809.
3. G. H. Hardy and J. E. Littlewood, Some problems of 'Partitio Numerorum'; III: On the expression of a number as a sum of primes, Acta Math. 44 (1923), 1–70, doi:10.1007/bf02403921.
4. J. D. Lichtman, A modification of the linear sieve, and the count of twin primes, Algebra & Number Theory 19:1 (2025), 1–30, doi:10.2140/ant.2025.19.1, arXiv:2109.02851.
5. K. Matomäki, M. Radziwiłł, X. Shao, T. Tao, and J. Teräväinen, Higher uniformity of arithmetic functions in short intervals II. All intervals, arXiv:2411.05770 (to appear, Invent. Math.).
6. K. Matomäki, X. Shao, T. Tao, and J. Teräväinen, Higher uniformity of arithmetic functions in short intervals I. All intervals, Forum Math. Pi 11 (2023), Paper No. e29, arXiv:2204.03754.
7. J. Pliego, Y.-C. Sun, and M. Wang, Local divisor correlations in almost all short intervals, arXiv:2503.02962 (preprint, 2025).
8. P. Shiu, A Brun–Titchmarsh theorem for multiplicative functions, J. reine angew. Math. 313 (1980), 161–170.
9. J. Teräväinen, Quantitative Gowers uniformity of the primes in intervals of length \(X^{5/8+\varepsilon }\), arXiv:2610.03707 (preprint, 2026).
