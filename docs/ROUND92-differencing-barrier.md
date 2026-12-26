# 轮报 #92：差分屏障（P239）与 P237 盒式 L¹ 的切片局限（P240）——全局尺寸型渐近到窗口陈述的精确传输障碍

**日期**：2026-12-26　**执行**：Prover（纯理论轮）+ 独立 Referee（裁定 **ACCEPT WITH CORRECTIONS**：C-1/C-2/C-3 强制 + C-4/C-5/C-6 小修，全部落稿）+ Writer（落稿入库）
**定位**：不是新突破，不恢复 P228，不证明孪生。本轮的动机正是 **P228 恢复所缺的那个对象**：round 89 遗留的非形式论断——「全局二元加性除子渐近（最优误差 \(O(X^{2/3+\varepsilon})\)，DI82a 经 Drappeau Theorem B）做差分换窗后，对 PSW 范围主项 \(H(\log X)^2\) 差两个 \(X\) 的幂」——本轮把它升格为**已证的屏障命题**，并给出精确形态：缺口 = 一个 \(X\)-指数 \(1/6+\varepsilon-\delta\) 外加 \((\log X)^2\) 因子（**C-5 勘误**：旧语「差两个幂」定量误导，δ=1/8、ε=1/50 时缺口仅 \(37/600\approx1/16\) 个指数）。屏障的含义：**以全局尺寸信息为全部前提的任何推断，都不可能产生 PSW 范围的逐点窗口陈述**——缺的输入是窗尺度色散，不可由全局公式的更聪明读法替代。

## Stage 1：命题（台账形式）

> **P239（差分屏障：全局尺寸型渐近的局域化不可能性；已证）**。设固定 \(g\ge1\) 的全局渐近仅以**尺寸型假设**给出：\(|A_g(t)-M_g(t)|\le E(t)\)（\(E\) 非降，\(t\in[X_0,3X]\)），其中 \(A_g(t)=\sum_{n\le t}d_2(n)d_2(n+g)\)、\(R:=A_g-M_g\)、\(S(x,g)=\sum_{x<n\le x+H}d_2(n)d_2(n+g)\)、\(m_g(x)=M_g(x+H)-M_g(x)\)。则：
>
> (i) **精确恒等式** \(S(x,g)-m_g(x)=R(x+H)-R(x)\)（对一切实 \(x\)；无边界修正）。
> (ii) **一致转移** \(\sup_{x\in(X,2X]}|S-m_g|\le E(2X)+E(2X+H)\le 2E(3X)\)（粗界仅常数因子浪费：\(H=X\) 时 \(2E(3X)/B^*=1.134\)，无指数损失）。
> (iii) **达界 / no-go（抽象假设层）**：类 \(\mathcal C=\{A:|A-M|\le E\}\) 上 \(\sup_{x\in(X,2X]}|S-m_g|\) 的**精确值**为 \(B^*(X,H):=E(2X)+E(2X+H)\)——\(H\)-adic 平方波 witness（\(|A^\pm-M|=E\) 取等号）在**每一个**窗同时给 \(|R(x+H)-R(x)|=E(x+H)+E(x)\)、于 \(x=2X\) 达标；单窗用两点尖峰 witness 得精确常数 \(E(x_0)+E(x_0+H)\)。故对任何 \(\eta(X)\gg1\)，不存在以 (0.1) 为全部假设的有效推断能给出 \(\sup\le B^*-\eta\)。**限界 1（显式）**：这是抽象 witness 层面的 no-go——不主张真实 \(d_2\) 序列在任何窗口达到屏障常数，不否定 P228 本身。
> (iv) **TV-最优性**：窗口限制支撑线性泛函类中，固定权 \(W\) 的最劣情形误差由 \(\sum_n E(n)|W(n)-W(n+1)|\) **精确给出**（合法 witness \(R(n)=-E(n)\operatorname{sgn}(\Delta W(n))\)），满足 \(E(x_0)\operatorname{TV}(W)\le\) 该和 \(\le E(3X)\operatorname{TV}(W)\)；类 inf TV \(=2\) 由差分达到——平滑化不改善误差的 \(E\)-尺度。
> (d) **双侧阈值**：形状 (0.1) 的全局渐近能产出逐点窗口相对渐近 \(\iff E(3X)=o(\inf_x m_g(x))\)。
>
> 实例化当前最优全局误差 \(E=X^{2/3+\varepsilon}\)（DI82a，经 Drappeau Theorem B 逐字锚定）：**逐点窗口非平凡 \(\iff H\gg X^{2/3+\varepsilon}/(\log X)^2\)（充分地 \(H=X^\theta,\ \theta>2/3+\varepsilon\)）；PSW 范围 \(H=X^{1/2+\delta}\) 的缺口 = 指数 \(1/6+\varepsilon-\delta\) 另加 \((\log X)^2\)**（精确分数 \(37/600\) @ \(\varepsilon=1/50,\delta=1/8\)）。

