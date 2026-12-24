# FORBIDDEN_CHECK — Stage 1

Stage 1 产物 = 定理陈述 + sorry 占位 + Judge 等价性检查 + 计数脚本。逐条对照协议 §3：

| 禁区 | Stage 1 状态 |
| --- | --- |
| GPY / Maynard–Tao 路线包装为证明 | 未使用。无任何筛法内容出现在产物中。 |
| 未证明分布假设（EH 等）充当终点 | 未使用。定理陈述无任何附加假设，也未出现条件性结论。 |
| 绕过奇偶屏障的主张 | 未使用。无屏障相关主张。 |
| 有界间隙冒充精确间距 2 | 未使用。陈述是精确的 `(p, p+2)` 形式，未引用任何有界间隙结果。 |
| 未经构造性解释的存在性断言 | 未使用。`twin_prime_conjecture` 的证明体是显式 sorry，未被伪装为已完成证明。 |
| OEIS A007508 数值替代证明 | 未使用。无数值内容。 |
| "显然/自然/启发式"替代推导 | 未使用。 |
| Lean sorry / axiom 隐藏关键步骤 | **sorry 存在且按 Stage 1 协议显式允许**：每处 sorry 同行带 `-- STAGE1-PLACEHOLDER` 标记；`count_sorries.py` 强制"无标记即退出码 1"；数量记入 `PROGRESS.md`；`CLAIM.md` 声明这些 sorry 不是最终交付。**axiom 数量为 0**（产物中无 `axiom`/`sorryAx` 声明，最终 PROOF 门槛 §5 不受影响）。 |
| "已接近证明 / 方向有希望 / 数值支持"作为进展声明 | 未使用。`CLAIM.md` 为 `STAGE1_INCREMENT`，进展仅陈述为"陈述已锁定、sorry 已计数"。 |

补充：`Judge.lean` 中的 `example` 是协议 §6 Gate 4 指定的等价性检查本身，不是证明主张；其通过仅说明陈述类型正确。
