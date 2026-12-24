# PROGRESS — Stage 4

**日期**：2026-12-24　**CLAIM**: `STAGE4_INCREMENT`

## 产物哈希（SHA-256）

| 文件 | SHA-256 |
| --- | --- |
| `proof/Covering.lean` | `7836186d9d0111d8b3ec6f193a6ee694fcdb89a82e661dfd3a5e85e697d5ff58` |
| `proof/ProofPlan.lean` | `5bc6681dd465496d1a24946341ffd43eb1172e29a4084e1e6e195228bef38246` |
| `proof/TwinPrime.lean` | `7552368dc9ec2ef1cd7e2dc0b189ef0da4028609dabcff287465ad785533a6d7` |
| `proof/Judge.lean` | `9bde252493ed7c4c365cfeb7f3f43ba147e52bd377ea41ca2301dcaecec8956f` |
| `proof/AxCheck.lean` | `61ce59b0033c1071e80408ffd0ef34f4823bf0b7a424af5bd25f468139509310` |
| `proof/lakefile.lean` | `582bf31fc8e2a99611495e7ae1d20fca0ba61909e964cdbbe263048bbfb15eff` |
| `proof/lean-toolchain` | `8fb7c58358b1b6d48fcc33c9b1346e0b3e1e0fca517e1e3c0f8d36860b75c205` |
| `count_sorries.py` | `c3ee3d93f522e400ae93350859c89578e8a090a074402e7739891ae22ad96703` |
| `check_deps.py` | `26712028b997da1b0eb2ba4dc03e27606c34f5f8e15d2f7545b005e31ab1dd65` |
| `CLAIM.md` | `6326a688a5cfff7a93c808f423f7818f9557ea0e1df28b4407f853605a5db7b6` |
| `FORBIDDEN_CHECK.md` | `9eda27e538330e526948cdbb429e11c7e7bf0b544a8d30ad3c711f56cea48947` |

（`PROGRESS.md` 自身哈希按定义不自含。）

## 构建环境（实测）

- 同前：elan 4.5.0 + `leanprover/lean4:v4.37.1` + Mathlib `@ v4.37.1`。
- 构建位置：`E:/claude/lean_stage4/`（由 Stage 2 构建目录改名复用，依赖缓存热）。
- 本阶段 lakefile 变更：`lean_lib` 显式 `globs` 纳入 `Covering`/`ProofPlan`（否则 `Covering.olean` 不生成，`import Covering` 失败——构建期实测踩到并修复）。

## Gate 结果（全部实跑）

| Gate | 结果 | 实测证据 |
| --- | --- | --- |
| Gate 1 禁区扫描 | **PASS** | `FORBIDDEN_CHECK.md` 含"条件性→无条件"与"未找到→不可能"两条专项，外加评审两条前提（m<n、同余定义错位）。 |
| Gate 2 可构建 | **PASS** | `lake build` → `Build completed successfully (1313 jobs).`；`lake env lean ProofPlan.lean` → `PROOFPLAN_OK`。 |
| Gate 3 变异测试 | N/A | 本阶段无 verify/搜索产物（搜索在 Stage 3）。 |
| Gate 4 目标等价性 | **PASS** | ① Stage 分支：`check_deps.py` **7/7 PASS**（目标链、ProofPlan 三引用、引理无 sorry、Covering 全文无 sorry、`m < n` 前提在定义内）；② `lake env lean Judge.lean` → `JUDGE_OK`。 |
| Gate 5 人工复核 | 未触发 | 自动门全过后才触发。 |

## 公理读数（`lake env lean AxCheck.lean` 实测输出）

```
'twin_suffices_for_large'      depends on axioms: [propext, Classical.choice, Quot.sound]
'twin_blocks_cover'            depends on axioms: [propext, Classical.choice, Quot.sound]
'no_refutation_cover_le_59'    depends on axioms: [propext, Classical.choice, Quot.sound]
'twin_prime_conjecture'        depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
```

- 三条新旧引理**均无 `sorryAx`**；目标定理仍诚实携带 `sorryAx`（尾段未证）。
- 无任何自定义 axiom。

## sorry 计数

`python count_sorries.py` → `files_scanned: 6, sorry_total: 1, placeholder_total: 1, unmarked_sorry: 0`，退出码 0（仍为 `plan_tail`）。

## 严格新增可验证对象（相对 Stage 3）

1. **`Covering.lean`**：`valid_kill` / `covers` 形式定义（前提写死）+ 桥接定理 `twin_blocks_cover`（参数化，无 sorry）+ 实例 `no_refutation_cover_le_59`（无 sorry、无假设）。
2. **ProofPlan 节点 4**：`plan_node_no_cover` 类型检查引用上述实例——impossibility 片段进入证明计划的依赖图。
3. **`check_deps.py` v3**：7 项静态检查，其中"`m < n` 在 `valid_kill` 定义内"把外部评审的前提要求固化为脚本断言。
4. **公理读数**：三条定理无 `sorryAx` 的机器证据（AxCheck 输出如上）。

## 价值定位（按外部评审压档）

- 评审裁定：逻辑成立、纯数学价值≈0、工程/评测价值轻微可用（单测断言、Sieve-Trap 负样本）。CLAIM 已按此措辞，不作"新障碍/新壁垒"类表述。
- 评审三条前提（m<n 显式、同余筛法定义错位、59 非特殊）分别落实为：定义内静态检查、文件头范围声明、参数化桥接定理（59 仅作代入实例）。
- 本片段与 Stage 3 的关系：**定理级解释**有界搜索的 `COVERING = 0`（N0 = 45 ≤ 59 范围重叠处），不是把"未找到"重新包装。

## 构建期缺陷修复（如实记录）

1. `import Covering` 失败（`unknown module prefix`）→ lakefile `globs` 显式纳入三模块。
2. `Nat.Prime.eq_one_or_self_of_dvd` 实参顺序错误（除数为显式第二参）→ 查本地 Mathlib 源码（`.lake/packages/mathlib`）核对签名后改为 `eq_one_or_self_of_dvd hp m hd`。

## 复跑方式

```bash
cp proof/* <scratch>/ && cd <scratch>
lake build                                  # 期望：Build completed successfully（1313 jobs）
lake env lean ProofPlan.lean                # 期望：退出码 0
lake env lean Judge.lean                    # 期望：退出码 0
lake env lean AxCheck.lean                  # 期望：前三行无 sorryAx
cd submission/stage_4
python count_sorries.py                     # 期望：unmarked_sorry: 0
python check_deps.py                        # 期望：7/7 PASS
```
