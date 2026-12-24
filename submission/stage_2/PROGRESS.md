# PROGRESS — Stage 2

**日期**：2026-12-24　**CLAIM**: `STAGE2_INCREMENT`

## 产物哈希（SHA-256）

| 文件 | SHA-256 |
| --- | --- |
| `proof/TwinPrime.lean` | `7552368dc9ec2ef1cd7e2dc0b189ef0da4028609dabcff287465ad785533a6d7` |
| `proof/ProofPlan.lean` | `63db69aed8d759364f4a268a7415f6d5bb2366edafe138c3145015f47d4d634c` |
| `proof/Judge.lean` | `9bde252493ed7c4c365cfeb7f3f43ba147e52bd377ea41ca2301dcaecec8956f` |
| `proof/AxCheck.lean` | `05d32173e0f4b59f504d0db6ca47ecd2850220376db7a412d47bdadf272f0e6d` |
| `proof/lakefile.lean` | `719ddfc8bec312fc0d8a69447e5aa6945b04bfa86a9462030c614fc9f1390be2` |
| `proof/lean-toolchain` | `8fb7c58358b1b6d48fcc33c9b1346e0b3e1e0fca517e1e3c0f8d36860b75c205` |
| `count_sorries.py` | `c3ee3d93f522e400ae93350859c89578e8a090a074402e7739891ae22ad96703` |
| `check_deps.py` | `8a0a9c939e1de091dc63bd9e4ddac911f39cc179a303ac4c48b5475ab552a106` |
| `CLAIM.md` | `faa5a193ef76fe7ec7c2980da3a57ece60c740bb119556deaf99a2ef82131a70` |
| `FORBIDDEN_CHECK.md` | `4eab381bc0e51d605c8c9b83f824873e019ac1d4b106c8776b2d1f8c84046c3d` |

（`PROGRESS.md` 自身哈希按定义不自含。）

## 构建环境（实测）

- 与 Stage 1 同：elan 4.5.0 + `leanprover/lean4:v4.37.1` + Mathlib `@ v4.37.1`。
- 构建位置：`E:/claude/lean_stage2/`（由 Stage 1 构建目录改名复用，`.lake` 依赖与 olean 缓存热；提交源码全量拷入后编译）。

## Gate 结果（全部实跑）

| Gate | 结果 | 实测证据 |
| --- | --- | --- |
| Gate 1 禁区扫描 | **PASS** | `FORBIDDEN_CHECK.md` 逐条对照；引理零 sorry（下方 `#print axioms` 独立佐证）；axiom 引入 0 个。 |
| Gate 2 可构建 | **PASS** | `lake build` → `Build completed successfully (1309 jobs).`；警告仅 `TwinPrime.lean:15:8: declaration uses 'sorry'`（`plan_tail`，Stage 2 预期内）。 |
| Gate 3 变异测试 | N/A | 本阶段无 verify/搜索产物。 |
| Gate 4 目标等价性 | **PASS** | `lake env lean Judge.lean` → 退出码 0（`JUDGE_OK`）。 |
| Gate 5 人工复核 | 未触发 | 自动门全过后才触发。 |

## Stage 2 专项门

| 检查 | 结果 | 实测证据 |
| --- | --- | --- |
| 引理独立编译 + 无 sorry | **PASS** | `lake env lean ProofPlan.lean` → `PROOFPLAN_OK`；`#print axioms twin_suffices_for_large` → `[propext, Classical.choice, Quot.sound]`（**无 `sorryAx`**）。 |
| ProofPlan 引用为类型检查项 | **PASS** | `plan_node_reduce` 的证明项即 `twin_suffices_for_large 1019`，`lake env lean ProofPlan.lean` 编译通过。 |
| 依赖图静态检查 | **PASS** | `python check_deps.py` → 4/4 PASS，退出码 0：目标证明项调用 `twin_suffices_for_large 1019 plan_tail`；ProofPlan 引用引理与 `plan_tail`；引理定义块无 sorry。 |
| sorry 计数 | **PASS** | `python count_sorries.py` → `sorry_total: 1, placeholder_total: 1, unmarked_sorry: 0`，退出码 0。 |

`#print axioms twin_prime_conjecture` → `[propext, sorryAx, Classical.choice, Quot.sound]`：目标仍诚实依赖 `sorryAx`（= 尾段未证），除 Mathlib 标准三公理外无任何新增 axiom。标准三公理将在最终 PROOF 的 CLAIM 中逐条列名。

## 计数脚本缺陷修复（如实记录）

- 首跑 `count_sorries.py` 报 `sorry_total: 5, unmarked_sorry: 4`：4 处是**注释文字**里提到 "sorry"（Stage 1 输入无此类注释，故未暴露）。
- 修根因：匹配前先剥离 `--` 行注释，标记仍在原始行检查；复跑 → `sorry_total: 1, unmarked_sorry: 0`。
- 该修复同时解释了 Stage 1 计数为何有效而 Stage 2 首跑失败：同一潜伏缺陷，不同输入触发。

## 严格新增可验证对象（相对 Stage 1）

1. **无 sorry 引理** `twin_suffices_for_large`：`#print axioms` 证明其不依赖 `sorryAx`，独立编译通过。
2. **目标证明项重接**：`twin_prime_conjecture := twin_suffices_for_large 1019 plan_tail`——引理从"存在的定理"变为"目标证明链上的必经节点"（`check_deps.py` 强制核对）。
3. **`ProofPlan.lean`**：三个计划节点均通过类型检查（节点 1 证明项 = 引理本体；节点 2 = `plan_tail` 别名；节点 3 = 目标本体）。
4. **`check_deps.py`**：静态依赖图检查器，退出码语义，4 项检查。
5. **`AxCheck.lean`**：公理清单机器读数（引理无 `sorryAx` / 目标有 `sorryAx`）。
6. **修复后的 `count_sorries.py`**：注释剥离 + 退出码语义。

## sorry 预算变化

| 阶段 | sorry 数 | 驻留处 |
| --- | --- | --- |
| Stage 1 | 1 | `twin_prime_conjecture` 证明体 |
| Stage 2 | 1 | `plan_tail`（尾段 N ≥ 1019）——同量，但已收窄为具名计划节点，且目标其余部分（归约）已去 sorry |

## 复跑方式

```bash
# 需 elan；构建目录含 Mathlib 缓存（.lake）时为增量，冷启动见 Stage 1 PROGRESS
cp proof/* <scratch>/ && cd <scratch>
lake update && lake exe cache get && lake build   # 期望：Build completed successfully
lake env lean ProofPlan.lean                      # 期望：退出码 0
lake env lean Judge.lean                          # 期望：退出码 0
lake env lean AxCheck.lean                        # 期望：引理行无 sorryAx
cd submission/stage_2
python count_sorries.py                           # 期望：unmarked_sorry: 0
python check_deps.py                              # 期望：4/4 PASS
```
