# 轮报 #81（goal round 16）：\(d_3(n)d_3(n+g)\) 的短区间下界 P230

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：把 P229 的截断卷积 minorant 从 \(d_3d_2\) 推到 \(d_3d_3\)。关键新步骤是对加权互素和使用 Möbius 反演、Selberg–Delange 渐近和绝对收敛尾项，得到正的 \((\log Y)^4\) 下界。

## Stage 1：现状与瓶颈

- 已证 P227（\(d_2d_2\) 下界）、P229（\(d_3d_2\) 下界，union bound）。
- \(d_3d_3\) 的加性除子主项渐近是公开难题；本轮只求**同阶下界**。
- P229 的简单 union bound 对两侧都是 \(d_2\) 权重时系数 \(4\sum_pp^{-2}>1\) 失效。唯一瓶颈：带权互素和
\[
 S(Y)=\sum_{\substack{a,b\le Y\\(a,b)=1}}\frac{d_2(a)d_2(b)}{ab}
\]
必须仍为正的 \((\log Y)^4\) 阶。

## Stage 2：桥梁

- 使用截断卷积 minorant \(g_{3,Y}(n)=\sum_{d|n,d\le Y}d_2(d)\le d_3(n)\)。
- 使用 Möbius 反演
\[
  S(Y)=\sum_{d\le Y}\mu(d)A_d(Y)^2,\qquad
  A_d(Y)=\sum_{\substack{a\le Y\\d|a}}\frac{d_2(a)}a.
\]
- 用 Selberg–Delange（无条件下）求 \(A_d(Y)\) 的主项：
\[
  A_d(Y)=\frac{c_d}{2}(\log Y)^2+O_d(\log Y),\qquad
  c_d=\prod_{p|d}\left(1-(1-1/p)^2\right)
\]
（\(d\) squarefree）。
- 用 \(d_2(pm)\le2d_2(m)\) 得 \(A_d(Y)\le 2^{\omega(d)}A(Y)/d\)，控制 Möbius 和的绝对尾项。

## Stage 3：命题 P230 与对抗性快检

**定理 P230.** 对每个固定 \(0<\theta<1\)，所有充分大 \(X\)、所有
\(X^\theta\le H\le X\)、一切 \(x\in[X,2X]\)、一切整数 \(g\ge1\)，
\[
 \sum_{x<n\le x+H}d_3(n)d_3(n+g)
 \ge \frac{\theta^4}{640}H(\log X)^4
 -O_\theta(H(\log X)^3).
 \tag{3.1}
\]

快检：

- 无奇偶屏障、无未证猜想；Selberg–Delange 是已证定理。
- \(g\) 不设上界；由所有互素对 \((a,b)\) 都满足 \((a,b)|g\)，故主和下界与 \(g\) 无关。
- 不声称 \(d_3d_3\) 的渐近或最优常数。
- 极端小 \(Y\) 由“充分大 \(X\)”排除；误差 \(O(H\log^2X)\) 已被 \(O(H\log^3X)\) 吸收。

## Stage 4：证明

令 \(Y=\sqrt H\)。展开 minorant 乘积并用 CRT：
\[
 \begin{aligned}
 \sum_{n\in I}g_{3,Y}(n)g_{3,Y}(n+g)
 &=H\sum_{\substack{a,b\le Y\\(a,b)|g}}
 \frac{(a,b)}{ab}d_2(a)d_2(b)
 +O\Bigl(\bigl(\sum_{a\le Y}d_2(a)\bigr)^2\Bigr)\\
 &\ge H S(Y)-O(Y^2\log^2Y).
 \end{aligned}
\]

对 \(A(Y)=\sum_{a\le Y}d_2(a)/a\) 有 \(A(Y)=\frac12L^2+O(L)\)，\(L=\log Y\)。
令 \(c_p=1-(1-1/p)^2=2/p-1/p^2\)，\(c_d=\prod_{p|d}c_p\) (d squarefree)。
由 Möbius：
\[
 S(Y)=\sum_{d\le Y}\mu(d)A_d(Y)^2.
\]
固定 \(D\) 时，\(d\le D\) 的项由 (2.3) 得
\[
 \sum_{d\le D}\mu(d)A_d(Y)^2
 =\Bigl(\sum_{d\le D}\mu(d)c_d^2\Bigr)A(Y)^2(1+o_D(1)).
\]
而尾部由 \(A_d\le 2^{\omega(d)}A(Y)/d\)：
\[
 \sum_{d>D}|A_d(Y)|^2
 \le A(Y)^2\sum_{d>D}\frac{\mu^2(d)4^{\omega(d)}}{d^2},
\]
且 \(\sum_d\mu^2(d)4^{\omega(d)}/d^2=\prod_p(1+4/p^2)<\infty\)。
无穷 Möbius 和等于 Euler 乘积
\[
 C=\prod_p(1-c_p^2)>0.
\]
前九个素数 \(p\le23\) 的乘积 \(>0.225\)，尾部
\(1-4\sum_{n>23}n^{-2}>0.8\)，故 \(C>0.18\)。取 \(D\) 足够大再取 \(Y\) 足够大，得
\[
 S(Y)\ge0.1A(Y)^2,\qquad\text{从而}\qquad
 S(Y)\ge\frac1{40}(\log Y)^4-O\bigl((\log Y)^3\bigr).
\]
代回：
\[
 \sum_I d_3(n)d_3(n+g)
 \ge H S(Y)-O(H(\log X)^2)
 \ge\frac1{40}\left(\frac\theta2\right)^4H(\log X)^4-\cdots
 =\frac{\theta^4}{640}H(\log X)^4-\cdots.
\]
证毕。

## Stage 5：验证、边界、下一棒

- 新论文：`docs/papers/short-interval-triple-divisor-lower-bound.md`。
- REPORT 新增 P230；台账 **260 → 261**；README 与覆盖图更新。
- 独立 Referee 审计：**ACCEPT WITH CORRECTIONS（仅展示性）**。确认 Selberg–Delange、平方自由/\(d_2\) 界、Möbius 尾项、先 \(D\) 后 \(Y\) 的量词、CRT 误差与对 \(g\) 一致性；已采纳 (i) 在 (2.9) 保留 \(O((\log Y)^3)\) 误差，(ii) 注明 \(d_2(pm)\le2d_2(m)\) 对 \(p|m\) 也成立（比值 \((a+2)/(a+1)\le3/2\)），并把尾部 \(4/22\) 收紧为 \(4/23\)。审计 `tmp/round81/audit.md`。
- 自动验证：`python tools/update_site.py` → 18 papers / 19 doc pages / 59 urls；`python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**。本轮无代码改动，全量 777 passed 沿用 #67 同代码树记录。
- **下一棒（大胆方向）**：P230 仍只是 \(d_3d_3\) 单边下界。下一阶段不再做常数微调；直接以 **\(d_3d_3\) 的匹配上界/主项渐近**为目标（并同时审查能否把该结构用于奇偶屏障），若短期不能闭合则给出可证伪的中间障碍定理。
