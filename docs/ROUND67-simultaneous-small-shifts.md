# 轮报 #67：P216 → P219——短区间除子相关的**同时小移位**无条件定理

> **撤回声明（ROUND70 / C-48）**：本报告的 P219 原证依赖 P215 对偶 Gowers 引理；该引理已被 P222 的反例族证伪（Hausdorff–Young 误用于 \(p=4>2\)）。P219 及后续 P220/P221 的原证全部撤回。以下为历史记录，不再是已证结果；见 [ROUND70](ROUND70-retraction-dual-gowers.md)。

**日期**：2026-12-25　**执行**：Prover + **独立对抗 Referee（P219）** + **独立新颖性审计**
**定位**：从 P216 的固定移位 a.e.-x 定理出发，构造一个**新的无条件正面定理**（P219），并归档英文论文。
**零数值计算**；纯推导 + 一手文献输入 + 对抗验证。

## 0. 起点与选点

P196.1 的“大 H 段”已在 P216 闭合：固定 \(g\ne0\)，\(H\ge X^{1/3+\varepsilon}\)，除一个 O(X^{1-c}) 例外集外，
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 =\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2(1+o(1)).
 \tag{0.1}
\]
该定理的例外集**允许依赖 g**。本轮不做新的方向审计，而是攻这个精确的弱点：
> 能否用**同一个**例外集，对**所有** \(1\le g\le X^\delta\) 同时成立 (0.1)？

答案是肯定的（P219）。这是一个有内容但温和的正面增益：不改 \(H\) 的指数门槛，不声称解决孪生素数猜想，只把移位量词从“对每个固定 g，各有一个例外集”提升为“一个例外集，同时覆盖多项式范围的 g”。

## 1. P219 主定理

**定理（P219）.** 对任意固定 \(0<\varepsilon<1/10\)，存在仅依赖 \(\varepsilon\) 的 \(\delta,\tau>0\)，使对充分大 \(X\)、任意
\[
 X^{1/3+\varepsilon}\le H\le X^{1-\varepsilon},
\]
存在一个集合 \(E\subset[X,2X]\)，\(|E|=O_\varepsilon(X^{1-\tau})\)，使得对一切 \(x\in[X,2X]\setminus E\) 和一切整数 \(1\le g\le X^\delta\)，一致地有
\[
 \sum_{x<n\le x+H}d_2(n)d_2(n+g)
 =\frac{\sigma_{-1}(g)}{\zeta(2)}\,H(\log X)^2\bigl(1+O(\varepsilon)\bigr).
 \tag{1.1}
\]
隐含常数只依赖 \(\varepsilon\)，不依赖 \(x,H,g,X\)；\(\delta\) 依赖 MRSTT 定量 \(U^2\) 节省中的未显式正指数 \(c(\varepsilon,\eta)\)。

**直接推论（大奇异级数的小移位）.** 取 \(1\le g\le X^\delta\) 使 \(\sigma_{-1}(g)\) 最大，由 Gronwall 定理，对同一例外集外的一切 x，
\[
 \max_{1\le g\le X^\delta}\sum_{x<n\le x+H}d_2(n)d_2(n+g)
 \ge (1-O(\varepsilon))\frac{e^\gamma}{\zeta(2)}
 H(\log X)^2\log\log X.
 \tag{1.2}
\]
该推论只是主定理的即时读出，不另作新颖性主张。

## 2. 证明结构（四个承重点）

设 \(\eta=\varepsilon/40\)，\(R=X^\eta\)，\(r=\log R=\eta\log X\)，采用 MRSTT-I (1.2)–(1.3) 的 \(k=2\) 近似：
\[
 P_m(t)=2\ (m\le R),\quad t/r-2\ (R<m\le R^2),\quad
 d_2^\sharp(n)=\sum_{m|n,m\le R^2}P_m(\log n).
\]

### 2.1 定量 \(U^2\) 输入与移位窗（外域输入，逐字核）

