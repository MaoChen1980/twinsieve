"""Static dependency-graph check for Stage 4 (comment-stripped).

Verifies:
  1. Target proof term in TwinPrime.lean calls `twin_suffices_for_large 1019 plan_tail`.
  2. ProofPlan.lean references `twin_suffices_for_large`, `plan_tail`,
     and `no_refutation_cover_le_59` in proof terms.
  3. Lemma definition block in TwinPrime.lean contains no sorry.
  4. Covering.lean contains no sorry at all (fully proved fragment).
  5. The `valid_kill` definition explicitly contains `m < n` (review premise:
     no degenerate m = n self-kill).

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
    covering_raw = (proof_dir / "Covering.lean").read_text(encoding="utf-8")
    covering = strip_line_comments(covering_raw)

    results = []

    target_block = twin[twin.index("theorem twin_prime_conjecture"):] if "theorem twin_prime_conjecture" in twin else ""
    results.append(("target proof term calls `twin_suffices_for_large 1019 plan_tail`",
                    "twin_suffices_for_large 1019 plan_tail" in target_block))
    results.append(("ProofPlan references twin_suffices_for_large", "twin_suffices_for_large" in plan))
    results.append(("ProofPlan references plan_tail", "plan_tail" in plan))

    lemma_block = twin[: twin.index("theorem plan_tail")] if "theorem plan_tail" in twin else twin
    results.append(("lemma definition block has no sorry", not re.search(r"\bsorry\b", lemma_block)))

    results.append(("Covering.lean contains no sorry", not re.search(r"\bsorry\b", covering)))
    results.append(("ProofPlan references no_refutation_cover_le_59",
                    "no_refutation_cover_le_59" in plan))

    vk = covering_raw[covering_raw.index("def valid_kill"):]
    vk = vk[: vk.index("def covers")] if "def covers" in vk else vk
    results.append(("valid_kill explicitly requires m < n", "m < n" in vk))

    all_ok = True
    for name, ok in results:
        print(f"{'PASS' if ok else 'FAIL'}: {name}")
        all_ok = all_ok and ok
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
