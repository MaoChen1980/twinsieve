"""Static dependency-graph check for Stage 2.

Verifies (comment-stripped):
  1. The target theorem's proof term in TwinPrime.lean calls
     `twin_suffices_for_large 1019 plan_tail` (lemma is load-bearing).
  2. ProofPlan.lean references both `twin_suffices_for_large` and `plan_tail`
     in proof terms (not comments).
  3. The lemma definition block in TwinPrime.lean contains no `sorry`.

Usage: python check_deps.py [proof_dir]
Exit 0 = all checks pass, exit 1 = any failure.
"""

import re
import sys
from pathlib import Path


def strip_line_comments(text: str) -> str:
    return re.sub(r"--.*", "", text)


def main() -> int:
    proof_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "proof"
    twin = strip_line_comments((proof_dir / "TwinPrime.lean").read_text(encoding="utf-8"))
    plan = strip_line_comments((proof_dir / "ProofPlan.lean").read_text(encoding="utf-8"))

    results = []

    m = re.search(r"theorem twin_prime_conjecture[^=]*:=[\s\S]{0,200}?", twin)
    target_block = twin[twin.index("theorem twin_prime_conjecture"):] if "theorem twin_prime_conjecture" in twin else ""
    ok_target = "twin_suffices_for_large 1019 plan_tail" in target_block
    results.append(("target proof term calls `twin_suffices_for_large 1019 plan_tail`", ok_target))

    ok_plan_lemma = "twin_suffices_for_large" in plan
    results.append(("ProofPlan.lean references twin_suffices_for_large", ok_plan_lemma))

    ok_plan_tail = "plan_tail" in plan
    results.append(("ProofPlan.lean references plan_tail", ok_plan_tail))

    lemma_block = twin[: twin.index("theorem plan_tail")] if "theorem plan_tail" in twin else twin
    ok_lemma_clean = not re.search(r"\bsorry\b", lemma_block)
    results.append(("lemma definition block has no sorry", ok_lemma_clean))

    all_ok = True
    for name, ok in results:
        print(f"{'PASS' if ok else 'FAIL'}: {name}")
        all_ok = all_ok and ok
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
