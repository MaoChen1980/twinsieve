import Mathlib.Data.Nat.Prime.Basic
import TwinPrime
import Covering

-- 计划节点 1（已证，无 sorry）：尾段 ⇒ 目标。证明项即目标定理所用的归约引理。
theorem plan_node_reduce :
    (∀ N, 1019 ≤ N → ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2)) →
    ∀ N, ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2) :=
  twin_suffices_for_large 1019

-- 计划节点 2（已陈述）：1019 起点的完整尾段；Stage 5 起由拼合定理承担
-- （有限切片 [1019,2000) 已证 + 开放尾段自 2000 起）。
theorem plan_node_open : ∀ N, 1019 ≤ N → ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2) :=
  plan_tail_merged

-- 计划节点 3（已陈述）：目标定理本体，供依赖图核对。
theorem plan_node_target : ∀ N, ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2) :=
  twin_prime_conjecture

-- 计划节点 4（已证，无 sorry）：真因子杀伤型、N0 ≤ 59 起步的证伪证书空间为空。
theorem plan_node_no_cover (S : Nat → Prop) (N0 : Nat) (hN : N0 ≤ 59) :
    ¬ covers S N0 :=
  no_refutation_cover_le_59 S N0 hN

-- 计划节点 5（已证，无 sorry）：尾段有限切片 [1019, 2000)，500 间隙内有见证表孪生对。
theorem plan_node_slice : ∀ N < 2000, 1019 ≤ N →
    ∃ p ∈ twinStarts, N < p ∧ p < N + 501 :=
  plan_tail_slice

-- 计划节点 6（已证，无 sorry）：见证表 37 项全部为真孪生对起始。
theorem plan_node_witness_table : ∀ p ∈ twinStarts,
    Nat.Prime p ∧ Nat.Prime (p + 2) :=
  twinStarts_correct
