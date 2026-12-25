# PROGRESS — Stage 5

**日期**：2026-12-24　**CLAIM**: `STAGE5_INCREMENT`

## 产物哈希（SHA-256）

| 文件 | SHA-256 |
| --- | --- |
| `proof/TwinPrime.lean`（生成物） | `dd20cc626aa310c188834f4b93a76c4a760f8fadf7789beefd6a4a2ab4b07cff` |
| `proof/ProofPlan.lean` | `ca4e4cd66480b690c7268a2054b5986c3f9bad83da7400a597d73f181212a477` |
| `proof/Covering.lean` | `7836186d9d0111d8b3ec6f193a6ee694fcdb89a82e661dfd3a5e85e697d5ff58` |
| `proof/Judge.lean` | `9bde252493ed7c4c365cfeb7f3f43ba147e52bd377ea41ca2301dcaecec8956f` |
| `proof/AxCheck.lean` | `2ac16051e680123106de8e552fc0729a4950bc0064bc8a8ec013f55125417c04` |
| `proof/lakefile.lean` | `582bf31fc8e2a99611495e7ae1d20fca0ba61909e964cdbbe263048bbfb15eff` |
| `proof/lean-toolchain` | `8fb7c58358b1b6d48fcc33c9b1346e0b3e1e0fca517e1e3c0f8d36860b75c205` |
| `gen_twin_starts.py` | `822bde73974eea634b4d54656e599a354c44341c82a80f07716997796b070111` |
| `count_sorries.py` | `c3ee3d93f522e400ae93350859c89578e8a090a074402e7739891ae22ad96703` |
| `check_deps.py` | `41b1aa2eba13b3d27fc1c4eedda19c22e174333a96b50472b31ee93a7d9ef25e` |
| `CLAIM.md` | `11dd341e9f552782adde926ad211d5a2ab38c733fae56fad8e02588a44488cef` |
| `FORBIDDEN_CHECK.md` | `424dedb85a78e25804c305bf0a04ec4b69153c74108aa46f8bcd59d395c06ce4` |

（`PROGRESS.md` 自身哈希按定义不自含。）

## 构建环境（实测）

- 同前：elan 4.5.0 + `leanprover/lean4:v4.37.1` + Mathlib `@ v4.37.1`；构建目录 `E:/claude/lean_stage5/`。
- **总构建墙钟 25 秒**（`lake build` 1491 jobs，其中 `Built TwinPrime 19s`）——见证表路线把先前 >25 分钟的 decide 磨盘降到秒级（见"构建期缺陷与路线切换"）。

## Gate 结果（全部实跑）

| Gate | 结果 | 实测证据 |
| --- | --- | --- |
| Gate 1 禁区扫描 | **PASS** | `FORBIDDEN_CHECK.md` 含"数值支持"专项、sorry/axiom 专项、生成器信任字段专项。 |
| Gate 2 可构建 | **PASS** | `Build completed successfully (1491 jobs)`（25 s）；`lake env lean ProofPlan.lean` → `PROOFPLAN_OK`。 |
| Gate 3 变异测试 | N/A | 本阶段无搜索/verify 产物（生成器的 `--check` 独立复核见下）。 |
| Gate 4 目标等价性 | **PASS** | ① Stage 分支：`check_deps.py` **14/14 PASS**（含"`2000 ≤ N` 定义域上移"、"merged 同时引用 slice 与 bare plan_tail"、"表定义与表引用"三项本阶段新断言）；② `lake env lean Judge.lean` → `JUDGE_OK`。 |
| Gate 5 人工复核 | 未触发 | 自动门全过后才触发。 |

## 公理读数（`lake env lean AxCheck.lean` 实测输出）

