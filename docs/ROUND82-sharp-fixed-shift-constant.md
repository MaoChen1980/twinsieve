# 轮报 #82（goal round 17）：固定移位 \(g=1\) 的精确 minorant 常数 P231

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：P230 的 Möbius/Selberg–Delange 论证在 \(g=1\) 时是**双侧**的：给出带权互素和的精确渐近常数，从而把真实 \(d_3d_3\) 的固定移位下界常数从 \(\theta^4/640\) 提高至 \(>9\theta^4/3200\)。这是为下一步 \(d_3d_3\) 渐近目标清点常数，不是宣称解决公开主项问题。

## Stage 1：现状审计与瓶颈

- P230 已给所有 \(g\ge1\) 的 \(d_3d_3\) 下界，常数 \(\theta^4/640\) 来自“下界 \(S(Y)\ge0.1A(Y)^2\)”。
- 但 \(g=1\) 时主和恰为互素和 \(S(Y)\)，且 Möbius 截断的误差是绝对可和的，可得到 \(S(Y)\) 的精确主常数。
- 唯一障碍：证明 \(S(Y)\sim C_3A(Y)^2\)，其中
  \[
  C_3=\prod_p\left(1-\left(\frac2p-\frac1{p^2}\right)^2\right).
  \]

## Stage 2：桥梁

沿用 P230 的 `g_{3,Y}\le d_3` 与 Selberg–Delange，但保留 Möbius 和的上下两侧：
\[
 S(Y)=\sum_{d\le Y}\mu(d)A_d(Y)^2.
\]
固定 \(D\) 后主项由 \(A_d(Y)=c_dA(Y)+O_d(\log Y)\) 给出；\(d>D\) 的绝对尾部由
\(A_d(Y)\le2^{\omega(d)}A(Y)/d\) 与
\(\sum_d\mu^2(d)4^{\omega(d)}/d^2=\prod_p(1+4/p^2)<\infty\) 控制。

## Stage 3：命题 P231

**定理 P231.** 对任意固定 \(0<\theta<1\)，所有充分大 \(X\)、所有
\(X^\theta\le H\le X\)、一切 \(x\in[X,2X]\)，有
\[
 \sum_{x<n\le x+H}d_3(n)d_3(n+1)
 \ge\left(\frac{C_3\theta^4}{64}-o(1)\right)H(\log X)^4,
 \tag{3.1}
\]
其中 \(C_3>0.18\)，故特别有常数 \(9\theta^4/3200\)。无任何条件；不涉及 \(g\ne1\) 的精确常数。

对抗快检：

- \(g=1\) 时 CRT 的 \((a,b)\mid1\) 就是 \((a,b)=1\)，主和恰为 \(S(Y)\)，没有漏项；
- Möbius 级数绝对收敛，允许 \(D\to\infty\)；
- 没有奇偶屏障、未证猜想或未证主项；
- 只改进固定移位常数，不夸大为 \(d_3d_3\) 渐近。

## Stage 4：证明

记 \(A(Y)=\sum_{a\le Y}d_2(a)/a=\frac12(\log Y)^2+O(\log Y)\)。
对固定 \(D\)：
\[
 \sum_{d\le D}\mu(d)A_d(Y)^2
 =\Bigl(\sum_{d\le D}\mu(d)c_d^2\Bigr)A(Y)^2(1+o_D(1)).
\]
利用
\[
 \Bigl|S(Y)-\sum_{d\le D}\mu(d)A_d(Y)^2\Bigr|
 \le A(Y)^2\sum_{d>D}\frac{\mu^2(d)4^{\omega(d)}}{d^2},
\]
先令 \(Y\to\infty\) 再令 \(D\to\infty\)，得到
\[
 S(Y)=C_3A(Y)^2(1+o(1)).
\]
由 \(C_3>0.18\)、\(A(Y)^2\sim\frac14(\log Y)^4\)，以及 \(g=1\) 时
\[
 \sum_{n\in I}g_{3,Y}(n)g_{3,Y}(n+1)
 =H S(Y)+O(Y^2\log^2Y),
\]
并代入 \(Y=\sqrt H\)、\(\log Y\ge\frac\theta2\log X\)，得
\[
 \sum_I d_3(n)d_3(n+1)
 \ge H S(Y)-O(H\log^2X)
 \ge\frac{C_3}{64}\theta^4H(\log X)^4(1-o(1)).
\]
证毕。

## Stage 5：归档、验证、下一棒

- 论文 `docs/papers/short-interval-triple-divisor-lower-bound.md` 新增 §5 / Theorem 5.1。
- REPORT 新增 P231；台账 **261 → 262**。
- 独立 Referee 审计：**ACCEPT WITH CORRECTIONS（仅措辞）**。确认双侧 \(S(Y)=C_3A(Y)^2(1+o)\)、\(g=1\) 主和恰为 \(HS(Y)\)、常数 \(C_3θ⁴/64\) 及 \(9/3200\) 算术；要求把“sharp”改为“本截断 minorant 在 \(Y=\sqrt H\) 的精确主常数”。已改。并注明 \(H\asymp X\) 时 Andrade–Smith Cor 1.5 的长区间常数更大（约0.0122），故不声称对真实 \(d_3d_3\) 最优。审计 `tmp/round82/audit.md`。
- 自动验证：`python tools/update_site.py` → 18 papers / 19 doc pages / 60 urls；`python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**。本轮无代码改动，全量 777 passed 沿用 #67 同代码树记录。
- **诚实说明**：本轮只是把固定移位的下界常数提高约 1.8 倍（按 \(C_3>0.18\) 计），并未解决 \(d_3d_3\) 的公开主项渐近。真正的“大目标”仍是匹配上界/主项渐近与奇偶屏障；下一步不把常数再细化工序当作主目标。
