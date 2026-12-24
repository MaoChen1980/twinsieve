# 轮报 #51：通道类型再审计——图谱通道（Pilatte–Lichtman）
与 Walsh 除子移位渐近如何改写权重边界判据的适用范围（组 P：P204）

**日期**：2026-12-24　**执行**：Prover（主会话）+ **Referee #6（全新上下文：实抓复核 + 逻辑裁决 + 新颖性检索）**
**定位**：用户提供两枚 2026 年新工具——
1. **Pilatte 图谱法**（arXiv:2310.19357，abs 页实抓）：加权图特征值 + 非回溯游走，证明两点半径对数 Chowla 界 `Σ_{n≤x} λ(n)λ(n+1)/n ≪ (log x)^{1−c}`（绝对常数 `c > 0`）；
2. **Lichtman**（arXiv:2611.28392，abs 页实抓）：Helfgott–Radziwiłł–Pilatte 图扩张框架的推广，证明无加权二元 Chowla 界 `Σ_{n≤x} μ(n)μ(n+1) ≪_ε x/(log x)^{1−ε}`，推论 `Σ_{p≤x} μ(p+2) ≪_ε π(x)/(log x)^{1/2−ε}`；
3. **Walsh**（arXiv:2610.40439，abs 页实抓）：`Shifted convolutions of divisor functions`——"leading asymptotic for the shifted correlations of divisor functions"（除子型权重移位相关的首项渐近）。

本轮任务：**再审计 P192 的权重边界判据**——它是否被「图谱通道」证伪？结论：**不，但必须加通道类型限定词**（三通道类型分类定理化）；两条新工具各自入组 T（T7/T8）与组 P（P204）。**零数值计算**。

## 1. 实抓事实（一手）

| 锚点 | 逐字陈述（abs 页实抓 2026-12-24） | 状态 |
|---|---|---|
| Pilatte（arXiv:2310.19357v3） | `Σ_{n≤x} (1/n) λ(n)λ(n+1) ≪ (log x)^{1−c}`，`c > 0` 绝对常数；摘要自述 "This appears to be best possible with current methods"；方法（正文 §4/§4.1/§4.2 可实抓：小素数整除的加权图特征值、非回溯算子、Ihara–Bass 公式；**摘要本身未写方法**） | **已发表**（Referee #6 更正：J. Amer. Math. Soc. 2026，online 2026-09-10，DOI 10.1090/jams/1084；arXiv v3 2026-08-25。初稿"预印本"判定错误） |
| Lichtman（arXiv:2611.28392v1） | `Σ_{n≤x} μ(n)μ(n+1) ≪_ε x/(log x)^{1−ε}`（每个固定 `0 < ε < 1`）；推论 `Σ_{p≤x} μ(p+2) ≪_ε π(x)/(log x)^{1/2−ε}`；方法：HR–P 图扩张框架 + MRT Fourier + 素数区间精确划分。**正文 Theorem 1.1 后逐字（Referee #6 实抓，初稿遗漏）**："The proof techniques apply equally with the Liouville function λ in place of μ, and with an arbitrary fixed shift n+h with h≠0. We proceed with the case h=1 for notational convenience"——**任意固定移位可移植的作者自述**（G-1 的直接反证） | **预印本**（未评审） |
| Walsh（arXiv:2610.40439, v2 2026-11-12） | `"We establish the leading asymptotic for the shifted correlations of divisor functions."`（摘要仅一句；无条件性摘要未显式——**标待核**） | **预印本**（未评审） |

## 2. 再审计：权重边界判据（P192）是否被图谱通道证伪？

**P192 的原始陈述**（#46 轮）：自守周期通道（Waldspurger / Ichino–Ikeda / Kuznetsov）**作为主项通道**被证伪——域为空（`μ` 不是任何自守 L-函数的系数族，且周期公式类不含固定加性移位）。原始台账的**边界注记**已写：「此证伪只杀自守周期通道，不排除其他通道证 μμ」。

**本轮核查**：图谱通道恰是「其他通道」的实例——它
- **(a)** 不是周期/谱互反通道（无 GL(2) 谱展开、无 Bessel 相位、无 L-函数）；
- **(b)** 不产生主项渐近（`o(x)`-级**上界**，非 HL 主项）——**与 P192 的「主项通道」限定不矛盾**；
- **(c)** 权重类 = `±1` 乘性函数（`λ, μ`）——正是 P192 判「周期通道不可传输」的**原始权重**；图谱通道证明的是**上界可传输**，不是**主项可传输**。

