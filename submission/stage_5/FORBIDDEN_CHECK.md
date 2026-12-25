# FORBIDDEN_CHECK — Stage 5

Stage 5 产物 = 见证表 + 三条无 sorry 定理 + 定义域收窄的开放尾段 + 生成器。逐条对照协议 §3：

| 禁区 / 专项 | Stage 5 状态 |
| --- | --- |
| GPY / Maynard–Tao 路线 | 未使用。切片是直接有限验证，无筛法权重、无 H₁ 内容。 |
| 未证明分布假设充当终点 | 未使用。三条新定理零假设（素性由内核 `decide` 判定）。 |
| 绕过奇偶屏障的主张 | 未使用。 |
| 有界间隙冒充间距 2 | 未使用。切片陈述是精确孪生对 `(p, p+2)`；500 是"找到孪生对的距离上界"，不是把间隙结论当猜想。 |
| **以"数值吻合"替代证明 / "数值上支持"作为进展** | **专项声明**：`plan_tail_slice` 是对**有界命题**的机器检查证明（decide 内核验证），其真值对无界猜想 `twin_prime_conjecture` **不提供任何证据权重**；CLAIM 明确"不构成数值支持"。见证表是证明对象，不是拟合数据。 |
| sorry / axiom 隐藏关键步骤 | sorry 仍为 1（`plan_tail`，同行 `STAGE5-PLACEHOLDER`，计数脚本核对）；`AxCheck` 实测三条新定理无 `sorryAx`，无新增 axiom。切片/表的证明路径全部出现在 `AxCheck` 公理读数中，无隐藏步骤。 |
| "已接近证明 / 方向有希望" | 未使用。"定义域 1019→2000"是记账事实（check_deps 静态断言），不与"接近解决"挂钩。 |
| （Gate 4 Stage 分支）增量不得孤立 | 切片与表被 `plan_tail_merged` 实际调用、被 ProofPlan 节点 5/6 引用，`check_deps` 14/14 强制核对。 |
| （阶段独立性）生成器输出必须被完整检查 | `gen_twin_starts.py --check` 独立复核表与覆盖；生成的 Lean 文件经 `lake build` + Judge + AxCheck 全链验证，生成器不自带任何"信任字段"。 |