MRSTT-II 在 Theorem 1.3 后、Remark 1.4 前（本地 `tmp/ref9/2411pdf.txt` 行 653–656）给出：当
\(X^{1/3+\varepsilon}\le H\le X^{1-\varepsilon}\) 时，存在 \(c=c(\varepsilon,\eta)>0\)，使得在某个 \(E_0\)（\(|E_0|=O(X^{1-c})\)）外，对 \(x\in[X,2X]\) 有
\[
 \|d_2-d_2^\sharp\|_{U^2(x,x+H]}\le X^{-c}.
 \tag{2.1}
\]
**参数更改的合法性**：MRSTT-I 在 (1.3) 后逐字写明其 correlation estimates 对任意固定 \(0<\eta\le1/(10k)\) 成立（常数可依赖 \(\eta\)）；且 MRSTT-II 把这个 \(k=2,\theta=1/3\) 估计归因于 MRSTT-I。因此取 \(\eta=\varepsilon/40\le1/20\) 合法；可取新的 \(c(\varepsilon,\eta)>0\)。

### 2.2 对偶 Gowers 上界（沿用 P215，并写清归一化）

对任意有限整数区间 \(I\)，任意 \(w\)，
\[
 \|w\|_{U^{2,*}(I)}\ll \|w\|_{L^4(I)}
\]
（概率归一；\(U^{2,*}\) 为 \(U^2\) 的对偶，见论文 (2.0)）。证明四步：Plancherel(Z) → Hölder → \(\|\widehat{G}\|_4=\|G\|_{U^2(\mathbb Z)}\) 与 Hausdorff–Young → \(\|1_I\|_{U^2}^4\ll H^3\)。应用于 \(w=d_2(\cdot+g)\) 和 \(w=d_2^\sharp\)：Shiu 的窗内矩给出两者 \(L^4\) 均 \(\ll(\log X)^{15/4}\)，**对一切 \(g\le X^\delta\) 与任意窗一致**。

### 2.3 新核心：**一致模型引理**（本轮证明）

设 \(t=\log x\)、\(0<\eta\le1/20\)、\(0<\delta<\eta/2\)。定义
\[
 S_g(t):=\sum_{\substack{m,m'\le R^2\\(m,m')|g}}
 P_m(t)P_{m'}(t)\frac{(m,m')}{mm'}.
\]
则一致地（\(X\le x\le2X,\ 1\le g\le X^\delta\)）：
\[
 S_g(t)=\frac{\sigma_{-1}(g)}{\zeta(2)}t^2
 \left(1+O(\delta)+O_\eta\!\left(\frac{\sigma_0(g)}{t}\right)\right).
 \tag{2.2}
\]
证明要点（完整细节见论文 §3.2）：
1. 写 \(m=da,m'=db\)，用 \(1_{(a,b)=1}=\sum_{e|(a,b)}\mu(e)\)，得
   \(S_g(t)=\sum_{d|g}\frac1d\sum_e\mu(e)B_d(e)^2\)，
   \(B_d(e)=\frac1e\sum_a P_{dea}(t)/a\)。
2. \(de\le R\) 区：\(B_d(e)=e^{-1}[t-2\log(de)+2\gamma+O_\eta(de/R)]\)。
   \(R<de\le R^2\) 区：\(B_d(e)=\frac ve[\log(R^2/(de))+\gamma+O(de/R^2)]=O_\eta(t/e)\)，其中 \(v=t/r-2\asymp_\eta1\)。
3. 设 \(A_d=t-2\log d+2\gamma\)。分拆 \(e\le R/d\) 与 \(e>R/d\)，把第一段延拓到无限 μ-和；误差 \(O_\eta(t^2d/R)+O(t)\)，贡献
   \[
   S_g(t)=\frac1{\zeta(2)}\sum_{d|g}\frac{A_d^2}{d}
   +O_\eta\!\left(\frac{t^2\sigma_0(g)}R\right)+O(t\sigma_{-1}(g)).
   \]
4. 由 \(d\le g\le X^\delta\) 得 \(\log d\le\delta t\)，所以
   \(\sum_{d|g}A_d^2/d=t^2\sigma_{-1}(g)(1+O(\delta))+O(t\sigma_{-1}(g))\)。
   又 \(t^2/R=o(t)\)，且 \(\sigma_0(g)\le\exp(O(\log X/\log\log X))=X^{o(1)}\)，故 (2.2) 成立。

**相对 P212 的一处书写修正**：P212 §1.2 在区 \(R<de\le R^2\) 把 \(B_d(e)\) 写成 \(u r/e\)（看似等式）。实际 harmonic 和是 \(\log(R^2/(de))+\gamma\)，并非常数。该区只需要上界 \(O_\eta(t/e)\)；不影响 P212 的最终 L_mm 结论，且在 P219 证明中已改正。**结论级修正：无，P212 定理仍成立；只是把非要点等式改为足够的上界。**

### 2.4 从模型到原相关：冻结 + 一致并集

- **交叉项**：写 \(f=d_2-d_2^\sharp\)，分拆
  \[
  \sum_I d_2d_2(\cdot+g)=\sum_I d_2^\sharp d_2^\sharp(\cdot+g)
   +\sum_I f\,d_2(\cdot+g)+\sum_I d_2^\sharp\,f(\cdot+g).
  \]
  第一交叉项用 (2.1) 在 x 处；第二交叉项用 \(f(\cdot+g)\) 在 \(x+g\) 的 \(U^2\) 小性。两项均
  \(\ll H X^{-c}(\log X)^{15/4}=o(H\log^2X)\)，对 g 一致。
- **冻结**：定义 \(d_{2,x}^\sharp(n)=\sum_{m|n}P_m(\log x)\)。对 \(n\in I\)，
  \(|d_2^\sharp(n)-d_{2,x}^\sharp(n)|\ll_\eta \frac{H}{Xr}\tau(n)\)；对 \(n+g\) 同样（因为 \(g\le X^\delta\le H\)）。Cauchy–Schwarz + Shiu 二阶矩 \(\sum_I\tau(n)^2\ll H(\log X)^3\) 得总差
  \(O_\eta(H^2(\log X)^2/(X\eta))=o(H\log^2X)\)，一致。
- **格点计数**：\(d_{2,x}^\sharp\) 的系数只依赖 \(\log x\)。对 \(m,m'\le R^2\)，同余方程有解当且仅当 \((m,m')|g\)，解数 \(=H(m,m')/(mm')+O(1)\)。故冻结合计 \(=H S_g(\log x)+O(R^4)\)，而 \(R^4=X^{\varepsilon/10}=o(H)\)。由一致模型引理和 \(\log x=\log X+O(1)\) 得主项。
- **并集**：取 \(E=E_0 \cup [2X-X^\delta,2X]\cup\bigcup_{0\le g\le X^\delta}(E_0-g)\cap[X,2X]\)。取 \(c_*=\min(c,1/2)\)，\(\delta=\min(c_*/8,\eta/4,\varepsilon/100)\)，\(\tau=c_*/2\)，则
  \(|E|\ll X^\delta+(1+X^\delta)|E_0|=O(X^{1-\tau})\)。限制 x 后 \(x\) 与 \(x+g\) 都在 \([X,2X]\) 且避开 \(E_0\)。