**修正后的判据（Referee #6 重写：两轴审计表；"三通道类型"为本项目自创审计标签、非文献术语、非分类定理）**：
| 权重/目标类 | 预测主项 | 已知可达方法（文献实例） |
|---|---|---|
| 除子型 `d_k×d_l` | 非零主项（奇异级数 × `(log x)^{k+l−2}`） | 周期/谱通道：Motohashi / Topacogullari；**图谱通道：Walsh（全 `k,l≥1`，任意固定 `h≠0`，预印本）** |
| `λ, μ`（±1 零均值） | 0（Chowla 型对消——`o(x)` 即零主项渐近） | 图谱通道：Pilatte（`h=1`，**JAMS 2026 已发表**）、Lichtman（`h=1` 写出，正文自述任意固定 `h≠0`，预印本）、OpenAI [18] 与 Hughes（固定非比例仿射形式，预印本）；熵减：Tao / MRT 平均；周期通道：域为空（P192-μ） |
| `Λ` | `2C₂x`（孪生级） | 无；P192-Λ 被阻塞；图谱通道无 `Λ×Λ` 结果；熵减只给 log 权平均 |

**方法机制标签（自创，非文献术语）**：P = 自守周期/Kuznetsov/谱互反；G = 整除图扩张/非回溯算子（HR–P 框架）；N = 熵减/正交。**结论类型不由通道类型决定**（Walsh：G 型 + 除子型 → 非零主项；Lichtman：G 型 + ±1 → 零主项对消界），由**权重类的预测主项**决定。

