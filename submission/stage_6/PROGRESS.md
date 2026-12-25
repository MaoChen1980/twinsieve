# PROGRESS — Stage 6

**日期**：2026-12-25　**CLAIM**: `STAGE6_INCREMENT`

## 产物哈希（SHA-256）

| 文件 | SHA-256 |
| --- | --- |
| `proof/TwinPrime.lean`（生成物） | `651e1fa1115f196fa2fb5f1925e65de76cf697b2d2f1b889977f467b6fdda571` |
| `proof/ProofPlan.lean` | `f414e788da0cd3e1e724507612056481d6606955474b02d19234a3a70f579de5` |
| `proof/Covering.lean` | `e07fbddc11c324928e9a5ef2cc8eade872aaa57e09b8d209b040168dba855ff5` |
| `proof/Judge.lean` | `9bde252493ed7c4c365cfeb7f3f43ba147e52bd377ea41ca2301dcaecec8956f` |
| `proof/AxCheck.lean` | `1fb16c17518e7091a9f865087b068022b3e550d6e7b0d91d83ee319a0b1f4b93` |
| `proof/lakefile.lean` | `582bf31fc8e2a99611495e7ae1d20fca0ba61909e964cdbbe263048bbfb15eff` |
| `proof/lean-toolchain` | `8fb7c58358b1b6d48fcc33c9b1346e0b3e1e0fca517e1e3c0f8d36860b75c205` |
| `gen_twin_starts.py` | `b384d2225d40887970f91b5743529aa3c551b11fd18fa2dfd9950f62f8cb6fad` |
| `count_sorries.py` | `c3ee3d93f522e400ae93350859c89578e8a090a074402e7739891ae22ad96703` |
| `check_deps.py` | `a618f9295bcb647dc311a899bf2dbbac6bce0e1ae491ff0637b3d012f3de4fb1` |
| `CLAIM.md` | `1653ac744621ff37f4391d50e268f34d52367f66d6b693beb248bec93c57367b` |
| `FORBIDDEN_CHECK.md` | `32132fc618d06d846ec4aa187d77ba3dd8b679e5bf3309f6df93a4e1ecfaf594` |

（`PROGRESS.md` 自身哈希按定义不自含。）

## 构建环境（实测）

- 同前：elan 4.5.0 + `leanprover/lean4:v4.37.1` + Mathlib `@ v4.37.1`；构建目录 `E:/claude/lean_stage6/`（由 stage5 构建目录改名复用）。
- **总构建墙钟 1 分 34 秒**（`lake build` 1491 jobs；含 72 分支表核验 + 2981 值切片 decide + 尖性 decide）。

## Gate 结果（全部实跑）

| Gate | 结果 | 实测证据 |
| --- | --- | --- |
| Gate 1 禁区扫描 | **PASS** | `FORBIDDEN_CHECK.md` 含"数值支持"、"有界间隙≠间距2"、sorry/axiom、生成器纪律专项。 |
| Gate 2 可构建 | **PASS** | `Build completed successfully (1491 jobs)`（1m34s）；`lake env lean ProofPlan.lean` → `PROOFPLAN_OK`。 |
| Gate 3 变异测试 | N/A | 本阶段无搜索/verify 产物；生成器 `--check` 断言 `GAP == max_gap_in_slice`（参数错即退出码 1）。 |
| Gate 4 目标等价性 | **PASS** | ① Stage 分支：`check_deps.py` **19/19 PASS**（含"`4000 ≤ N` 定义域上移"、"sharp 块无 sorry"、"TwinPrime 无 axiom 声明"、"ProofPlan 引用 sharp/奇模定理"等本阶段新断言）；② `lake env lean Judge.lean` → `JUDGE_OK`。 |
| Gate 5 人工复核 | 未触发 | 自动门全过后才触发。 |

## 公理读数（`lake env lean AxCheck.lean` 实测输出）

