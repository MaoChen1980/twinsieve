# CLAIM

```
CLAIM: STAGE1_INCREMENT
```

Stage 1 只锁定"问题长什么样"，不声称证明：

- `proof/TwinPrime.lean`：目标定理陈述与协议第 0 节字符串级一致，证明体为**带标记的 sorry 占位**（`-- STAGE1-PLACEHOLDER`），由 `count_sorries.py` 计数并记入 `PROGRESS.md`。
- `proof/Judge.lean`：协议 Gate 4 形式的等价性检查文件，`import TwinPrime` 后通过类型检查。
- 这些 `sorry` **不是最终交付**：最终 PROOF 要求零 sorry（协议 §0/§5），本阶段的 sorry 数量即"尚欠证明"的精确度量。
- 本阶段不含任何 axiom，不使用第 3 节任何禁区路线，不作任何"接近证明"类声明。
