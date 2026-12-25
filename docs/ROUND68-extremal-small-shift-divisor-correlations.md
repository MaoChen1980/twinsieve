# 轮报 #68（goal round 3）：P219 的定量加强 → P220 极值小移位相关定理

> **撤回声明（ROUND70 / C-48）**：本报告的 P220 原证及 P219 双参数化依赖 P215 的假引理；P215(U) 已由 P222 反例族证伪。以下为历史记录，原证全部撤回；见 [ROUND70](ROUND70-retraction-dual-gowers.md)。

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：把 P219 的 \(O(\varepsilon)\) 误差拆成独立任意精度参数 \(\kappa\)，并由“所有 \(g\le X^\delta\)”的一致控制推出**最大值、最小值、平均值**三个小移位相关极值渐近。纯推导，无未证猜想。

## 0. 为什么继续做这个

上一轮 P219 的定量陈述为：固定 \(\varepsilon>0\)，误差是 \(O(\varepsilon)\)（隐含常数可依赖 \(\varepsilon\)）。这个写法不能直接让 \(\varepsilon\to0\) 推极值渐近：如果隐含常数随 \(\varepsilon\to0\) 爆炸，\(O(\varepsilon)\) 不给出任意精度。

本轮回查证明的误差账本：**唯一非吸收的误差来自 \(\delta\)**，其系数是绝对常数；其余 \(o(1)\) 项（含 \(O_\eta(\sigma_0(g)/t)\) 的 \(\eta\)-常数）都可以先固定 \(\eta=\varepsilon/40\)，再取充分大的 \(X\) 后压到任意目标 \(\kappa\) 以下。因此可把 P219 重述为双参数定理：

> 对任意 \(\varepsilon>0,\kappa>0\)，存在 \(\delta,\tau>0\)，使得对所有充分大的 \(X\)，在所有 \(1\le g\le X^\delta\) 上**一致**有
> \[
> \sum_{x<n\le x+H}d_2(n)d_2(n+g)
> =\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2\bigl(1+O(\kappa)\bigr),
> \tag{0.1}
> \]
> 误差的绝对隐含常数不依赖 \(\varepsilon,\kappa\)（通过选取 \(\delta\le\kappa/100\)；\(X\) 的阈值依赖 \(\varepsilon,\kappa\)）。

这不是新证明路线，而是把已有 P219 证明的**常数依赖**说清，进而打开极值推论。

## 1. 新定理 P220（极值、最小值、平均值）

记
\[
 A_g(x,H):=\sum_{x<n\le x+H}d_2(n)d_2(n+g),\qquad
 C(g):=\frac{\sigma_{-1}(g)}{\zeta(2)},\quad
 \sigma_{-1}(g)=\sum_{d|g}\frac1d.
\]

**定理 P220.** 对任意固定 \(0<\varepsilon<1/10\) 与任意 \(\kappa>0\)，存在只依赖 \((\varepsilon,\kappa)\) 的 \(\delta,\tau>0\)，使对所有充分大的 \(X\)、任意
\(X^{1/3+\varepsilon}\le H\le X^{1-\varepsilon}\)，存在 \(E\subset[X,2X]\)，\(|E|=O_{\varepsilon,\kappa}(X^{1-\tau})\)，使对一切 \(x\in[X,2X]\setminus E\) 同时有
\[
 \begin{aligned}
 \min_{1\le g\le X^\delta}A_g(x,H)
  &=\bigl(1+O(\kappa)\bigr)\frac{H(\log X)^2}{\zeta(2)},\\
 \frac1{\lfloor X^\delta\rfloor}\sum_{g=1}^{\lfloor X^\delta\rfloor}A_g(x,H)
  &=\bigl(1+O(\kappa)\bigr)H(\log X)^2,\\
 \max_{1\le g\le X^\delta}A_g(x,H)
  &=\bigl(1+O(\kappa)\bigr)\frac{e^\gamma}{\zeta(2)}
    H(\log X)^2\log\log X .
 \end{aligned}
 \tag{1.1}
\]
三个式子的隐含常数都可取为绝对常数。\(\kappa\) 可任意小，代价是幂范围 \(\delta\) 变小；不是对所有 g 取统一上界，而是对**同一例外集外的一切 g** 同时给出主项后取极值。

## 2. 证明（P219 → P220 的三行核心）

以 \(\kappa/4\) 代替 \(\kappa\) 应用双参数化的 P219（即 (0.1)），得
\(A_g=C(g)H(\log X)^2(1+O(\kappa))\) 对一切 \(1\le g\le G:=\lfloor X^\delta\rfloor\) 一致成立。

- **最小值**：\(\sigma_{-1}(g)=\sum_{d|g}1/d\ge1=\sigma_{-1}(1)\)，故 \(\min_{g\le G}C(g)=1/\zeta(2)\)，作为奇异级数因子在 \(g=1\) 取得最小值。把 (0.1) 乘上这一正因子并夹逼即得第一式；注意实际 \(A_g\) 的最小值未必恰在 \(g=1\) 取得，但收敛到同一个值。
- **平均值**：经典恒等式
  \[
  \sum_{g\le G}\sigma_{-1}(g)
   =\sum_{d\le G}\frac1d\left\lfloor\frac Gd\right\rfloor
   =G\sum_{d\le G}\frac1{d^2}+O(\log G)
   =\zeta(2)G+O(\log G).
  \]
  故 \(G^{-1}\sum_{g\le G}C(g)=1+O(\log G/G)=1+o(1)\)。对 (0.1) 求和除以 G 得第二式（\(O(\kappa)\) 的绝对常数保证求和后仍一致）。
