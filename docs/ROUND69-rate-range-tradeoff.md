# 轮报 #69（goal round 4）：P219 的定量误差—移位范围权衡（P221）

> **撤回声明（ROUND70 / C-48）**：本报告 P221 原证依赖 P219 与 P215 的假引理；P215(U) 已由 P222 反例族证伪。以下为历史记录，原证全部撤回；见 [ROUND70](ROUND70-retraction-dual-gowers.md)。

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：把 P219 中固定的幂范围 \(g\le X^\delta\) 换成随 \(X\) 变小的 \(\delta(X)\to0\)，显式得到误差率与移位范围的权衡；这是无条件定量加强，不是新的筛法或孪生证明。

## 0. 问题

P219 的误差是 \(O(\kappa)\)（或先前 \(O(\varepsilon)\)），对固定幂范围 \(\delta\) 是常数相对误差；P220 已取极值。进一步问：能否让误差随 \(X\to0\)，代价是 shift 范围缩小？如果能，便得到**显式误差率**而不只是任意固定 \(\kappa\)。

**关键观察（本轮）**：回看证明，模型误差其实强于此前写下的 \(O_\eta(\sigma_0(g)/t)\)：
\[
 S_g(t)=\frac{\sigma_{-1}(g)}{\zeta(2)}t^2
 \left(1+O(\delta)+O_\eta\!\left(\frac{\sigma_0(g)}{R}\right)+O\!\left(\frac1t\right)\right).
 \tag{0.1}
\]
原因是 (3.9) 的两项误差分别是 \(O_\eta(t^2\sigma_0(g)/R)\) 与 \(O(t\sigma_{-1}(g))\)，除以主项 \(t^2\sigma_{-1}(g)/\zeta(2)\) 后得到 \(O_\eta(\sigma_0(g)/R)+O(1/t)\)，并非 \(O_\eta(\sigma_0(g)/t)\)。这一步改进使得 \(\delta(X)\to0\) 时 \(\sigma_0(g)/R\) 可被吸收。

## 1. P221：一般误差—范围权衡定理

固定 \(0<\varepsilon<1/10\)，\(\eta=\varepsilon/40\)，\(c=c(\varepsilon,\eta)\)，\(c_*=\min(c,1/2)\)。存在绝对常数 \(C\)（来自 \(O(\delta)\) 项），使得对任意正函数 \(\delta_X\le\min(c_*/8,\eta/4)\)，只要 \(\delta_X\to0\)，令 \(G_X=X^{\delta_X}\)，则对充分大的 \(X\)、任意
\(X^{1/3+\varepsilon}\le H\le X^{1-\varepsilon}\)，存在 \(E\subset[X,2X]\)，\(|E|=O_\varepsilon(X^{1-c_*/2})\)，使对一切 \(x\notin E\) 与一切 \(1\le g\le G_X\) 一致有
\[
 A_g(x,H):=\sum_{x<n\le x+H}d_2(n)d_2(n+g)
 =\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
 \bigl(1+O(\delta_X)+O_\varepsilon((\log X)^{-1})\bigr).
 \tag{1.1}
\]
\(O(\delta_X)\) 的隐含常数为绝对常数。

### 证明的增量部分

其余步骤逐字照 P219；只需重查两处：

1. **并集**：\(|E|\ll X^{\delta_X}+X^{\delta_X}|E_0|=O(X^{1-c_*/2})\)，因为 \(\delta_X\le c_*/8\)。
2. **\(\sigma_0(g)/R\)**：对 \(g\le X^{\delta_X}\)，用对一切 \(g\) 一致的基本界
   \(\sigma_0(g)\le2\sqrt g\)。由 \(\delta_X\le c_0\le\eta/4\)，
   \[
    \sigma_0(g)\le2X^{\delta_X/2}\le2X^{\eta/8},\qquad
    \frac{\sigma_0(g)}R\le2X^{-7\eta/8}\le\frac1{\log X}
   \]
   对充分大 \(X\) 成立。**Referee 修正**：原草稿用
   \(\sigma_0(g)\le\exp(O(\log g/\log\log g))\) 推
   \(\exp(O(\delta_X\log X/\log\log X))\)，对任意 \(\delta_X\to0\) **不一致**（反例 \(\delta_X=1/\log X, g=2\)：右端 \(\to1<2=\sigma_0(2)\)）。上面的 \(\sqrt g\) 界修正了这一点；两条显式实例本身其实有 \(\delta_X\log X\to\infty\)，但一般定理必须用一致界。
   其余 CRT 边界 \(R^4=X^{4\eta}=o(H/\log X)\)、\(1/t\) 与交叉/冻结误差均可被 \(O_\varepsilon(1/\log X)\) 或更小吸收。

