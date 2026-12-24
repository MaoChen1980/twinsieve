"""Static dependency-graph check for Stage 5 (comment-stripped).

Verifies:
  1. Target proof term calls `twin_suffices_for_large 1019 plan_tail_merged`.
  2. plan_tail_merged's body references BOTH `plan_tail_slice` and bare
     `plan_tail` (word-boundary match, so plan_tail_merged/slice don't count).
  3. plan_tail's statement carries the raised bound `2000 ≤ N` (domain shrink).
  4. plan_tail's block still contains a sorry (open node stays open, marked).
  5. plan_tail_slice's block contains no sorry.
  6. ProofPlan references plan_tail_slice, twin_suffices_for_large,
     and no_refutation_cover_le_59.
  7. Covering.lean contains no sorry; valid_kill requires `m < n`.

Usage: python check_deps.py [proof_dir]
Exit 0 = all checks pass, exit 1 = any failure.
"""

import re
import sys
from pathlib import Path


def strip_line_comments(text: str) -> str:
    return re.sub(r"--.*", "", text)


def block(text: str, start: str, end: str | None = None) -> str:
    if start not in text:
        return ""
    i = text.index(start)
    j = text.index(end, i) if end and end in text[i:] else len(text)
    return text[i:j]


def main() -> int:
    proof_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "proof"
    twin = strip_line_comments((proof_dir / "TwinPrime.lean").read_text(encoding="utf-8"))
    plan = strip_line_comments((proof_dir / "ProofPlan.lean").read_text(encoding="utf-8"))
    covering_raw = (proof_dir / "Covering.lean").read_text(encoding="utf-8")
    covering = strip_line_comments(covering_raw)

    results = []

    target = block(twin, "theorem twin_prime_conjecture")
    results.append(("target calls twin_suffices_for_large 1019 plan_tail_merged",
                    "twin_suffices_for_large 1019 plan_tail_merged" in target))

    merged = block(twin, "theorem plan_tail_merged", "theorem twin_prime_conjecture")
    results.append(("plan_tail_merged body references plan_tail_slice",
                    re.search(r"\bplan_tail_slice\b", merged) is not None))
    results.append(("plan_tail_merged body references bare plan_tail",
                    re.search(r"\bplan_tail\b", merged) is not None))

    tail = block(twin, "theorem plan_tail ", "theorem plan_tail_merged")
    results.append(("plan_tail statement raised to 2000 <= N", "2000 ≤ N" in tail))
    results.append(("plan_tail block still contains sorry",
                    re.search(r"\bsorry\b", tail) is not None))

    slc = block(twin, "theorem plan_tail_slice", "theorem plan_tail ")
    results.append(("plan_tail_slice block has no sorry",
                    slc != "" and not re.search(r"\bsorry\b", slc)))

    results.append(("TwinPrime defines witness table twinStarts",
                    re.search(r"def twinStarts\b", twin) is not None))
    results.append(("plan_tail_slice block references twinStarts",
                    re.search(r"\btwinStarts\b", slc) is not None))
    results.append(("plan_tail_merged block references twinStarts_correct",
                    re.search(r"\btwinStarts_correct\b", merged) is not None))

    results.append(("ProofPlan references plan_tail_slice",
                    re.search(r"\bplan_tail_slice\b", plan) is not None))
    results.append(("ProofPlan references twin_suffices_for_large",
                    re.search(r"\btwin_suffices_for_large\b", plan) is not None))
    results.append(("ProofPlan references no_refutation_cover_le_59",
                    "no_refutation_cover_le_59" in plan))

    results.append(("Covering.lean contains no sorry",
                    not re.search(r"\bsorry\b", covering)))
    vk = block(covering_raw, "def valid_kill", "def covers")
    results.append(("valid_kill explicitly requires m < n", "m < n" in vk))

    all_ok = True
    for name, ok in results:
        print(f"{'PASS' if ok else 'FAIL'}: {name}")
        all_ok = all_ok and ok
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
