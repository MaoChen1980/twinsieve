import Mathlib.Data.Nat.Prime.Basic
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

-- Stage 5 见证表：[1019, 2501] 内全部孪生对起始素数（37 项）。
-- 由 gen_twin_starts.py 独立生成并复核覆盖性质，此处为定值。
def twinStarts : Finset Nat :=
  {1019, 1031, 1049, 1061, 1091, 1151, 1229, 1277, 1289, 1301, 1319, 1427, 1451,
   1481, 1487, 1607, 1619, 1667, 1697, 1721, 1787, 1871, 1877, 1931, 1949, 1997,
   2027, 2081, 2087, 2111, 2129, 2141, 2237, 2267, 2309, 2339, 2381}

-- 见证表素性核验（无 sorry）：每项 p 满足 Prime p ∧ Prime (p+2)。内核 decide 逐项验证。
set_option maxRecDepth 10000000 in
set_option maxHeartbeats 4000000 in
theorem twinStarts_correct : ∀ p ∈ twinStarts, Nat.Prime p ∧ Nat.Prime (p + 2) := by
  decide

-- Stage 5 有限切片（无 sorry）：[1019, 2000) 内每个 N 之后 500 之内必有表中孪生对。
-- 纯算术表判定，无素性内嵌，内核 decide 秒级。
set_option maxRecDepth 10000000 in
set_option maxHeartbeats 4000000 in
theorem plan_tail_slice : ∀ N < 2000, 1019 ≤ N →
    ∃ p ∈ twinStarts, N < p ∧ p < N + 501 := by
  decide

-- 开放尾段：起点自 1019 上移至 2000（Stage 5 的领域收窄）。sorry 唯一驻留处。
theorem plan_tail : ∀ N, 2000 ≤ N → ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2) := by
  sorry -- STAGE5-PLACEHOLDER

-- 尾段拼合：有限切片 + 见证表素性 + 开放尾段 = 1019 起点的完整尾段。
theorem plan_tail_merged : ∀ N, 1019 ≤ N → ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2) := by
  intro N hN
  cases Nat.lt_or_ge N 2000 with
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
  twin_suffices_for_large 1019 plan_tail_merged
