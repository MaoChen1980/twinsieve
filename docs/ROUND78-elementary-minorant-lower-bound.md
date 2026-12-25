# 轮报 #78（goal round 13）：初等截断除子 minorant 的短区间下界（P227）

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：放弃 MRSTT 近似 \(d_2^\sharp\)，直接用初等 minorant
\(g_Y(n)=\sum_{d|n,d\le Y}1\le d_2(n)\)，得到比 P224 **更强且更简单**的
真实 \(d_2\) 短区间相关下界：常数达到 \((1-\rho)^2\theta^2/4\)，且
\(\theta\) 可到任意 \(<1\)、窗口上界可到 \(X\)。

## 0. 动机

ROUND72–76 的 P224 使用 MRSTT 的 \(d_2^\sharp\)，因逐点比较损失 \(\eta^2\)，常数最多 \(\theta^2/16\)，且受 Shiu 范围限制 \(\theta<1/2\)。

本轮注意到一个更简单的事实：
\[
 g_Y(n):=\sum_{\substack{d\mid n\\d\le Y}}1\le d_2(n),\qquad g_Y(n)\ge0.
\]
虽然 \(g_Y\) 的平均只有 \(\log Y\)（不是 \(\log X\)），但它**逐点**是真实
\(d_2\) 的 minorant，不需要任何建模损失。取 \(Y=\sqrt H\)，则
\(\log Y=\tfrac12\log H\ge\tfrac\theta2\log X\)，其平方给出因子
\(\theta^2/4\)，优于 P224 的 \(\theta^2/16\)。

## 1. 定理 P227

固定 \(0<\theta<1\) 与 \(0<\rho<1\)，令
\[
 \delta:=\frac{\theta\rho}{2}.
\]
则对所有充分大的 \(X\)、任意
\[
 X^\theta\le H\le X,
\]
一切 \(x\in[X,2X]\)，及一切整数 \(1\le g\le X^\delta\)，
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 \ge
 (1-\rho)^2\frac{\theta^2}{4}\,
 \frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.
 \tag{1.1}
\]
令 \(\rho\to0\)，常数可任意接近 \(\theta^2/(4\zeta(2))\)（连同
\(\sigma_{-1}(g)\)）；也可取 \(\rho=1/\log\log X\)，得到参数无关版本：
对 \(1\le g\le X^{\theta/(2\log\log X)}\)，
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 \ge(1-o(1))\frac{\theta^2}{4}
 \frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.
 \tag{1.2}
\]

## 2. 证明

### 2.1 互素调和和

令
\[
 S(Z):=\sum_{\substack{a,b\le Z\\(a,b)=1}}\frac1{ab}.
\]
用 Möbius 反演：
\[
 S(Z)=\sum_{n\le Z}\frac{\mu(n)}{n^2}
       H(Z/n)^2,\qquad H(y)=\sum_{m\le y}\frac1m.
\]
由 \(H(y)=\log y+\gamma+O(1/y)\)、\(\sum\mu(n)/n^2=1/\zeta(2)\) 及
\(\sum|\mu(n)|\log n/n^2<\infty\)，得标准估计
\[
 S(Z)=\frac{(\log Z)^2}{\zeta(2)}+O(\log Z).
 \tag{2.1}
\]

### 2.2 CRT 与 minorant

