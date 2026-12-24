import Mathlib.Data.Nat.Prime.Basic
import TwinPrime
import Covering

-- 计划节点 1（已证，无 sorry）：尾段 ⇒ 目标。证明项即目标定理所用的归约引理。
theorem plan_node_reduce :
    (∀ N, 1019 ≤ N → ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2)) →
    ∀ N, ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2) :=
  twin_suffices_for_large 1019

-- 计划节点 2（未证）：尾段本体，指向 TwinPrime 中 sorry 唯一驻留的 plan_tail。
theorem plan_node_open : ∀ N, 1019 ≤ N → ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2) :=
  plan_tail

-- 计划节点 3（已陈述）：目标定理本体，供依赖图核对。
theorem plan_node_target : ∀ N, ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2) :=
  twin_prime_conjecture

-- 计划节点 4（已证，无 sorry）：真因子杀伤型、N0 ≤ 59 起步的证伪证书空间为空。
-- 该节点解释 Stage 3 搜索的 COVERING=0，但只限该证书形状与该起点范围。
theorem plan_node_no_cover (S : Nat → Prop) (N0 : Nat) (hN : N0 ≤ 59) :
    ¬ covers S N0 :=
  no_refutation_cover_le_59 S N0 hN