```
'twin_suffices_for_large'   : [propext, Classical.choice, Quot.sound]
'twinStarts_correct'        : [propext, Classical.choice, Quot.sound]
'plan_tail_slice'           : [propext, Classical.choice, Quot.sound]
'plan_tail_slice_sharp'     : [propext, Classical.choice, Quot.sound]   ← 新，无 sorryAx
'plan_tail_merged'          : [propext, sorryAx, Classical.choice, Quot.sound]  ← 组合开放节点，如实携带
'plan_tail'                 : [propext, sorryAx]
'twin_blocks_cover'         : [propext, Classical.choice, Quot.sound]
'no_refutation_cover_le_59' : [propext, Classical.choice, Quot.sound]
'valid_kill_mod_odd'        : [propext, Classical.choice, Quot.sound]   ← 新，无 sorryAx
'twin_prime_conjecture'     : [propext, sorryAx, Classical.choice, Quot.sound]
```

- sorry 计数：`files_scanned: 6, sorry_total: 1, placeholder_total: 1, unmarked_sorry: 0`，退出码 0（`STAGE6-PLACEHOLDER`）。

## 严格新增可验证对象（相对 Stage 5）

1. **`plan_tail_slice_sharp`**（无 sorry，内核 decide）：间隙界 168 尖——N* = 2381（及 2801）处 168 之内无表中孪生对；生成器以 `GAP == max_gap_in_slice` 断言强制该界最优。Stage 5 的"安全界 500"升级为"最优界 + 不可降证明"。
2. **`valid_kill_mod_odd`**（无 sorry）：奇数目标只允许奇模数合法杀伤（`Nat.mul_mod` + `mod_two_eq_zero_or_one` 纯整除推理）——Stage 3 搜索池只取奇模数的形式化依据，ProofPlan 节点 8 类型检查引用。
3. **定义域收窄**：`plan_tail` 起点 `2000 ≤ N` → `4000 ≤ N`（+2981 个 N 值转为已证切片），check_deps 静态强制。
4. **见证表 37 → 72 项**（k=64，上界 4095），`twinStarts_correct` 72 分支重验；表内最大孪生起始 4091，p+2 = 4093 < 4096 由生成器断言。
5. **生成器参数升级**：`SLICE_HI=4000, GAP=168, K=64`，尖性见证列表输出，`--check` 独立复核退出码 0。

## sorry 预算变化

| 阶段 | sorry | 驻留处 | 定义域 |
| --- | --- | --- | --- |
| Stage 1–4 | 1 | `plan_tail` | `1019 ≤ N` |
| Stage 5 | 1 | `plan_tail` | `2000 ≤ N` |
| **Stage 6** | 1 | `plan_tail` | **`4000 ≤ N`** |

## 构建期缺陷与降级决策（如实记录）

1. **HI=10000 首选被砍**：切片 decide 工作量 ≈ 8981×171 ≈ 1.5M 次表折叠（按 stage5 实测速率估 10–13 分钟），超前台 600 秒硬上限；转后台后构建进程随会话重启被杀（日志停写、grep 缓冲丢失全部输出）。降级为 **HI=4000**（214,632 对，实测 1m34s 全链绿）。10000 的可行路径已记录：分块 decide（每块 <600 秒、多模块多次构建调用），留给后续轮次。
2. **尖性陈述顶层量词无界**：`∃ N, 1019 ≤ N ∧ N < 4000 ∧ …` 无 `Decidable` 实例（绑定埋在合取里），改 `∃ N < 4000, 1019 ≤ N ∧ …` 形（`Nat.decidableExistsLT` 可识别），逻辑等价；首版错误在 1m52s 构建中被完整输出捕获（教训：后台链的 grep 必须直出或 tee，不能缓冲）。
3. 前两次尝试的教训沿用生效：`maxRecDepth`/`maxHeartbeats` 抬高仅挂切片与尖性两个 decide；表核验与奇模定理走廉价路线，默认预算。

## 复跑方式（重复推进引擎）

```bash
cd submission/stage_6
python gen_twin_starts.py --check    # 表 + 尖性 + 覆盖独立复核，期望 exit=0
python gen_twin_starts.py            # 重新生成 proof/TwinPrime.lean
# 下一轮：改 SLICE_LO / SLICE_HI（及 GAP / K 由脚本断言校正），重跑上述两步。
# 注意：HI > ~5000 时切片 decide 将超 600 秒前台预算，需先落地方案（分块 decide/多模块）。
cp proof/* <scratch>/ && cd <scratch>
lake build && lake env lean ProofPlan.lean && lake env lean Judge.lean && lake env lean AxCheck.lean
cd submission/stage_6 && python count_sorries.py && python check_deps.py
```
