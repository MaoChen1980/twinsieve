# 轮报 #96：矩映射核反例 **P244**（Referee 新定理）+ 正则化逃逸律 **P245**（已证）；headline「Problem 2.5 闭合」被否决——**Problem 2.5 保持开放**

**日期**：2026-12-26　**执行**：Prover（纯理论轮）+ 独立 Referee（fresh context 盲审；裁定 **REJECT**）+ Writer（按实际裁决落稿入库）。**攻击设计**：用户直接指令的定向攻击——指定对 round42-delta §2.3(b)（= 层级论文 Problem 2.5「超多项式衰减无穷矩级数」开放残余）做闭合尝试，并点名 Carlson / Phragmén–Lindelöf / Müntz–Szász 三条锚与「截断正则化 + 条件/稳健性 landscape」两条 Action。
**裁决**：**REJECT on the headline（Theorem A）**——Prover 声称「Problem 2.5 已闭合、答案 NO」，Referee 证伪其证明（**约定混用**：有界性半平面与零点集分居两侧，无任何口径能同时成立），并进一步**证伪其推论 A.3**（给出显式反例——此反例本身是本轮的持久产出，登记为 **P244，已证**）。**台账新增 P244（已证，Referee 发现的矩映射核反例）与 P245（已证，截断正则化逃逸律打包 + Step-1 归约 + 修复版引理 A.1/A.2）；P244/P245 均不闭合 Problem 2.5**——层级论文 §2.5 一字不改、保持开放，仅按本轮事实加日期附记。

## Stage 1：headline 与死因（约定混用 autopsy）

Prover headline（原文保留于 `tmp/round96/proof.md`，已标 withdrawn）：「Problem 2.5 = round42 §2.3(b) 闭合，答案 NO——任何矩级数经典收敛的解自动 ℓ¹，而 ℓ¹ 不可能（Theorem A）」。机制声称：ℓ¹ 给 $F(z)=\sum_ka_kk^z$ 在**左**半平面的有界性，约束零点 $-2,-3,-4,\dots$ 落在同一半平面，Blaschke 和发散 ⟹ $F\equiv0$，与 $F(-1)=1$ 矛盾。

Referee 死因判定（audit §3，fatal）：**约束的指标是正的**。层级问题 (2.3) 要求 $\sum_ka_kk^{\,n}=\delta_{n,1}$ 对**正整数** $n\ge1$。两种读法各塌一半：

| | 口径 ①：$F(z)=\sum_ka_kk^{z}$（proof.md §0 原文口径） | 口径 ②：$D(s)=\sum_ka_kk^{-s}$ |
|---|---|---|
| 约束落点 | $F(n)=\delta_{n,1}$ 落在 $+1,+2,+3,\dots$（**右**侧，有界域外） | $D(-n)=\delta_{n,1}$ ✓（零点 $-2,-3,\dots$ 存在） |
| ℓ¹ 界给哪里 | $\|F(z)\|\le\sum\|a_k\|$ 在 $\{\operatorname{Re}z<0\}$ ✓（Step 2 成立） | $\|D(s)\|\le\sum\|a_k\|k^{-\operatorname{Re}s}$ 一致只在 $\{\operatorname{Re}s\ge0\}$；左半平面 $\sum\|a_k\|k^{\|\sigma\|}$ 无界（超多项式类至多条带界 $M(R)$ 随 $R$ 增长） |
| Step 3（零点） | **假**——约束对 $F(-n)$ 什么都不说 | ✓ |
| 合取 | **两种口径不能同时取**：有界性半平面与约束零点集分居两侧 | 同左 |

