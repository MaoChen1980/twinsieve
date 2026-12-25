# CLAIM

```
CLAIM: STAGE5_INCREMENT
```

Stage 5 增量（相对 Stage 4）——**开放 sorry 的定义域首次收窄**，由新证有限切片完成：

- **新无 sorry 定理 ×3**（`AxCheck` 实测均只依赖标准三公理，无 `sorryAx`）：
  1. `prime_of_bound_check`：字面界平方根素性判据（桥接 `Nat.sqrt_lt` → `Nat.prime_def_le_sqrt`）；
  2. `twinStarts_correct`：见证表 37 对孪生起始素数逐项机器验证；
  3. `plan_tail_slice`：有限切片 `[1019, 2000)`——每个 N 之后 500 之内必有表中孪生对（内核 `decide`）。
- **定义域收窄（机器可查）**：开放尾段 `plan_tail` 的起点 `1019 ≤ N` → `2000 ≤ N`；`check_deps.py` 第 4 项静态强制该上移，14/14 PASS。
- **链条闭合**：`twin_prime_conjecture := twin_suffices_for_large 1019 plan_tail_merged`，`plan_tail_merged` 同时调用切片（已证）与 `plan_tail`（开放）——切片非装饰，依赖检查锁死。
- **可重复推进引擎**：`gen_twin_starts.py` 从参数生成整个 `TwinPrime.lean`（表 + 覆盖复核 + 37 分支证明）；下一轮只需上调 `SLICE_HI` 重跑——重复即推进的机械形式。
- sorry 总数保持 1（仍在 `plan_tail`，标记 `STAGE5-PLACEHOLDER`）；无新增 axiom；不声称 PROOF / REFUTATION。

**价值定位（如实）**：这是形式化有限验证 + 记账式领域收窄，不是新数学定理；切片的真值不构成对无界猜想的任何"数值支持"（FORBIDDEN_CHECK 有专项声明）。
