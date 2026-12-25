# 轮报 #77（goal round 12）：对偶 Gowers 上界的正确阶界（P226）

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：在 P215(U) 的普适 \(L^4\) 界被 P222 反例证伪后，给出一个仍然正确、且阶最优的替代上界：
\[
 \|w\|_{U^{2,*}(I)}\le H^{1/4}\|w\|_{L^2(I)}.
 \]
这是正的范数不等式，但不恢复 P216；它表明通过 \(U^2\) 对偶路线至少会损失 \(H^{1/4}\)。

## 0. 定理

**定理 P226.** 对任意有限整数区间 \(I\)（长度 \(H\ge1\)）及任意
\(w:I\to\mathbb C\)，采用概率归一化
\(\|w\|_{L^2(I)}^2=H^{-1}\sum_{n\in I}|w(n)|^2\)，有
\[
 \|w\|_{U^{2,*}(I)}\le H^{1/4}\|w\|_{L^2(I)}.
 \tag{0.1}
\]
且 \(H^{1/4}\) 的阶最优：P222 的符号函数 \(w\) 满足
\(\|w\|_{L^2(I)}=1\)、\(\|w\|_{U^{2,*}(I)}\ge (H/6)^{1/4}\)。

## 1. 证明

设 \(\|h\|_{U^2(I)}\le1\)，记 \(G=h1_I\)、\(W=w1_I\)。由局部 Gowers 范数定义，
\[
 \|\widehat G\|_{L^4(\mathbb T)}
 =\|G\|_{U^2(\mathbb Z)}
 \le\|1_I\|_{U^2(\mathbb Z)}
 \le H^{3/4}.
\]
（最后一步因 \(I\) 上的加法四元组数至多 \(H^3\)。）另一方面，由 Plancherel 与 \(L^p\) 单调性（\(\mathbb T\) 上概率测度，\(4/3<2\)），
\[
 \|\widehat W\|_{L^{4/3}(\mathbb T)}
 \le\|\widehat W\|_{L^2(\mathbb T)}
 =\left(\sum_{n\in I}|w(n)|^2\right)^{1/2}
 =H^{1/2}\|w\|_{L^2(I)}.
\]
由 Plancherel、Hölder：
\[
 \begin{aligned}
 \left|\frac1H\sum_{n\in I}h(n)\overline{w(n)}\right|
 &=\frac1H\left|\int_{\mathbb T}
   \widehat G(\alpha)\overline{\widehat W(\alpha)}\,d\alpha\right|\\
 &\le\frac1H\|\widehat G\|_{L^4(\mathbb T)}
              \|\widehat W\|_{L^{4/3}(\mathbb T)}\\
 &\le H^{-1}H^{3/4}H^{1/2}\|w\|_{L^2(I)}
 =H^{1/4}\|w\|_{L^2(I)}.
 \end{aligned}
\]
对 \(h\) 取上确界即得 (0.1)。\(\square\)

## 2. 与 P215/P216 的关系

- 旧 P215 声称无 \(H\) 因子的 \(\|w\|_{U^{2,*}}\ll\|w\|_{L^4}\)；P222 已证伪。
- P226 的对偶上界是**真**的，但包含 \(H^{1/4}\)。
- 取 \(w=d_2(\cdot+g)\) 时，Shiu 二阶矩给
  \[
   \|w\|_{L^2(I)}^2=\frac1H\sum_I d_2(n+g)^2\ll(\log X)^3,
   \quad \|w\|_{L^2(I)}\ll(\log X)^{3/2}
  \]
  于是 P226 给
  \[
  \|d_2(\cdot+g)\|_{U^{2,*}(I)}\ll H^{1/4}(\log X)^{3/2},
  \]
  不能替代 P215 所需的 \((\log X)^{15/4}\)。
- 若把 P226 代入 P216 的交叉项，需要 \(H^{1/4}X^{-c}\log^{O(1)}X\to0\)，即
  \(H\ll X^{4c}\)。MRSTT 的 \(c=c(\varepsilon)>0\) 未显式给出；在不知道
  \(c>1/3\)（甚至 \(c>1/4\)）的情况下，这不能覆盖目标
  \(H\in[X^{1/3+\varepsilon},X^{1-\varepsilon}]\)。因此 P216/P219 仍为未证，本定理不构成恢复。

## 3. 意义

- 这是围绕被撤回路线的正确正面替代：至少可以严格地说“\(U^2\) 对偶至多按 \(H^{1/4}L^2\) 控制”，且该阶由 P222 反例证明最优。
- 该定理不依赖任何未证猜想，与 P222 的随机符号反例互补。
- 不证明孪生素数猜想，也未恢复 P216/P219；对原问题的关系是识别出需要更强的输入（如非平凡算术结构/更大 Gowers 阶），而不是纯 \(U^2\) 对偶。

## 4. 台账、论文与验证

- 论文更新：`docs/papers/dual-gowers-counterexample.md` 新增 §2.1 / Theorem 2.1。
- REPORT 新增 **P226** 行（已证）；台账总数 **257**；开放 ⏳ 数保持 74。
- 独立 Referee 审计：**ACCEPT WITH CORRECTIONS**。确认定理 2.1 的证明、常数 1 及 \(H^{1/4}\) 阶最优；强制修正已采纳：对偶内积写成 \(h(n)\overline{w(n)}\)；关于 \(d_2\) 的 \(L^2\) 只保留 Shiu 给出的上界 \(\ll(\log X)^{3/2}\)，不声称匹配下界 \(\asymp\)（那需要另证）。完整审计：`tmp/round77/audit.md`。
- 自动验证：`python tools/update_site.py` → 15 papers / 16 doc pages / 51 urls；`python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**。本轮无代码改动，全量 777 passed 沿用 #67 同代码树记录。
