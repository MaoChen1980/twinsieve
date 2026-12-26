# Round 92 证明文档：P239（差分屏障——全局尺寸型渐近的局域化不可能性）与 P240（P237 盒式 L¹ 的切片局限）

**日期**：2026-12-26　**执行**：Prover（纯理论轮；无数值渐近主张；精确有理算术仅用于指数账目与模型抽查，`check_p239.py` 13/13 通过）
**定位**：不是新突破，不恢复 P228。本轮把 round 89 遗留的非正式论断——「全局二元加性除子渐近（最优误差 \(O(X^{2/3+\varepsilon})\)）做差分换窗后对主项 \(H(\log X)^2\) 差两个 \(X\) 的幂」——升格为**已证命题**并**定量勘误**（旧语误导；精确缺口 = 指数 \(1/6+\varepsilon-\delta\) 外加 \((\log X)^2\)，见 §2 与 REPORT §10.3 C-49）：差分转移引理（精确恒等式 + 误差转移）、最劣情形构造（平方波/两点尖峰，达界）、平滑免疫（离散分部求和 + 全变差下界），以及一张精确的「全局误差 → 可达窗指数」对照表。另证 P240：P237 的盒式 \(L^1\) 预算对**固定移位切片**的精确含量与达界构造（切片判据 \(\eta(X)G(X)\to 0\)）。任务书的 (a)（固定 \(g\) 的幂节省 \(L^2\)）与 (b)（固定 \(g\) 的密度界）**本轮不可达**，失败原因定量登记（§4）。

---

## 0. 记号与设定

固定整数 \(g\ge 1\)。\(d_2=\tau\) 为除子函数。对实 \(t\ge 1\) 定义
\[
A_g(t):=\sum_{n\le t}d_2(n)d_2(n+g)\qquad(\text{右连续阶梯函数}),
\]
窗口对象（\(X\) 大，\(x\in(X,2X]\)，整数 \(1\le H\le X\)）：
\[
S(x,g):=\sum_{x<n\le x+H}d_2(n)d_2(n+g),\qquad m_g(x):=M_g(x+H)-M_g(x).
\]

**全局尺寸型渐近（本轮唯一假设形状）**：一对函数 \(M_g:[X_0,\infty)\to\mathbb R\)、\(E:[X_0,\infty)\to[1,\infty)\)（\(E\) 非降），使得
\[
|A_g(t)-M_g(t)|\le E(t)\qquad \forall\, t\in[X_0,3X].\tag{0.1}
\]
记 \(R:=A_g-M_g\)。DI82a 经 Drappeau Theorem B 逐字给出的实例（`sources/drappeau-thmB-1504.05549.md`）：
\[
\mathcal T_2(x)=xP_2(\log x)+O_\varepsilon(x^{2/3+\varepsilon})\qquad(\text{固定 }g),
\]
即 \(M_g(t)=tP_2(\log t)\)（\(P_2\) 为显式二次多项式）、\(E(t)=C_{g,\varepsilon}t^{2/3+\varepsilon}\)。注意 (0.1) 只约束**尺寸**；对 \(R\) 的结构（谱展开、符号、尺度）不作任何假设——这个"仅尺寸"语义正是屏障命题的适用范围。

---

## 1. 命题 P239（差分屏障）

**命题 P239（全局尺寸型渐近的局域化屏障；含最优性与不可达性）**。在 §0 设定下：

**(a)（转移，正向）** 对一切 \(x\in(X,2X]\)、\(1\le H\le X\)：
\[
|S(x,g)-m_g(x)|\ \le\ E(x)+E(x+H)\ \le\ E(2X)+E(2X+H)\ \le\ 2E(3X).\tag{1.1}
\]
（一致形 \(E(2X)+E(2X+H)\) 是逐点形经 \(E\) 非降的立即强化；\(2E(3X)\) 是粗一致界，仅常数因子浪费、无指数损失。）

**(b)（达界，反向/不可达性；C-1 修正形）** 记 \(B^*(X,H):=E(2X)+E(2X+H)\)。(i) 类 \(\mathcal C:=\{A:|A(t)-M(t)|\le E(t),\ t\in[X_0,3X]\}\) 上 \(\sup_{x\in(X,2X]}|S-m_g(x)|\) 的**精确值**为 \(B^*(X,H)\)：平方波 witness 在**每一个**窗同时给 \(|R(x+H)-R(x)|=E(x+H)+E(x)\)，于 \(x=2X\) 处达到 \(B^*(X,H)\)；故对任何 \(\eta(X)\gg1\)（如 \(\eta\equiv1\)），不存在以 (0.1) 为**全部**假设的有效推断能给出
\[
\sup_{x\in(X,2X]}|S(x,g)-m_g(x)|\;\le\;B^*(X,H)-\eta(X),\tag{1.2}
\]
单个指定窗 \(x_0\) 的版本用精确常数 \(E(x_0)+E(x_0+H)\)（两点尖峰 witness）。(ii) 原形「\(\sup\le 2E(3X)-\)固定 \(\eta\)」**不可作 no-go 对象**：幂型 \(E\) 下它可由 (0.1) 直接推出（\(E(3X)-E(2X)\to\infty\)）；「每窗达 \(2E(3X)\)」的说法在严格递增 \(E\) 下为假，禁止入稿。指数层结论不变：\(B^*(X,H)\asymp X^{2/3+\varepsilon}\)（\(H=X\) 时 \(2E(3X)/B^*(X,H)=1.134\)），(1.3)/(2.2) 与缺口 \(1/6+\varepsilon-\delta\) 全部保持（证明 = 引理 239.3）。

