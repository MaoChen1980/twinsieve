# PROGRESS — Stage 1

**日期**：2026-12-24　**CLAIM**: `STAGE1_INCREMENT`

## 产物哈希（SHA-256）

| 文件 | SHA-256 |
| --- | --- |
| `proof/TwinPrime.lean` | `38532eb1c72ac48544be5749a9319ca033eefd8d2cd963b3e4c0ee481a2f20dc` |
| `proof/Judge.lean` | `9bde252493ed7c4c365cfeb7f3f43ba147e52bd377ea41ca2301dcaecec8956f` |
| `proof/lakefile.lean` | `719ddfc8bec312fc0d8a69447e5aa6945b04bfa86a9462030c614fc9f1390be2` |
| `proof/lean-toolchain` | `8fb7c58358b1b6d48fcc33c9b1346e0b3e1e0fca517e1e3c0f8d36860b75c205` |
| `count_sorries.py` | `16389e29796dbfbd92b21db3816b160d8717e8830202d40f4b630b26f30cc132` |
| `CLAIM.md` | `da84876d6c140e3c8f41256e7400f2b6a746e2852d22ad5352713fce399c5b5e` |
| `FORBIDDEN_CHECK.md` | `3524f307f32523a24d03076c570fb0341a4bbc93cde529ed0e3f29ecba9ec071` |

（`PROGRESS.md` 自身哈希按定义不自含。）

## 构建环境（实测）

- 工具链：`leanprover/lean4:v4.37.1`（elan 4.5.0 自动安装），依赖 Mathlib `@ v4.37.1`（与其 `lean-toolchain` 配对）。
- 构建位置：仓库外 `E:/claude/lean_stage1/`（`.gitignore` 不含 `.lake/`，避免数 GB 构建产物进入 git）；构建前将本目录 `proof/*` 全量拷入，编译对象即提交源码。
- Mathlib cache：`lake exe cache get` 拉取并解压 9211 个预编译文件。

## Gate 结果（全部对最终提交源码显式复验）

| Gate | 结果 | 实测证据 |
| --- | --- | --- |
| Gate 1 禁区扫描 | **PASS** | `FORBIDDEN_CHECK.md` 逐条对照；`grep -rn "axiom" proof/` → 0 处；sorry 1 处带同行 `-- STAGE1-PLACEHOLDER` 标记且声明非最终交付。 |
| Gate 2 可构建 | **PASS** | `lake build` → `Build completed successfully (1309 jobs).`（对最终源码复验，退出码 0）。 |
| Gate 3 变异测试 | N/A | 本阶段无 verify/搜索产物。 |
| Gate 4 目标等价性 | **PASS** | `lake env lean Judge.lean` → 退出码 0（最终源码复验）；`Judge.lean` 中 `example` 与协议字符串一致。 |
| Gate 5 人工复核 | 未触发 | 自动门全过后才触发；本轮提交未进入人工视野。 |

## sorry 计数（`python count_sorries.py`，退出码 0）

```
files_scanned: 3
sorry_total: 1
placeholder_total: 1
unmarked_sorry: 0
```

- 计数脚本有效性自证：首次运行曾在标记位置（上一行 vs 同行）判出 `unmarked_sorry: 1` 并以退出码 1 失败，修正为同行标记后转绿——脚本不是空转装饰。
- 构建警告（非阻塞，如实记录）：
  - `TwinPrime.lean:3:8: declaration uses 'sorry'` —— Stage 1 预期内，即"尚欠证明 = 1"的机器读数；
  - Lean 4.37 提示导入 Mathlib 的文件可考虑 `module` 声明 —— 不影响 Gate 2/4，留待最终 PROOF 阶段评估。

## 严格新增可验证对象（相对 Stage 0）

1. **可编译 Lean 工程**：固定工具链 + lakefile + `TwinPrime.lean`，`lake build` 绿（1309 jobs）。
2. **等价性检查**：`Judge.lean` import 工程后 `example` 类型检查通过（退出码 0）——目标定理陈述已被机器锁定为协议第 0 节形式。
3. **可复跑计数器**：`count_sorries.py`，输出 `sorry_total=1, unmarked_sorry=0`；带非零失败语义（未标记即 exit 1）。
4. **待证量基线**：sorry 数 = 1，后续阶段的增量以"该数字下降且链条被 `ProofPlan.lean` 引用"度量。

## 复跑方式

```bash
# 依赖：elan（本机 bootstrap 包：E:/claude/tools/elan-bootstrap/elan-init.exe -y --default-toolchain none）
cp proof/* <scratch>/ && cd <scratch>
lake update && lake exe cache get && lake build     # 期望：Build completed successfully
lake env lean Judge.lean                            # 期望：退出码 0
cd submission/stage_1 && python count_sorries.py    # 期望：unmarked_sorry: 0，退出码 0
```
