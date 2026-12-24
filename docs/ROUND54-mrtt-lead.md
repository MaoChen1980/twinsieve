# 轮报 #54：MRTT 短区间一致性线索的实抓修正与 P196 输入价值裁定（组 P：P208）

**日期**：2026-12-24　**执行**：Prover（主会话）+ **Referee #9（全新上下文：2411.05770 全文核对 + P196 状态裁定）**
**定位**：用户线索三声称「Matomäki–Radziwiłł–Tao–Teräväinen 体系：排除极少数二进尺度后，`h ≤ (log x)^A` 有统一幂次节省」，引 arXiv:2610.34912。本轮实抓发现**两处错误 + 一个高价值新锚点**，并裁定其对 P196（实位局域化桥的二阶矩缺口）的输入价值。**零数值计算**。

## 1. 实抓事实（arXiv API + abs 页，2026-12-24）

### 1.1 引文证伪
- **arXiv:2610.34912 = Wang–Yang, "Dynamical Chowla conjecture for polynomials of several variables"**（abs 页实抓）：Bergelson–Richter 动力 Chowla 的多变量推广（Birch 秩条件），**与短区间一致性无关**——线索三的引文**指错论文**。

### 1.2 真实文献（两条路由实抓）
- **arXiv:2411.05770（MRSTT：Matomäki–Radziwiłł–Shao–Tao–Teräväinen，105 页，referee comments incorporated，to appear in Invent. Math.）**：*Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*。摘要逐字要点：
  - 对 **Λ**（`X^{1/3+ε} ≤ H ≤ X`）与 **d_k**（`X^ε ≤ H ≤ X`），在 **almost all `x ∈ [X, 2X]`** 上证明对 nilsequence `F(g(n)Γ)`（`g ∈ Poly(Z → G)`）的相关估计 + 短区间 Gowers 范数 `‖Λ−Λ^#‖_{U^s}`、`‖d_k−d_k^#‖_{U^s}` 对任意固定 s 渐近小；
  - **摘要句**：Hardy–Littlewood 猜想与 divisor correlation conjecture "with a short average over one variable"；**编号结果为 Theorem 1.5（Λ 型，`X^{1/3+ε} ≤ H ≤ X^{1−ε}`）与 Theorem 1.6（除子型，`X^ε ≤ H ≤ X^{1−ε}`）**（Referee #9 修正：非 Corollary；误差为 **o(主项) 非幂节省**；**无条件**——陈述无任何假设；Thm 1.6 主项排印缺因子 X，按量纲应为 `X(log X)^{kℓ−ℓ}`）；
  - 方法：nilsequence 的 **contagion lemma** 型 II 估计 + 近似函数方程放大（扩展 Walsh 的 Fourier 均匀性路线）；
  - **摘要无 "exceptional scales" / "排除二进尺度" 字样**——"almost all" 限定在变量 x（`[X,2X]` 内几乎处处），**不是**排除 H 的尺度集。
- **arXiv:2610.09567（Matomäki–Pandey–Pliego–Teräväinen–Wang，2026-10-07）**：*Higher order uniformity of the primes and cancellation of the Möbius function in shorter intervals*。摘要要点：
  - **Λ − Λ^# 的 Gowers 均匀性在所有长度 `X^{3/5+ε}` 短区间**（改进 5/8）；**Möbius 消可在所有区间 `[X, X+X^{19/35+ε}]`**（改进 11/20）——**Theorem 1.4 逐字（Referee #9 全文核对）**：`|Σ_{X<n≤X+H} μ(n)| ≪_ε H/log^{1/3−ε} X`（`X^{19/35+ε} ≤ H ≤ X`）——**一阶矩消可、非二点相关**（全文 "Chowla" 0 次；与 P196 二点目标不同层）；
  - 方法：短区间三线性和 + 三个 Dirichlet 多项式均值 + **Guth–Maynard 大值估计** + Heath–Brown–Iwaniec 型 I/II（`X^{19/35+ε}`）+ Baker–Harman–Pintz 平行四边形型（`X^{3/5+ε}`）。

