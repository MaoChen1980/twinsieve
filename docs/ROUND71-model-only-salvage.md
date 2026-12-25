# 轮报 #71（goal round 6）：从撤回稿中救出有效的模型侧定理 P223

> **后续更新（ROUND74）**：P223 现已推广到任意 \(0<\eta\le1/20,\ 4\eta\le\theta\) 与窗口上界 \(X/(\log X)^2\)；现行陈述见论文 Theorem 1.1 与 ROUND74。本页保留初版记录。

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：P215 反例撤回 P216/P219–P221 后，把其中**不依赖 P215** 的模型侧计算独立出来，证明一个完整、无条件、关于 MRSTT 近似 \(d_2^\sharp\) 的正面定理。它不恢复 \(d_2\) 的相关定理。

## 0. 为什么本轮做这个

ROUND70 的撤回没有否定 P219 中的全部数学内容：其中

- 一致模型 Euler 和（原 Lemma 3.2）；
- 端点冻结误差（Shiu 二阶矩）；
- CRT 格点计数

都不依赖被证伪的普适对偶 Gowers 上界。把它们从失效的整条证明中剥离，可以直接得到一个关于显式函数 \(d_2^\sharp\) 的完整定理，并且比原 P219 内的模型部分更强：**H 可短到任意固定 \(X^\theta\) (\(\theta>0\))，且对一切 \(x\in[X,2X]\)，无例外集。**

## 1. P223：近似函数的短区间相关定理

对 \(0<\eta\le1/20\)，记 \(R=X^\eta\)，\(r=\log R\)，并定义（MRTT-I 的 \(k=2\) 近似）
\[
 P_m(t)=
 \begin{cases}
 2,&m\le R,\\
 t/r-2,&R<m\le R^2,\\
 0,&m>R^2,
 \end{cases}
 \qquad
 d_2^\sharp(n):=\sum_{\substack{m\mid n\\m\le R^2}}P_m(\log n).
 \tag{1.1}
\]

**定理 P223.** 对任意固定 \(\theta\in(0,1/2)\) 与任意 \(\kappa>0\)，取
\[
 \eta:=\min\{\theta/16,1/20\}=\theta/16,\qquad
 \delta:=\min\{\eta/4,\kappa/100\}.
\]
则对所有充分大的 \(X\)、任意 \(X^\theta\le H\le X^{1-\theta}\)、任意 \(x\in[X,2X]\) 和任意整数 \(1\le g\le X^\delta\)，一致有
\[
 \sum_{x<n\le x+H}d_2^\sharp(n)d_2^\sharp(n+g)
 =\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2\bigl(1+O(\kappa)\bigr).
 \tag{1.2}
\]
这里 \(O(\kappa)\) 的隐含常数为绝对常数；证明不需要例外集，且**不使用 P215/P216/P222 中的任何一步**。

## 2. 证明的四个独立支柱

### 2.1 一致模型 Euler 和（核心，严格）

