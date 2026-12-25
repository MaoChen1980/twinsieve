# 轮报 #76（goal round 11）：P224/P225 常数可任意接近 \(\theta^2/16\)

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：利用 P223 的误差可任意小而 **\(\delta\) 可相应缩小**，把 P224/P225 的下界常数从固定 \(\theta^2/32\) 提升到可任意接近 \(\theta^2/16\)。仍是真实 \(d_2\) 的单边下界。

## 0. 观察

P223 的误差是 \(1+O(\kappa)\)，其中 \(\kappa>0\) 可任意选，且证明中取
\[
 \delta=\min\left(\frac{\eta}{4},\frac{\kappa}{100}\right).
\]
ROUND75 为得到固定常数而取误差因子 \(1/2\)，只用了 \(1-\rho\ge1/2\)。实际上对任意 \(0<\rho<1\)，可以选 \(\kappa>0\) 使
\[
 \sum_I d_2^\sharp(n)d_2^\sharp(n+g)
 \ge (1-\rho)\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
\]
（只需让 P223 的绝对误差常数乘以 \(\kappa\) 不超过 \(\rho\)）。代价是 \(\delta\) 随 \(\kappa\) 减小；这是常数与移位范围之间的真实权衡。

## 1. 更新后的 P224

对任意固定 \(\theta\in(0,1/2)\) 与 \(0<\rho<1\)，令
\[
 \eta=\frac{\theta}{4}\le\frac18,\qquad
 c_{\theta,\rho}:=(1-\rho)\frac{\theta^2}{16}.
\]
存在 \(\delta=\delta(\theta,\rho)>0\)，使得对所有充分大的 \(X\)、所有
\[
 X^\theta\le H\le\frac{X}{(\log X)^2},
\]
所有 \(x\in[X,2X]\) 及所有 \(1\le g\le X^\delta\)，
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 \ge c_{\theta,\rho}\,
 \frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.
 \tag{1.1}
\]
证明与 ROUND75 相同，只把模型误差参数从保证 \(1/2\) 改为保证 \(1-\rho\)：
\[
 d_2(n)d_2(n+g)\ge \eta^2 d_2^\sharp(n)d_2^\sharp(n+g),
 \qquad \eta^2=\theta^2/16,
\]
故
\[
 \sum_I d_2d_2(\cdot+g)
 \ge \eta^2(1-\rho)\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
 =c_{\theta,\rho}\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.
\]
令 \(\rho\to0\)，下界常数可任意接近 \(\theta^2/16\)。固定因子 \(1/2\) 时的旧常数 \(\theta^2/32\) 保留为特例。

**P224a（固定范围版）.** 若要求 \(\delta\) 只依赖 \(\theta\) 而不依赖额外精度 \(\rho\)，则 ROUND75 的
\(c_\theta=\theta^2/32\) 仍然有效（取误差≤1/2）。两者并不冲突：更高的常数需要更小的 \(\delta\)。

## 2. P225 最大移位下界

同一 \(\theta,\rho,c_{\theta,\rho},\delta\)，取最大 \(g\)：
\[
 \max_{1\le g\le X^\delta}\sum_I d_2(n)d_2(n+g)
 \ge c_{\theta,\rho}\frac{H(\log X)^2}{\zeta(2)}
   \max_{1\le g\le X^\delta}\sigma_{-1}(g)
 =c_{\theta,\rho}\frac{e^\gamma}{\zeta(2)}
 H(\log X)^2\log\log X\,(1+o(1)).
 \tag{2.1}
\]
令 \(\rho\to0\) 可任意接近 \(\theta^2/16\cdot e^\gamma/\zeta(2)\) 的主项。

## 3. 仅就本论证的常数上限

本文方法给出 \(d_2(n)\le\eta^{-1}d_2^\sharp(n)\) 的反向逐点比较，因此乘积下界系数最大为 \(\eta^2\)。在约束 \(4\eta\le\theta\) 下，\(\eta\le\theta/4\)，所以本方法至多给出
\[
 \eta_{\max}^2=\theta^2/16.
\]
当前结果令 \(\rho\to0\) 可在极限中任意接近这一系数（不取到 \(\rho=0\)），因此已饱和**这条逐点比较 + 固定 CRT 截断论证**的系数。这只是对本证明路径的上界，不是对真实除子相关最优常数的断言；粗的 \(O(1)\) CRT 误差账或逐点 majorant 仍可能改进。

## 4. 诚实边界

- 仍是真实 \(d_2\) 的单边下界；没有上界、不是渐近。
- P223/P224/P225 不依赖 P215/P216/P222；也不证明孪生素数猜想。
- \(\rho\to0\) 时 \(\delta(\theta,\rho)\to0\)，故无限接近 \(\theta^2/16\) 的代价是 shift 幂范围收缩；不存在已证的“固定 \(\delta\) 且常数达到 \(\theta^2/16\)”的陈述。

## 5. 台账、论文与验证

- 论文 `docs/papers/model-divisor-correlation-short-intervals.md`：Corollary 1.2–1.3 参数化为 \(c_{\theta,\rho}=(1-\rho)\theta^2/16\)；\(\theta^2/32\) 记为 \(\rho=1/2\) 的固定范围特例。
- REPORT：P224/P225 行更新为参数化最终版；台账仍 **256 条**。
- 独立 Referee 审计：**ACCEPT WITH CORRECTIONS（只修正 saturation 措辞）**。确认：对固定 \(\rho>0\)，取 \(\kappa_0\) 使绝对 \(O(\kappa)\) 常数乘 \(\kappa_0\le\rho\)，则 \(\eta=\theta/4\) 给 \(c_{\theta,\rho}=(1-\rho)\theta^2/16\)，且 \(\delta=\min(\theta/16,\kappa_0/100)>0\) 依赖 \((\theta,\rho)\)；\(\rho\to0\) 是常数的极限过程而 \(\delta\) 随之缩小，不是对 \(\rho\) 一致。确认 \(\theta^2/16\) 只是本论证的系数上限，不是对真实相关或所有方法的最优性断言。全部采纳；审计 `tmp/round76/audit.md`。
- 自动验证：`python tools/update_site.py` → 15 papers / 16 doc pages / 51 urls；`python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**。本轮无代码改动，全量 777 passed 沿用 #67 同代码树记录。