## 2. 两个显式实例

### 2.1 多项式移位范围 + 对数量级误差

取 \(\delta_X=(\log X)^{-\alpha}\)，\(0<\alpha<1\)。则
\[
 G_X=X^{\delta_X}=\exp((\log X)^{1-\alpha}),
\]
且
\[
 A_g(x,H)=\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
 \left(1+O_{\varepsilon,\alpha}((\log X)^{-\alpha})\right)
 \quad\text{一致对 }1\le g\le \exp((\log X)^{1-\alpha}).
 \tag{2.1}
\]
这是**超多项式但次幂**的移位范围，并带显式对数率误差。

### 2.2 任意对数对数节省 + 次幂移位范围

任意 \(A>0\)，取 \(\delta_X=(\log\log X)^{-A}\)。则
\[
 G_X=X^{1/(\log\log X)^A},
 \qquad
 A_g=\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
 (1+O_{\varepsilon,A}((\log\log X)^{-A})).
 \tag{2.2}
\]
这是任意慢变（loglog）误差率，shift 范围 \(X^{1-o(1)}\) 的次幂版（\(1-o(1)\) 的收敛极慢）。不能把 \(\delta_X\) 推到固定正数而同时保留误差趋零——并集与模型误差预算要求 \(\delta_X\to0\)。

## 3. 诚实定位

- **新在哪**：先前 P219 只给固定幂 \(\delta\) 与固定相对误差 \(O(\kappa)\)。P221 给出了显式误差率—移位范围连续权衡，且修正了模型引理中 \(\sigma_0(g)\) 误差的一个更锐界 (\(\sigma_0/R\))，策略上不新，数值域/区间是新的定量陈述。
- **不新在哪**：没有改进 \(H\ge X^{1/3+\varepsilon}\) 的短区间门槛；没有触及 primes；不含未证猜想；是 P219 证明的定量精化。不得宣称比 PSW 更强（量词与区间方向不同）。
- **新颖性**：这是 P219 的直接参数化加强，检索上仍受 P219 的限制；不单独称为新方法，不单独做 priority claim。

## 4. 台账、论文与验证

- 论文更新：`docs/papers/simultaneous-small-shift-divisor-correlations.md` — Lemma 3.2 误差改为 \(\sigma_0(g)/R+1/t\)；新增 **Theorem 1.3 / (1.4)–(1.5)** 与 **§4.6 证明**；Abstract 增加 rate-range 说明。
- REPORT 新增 **P221** 行（已证），P219 行补记“误差项 \(\sigma_0(g)/t\) 可锐化为 \(\sigma_0(g)/R+1/t\)”；台账总数 **251 → 252**；开放 ⏳ 数保持 74。
- 自动验证：`python tools/update_site.py` → 13 papers / 14 doc pages / 42 urls；`python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**。全量代码未变，沿用 #67 的 777 passed，不重复 15 分钟全量。
- 独立 Referee（P221）裁定：**ACCEPT WITH CORRECTIONS**。确认模型误差 \((\sigma_0(g)/R)+1/t\) 的推导、一般 \(\delta_X\to0\) 的并集与两个实例；**强制修正**：原草稿用仅适用于较大 \(g\) 的 \(\sigma_0(g)\le\exp(O(\log g/\log\log g))\) 对所有 \(\delta_X\to0\) 不一致（反例 \(\delta_X=1/\log X, g=2\)），已改用一致的基本界 \(\sigma_0(g)\le2\sqrt g\)，配 \(\delta_X\le\eta/4\) 得 \(\sigma_0(g)/R\le2X^{-7\eta/8}\le1/\log X\)。另把第一实例的误差明确写为 \(O_{\varepsilon,\alpha}\)（不是 \(O_\alpha\)）。全部修正采纳；完整审计 `tmp/round69/audit.md`。

## 5. 结论

无条件得到：**当允许移位范围从固定幂收缩为超多项式或次幂时，相对误差可取任意预设的对数/对数对数率**，并且所有 \(g\) 的误差一致、例外集一个。这是对 P219 的又一层定量边界扩张；不构成孪生素数猜想的证明或证伪，goal 保持 active。
