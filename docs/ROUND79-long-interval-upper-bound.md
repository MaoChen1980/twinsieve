# 轮报 #79（goal round 14）：同一 minorant 给出长区间匹配上界（P228）

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：P227 的 \(g_Y\) 除子 minorant 同时给真实 \(d_2\) 相关性的长区间**上界**；与下界用同一 CRT 计算。不是渐近（下界常数远小于 1），但补上此前只能给平凡 \(H\log^3X\) 上界的空缺。

> **ROUND88 更正（撤回原证明）**：下方第 1 节把 \(X/(H\log^2X)\) 的方向写反了。由 \(H\ge X^{1/2+\delta}\) 得的是 \(X/(H\log^2X)\le X^{1/2-\delta}/\log^2X\)（发散），不是 \(X^{-1/2-\delta}/\log^2X\)。因此 P228 在 \(H\ge X^{1/2+\delta}\) 的“已证”状态已撤回。保留下来的正确结果是 `docs/ROUND88-p228-erratum-nearfull-asymptotic.md` 的 P236（范围 \(H\ge X/(\log X)^{2-\eta}\)）。本文件只作错误留档，不再作为 P228 的证明依据。

## 0. 观察

对 \(Y=2\sqrt X\)，任意 \(m\le4X\) 有
\[
 d_2(m)\le 2g_Y(m).
\]
因为每个 \(m\) 的因子 \(d\le Y\) 由 \(g_Y(m)\) 计数；因子 \(d>Y\) 映射到
\(m/d<m/Y\le Y\)，与 \(d\) 一一对应，数量至多 \(g_Y(m)\)。

取 \(x\in[X,2X]\)、\(H\le X\)、\(g\le X\)，则 \(I\) 中点 \(n\) 与 \(n+g\) 都
不超过 \(4X\)。于是
\[
 \sum_I d_2(n)d_2(n+g)
 \le4\sum_I g_Y(n)g_Y(n+g).
\]
右侧用 CRT 公式（P227 §3）：
\[
 \sum_I g_Y(n)g_Y(n+g)
 =H\,T_g(Y)+O(Y^2),\qquad
 T_g(Y)=\sum_{d|g}\frac1d S(Y/d).
\]
由 \(S(Z)\le(\log Z)^2/\zeta(2)+C\log Z\)（\(d\le Y\) 时），得
\[
 T_g(Y)\le\frac{\sigma_{-1}(g)}{\zeta(2)}(\log Y)^2
           +C\sigma_{-1}(g)\log Y.
\]
又 \(Y^2=4X\)，\(4H(\log Y)^2=H(\log X)^2(1+O(1/\log X))\)。故
\[
 \sum_I d_2(n)d_2(n+g)
 \le\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
   \left(1+O_\delta\!\left(\frac1{\log X}\right)\right)
 \tag{0.1}
\]
对所有 \(X^{1/2+\delta}\le H\le X\)、所有 \(x\in[X,2X]\)、所有
\(1\le g\le X\) 一致成立。

## 1. 证明中的误差

- \(T_g\) 的主项之外：\(O(\sigma_{-1}(g)(1+\log Y))\) 乘 \(H\)，相对误差
  \(O(\sigma_{-1}(g)H\log X)/[\sigma_{-1}(g)H\log^2X]=O(1/\log X)\)，与 \(g\) 无关（因子在分母抵消）。
- CRT 的 \(O(Y^2)=O(X)\)：除以主项 \(\asymp\sigma_{-1}(g)H\log^2X\) 后为
  \(O(X/(H\log^2X))\le O(X^{-1/2-\delta}/\log^2X)\)，被 \(O(1/\log X)\) 吸收。
- 因此 (0.1) 对所有 \(g\le X\) 统一；无 \(g\)-范围限制（仅 \(g\le X\)）。

## 2. 意义与边界

- 这是**真实 \(d_2\)** 首次在本项目的短区间工作中得到与猜想主项同常数的**上界**。
- 仅适用于长区间 \(H\ge X^{1/2+\delta}\)；不能覆盖 P227 下界所允许的任意
  \(H\ge X^\theta\)（如 \(H=X^{0.1}\)），因为 CRT 的 \(O(X)\) 会主导。
- P227 下界常数至多 \((\theta^2/4)(1-\rho)^2\)，远小于上界的 1，所以**仍不是
  \(d_2\) 的渐近式**；要得到渐近需把下界常数提到 \(1-o(1)\)（需控制
  \(d_2-d_2^\sharp\) 或更强 minorant）。
- 无 P215/P216/P222 输入；不涉及孪生素数猜想。
- 对 \(H\ge X^{2/3+\epsilon}\)，经典全局加性除子定理逐差也能给上界；本法的
  新意是初等且覆盖到 \(H\ge X^{1/2+\delta}\)，但**不主张文献优先性**。

## 3. 台账、论文与验证

- 论文 `docs/papers/short-interval-additive-divisor-minorant.md` 新增 Theorem 1.2 / (1.5) / §3.1。
- REPORT 新增 **P228** 行（已证）；台账总数 **258 → 259**。
- 独立 Referee 审计：**ACCEPT WITH CORRECTIONS**。确认逐点 \(d_2(m)\le2g_Y(m)\)（含平方/边界）、\(n+g\le4X\)、CRT 上界与全部误差。强制修正：Lemma 2.1 原设 \(Z\ge2\)，而证明会用到 \(1\le Y/d<2\)；已把引理推广到 \(Z\ge1\)，误差写为 \(O(1+\log Z)\)（在 (3.9) 只增 \(O(\sigma_{-1}(g))\)，相对主项可忽略）。确认方法本质是标准 divisor switching/双曲线上界，精确统一陈述可能有新意但**不把方法称为新估计**。审计：`tmp/round79/audit.md`。
- 自动验证：`python tools/update_site.py` → 16 papers / 17 doc pages / 55 urls；`python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**。本轮无代码改动，全量 777 passed 沿用 #67 同代码树记录。