> **P240（P237 盒式 L¹ 的切片局限；已证）**。P237 的盒式 \(L^1\)（round 89：\(\sum_{X<x\le2X}\sum_{g\le G}|S-m|=o(XHG\log^2X)\)）对固定移位切片的精确含量：对每个固定 \(g_0\le G\)、每个固定 \(\varepsilon\in(0,1)\)，
> \[
> \#\{x\in(X,2X]:\ |S(x,g_0)-m(x,g_0)|>\varepsilon\,m(x,g_0)\}\ \le\ \eta(X)\cdot X\cdot\frac{G\,\zeta(2)}{\varepsilon\,\sigma_{-1}(g_0)}
> \]
> （Markov 切片；\(\sigma_{-1}\ge1\)），且该含量对预算形状**紧**（\(K=X\) 型 witness 可让全部窗位越阈）。**切片判据**：P237 蕴含固定移位 a.e.-\(x\) 密度 \(\iff \eta(X)G(X)=o(1)\)——现状不满足，且任何现状形状（未量化 \(o(1)\)）的盒式 \(L^1\) 都不可改进地不满足。**范围限定（C-4）**：启发式注「连预期尺寸（\(\eta\asymp H^{-1/2}\)）的盒 \(L^1\) 也切不出」只在 \(G\gtrsim H^{1/2}\)（P237 范围顶端）成立；小 \(G\)（如 \(G=(\log X)^{2000\log2}\)）有 \(\eta G\asymp H^{-1/2}\mathrm{polylog}\to0\)，切片会成功——那是「平均近于逐移位」的平凡侧。

## Stage 2：证明骨架（五件套，全部初等 + 机器精确抽查）

① **差分恒等式**（引理 239.1）：\(S=A_g(x+H)-A_g(x)\) 由半开区间约定与 \(A_g\) 的阶梯结构逐字匹配（对非整数 \(x\) 同样成立）；相减即 (i)。
② **误差转移**（引理 239.2）：三角形不等式 + \(E\) 非降，逐点形 \(E(x)+E(x+H)\) → 一致形 (ii)。
③ **平方波 witness**（引理 239.3）：\(\operatorname{sq}_H(t)=(-1)^{\lfloor t/H\rfloor}\) 有 \(\operatorname{sq}_H(t+H)=-\operatorname{sq}_H(t)\) 对一切实 \(t\)，故 \(|R^\pm(x+H)-R^\pm(x)|=E(x+H)+E(x)\) 在**每窗**成立——no-go 的达界机制。两点尖峰 \(R^0=-E(x_0)\mathbf 1_{[x_0,x_0+H)}+E(x_0+H)\mathbf 1_{[x_0+H,3X]}\) 合法（\(|R^0|\le E\) 处处）且单窗精确达界。
④ **平滑免疫**（引理 239.4）：离散分部求和 \(\sum a(n)W(n)=\sum A(n)\Delta W(n)\)（机器 C1 精确）+ 最劣 witness 逐格点赋值（C-2 修正形）+ 类 inf TV \(=2\)（下界：支撑限于窗、复现窗和的权有 \(\max|W|\ge1\)、TV \(\ge2\max|W|\)；上界：差分权 TV \(=2\)，机器 D1）。
⑤ **Markov 切片**（P240）：坏 \(x\) 计数 \(\cdot\,\varepsilon m\le\sum_x|S-m|\le\) 全盒和（绝对值非负，合法切片）⟹ (3.2)；达界 witness 剖面总质量 \(=K\cdot 2\varepsilon\sigma_{-1}(g_0)H\log^2X/\zeta(2)\le\) 预算 ⟺ \(K\le\eta XG\zeta(2)/(2\varepsilon\sigma_{-1})\)。

