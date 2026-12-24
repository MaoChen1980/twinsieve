# CLAIM

```
CLAIM: STAGE3_INCREMENT
```

Stage 3 增量（相对 Stage 2）：

- 新增确定性搜索程序 `search/twin_cover_search.py`：在有界覆盖系统空间（奇模数 ≤ M_max、lcm ≤ L_max、起始 N0）内穷举全部候选，输出逐子集判定证书。
- 默认运行（4.5 s）：空间 2,097,151 个子集**全部访问**（`completeness_ok: true`），界内 65,409 个系统逐一检查，`COVERING = 0`。
- 变异测试 2 组：改 `m_max` / `l_max` 均改变输出（三条 chain_sha256 互不相同）；默认参数字节级复跑一致（`cmp` 通过）。
- 语义边界（写入 README 与 FORBIDDEN_CHECK）：找到 COVERING ⇒ 全局有效反例证书（witness = N0）；未找到 ⇒ **仅**说明有界空间为空，不作任何关于猜想本身的断言。
- 不声称 PROOF / REFUTATION；无 axiom；未使用任何第 3 节禁区路线。