**(c)（路线最优性）** 在"窗口限制支撑"的线性窗口泛函类中，差分泛函的最劣情形误差 \(\sum_n E(n)|\Delta W(n)|\)（对 \(W_D\) 即 \(E(x_0)+E(x_0+H)\)）已达该类 inf-TV 权重的精确最劣值（类 inf TV \(=2\)，由差分达到）；任何平滑化（Montgomery–Vaaler 型权重）不把误差尺度压到 \(E\)-尺度以下（引理 239.4）。

**(d)（双侧阈值）** 因此：形状 (0.1) 的全局渐近能产生逐点窗口渐近 \(S(x,g)=m_g(x)(1+o(1))\)（相对误差形式）**当且仅当**
\[
E(3X)=o\Big(\inf_{x\in(X,2X]}|m_g(x)|\Big)\tag{1.3}
\]
——"仅当"由 (b)（不可达），"当"由 (a)。

**证明**。由引理 239.1、239.2、239.3、239.4 组装。\(\square\)

### 引理 239.1（差分恒等式，精确）

对一切实 \(x\)、\(H>0\)：\(S(x,g)=A_g(x+H)-A_g(x)\)，从而
\[
S(x,g)-m_g(x)=R(x+H)-R(x).\tag{1.4}
\]
*证*。\(A_g(x+H)=\sum_{n\le x}+\sum_{x<n\le x+H}\)，被加项 \(d_2(n)d_2(n+g)\) 与窗口位置无关；相减即得。无边界修正（半开区间约定与 \(A_g\) 的阶梯结构逐字匹配；对非整数 \(x\) 同样成立）。\(\square\)

### 引理 239.2（误差转移）

(0.1) + \(E\) 非降 \(\Rightarrow\) (1.1)。
*证*。\(x\in(X,2X]\)、\(1\le H\le X\) 给 \(x\le 2X\)、\(x+H\le 2X+H\le 3X\)，故
\(|R(x+H)-R(x)|\le|R(x+H)|+|R(x)|\le E(x+H)+E(x)\le E(2X+H)+E(2X)\le 2E(3X)\)（末两步用 \(E\) 非降）。\(\square\)

### 引理 239.3（最劣情形构造；差分尺度在每个窗上被达到）

设 \(E\) 非降、\(X\ge X_0\)。定义 \(H\)\-adic 平方波 \(\operatorname{sq}_H(t):=(-1)^{\lfloor t/H\rfloor}\)；因 \(\lfloor(t+H)/H\rfloor=\lfloor t/H\rfloor+1\)，对**一切实** \(t\) 有 \(\operatorname{sq}_H(t+H)=-\operatorname{sq}_H(t)\)。

1. **平方波 witness**：\(R^\pm(t):=\pm E(t)\operatorname{sq}_H(t)\)，\(A^\pm:=M+R^\pm\)（在 \([X_0,3X]\) 上；区间外任取）。则
   - \(|A^\pm(t)-M(t)|=E(t)\)：**(0.1) 以等号成立**；
   - 对**每个** \(x\in(X,2X]\)：\(|(A^\pm(x+H)-A^\pm(x))-m_g(x)|=E(x+H)+E(x)\in[2E(x),\,2E(3X)]\)，特别地 \(\ge 2E(X)\)；
   - 在 \(x=2X\) 处达到**精确类上确界** \(B^*(X,H)=E(2X)+E(2X+H)\)（任意相位皆可）。
2. **两点尖峰 witness（单窗精确常数；C-1 修正形）**：对指定 \(x_0\)，取
   \[
   R^0(t):=-E(x_0)\,\mathbf 1_{[x_0,\,x_0+H)}(t)\;+\;E(x_0+H)\,\mathbf 1_{[x_0+H,\,3X]}(t)
   \]
   （在 \([X_0,3X]\) 上；区间外任取）。则 \(|R^0(t)|\le E(t)\) 处处成立（\(t<x_0\) 段为 0；\(t\in[x_0,x_0+H)\) 段 \(|R^0|=E(x_0)\le E(t)\)；\(t\ge x_0+H\) 段 \(|R^0|=E(x_0+H)\le E(t)\)，均由 \(E\) 非降），即 \(A^0:=M+R^0\in\mathcal C\)，且在 \(x_0\) 处
   \[
   |S(x_0,g)-m_g(x_0)|=|R^0(x_0+H)-R^0(x_0)|=E(x_0+H)+E(x_0)
   \]
   ——单窗类上界 \(|R(x_0+H)-R(x_0)|\le E(x_0+H)+E(x_0)\)（三角形不等式 + (0.1)）被**精确达到**。

