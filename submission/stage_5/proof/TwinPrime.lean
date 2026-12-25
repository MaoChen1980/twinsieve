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

-- 廉价素性检查（无 sorry）：字面界 k 的平方根判据——
-- 由 Nat.sqrt_lt 桥接到 Nat.prime_def_le_sqrt，内核 decide 只跑 m < k 的小球。
theorem prime_of_bound_check (p k : Nat) (hp : 2 ≤ p) (hk : p < k * k)
    (h : ∀ m < k, 2 ≤ m → ¬m ∣ p) : Nat.Prime p := by
  refine Nat.prime_def_le_sqrt.mpr ⟨hp, ?_⟩
  intro m h2 hle
  have hsk : Nat.sqrt p < k := Nat.sqrt_lt.mpr hk
  exact h m (by omega) h2

-- 见证表：[1019, 2499] 内全部孪生对起始素数（37 项），
-- 由 gen_twin_starts.py 生成并复核覆盖性质，此处为定值。
def twinStarts : Finset Nat :=
  {1019, 1031, 1049, 1061, 1091, 1151, 1229, 1277, 1289, 1301,
   1319, 1427, 1451, 1481, 1487, 1607, 1619, 1667, 1697, 1721,
   1787, 1871, 1877, 1931, 1949, 1997, 2027, 2081, 2087, 2111,
   2129, 2141, 2237, 2267, 2309, 2339, 2381}

-- 见证表素性核验（无 sorry）：每项经 prime_of_bound_check 逐对验证。
theorem twinStarts_correct : ∀ p ∈ twinStarts, Nat.Prime p ∧ Nat.Prime (p + 2) := by
  intro p hp
  simp [twinStarts] at hp
  rcases hp with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
  · subst h
    exact ⟨prime_of_bound_check 1019 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1021 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1031 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1033 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1049 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1051 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1061 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1063 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1091 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1093 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1151 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1153 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1229 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1231 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1277 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1279 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1289 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1291 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1301 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1303 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1319 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1321 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1427 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1429 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1451 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1453 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1481 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1483 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1487 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1489 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1607 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1609 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1619 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1621 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1667 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1669 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1697 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1699 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1721 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1723 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1787 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1789 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1871 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1873 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1877 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1879 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1931 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1933 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1949 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1951 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1997 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 1999 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2027 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 2029 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2081 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 2083 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2087 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 2089 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2111 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 2113 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2129 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 2131 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2141 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 2143 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2237 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 2239 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2267 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 2269 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2309 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 2311 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2339 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 2341 50 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2381 50 (by omega) (by omega) (by decide),
           prime_of_bound_check 2383 50 (by omega) (by omega) (by decide)⟩

-- 有限切片（无 sorry）：[1019, 2000) 内每个 N 之后 500 之内必有表中孪生对。
-- 纯算术表判定，无素性内嵌；抬高预算仅服务本定理的内核实例求值。
set_option maxRecDepth 10000000 in
set_option maxHeartbeats 4000000 in
theorem plan_tail_slice : ∀ N < 2000, 1019 ≤ N →
    ∃ p ∈ twinStarts, N < p ∧ p < N + 501 := by
  decide

-- 开放尾段：起点 2000（由切片上界给出）。sorry 唯一驻留处。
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
