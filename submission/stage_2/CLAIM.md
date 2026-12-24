# CLAIM

```
CLAIM: STAGE2_INCREMENT
```

Stage 2 增量（相对 Stage 1）：

- 新增**无 sorry 引理** `twin_suffices_for_large`（尾段⇒全段归约），独立编译通过，`#print axioms` 不含 `sorryAx`。
- 目标定理 `twin_prime_conjecture` 的证明项改为**直接调用该引理**（`twin_suffices_for_large 1019 plan_tail`）——引理位于证明链条上，非装饰。
- 新增 `ProofPlan.lean`：三个计划节点，其中节点 1 的证明项即该引理（类型检查引用，非注释）；`check_deps.py` 做静态依赖图核对。
- 剩余 sorry：1 处（`plan_tail`，尾段 N ≥ 1019），同行标记 `-- STAGE2-PLACEHOLDER`，由 `count_sorries.py` 计数。
- 不声称 PROOF / REFUTATION，不作"接近证明"声明；无 axiom 引入。
