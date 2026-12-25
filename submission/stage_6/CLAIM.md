# CLAIM

```
CLAIM: STAGE6_INCREMENT
```

Stage 6 增量（相对 Stage 5）——**三件新可验证对象 + 定义域第二次收窄**：

- **定义域收窄（机器可查）**：开放尾段 `plan_tail` 起点 `2000 ≤ N` → `4000 ≤ N`（`check_deps` 第 3 项静态强制，19/19 PASS）。切片 `[1019, 4000)` 内 2981 个 N 值由内核 `decide` 转为已证。
- **新定理 `plan_tail_slice_sharp`（无 sorry）**：切片间隙界 **168 尖**——存在 N* = 2381（及 2801）落在切片内，其 168 之内无任何表中孪生对，故界不可再降。这把 Stage 5 的"安全界 500"升级为**最优界 + 尖性证明**（`AxCheck` 实测无 `sorryAx`）。
- **新定理 `valid_kill_mod_odd`（无 sorry）**：奇数目标只允许奇模数合法杀伤——把 Stage 3 搜索"偶数模数对奇数 n 无用"的散文论证升格为 Lean 定理，进入 ProofPlan 节点 8（`AxCheck` 实测无 `sorryAx`）。
- **见证表 37 → 72 项**：表上界随 k=64 扩至 4095，`twinStarts_correct` 逐项重新验证（72 分支）。
- 链条不变式保持：目标 := 归约 1019 ← `plan_tail_merged`（切片 ∧ 表 ∧ 开放尾段）；sorry 总数仍 = 1（`STAGE6-PLACEHOLDER`）；无新增 axiom（`TwinPrime.lean` 无 `axiom` 声明，check_deps 强制）。

**过程如实（详见 PROGRESS）**：首轮按 HI=10000 尝试（估 10–13 分钟）超前台预算且后台构建被会话重启杀死，降为可验证的 HI=4000（实测 1m34s）；10000 留给后续轮次用分块 decide。尖性陈述首版顶层 `∃ N` 无界导致 `Decidable` 合成失败，改 `∃ N < 4000` 形修复。

不声称 PROOF / REFUTATION；切片与尖性的真值仍是有限验证，对无界猜想零证据权重。
