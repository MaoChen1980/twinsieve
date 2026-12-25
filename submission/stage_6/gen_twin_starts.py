"""Generate proof/TwinPrime.lean for the staged twin-prime protocol (Stage 6).

Computes the twin-start witness table for the finite slice [SLICE_LO, SLICE_HI)
with sharp gap bound GAP, verifies coverage in Python, then writes the full
Lean file (witness-table primality via prime_of_bound_check, slice + sharpness
theorems via kernel decide, open tail starting at SLICE_HI, reduction lemma,
merged node, target).

Repeat rounds by raising SLICE_HI, re-running this script, and rebuilding:
the open sorry domain shrinks mechanically.

Usage: python gen_twin_starts.py [--check]
  --check  verify table + coverage only, do not write the Lean file
Exit 0 = ok, exit 1 = coverage gap or bounds inconsistent.
"""

import sys

SLICE_LO = 1019
SLICE_HI = 4000
GAP = 168          # sharp: max over N in slice of (next twin start - N)
K = 64             # primality bound: every needed p < K*K = 4096
TABLE_HI = K * K - 1

TWINPRIME_TEMPLATE = '''import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Finset.Basic

-- 归约引理（无 sorry）：尾段可推出全段。目标定理的证明项直接调用它。
theorem twin_suffices_for_large (K : Nat) :
    (∀ N, K ≤ N → ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2)) →
    ∀ N, ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2) := by
  intro h N
  cases h (max N K) (le_max_right N K) with
  | intro p hp =>
    cases hp with
    | intro hp1 hp2 =>
      exact ⟨p, by omega, hp2⟩

-- 廉价素性检查（无 sorry）：字面界 k 的平方根判据——
-- 由 Nat.sqrt_lt 桥接到 Nat.prime_def_le_sqrt，内核 decide 只跑 m < k 的小球。
theorem prime_of_bound_check (p k : Nat) (hp : 2 ≤ p) (hk : p < k * k)
    (h : ∀ m < k, 2 ≤ m → ¬m ∣ p) : Nat.Prime p := by
  refine Nat.prime_def_le_sqrt.mpr ⟨hp, ?_⟩
  intro m h2 hle
  have hsk : Nat.sqrt p < k := Nat.sqrt_lt.mpr hk
  exact h m (by omega) h2

-- 见证表：[{lo}, {table_hi}] 内全部孪生对起始素数（{count} 项），
-- 由 gen_twin_starts.py 生成并复核覆盖性质，此处为定值。
def twinStarts : Finset Nat :=
  {{{table_list}}}

-- 见证表素性核验（无 sorry）：每项经 prime_of_bound_check 逐对验证。
theorem twinStarts_correct : ∀ p ∈ twinStarts, Nat.Prime p ∧ Nat.Prime (p + 2) := by
  intro p hp
  simp [twinStarts] at hp
  rcases hp with{rcases_binders}
{branches}

-- 有限切片（无 sorry）：[{lo}, {hi}) 内每个 N 之后 {gap} 之内必有表中孪生对。
-- 纯算术表判定，无素性内嵌；抬高预算仅服务本定理的内核实例求值。
set_option maxRecDepth 10000000 in
set_option maxHeartbeats 60000000 in
theorem plan_tail_slice : ∀ N < {hi}, {lo} ≤ N →
    ∃ p ∈ twinStarts, N < p ∧ p < N + {gap1} := by
  decide

-- 尖性（无 sorry）：切片界 {gap} 不可再降——N* = {witness} 处 {gap} 之内无表中孪生对。
set_option maxRecDepth 10000000 in
set_option maxHeartbeats 60000000 in
theorem plan_tail_slice_sharp :
    ∃ N < {hi}, {lo} ≤ N ∧
      ¬∃ p ∈ twinStarts, N < p ∧ p < N + {gap} := by
  decide

-- 开放尾段：起点 {hi}（由切片上界给出）。sorry 唯一驻留处。
theorem plan_tail : ∀ N, {hi} ≤ N → ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2) := by
  sorry -- STAGE6-PLACEHOLDER

-- 尾段拼合：有限切片 + 见证表素性 + 开放尾段 = {lo} 起点的完整尾段。
theorem plan_tail_merged : ∀ N, {lo} ≤ N → ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2) := by
  intro N hN
  cases Nat.lt_or_ge N {hi} with
  | inl hlt =>
    cases plan_tail_slice N hlt hN with
    | intro p hp =>
      cases hp with
      | intro hmem hp =>
        cases hp with
        | intro hNp _ =>
          have hpri := twinStarts_correct p hmem
          exact ⟨p, hNp, hpri.1, hpri.2⟩
  | inr hge =>
    exact plan_tail N hge

theorem twin_prime_conjecture : ∀ N, ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2) :=
  twin_suffices_for_large {lo} plan_tail_merged
'''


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


def build_table() -> list[int]:
    return [p for p in range(SLICE_LO, TABLE_HI + 1)
            if is_prime(p) and is_prime(p + 2)]


def next_start(starts: list[int], n: int) -> int:
    for p in starts:
        if p > n:
            return p
    raise ValueError(f"no twin start above {n} in table")


def coverage_report(starts: list[int]) -> tuple[list[int], int, list[int]]:
    ds = [(n, next_start(starts, n) - n) for n in range(SLICE_LO, SLICE_HI)]
    gmax = max(d for _, d in ds)
    uncovered = [n for n, d in ds if d > GAP]
    witnesses = [n for n, d in ds if d == gmax]
    return uncovered, gmax, witnesses


def render_branch(p: int) -> str:
    return (
        "  · subst h\n"
        f"    exact ⟨prime_of_bound_check {p} {K} (by omega) (by omega) (by decide),\n"
        f"           prime_of_bound_check {p + 2} {K} (by omega) (by omega) (by decide)⟩"
    )


def main() -> int:
    starts = build_table()
    uncovered, gmax, witnesses = coverage_report(starts)
    print(f"table_range: [{SLICE_LO}, {TABLE_HI}]")
    print(f"table_count: {len(starts)}")
    print(f"slice: [{SLICE_LO}, {SLICE_HI}), gap: {GAP}, k: {K}")
    print(f"max_gap_in_slice: {gmax}, sharp_witness_N: {witnesses}")
    print(f"uncovered_N: {uncovered}")
    if uncovered:
        return 1
    if gmax != GAP:
        print(f"error: GAP={GAP} is not the sharp max gap {gmax}; set GAP={gmax}",
              file=sys.stderr)
        return 1
    if max(starts) + 2 >= K * K:
        print("error: table exceeds k*k primality bound", file=sys.stderr)
        return 1
    if "--check" in sys.argv:
        return 0

    table_list = ",\n   ".join(
        ", ".join(str(x) for x in starts[i:i + 10])
        for i in range(0, len(starts), 10)
    )
    binders = " |".join([" h"] * len(starts))
    branches = "\n".join(render_branch(p) for p in starts)
    out = TWINPRIME_TEMPLATE.format(
        lo=SLICE_LO, hi=SLICE_HI, gap=GAP, gap1=GAP + 1, k=K,
        table_hi=TABLE_HI, count=len(starts), witness=witnesses[0],
        table_list=table_list, rcases_binders=binders, branches=branches,
    )
    with open("proof/TwinPrime.lean", "w", encoding="utf-8", newline="\n") as f:
        f.write(out)
    print("wrote proof/TwinPrime.lean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
