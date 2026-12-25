# 轮报 #74（goal round 9）：P224/P225 精确常数与窗口上界扩展

> **后续更新（ROUND75）**：本报告的 \(c_\theta=M_\theta^2/2\) 有分段（\(\theta\le1/5\) 为 \(\theta^2/32\)，否则 \(1/800\)），因为仍沿用了 \(\eta\le1/20\)。ROUND75 指出该上限在模型证明中无必要，允许 \(\eta\le1/8\) 并取 \(\eta=\theta/4\)，从而对**所有** \(\theta\in(0,1/2)\) 统一有 \(c_\theta=\theta^2/32\)。现行陈述以论文与 ROUND75 为准。

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：将 P224/P225 从“常数可取任意接近、窗口 ≤X^{1−θ}”收紧为**精确常数**与**窗口可到 \(X/(\log X)^2\)**。仍是真实 \(d_2\) 的单边下界。

## 0. 两个改进

### 0.1 无需取极限：\(\eta\) 可取到边界

之前要求 \(4\eta<\theta\) 才能说 \(R^4=X^{4\eta}=o(H)\)。实际上当
\(4\eta\le\theta\) 时，
\[
 R^4=X^{4\eta}\le X^\theta\le H,
\]
于是 \(R^4=O(H)=o(H(\log X)^2)\)，相对于主项仍可吸收。因此可以在 P223 的证明中取
\[
 \eta=M_\theta:=\min\left\{\frac{\theta}{4},\frac1{20}\right\},
\]
无需引入 \(\rho\to0\) 的极限。由逐点界 \(d_2^\sharp(n)\le\eta^{-1}d_2(n)\) 与 P223 的 \(1/2\) 主项下界，得到
\[
 c_\theta:=\frac{M_\theta^2}{2}.
\]
显式地：
\[
 c_\theta=\begin{cases}
 \theta^2/32,&0<\theta\le1/5,\\
 1/800,&1/5<\theta<1/2.
 \end{cases}
\]

### 0.2 窗口上界扩展到 \(X/(\log X)^2\)

原 P223/P224 用对称上界 \(H\le X^{1-\theta}\)，只是为了冻结误差
\(H^2(\log X)^2/(X\eta)=o(H(\log X)^2)\)。这个条件实际只需
\(H/(X\log^2 X)=o(1)\)（乘上 log 因子）。因此取
\[
 X^\theta\le H\le \frac{X}{(\log X)^2}
\]
即可：冻结误差为 \(O_\eta(H/(\log X)^2)=o(H)\)；同时 \(g\le H\) 与
\(n+g\le2X+2H\le3X\) 仍成立（对充分大 \(X\)）；Shiu 二阶矩仍由
\(H\ge X^\theta\) 满足。于是 P224/P225 的窗口上界推广到 \(X/(\log X)^2\)。

## 1. 精确化后的 P224

**定理 P224（最终形式）.** 设 \(0<\theta<1/2\)，
\(M_\theta=\min\{\theta/4,1/20\}\)，\(c_\theta=M_\theta^2/2\)。
取 \(\eta=M_\theta\) 以及足够小的绝对 \(\kappa_0>0\) 使 P223 的误差不超过 \(1/2\)，并令
\(\delta=\min\{\eta/4,\kappa_0/100\}\)。则对所有充分大的 \(X\)、任意
\[
 X^\theta\le H\le \frac{X}{(\log X)^2},
\]
任意 \(x\in[X,2X]\) 及任意 \(1\le g\le X^\delta\)，
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 \ge c_\theta\,\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.
 \tag{1.1}
\]

**证明**：在 \(n\in[X,3X]\)、\(X\) 充分大时 \(0\le d_2^\sharp(n)\le\eta^{-1}d_2(n)\)；故
\(d_2(n)d_2(n+g)\ge\eta^2d_2^\sharp(n)d_2^\sharp(n+g)\)。用 Theorem 1.1（现允许 \(4\eta\le\theta\) 与窗口上界 \(X/(\log X)^2\)）取误差≤1/2，得模型和下界 \(\ge\frac12 C(g)H\log^2X\)；相乘得 \(c_\theta=\eta^2/2\)。\(\square\)

## 2. P225 同步精确化

对 (1.1) 取 \(1\le g\le X^\delta\) 的最大值：
\[
 \max_{1\le g\le X^\delta}\sum_I d_2(n)d_2(n+g)
 \ge c_\theta\frac{H(\log X)^2}{\zeta(2)}
   \max_{1\le g\le X^\delta}\sigma_{-1}(g)
 =c_\theta\frac{e^\gamma}{\zeta(2)}H(\log X)^2\log\log X(1+o(1)).
 \tag{2.1}
\]
与 P224 同窗口域 \(X^\theta\le H\le X/(\log X)^2\)、同一切 \(x\)、同 \(\delta\)。仍只给下界，无匹配上界。

## 3. 相比 ROUND73 的精确增量

| 项 | ROUND73 | ROUND74 |
|---|---|---|
| 下界常数 | \((1-\rho)^2M_\theta^2/2\)，取极限 | **精确 \(M_\theta^2/2\)** |
| 窗口上界 | \(X^{1-\theta}\) | **\(X/(\log X)^2\)** |
| 参数 | 额外 \(\rho\) 与极限 | 无需极限；直接 \(\eta=M_\theta\) |

\(R^4\le H\)（不再严格 \(o(H)\)）仍可吸收，因为主项是 \(H(\log X)^2\)。这消除了 ROUND73 为避免边界而引入的不必要损失。

## 4. 诚实边界

- 真实 \(d_2\) 的结论仍是**单边下界**；没有上界，不构成渐近。
- 不依赖 P215/P216/P222；不证明孪生素数猜想。
- 窗口上界 \(X/(\log X)^2\) 仍不是全范围（全范围需处理冻结误差至 \(H=X\)）；下界 \(X^\theta\) 仍是任意固定多项式小窗口，\(\theta\to1/2\) 不覆盖。

## 5. 台账、论文与验证

- 论文 `docs/papers/model-divisor-correlation-short-intervals.md`：Theorem 1.1 改为 \(4\eta\le\theta\)、窗口上界 \(X/(\log X)^2\)；Corollary 1.2–1.3 改为精确 \(c_\theta\) 与新区间。
- REPORT：P224/P225 行更新为最终形式（无新增台账，总数仍 256）。
- 独立 Referee 审计：**ACCEPT**（无需修正）。确认 \(4\eta=\theta\) 时 \(R^4=O_\eta(H)\) 对主项 \(H(\log X)^2\) 可吸收；确认 \(H\le X/(\log X)^2\) 足以令冻结误差为 \(o(H\log^2X)\)，且 \(g\le H\)、\(n+g\le3X\)、Shiu 条件仍满足；确认精确 \(c_\theta\) 与 P225。审计：`tmp/round74/audit.md`。
- 自动验证：`python tools/update_site.py` → 15 papers / 16 doc pages / 48 urls；`python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**。本轮无代码改动，全量 777 passed 沿用 #67 同代码树记录。