机器验证：`tmp/round92/check_p239.py`（`python -I`，仅整数/Fraction）**13/13 PASS**——A1–A3 平方波（含非整数窗位 \(x=k/7\)）、B1–B3 指数账目（缺口 \(37/600\) 精确）、C1 分部求和、D1 TV\(=2\)、E1 gcd-和上界（精确分数和、float 比较——C-6 注记：sanity 级）、F1–F3 P240 达界（\(\sigma_{-1}(6)=2\) 精确，\(K=X\)；ζ(2) 有理代理 \(31607/19215<\pi^2/6\)，方向保守——C-6 注记）、G1 \(\sigma_{-1}\ge1\)。

## Stage 3：指数对照表（全局误差 → 可达窗指数；精确账目）

| 全局误差 \(E(X)\) | 差分可达的窗口指数 | 相对 PSW 范围 \(\delta\) | 状态 |
|---|---|---|---|
| \(X^{1/2}(\log X)^B\)（任意固定 \(B\)） | 一切 \(\theta>1/2\) | 一切 \(\delta>0\) 可达 | 充分性（P239-B 表） |
| \(X^{1/2+\varepsilon_0}\)（固定 \(\varepsilon_0\)） | \(\theta>1/2+\varepsilon_0\) | \(\delta>\varepsilon_0\) 可达 | 充分性 |
| \(X^{2/3+\varepsilon}\)（**当前最优，实抓**） | \(\theta>2/3+\varepsilon\) | 仅 \(\delta>1/6+\varepsilon\) 可达 | DI82a / Drappeau Thm B |

由 P239(iii)，「不可达」行不是技术懒怠：**在该 \(E\) 的尺寸信息下，PSW 范围的逐点陈述不可能被任何以 (0.1) 为全部假设的推导产生**。

**基线勘误（C-3，本轮同时落地）**：初等逐项极大值给出**尖锐逐点平凡** \(S\ll H\cdot X^{o(1)}\)（Wigert \(\max_{m\le4X}\tau(m)=X^{o(1)}\)；PSW 范围 \(=X^{1/2+\delta+o(1)}\)）——任务书的「\(m+X\)」基线退役为次优；**尖锐平凡 \(L^2=X^{2+2\delta+o(1)}\)**（合法粗版 \(O(X^3+Xm^2)\)；任务书名义 \(XH^2(\log X)^4\) 低估且不可证）。差分界（\(X^{2/3+\varepsilon}\) 逐点、\(X^{7/3+2\varepsilon}\) 的 \(L^2\)）打败**尖锐**平凡的充要条件是 \(\delta>1/6+\varepsilon\)——**与打败主项的阈值同点**（δ<1/6+ε 时 Wigert 平凡反优于差分界；δ=1/8 时差分逐点界反劣 \(X^{1/24+\varepsilon-o(1)}\)）。密度空洞账目不变：Markov 指数 \(4/3+2\varepsilon-2\delta>0\)（δ≤1/2 恒正），且 \(2\times(1/6+\varepsilon-\delta)=1/3+2\varepsilon-2\delta\) 精确——**屏障在逐点与 \(L^2\) 两种表述下指数一致，且平凡/主项两条比较线在同一阈值翻转**。

## Stage 4：Referee 裁定与修正清单（ACCEPT WITH CORRECTIONS；C-1/C-2/C-3 强制，C-4/C-5/C-6 小修，全部已落稿）