故证明只是把两种口径各取所需拼出的**符号翻转嵌合体**：以「(i) $\sum a_kk^2$ 收敛 ⟹ ℓ¹（Step 1 ✓）**且** (ii) **负**矩约束 $\sum_ka_kk^{-n}=\delta_{n,1}$（$n\ge1$）」为前提才能跑通——Theorem A′（audit §3，真定理）：不存在满足 (i)+(ii) 的 $(a_k)$；但**没有任何版本的 Problem 2.5 施加 (ii)**。附带缺陷（嵌合体内也成立）：Step 4 的「恒等定理延拓到全平面」无根据且不必要。另：$1/\Gamma(s+2)$ 全整、每条竖带有界、且恰满足 $D(-1)=1$、$D(-n)=0\ (n\ge2)$——**零点模式本身可被整函数实现**，故任何「半平面/条带有界唯一性」路线永远封不死超多项式问题；有效证明必须动用 Dirichlet 系数结构（$\sigma\to+\infty$ 系数唯一性），round-96 从未触及。

## Stage 2：P244（Referee 新定理；已证）——矩映射在 ℓ¹/快速衰减类上**不单射**

> **P244（矩映射核反例；已证——Referee 独立发现）**：矩映射 $T:(a_k)\mapsto(\sum_ka_kk^n)_{n\ge1}$ 限制在 $\ell^1$（甚至快速衰减类 $s$）上**不是单射**：取 $Q(w)=\exp\bigl(-(1-w)^{-1/2}\bigr)=\sum_{k\ge0}q_kw^k$ 的 Taylor 系数 $c_k:=q_k\ (k\ge1)$，则 (i) $c\not\equiv0$（$q_1=Q'(0)=-e^{-1}/2\ne0$）；(ii) $c$ 快速衰减（$\sum_k\|q_k\|k^R<\infty\ \forall R\ge0$，故 $c\in\ell^1$）；(iii) $\sum_{k\ge1}c_kk^n=0$ 对**一切** $n\ge1$，且每个级数**绝对收敛**。故齐次矩系统有非平凡的快速衰减核；Corollary A.3（ℓ¹ 单射）与 round-96 的非满射论证坍塌。

**证明骨架**（audit §4，逐条初等）：① $Q$ 在 $|w|<1$ 全纯（$1-w$ 落在 $\{\operatorname{Re}>0\}$，$z^{-1/2}$ 在其上全纯）、$|Q|<1$、连续延拓到闭圆盘且 $Q(1)=0$；② 边界函数 $C^\infty$ 且在 $\theta=0$ 处**平坦**：$\operatorname{Re}(1-e^{i\theta})^{-1/2}=(2\sin\frac\theta2)^{-1/2}\cos(\frac\theta4-\frac\pi4)$，$\cos(\frac\theta4-\frac\pi4)\ge\frac{\sqrt2}2$，故 $\|Q(e^{i\theta})\|\le\exp(-\tfrac{\sqrt2}2(2\sin\frac\theta2)^{-1/2})$ 快于任意幂衰减 ⟹ $q\in s$；③ 径向平坦：每个 $(w\partial_w)^nQ$ 是有限和 $\sum_j C_j(1-w)^{-m_j}Q$，指数吃掉一切幂 ⟹ $(w\partial_w)^nQ(r)\to0\ (r\to1^-)$；④ 恰等式 $(w\partial_w)^nQ(r)=\sum_{k\ge0}q_kk^nr^k$ 且 $\sum q_kk^nw^k$ 在 $|w|\le1$ 一致收敛（Weierstrass，由 ②），令 $r\to1^-$ 得 $\sum_{k\ge0}q_kk^n=0$ 对一切 $n\ge0$。

**Referee 数值验证**（`python -I` 复跑；Writer 本轮独立复现同值）：$q_1=-0.18393972058572117=-e^{-1}/2$ 精确；$(w\partial_w)^nQ(r)$ 于 $r=1-10^{-4}$：$-1.86\cdot10^{-38},\ 9.0\cdot10^{-33},\ -4.2\cdot10^{-27},\ 1.9\cdot10^{-21}$（$n=1..4$，平坦）；部分和 $\sum_{k\le1200}q_kk^nr^k$（$r=0.9$）与闭形 $(-0.602355,\ -0.162486)$ 六位吻合。