对 \(t=\log x\)、\(x\in[X,2X]\)、\(1\le g\le X^\delta\) 定义
\[
 S_g(t):=\sum_{\substack{m,m'\le R^2\\(m,m')\mid g}}
 P_m(t)P_{m'}(t)\frac{(m,m')}{mm'}.
\]
证明（论文 §2）：
\[
 S_g(t)=\frac{\sigma_{-1}(g)}{\zeta(2)}t^2
 \left(1+O(\delta)+O_\eta\!\left(\frac{\sigma_0(g)}R\right)+O\!\left(\frac1t\right)\right).
 \tag{2.1}
\]
关键步骤：设 \(m=da,m'=db\)，\((a,b)=1\)；用 \(\mu\) 展开互素，令
\(B_d(e)=\frac1e\sum_{a\ge1}P_{dea}(t)/a\)。分 \(de\le R\) 与 \(R<de\le R^2\)：
\[
 B_d(e)=\frac1e[t-2\log(de)+2\gamma+O_\eta(de/R)]\quad(de\le R),
 \]
\[
 B_d(e)=O_\eta(t/e)\quad(R<de\le R^2).
\]
设 \(A_d=t-2\log d+2\gamma\)，分裂求和并延拓 \(\mu\)-和，误差 \(O(t²d/R)\)，主项
\(A_d²/\zeta(2)+O(t)\)。代入 \(d\le g\le X^\delta\) 得
\(\sum_{d|g}A_d²/d=t²\sigma_{-1}(g)(1+Oδ)+O(tσ_{-1}(g))\)；再除以主项并吸收
\(t²/R=o(t)\) 得 (2.1)。

### 2.2 端点冻结（Shiu 二阶矩）

定义 \(d_{2,x}^\sharp(n)=\sum_{m|n}P_m(\log x)\)。对 \(n\in I\)，
\[
 |d_2^\sharp(n)-d_{2,x}^\sharp(n)|\ll_\eta\frac H{Xr}\tau(n),\quad
 |d_2^\sharp(n+g)-d_{2,x}^\sharp(n+g)|\ll_\eta\frac H{Xr}\tau(n+g).
\]
这里用 \(g\le X^\delta\le H\)。Shiu 二阶矩给
\(\sum_{y<n\le y+H}\tau(n)^2\ll_\theta H(\log X)^3\)（\(y\in[X,3X]\)），
Cauchy–Schwarz 后
\[
 \text{冻结总差}\ll_\eta\frac{H²(\log X)²}{X\eta}
 =o(H(\log X)²)
\]
因为 \(H\le X^{1-\theta}\)。**这一步不需要任何 Gowers 输入。**

### 2.3 CRT 格点计数

展开 \(d_{2,x}^\sharp(n)d_{2,x}^\sharp(n+g)\)：同余
\(n\equiv0\pmod m,\ n\equiv g\pmod{m'}\) 有解当且仅当
\((m,m')\mid g\)，解数
\[
 H\frac{(m,m')}{mm'}+O(1).
\]
故冻结合计 \(=H S_g(\log x)+O_\eta(R^4)\)。取 \(H\ge X^\theta\)，
\(R^4=X^{4\eta}=X^{\theta/4}=o(H)\)。

### 2.4 误差吸收

设 \(C_\eta\) 为 (2.1) 中 \(O_\eta(\sigma_0(g)/R)\) 的常数；用基本界
\(\sigma_0(g)\le2\sqrt g\) 与 \(g\le X^\delta\le X^{\eta/4}\)：
\[
 C_\eta\frac{\sigma_0(g)}R
 \le2C_\eta X^{\delta/2-\eta}\le2C_\eta X^{-7\eta/8}\to0.
\]
\(\delta\le\kappa/100\) ⇒ \(O(\delta)=O(\kappa)\)（绝对常数）；
\(O(1/\log X)\) 与 \(O_\eta(\sigma_0(g)/R)\) 对充分大 \(X\) 可压到 \(\kappa\)；
并用 \(\log x=\log X+O(1)\) 得 (1.2)。

## 3. 为何能到任意短 \(H\ge X^\theta\)

原 P216/P219 需要 \(H\ge X^{1/3+\epsilon}\) 是因为 MRSTT 的定量 \(U²\) 小性只在那个范围至 a.e.-x 可由其定理供给；模型侧证明没有使用该输入。这里只需：

- \(R^4=X^{4\eta}=o(H)\)，取 \(\eta<\theta/4\) 即够；
- Shiu 二阶矩适用于所有 \(H\ge X^\theta\)（\(\theta<1/2\)）；
- 冻结误差 \(H²/X=o(H)\)，由 \(H\le X^{1-\theta}\) 保证。

因此 \(H\) 可短到任意固定多项式长度。代价：\(\delta\asymp\theta\)，若 \(H\) 很短则一致 shift 范围也小。

## 4. 不能做什么（诚实边界）

P223 **只是关于近似 \(d_2^\sharp\)**，不是关于真实 \(d_2\) 的定理。要恢复 P216/P219，必须另外估计两个交叉项
\[
 \sum_I (d_2-d_2^\sharp)(n)d_2(n+g),\qquad
 \sum_I d_2^\sharp(n)(d_2-d_2^\sharp)(n+g).
\]
被撤回的 P215 普适对偶 Gowers 界不能用于此处；本轮没有给出替代。除此之外，P212 的模型计算、MRSTT 的 U² 输入及 P213/P214/P218 等未受影响。

## 5. 论文、台账与验证

- 新论文：`docs/papers/model-divisor-correlation-short-intervals.md`（含完整证明，独立于被撤回的 P215/P216）。旧 P219 论文保持 RETRACTED。
- REPORT 新增 **P223** 行（已证，模型侧）；台账总数 253 → **254**；开放 ⏳ 数保持 74。
- 独立 Referee 对 P223 的审计：**ACCEPT WITH CORRECTIONS**（无实质缺口）。两条强制修正已采纳：(a) CRT 边界 \(O(R^4)\) 写成 \(O_\eta(R^4)\)；(b) 吸收前明确乘上 \(O_\eta\) 的常数 \(C_\eta\)，即令 \(C_\eta\sigma_0(g)/R\le\kappa\)，阈值依赖 \(\theta,\kappa\)，但最终 \(O(\kappa)\) 的隐含常数仍为绝对常数。完整审计：`tmp/round71/audit.md`。
- 自动验证：`python tools/update_site.py` → 15 papers / 16 doc pages / 46 urls；`python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**。本轮无代码改动，全量 777 passed 沿用 #67 的同一代码树记录。

## 6. 结论

即便在 P215 被反例证伪之后，仍有一个无条件正面定理存活：MRSTT 两重除子近似 \(d_2^\sharp\) 的短区间两点相关，在任意固定短区间 \(H\ge X^\theta\) 上对一切 \(x\) 和多项式范围的所有移位一致成立。它不是孪生证明，也不把 \(d_2\) 原定理恢复；goal 保持 active。
