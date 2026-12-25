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

-- 见证表：[1019, 4095] 内全部孪生对起始素数（72 项），
-- 由 gen_twin_starts.py 生成并复核覆盖性质，此处为定值。
def twinStarts : Finset Nat :=
  {1019, 1031, 1049, 1061, 1091, 1151, 1229, 1277, 1289, 1301,
   1319, 1427, 1451, 1481, 1487, 1607, 1619, 1667, 1697, 1721,
   1787, 1871, 1877, 1931, 1949, 1997, 2027, 2081, 2087, 2111,
   2129, 2141, 2237, 2267, 2309, 2339, 2381, 2549, 2591, 2657,
   2687, 2711, 2729, 2789, 2801, 2969, 2999, 3119, 3167, 3251,
   3257, 3299, 3329, 3359, 3371, 3389, 3461, 3467, 3527, 3539,
   3557, 3581, 3671, 3767, 3821, 3851, 3917, 3929, 4001, 4019,
   4049, 4091}

-- 见证表素性核验（无 sorry）：每项经 prime_of_bound_check 逐对验证。
theorem twinStarts_correct : ∀ p ∈ twinStarts, Nat.Prime p ∧ Nat.Prime (p + 2) := by
  intro p hp
  simp [twinStarts] at hp
  rcases hp with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
  · subst h
    exact ⟨prime_of_bound_check 1019 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1021 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1031 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1033 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1049 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1051 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1061 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1063 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1091 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1093 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1151 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1153 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1229 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1231 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1277 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1279 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1289 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1291 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1301 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1303 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1319 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1321 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1427 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1429 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1451 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1453 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1481 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1483 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1487 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1489 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1607 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1609 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1619 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1621 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1667 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1669 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1697 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1699 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1721 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1723 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1787 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1789 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1871 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1873 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1877 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1879 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1931 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1933 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1949 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1951 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 1997 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 1999 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2027 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2029 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2081 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2083 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2087 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2089 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2111 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2113 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2129 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2131 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2141 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2143 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2237 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2239 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2267 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2269 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2309 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2311 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2339 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2341 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2381 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2383 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2549 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2551 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2591 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2593 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2657 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2659 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2687 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2689 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2711 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2713 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2729 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2731 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2789 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2791 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2801 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2803 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2969 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 2971 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 2999 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3001 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3119 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3121 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3167 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3169 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3251 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3253 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3257 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3259 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3299 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3301 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3329 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3331 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3359 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3361 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3371 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3373 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3389 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3391 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3461 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3463 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3467 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3469 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3527 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3529 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3539 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3541 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3557 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3559 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3581 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3583 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3671 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3673 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3767 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3769 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3821 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3823 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3851 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3853 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3917 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3919 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 3929 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 3931 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 4001 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 4003 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 4019 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 4021 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 4049 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 4051 64 (by omega) (by omega) (by decide)⟩
  · subst h
    exact ⟨prime_of_bound_check 4091 64 (by omega) (by omega) (by decide),
           prime_of_bound_check 4093 64 (by omega) (by omega) (by decide)⟩

-- 有限切片（无 sorry）：[1019, 4000) 内每个 N 之后 168 之内必有表中孪生对。
-- 纯算术表判定，无素性内嵌；抬高预算仅服务本定理的内核实例求值。
set_option maxRecDepth 10000000 in
set_option maxHeartbeats 60000000 in
theorem plan_tail_slice : ∀ N < 4000, 1019 ≤ N →
    ∃ p ∈ twinStarts, N < p ∧ p < N + 169 := by
  decide

-- 尖性（无 sorry）：切片界 168 不可再降——N* = 2381 处 168 之内无表中孪生对。
set_option maxRecDepth 10000000 in
set_option maxHeartbeats 60000000 in
theorem plan_tail_slice_sharp :
    ∃ N < 4000, 1019 ≤ N ∧
      ¬∃ p ∈ twinStarts, N < p ∧ p < N + 168 := by
  decide

-- 开放尾段：起点 4000（由切片上界给出）。sorry 唯一驻留处。
theorem plan_tail : ∀ N, 4000 ≤ N → ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2) := by
  sorry -- STAGE6-PLACEHOLDER

-- 尾段拼合：有限切片 + 见证表素性 + 开放尾段 = 1019 起点的完整尾段。
theorem plan_tail_merged : ∀ N, 1019 ≤ N → ∃ p > N, Nat.Prime p ∧ Nat.Prime (p + 2) := by
  intro N hN
  cases Nat.lt_or_ge N 4000 with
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
