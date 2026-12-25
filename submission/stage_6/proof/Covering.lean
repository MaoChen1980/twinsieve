import Mathlib.Data.Nat.Prime.Basic

-- Stage 4 impossibility 片段：真因子杀伤型覆盖证书的空性。
-- 前提按评审写死在定义里：m ≥ 3 且 m < n（显式排除 m = n 退化自杀）。
-- 声明范围仅限这一种证书形状；同余区间无解型证书是另一对象，不在本片段范围内。

/-- 模 m 合法杀伤 n：m 是 n 或 n+2 的真因子，被杀者必为合数。 -/
def valid_kill (m n : Nat) : Prop :=
  3 ≤ m ∧ m < n ∧ (m ∣ n ∨ m ∣ n + 2)

/-- 系统 S 覆盖起点 N0：每个 ≥ N0 的奇数都被 S 中某模合法杀伤。 -/
def covers (S : Nat → Prop) (N0 : Nat) : Prop :=
  ∀ n, N0 ≤ n → n % 2 = 1 → ∃ m, S m ∧ valid_kill m n

/-- 桥接定理（无 sorry）：任一真实孪生对 (p, p+2) 处不存在合法杀伤——
杀 n 需 p 的真因子，杀 n+2 需 (p+2) 的真因子，素性使两者皆无。 -/
theorem twin_blocks_cover (S : Nat → Prop) (N0 p : Nat)
    (hp : Nat.Prime p) (hp2 : Nat.Prime (p + 2)) (hN : N0 ≤ p) :
    ¬ covers S N0 := by
  intro hc
  have hodd : p % 2 = 1 := by
    cases Nat.Prime.eq_two_or_odd hp with
    | inl h2 =>
      subst h2
      exact absurd hp2 (by decide)
    | inr h => exact h
  cases hc p hN hodd with
  | intro m hm =>
    cases hm with
    | intro _ hk =>
      cases hk with
      | intro hm3 hlt =>
        cases hlt with
        | intro hlt hd =>
          cases hd with
          | inl hd =>
            cases (Nat.Prime.eq_one_or_self_of_dvd hp m hd) with
            | inl h => omega
            | inr h => omega
          | inr hd =>
            cases (Nat.Prime.eq_one_or_self_of_dvd hp2 m hd) with
            | inl h => omega
            | inr h => omega

/-- 具体实例（无 sorry）：以 N0 ≤ 59 起步的该形状证伪证书空间为空。
结构内容在 twin_blocks_cover（任意孪生对均阻断）；本条只是代入 (59,61)，
与 Stage 3 搜索的 N0 = 45 对应，使该次"未找到"获得定理级解释。 -/
theorem no_refutation_cover_le_59 (S : Nat → Prop) (N0 : Nat) (hN : N0 ≤ 59) :
    ¬ covers S N0 :=
  twin_blocks_cover S N0 59 (by decide) (by decide) hN

-- 奇偶结构（无 sorry）：奇数 t 的因子必为奇数。
theorem odd_of_dvd_odd {m t : Nat} (hm : m ∣ t) (ht : t % 2 = 1) : m % 2 = 1 := by
  cases hm with
  | intro k hk =>
    rw [hk] at ht
    cases Nat.mod_two_eq_zero_or_one m with
    | inl h =>
      rw [Nat.mul_mod, h] at ht
      simp at ht
    | inr h => exact h

-- 奇数目标只允许奇模数合法杀伤（Stage 3 搜索池只取奇模数的形式化依据，无 sorry）。
theorem valid_kill_mod_odd (m n : Nat) (hk : valid_kill m n) (hodd : n % 2 = 1) :
    m % 2 = 1 := by
  cases hk with
  | intro _ hrest =>
    cases hrest with
    | intro _ hd =>
      cases hd with
      | inl h => exact odd_of_dvd_odd h hodd
      | inr h => exact odd_of_dvd_odd h (by omega)