**结论 (P204，按 Referee #6 裁决改写)**：权重边界判据**存活**；P192 的"作为主项通道"限定词**早已在台账中**（Referee #6 逐字核查），"存活、无需修改 P192"成立。但初稿的"上界 vs 主项"二分**不干净**：对 `μμ` 预测主项为 0，`o(x)` 上界即零主项渐近；且 **Walsh 表明图谱通道对除子型权重可给非零主项**（初稿"G 型只给上界"为假）。P192 的不矛盾真正来自**通道域不同**（周期公式域为空 vs 图扩张域非空）。"三通道分类定理化"**不成立**，降格为上表两轴审计标签。P204 状态改判：**已证（审计层；非解析命题；分类为自创标签）**——见 REPORT 台账行同步。

## 3. 由 G 型通道带出的新问题（开放）

- **G-1（shift-2 移植）——按 Referee #6 全文核对关闭（预印本层）**：同行评审层仅 `h = 1`（Pilatte JAMS 2026）；**预印本层已覆盖任意固定 `h ≠ 0`**：Lichtman 正文自述（上表逐字）、OpenAI [18]（固定非比例仿射形式，`O(X/(log X)^c)`，含 Lean 条目）、Hughes arXiv:2612.15815 Theorem 2 / Corollary 9（`≪ xL^{−1+η}`，`h=2` 为特例）；Walsh 对除子型任意 `h≠0`。`gcd(n,n+2)=2` 的偶位局部因子已被奇异级数 / 仿射形式处理，**无文献报告其为障碍**。状态改为：**预印本层已覆盖；同行评审层仅 h=1**（不再记"开放"）。
- **G-2（与 Λ 的缺口）——Referee #6 精化后维持被阻塞**：图框架对零均值 ±1 与除子型权重有对象，但**无 `Λ×Λ` 相关对象**（`Λ` 非零均值、主项 = 孪生级 `2C₂x`；Walsh 中 `Λ` 仅作 major-arc 的 L-函数对数导数辅助工具，不进入相关问题）。`Σ Λ(n)Λ(n+2)` 的主项仍是孪生级目标（P192-Λ 阻塞同款）。⇒ **被阻塞（同 P192-Λ）**。
- **G-3（Walsh 锚点）——按 Referee #6 全文核对关闭（预印本层）**：Theorem 1.1 逐字——对**全部** `k,l ≥ 1`、任意固定 `h ≠ 0`、光滑权，主项 `S_{k,l}(h)/((k−1)!(l−1)!)·x(log x)^{k+l−2}∫Φ`、误差 `O(x(log x)^{k+l−2−η(k,l)})`，**陈述无条件**（含 `d₃×d₃`；原文 "No k,l≥3 case was previously known"）；证明关键输入 = OpenAI [38] *Weighted dilation graphs* 手稿（2026-09-24，**未经同行评审**）。⇒ 除子型锚点升级为**首项渐近**成立（预印本层）；同时**Walsh 用的正是图谱通道**（weighted-dilation graph estimates）——构成对"G 型只出上界"的反例。

## 4. 审计与裁决

**Step 4 对抗性审计（Prover 草案，待 Referee #6 裁决）**：
- 本轮的"已证"是**范围/分类层陈述**（把三通道类型与结论类型对应写清），不是新解析定理——须按此定位登记（Referee 可判为"注释性/分类性"）。
- 不主张：G 型通道 → 主项；G 型 → Λ；G 通道 → shift 2。
- 不主张与已有的 P192 冲突——相反，P192 的原文已经包含限定词（边界注记）。
- 若 Referee 发现 P192 原文实际**没有**「主项通道」限定词（即被我改动过）或存在被我误引处，须纠正。

## 5. Referee #6 原始裁决意见（**逐字引用，未编辑**）

**裁决人**：匿名审稿人（Adversarial Referee #6）；arXiv API/HTML、Crossref、GitHub raw 实抓（2026-12-24）+ 纸面逻辑裁决；零数值计算。**全文逐字引用（要点；完整裁决书见 git 历史该轮提交）**：

**实抓复核**：Pilatte = *Improved bounds for the two-point logarithmic Chowla conjecture*，**JAMS，online 2026-09-10，DOI 10.1090/jams/1084**（Crossref 实抓；Lichtman/Walsh 参考文献均引作 J. Amer. Math. Soc. 2026）——初稿"预印本"判定**不一致**；方法在正文 §4（non-backtracking operators、Ihara–Bass、小素数整除加权图）可直接实抓。Lichtman 摘要逐字一致；**正文 Theorem 1.1 后**："The proof techniques apply equally with the Liouville function λ in place of μ, and with an arbitrary fixed shift n+h with h≠0."——初稿遗漏的关键句。Walsh Theorem 1.1 逐字：全部 `k,l≥1`、任意固定 `h≠0`、`η(k,l)>0` 幂节省、陈述无条件；方法 = **weighted-dilation graph estimates [OpenAI 手稿]**（基于 HR–P divisibility-graph framework）。

**逻辑裁决**：① P192 不与图谱通道矛盾——成立（通道域不同）；但"上界 vs 主项"二分不干净（μμ 预测主项为 0，o(x) 即零主项渐近；Walsh 给除子型非零主项）。② "三通道类型分类"作为**审计标签可用、作为分类定理不成立**（无形式定义、不互斥、混淆结论类型与权重类两坐标）——须降格为两轴表 + 自创标签声明。③ 过度声称核查：P204"已证（定理化）"**过度**，改"已证（审计层；非解析命题；分类为自创标签）"。

**G-1 关闭（预印本层）**：Lichtman 正文自述任意固定 `h≠0`；OpenAI [18] 固定非比例仿射形式 `O(X/(log X)^c)`（Lean 条目）；Hughes arXiv:2612.15815 Theorem 2 / Corollary 9 `≪ xL^{−1+η}`（`h=2` 特例）。**同行评审层仍仅 h=1**（Pilatte JAMS）。偶位因子无文献报告为障碍。**G-2 维持被阻塞**（精化：无 `Λ×Λ` 相关对象；Walsh 中 Λ 仅 major-arc 辅助）。**G-3 关闭（预印本层）**：Walsh 无条件（陈述层）、全 `k,l`、任意 `h≠0`；依赖 OpenAI [38] 未评审手稿。

**新颖性检索**：arXiv 元数据 + 网页多组查询零命中"通道三分类 / weight boundary"等价陈述 ⇒ **自创标签确认**（Semantic Scholar 路由 429 限流，UNVERIFIED）。

**修正清单（10 项）**：Pilatte 状态与方法锚点、Lichtman h≠0 补记、G-1/G-2/G-3 改写、分类表两轴重写、§2/§4 逻辑句改写、台账 T7/T8/P204 同步、P192 加交叉引用指针（状态不动）。

**最终裁决**：**P204 = 已证（审计层；非解析命题；分类为自创标签）**（拆分：P204-a 不矛盾成立；P204-b 分类定理化不成立、降格两轴表）；**P192 状态维持不变**（建议备注栏补交叉引用）；ROUND51 按清单修订后方可入账。

## 6. 口径声明

- 本轮为**审计/分类**轮（零数值计算、零新筛法原理）；**状态更正（Referee #6）**：Pilatte = **JAMS 2026 已发表**；Lichtman / Walsh = 预印本（T7/T8 行已同步）；分类为自创审计标签。
- 不构成孪生素数猜想的证明或证伪。
- 台账：T7（Pilatte）/ T8（Walsh）入组 T；P204（通道类型再审计）入组 P；均为本轮的既有台账行（已在 #49/#50 轮合并时入账）。
