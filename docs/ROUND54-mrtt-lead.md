# 轮报 #54：MRTT 短区间一致性线索的实抓修正与 P196 输入价值裁定（组 P：P208）

**日期**：2026-12-24　**执行**：Prover（主会话）+ **Referee #9（全新上下文：2411.05770 全文核对 + P196 状态裁定）**
**定位**：用户线索三声称「Matomäki–Radziwiłł–Tao–Teräväinen 体系：排除极少数二进尺度后，`h ≤ (log x)^A` 有统一幂次节省」，引 arXiv:2610.34912。本轮实抓发现**两处错误 + 一个高价值新锚点**，并裁定其对 P196（实位局域化桥的二阶矩缺口）的输入价值。**零数值计算**。

## 1. 实抓事实（arXiv API + abs 页，2026-12-24）

### 1.1 引文证伪
- **arXiv:2610.34912 = Wang–Yang, "Dynamical Chowla conjecture for polynomials of several variables"**（abs 页实抓）：Bergelson–Richter 动力 Chowla 的多变量推广（Birch 秩条件），**与短区间一致性无关**——线索三的引文**指错论文**。

### 1.2 真实文献（两条路由实抓）
- **arXiv:2411.05770（MRSTT：Matomäki–Radziwiłł–Shao–Tao–Teräväinen，105 页，referee comments incorporated，to appear in Invent. Math.）**：*Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*。摘要逐字要点：
  - 对 **Λ**（`X^{1/3+ε} ≤ H ≤ X`）与 **d_k**（`X^ε ≤ H ≤ X`），在 **almost all `x ∈ [X, 2X]`** 上证明对 nilsequence `F(g(n)Γ)`（`g ∈ Poly(Z → G)`）的相关估计 + 短区间 Gowers 范数 `‖Λ−Λ^#‖_{U^s}`、`‖d_k−d_k^#‖_{U^s}` 对任意固定 s 渐近小；
  - **推论逐字**：Hardy–Littlewood 猜想与 **divisor correlation conjecture "with a short average over one variable"**；
  - 方法：nilsequence 的 **contagion lemma** 型 II 估计 + 近似函数方程放大（扩展 Walsh 的 Fourier 均匀性路线）；
  - **摘要无 "exceptional scales" / "排除二进尺度" 字样**——"almost all" 限定在变量 x（`[X,2X]` 内几乎处处），**不是**排除 H 的尺度集。
- **arXiv:2610.09567（Matomäki–Pandey–Pliego–Teräväinen–Wang，2026-10-07）**：*Higher order uniformity of the primes and cancellation of the Möbius function in shorter intervals*。摘要要点：
  - **Λ − Λ^# 的 Gowers 均匀性在所有长度 `X^{3/5+ε}` 短区间**（改进 5/8）；**Möbius 消可在所有区间 `[X, X+X^{19/35+ε}]`**（改进 11/20）；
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

**Referee #9 裁定任务**：
1. **全文核对 2411.05770**（HTML/PDF 可抓）：divisor correlation 推论的**精确陈述**——固定 g 还是平均 g？"short average over one variable" 是哪个变量、平均区间多长？是 `Σ_{x<n≤x+H} d(n)d(n+g)` 型还是 `Σ_g` 型？几乎处处 x 的口径？
2. 若覆盖 P196 除子型候选 → 裁定 P196.1 状态改判（文献已含 / 部分覆盖 / 不覆盖）；若不覆盖 → 确认开放候选维持并记录精确缺口。
3. 2610.09567 的 Möbius 全区间消（`X^{19/35+ε}`）对 P192-Λ / P196-Λ 的输入价值：是一阶矩消（`Σ μ` 小）还是二点相关？（摘要读作一阶——若一阶则与 P196 的二点目标不同层，Referee 确认。）
4. 新颖性：P208 本身的"引文证伪 + 结构修正"是审计层事实，不需新颖性检索；但若 P196.1 改判为"文献已含"，须给精确出处（章节/定理号）。

## 3. Referee #9 原始裁决意见（**逐字引用，未编辑**）

<!-- REF9_PENDING -->

## 4. 口径声明

- 本轮为**线索核验 + 输入价值裁定**轮（零数值计算）；全部 arXiv 实抓；预印本/期刊状态按 abs 页逐字。
- 不构成猜想的证明或证伪；P196 的 Λ 侧阻塞不受本轮影响。
- 台账：P208（本轮）；P196.1 状态若改判则同步 §9.2。