```
'twin_suffices_for_large'   : [propext, Classical.choice, Quot.sound]
'twinStarts_correct'        : [propext, Classical.choice, Quot.sound]   ← 无 sorryAx
'plan_tail_slice'           : [propext, Classical.choice, Quot.sound]   ← 无 sorryAx
'plan_tail_merged'          : [propext, sorryAx, Classical.choice, Quot.sound]  ← 组合开放节点，如实携带
'plan_tail'                 : [propext, sorryAx]
'twin_blocks_cover'         : [propext, Classical.choice, Quot.sound]
'no_refutation_cover_le_59' : [propext, Classical.choice, Quot.sound]
'twin_prime_conjecture'     : [propext, sorryAx, Classical.choice, Quot.sound]
```

- 三条新定理（helper / 表核验 / 切片）**均无 `sorryAx`、无新增 axiom**。
- sorry 计数：`files_scanned: 6, sorry_total: 1, unmarked_sorry: 0`，退出码 0（`plan_tail`，`STAGE5-PLACEHOLDER`）。

## 严格新增可验证对象（相对 Stage 4）

1. **`prime_of_bound_check`**（无 sorry）：字面界素性判据，`Nat.sqrt_lt` 桥接 `Nat.prime_def_le_sqrt`，内核 decide 只跑 m < 50 小球。
2. **`twinStarts_correct`**（无 sorry）：37 对孪生起始素数逐项机器验证（rcases 37 分支，每分支 2 次廉价 decide）。
3. **`plan_tail_slice`**（无 sorry）：`[1019, 2000)` 全区间、500-间隙上界的切片定理（内核 decide，纯算术表判定）。
4. **定义域收窄**：`plan_tail` 起点 `1019 ≤ N` → `2000 ≤ N`——`check_deps.py` 第 4 项静态强制，可复跑验证。
5. **`gen_twin_starts.py`**：参数化生成器（表计算 + Python 侧覆盖复核 + 整个 TwinPrime.lean 产出）；`--check` 模式独立复核退出码 0。

## sorry 预算变化

| 阶段 | sorry 数 | 驻留处 | 定义域 |
| --- | --- | --- | --- |
| Stage 1–4 | 1 | `plan_tail` | `1019 ≤ N` |
| Stage 5 | 1 | `plan_tail` | **`2000 ≤ N`（收窄 981 个 N 值已转为已证切片）** |

## 构建期缺陷与路线切换（如实记录）

本阶段共踩五个坑，全部以微基准定位后修根因，未用叙事绕过：

1. `∀ N, a ≤ N → N < b → …` 形无 `Decidable` 实例 → 改 `∀ N < b` 形（`Nat.decidableBallLT`）。
2. `∃ p < M` 解构层级错（首层是 `p < M ∧ …`）→ 修正 cases 链。
3. 内核 `decide` 走 Mathlib 慢 `decidablePrime` 实例（`prime_def_lt'` 全量 m < p 球）：默认深度爆栈；抬 `maxRecDepth`+`maxHeartbeats` 后磨 >25 分钟仍未完——微基准实测单素性 7 s/个、`Nat.sqrt` 在 decide 里不归约、`not_mem_empty` 名不存在。
4. **路线切换**：改用 `prime_of_bound_check`（字面界 k=50 + `Nat.sqrt_lt` 桥接）+ `simp [twinStarts]` 提取 + 37 分支廉价 decide——bench8 全绿 4.6 s，全链 25 s。
5. 中途错误：`Finset` 不在 Prime.Basic 导入闭包（autoImplicit 吞错，级联假警告）→ 补 `import Mathlib.Data.Finset.Basic`。

## 复跑方式（重复推进引擎）

```bash
cd submission/stage_5
python gen_twin_starts.py --check    # 独立复核表与覆盖，期望 exit=0
python gen_twin_starts.py            # 重新生成 proof/TwinPrime.lean
# 下一轮推进：改脚本顶部 SLICE_LO / SLICE_HI（抬高 hi），重跑上述两步，
# 再按 Stage 1 起的同一构建链验证——sorry 定义域随 hi 机械上移。
cp proof/* <scratch>/ && cd <scratch>
lake build && lake env lean ProofPlan.lean && lake env lean Judge.lean && lake env lean AxCheck.lean
cd submission/stage_5 && python count_sorries.py && python check_deps.py
```