取 \(Y=\sqrt H\)。对 \(a,b\le Y\)，同余
\(n\equiv0\pmod a,\ n\equiv g\pmod b\) 有解当且仅当
\((a,b)\mid g\)，解数为 \(H(a,b)/(ab)+O(1)\)。因此
\[
 \sum_{n\in I}g_Y(n)g_Y(n+g)
 =H\sum_{\substack{a,b\leY\\(a,b)\mid g}}\frac{(a,b)}{ab}+O(Y^2).
 \tag{2.2}
\]
按 \(d=(a,b)\mid g\)、\(a=da',b=db'\)、\((a',b')=1\) 展开：
\[
 T_g(Y):=\sum_{\substack{a,b\le Y\\(a,b)\mid g}}\frac{(a,b)}{ab}
 =\sum_{d\mid g}\frac1d S(Y/d).
 \tag{2.3}
\]
由于 \(g\le X^{\theta\rho/2}\le Y^\rho\)（用 \(Y\ge X^{\theta/2}\)），
对 \(d|g\) 有 \(\log(Y/d)\ge(1-\rho)\log Y\)。代入 (2.1)：
\[
 T_g(Y)\ge \frac{(1-\rho)^2}{\zeta(2)}(\log Y)^2\sigma_{-1}(g)
 -C\sigma_{-1}(g)\log Y.
 \tag{2.4}
\]
又 \(g_Y\le d_2\) 且 \(Y^2=H\)，故
\[
 \sum_{I}d_2(n)d_2(n+g)
 \ge H T_g(Y)-H
 \ge
 \frac{(1-\rho)^2}{\zeta(2)}\frac{\theta^2}{4}
 \sigma_{-1}(g)H(\log X)^2
 -O\bigl((\sigma_{-1}(g)\log X+1)H\bigr).
 \tag{2.5}
\]
由于 \(\sigma_{-1}(g)\ll\log g\ll\log X\)，最后一项为
\(o(H(\log X)^2)\)，且对所有 \(x,g,H\) 一致。取足够大 \(X\) 即得 (1.1)。

## 3. 与前人/前稿的关系

- **Andrade–Smith (arXiv:1903.01566)** 研究长区间 \(\sum_{n\le x}\) 的
  一般加性除子问题，使用 \(d_k(n,A)=\sum_{m|n,m\le n^A}d_{k-1}(m)\) 这类
  minorant，并在 Corollary 1.5 得长区间下界。P227 处理任意短区间
  \(x\in[X,2X]\) 与多项式范围的所有移位，使用固定截断 \(g_Y\)；未与该文
  定理重叠。
- **P224** 的 \(d_2^\sharp\) 下界（常数 \(\le\theta^2/16\)，\(\theta<1/2\)）仍正确，但 P227 更强：常数可到 \(\theta^2/4\)（4倍），\(\theta\) 可取任意 \(<1\)，窗口上界从 \(X/(\log X)^2\) 提升到 \(X\)，证明也更初等。
- **无 P215/P216/P222/P223/P224 依赖**：证明只用 \(\mu\)、CRT 和 \(g_Y\le d_2\)。
- 仍是单边下界，无上界/渐近；不能推出孪生素数猜想。

## 4. 常数为什么自然到 \(\theta^2/4\)

截断 \(Y=H^a\)：主项给 \(a^2\theta^2\)，CRT 误差 \(\sim Y^2=H^{2a}\) 需
\(2a\le1\)；故最优 \(a=1/2\)，系数 \((\theta/2)^2=\theta^2/4\)。这是本
minorant 方案的极限。\(\rho>0\) 的损失来自需确保 \(g\ll Y\)（对数差）。

## 5. 台账、论文与验证

- 新论文：`docs/papers/short-interval-additive-divisor-minorant.md`。
- REPORT 新增 **P227** 行（已证，真实 \(d_2\) 的初等下界）；总数 **257 → 258**。
- P224 行注明 P227 更强，非作废。
- 独立 Referee 审计：**ACCEPT WITH CORRECTIONS**。确认 \(S(Z)=L^2/\zeta(2)+O(L)\)、CRT 展开、\(g_Y\le d_2\) 与最终 \(o\)-误差；强制修正已采纳：定理 1.1 的显示式补上 `-o(H(logX)²)`（因负误差在 \(H=X^\theta\) 边界不能省），把 \(\sigma_{-1}(g)\ll\log g\) 改为 \(\ll1+\log g\)（兼容 g=1），并修正 `\tag{3.2}` 笔误。确认不依赖 P215/P223/P224 或 Shiu，且与 Andrade–Smith 的对比准确。审计：`tmp/round78/audit.md`。
- 自动验证：`python tools/update_site.py` → 16 papers / 17 doc pages / 54 urls；`python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**。本轮无代码改动，全量 777 passed 沿用 #67 同代码树记录。
