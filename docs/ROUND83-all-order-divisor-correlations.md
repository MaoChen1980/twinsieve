# 轮报 #83（goal round 18）：任意固定阶 \(d_k(n)d_\ell(n+g)\) 的短区间统一牌下界 P232

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：把 P227–P231 中 \(d_2d_2,d_3d_2,d_3d_3\) 的下界统一并推广到**任意固定阶 \(k,\ell\ge2\)**；证明只需同一套 minorant + Möbius + Selberg–Delange + Euler 乘积。是比继续改常数更有价值的范围扩张。

## Stage 1：现状审计与瓶颈

- 已有：P227 (\(2,2\))、P229 (\(3,2\))、P230/P231 (\(3,3\)) 的短区间下界；Andrade–Smith 有长区间任意阶 minorant 下界。
- 问题：能否对**每个固定 \(k,\ell\ge2\)** 在所有 \(g\ge1\)、所有短区间上取得正确阶
  \(H(\log X)^{k+\ell-2}\) 下界，并给出显式 Euler 乘积常数？
- 瓶颈：加权互素和
  \[
  S_{k,\ell}(Y)=\sum_{\substack{a,b\le Y\\(a,b)=1}}
  \frac{d_{k-1}(a)d_{\ell-1}(b)}{ab}
  \]
  的渐近主常数及绝对收敛尾项。

## Stage 2：桥梁

截断卷积 minorant
\[
g_{k,Y}(n)=\sum_{d|n,d\le Y}d_{k-1}(d)\le d_k(n).
\]
CRT 把相关和的主和化成 \(T_{g,k,\ell}(Y)\)，再以 \(S_{k,\ell}(Y)\) 为下界；
用 Möbius 反演
\[
S_{k,\ell}(Y)=\sum_{d\le Y}\mu(d)A_{d,k}(Y)A_{d,\ell}(Y).
\]
对固定平方自由 \(d\)，Selberg–Delange 给
\[
A_{d,k}(Y)\sim c_{d,k}\frac{(\log Y)^{k-1}}{(k-1)!},
\qquad
c_{d,k}=\prod_{p|d}r_{p,k},\quad
r_{p,k}=1-(1-1/p)^{k-1}.
\]
尾项由
\(A_{d,k}\le (k-1)^{\omega(d)}A_k(Y)/d\)
与 \(\sum_d\mu^2(d)((k-1)(\ell-1))^{\omega(d)}/d^2<\infty\) 控制。

## Stage 3：命题 P232

对任意固定 \(k,\ell\ge2\)，令
\[
C_{k,\ell}:=\prod_p(1-r_{p,k}r_{p,\ell})>0,\qquad
c_{k,\ell}:=\frac{C_{k,\ell}}{2^{k+\ell-2}(k-1)!(\ell-1)!}.
\]
则对任意固定 \(0<\theta<1\)，所有充分大 \(X\)、所有 \(X^\theta\le H\le X\)、一切 \(x\in[X,2X]\)、一切 \(g\ge1\)，
\[
\sum_{x<n\le x+H}d_k(n)d_\ell(n+g)
\ge c_{k,\ell}\theta^{k+\ell-2}H(\log X)^{k+\ell-2}
-o\!\left(H(\log X)^{k+\ell-2}\right).
\tag{3.1}
\]

对抗性快检：

- 无未证猜想，Selberg–Delange 是无条件定理；
- \(C_{k,\ell}>0\)：每个因子 \(>0\)，且
  \(r_{p,k}r_{p,\ell}\ll p^{-2}\) 使乘积绝对收敛；
- \(g\ge1\) 任意；用互素对，\((a,b)=1\Rightarrow(a,b)|g\)；
- \(k=\ell=2\) 在 \(g=1\) 回到 P227 的极限常数；一般 \(g\) 时 P227 带 \(\sigma_{-1}(g)\)，更强，不能声称 P232 统一改进 P227。\(k=3,\ell=2\) 严格优于 P229；\(k=\ell=3\) 的常数 \(C_{3,3}/64\approx0.00340\) 优于 P230 的 \(1/640\)；\(g=1\) 时可进一步得到精确 minorant 常数；
- 仍只有单边下界，绝不声称真实 \(d_kd_\ell\) 的渐近或孪生结论。

## Stage 4：证明要点

取 \(Y=\sqrt H\)。CRT 给
\[
\sum_{n\in I}g_{k,Y}(n)g_{\ell,Y}(n+g)
=H\sum_{\substack{a,b\le Y\\(a,b)|g}}\frac{(a,b)}{ab}d_{k-1}(a)d_{\ell-1}(b)
+O(Y^2(\log Y)^{k+\ell-4}).
\]
主和 \(\ge S_{k,\ell}(Y)\)。另一方面
\[
\sum_{d\le D}\mu(d)A_{d,k}A_{d,\ell}
=\Bigl(\sum_{d\le D}\mu(d)c_{d,k}c_{d,\ell}\Bigr)
A_k(Y)A_\ell(Y)(1+o_D(1)),
\]
尾项绝对有界于
\[
A_k(Y)A_\ell(Y)\sum_{d>D}
\frac{\mu^2(d)((k-1)(\ell-1))^{\omega(d)}}{d^2}\to0\quad(D\to\infty).
\]
故
\[
S_{k,\ell}(Y)=C_{k,\ell}A_k(Y)A_\ell(Y)(1+o(1)),
\qquad
A_k(Y)=\frac{(\log Y)^{k-1}}{(k-1)!}+O((\log Y)^{k-2}).
\]
代入 \(Y=\sqrt H\) 和 \(\log Y\ge\frac\theta2\log X\) 即得
\(c_{k,\ell}\theta^{k+\ell-2}H(\log X)^{k+\ell-2}\)。

## Stage 5：归档、验证、下一棒

- 新论文：`docs/papers/short-interval-all-divisor-correlations.md`。
- REPORT 新增 P232；台账 **262 → 263**；README/覆盖图更新。
- 独立 Referee 审计：**ACCEPT WITH CORRECTIONS**。确认所有结构步骤与常数（C₂₂=1/ζ₂、C₃₂≈0.42825、C₃₃≈0.217779）; 强制修正：定理误差不能再写少一个 log 的 `O(...)`——证明只给 `(1−o(1))`，已改为 `−o(H(logX)^{k+l−2})`；并明确“先选 D 后令 Y→∞，再令 D→∞”的量词顺序。均采纳。审计 `tmp/round83/audit.md`。
- 自动验证：`python tools/update_site.py` → 19 papers / 20 doc pages / 62 urls；`python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**。本轮无代码改动，全量 777 passed 沿用 #67 同代码树记录。
- **下一棒（大胆目标不变）**：统一公式给出的是下界；若要碰真实主项渐近，必须对“被丢弃的大除子尾项”建立上界或取消。下一步直接研究这个尾项的二阶矩/双线性结构，而不是再调 \(c_{k,\ell}\)。