### 1.3 线索三的修正结论
| 线索三原述 | 实抓后 |
|---|---|
| 引 arXiv:2610.34912 | **错**——该文 = Wang–Yang 多变量动力 Chowla |
| 「排除极少数二进尺度后统一幂次节省」 | **措辞错**——真实结构是 ① almost all `x ∈ [X,2X]`（2411.05770）或 ② **所有**长度 `X^θ` 区间（2610.09567），**无**"排除 H 尺度"机制 |
| MRTT 体系存在且强 | **对**——真身 = 2411.05770（to appear Invent. Math.）+ 2610.09567（2026） |

## 2. 对 P196 的输入价值裁定（本核心问题，交 Referee #9 全文核对）

**P196 现状**（#47，Referee #2 裁决）：Λ 目标被阻塞（权重边界）；**除子型版本 = 开放构造候选**——「`Σ_{n∈[x,x+H]} d(n)d(n+g)` 固定 g、几乎处处 x 的主项」三路检索零命中（最接近的 MRT 2019 是移位平均、方向正交）；两层需求规格 = MR 一阶矩 + 二阶矩/方差层。

**2411.05770 的潜在冲击**：其推论含 "divisor correlation conjecture with a short average over one variable"——**若该"短平均"正是对起点 x 的短区间平均（即固定 g、几乎处处 x 的短区间除子相关），则 P196 的除子型"开放构造候选"已被此文覆盖（方法不同：nilsequence 均匀性路线，非 MR 方差路线）**，P196.1 应从"开放构造"改判为"文献已含（待全文确认陈述精确口径）"。

**Referee #9 裁定（已返回，全部采纳）——P196.1 维持开放（不覆盖）**：

**核心裁定：2411.05770 Theorem 1.6 不覆盖 P196，两重转置正交**（三路交叉实抓：arXiv HTML v2 + PDF + ar5iv，全文存 tmp/ref9/）：
- **精确出处**：Theorem 1.6 (Divisor correlation conjecture with one averaging variable)，§1.3 Applications（PDF 第 9–10 页）。陈述逐字：`Σ_{n≤X} d_k(n)d_k(n+h)⋯d_k(n+(ℓ−1)h) = (C(h,k,ℓ)/((k−1)!)^ℓ + o(1))·(log X)^{kℓ−ℓ}`（**排印注**：HTML/PDF v2 主项均缺因子 X，按量纲与 Theorem 1.5 对照应为 `X(log X)^{kℓ−ℓ}`——逐字引用时须注明），对 `[1,H]` 中**密度 1−o(1) 的移位 h** 成立，`X^ε ≤ H ≤ X^{1−ε}`。
- **转置一（平均变量反了）**：Thm 1.6 平均的是**移位 h**（密度一子集）；P196 要**固定 g、平均起点 x**（a.e. x ∈ [X,2X]）。
- **转置二（求和区间反了）**：Thm 1.6 求和跑**全程 [1,X]**（公式中根本没有起点 x）；P196 要**长度 H 的短区间**。
- **逻辑方向（决定性）**：P196 ⟹ 该固定 g 的全程渐近（例外集 o(X) 贡献 o(主项)）⇒ 取密度回到 Thm 1.6 型——**P196 蕴含 Thm 1.6，反向不成立**（全程渐近无局域化信息）。故 Thm 1.6 不可能覆盖 P196。且 k=l=2 的固定-g 全程主项级已知（Deshouillers–Iwaniec，`O(X^{2/3+o(1)})`，MRT 2019 §1）——**P196 的剩余内容恰是"短区间 a.e. x 局域化"本身**，正是两文都不给的。
- **"路线替代 vs 结论已知"分支未触发**：2411.05770 并未给出 P196 结论，两层需求规格（MR 一阶矩 + 二阶矩/方差层）**原样维持**；§9.2 不需同步。
- **工具价值（区别于结论覆盖）**：Theorem 1.1(v)/1.3(iii)（`d_k−d_k^♯` 在 a.e. 短区间、`X^ε ≤ H ≤ X^{1−ε}` 的 U^s 除相关，H≥X^ε 可到 θ=0）与 Theorem 1.8（`d_2` 对固定线性相位、a.e. x、幂节省 `HX^{-ε/1000}`）正是 P196 第二层想要的**高均匀性输入**——路线输入 ≠ 结论覆盖；把全程相关计算搬到短区间 a.e. x 是论文未做的新工作（穷举确认无此推论）。
- **新防误引条款（入台账，接续 ROUND47 的 MRT-2019 条款）**：**不得引 2411.05770 Theorem 1.6 为 P196 覆盖**——形态"全程 n × 移位密度一"与 P196"短 n × 固定 g × a.e. x"正交。
- **2610.09567 确认为一阶矩**：Theorem 1.4 逐字 `|Σ_{X<n≤X+H} μ(n)| ≪_ε H/log^{1/3−ε} X`（`X^{19/35+ε} ≤ H ≤ X`）——**一阶矩消可，非二点相关**（全文 "Chowla" 出现 0 次）；与 P196 二点目标、P192-Λ 均**不同层**。
- **引文证伪三重确认**：2610.34912 = Wang–Yang，全文 "short" 0 次、"dyadic" 0 次——ROUND54 §1.1 成立。
- **P208 三条事实层主张全部核实成立 → 可判通过。**

