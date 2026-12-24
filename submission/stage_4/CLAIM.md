# CLAIM

```
CLAIM: STAGE4_INCREMENT
```

Stage 4 增量（相对 Stage 3）——一个**无 sorry、无新增 axiom 的 impossibility 片段**：

- `proof/Covering.lean`：
  - 形式化对象：`valid_kill`（真因子杀伤，前提写死 `3 ≤ m` 且 `m < n`，显式排除 m=n 退化自杀）与 `covers`；
  - 桥接定理 `twin_blocks_cover`（无 sorry）：任一真实孪生对 (p, p+2) 处不存在合法杀伤，故任何起点 N0 ≤ p 的该形状系统都不覆盖——**结构内容在这一参数化形式**；
  - 具体实例 `no_refutation_cover_le_59`（无 sorry）：代入 (59,61)，以 N0 ≤ 59 起步的该形状证伪证书空间为空。
- `#print axioms`：上述两定理均只依赖标准三公理（`propext, Classical.choice, Quot.sound`），**无 `sorryAx`**——与 Stage 3 的"未找到"不同，这是定理级陈述。
- 依赖图：`check_deps.py` 7/7 PASS，含"`m < n` 必须出现在 `valid_kill` 定义中"的静态检查（把评审前提编码为脚本）。

**价值定位（按外部评审意见压档，不拔高）**：本片段是工程护栏/反幻觉负样本级别——它把"素数对本身就是反例"这句话变成了机器检查的定理，并为 Stage 3 默认搜索（N0 = 45 ≤ 59）的 `COVERING = 0` 提供定理级解释。它**不是**新数学障碍，不声称推进猜想本身，也不覆盖同余区间无解型证书（定义不同，范围外）。

不声称 PROOF / REFUTATION；无新增 axiom；sorry 数保持 1（仍在 `plan_tail`）。