| # | 位置 | 缺陷 | 修正（已落稿） |
|---|---|---|---|
| C-1 | proof.md 命题 (b) / (1.2) / summary 1、3 | no-go 的常数形态选错：原形「sup ≤ 2E(3X) − 固定 η」**可由 (0.1) 直接推出**（幂型 E 下 E(3X)−E(2X)→∞；玩具验证类 sup = 70 < 89 = 2E(3X)−1）；「每窗达 2E(3X)」在严格递增 E 下为假 | no-go 对象改为**精确类上确界** \(B^*(X,H)=E(2X)+E(2X+H)\)（平方波于 x=2X 达标，任意相位）；单窗版本用两点尖峰精确常数 \(E(x_0)+E(x_0+H)\)；指数层结论全部保持 |
| C-2 | proof.md 引理 239.4 第 3 条 | 达界 witness \(R(n)=-E(3X)\operatorname{sgn}(\Delta W(n))\) 在一切 \(E(n)<E(3X)\) 格点**违反 (0.1)**（DI 实例下必然） | witness 改为 \(R(n)=-E(n)\operatorname{sgn}(\Delta W(n))\)（合法）；最劣误差 = \(\sum_n E(n)\|\Delta W(n)\|\) 精确成立，介于 \(E(x_0)\operatorname{TV}(W)\) 与 \(E(3X)\operatorname{TV}(W)\)；scale 结论不变 |
| C-3 | proof.md §4.1–4.2 / summary 5、7 | 平凡基线账目不完备：round 的「m+X / O(X³)」合法但**次优**——漏用 Wigert 逐项极大值（round 88 Stage 3 已逐字在用的界） | 新增尖锐逐点平凡 \(S\ll H\,X^{o(1)}\)（PSW：\(X^{1/2+\delta+o(1)}\)）与尖锐平凡 \(L^2=X^{2+2\delta+o(1)}\)；「DI 改进平凡 \(X^{1/3-\varepsilon}\) 因子」「省 \(X^{2/3-2\varepsilon}\) over corrected trivial」两语废弃；改记：差分胜尖锐平凡 ⟺ δ>1/6+ε，**与主项阈值重合**——指数一致叙事反而加强 |
| C-4 | proof.md §3 启发式注 | 「连预期尺寸的盒 L¹ 也切不出」范围过宽：只在 G 取范围顶端（G ≳ H^{1/2}）成立；P237 允许的小 G 切片会成功 | 加范围限定词「对 \(G\gtrsim H^{1/2}\) 的盒平均」+ small-G 平凡侧说明 |
| C-5 | 台账 / round-89 各文档 | round-89 非形式语句「差两个 \(X\) 的幂」定量误导（精确缺口 = 指数 1/6+ε−δ + (logX)²） | 按**勘误**登记（REPORT §10.3 **C-49**）；REPORT P237 行、ROUND89 文档、minorant 论文 §4.4、README 同步替换为精确缺口 |
| C-6 | check_p239.py / §7 验证日志 | E1 的比较经 float（和精确、比较非精确）；F 组 ζ(2) 用有理代理未记方向 | 脚本加注释：E1 比较是 sanity 级 float；代理 \(Z_2=31607/19215=1.64491283<\pi^2/6=1.64493407\)，方向保守（m0 抬高 ⟹ 预算检查更严；越阈性质不受影响），引用处一律记有理数与方向 |

Referee 另确认（不改分）：(1.4) 无边界修正；转移的 t-范围咬合精确；引理 239.3 每窗陈述正确（错的只是 (1.2) 的常数）；「239.3 覆盖一切推断 / 239.4 只覆盖线性泛函类」两命题不重叠不冲突；P239(iv) 的类 inf TV \(=2\) 论证在支撑限制下精确（proof 原 o(1) 缓冲不必要、无害）。

## Stage 5：Topacogullari 1605.02364 对账（补上 round-89 的验证缺口，无矛盾）

round 89 的 failed-leads 日志列出全部 5 篇候选并断言「无一为短区间 ADP 论文」，但当时逐字核对摘要的只有 2 篇（1506.02608、1512.05770）；Topacogullari 一篇的作者清单来自检索 UI 存档，摘要未抓取（当轮 arXiv API 限流 "Rate exceeded."）。本轮 live fetch（arXiv API，totalResults=1）**补上这一验证缺口**，摘要逐字落盘 `tmp/round92/src_1605.02364.xml`：*"...asymptotic formula for the shifted convolution of the divisor functions \(d_k(n)\) and \(d(n)\) with \(k\ge4\)"*，journal-ref 逐字 **Int. Math. Res. Not. 2018 (2018), no. 24, 7681–7724**（DOI 10.1093/imrn/rnx111）。判定：**确为 \(d_k\cdot d\)、\(k\ge4\)、非二元 \(k=\ell=2\)、非短区间**——与 failed-lead 结论一致不矛盾（同一论断的验证升级，非改口），round-89 侦察缺口关闭。附 Balkanova–Frolenkov 1612.01143 本地重提取复核："the **same** upper bound on the error term in the binary additive divisor problem" 引用属实。**结论不变：二元 \(k=\ell=2\) 全局最优误差仍为 \(O_\varepsilon(X^{2/3+\varepsilon})\)，无可抓来源改进。**