## 3. Referee #9 原始裁决意见（**逐字引用，未编辑**）

**裁决人**：匿名审稿人（Adversarial Referee #9），与作者上下文独立；arXiv HTML v2（3.47 MB）+ PDF（105 页）+ ar5iv **三路交叉实抓**（全文本地存档 tmp/ref9/）；零数值计算。**要点逐字**（完整裁决书见 git 历史该轮提交）：

**2411.05770**：Theorem 1.6（§1.3，PDF 9–10 页）= 全程 `n≤X` 求和 + 对移位 h 取 `[1,H]` 密度一（`X^ε≤H≤X^{1−ε}`）；**两重转置**（平均变量反、求和区间反）⇒ **不覆盖 P196**；**逻辑方向决定性**：P196 ⟹ Thm 1.6（取密度），反向不成立——Thm 1.6 在逻辑上被 P196 蕴含，**不可能覆盖它**；k=l=2 固定-g 全程主项已知（Deshouillers–Iwaniec `O(X^{2/3+o(1)})`）⇒ **P196 剩余内容恰是短区间 a.e. x 局域化本身**。排印缺陷：Thm 1.6 主项缺因子 X（HTML/PDF v2 同缺，按量纲与 Thm 1.5 对照判定）。**路线替代分支未触发**（结论未被给出，两层规格不变）。工具价值：Thm 1.1(v)/1.3(iii)/1.8 是 P196 第二层的候选高均匀性输入（路线输入 ≠ 结论覆盖）。**新防误引条款**：不得引 Thm 1.6 为 P196 覆盖。

**2610.09567**：Theorem 1.4 逐字 = `|Σ μ(n)| ≪_ε H/log^{1/3−ε}X`——**一阶矩**（全文 "Chowla" 0 次），与 P196 二点目标不同层（ROUND54 §2 第 3 问的摘要读法**确认为一阶**）。

**引文证伪**：2610.34912 = Wang–Yang（三重一致），全文 "short"/"dyadic" 各 0 次——§1.1 成立。

**最终裁决**：**P208 = 已证（审计层：三事实全核实）**；**P196.1 维持开放构造候选**（§9.2 不需同步）；ROUND54 按 5 项修正清单修订（§2 落地裁定、§1.2 Theorem 编号与口径、排印注、工具价值段、2610.09567 补 Thm 1.4）。

## 4. 口径声明

- 本轮为**线索核验 + 输入价值裁定**轮（零数值计算）；全部 arXiv 实抓；预印本/期刊状态按 abs 页逐字。
- 不构成猜想的证明或证伪；P196 的 Λ 侧阻塞不受本轮影响。
- 台账：P208（本轮）；P196.1 状态若改判则同步 §9.2。
