"""Count sorry placeholders in the Stage 2 Lean sources.

Usage: python count_sorries.py [proof_dir]
Exit 0: every sorry line carries a STAGE<N>-PLACEHOLDER marker.
Exit 1: an unmarked sorry exists (or no Lean files found).
"""

import re
import sys
from pathlib import Path

MARKER_RE = re.compile(r"STAGE\d+-PLACEHOLDER")
SORRY_RE = re.compile(r"\bsorry\b")


def main() -> int:
    proof_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "proof"
    files = sorted(proof_dir.glob("*.lean"))
    if not files:
        print(f"no .lean files in {proof_dir}")
        return 1

    total_sorry = 0
    total_marker = 0
    unmarked = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        for lineno, line in enumerate(text.splitlines(), start=1):
            if MARKER_RE.search(line):
                total_marker += 1
            code = line.split("--", 1)[0]
            if SORRY_RE.search(code):
                total_sorry += 1
                if not MARKER_RE.search(line):
                    unmarked.append(f"{path.name}:{lineno}")

    print(f"files_scanned: {len(files)}")
    print(f"sorry_total: {total_sorry}")
    print(f"placeholder_total: {total_marker}")
    print(f"unmarked_sorry: {len(unmarked)}")
    for loc in unmarked:
        print(f"  UNMARKED {loc}")
    return 1 if unmarked else 0


if __name__ == "__main__":
    sys.exit(main())
