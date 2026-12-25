# 轮报 #73（goal round 8）：P224 常数优化与最大移位下界 P225

> **后续更新（ROUND74）**：本报告用 \(\rho\to0\) 取极限得到 \(c\to M_\theta^2/2\)。ROUND74 指出 \(\eta=M_\theta\) 可直接取（\(R^4\le H=o(H\log^2X)\)），无需极限；同时把窗口上界从 \(X^{1-\theta}\) 扩展到 \(X/(\log X)^2\)。现行陈述以论文与 ROUND74 为准。

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：优化真实除子相关下界常数；并由 P224 推出最大移位的无条件下界。两项均为真实 \(d_2\) 的单边结论。

## 0. 优化点

ROUND72 的 P224 用了：
- \(\eta=\theta/16\)；
- 粗逐点界 \(d_2^\sharp\le(3/\eta)d_2\)；
- 得到 \(c=\theta^2/4608\)。

本轮回看 P223 的证明，发现：
1. 证明对任意 \(0<\eta\le1/20,\ 4\eta<\theta\) 都成立，不限于 \(\eta=\theta/16\)。
2. 在 \(n\in[X,3X]\) 上，充分大 \(X\) 时系数上界可以改到 \(1/\eta\)：
   \[
   0\le P_m(\log n)\le\max\Bigl\{2,\frac{\log(3X)}{\eta\log X}-2\Bigr\}\le\frac1\eta
   \quad(\log X\ge1/\eta).
   \]
   故 \(0\le d_2^\sharp(n)\le\eta^{-1}d_2(n)\)。
3. \(\eta\) 可以取到接近 \(M_\theta:=\min\{\theta/4,1/20\}\) 的值；取 \(\eta=(1-\rho)M_\theta\)，\(\rho\in(0,1)\)。
4. 点态比较给出 \(d_2(n)d_2(n+g)\ge\eta^2d_2^\sharp(n)d_2^\sharp(n+g)\)；配合 P223（误差≤1/2）得到
   \[
   \sum_I d_2(n)d_2(n+g)\ge \frac{\eta^2}{2}\,\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.
   \]

取 \(\eta=(1-\rho)M_\theta\)，有
\[
 c_{\theta,\rho}:=\frac{(1-\rho)^2M_\theta^2}{2}.
\]
让 \(\rho\to0\)，下界常数可任意接近 \(\frac12M_\theta^2\)；当 \(\theta\le1/5\) 时为 \(\theta^2/32\)，较原先 \(\theta^2/4608\) **提高 144 倍**。这不是改进刻画域，而是实打实的常数优化。

## 1. 更新后的 P224

**定理 P224（优化版）.** 令 \(M_\theta:=\min\{\theta/4,1/20\}\)。对任意 \(\theta\in(0,1/2)\)、\(0<\rho<1\)，取
\[
 \eta=(1-\rho)M_\theta,\qquad c_{\theta,\rho}:=\eta^2/2,
 \qquad \delta=\min\{\eta/4,\kappa_0/100\},
\]
其中 \(\kappa_0>0\) 为绝对小常数（使 P223 误差≤1/2）。则对所有充分大的 \(X\)、任意 \(X^\theta\le H\le X^{1-\theta}\)、一切 \(x\in[X,2X]\)、一切 \(1\le g\le X^\delta\)，
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 \ge c_{\theta,\rho}\,\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.
 \tag{1.1}
\]

## 2. 新增 P225：最大小移位相关下界

由 P224 对所有 \(1\le g\le X^\delta\) 成立，取最大：
\[
 \max_{1\le g\le X^\delta}\sum_I d_2(n)d_2(n+g)
 \ge c_{\theta,\rho}\frac{H(\log X)^2}{\zeta(2)}
   \max_{1\le g\le X^\delta}\sigma_{-1}(g).
\]
由 Gronwall 定理，\(\max_{g\le G}\sigma_{-1}(g)=(e^\gamma+o(1))\log\log G\)，且
\(G=X^\delta\) 给 \(\log\log G=\log\log X+O(1)\)，故
\[
 \max_{1\le g\le X^\delta}\sum_I d_2(n)d_2(n+g)
 \ge c_{\theta,\rho}\frac{e^\gamma}{\zeta(2)}
   H(\log X)^2\log\log X\,(1+o(1)).
 \tag{2.1}
\]
这是真实 \(d_2\) 的无条件极值**下界**；没有匹配上界，因此不是渐近式。

## 3. 证明的合法性说明

- 常数 \(c_{\theta,\rho}\) 只依赖 \(\theta,\rho\)（通过 \(M_\theta,\eta\)）；不依赖 \(X,H,x,g\)。
- P223 的推广形式 \(\eta\in(0,1/20]\) 且 \(4\eta<\theta\)：原证明需要 \(R^4=X^{4\eta}=o(H)\)，这里由 \(4\eta<\theta\le\) 下界指数得 \(R^4=o(X^\theta)=o(H)\)；其余 \(H^2/X=o(H)\)（因 \(H\le X^{1-\theta}\)）、Shiu 二阶矩（\(H\ge X^\theta\)，\(\theta<1/2\)）与格点计数都不受 \(\eta\) 影响。
- 逐点系数上界 (3.8)–(3.9) 需要 \(\log X\ge1/\eta\)，这是对固定 \(\eta\) 取充分大 \(X\) 即可满足的条件。
- 取最大 \(g\) 不受「例外集依赖 \(g\)」问题影响：此处是对一切 \(x\) 的确定性下界，无例外集。

## 4. 与旧 P216/P219 区分

本轮的 P224/P225：
- 只有**下界**，没有上界；不声称 \(d_2(n)d_2(n+g)\) 的主项渐近。
- 不依赖 P215/P216/P222；只由 P223（模型侧）与 \(d_2^\sharp\) 的非负逐点界。
- 不证明孪生素数猜想。

## 5. 台账与验证

- REPORT：P224 行改为优化版；新增 **P225** 行（已证，真实 \(d_2\) 极值下界）；台账总数 **255 → 256**；开放 ⏳ 数保持 74。
- 论文：`docs/papers/model-divisor-correlation-short-intervals.md` Theorem 1.1 推广到任意 \(\eta\)；Corollary 1.2 更新为 \(c_{\theta,\rho}\) 优化版；新增 Corollary 1.3（P225）及证明。
- 独立 Referee：**ACCEPT**。确认任意 \(0<\eta\le1/20,4\eta<\theta\) 的推广、\(1/\eta\) 点态界（充分大 \(X\)）、\(c=\eta^2/2\)、\(M_\theta\) 极限和 Gronwall 极值步均正确；无额外未证输入，仍是真实 \(d_2\) 的单边下界。审计：`tmp/round73/audit.md`。
- 自动验证：`python tools/update_site.py` → 15 papers / 16 doc pages / 48 urls；`python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**。本轮无代码改动，全量 777 passed 沿用 #67 同代码树记录。

## 6. 结论

真实除子相关的无条件对数平方级下界现在有可显式调至 \(\frac12\min\{\theta/4,1/20\}^2\) 的常数，并且取最大移位得到额外的 \(\log\log X\) 下界。这仍是单边、非孪生结果；goal 保持 active。
