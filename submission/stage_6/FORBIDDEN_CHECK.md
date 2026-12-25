# FORBIDDEN_CHECK — Stage 6

Stage 6 产物 = 扩展见证表 + 切片/尖性定理 + 奇模定理 + 定义域收窄。逐条对照协议 §3：

| 禁区 / 专项 | Stage 6 状态 |
| --- | --- |
| GPY / Maynard–Tao 路线 | 未使用。切片/尖性/奇模三定理均为有限算术与整除结构，无筛法内容。 |
| 未证明分布假设充当终点 | 未使用。三条新定理零假设（素性由内核 decide，奇模定理为纯整除推理）。 |
| 绕过奇偶屏障的主张 | 未使用。`valid_kill_mod_odd` 只刻画杀伤结构的奇偶限制，不主张任何屏障破除。 |
| 有界间隙冒充间距 2 | 未使用。168 是"距下一个孪生对的距离"上界（且已证尖），与 Maynard–Tao 的可容许元组间隙是不同对象；切片陈述始终是精确 `(p, p+2)`。 |
| **以"数值支持"作为进展** | **专项声明**：切片 `[1019,4000)`、尖性 N*=2381、表 72 项均为**有界命题的内核证明**，对无界猜想零证据权重；CLAIM 明确此点。 |
| sorry / axiom 隐藏关键步骤 | sorry 仍 = 1（`plan_tail`，`STAGE6-PLACEHOLDER`）；`AxCheck` 实测 `plan_tail_slice_sharp`、`valid_kill_mod_odd`、`twinStarts_correct`、`plan_tail_slice` 均无 `sorryAx`；check_deps 第 10 项强制 TwinPrime 无 `axiom` 声明。 |
| "已接近证明 / 方向有希望" | 未使用。定义域 2000→4000 记为记账事实；HI=10000 尝试失败如实记录为工程限制，不包装成数学受阻。 |
| （Gate 4 Stage 分支）增量不得孤立 | 尖性经 ProofPlan 节点 7、奇模定理经节点 8、切片经节点 5、表经节点 6 全部类型检查引用；check_deps 19/19 强制核对。 |
| （生成器纪律）生成输出必须被完整检查 | `gen_twin_starts.py --check` 独立复核表、尖性（`GAP == max_gap` 断言）与覆盖；生成的 Lean 经全链验证，生成器无信任字段。 |