合成即得 P219。证毕。

## 3. 独立对抗审计（Referee，全新上下文）

**裁定：ACCEPT WITH CORRECTIONS（无致命缺口）。** Referee 独立重推了：
- 一致模型引理的每步，特别是 \(R<de\le R^2\) 区的上界、μ-和延拓误差 \(O_\eta(t^2d/R)\)、\(\sigma_0(g)\) 因子与 \(t^2/R=o(t)\)；
- 冻结误差与 Shiu 的适用性（\(\tau^2,\tau^4\) 非负乘性，\(H\ge X^{1/3+\varepsilon}\) 在 Shiu 允许范围内）；
- 移位窗双 Gowers 项的 H 归一化恰为一次、无隐藏平移；
- 并集测度与移位窗范围；
- 变更 \(\eta=\varepsilon/40\) 的原文依据。

**强制修正（已全部采纳进论文稿）**：
1. 显式写出概率归一 \(L^4\) 与 \(U^{2,*}\) 的对偶定义；
2. 用 \(c_*=\min(c,1/2)\) 控制 \(|E|\) 的两项同阶吸收（并明确 \(\delta\le1-c_*/2\)）；
3. 在引用中写清“MRSTT-II 归因 k=2 估计给 MRSTT-I；MRSTT-I 允许任意固定 η”的链，不只依赖默认 η。

完整审计文件：`tmp/round67/audit-p219/audit.md`。

## 4. 新颖性与定位审计（独立）

**裁定（保守）**：在已检索的文献中，**未发现**“一个例外集、对所有 \(1\le g\le X^{\delta(\varepsilon)}\) 同时成立”的短区间除子相关陈述。最接近者：
- **PSW**（arXiv:2503.02962, Thm 1.2）：**x 与 h 双重平均**（联合 L¹），不是 all-h、也不是固定窗；窗长可远短于本定理，故**不得说本定理更强**，只定量词不同。
- **MRSTT-II**（arXiv:2411.05770, Thm 1.6）：全程 n 平均、几乎 all h；不是 a.e.-x 固定短窗，也不是关于 h 的 max/all 界。
- **Walsh**（arXiv:2610.40439, Thm 1.1）：固定 h 的全局 x 平均；既非 a.e.-x 也非 h-一致。