**后果**：P244 证伪 round-96 的 Corollary A.3（两个变体）、Prop 3c.2 的单射半边与 Prop 3d.3（核元素满足 $n\ge2$ 齐次子系统且 $c\not\equiv0$）；**Problem 2.5 状态不变（开放）但地形重塑**——若任何类中存在形式特解，则可被核元素平移；「矩系统只有零解」一类的论证从此全部失效。

## Stage 3：P245（已证）——存活项打包：Step-1 归约 + 修复版引理 A.1/A.2 + Action-1 逃逸律

> **P245（截断正则化逃逸律 + 归约/引理工具包；已证——Referee 独立复推全部通过）**：对截断解 $a_k^{(N)}=(-1)^{k+1}\binom Nk/k$（$1\le k\le N$）：
> (i) **精确矩剖面**（Prop 2.1）：$g_N(n)=\delta_{n,1}$（$1\le n\le N$）、$g_N(N+1)=(-1)^{N+1}N!$（$N\le8$ 精确验证）；
> (ii) **加权变差**（Prop 2.4）：$V_R(N)=2^N(N/2)^{R-1}(1+o(1))$，精确 **$V_1^{(N)}=2^N-1$**、**$V_2^{(N)}=N\cdot2^{N-1}$**（$R=2$ 比率恒 1、$R=3$ 恒 $1+1/N$，精确 Fractions 复核 $N\le12$）；
> (iii) **指数权逃逸**（Prop 2.5）：$e^{-ck}$ 权使爆率从 $\ln2$ 降到 $\ln(1+e^{-c})>0$——任何有限 $c$ 仍发散（$W_x(N)\sim(1+x)^{N+1}/(Nx)$，$x=e^{-c}$）；
> (iv) **拉伸指数权**（Prop 2.6）：$e^{-c\sqrt k}$ 权逃逸率仍 $\ln2$；
> (v) **普适性**（Prop 2.7）：任何非零非负权 $w$（$w(k_0)>0$ 单坐标论证）都压不住截断族——不存在含截断族的加权 $\ell^1$ 空间；
> (vi) **Γ-归一化平滑**（Props 2.8–2.10）：$x^k\mapsto\ln N+\gamma+\ln x$；$k^{-s}\mapsto(\ln N)^{s+1}/\Gamma(s+2)$；归一化极限 = 常函数 1 的 Dirichlet 级数 = $\delta_{k,1}$——**违反全部所需零点**（极限对象存在但取错）；
> (vii) **Step-1 归约**（audit finding 1 证实存活）：单个矩 $n=2$ 的经典收敛即 ⟹ $(a_k)\in\ell^1$（$c_k=a_kk^2\to0$ 比较论证）；
> (viii) **引理 A.1（Jensen 公式）**：经 audit 两行修复（原文「zero-free + 用基例」的自相矛盾步；修复措辞逐字落入 proof.md）后成立；
> (ix) **引理 A.2（半平面 Blaschke 唯一性）**：真定理、自包含（Cayley 变换 $\varphi(z)=\frac{z+1}{z-1}$、盘式 Blaschke 条件取等发散、两情形证明均正确）——**但对 Problem 2.5 空洞**：没有任何与该问题相联的函数满足其前提（有界域与零点集分居两侧）。登记为**带适用边界的工具**。

证据锚点：`tmp/round96/proof.md`（§1–§2 + 各节 post-audit 标注）+ `tmp/round96/audit.md`（REJECT 全案 + §5 的 Action-1 七节逐项独立复推）+ `tmp/round96/verify_round96.py`（python -I，仅 Fraction，七节全 PASS，Referee 复跑输出与 `verification-output.txt` 逐字节一致）+ 轮报本文件 + 论文附记（detector-resolution-hierarchy.md §2 Postscript）。

## Stage 4：源记录更正（两条作者误归 + v1/v3 标注）