于是 (b) 成立：两个 witness 都落在类 \(\mathcal C\) 内；平方波使每窗误差 \(=E(x+H)+E(x)\)（在 \(x=2X\) 达 \(B^*(X,H)\)），两点尖峰使指定窗误差达精确常数 \(E(x_0)+E(x_0+H)\)——故任何以 (0.1) 为全部假设的有效推断不得低于这些常数（减 \(\eta(X)\gg1\)）。
*证*。平方波：符号相反直接给出 \(R^\pm(x+H)-R^\pm(x)=\mp(E(x+H)+E(x))\)；取绝对值。两点尖峰：逐段代入 \(R^0\) 的定义（\(R^0(x_0)=-E(x_0)\)、\(R^0(x_0+H)=E(x_0+H)\)）。类上界：三角形不等式 + (0.1)。机器抽查（精确整数/分数算术，含非整数网格 \(x=k/7\)）：`check_p239.py` A1–A3 全过；类上确界 \(=B^*(X,H)\) 与「原形 (1.2)（固定 \(\eta\)）可由 (0.1) 推出」的独立验证见审计 §2（玩具尺度：类 sup \(=E(206)+E(200)=70<89=2E(3X)-1\)；\(E(3X)-E(2X)\) 在 \(X=10^4/10^6/10^8\) 分别 \(=229/4926/106145\)，无界）。\(\square\)

### 引理 239.4（平滑免疫；差分泛函的 TV 最优性）

设 \(W:\mathbb Z\to\mathbb R\) 有限支撑，\(\Lambda_W(A):=\sum_n a(n)W(n)\)（\(A(t)=\sum_{m\le t}a(m)\)），\(\operatorname{TV}_\mathbb Z(W):=\sum_n|W(n)-W(n+1)|\)。

1. **离散分部求和**：\(\sum_n a(n)W(n)=\sum_n A(n)\,[W(n)-W(n+1)]\)（\(W\) 尾零）。*证*：\(\sum_n A(n)\Delta W(n)=\sum_m a(m)\sum_{n\ge m}(W(n)-W(n+1))=\sum_m a(m)W(m)\)。机器抽查 C1。
2. **误差转移**：\(|\Lambda_W(A)-\Lambda_W(M)|=|\sum_n R(n)\Delta W(n)|\le \|R\|_\infty\cdot\operatorname{TV}(W)\le E(3X)\cdot\operatorname{TV}(W)\)。
3. **达界（C-2 修正形）**：对固定 \(W\)，取 \(R(n):=-E(n)\operatorname{sgn}(W(n)-W(n+1))\)（整数格点赋值，格点间右连续阶梯延拓；\(|R(n)|=E(n)\)，**合法**——原形 \(R(n)=-E(3X)\operatorname{sgn}(W(n)-W(n+1))\) 在一切 \(E(n)<E(3X)\) 的格点违反 (0.1)（DI 实例的严格递增 \(E\) 下必然违反），已废弃），则最劣情形误差
   \[
   \sup_{\mathcal C}\Bigl|\sum_n R(n)\,\Delta W(n)\Bigr|\;=\;\sum_n E(n)\,\bigl|W(n)-W(n+1)\bigr|\tag{1.5}
   \]
   **精确成立**，且（\(\Delta W\) 支撑在窗内时，\(x_0\) = 窗起点）
   \[
   E(x_0)\cdot\operatorname{TV}(W)\ \le\ \sum_n E(n)|\Delta W(n)|\ \le\ E(3X)\cdot\operatorname{TV}(W),
   \]
   \(E\asymp t^{2/3+\varepsilon}\) 时两端同 \(\asymp E(3X)\operatorname{TV}(W)\)。E·TV 尺度与全部结论不变。即：平滑泛函的最劣情形误差由**逐格点求和** \(\sum_n E(n)|\Delta W(n)|\) 精确给出，介于 \(E(x_0)\) 与 \(E(3X)\) 两个端点标度之间——差分权 \(W_D=\mathbf 1_{(x_0,x_0+H]}\) 的最劣值 \(=E(x_0)+E(x_0+H)\)（与 (b) 的单窗精确常数逐字一致）。
4. **TV 下界**：差分权重 \(W_D=\mathbf 1_{1\le n\le H}\) 有 \(\operatorname{TV}(W_D)=2\)（机器抽查 D1）。任何支撑限于窗口 \((x_0,x_0+H]\)、且对常值序列 \(a\equiv c>0\) 复现窗口和 \(\Lambda_W\approx cH\) 的权重满足 \(\max|W|\ge 1-o(1)\)、从而 \(\operatorname{TV}(W)\ge 2\max|W|-o(1)\ge 2-o(1)\)：差分在同类中**最小化**最劣情形误差。

*结论*：在窗口限制支撑的线性泛函类中，一切平滑化的误差尺度 \(\ge(2-o(1))E(3X)\)，与差分同阶——平滑只改善主项离散化的常数/对数因子，**不改善误差的 \(E\)-尺度**。\(\square\)

> **注（239.3 与 239.4 的关系）**：239.3 的 no-go 适用于**一切**以 (0.1) 为全部假设的有效推断（无论线性泛函与否）；239.4 只对线性窗口泛函类把"差分最优"说成精确的 TV 账目。二者不重叠也不冲突。

---

## 2. 推论表：全局误差 → 可达窗指数（精确账目）

