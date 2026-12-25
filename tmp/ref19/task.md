# Referee #18 任务书：小 H 轨侦察——把 MRSTT 的 θ=0 d₂ 定量化（提案 B / 轮 #60 第一步）

你是分析型审稿人（Referee #18），任务 = **组件迁移侦察**（不是重证数学、不是新颖性检索）。

## 纪律

- **纯本地文件，禁一切网络工具**（这是已验证的可靠配置）。
- 零数值计算；纯符号分析 + 结构化阅读。
- 读文件用 grep/sed 定位后小段读取，不要整文件倾倒。
- 最终回复 = 侦察报告（中文，结构化）。

## 背景（自包含）

**目标**：把 `‖d₂ − d₂♯‖_{U²(x,x+H]}` 的**定性**小性（MRSTT Thm 1.3(iii)：θ=0，即
H ≥ X^ε，`o(log X)`，例外集 O(X log^{−A}X)）升级为**定量**（`≤ exp(−(log X)^c)` 或
`X^{−c}`，任意 c>0 可能依赖 ε）。

**为什么值钱**：P215 已证 `‖w‖_{U^{2,*}(I)} ≪ ‖w‖_{L⁴(I)}`（C=15/4），故定量 U² 一旦到手，
L\* k=l=2 的**全范围**（X^ε ≤ H ≤ X^{1−ε}）闭合 = P196.1 全闭（配 P212 的 L_mm 与
η=ε/20）。大 H 段（H ≥ X^{1/3+ε}）已由 (S8) 的 X^{−c} 覆盖（P216）；缺口只在
**X^ε ≤ H < X^{1/3+ε}**。

**已知的两块拼图**（Prover 侦察所得，你须复核并接续）：
1. **2610.03707（存档 `tmp/ref11/q.txt`，Teräväainen）**：对 Λ 给出 quasipolynomial
   `‖Λ − Λ̃_w‖_{U^k(X,X+H]} ≤ w^{−a_k} + exp(−(log X)^c)`（H ≥ X^{5/8+ε}）。其自述：
   - 行 69：把 LSS 逆定理塞进 [10]=MRSTT 的论证**不能**直接量化，瓶颈 = nilsequence
     维度追踪 + non-abelian Type II 的弱维度依赖——**本文正是解决这个**（新工具 =
     "efficient non-abelian Type II inverse theorem with explicit dependence on the
     nilsequence dimension"，直接对四变量 corner correlation 用 Leng 等分布定理）；
   - 行 87：「most of the arguments are not specific to von Mangoldt… same methods for
     other arithmetic functions such as the Möbius function… leave details to the
     interested reader」；
   - §4（行 410 起）：为 [10] Sections 5/8 的 Type I / Type I₂ 论证做了**显式维度依赖**版；
   - §5（行 879 起）：function-independent 的 non-abelian Type II 逆定理（Prop 5.2）。
2. **MRSTT（存档 `tmp/ref9/2411pdf.txt` = 2411.05770 Part II；`tmp/ref11/p10.txt` =
   2204.03754 Part I）**：Thm 1.3(iii)（d₂ 的 U^s 小性）的证明（2411pdf 行 7488 起）
   = 「We apply Theorem 1.1(v)」+ Prop 7.3（pseudorandom 逆定理）+ Lemma 7.5(ii)
   （d_k − d_k♯ 的伪随机母函数）+ Prop 7.6（log-free type I）。而 Thm 1.1(v)
   （θ=0 定性 discorrelation vs 有界 nilsequence，`≤ ηH log^{k−1}X`）的**证明本体**在
   Part I/II 的主机器里（Heath-Brown 型分解 + contagion + major arc + 逆定理组装——
   2411pdf 行 7176 起有 (i)-(ii) 的证明，(v) 的证明请定位）。

## 你要交付的东西

**组件迁移矩阵**：把「θ=0、k=2 的 `d₂ − d₂♯` 定量 U²」的证明链拆成组件，逐个分类：

| 代号 | 含义 |
|---|---|
| [Q] | 已定量（给出存档行号/引理号） |
| [D] | 需要维度显式重做，但**模式已存在于 2610.03707**（指出对应节） |
| [N] | 需要全新工作（具体缺什么） |
| [F] | Λ 专属、d₂ 需替换件（d₂ 的替换件是什么——注意 d₂ = 1*1，major arc 是初等双曲线，可能比 Λ 更容易） |

具体步骤：
1. **定位 Thm 1.1(v) 的证明**（2411pdf 或 p10.txt 中 grep "Proof of Theorem 1.1" /
   "(v)" 的证明段），列出其主步骤（分解 → 各 type 的消去 → 逆定理 → 组装）。
2. **逐组件对照** 2610.03707 的 §3–§6（q.txt）：哪些直接可搬（[D]/[Q]）、哪些是 Λ 的
   L-function/特征和机器而 d₂ 不需要（[F]——若 d₂ 不需要反而是**更容易**，写明）、
   哪些真缺（[N]）。
3. **θ 依赖审计**：2610.03707 与 MRSTT 的 H-范围（5/8、1/3、0）各由哪个组件决定？
   要把定量推进到 θ=0，**卡在哪个组件**？（Rem 1.4 点名的三个瓶颈——contagion 维度、
   Type II 长度 X^{exp(−ε^{−2})}、iterated scaling-up——在 d₂ 情形各自对应什么？）
4. **单点检查点**：如果只能证一条引理就让整链定量闭合，那条引理的精确陈述是什么？
5. **可行性裁定**（四选一）：**可迁移**（计划完整、组件全 [Q]/[D]/[F]）/ **部分**
   （列出 [N] 缺口后仍可推进的部分）/ **被阻塞**（具名）/ **开放**。

## 输出格式

侦察报告：① Thm 1.1(v) 证明结构（带存档行号）；② 组件迁移矩阵（表）；③ θ 依赖审计
（哪个组件卡 θ=0）；④ 单点检查点引理陈述；⑤ 四选一裁定 + 对轮 #60 桥梁构造的建议
（先做哪个组件、哪些可并行、哪些应直接放弃）。
