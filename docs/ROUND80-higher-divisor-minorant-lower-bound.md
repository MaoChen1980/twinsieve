# 轮报 #80（goal round 15）：高阶除子相关的短区间下界 P229

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：把 P227 的截断除子 minorant 从 \(d_2d_2\) 推广到 \(d_3(n)d_2(n+g)\)，使用带权的互素和；得到对一切 \(g\ge1\)、全部短区间 \(H\in[X^\theta,X]\) 一致的对数三次下界。

## Stage 1：现状与瓶颈

- 已证 P227（真实 \(d_2d_2\) 下界）和 P228（长区间上界）。
- 更高除子 \(d_3d_2\) 的短区间主项尚没有恒等公式；本轮试图至少给出**正确阶的下界**。
- 唯一困难：truncated convolution minorant 的互素加权和必须为正，且其主项要达到 \((\log Y)^3\)。

## Stage 2：桥梁

利用卷积恒等式 \(d_3=1*d_2\)，定义非负 minorant
\[
 g_{3,Y}(n):=\sum_{\substack{d\mid n\\d\le Y}}d_2(d)\le d_3(n),\qquad
 g_{2,Y}(n):=\sum_{\substack{d\mid n\\d\le Y}}1\le d_2(n).
\]
这是 Andrade–Smith 长区间 minorant 机制的短区间版本；核心外工具仅为 CRT 和基本加权互素和估计。

## Stage 3：命题 P229

对任意固定 \(0<\theta<1\)，所有充分大 \(X\)、任意 \(X^\theta\le H\le X\)、任意 \(x\in[X,2X]\)、任意整数 \(g\ge1\)，有
\[
 \sum_{x<n\le x+H}d_3(n)d_2(n+g)
 \ge \left(\frac{\theta^3}{200}-o(1)\right)H(\log X)^3.
 \tag{3.1}
\]
对抗快检：\(d_3=1*d_2\)、minorant 非负；无奇偶屏障/未证猜想；与已知期望阶 \(H\log^3X\) 一致；不声称渐近。

## Stage 4：证明要点

取 \(Y=\sqrt H\)。定义
\[
 A(Y)=\sum_{a\le Y}\frac{d_2(a)}a=\tfrac12(\log Y)^2+O(\log Y),\qquad
 B(Y)=\sum_{b\le Y}\frac1b=\log Y+O(1),
\]
\[
 S(Y)=\sum_{\substack{a,b\le Y\\(a,b)=1}}\frac{d_2(a)}{ab}.
\]
用 union bound
\(1_{(a,b)=1}\ge1-\sum_{p|a,b}1\)，并记
\(A_p(Y)=\sum_{p|a\le Y}d_2(a)/a\)、\(B_p(Y)=\sum_{p|b\le Y}1/b\)：
\[
 B_p\le B/p,\qquad
 A_p\le \frac2p A(Y)
 \quad(d_2(pm)\le2d_2(m)).
\]
因此
\[
 S(Y)\ge A(Y)B(Y)\Bigl(1-2\sum_{p\le Y}p^{-2}\Bigr)
 \ge(0.08+o(1))A(Y)B(Y)
 \ge(0.04+o(1))(\log Y)^3.
\]
这里用标准值 \(\sum_pp^{-2}=0.452247\ldots<0.46\)。

展开 minorant 乘积并由 CRT（同余 \(n\equiv0\bmod a,n\equiv g\bmod b\) 可解 iff \((a,b)|g\)）：
\[
 \sum_I g_{3,Y}(n)g_{2,Y}(n+g)
 =H\sum_{\substack{a,b\le Y\\(a,b)|g}}\frac{(a,b)}{ab}d_2(a)
 +O(Y^2\log Y).
\]
主和 \(\ge S(Y)\)（因 \((a,b)=1\Rightarrow(a,b)|g\)），故
\[
 \sum_I d_3d_2(\cdot+g)
 \ge H S(Y)-O(H\log Y).
\]
又 \(Y=\sqrt H\ge X^{\theta/2}\)，所以
\[
 S(Y)\ge\frac{(1-o(1))\theta^3}{200}(\log X)^3,
\]
得 (3.1)。证毕。

## Stage 5：归档、验证与下一棒

- 新论文 `docs/papers/short-interval-higher-divisor-minorant.md`。
- REPORT 新增 P229，总数 260；README 与覆盖图更新。
- 独立 Referee 审计：**ACCEPT，无需修正**。确认 minorant 包含关系、CRT 可解条件与对所有 \(g\ge1\) 一致的误差、union-bound 常数、\(P(2)<0.46\)、\(\theta^3/200\) 算术和余项 \(O_\theta(H\log^2X)=o(H\log^3X)\)；并确认 Andrade–Smith 的长区间结果并不平凡地蕴含这里的短区间一致界。审计 `tmp/round80/audit.md`。
- 自动验证：`python tools/update_site.py` → 17 papers / 18 doc pages / 57 urls；`python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**。本轮无代码改动，全量 777 passed 沿用 #67 同代码树记录。
- **下一棒**：当前 $d_3d_2$ 下界仅常数小、无上界；要进一步提高数学价值，需要 (i) 将 union-bound 互素常数优化/推广到 \(d_3d_3\)，或 (ii) 对真实 \(d_k\) 建立同阶上界。仅做常数微调不优先。