**推论 P239-A（DI/Drappeau 实例）**。取 \(M_g(t)=tP_2(\log t)\)、\(E(t)=C_{g,\varepsilon}t^{2/3+\varepsilon}\)（`sources/drappeau-thmB-1504.05549.md`，逐字）。则对一切 \(x\in(X,2X]\)、\(1\le H\le X\)、固定 \(g\)：
\[
\Bigl|\sum_{x<n\le x+H}d_2(n)d_2(n+g)-\bigl(M_g(x+H)-M_g(x)\bigr)\Bigr|\ \ll_{g,\varepsilon}\ X^{2/3+\varepsilon}.\tag{2.1}
\]
（精确形 (1.1) 给 \(\ll E(2X)+E(2X+H)\)；\(2^{2/3+\varepsilon}+3^{2/3+\varepsilon}\) 吸入常数。）它为 \(o(H(\log X)^2)\) 当且仅当
\[
H\gg X^{2/3+\varepsilon}/(\log X)^2,\qquad\text{充分地 } H=X^\theta,\ \theta>2/3+\varepsilon
\ \text{（右式充分非等价：}\theta=2/3+\varepsilon\text{ 带对数余量也满足左式）}.\tag{2.2}
\]
在 PSW/撤回 P228 范围 \(H=X^{1/2+\delta}\)：转移误差超出自然主项尺度的比为
\(\asymp X^{1/6+\varepsilon-\delta}/(\log X)^2\)（\(\sigma_{-1}(g)\) 归一化因子见 §3 限注），非平凡化要求 \(\delta>1/6+\varepsilon\)。这就是 round 89 §Stage 6 非形式语句「差两个 \(X\) 的幂」的**精确化与勘误**：旧语定量误导（δ=1/8、ε=1/50 时精确缺口仅 \(37/600\approx1/16\) 个指数，远非「两个幂」）；正确缺口 = 一个 \(X\)-指数 \(1/6+\varepsilon-\delta\) 外加 \((\log X)^2\) 因子（精确分数账目：`check_p239.py` B1–B3，如 \(\varepsilon=1/50,\delta=1/8\) 时缺口 \(=37/600>0\)）。台账按**勘误**登记旧短语（REPORT §10.3 C-49）。

**推论 P239-B（充分性对照表）**

| 全局误差 \(E(X)\) | 差分可达的窗口指数 | 相对 PSW 范围 \(\delta\) |
|---|---|---|
| \(X^{1/2}(\log X)^B\)（任意固定 \(B\)） | 一切 \(\theta>1/2\) | 一切 \(\delta>0\) 可达 |
| \(X^{1/2+\varepsilon_0}\)（固定 \(\varepsilon_0\)） | \(\theta>1/2+\varepsilon_0\) | \(\delta>\varepsilon_0\) 可达 |
| \(X^{2/3+\varepsilon}\)（**当前最优，已实抓**） | \(\theta>2/3+\varepsilon\) | 仅 \(\delta>1/6+\varepsilon\) 可达 |

由 P239(b)，表中每个「不可达」行都不是技术懒怠：**在该 \(E\) 的尺寸信息下，PSW 范围的逐点陈述不可能被（以 (0.1) 为全部假设的）任何推导产生**——缺口必然是结构性的（窗尺度色散），不是对全局公式的更聪明读法。

---

## 3. 命题 P240（P237 盒式 \(L^1\) 的切片局限）

**设定**。P237（round 89；陈述逐字见 `docs/ROUND89-psw-averaged-short-interval-asymptotic.md` Stage 2）的结论可写为：存在 \(\eta(X)\downarrow0\) 使
\[
\sum_{X<x\le 2X}\sum_{1\le g\le G}\ |S(x,g)-m(x,g)|\ \le\ \eta(X)\,XHG(\log X)^2,\tag{3.1}
\]
其中 \(m(x,g)=\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2\)（P237 主项；常数已由 round 89/90 直接证明）。参数范围照 P237：\(\delta\in(0,1/2)\)、\(H\in[X^{{1/2+\delta}},X^{1-\varepsilon_1}]\)、\(G\in[(\log X)^{2000\log 2},H^{1-\varepsilon_2}]\)；注意 \(G\le H^{1-\varepsilon_2}<H\) 且 \(G\to\infty\)。（把 little-o 写成具名 \(\eta\) 只是定义 \(\eta:=\text{LHS}/(XHG\log^2X)\)，无增强。）

**命题 P240**。

**(i)（切片的精确含量）** 对每个固定 \(g_0\in[1,G]\)、每个固定 \(\varepsilon\in(0,1)\)：
\[
\#\Bigl\{x\in(X,2X]:\ |S(x,g_0)-m(x,g_0)|>\varepsilon\, m(x,g_0)\Bigr\}
\ \le\ \eta(X)\cdot X\cdot\frac{G\,\zeta(2)}{\varepsilon\,\sigma_{-1}(g_0)}.\tag{3.2}
\]
由于 \(G\ge(\log X)^{2000\log 2}\to\infty\) 且 \(\eta\) 未定，\(\eta(X)G(X)\) **不**因 \(\eta\to0\) 而趋零：P237 照其现状**不给**任何固定移位的 \(x\)-密度陈述（密度上界 \(\eta(X)G\zeta(2)/(\varepsilon\sigma_{-1}(g_0))\) 不趋于 0）。