- **arXiv:2108.12846（Carlson 精化）**：原记录误署「M. Mitkovski, A. Poltoratski」；实际**Armen Vagharshakyan 单作者**（abs 页 v1 + e-print `\author` 块）。已按 audit 精确替换行改 `tmp/round96/sources/carlson-theorem.md`。注记本体（literal 二分形式被 $e^{z^2}\sin(\pi z)$ 证伪、必须带增长类阅读）经 audit 核验**准确且保留**；该文件尾部对已被否决的 round-96 主结果的指涉已加更正句。
- **arXiv:2502.13282（Phragmén–Lindelöf note）**：原记录误署「A. Fiori, N. Gafni, A. Simoni」；实际 **Andrew Fiori 单作者（v1–v3）**（abs 页 v1/v3 + raw `main.tex` 72 行 `\author[A. Fiori]{Andrew Fiori}`）；**实抓 e-print 是 v3（2026-01-06；raw 文件日期 2026-01-07）非 v1**；未核实的「published J. Number Theory / ScienceDirect S0022247X26000168」句**删除**。已按 audit 精确替换行改 `tmp/round96/sources/phragmen-lindelof.md`。
- Müntz 锚（arXiv:0710.3570，J. M. Almira）署名正确，无更正。

## Stage 5：独立 Referee 审计（REJECT；验证面清单）

Referee（fresh context）独立验证：verify 脚本 `python -I` 复跑（与 verification-output.txt 逐字节一致；全 Fraction 零浮点，七节 PASS）；三个 arXiv id 全部重抓并 diff raw e-print LaTeX 对引文（逐字精确）；Step-1 归约手工复推（✓，只用 bedrock）；引理 A.1/A.2 逐行复推（A.1 一行缺口 → 两行修复；A.2 全对但空洞）；Step 2/3 约定混用判定（fatal）；$1/\Gamma(s+2)$ 反例（零点模式可实现性）；**P244 反例全链条**（解析 + 数值平坦性 $10^{-38}$ + Writer 本轮独立复现同值）；Action 1 全部七节独立精确复推（$V_1=2^N-1$、$V_2=N2^{N-1}$、$E[X^2]=N(N+1)/4$、$V_0$ 恒等式、$e^{-ck}$ 率的 Laplace 端点论证、$e^{-c\sqrt k}$ 的中心项下界 + Chernoff 上界、Prop 2.7 类恰如所述、Prop 2.8 恒等式、Prop 2.9/2.10 Γ-积分与 $\sigma\to+\infty$ 唯一性）；Action 2a Carlson 注记核验（machinery/定理编号/行号全对；仅文件头作者错）；2b/2c/2d 逐命题判定（存活/坍塌清单见 Stage 6）；Abel 残余表述精确且不可达（✓ 保持开放）；范围诚实性（无孪生内容 ✓——超claim 只在 headline 本身 + 假推论）。

## Stage 6：存活/坍塌清单（Writer 落稿依据）

**存活（入 P245 或保留在 proof.md 标注态）**：Step-1 归约；引理 A.1（修复后）；引理 A.2（带适用边界）；Action-1 全部定律（Props 2.1–2.10；只删「与 Theorem A 相符/故无核可存在」框架）；Carlson 注记（3a.1/3a.2）+ 3a.3 降级为条件式；3b.1/3b.2；3c.1（Vandermonde 密度，精确值 $1,2,12,288,34560,24\,883\,200$）；3d.1/3d.2（$\sum_ka_kp(k)=p'(0)+\lambda p(0)$，单自由参数 $\lambda=F(0)$）；§4 机械验证。
**坍塌（随 A，撤回）**：Theorem A（对本题）；Corollary A.3（**假**——P244）；Corollary A.4（无支持）；Prop 3c.2（单射半边假 + 闭合半边引 A）；Prop 3d.3（P244 直接反例）；Prop 3b.3 的收尾步；§1 的 Remark/「sharpness」段；Action-1 verdict 段的「故无解核可存在」推断。

## Stage 7：限定（每处稿件必带）

