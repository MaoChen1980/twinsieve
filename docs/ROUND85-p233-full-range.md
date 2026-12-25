# 轮报 #85（goal round 20）：P233 的移位范围扩至 \(g\le X^{\varepsilon\theta}\)（任意 \(\varepsilon<1/2\)）

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：P233 原写 \(\varepsilon<1/4\)，只因证明中保守地要求 \(Y/d\ge Y^{1/2}\)。实际上只需 \(Y/d\to\infty\)。因此可放宽到所有 \(0<\varepsilon<1/2\)，从而完整覆盖 P227 的全部固定 \(\rho=2\varepsilon<1\) 参数范围。

## Stage 1：现状审计

- P233（ROUND84）对 \(0<\varepsilon<1/4\) 已证：
  \[
  \sum_I d_k(n)d_\ell(n+g)\ge
  \left(c_{k,\ell}(1-2\varepsilon)^K\theta^K\sigma_{-1}(g)-o(1)\right)
  H(\log X)^K.
  \]
- 原证明用 \(d\le g\le Y^{2\varepsilon}\) 和 \(\varepsilon<1/4\Rightarrow Y/d\ge Y^{1/2}\)。但实际上 P232 的渐近只需 \(Z=Y/d\to\infty\)，并不需要 \(Z\ge Y^{1/2}\)。
- 唯一障碍只是对 \(d\le X^{\varepsilon\theta}\) 时 \(S_{k,\ell}(Y/d)\) 渐近的一致性；\(\varepsilon<1/2\) 已足够。

## Stage 2：统一渐近的核查

对固定 \(\eta>0\)，Lemma2.2 的证明（固定 \(D\) 的 Möbius 主项 + 均匀绝对尾项）在 \(Z\in[Y^{1-2\varepsilon},Y]\) 上一致成立，只需 \(Y^{1-2\varepsilon}\to\infty\)。因此当 \(0<\varepsilon<1/2\) 时，
\[
 S_{k,\ell}(Y/d)=
 C_{k,\ell}A_k(Y/d)A_\ell(Y/d)(1+o(1))
\]
对 \(d\le Y^{2\varepsilon}\) 一致成立。参数 \(\varepsilon\to1/2\) 时方括号中的 \((1-2\varepsilon)^K\to0\)，与 \(Y^{1-2\varepsilon}\to\infty\) 但速度变慢一致；对每个**固定** \(\varepsilon<1/2\)，定理仍是非平凡正下界。

## Stage 3：更新后的命题 P233

固定 \(k,\ell\ge2\)、\(0<\theta<1\)、\(0<\varepsilon<1/2\)，令
\(\delta=\varepsilon\theta\)。对所有充分大 \(X\)、所有
\(X^\theta\le H\le X\)、一切 \(x\in[X,2X]\)、一切
\(1\le g\le X^\delta\)：
\[
 \sum_{x<n\le x+H}d_k(n)d_\ell(n+g)
 \ge
 \left(c_{k,\ell}(1-2\varepsilon)^K\theta^K\sigma_{-1}(g)-o(1)\right)
 H(\log X)^K,
 \quad K=k+\ell-2.
 \tag{1}
\]
此即 P233 的完整参数范围。它覆盖 P227 的 \(\rho=2\varepsilon<1\) 全部范围（\(k=\ell=2\)），并推广到所有固定 \(k,\ell\)。

## Stage 4：证明修正

证明文字只改一处：
\[
 d\le g\le X^{\varepsilon\theta}=Y^{2\varepsilon}
 \quad\Longrightarrow\quad
 Y/d\ge Y^{1-2\varepsilon}\to\infty
 \]
（原为 \(Y^{1/2}\)）。P232 的渐近在这里一致可用。其余 gcd 分层、单调性 \(d_{k-1}(da')\ge d_{k-1}(a')\)、\(\sum_{d\mid g}1/d=\sigma_{-1}(g)\) 及 \((1-2\varepsilon)^K\theta^K\) 常数均不变。

## Stage 5：归档、验证、下一轮接口

- 论文 `docs/papers/short-interval-all-divisor-correlations.md`：摘要、Theorem5.1 与证明中的 \(\varepsilon<1/4\) 全部改为 \(\varepsilon<1/2\)；ROUND84 报告同步更新。
- REPORT 的 P233 行同步更新参数；台账仍 **264 条**。
- 独立 Referee 审计：**ACCEPT**。确认对每个固定 \(0<\varepsilon<1/2\)，\(Y/d\ge Y^{1-2\varepsilon}\to\infty\)，Lemma 2.2 一致适用；常数保持正，且完全覆盖 P227 的每个固定 \(0<\rho<1\)。并注明 \(\varepsilon\uparrow1/2\) 时常数趋0、阈值变大，\(\varepsilon=1/2\) 或更大时本论证不适用。审计 `tmp/round85/audit.md`。
- 文献校准：检索到 2026-12-15 的 arXiv:2612.25640v1 声称“On the Proof of the Twin Prime Conjecture”。其正文明确依赖未证的 Hypothesis 7.11（\(\mathrm{H}_{SC}^{gap}\)），并自称不是 \(\mathbb Z\) 上的无条件证明。因此**不计入本台账的已证结果**，也不改变前沿。
- 自动验证：`python tools/update_site.py` → 19 papers / 20 doc pages / 64 urls；`python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**。本轮无代码改动，全量 777 passed 沿用 #67 同代码树记录。
- **下一轮**：继续向真实 \(d_kd_\ell\) 主项渐近/奇偶屏障目标推进；不把本次参数放宽当作主项突破。