**(ii)（切片含量的达界）** (3.2) 作为盒式预算 (3.1) 的推论是**紧的**：对任意指定 \(\eta\)，存在非负误差剖面 \(E(x,g)\) 满足 \(\sum_{x,g}E(x,g)\le\eta\,XHG\log^2X\)，且在选定切片 \(g_0\) 上
\[
\#\{x: E(x,g_0)>\varepsilon m(x,g_0)\}=\min\Bigl(X,\ \Bigl\lfloor \eta\,X\,G\,\zeta(2)\big/(2\varepsilon\sigma_{-1}(g_0))\Bigr\rfloor\Bigr)
\]
——witness：\(E(x,g):=\frac{2\varepsilon\sigma_{-1}(g_0)}{\zeta(2)}H(\log X)^2\cdot\mathbf 1_{g=g_0}\cdot\mathbf 1_{x\in\mathcal X_0}\)，\(|\mathcal X_0|=K\) 为上式右端。总质量 \(=K\cdot 2\varepsilon\sigma_{-1}(g_0)H\log^2X/\zeta(2)\le\eta XHG\log^2X\) ✓。机器抽查 F1–F3（玩具尺度 \(X=1000,H=50,G=30,g_0=6\)，\(\sigma_{-1}(6)=2\) 精确）：\(K=X\)，即 witness 可让**全部** \(x\) 在该切片上越阈，而 Markov 上界 \(\eta XG\zeta(2)/(\varepsilon\sigma_{-1})\approx 9869>X\) 照预期空洞。

**(iii)（切片判据）** 因此：P237 **蕴含**「每个固定 \(g_0\le G\)：除 \(o(1)\)-密度外 \(S(x,g_0)=m(x,g_0)(1+o(1))\) in \(x\)」当且仅当其误差函数满足
\[
\eta(X)\,G(X)=o\big(\varepsilon\,\sigma_{-1}(g_0)\big)\quad\text{（每个 } g_0\text{）}\ \iff\ \text{盒误差}=o\big(XH(\log X)^2\big)\ \text{且常数与 } G \text{ 无关}.\tag{3.3}
\]
现 PSW/P237 不提供此 refined \(\eta\)；且由 (ii)，任何**现状形状**的盒式 \(L^1\)（未量化 \(o(1)\)）都不可能蕴含它。

**注（期望尺度——显式标记为启发式，非定理；范围限定 C-4）**：若盒误差取自然预期尺度 \(\asymp XGH^{1/2}\mathrm{polylog}\)，则 \(\eta\asymp H^{-1/2}\mathrm{polylog}\)。该启发式注只在 **\(G\) 取范围顶端**（\(G\gtrsim H^{1/2}\)，含 P237 参数顶端 \(G\asymp H^{1-\varepsilon_2}\)，此时 \(\eta G\asymp H^{1/2-\varepsilon_2}\mathrm{polylog}\to\infty\)）成立：**对 \(G\gtrsim H^{1/2}\) 的盒平均，连预期尺寸的盒式 \(L^1\) 也切不出固定移位密度信息**。反之，P237 允许的小 \(G\)（如 \(G=(\log X)^{2000\log2}\)）给出 \(\eta G\asymp H^{-1/2}\mathrm{polylog}\to0\)——**切片会成功**（每个固定 \(g_0\le G\) 得 a.e.-\(x\) 密度），这是「平均近于逐移位」的平凡侧。故固定移位密度信息本质上强于任何自然形状的**大 \(G\)（\(G\gtrsim H^{1/2}\)）盒 \(L^1\)**——round 89 定性论断（「单一 \(g\) 是测零切片」）在 \(G\gtrsim H^{1/2}\) 段的定量版本。

---

## 4. 任务 (a)、(b) 的不可达登记（定量）

### 4.1 基线引理（逐点；round 79 §0 计算的诚实版，全 \(H\) 有效）

**引理 4.1**。对一切 \(x\in(X,2X]\)、\(1\le H\le X\)、\(1\le g\le X\)：
\[
0\le S(x,g)\ \le\ \frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2\Bigl(1+O\bigl(\tfrac1{\log X}\bigr)\Bigr)\ +\ O(X).\tag{4.1}
\]
*证*。逐字复用 round 88 的已证原子件 A1–A3（`docs/ROUND88` §Stage 4/5）：\(Y=2\sqrt X\)、\(d_2(m)\le 2g_Y(m)\)（\(m\le 4X=Y^2\)，而 \(n\le 3X\)、\(n+g\le 4X\)）；CRT 恒等式 \(\sum_I g_Y(n)g_Y(n+g)=H\,T_g(Y)+O(Y^2)\)；\(T_g(Y)\le\frac{\sigma_{-1}(g)}{\zeta(2)}(\log Y)^2(1+O(1/\log Y))\)（经 \(S(Z)=(\log Z)^2/\zeta(2)+O(1+\log Z)\)，A3）。合并即 (4.1)（round 79 §0 的计算本身正确，唯一错误是把 \(O(X)\) 吸进主项时方向写反——round 88 已撤；此处保留该 \(O(X)\) 不吸收，故对**一切** \(H\) 成立）。\(\square\)

