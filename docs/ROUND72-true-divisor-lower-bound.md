# 轮报 #72（goal round 7）：从模型定理得到真实除子相关的无条件下界（P224）

> **后续更新（ROUND73）**：本报告给出的是初版常数 \(c(\theta)=\theta^2/4608\)。ROUND73 将逐点界从 \(3/\eta\) 改进为 \(1/\eta\)，并允许 \(\eta\to\min\{\theta/4,1/20\}\)，把常数提高到可任意接近 \(\frac12\min\{\theta/4,1/20\}^2\)（\(\theta\le1/5\) 时为 \(\theta^2/32\)），并新增最大移位下界 P225。本页保留初版推导作历史记录；现行陈述以论文 Corollary 1.2–1.3 与 ROUND73 为准。

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：P223 给出 \(d_2^\sharp\) 的模型相关；因为 \(d_2^\sharp\) 是非负且逐点受常数倍 \(d_2\) 控制，可推出**关于真实 \(d_2\) 的无条件下界**。这是本轮新的正面定理。

## 0. 结果

**定理 P224（存在形式）. ** 对任意固定 \(0<\theta<1/2\)，存在 \(\delta=\delta(\theta)>0\) 和有效常数 \(c(\theta)>0\)（例如可取 \(c(\theta)=\theta^2/4608\)，见下），使得对所有充分大的 \(X\)、任意
\[
 X^\theta\le H\le X^{1-\theta},
\]
任意 \(x\in[X,2X]\) 和任意整数 \(1\le g\le X^\delta\)，有
\[
 \sum_{x<n\le x+H} d_2(n)d_2(n+g)
 \ge c(\theta)\,\frac{\sigma_{-1}(g)}{\zeta(2)}\,H(\log X)^2.
 \tag{0.1}
\]
特别地，对每个固定的 \(\theta>0\)，该下界在 \(H\ge X^\theta\) 的全部短区间上一致成立。它是**单边下界**，不是渐近式；不证明孪生素数猜想。

## 1. 证明（两行核心 + 常数选择）

沿用 P223 的记号：\(\eta=\min\{\theta/16,1/20\}=\theta/16\)，
\[
 \delta=\min\{\eta/4,\kappa/100\},
\]
其中 \(\kappa>0\) 是 P223 的误差参数。要得到下界，固定足够小的 \(\kappa_0>0\)。

对 \(n\in[X,3X]\)，有系数逐点上界
\[
 0\le P_m(\log n)\le
 2+\frac{\log(3X)}{\eta\log X}
 \le 2+\frac{1+2/\log X}{\eta}
 \le\frac3\eta
 \qquad(\eta\le1/20,\ X\gg1),
\]
故
\[
 0\le d_2^\sharp(n)\le\frac3\eta\sum_{m\mid n}1
 =\frac3\eta d_2(n).
 \tag{1.1}
\]
于是对 \(n\in I=(x,x+H]\)（因 \(g\le H\le X^{1-\theta}\)，有 \(n+g\in[X,3X]\)）：
\[
 d_2(n)d_2(n+g)\ge \frac{\eta^2}{9}\,
 d_2^\sharp(n)d_2^\sharp(n+g).
 \tag{1.2}
\]
由 P223 的误差形式，取绝对常数 \(C_0>0\) 使
\[
 \sum_I d_2^\sharp(n)d_2^\sharp(n+g)
 \ge \bigl(1-C_0\kappa\bigr)
  \frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.
\]
因为 \(C_0\) 为绝对常数（P223 的 \(O(\kappa)\) 常数为绝对），可取
\(\kappa_0>0\) 使 \(C_0\kappa_0\le1/2\)，从而
\[
 \sum_I d_2^\sharp(n)d_2^\sharp(n+g)
 \ge \frac12\,\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.
\]
代回 (1.2)，注意 \(\eta=\theta/16\)，得
\[
 \sum_I d_2(n)d_2(n+g)
 \ge \frac{\eta^2}{18}\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
 =\frac{\theta^2}{4608}\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.
\]
取该 \(\delta=\min\{\eta/4,\kappa_0/100\}\)、\(c(\theta)=\theta^2/4608\)，即得 (0.1)。\(\square\)

**常数说明**：\(\theta^2/4608\) 是直接读数，未优化；\(C_0\) 的绝对值未被显式写出，因此最优数值常数留给后续。关键是正性与 \(X^{1-\theta}\) 的窗口上界允许常数吸收。

## 2. 意义

- 这是关于**真实 \(d_2\)** 的无条件结论：在任意固定多项式短区间 \(H\ge X^\theta\) 上，对所有 \(x\) 及所有 \(1\le g\le X^{\delta(\theta)}\) 一致有猜想主项同阶的下界。
- 与 trivial \(d_2(n)d_2(n+g)\ge4\) 仅给 \(O(H)\) 相比，这里给出 \(\asymp H(\log X)^2\sigma_{-1}(g)/\zeta(2)\) 的**对数平方级**下界。
- 方法是“非负近似 + 逐点比较 + 正性平方”，完全避开了被证伪的对偶 Gowers 上界。代价是常数远小于 1，且没有上界。
- 这不是孪生定理：\(d_2\) 的除数相关下界不能推出素数对；也不会恢复 P216/P219。

## 3. 与 P223 的关系

P223 是模型侧精确渐近；P224 是它关于真实 \(d_2\) 的立即正性推论。二者均为无条件定理；P224 没有使用 P215/P216/P222，也没有使用 MRSTT 的 discorrelation 输入。P223 的证明只依赖：

- \(d_2^\sharp\) 的显式定义；
- 初等除数/格点计数；
- Shiu 二阶矩；
- 一致模型 Euler 和。

## 4. 台账与归档

- 新定理 **P224** 入 REPORT §9.1（已证）；台账总数 254 → **255**；开放子项数保持 74。
- 论文 `docs/papers/model-divisor-correlation-short-intervals.md` 增加 Corollary 1.2 与 §3.1 证明、Abstract 更新。
- 独立 Referee 的 P224 复核：**ACCEPT（仅轻微端点说明）**。确认逐点 \(0\le d_2^\sharp\le(3/\eta)d_2\) 在 \(n\in[X,3X]\)、\(\eta\le1/20\) 成立；确认用 \(C_{\rm abs}\kappa_0\le1/2\) 取小误差参数后得 \(c(\theta)=\theta^2/4608\)；确认只给真实 \(d_2\) 的单边下界。端点说明：\(n+g\le2X+2X^{1-\theta}\le3X\) 需 \(X^\theta\ge2\)（充分大 \(X\) 即可；或把上端改到 \(4X\)）。完整审计 `tmp/round72/audit.md`。
- 自动验证：`python tools/update_site.py` → 15 papers / 16 doc pages / 47 urls；`python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**。本轮无代码改动，全量 777 passed 沿用 #67 同代码树记录。

## 5. 下一步

- 若要把 P224 升级为**上界/渐近**，需要控制 \(d_2-d_2^\sharp\) 的交叉项，或为真实 \(d_2\) 构造可用的上近似；不能再用已撤回的 P215。
- P223/P224 的 \(H\ge X^\theta\) 下界域已是任意固定多项式短区间；但其位移范围 \(X^\delta\) 与常数均随 \(\theta\) 变差。优化常数/范围是后续定量任务，不是本轮主张。