**保留意见**：(i) arXiv 元数据/摘要检索 + 定点全文，不是 MathSciNet/zbMATH 的穷尽全文审计；(ii) 我们的新范围在技术上确实是在已有一致化的 \(U^2\) 输入与模型估计上做并集，属于**定量统一化定理**，不宣称新方法；(iii) P216 本身尚未外审。论文 §6 按此如实书写，不作 priority claim。

**旁路记录**：本轮检索方向 8 时见 arXiv:2509.24152v4 的 Comments 明示该文主定理通常弱于 Cauchy–Schwarz 平凡界、已从 arXiv 撤下（作者网站保留草稿；本地留档 `tmp/round67/2509.24152v4_abs.html`）。这提醒：**不得**把该文 v1/v2 的旧结论当作方向 8 的无条件输入；如需方向 8，必须重新按 v4 状态审计。本轮不将它入账为新结论。

## 5. 论文与台账

- **英文论文已归档**：`docs/papers/simultaneous-small-shift-divisor-correlations.md`（完整证明、记号、外部输入、新颖性受限说明、范围声明）。
- **P219 入台账**（`docs/REPORT.md` §9.1）：新定理，**已证**；证据锚点 = ROUND67 + 论文 + 独立 Referee。
- **台账总数**：249 → **250**（REPORT §0 / §9.1 标题 / README 三处同步）。
- **开放子项数**：本轮不新设 ⏳，§9.2 计数保持 **74**。P196.1 原行仍为小 H 缺口；P219 不改其状态，只在其“大 H 段”旁补充“现已有同时小移位版本”。
- **P212 记录勘误**：仅改正 \(B_d(e)\) 在 \(R<de\le R^2\) 区的非要点写法（等式→上界），不改变 P212 结论或证据锚点。
- **文献元数据**：本轮所引 MRSTT-I 作者为 K. Matomäki, X. Shao, T. Tao, J. Teräväinen（4 人）；MRSTT-II 作者为 K. Matomäki, M. Radziwiłł, X. Shao, T. Tao, J. Teräväinen（5 人）。旧论文 P216 的 [MRTT]/[MRTT1] 参考条目曾把两篇作者列错（II 漏 X. Shao、I 多列 M. Radziwiłł）；本轮在论文与旧稿中均按 arXiv API 元数据纠正（不改 P216 数学内容）。

## 6. 成果层级与下一步

- **P219 满足“无条件正面新定理”的形式要求**：有完整严格证明链、无未证猜想、存在无穷多渐近实例、参数域（g 的多项式一致范围）超越 P216 的固定移位陈述。
- **诚实限度**：这是 P216 的**同时小移位**加强，不是孪生素数猜想的证明，也未把 \(H\) 门槛从 \(X^{1/3+\varepsilon}\) 降低。将其视为“边界的一次可验证扩张”，而非突破性成果。
- **下一步（保持 goal active）**：继续按边界循环。P217/P196.1 小 H 的定量 \(U^2\) 缺口仍为阻塞；方向 7（零点四重相关精确化）/9（étale 层剩余面）仍未系统穷尽；方向 8 的旧候选已撤稿，需按 v4 重新排雷。任何新桥梁仍必须满足“无条件、严格证明、非平凡域”的准入。

## 7. 口径声明

本轮零数值计算；所有外部输入均有本地存档行号或 arXiv 元数据；独立 Referee 与本会话 Prover 分离上下文；新颖性检索明确标注覆盖限制。不构成孪生素数猜想的证明或证伪。

## 8. 本地自动验证

- `python -m pytest tests/ -q` → **777 passed in 885.87s**（2026-12-25；全量套件通过）。
- `python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**（台账 250 条、README 250 条、站点 13 篇论文与 HTML 兄弟页一致）。
- `python tools/update_site.py` → `regenerated index.html (13 papers), 14 doc pages, sitemap.xml (40 urls), robots.txt, CITATION.cff`。
- 数学验证：独立 Referee 的 ACCEPT WITH CORRECTIONS 裁定与全部强制修正（阶数/归一/引用链）已并入论文；本会话未把任何数值实验当作定理证据。