于是 \(|S-m|\le m+O(X)\)。**但 \(O(X)\) 基线本身次优（C-3 修正）**：逐项极大值给出初等逐点界
\[
S(x,g)\ \ll\ H\cdot X^{o(1)},\tag{4.1′}
\]
——由 Wigert 定理 \(\max_{m\le 4X}\tau(m)=\exp\bigl((\log 2+o(1))\tfrac{\log X}{\log\log X}\bigr)=X^{o(1)}\)（项目 round 88 Stage 3 已逐字使用 \(\tau(m)\le\exp(C\log X/\log\log X)\)），逐项 \(d_2(n)d_2(n+g)\le X^{o(1)}\)（\(n\le 3X\)、\(n+g\le 4X\)，\(g\le X\) 合法），\(H\) 项求和即得。故**尖锐逐点平凡基线**为 \(|S-m|\ll m+\min(X,\ H\,X^{o(1)})\)，PSW 范围（\(H=X^{1/2+\delta}\)，\(\delta<1/2\)，\(m=O(X^{1/2+\delta}\log^2X)=o(X)\)）下当前可证的最好逐点界为
\[
|S(x,g)-m(x,g)|\ \ll\ \min\bigl(X^{2/3+\varepsilon},\ X^{1/2+\delta+o(1)}\bigr),\tag{4.2}
\]
（两路取 min：DI 差分 (2.1) 与 Wigert 平凡 (4.1′)。）DI 差分界 (2.1) 打败尖锐平凡的充要条件是 \(\delta>1/6+\varepsilon\)——**与打败主项的阈值重合**（指数一致叙事加强：一切比较在 \(\delta=1/6+\varepsilon\) 同点翻转）；\(\delta<1/6+\varepsilon\) 的 PSW 区域里 Wigert 平凡 \(X^{1/2+\delta+o(1)}\) 反而**优于** DI 界（\(\delta=1/8\) 时 DI 界反劣 \(X^{1/24+\varepsilon-o(1)}\)）。相对主项 \(m\approx X^{1/2+\delta}\log^2X\) 的相对误差仍发散，**不是** P228 形状的渐近（P228 保持撤回）。任务书的「\(m+X\)」逐点基线按 C-3 退役为次优（PSW 范围 \(H\,X^{o(1)}=X^{1/2+\delta+o(1)}\ll X\)）。

**任务书 trivial 量的勘误（C-3 扩充版）**。任务书称平凡 \(L^2\) 为 \(XH^2(\log X)^4\)，隐含 \(|S-m|\le H(\log X)^2\) 逐点——不成立：\(\tau\) 的逐点最大阶是拟多对数（\(\exp((\log 2+o(1))\log X/\log\log X)\)，\(X^{o(1)}\gg\log^4X\)），且引理 4.1 的诚实逐点余项是 \(O(X)\) 而非 \(o(m)\)。正确平凡账目：
\[
\text{逐点 } |S-m|\ll m+\min\bigl(X,\ H\,X^{o(1)}\bigr),\qquad
\text{平凡 } L^2:\ \sum_{x}|S-m|^2\ \le\ X\,\bigl(m+\min(X,\ H X^{o(1)})\bigr)^2
\ \overset{\text{PSW}}{\asymp}\ X^{2+2\delta+o(1)},\tag{4.3}
\]
（合法但非最锐的粗版：\(O(X^3+Xm^2)\overset{\text{PSW}}{=}O(X^3)\)——介于任务书名义值（低估、不可证）与尖锐平凡之间。）

### 4.2 (a)：固定 \(g\) 的 \(L^2\)——能证的与不能证的

**命题 4.2（差分路线的最优 \(L^2\)；\(\delta>1/6+\varepsilon\) 时也是绝对最优可证 \(L^2\)；弱结果，如实登记）**。对固定 \(g\)、\(H\in[X^{1/2+\delta},X]\)：
\[
\sum_{x\in(X,2X]}|S(x,g)-m_g(x)|^2\ \ll_{g,\varepsilon}\ X^{7/3+2\varepsilon},\tag{4.4}
\]
*证*：逐点 (2.1) 的平方乘 \(X\) 个窗位。\(\square\) 账目（C-3 修正版）：
- 对**尖锐平凡** \(L^2=X^{2+2\delta+o(1)}\)（(4.3)，Wigert 逐项）：省 \(X^{1/3+2\varepsilon-2\delta+o(1)}\)，**\(\delta>1/6+\varepsilon\) 才为正**；\(\delta\le 1/6+\varepsilon\) 时 (4.4) 反劣于尖锐平凡——此时绝对最优可证 \(L^2\) 就是 (4.3) 的 \(X^{2+2\delta+o(1)}\) 本身，且胜负阈值 \(\delta=1/6+\varepsilon\) 与主项传输阈值**同点**（屏障指数一致的三处重合：逐点对平凡、逐点对主项、\(L^2\) 对平凡）；
- 对合法粗平凡 \(O(X^3+Xm^2)\overset{\text{PSW}}{=}O(X^3)\)（非最锐）：省 \(X^{2/3-2\varepsilon}\)（\(\varepsilon<1/6\)）；
- 对任务书名义平凡 \(XH^2\log^4X=X^{2+2\delta}\log^4\)（**已退役**：见 (4.3) 勘误，低估且不可证）：(4.4) 更小 iff \(\delta>1/6+\varepsilon\)；
- **密度内容：零**。Markov 于阈 \(\varepsilon m\) 给密度 \(\ll X^{7/3+2\varepsilon}/(\varepsilon^2(\sigma_{-1}/\zeta(2))^2H^2\log^4X)\asymp X^{4/3+2\varepsilon-2\delta}/\mathrm{polylog}\)，在 \(\delta\le 1/6+\varepsilon\) 时指数 \(>0\)：空洞。缺口指数 \(1/3+2\varepsilon-2\delta\) 恰为逐点缺口 \(1/6+\varepsilon-\delta\) 的两倍（精确等式 \(2\times(1/6+\varepsilon-\delta)=1/3+2\varepsilon-2\delta\)，机器复核 True）——屏障在 \(L^2\) 表述下**指数一致**。

