import Mathlib.Data.Nat.Prime.Basic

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

-- Stage 5 有限切片（无 sorry）：[1019, 2000) 内每个 N 之后 500 之内必有孪生对。
-- 由内核 decide 逐点验证，零 axiom。量词形状取核心库 Decidable 实例可识别的形式；
-- maxRecDepth/maxHeartbeats 抬高仅服务本定理的内核实例求值。
set_option maxRecDepth 10000000 in
set_option maxHeartbeats 4000000 in
theorem plan_tail_slice : ∀ N < 2000, 1019 ≤ N →
    ∃ p < N + 501, N < p ∧ Nat.Prime p ∧ Nat.Prime (p + 2) := by
  decide

-- 开放尾段：起点自 1019 上移至 2000（Stage 5 的领域收窄）。sorry 唯一驻留处。
theorem plan_tail : ∀ N, 2000 ≤ N → ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2) := by
  sorry -- STAGE5-PLACEHOLDER

-- 尾段拼合：有限切片 + 开放尾段 = 1019 起点的完整尾段，目标经归约引理调用本定理。
theorem plan_tail_merged : ∀ N, 1019 ≤ N → ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2) := by
  intro N hN
  cases Nat.lt_or_ge N 2000 with
  | inl hlt =>
    cases plan_tail_slice N hlt hN with
    | intro p hp =>
      cases hp with
      | intro _ hp =>
        cases hp with
        | intro hNp hp =>
          cases hp with
          | intro hprime1 hprime2 =>
            exact ⟨p, hNp, hprime1, hprime2⟩
  | inr hge =>
    exact plan_tail N hge

theorem twin_prime_conjecture : ∀ N, ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2) :=
  twin_suffices_for_large 1019 plan_tail_merged