- **最大值**：Gronwall 定理给
  \[
  \max_{g\le G}\sigma_{-1}(g)
   =(e^\gamma+o(1))\log\log G
   =e^\gamma\log\log X\,(1+o(1)),\qquad G=X^\delta,
  \]
  因为 \(\log\log(X^\delta)=\log\log X+O(1)\)。取最大值即得第三式。

同一例外集 \(E\) 对三个式子都成立。证毕。

## 3. 含义与诚实定位

- **新量化信息**：对于几乎处处短区间，在多项式范围 \(1\le g\le X^\delta\) 内，相关值的
  - 最小值 = \(\frac{1}{\zeta(2)}H(\log X)^2\approx0.6079\,H(\log X)^2\)；
  - 平均值 = \(H(\log X)^2\)；
  - 最大值 = \(\frac{e^\gamma}{\zeta(2)}H(\log X)^2\log\log X\approx1.1229\,H(\log X)^2\log\log X\)。
  最大/平均相差 \(\sim e^\gamma\log\log X\to\infty\)，最大/最小相差 \(\sim e^\gamma\log\log X\to\infty\)。这是**一致控制全部 g** 才看得到的极值规律；单纯移位平均（如 PSW 的 \(x,h\) 双平均）或平均值定理不能给 max。
- **定理层级**：P220 是 P219 的即时但锋利推论；不宣称新的筛法、自守形式或解析主线。它满足“无条件正面新定理 / 新定量界”的格式，但仍是**小移位除子相关**层级，不证明孪生素数猜想，也不触及 \(H\) 的 \(1/3\) 门槛。
- **新颖性检索**：本轮未见已发表文献对 \(\max_{g\le X^\delta}\sum_{I}d_2(n)d_2(n+g)\) 给出 \(\sim(e^\gamma/\zeta(2))H\log^2X\log\log X\) 的 a.e.-x 短区间渐近。由于这是 P219 的直接推论，若 P219 的检索覆盖不足，则 P220 的新颖性同受限制；不作 priority claim。

## 4. 独立验证

独立 Referee（全新上下文，只读论文/草稿）复核：
1. \(O(\kappa)\) 的隐含常数是否真的可视为绝对（关键是 \(\delta\le\kappa/100\)、其余为可先固定 \(\eta\) 后取大 \(X\) 吸收的 \(o(1)\)）；
2. Gronwall 定理在 max 上的使用与 \(\log\log(X^\delta)=\log\log X+O(1)\)；
3. \(\sum_{g\le G}\sigma_{-1}(g)=\zeta(2)G+O(\log G)\)；
4. 取极值/求和后误差是否仍一致（尤其最小值在 \(g=1\)、误差因子 \(1+O(\kappa)>0\)）。

**裁定：ACCEPT WITH CORRECTIONS（两主定理正确、无条件，无致命缺口）。** 唯一强制修正是一处中间展示式：原先把
\((e^\gamma+o(1))\log\log G=e^\gamma\log\log X+O(1)\) 写成等式，但 \(o(1)\log\log X\) 不一定为 \(O(1)\)。已改为
\[
 \max_{g\le G}\sigma_{-1}(g)=(e^\gamma+o(1))\log\log G
 =e^\gamma\log\log X\,(1+o(1)),
\]
只需相对误差，后续结论不变。另澄清“最小在 \(g=1\)”是对奇异级数因子 \(C(g)\) 而言；实际 \(A_g\) 的最小位置可能不同，但由一致夹逼仍收敛到同一主项。Referee 确认 \(O(\kappa)\) 的绝对常数成立，max/min/average 三式的夹逼、Gronwall 使用、并集无关性均正确。完整审计：`tmp/round68/audit.md`。

## 5. 论文与台账

- 论文更新：`docs/papers/simultaneous-small-shift-divisor-correlations.md`（Theorem 1.1 改为双参数 \(\varepsilon,\kappa\)，新增 Theorem 1.2 P220 及 §4.5 证明；Abstract 增补极值结论）。
- REPORT：新增 P220 行（**已证**）；P219 行误差参数更新为 \(O(\kappa)\)；台账总数 **250 → 251**（§0、§9.1 标题、README 三处同步）；开放子项 ⏳ 数保持 **74**。
- 本轮无代码/数值改动。已复跑：`python tools/update_site.py` → 13 papers / 14 doc pages / 41 urls；`python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**。全量测试在 #67（同一代码树）已 777 passed in 885.87s；本轮仅 Markdown 改动，因此不重复 15 分钟全量，如实记录。

## 6. 下一步

- P220 只把 P219 推到极值；未解决 P217/P196.1 的小 H 定量 \(U^2\) 缺口。
- 下一轮候选：尝试把“全体小移位一致”与别的权（除子 \(d_k\)、算术级数、或加性组合的谱/能量）拼接；任何候选须先过无条件与 error-budget。
- 仍不满足终止条件：goal 保持 active。