**为何 (a) 的实质版本本轮不可达**：
1. P237 经 Cauchy–Schwarz 只给 \(L^1\le (XG)^{1/2}L^{2^{1/2}}\) 方向（上界方向错误），盒式 \(L^1\) 不产生任何 \(L^2\) 上界（质量可在切片集中，P240(ii) witness）；
2. 差分路线的 \(L^2\) 已在 (4.4) 算尽（P239 屏障，指数一致缺口）；
3. 真正的幂节省固定 \(g\) \(L^2\) 需要**窗尺度的色散估计**——导入盘上唯一强度足够的原材料是 Drappeau Theorem 2.1（特征子乘子的 Kloosterman 大筛，`tmp/round89/drappeau_full.txt`），把它装配成窗尺度色散正是 P228 原证明搁浅的同一个公开问题；本轮不做（也不声称可做）。
4. 平滑不改尺度（引理 239.4），故无「用 Montgomery–Vaaler 抢救」的旁路。

**条件桥（登记备用）**：若未来对某固定 \(g_0\)、某 \(\gamma>0\) 证得 \(\sum_x|S-m|^2\ll_{g_0}X^{1-\gamma}\bigl(\frac{\sigma_{-1}(g_0)}{\zeta(2)}\bigr)^2H^2\log^4X\)，则 Markov 立得 #{坏 \(x\)}\(\ll X^{1-\gamma}/\varepsilon^2\)——即 P228 缺口的 **a.e.-\(x\) 固定移位版**（密度 \(O(X^{-\gamma})\)）。这回答任务书 (a) 的问句：幂节省 \(L^2\) 确会**超越 P237 的信息**（后者按 P240 给不出任何固定移位内容），但目前没有任何工具产生它。

### 4.3 (b)：固定 \(g\) 的密度——判据与不可达

见 P240(iii)：切片判据 \(\eta(X)G(X)=o(\varepsilon\sigma_{-1}(g_0))\) 现状不满足、且现状形状不可改进地不满足；固定移位密度信息（a.e.-\(x\) P228）严格强于 P237、严格弱于逐点 sup，且按 4.2 的条件桥严格弱于幂节省 \(L^2\)。三层阶梯（P237 < a.e.-x 密度 < sup P228）与各层所需输入的精确差距现已全部登记。

---

## 5. 限定（每处稿件必带）

1. **P239 不构造对抗性 ADP 序列**：witness 是抽象函数（满足 (0.1) 等号）；no-go 否证的是「以 (0.1) 为全部假设的推断类」的结论，不否定 P228 本身，也不表明真实 \(d_2\) 序列在任何窗口失效。
2. **P239 不阻挡窗尺度色散攻击**：绕过屏障的路线必须对 \(R=A_g-M_g\) 的**结构**（而非尺寸）作窗尺度假设——那正是 Linnik/DI 色散机器的形态，也正是已登记的公开缺口；本屏障只说明该结构性输入**不可省略**。
3. **P228 保持撤回**：本轮的一切上界（(2.1)、(4.1)、(4.4)）在 PSW 范围相对主项误差发散，不构成 P228 的任何一侧；P236（近全长）不受影响。
4. **P240 是关于盒式预算形状的元命题**：不主张真实序列在切片上失效；真实切片真值 = P228 缺口（密度版），仍开放。
5. **主项匹配的边界**：P239 全部陈述以 \(m_g=M_g(x+H)-M_g(x)\)（差分后的**真实**全局主项）为准。把它替换为 PSW 归一化 \(\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2\) 需 \(P_2\) 低阶项的控制；MRT-I Remark 1.2 逐字警告其为 "significantly more complicated"。本轮只在近全长范围（经 P236+239.1）无条件闭合该匹配；PSW 范围的匹配随未来更优全局 \(E\) 一并处理。**当前最优 \(E=X^{2/3+\varepsilon}\) 下此问题不出现**（转移误差 \(\gg\) 主项尺度，两侧同被吞没）。
6. **任务书 trivial 的勘误**（4.1–4.3；C-3 扩充）：\(XH^2(\log X)^4\) 低估平凡 \(L^2\)（不可证：\(X^{o(1)}\gg\log^4X\)）；合法粗平凡 \(O(X^3+Xm^2)\overset{\text{PSW}}{=}O(X^3)\) 仍非最锐；**尖锐平凡 \(L^2=X^{2+2\delta+o(1)}\)、尖锐逐点平凡 \(m+\min(X,\ H\,X^{o(1)})\)**（Wigert 逐项）；任务书「\(m+X\)」逐点基线退役为次优。已随证明给出。
7. **平滑引理的范围**：239.4 覆盖窗口限制支撑的线性泛函；非线性/自适应读法由 239.3 的 no-go 覆盖（其假设集仍是 (0.1)）。超出 (0.1) 的假设不在两命题范围内。
8. 不触碰奇偶屏障；不涉及 \(\Lambda\)/素数；不证明孪生。\(d_2=\tau\)。

