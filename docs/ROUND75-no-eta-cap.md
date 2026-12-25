# 轮报 #75（goal round 10）：去掉 \(\eta\le1/20\) 的人为上限，常数统一为 \(\theta^2/32\)

> **后续更新（ROUND76）**：\(\theta^2/32\) 是取误差因子 \(1/2\) 的固定版。ROUND76 利用 P223 的误差可任意小而 \(\delta\) 可相应缩小，使常数可任意接近更优的 \(\theta^2/16\)。本页的 \(\theta^2/32\) 仍是“\(\delta\) 只依赖 θ”的合法特例。

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：P223–P225 的纯代数模型证明不需 MRTT 的 \(\eta\le1/20\) 相关估计；允许 \(\eta\le1/8\) 后，P224/P225 的常数对所有 \(\theta\in(0,1/2)\) 统一为 \(\theta^2/32\)。仍是真实 \(d_2\) 的单边下界。

## 0. 为什么还能放宽

MRTT-I 的 \(d_2^\sharp\) 公式原始条款限制 \(0<\eta\le1/20\)，是为了其 Gowers 相关估计。P223 的证明**没有使用**任何 \(d_2-d_2^\sharp\) 的 discorrelation / 相关性定理；只用：

- \(P_m\) 的显式定义与初等求和；
- 一致 Euler 和（纯代数 + \(\mu\)-和）；
- Shiu 对真实除数函数 \(\tau\) 的二阶矩；
- CRT 格点计数。

因此 \(\eta\) 的上限可以放宽到只需保证证明中代数式有意义的范围。取
\[
0<\eta\le\frac18,\qquad 4\eta\le\theta.
\]
此时 \(r=\eta\log X\) 不接近0，\(v=t/r-2\ge2+o(1)\)，所有估计照旧成立。

## 1. 精确公式与统一常数

对任意 \(\theta\in(0,1/2)\) 取
\[
 \eta=\frac{\theta}{4}\le\frac18.
\]
则 \(4\eta=\theta\)，且
\[
 R^4=X^{4\eta}=X^\theta\le H=o\bigl(H(\log X)^2\bigr).
\]
由 P223（任意 \(0<\eta\le1/8\)）有
\[
 \sum_I d_2^\sharp(n)d_2^\sharp(n+g)
 =\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2\bigl(1+O(\kappa)\bigr).
\]
取绝对小 \(\kappa_0\) 使误差≤1/2。又对 \(n\in[X,3X]\)、充分大 \(X\)，
\[
 0\le d_2^\sharp(n)\le\frac1\eta d_2(n)
\]
（用 \(P_m\le1/\eta\)，因 \(\log X\ge1/\eta\)）。故
\[
 d_2(n)d_2(n+g)\ge\eta^2 d_2^\sharp(n)d_2^\sharp(n+g).
\]
合并得
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 \ge \frac{\eta^2}{2}\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
 =\frac{\theta^2}{32}\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.
 \tag{1.1}
\]
因此 ROUND74 的分段常数（\(\theta\le1/5\) 用 \(\theta^2/32\)，否则 \(1/800\)）统一为
\[
 c_\theta=\frac{\theta^2}{32}\qquad(0<\theta<1/2),
\]
且不再需要 MRTT 的 \(\eta\le1/20\) 上限。条件仍是
\(X^\theta\le H\le X/(\log X)^2\)、一切 \(x\in[X,2X]\)、一切
\(1\le g\le X^\delta\)。

## 2. P225 同步

同样，取最大 \(g\) 并用 Gronwall：
\[
 \max_{1\le g\le X^\delta}\sum_I d_2(n)d_2(n+g)
 \ge \frac{\theta^2}{32}\frac{e^\gamma}{\zeta(2)}
 H(\log X)^2\log\log X\,(1+o(1)).
 \tag{2.1}
\]
窗口域和 \(\delta\) 与 P224 相同。

## 3. 检查点（为什么合法）

1. \(d_2^\sharp\) 的公式对任意固定 \(\eta>0\) 都有定义；放大的 \(\eta\) 只是使 \(R\) 变大，\(P_m\) 仍非负（因 \(1/\eta>8>2\)）。
2. 一致模型 Euler 和证明只用到 \(v=t/r-2\asymp_\eta1\)、\(d\le g\le X^\delta<R\) 及 \(t^2/R=o(t)\)；取 \(\eta=\theta/4\)、\(\delta\le\eta/4\) 后这些成立。
3. 无 MRTT 的误差/相关性输入，故不需 \(1/20\) 的许可。
4. 点态界 \(d_2^\sharp\le\eta^{-1}d_2\) 取 \(\eta=\theta/4\) 得 \(4/\theta\) 倍 \(d_2\)，常数 \(c_\theta\) 随 \(\theta\to0\) 变小，符合预期。

## 4. 意义

- 同一个下界框架的常数被进一步统一并改进：对 \(\theta>1/5\)，旧常数 \(1/800\) 被 \(\theta^2/32\) 替代（在 \(\theta\to1/2\) 时提高约 6.25 倍）。
- 这不是新的估计机制，而是识别出证明对 MRTT 参数范围的依赖是表面上的。
- 仍是真实 \(d_2\) 的单边下界；无上界，不是孪生证明。

## 5. 台账、论文与验证

- 论文 `docs/papers/model-divisor-correlation-short-intervals.md`：定义与 Theorem 1.1 参数改为 \(0<\eta\le1/8\)；Corollary 1.2–1.3 统一为 \(c_\theta=\theta^2/32\)。
- REPORT：P224/P225 行更新为统一常数；台账仍 **256 条**。
- 独立 Referee 审计：**ACCEPT**。确认 \(0<\eta\le1/8\) 时 \(v\ge6\)、模型引理与点态界成立；确认 P223 证明无隐性 MRTT-I 相关性输入（应表述为把同一显式公式用在原相关性范围之外）；确认 \(\eta=\theta/4\) 给 \(c_\theta=\theta^2/32\) 对所有 \(\theta\in(0,1/2)\)。审计：`tmp/round75/audit.md`。
- 自动验证：`python tools/update_site.py` → 15 papers / 16 doc pages / 49 urls；`python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**。本轮无代码改动，全量 777 passed 沿用 #67 同代码树记录。
