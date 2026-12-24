"""Generate and verify the twinStarts witness table for Stage 5.

Stdlib only. For every N in [1019, 2000) checks that some twin start p
(p and p+2 both prime) satisfies N < p < N + 501, and prints the sorted
list of twin starts in [1019, 2501] for pasting into TwinPrime.lean.

Exit 0 = table complete and coverage holds; exit 1 = coverage gap found.
"""

import sys


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    f = 3
    while f * f <= n:
        if n % f == 0:
            return False
        f += 2
    return True


def main() -> int:
    starts = [p for p in range(1019, 2502) if is_prime(p) and is_prime(p + 2)]
    uncovered = [N for N in range(1019, 2000) if not any(N < p < N + 501 for p in starts)]
    print(f"twin_starts_count: {len(starts)}")
    print(f"twin_starts: {starts}")
    print(f"uncovered_N: {uncovered}")
    return 1 if uncovered else 0


if __name__ == "__main__":
    sys.exit(main())