---

## 6. 依赖清单（全部锚点实抓/盘上提交）

| 代号 | 内容 | 来源与状态 |
|---|---|---|
| [Drap1504] | Drappeau Theorem B：\(\mathcal T_2(x)=xP_2(\log x)+O_\varepsilon(x^{2/3+\varepsilon})\) | **盘上提交**，本轮本地逐字复核（`tmp/round89/drappeau_full.txt` 行 249）；记录 `tmp/round92/sources/drappeau-thmB-1504.05549.md`；原抓 2026-12-26，ar5iv/abs |
| [DI82a] | Deshouillers–Iwaniec, JLMS (2) 26 (1982) 1–14 | **不直接引用**（付费墙）；仅经 [Drap1504] Thm B 与 PSW 引言转述（`tmp/round89/sources/di82a-record.md`） |
| [Top1605] | Topacogullari arXiv:1605.02364 = IMRN 2018, 7681–7724：\(d_k\cdot d\)，\(k\ge4\) | **本轮实抓**（abs 页 + arXiv API，逐字摘要落盘 `tmp/round92/src_1605.02364.xml`）；记录 `sources/topacogullari-1605.02364.md`；**关闭 round 89 侦察缺口**：无二元 \(k=l=2\) 改进 |
| [BF1612] | Balkanova–Frolenkov arXiv:1612.01143："the **same** upper bound on the error term in the binary ADP" | **盘上提交**（`tmp/round89/abs_1612.01143.html`），本轮本地重提取；无指数改进 |
| [PSW2503] | PSW arXiv:2503.02962v1 Thm 1.2（P237 之源；未经评审预印本） | 盘上提交（round 89）；本轮不新增引用其形状 |
| [MRT-I] | arXiv:1707.01315 Remark 1.2（Ingham 首项 \((6/\pi^2)\sigma_{-1}(h)t^2\)；低阶项 "significantly more complicated"） | 盘上提交（round 89）；仅用于 §5 限注 5，非承重 |
| P236 / A1–A3 | round 88 已证（两侧除子配对、CRT、互素和 \(S(Z)\)） | 项目内部，`docs/ROUND88` |
| P237 | round 89 已闭环（导入 + 常数直接证明） | 项目内部，`docs/ROUND89-*` |
| round 79 §0 | \(T_g(Y)\) 计算（其吸收步已被 round 88 撤回） | 项目内部，`docs/ROUND79`（错误留档）；引理 4.1 = 其诚实版 |

**全局误差现状的结论**（`sources/binary-adp-global-error-landscape.md`）：经 [Drap1504]+[DI82a]+[PSW2503]+[BF1612]+[Top1605]+round-89 全字段检索，二元 \(k=l=2\) 全局最优误差仍为 \(O_\varepsilon(X^{2/3+\varepsilon})\)；无任何可抓来源改进。

## 7. 精确验证日志（`check_p239.py`，python -I，仅整数/分数）

- **A1–A3** 平方波 witness：(0.1) 等号成立；每窗误差 \(=E(x+H)+E(x)\in[2E(X),2E(3X)]\)（含非整数窗位 \(x\in\frac17\mathbb Z\)）；\(E=\lceil t^{2/3}\rceil\) 单调性。PASS。
- **B1–B3** 指数账目（Fractions）：\(2/3-1/2=1/6\) 精确；\(\theta=1/2+\delta\) 可达性 \(\iff\delta>1/6+\varepsilon\)，缺口符号逐行核对（如 \(\varepsilon=1/50,\delta=1/8\)：缺口 \(37/600\)）。PASS。
- **C1** 离散分部求和恒等式（随机 5 组，精确）。PASS。
- **D1** 窗口示性函数 \(\operatorname{TV}=2\)。PASS。
- **E1** \(\sum_{d,e\le D}\frac{(d,e)}{de}=\sum_{k\le D}\frac{\varphi(k)}{k^2}H_{\lfloor D/k\rfloor}^2\le(\ln D+2)^3\)（\(D=10,50,120,200\)，精确分数和）。PASS。（C-6 注记：E1 的和是精确 Fraction，但与 \((\ln D+2)^3\) 的**比较经 float 转换**——sanity 级检查，不得称「精确比较」。）
- **F 组的 ζ(2) 有理代理（C-6 注记）**：脚本用 \(Z_2=31607/19215=1.64491283\ldots<\pi^2/6=1.64493407\ldots\)，**方向为保守**：\(m_0=\sigma_{-1}(g_0)H_f/Z_2\) 被**抬高**，故 F1 预算检查更严（若通过则真 \(\zeta(2)\) 下必通过）；witness 幅度/阈值 \(=2\zeta(2)/Z_2>2\)，越阈性质不受影响。凡引用该代理处一律记有理数 \(31607/19215\) 及其方向，不做 float 比较。
- **F1–F3** P240 witness 达界（\(\sigma_{-1}(6)=2\) 精确；\(K=X\)：全部窗位越阈而预算满足）。PASS。
- **G1** \(\sigma_{-1}(g)\ge1\)（\(g\le499\)）。PASS。

合计 13/13 PASS，0 FAIL。