1. **Problem 2.5 保持开放**：本轮 REJECT 后层级论文 §2.5 一字未改（Prop 2.4、Vandermonde/截断注记、「we record that the problem is open」句全部仍正确）；论文只加**日期附记（Postscript to §2）**，不标 closed、不引 Theorem A。
2. **P244 不闭合任何问题**：它是**负结果/结构发现**（齐次系统有快速衰减核）；「核可否用于构造真解」是**新登记的开放问题**。
3. **P245 是截断族的逃逸律**：它否定「正则化极限直接给出解核」的路线族，不否定其它构造路线；Γ-归一化极限 = $\delta_{k,1}$（违反零点）是精确陈述，非「无极限」。
4. **Theorem A′（嵌合体，负矩系统无解）为真但与 Problem 2.5 无关**：任何未来引用必须带此免责句。
5. 引理 A.2 的适用边界：**没有**与 Problem 2.5 相联的函数满足其前提；不得再被当作本题的封锁工具引用。
6. **零孪生内容**：本轮纯复分析/泛函观点，不触碰筛法、不证明也不证伪孪生素数猜想，不改进任何 $H_1$ 上界。
7. 本轮为**轮内否决**：headline 未进入任何 docs/ 已证记录，故无 §10.3 C-条目；一切以轮报 + 台账 P244/P245 行 + proof.md 横幅留痕。

## Stage 8：下一轮接口（#97+）

1. **核平移可解性问题（P244 的接口）**：在哪个函数类中存在形式特解，使核平移产生真解？（Abel 变体首选：$A(t)=\sum_ka_kt^k$ 于 $[0,1)$、$(t\partial_t)^nA(t)\to\delta_{n,1}$；Referee 边界-jet 形式 = $G(w)=\sum a_kw^k$ 在 $w=1$ 的形式 Taylor 级 = $\lambda+\log w$、$G$ 属 Wiener 代数、$G(0)=0$。）任何有效证明必须动用 Dirichlet 系数结构（$\sigma\to+\infty$ 唯一性），半平面/条带有界唯一性路线已被 $1/\Gamma(s+2)$ 永久封死。
2. **核的结构**：P244 核（$Q(w)=\exp(-(1-w)^{-1/2})$ 的系数张成的平移轨道）在 Wiener 代数/快速衰减类中的完整刻画——是否生成整个核？与经典 moment problem（Stieltjes/Hamburger 矩唯一性的 Krein 界）的关系待枚举。
3. **登记**：P244/P245 归入层级论文 Problem 2.5 的地形描述（detector 线）；覆盖图 detector 行已更新。

## Stage 9：入库清单

- Prover 稿：`tmp/round96/proof.md`（**顶部 REJECTED 横幅** + 引理 A.1 两行修复逐字落入 + 全节存活/坍塌标注 + §5 判定表改为实际裁决）+ `summary.md`（重写为实际结果）。
- 独立 Referee 审计：`tmp/round96/audit.md`（**REJECT**；约定混用 autopsy、P244 反例、存活清单、两处作者误归的精确替换行）。
- 机械核验：`tmp/round96/verify_round96.py` + `verification-output.txt`（python -I，Fractions，七节 PASS；Referee 复跑逐字节一致）。
- 锚点记录：`tmp/round96/sources/`（3 份：carlson-theorem / phragmen-lindelof / muntz-szasz；**两处作者误归已更正**、PL 标 v3、未核实发表句删除）；raw 附件在 `tmp/round96/raw/`（本轮不随 commit 入库，路径已在记录中留痕）。
- 台账：REPORT.md §9.1 新增 **P244、P245** 两行（计数 280 → **282**：§0、§9 导语、§9.1 标题同步；已证 215 → **217**）。
- 论文：`docs/papers/detector-resolution-hierarchy.md` §2 末加**日期附记（Postscript to §2, 2026-12-26）**；Status 行加日期注；**§2 问题陈述本体一字不改、不标 closed**。
- README：#96 bullet（诚实 REJECT 叙事）+ 台账表行 + 计数（280 → 282；已证 215 → 217）。
- 覆盖图：`docs/LEDGER-COVERAGE-MAP.md` detector 行更新（P244/P245 + round-96 事件注记）。