## Stage 6：后果与限定（每处稿件必带）

1. **屏障锐化 P228 的撤回原因**：绕过屏障的路线必须对 \(R=A_g-M_g\) 的**结构**（而非尺寸）作窗尺度假设——那正是 Linnik/DI 色散机器（Kloosterman/谱大筛相消）的形态，也正是已登记的公开缺口；本屏障只证明该结构性输入**不可省略**。**P228 保持撤回且开放**；P236（近全长逐点）不受影响。
2. **witness 是抽象函数**（满足 (0.1) 等号的类 \(\mathcal C\) 元素），非真实算术 \(A_g\)；no-go 否证的是「以 (0.1) 为全部假设的推断类」的结论，不断言真实 \(d_2\) 序列在任何窗口失效（**限界 1，显式**）。
3. **P240 是盒式预算形状的元命题**：不主张真实序列在切片上失效；真实固定移位密度 = P228 缺口的密度版，仍开放。启发式注带 C-4 范围限定（只对 \(G\gtrsim H^{1/2}\)）。
4. **不给任何幂节省固定移位 \(L^2\) / 密度**：差分 \(L^2\ X^{7/3+2\varepsilon}\) 在 \(\delta<1/6+\varepsilon\) 反劣于初等 Wigert 平凡；一切 \(\delta\) 下相对主项误差发散。
5. 不触碰奇偶屏障；不涉及 \(\Lambda\)/素数；不证明孪生。\(d_2=\tau\)。

## Stage 7：下一轮接口（缺失对象的具名）

**缺的对象（唯一）**：固定 \(g\) 的**窗尺度色散**——对 \(R=A_g-M_g\) 在窗族上的结构估计（Kloosterman/谱大筛相消级输入），即 P228 原证明搁浅的同一个公开问题；本屏障证明它**不可由全局尺寸信息的任何读法替代**（P239(iii) no-go + P240 现状形状不可改进）。三层阶梯的精确差距现已全部登记：P237（盒 \(L^1\)，无固定移位内容）< a.e.-\(x\) 固定移位密度（P228 缺口密度版）< 逐点 sup（P228 本体）；条件桥已备案（某固定 \(g_0\) 的幂节省 \(L^2\ \ll X^{1-\gamma}H^2\log^4X\) ⟹ 密度 \(O(X^{-\gamma})\)，超越 P237 信息）。下一轮侦察应盘点窗尺度色散的原料清单（Drappeau Theorem 2.1 特征子乘子 Kloosterman 大筛为盘上唯一强度足够的候选；装配为窗尺度色散即开放问题本身）——round-93 侦察清单落稿后在此接续。

## Stage 8：入库清单

- Prover 稿：`tmp/round92/proof.md`（C-1..C-6 已落稿）+ `tmp/round92/summary.md` + `tmp/round92/check_p239.py`（13 项，C-6 注记已加）；Referee 裁定留痕 `tmp/round92/audit.md`；来源存档 `tmp/round92/sources/`（drappeau-thmB / topacogullari / binary-adp-global-error-landscape）+ `src_1605.02364.xml`（live fetch 逐字）。
- 台账：REPORT.md §9.1 新增 **P239**、**P240** 两行（计数 275 → **277**：§0、§9 导语、§9.1 标题同步；状态分布 已证 211 → **213**）；§10.3 新增 **C-49**（「差两个 X 的幂」勘误）；P237 行旧语同步替换。
- 论文：新英文短文 `docs/papers/differencing-barrier.md`（Theorem 1 = P239、Theorem 2 = P240、Corollary 指数一致阈值、Applications = P228 撤回的精确记账、工具清单表）；minorant 论文 §4.4 加交叉引用并替换旧语。
- README：#92 轮 bullet + §6.1 索引行 + 计数（275 → 277；已证 211 → 213）。
- 覆盖图：`docs/LEDGER-COVERAGE-MAP.md` §2a 新增屏障对行（定位 = **限制定理：全局→窗口传输的精确屏障**）。
