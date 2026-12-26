# twinsieve — 孪生素数猜想的工程化推进

**结论先行：孪生素数猜想既未被证明、也未被证伪。** 本项目不产出"证明"，产出的是让这个问题可计算、可复跑、可证伪性检验的工程底座。

**最新更正（#70，2026-12-25）——撤回 P215/P216/P219–P221 的原证**：复核对偶 Gowers 界时发现，P215 原证所依据的**普适** Hausdorff–Young 步误用于 \(p=4>2\)（该不等式只对 \(1\le p\le2\) 给出 \(\ell^p\to L^{p'}\)）。ROUND70 给出反例族（P222）：对任意 H 存在 w:I→{±1}，使 \(\|w\|_{U^2(I)}^4\le 6/H\)；取 \(h=w/\|w\|_{U^2(I)}\) 得 \(\|w\|_{U^{2,*}(I)}\ge (H/6)^{1/4}\)，故普适界 \(\|w\|_{U^{2,*}(I)}\ll\|w\|_{L^4(I)}\) 无绝对常数。因此依赖该引理的 P215/P216/P219/P220/P221 原证**全部撤回**（其中 P215(U) 的 d₂-specific 陈述及下游命题未被证明，也未证伪，退回被阻塞/未证；P215(L) 的旧证伪亦失效）；P212 模型计算与 MRSTT 的 U² 输入不受影响。详见 [ROUND70](docs/ROUND70-retraction-dual-gowers.md)，主报告 §9 的 P215/P216/P219–P221 行与 §10.3 的 C-48 已同步更正。**它不证明孪生素数猜想。**

**#71 有效增量（模型侧）**：已撤回的 P219 证明中，不依赖 P215 的模型部分被独立成新定理 **P223**：对任意固定 \(\theta\in(0,1/2)\)、\(\kappa>0\)，以及任意 \(0<\eta\le1/20,\ 4\eta\le\theta\)，取 \(\delta=\min(\eta/4,\kappa/100)\)，则对所有充分大的 \(X\)、\(X^\theta\le H\le X/(\log X)^2\)、一切 \(x\in[X,2X]\)、一切 \(1\le g\le X^\delta\)，关于 MRSTT 近似函数 \(d_2^\sharp\) 有
\[
\sum_{x<n\le x+H}d_2^\sharp(n)d_2^\sharp(n+g)=\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2(1+O(\kappa)).
\]
证明不使用 P215/P216/P222，且对 \(x\) 无例外集。**它只关于近似 \(d_2^\sharp\)，不恢复关于真实 \(d_2\) 的 P216/P219。** 见 [`ROUND71-model-only-salvage.md`](docs/ROUND71-model-only-salvage.md) 与 [`docs/papers/model-divisor-correlation-short-intervals.md`](docs/papers/model-divisor-correlation-short-intervals.md)。

**#72–76 真实除子相关的无条件下界（P224/P225）**：对任意固定 \(\theta\in(0,1/2)\) 与 \(0<\rho<1\)，取 \(\eta=\theta/4\le1/8\)（不依赖 MRTT 的 η≤1/20 相关估计）及 \(c_{\theta,\rho}=(1-\rho)\theta^2/16\)；存在 \(\delta(\theta,\rho)>0\)，使对所有充分大的 X、\(X^\theta\le H\le X/(\log X)^2\)、一切 x∈[X,2X]、一切 \(1\le g\le X^\delta\)，
\[\sum_{x<n\le x+H}d_2(n)d_2(n+g)\ge c_{\theta,\rho}\,\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.\]
\(\rho\to0\) 时常数任意接近 \(\theta^2/16\)（固定 1/2 误差因子为 \(\theta^2/32\)）。取最大 g 还得到无条件单边极值下界 \(\max_{g\le X^\delta}\sum_I d_2(n)d_2(n+g)\ge c_{\theta,\rho}\,e^\gamma/\zeta(2)\,H(\log X)^2\log\log X(1+o(1))\)（P225）。**均为真实 d₂ 的下界，无上界；不依赖 P215/P216/P222，也不证明孪生素数。** 见 [`ROUND72-true-divisor-lower-bound.md`](docs/ROUND72-true-divisor-lower-bound.md)、[`ROUND73-optimized-lower-bound-and-max.md`](docs/ROUND73-optimized-lower-bound-and-max.md)、[`ROUND74-exact-constant-and-long-windows.md`](docs/ROUND74-exact-constant-and-long-windows.md)、[`ROUND75-no-eta-cap.md`](docs/ROUND75-no-eta-cap.md)、[`ROUND76-arbitrary-precision-constant.md`](docs/ROUND76-arbitrary-precision-constant.md)。

**#77 正确阶界（P226）**：修正 P215 的假 \(L^4\) 对偶上界：对任意区间 \(I\)（长 \(H\)）与 \(w\)，
\[\|w\|_{U^{2,*}(I)}\le H^{1/4}\|w\|_{L^2(I)},\]
且由 P222 的符号反例，\(H^{1/4}\) 阶最优。该正确上界带 \(H^{1/4}\) 损失，代入 \(w=d_2(\cdot+g)\) 给 \(H^{1/4}(\log X)^{3/2}\)，不能恢复 P216/P219。见 [`ROUND77-sharp-dual-gowers-bound.md`](docs/ROUND77-sharp-dual-gowers-bound.md)。

**#78 更强且更初等的下界（P227）**：用 \(g_Y(n)=\sum_{d|n,d\le Y}1\le d_2(n)\)（\(Y=\sqrt H\)）替代 MRSTT 近似。对任意固定 \(\theta\in(0,1)\)、\(0<\rho<1\)，令 \(\delta=\theta\rho/2\)；则对所有充分大 X、\(X^\theta\le H\le X\)、一切 x∈[X,2X]、一切 \(1\le g\le X^\delta\)，
\[\sum_{x<n\le x+H}d_2(n)d_2(n+g)\ge (1-\rho)^2\frac{\theta^2}{4}\,\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.\]
令 \(\rho\to0\) 常数任意接近 \(\theta^2/(4\zeta(2))\)；较 P224 常数×4、\(\theta\) 扩到任意 <1、H 上界扩到 X。ρ=1/loglogX 给参数无关版。见 [`ROUND78-elementary-minorant-lower-bound.md`](docs/ROUND78-elementary-minorant-lower-bound.md) 与 [`docs/papers/short-interval-additive-divisor-minorant.md`](docs/papers/short-interval-additive-divisor-minorant.md)。

**#79 长区间上界（P228，原范围已撤回）**：原报称取 \(Y=2\sqrt X\) 可对 \(H\ge X^{1/2+\delta}\) 得 P228 上界。ROUND88 复核发现 CRT 误差 \(O(X)\) 与主项的比值是 \(X/[H(\log X)^2]\)，由该下界只能得到 \(X^{1/2-\delta}/\log^2X\)（发散），原报把方向写反，故原证明失效、该范围撤回。见 [`ROUND88-p228-erratum-nearfull-asymptotic.md`](docs/ROUND88-p228-erratum-nearfull-asymptotic.md)。

**#80 高阶除子下界（P229）**：用截断卷积 minorant \(g_{3,Y}(n)=\sum_{d|n,d\le Y}d_2(d)\le d_3(n)\) 与 \(g_{2,Y}\)，对任意固定 \(\theta\in(0,1)\)、所有 \(X^\theta\le H\le X\)、一切 x∈[X,2X]、**一切 g≥1**，得到
\[\sum_{x<n\le x+H}d_3(n)d_2(n+g)\ge(\theta^3/200-o(1))H(\log X)^3.\]
关键常数来自 union bound \(1-2\sum_p p^{-2}>0.08\) 与加权互素和。仍为单边下界，常数小；不是孪生定理。见 [`ROUND80-higher-divisor-minorant-lower-bound.md`](docs/ROUND80-higher-divisor-minorant-lower-bound.md) 与 [`docs/papers/short-interval-higher-divisor-minorant.md`](docs/papers/short-interval-higher-divisor-minorant.md)。

**#81 d₃d₃ 短区间下界（P230）**：对任意固定 \(\theta\in(0,1)\)、所有 \(X^\theta\le H\le X\)、一切 x∈[X,2X]、**一切 g≥1**，
\[\sum_{x<n\le x+H}d_3(n)d_3(n+g)\ge \frac{\theta^4}{640}\,H(\log X)^4-O_\theta(H(\log X)^3).\]
由截断卷积 minorant、Möbius 反演、Selberg–Delange、Euler 乘积下界 \(\prod_p(1-c_p^2)>0.18\) 得出。仍是单边下界，常数小；不解决 d₃d₃ 加性除子问题。见 [`ROUND81-triple-divisor-lower-bound.md`](docs/ROUND81-triple-divisor-lower-bound.md) 与 [`docs/papers/short-interval-triple-divisor-lower-bound.md`](docs/papers/short-interval-triple-divisor-lower-bound.md)。

**#82 固定移位精确 minorant 常数（P231）**：令 \(C_3=\prod_p(1-(2/p-1/p^2)^2)>0.18\)。对任意固定 \(\theta\in(0,1)\)、\(X^\theta\le H\le X\)、一切 x∈[X,2X]，
\[\sum_{x<n\le x+H}d_3(n)d_3(n+1)\ge\left(\frac{C_3\theta^4}{64}-o(1)\right)H(\log X)^4\]
（特别常数 \(>9\theta^4/3200\)，为 P230 的 \(\theta^4/640\) 的约 1.8 倍）。这是 g=1 的精确 minorant 渐近；其他 g 仍只有 P230 的 \(\theta^4/640\)。见 [`ROUND82-sharp-fixed-shift-constant.md`](docs/ROUND82-sharp-fixed-shift-constant.md)。

**#83 任意阶 d_k d_l 统一短区间下界（P232）**：对任意固定 \(k,l\ge2\)、\(\theta\in(0,1)\)，令 \(r_{p,k}=1-(1-1/p)^{k-1}\), \(C_{k,l}=\prod_p(1-r_{p,k}r_{p,l})>0\), \(c_{k,l}=C_{k,l}/[2^{k+l-2}(k-1)!(l-1)!]\)。则对所有 \(X^\theta\le H\le X\)、一切 x∈[X,2X]、一切 \(g\ge1\)，
\[\sum_{x<n\le x+H}d_k(n)d_l(n+g)\ge c_{k,l}\theta^{k+l-2}H(\log X)^{k+l-2}-o(H(\log X)^{k+l-2}).\]
统一并改进 P229、P230、P231；对 k=l=2 在 g=1 恢复 P227 的极限常数（一般 g 时 P227 有额外因子 σ_{−1}(g)，更强）。仍是单边下界。见 [`ROUND83-all-order-divisor-correlations.md`](docs/ROUND83-all-order-divisor-correlations.md) 与 [`docs/papers/short-interval-all-divisor-correlations.md`](docs/papers/short-interval-all-divisor-correlations.md)。

**#84 任意阶奇异级数版（P233）**：对固定 \(k,l\ge2\), \(\theta\in(0,1)\), \(0<\varepsilon<1/2\)，令 \(\delta=\varepsilon\theta\)。所有 \(X^\theta\le H\le X\)、一切 x、\(1\le g\le X^\delta\)：
\[\sum d_k(n)d_l(n+g)\ge\bigl(c_{k,l}(1-2\varepsilon)^{k+l-2}\theta^{k+l-2}\sigma_{-1}(g)-o(1)\bigr)H(\log X)^{k+l-2}.\]
由 gcd 分层恢复奇异级数因子；k=l=2 时（允许损失）回到 P227 的 σ_{−1}(g) 因子。仍为单边下界，缩小 shift 幂范围。见 [`ROUND84-singular-series-all-order.md`](docs/ROUND84-singular-series-all-order.md)。

**#86 任意阶最大移位下界（P234）**：在 P233 参数下，
\[\max_{1\le g\le X^\delta}\sum d_k(n)d_l(n+g)\ge c_{k,l}(1-2\varepsilon)^K\theta^K e^\gamma H(\log X)^K\log\log X(1+o(1)).\]
由 P233 + Gronwall 得；是极值下界，仍非主项渐近。见 [`ROUND86-max-shift-singular-series.md`](docs/ROUND86-max-shift-singular-series.md)。

**#87 局部奇异级数识别（P235）**：对所有固定 \(k,l\ge2\)，P232 的 Euler 常数 \(C_{k,l}=\prod_p(1-r_{p,k}r_{p,l})\) 恰好等于移位1的局部奇异级数 \(\mathfrak S_{k,l}(1)=\prod_p(1-p^{-1})^{K}\int_{\mathbb Z_p}d_k(p^{v_p(u)})d_l(p^{v_p(u+1)})du\)。因此 g=1 的 minorant 下界常数正是 \(\mathfrak S_{k,l}(1)/[2^K(k-1)!(l-1)!]\)，相对预期主常数少 \(2^{-K}\)。由局部计算证明，不依赖 Walsh 的全局渐近。见 [`ROUND87-local-singular-series-identification.md`](docs/ROUND87-local-singular-series-identification.md)。

**#88 P228 误差修正与 P236**：撤回 P228 在 \(H\ge X^{1/2+\delta}\) 的已证状态（CRT 误差方向写反）。用上下两个截断 \(D_-=\sqrt X,D_+=2\sqrt X\) 做除子配对，得到一个正确的近全长区间两侧渐近（P236）：对固定 \(0<\eta<1\)、\(H\ge X/(\log X)^{2-\eta}\)、一切 \(x\in[X,2X]\)、\(1\le g\le X\)，
\[\sum_{x<n\le x+H}d_2(n)d_2(n+g)=\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2\left(1+O_\eta((\log X)^{-\eta})\right).\]
这不触及大除子相消，只是修正原证明错误；见 [`ROUND88-p228-erratum-nearfull-asymptotic.md`](docs/ROUND88-p228-erratum-nearfull-asymptotic.md)。

**#89 中段区间的双侧渐近（P237，PSW 导入 + (4.18) 误印勘误）**：把中段区间问题转为文献导入——最强可抓取定理是 Pliego–Sun–Wang arXiv:2503.02962v1 Thm 1.2（**未经评审预印本**，(x,h) 双重 L¹ 平均）。对固定 \(\delta\in(0,1/2)\)、\(\varepsilon_1,\varepsilon_2\in(0,1)\)、一切 \(H\in[X^{1/2+\delta},X^{1-\varepsilon_1}]\)、一切 \(G\in[(\log X)^{2000\log 2},H^{1-\varepsilon_2}]\)，
\[\sum_{X<x\le 2X}\sum_{1\le g\le G}\Bigl|\sum_{x<n\le x+H}d_2(n)d_2(n+g)-\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2\Bigr|=o\bigl(XHG(\log X)^2\bigr),\]
且对每个固定 \(\varepsilon\in(0,1)\)，除 \(o_{\delta,\varepsilon_1,\varepsilon_2,\varepsilon}(XG)\) 个 \((x,g)\) 外上式主项以相对误差 \(\le\varepsilon\) 成立（C1 量词形式，不得沿 \(\varepsilon\downarrow0\) 序列对角化）。主常数 \(\sigma_{-1}(g)/\zeta(2)\) **直接证明**：PSW 印刷版 (4.18) 系误印（第二乘积遗漏 \((n,q_1)=1\)；反例 \((2,3,3)\)：真实 8/9 vs 印刷 7/3），按其残差定义修正后 \(A_2(q)=1/q\)，再用 \(s=2\) 的经典 Ramanujan 和恒等式闭合（独立 Referee 精确有理验证 + Walsh/MRT-I–II 归一化旁证）。**仅 (x,g) 双重平均，非逐点、不含固定移位；P228 保持撤回。** 见 [`ROUND89-psw-averaged-short-interval-asymptotic.md`](docs/ROUND89-psw-averaged-short-interval-asymptotic.md)。

**#90 detector-delta 蒸馏：临界二分与分辨力等级（Z6–Z11）**：round42 产线笔记的 **delta 部分**（核心定理已发表为 N26）经**独立 Referee 复核**（ACCEPT WITH CORRECTIONS，10 处修正全部入稿）并蒸馏为英文论文 [`docs/papers/detector-resolution-hierarchy.md`](docs/papers/detector-resolution-hierarchy.md)，六项结果：① **消没理想结构**——整数矩下多项式在复合 profile 上消没的空间恰为理想 J（同签名差生成），J 在素点处为零 ⇒ 复合 moment 曲线的 **Zariski 闭包含素点**（N26 的几何内核；生成元 `d₂²−d₄` 在全部平方自由数上恒零）；② **函数类两向**——有理函数（含 definedness）/ LRS 剖面（多项式前因子反向递推）/ 素性指示本身非 LRS（SML，周期步用 `f∈{0,1}`）全部排除；而任意剖面平凡存在、**Weil 1935 整函数插值**在全部平方自由整数上实现素性检测 ⇒ 不可能性**纯代数**，解析类可逃逸（Weil 引用补页码 C. R. 200 (1935) 918–920 + Math. Ann. 111 (1935) 178–182 + 现代锚点 arXiv:1802.03924v3；归属系间接多源确认）；③ **无穷矩级数**——指数衰减不可能，超多项式衰减**开放**（精确表述 = 整 Dirichlet 级数能否在 s=−2,−3,… 全零而 D(−1)=1）；④ **临界二分**——平方自由集 S∋素数上多项式检测存在 ⟺ Ω(S) 有限（Q_C **整层**正确性引 [Q26] (2.4)、唯一性引 [U26] Thm 1.1——原稿两处定理错挂已更正）；⑤ **临界计数**——`|B_P(x)| ≥ π(x)` 且尖锐（二分：全坏 profile 取等 / 某复合 profile 全坏；固定 r 平方自由计数常数 = **1**，Hardy–Wright Thm 437 / Montgomery–Vaughan MNT I Thm 7.19，**6/π² 被 10⁶ 实算 78498/209867/206964 排除**）；⑥ **分辨力三级 + 两屏障逻辑独立**——筛权重类在 sifted 集上常值 < 矩多项式类（有界层成功 / 全局失败）< 矩全函数类完全；双向显式分离集（有界层筛真/代假；未筛集 S={平方自由≤x}、z=x 代真/筛假）；H-3 半素数括注限定 **α<1/2**（原括注在 α≥1/2 为假）。台账新增 **Z6–Z11** 六行（268 → 274 条；台账 Z 组编号与 §2.27 产线步骤标签非同一空间，见 Z6 行编号说明）。**不证明孪生素数猜想，不改进任何 H₁ 上界。** 见 [`ROUND90-detector-delta-distillation.md`](docs/ROUND90-detector-delta-distillation.md)。

**#91 全阶平均奇异级数常数（P238）+ 7/3→5/3 勘误清扫**：把 round-89 导入的 PSW 平均渐近的**常数部分**推到全阶闭式——对一切固定 \(k,\ell\ge2\)、\(h\ge1\)，PSW (4.22) 的平均奇异级数常数（以 round-89 修正系数计算）闭式求值为
\[c_{h,k,\ell}=\frac{\mathfrak S_{k,\ell}(h)}{\Gamma(k)\Gamma(\ell)},\qquad
\mathfrak S_{k,\ell}(h)=\prod_p\Bigl(1-\frac1p\Bigr)^{k+\ell-2}\int_{\mathbb Z_p}d_k\bigl(p^{v_p(u)}\bigr)d_\ell\bigl(p^{v_p(u+h)}\bigr)\,du,\]
逐项等于同行评审 **MRT-II Thm 1.1(i) 的显式常数 \(C_{k,\ell,h}\)** 与 MRT-I (11) 预测的前导系数（归一化词典：**PSW 平均常数 = Walsh/MRT 奇异级数 ÷ ΓΓ**）。关键局部恒等式 \(F_p(h)=(1-1/p)^{k+\ell-2}I_{p,h}\)（解析证明 + 1650 点精确网格 + 三条独立 I-路含精确剩余类暴力和）；四门全闭，其中门 c 由**独立 Referee 端到端精确检查严格认证（16 行，Q=600）**。**后果**：① 平均理论携带完整 Walsh 归一化——平均常数恰为截断 minorant 常数（P232/P235）的 \(2^K\) 倍，**P235 的 \(2^{-K}\) 缺口 = 大除子尾部**（平均意义已识别；逐点闭合仍开放，P228 保持撤回）；② \(\rho_p(a)=1+\cdots+t^a\iff k=\ell=2\)，否则逐素数饱和（p=2 精确值 2, 16/5, 52/7, 40/9, 5136/31），故 **P233 型 \(\sigma_{-1}(g)\) 移位因子是 k=ℓ=2 特有**，不延续到高阶。附 **7/3→5/3 勘误清扫**（10 文件；Σ_{j≥0}(j+2)/3^j = 15/4 非 21/4；误印判定不变：8/9 ≠ 5/3）与 README 过时计数修正（226 → 275 与真实状态分布）。**仅平均量词（非逐点 in x、不含固定 h）；PSW 为未经评审预印本（常数求值只用其残差定义、不依赖其证明）；台账 274 → 275 条。** 见 [`ROUND91-psw-all-order-averaged-constant.md`](docs/ROUND91-psw-all-order-averaged-constant.md)。

**#92 差分屏障（P239）+ 切片局限（P240）+ 「两个幂」勘误**：把 round-89 遗留的非形式论断「全局二元加性除子渐近做差分换窗后差两个 \(X\) 的幂」升格为**已证屏障命题**并给出精确形态。**P239（差分屏障）**：固定 \(g\) 的全局渐近仅以尺寸型假设 \(|A_g(t)-M_g(t)|\le E(t)\)（\(E\) 非降）给出时，(i) 精确恒等式 \(S-m_g=R(x+H)-R(x)\)；(ii) 转移 \(\sup|S-m_g|\le E(2X)+E(2X+H)\le2E(3X)\)（常数比 1.134@H=X，无指数损失）；(iii) 类 sup 的**精确值** \(B^*=E(2X)+E(2X+H)\)（\(H\)-adic 平方波 witness 每窗同时达 \(E(x+H)+E(x)\)、\(x=2X\) 达标；单窗两点尖峰）——故以该尺寸假设为**全部**前提的推断不得低于 \(B^*\)（抽象 witness 层 no-go：不断言真实 \(d_2\) 失效、不否定 P228）；(iv) TV-最优（最劣误差 \(\sum_n E(n)|\Delta W(n)|\) 精确，类 inf TV \(=2\)，平滑不改 \(E\)-尺度）。实例化当前最优全局误差 \(E=X^{2/3+\varepsilon}\)（DI82a 经 Drappeau Thm B 逐字锚定）：**逐点窗口非平凡 \(\iff H\gg X^{2/3+\varepsilon}/(\log X)^2\)；PSW 范围 \(H=X^{1/2+\delta}\) 缺口 = 指数 \(1/6+\varepsilon-\delta\) 另加 \((\log X)^2\)**（精确分数 37/600 @ \(\varepsilon=1/50,\delta=1/8\)）。**P240（切片局限）**：P237 盒式 \(L^1\) 对固定移位的切片含量 \(\le\eta\cdot X\cdot G\zeta(2)/(\varepsilon\sigma_{-1}(g_0))\) 且对预算形状紧（\(K=X\) 型 witness）；切片判据 \(\eta(X)G(X)=o(1)\) 现状不可改进地不满足（启发式注带范围词：只对 \(G\gtrsim H^{1/2}\)；小 \(G\) 切片成功 = 平凡侧）。**附带勘误（C-3）**：尖锐逐点平凡 \(S\ll H\cdot X^{o(1)}\)（Wigert；PSW 范围 \(X^{1/2+\delta+o(1)}\)，任务书「m+X」基线退役）、尖锐平凡 \(L^2=X^{2+2\delta+o(1)}\)；差分界胜尖锐平凡 \(\iff\delta>1/6+\varepsilon\)——**与主项阈值同点**（屏障指数一致）。**「两个幂」为定量误导，按勘误登记（REPORT §10.3 C-49）**；独立 Referee 裁定 ACCEPT WITH CORRECTIONS（C-1 no-go 常数形态 / C-2 达界 witness 合法性 / C-3 平凡基线完备化，强制项全部落稿）。台账 275 → **277** 条（已证 211 → 213）；P228 保持撤回；缺的输入具名 = **固定 \(g\) 的窗尺度色散**，不可由全局公式的更聪明读法替代。不证明孪生。见 [`ROUND92-differencing-barrier.md`](docs/ROUND92-differencing-barrier.md) 与论文 [`docs/papers/differencing-barrier.md`](docs/papers/differencing-barrier.md)。

**#93 窗尺度谱工具清查（P241：缺失引理 ML-B 具名，裁定 CONDITIONAL）**：侦察轮（Scout + Writer，**非证明轮**），兑现 #92 接口「盘点窗尺度色散原料清单」。对 2026-12-26 可抓取的已发表候选逐条实抓分类（每行对 fetch 逐字核验）：**17 个候选无一为窗尺度**——全部 GLOBAL-ONLY（误差只依赖全局端点/移位，P239 判不可用）或 L²-ONLY（对谱/窗位/移位的二阶矩，round-92 判固定 \(g\) 零密度内容）。清单 = DI82a（经 Drappeau Thm B 逐字）、DI82b 谱大筛（含 **Thm 7 区间输入特例**——唯一带窗形状输入的已发表谱陈述，仍 L²：Q/N 方向携带整块 \(N\) 非 \(H\)）、Drappeau Thm 2.1/5.1、Motohashi 1994 Thm 1（全局、仅移位一致）/ Thm 3–4（对**任意紧支权**的精确谱恒等式——恒等式本身**窗无关**；numdam 全文 PDF 实抓）、Balkanova–Frolenkov（"the same upper bound"；全文零 "short interval"）、Topacogullari 全部 5 篇（移位一致 \(h\ll x^{15/19}\)，权为全局平滑窗）、Walsh（常数 \(O_{k,l,h,\Phi}\) 依权，非窗一致）、MRT-II（"short ranges" = 短**移位**，窗全局）、PSW（盒式 \(L^1\)，grep 实证零谱内容；P240 已挡切片）、Ivić–Zhai（**unary 逐点先例** \(\Delta(x+U)-\Delta(x)\ll_\varepsilon x^{1/4+\varepsilon}U^{1/4}\)（\(1\ll U\ll x^{3/5}\)）+ 其 Ω-尺度 \(V\gg U^{1/2}\) 在 \(H\ge X^{1/2+\delta}\) 亚主项 ⇒ **无 Ω-屏障**）、Qi–Qiao 2608.29558（「短区间」是**谱参数 \(t_j\)** 的——陷阱①）、BFKM 线短区间 Kloosterman（对象级，无谱内容——陷阱②）、Linnik 色散（移位平均二阶矩——陷阱③）、Estermann zeta 文献（无窗尺度 Ω 机器——陷阱④）。**裁定 CONDITIONAL**：无现成工具，但 Prover 路线良定义且不被阻挡——恒等式窗无关（Motohashi Thm 3/4）、大筛半边已备（DI82b Thm 7：窗输入的谱 \(L^2\) 无超额，\(Y\) 可至 \(Q^2/N\)）、无 Ω-屏障；**缺失输入具名为开放引理 ML-B（窗化 Motohashi 误差界）**：固定 \(g\)，\(\sup_{x\in[X,2X]}(|e_{cont}|+|e_{disc}|+|e_{hol}|)\ll_{g,\delta,\varepsilon}H(\log X)^2X^{-\gamma+\varepsilon}\)（三项谱项 = Motohashi 恒等式作用于窗 \(W_{x,H}\)，\(H\in[X^{1/2+\delta},X]\)）——ML-B ⟹ P228 恢复形态（逐点 in \(x\)）直接成立；子引理 **ML-B1**（保 \(\Theta(\kappa_j;W_{x,H})\) 相位的 \(\sup_x\) 谱大筛——DI 大筛相位盲，此为真正开放内容）/ **ML-B2**（连续谱逐点界，频截 \(\asymp X/H\le X^{1/2-\delta}\)）；预谱等价门 **ML-C**（窗位 sup 版 Kloosterman 大筛 + 幂节省；\(H=X\) 时须退化为 DI82a/Drappeau Thm 5.1 = 内建一致性检查）。台账 277 → **278** 条（开放 20 → 21，**P241 = 开放**：引理本身未证；清查部分已证——17 候选全非窗尺度 + 无 Ω-屏障）。不证明孪生。见 [`ROUND93-window-scale-tool-inventory.md`](docs/ROUND93-window-scale-tool-inventory.md) 与论文 [`docs/papers/differencing-barrier.md`](docs/papers/differencing-barrier.md) §6–§7。

**#94 ML-B 谱内部：连续+全纯项闭合、相位表、方法类障碍 P242（ML‑B1′ = 唯一剩余门，P243 记账）**：证明轮（Prover + 独立 Referee 盲审 **ACCEPT WITH CORRECTIONS**，C‑1..C‑8 强制/小修全部落稿），兑现 #93 接口「攻 ML-B 偏引理」；两条用户中途工具动作 = **相位提取** + **伪谱序列**。**已证（P243，无条件）**：① **ML‑B2 连续谱项**——Motohashi (2.13) 零平衡 Γ‑消去恒等式（本轮新证，精确：Euler prefactor 与外 prefactor 逐字相消；ξ = k−½ 时余 Γ(k)/Γ(k−1) = k−1）+ Ingham 第四矩 + |1/ζ| 点界 ⟹ sup_x|e_cont| ≪ X^{1/2}log⁷X ≪ H(logX)²X^{−γ}（任意 γ<δ，一致 x；对数账显式 = 7）——**连续谱不是障碍**；② **全纯项** |e_hol| ≪ H·X^{−5}polylog（精确代换恒等式 T_k(u) = (u/(k−1))(1+O(k/u)) 恰好吃掉 (k−1) prefactor——C‑7）；③ **引理 A 相位表**（C‑1/C‑8 修正后）：窗口变换 Θ(κ;W_{x,H}) 首项相位 φ = **−κ·log x**（四区域一致）、振幅支集 [0,X/H]、带内振荡 ≍ (X/H)·logX/2π ≫1 圈、邻项相位步 logX/κ_j→0（对齐）、带边逐窗漂移 ≍1（共振匹配；全程漂移 ≫1 需 H≪X——C‑6）。**已证（P242，方法类障碍；P239 的谱类比；双形式）**：**(R)** 修正类 𝕀（**不含 Hecke 关系 (2.3)/(2.9)**——左端 Σσ_ν(n)t_j(n)n^{−s} 随 t_j(n) ↦ e^{iφ_j}t_j(n) 旋转、右端不动；该排除恰 = (W) 伪族所弃的 Hecke 乘性）的全部已发表相位盲输入在逐形式相位旋转下不变 ⟹ 任何仅消费 𝕀 的 ML‑B1 证明必须把**对齐幅度和** M = g^{1/2}Σα_j|t_j(g)|H_j²|Θ_j| 本身压到目标尺度，而已发表最优 = C‑S 尺度 d(g)^{1/2}X^{3/2}H^{−1}log^{11}，**显式缺口 X^{1/2−2δ+γ}·log⁹**（幂缺口 ⟺ δ<1/4+γ/2；δ=1/8、γ=1/16 精确 X^{5/16}·log⁹）无已发表输入可缩短任何 X‑幂；**(W)** 单位模伪谱族（|t̃_j(n)| ≡ 1——C‑4）在相位盲约束类内逐窗击败机器（≍ g^{1/2}X^{3/2}H^{−1}·max(O(1),log(x/K₀²)) ≫ 目标），共振 X 子列（正 log‑密度）上 sup/L² 分离 ≍ **(X/H)^{1/2}**——该损失**不是** L²↔sup 的普遍性质（Gram 核 |Ψ̂| ≥ ½ 于簇内 ⟹ 簇内不可分离；相位盲路线死在 L² 步本身）；**伪 ≠ 真**（伪族违反两点迹恒等式/Hecke 乘性/实符号结构）。**剩余单门 = ML‑B1′**（C‑5 修正后尺度：sup_{x∈[X,2X]} 的带 [K₁,K₀] 相位敏感谱和 ≪ x^{1/2}(logX)²X^{−γ}——经 (4.1) 恰等于 ML‑B 带内目标，**必要且充分**；原 H^{1/2} 形为充分加强非必要）：攻下即组装 ML‑B ⟹ ML‑A（P228 恢复形）；候选真结构输入 = 两点迹恒等式的相位敏感使用 + Hecke 乘性（恰为 𝕀 所排除、伪族所缺）。工具注记（C‑9）：mpmath `hyp2f1` 在复 a + 实 c 参数下静默出错（须全参数复数化）——本项目账目全用精确 Fractions、不受影响。台账 278 → **280** 条（已证 213 → **215**；P242 已证（方法类障碍；伪≠真）、P243 已证（无条件）；**P241 保持开放——剩余恰为 ML‑B1′**）。不证明孪生。见 [`ROUND94-mlb-phase-structure.md`](docs/ROUND94-mlb-phase-structure.md) 与论文 [`docs/papers/differencing-barrier.md`](docs/papers/differencing-barrier.md) §8。
**#96 矩映射核反例（P244）+ 正则化逃逸律（P245）；headline「Problem 2.5 闭合」被否决——Problem 2.5 保持开放**：定向攻击轮（Prover + 独立 Referee 盲审 **REJECT** + Writer 按实际裁决落稿），目标是 round42-delta §2.3(b)（层级论文 Problem 2.5「超多项式衰减无穷矩级数」开放残余）。**headline 判 REJECT（轮内否决，未入任何已证记录）**：Prover 的 Theorem A（「ℓ¹ ⟹ 左半平面有界 + 零点 −2,−3,… ⟹ F≡0 ⟹ 矛盾」）死于**约定混用**——矩约束 Σa_k k^n = δ_{n,1} 落在**正**指标：F(z)=Σa_k k^z 口径下 ℓ¹ 界在 {Re z<0} 但零点在 +2,+3,…（约束对 F(−n) 什么都不说）；D(s)=Σa_k k^{−s} 口径下零点存在但 ℓ¹ 界只在 {Re s≥0}；两种口径不能同时取，证明只是符号翻转的嵌合体（Theorem A′：负矩系统无解——与本题无关）；且 1/Γ(s+2) 全整、每条竖带有界、恰满足 D(−1)=1 与 D(−n)=0 (n≥2)——所需零点模式可被整函数实现，半平面/条带有界唯一性路线对该问题永久封死。**本轮持久产出（均为已证）**：**P244（Referee 新发现的核反例）**——矩映射 T: (a_k) ↦ (Σ_k a_k k^n)_{n≥1} 在 ℓ¹（甚至快速衰减类）上**不单射**：Q(w)=exp(−(1−w)^{−1/2}) 的 Taylor 系数 q_k（k≥1）非零（q₁ = −e^{−1}/2）、快速衰减，且 Σ q_k k^n = 0 对一切 n≥1（Q 在 w=1 处平坦；解析论证 + 数值平坦性至 ~1e−38 @ r=1−10^{−4}，Writer 独立复现同值）——齐次矩系统有非平凡快速衰减核，Corollary A.3/Prop 3c.2 单射/Prop 3d.3 全部证伪；**Problem 2.5 状态不变（开放）但地形重塑**：形式特解若存在可被核元素平移，「矩系统只有零解」类论证全部失效，并新登记开放问题「核可否用于构造真解」。**P245（存活项打包）**——截断族逃逸律：V₁^{(N)}=2^N−1 与 V₂^{(N)}=N·2^{N−1} 精确、V_R=2^N(N/2)^{R−1}(1+o(1))；e^{−ck} 权逃逸率 ln(1+e^{−c})>0、e^{−c√k} 权逃逸率 ln 2、任何非零非负权都失败（Prop 2.7）；Γ-归一化平滑极限 = δ_{k,1} 的 Dirichlet 级数（违反全部所需零点）；外加 Step-1 归约（一个收敛矩 ⟹ ℓ¹）、引理 A.1（audit 两行修复后）与引理 A.2（真定理但**对 Problem 2.5 空洞**，登记为带适用边界的工具）。Carlson 注记（e^{z²}sin(πz) 证伪 literal 二分形式）核验存活；源记录更正两条作者误归（arXiv:2108.12846 = Armen Vagharshakyan 单作者，非 Mitkovski–Poltoratski；arXiv:2502.13282 = Andrew Fiori 单作者 v1–v3，非 Fiori–Gafni–Simoni；实抓 e-print 是 v3 非 v1）。全部精确恒等式 python -I/Fractions 复核（verify_round96.py 七节 PASS，Referee 复跑逐字节一致）。台账 280 → **282** 条（已证 215 → **217**）；**Problem 2.5 保持开放**，层级论文 §2 仅加日期附记、问题陈述本体未动。不证明孪生。见 [`ROUND96-moment-kernel-counterexample.md`](docs/ROUND96-moment-kernel-counterexample.md) 与论文 [`docs/papers/detector-resolution-hierarchy.md`](docs/papers/detector-resolution-hierarchy.md) §2 Postscript。
**#98 Problem 2.5 闭合 YES——P244 核的显式超多项式衰减解（P246）+ 平方自由检测器推论（P247）+ Wiener 零 jet/Abel 残余闭合（P248）+ 解集结构（P249）**：定向攻击轮 #96→#98（Prover + 独立 Referee 盲审 **ACCEPT WITH CORRECTIONS**，headline 存活；Writer 应用全部更正后落稿），接 #96 被否决的 NO-闭合，走**显式构造**路线闭合 round-96 新登记的开放问题「核可否构造真解」。**headline（已证，P246）**：取 R(w)=exp(1−(1−w)^{−1/2})=Σ_{k≥0}r_k w^k（r_k 精确有理：−1/2、−1/4、−7/48、−35/384,…），a_k=−r_k/k=−e·q_k/k∈ℚ（q_k=[w^k]exp(−(1−w)^{−1/2}) 为 **P244 核函数**系数，q₀=e^{−1}）满足 Σ_k\|a_k\|k^R<∞ ∀R≥0（limsup\|a_k\|^{1/k}=1——恰为 Prop 2.4 强制的 subexponential 下限）与 Σ_k a_k k^n=δ_{n,1}（∀n≥1，全部绝对收敛）；前值 1/2、1/8、7/144、35/1536。**机制两行**：系数除以 k 把矩序列下移一位（引理 98.1）；P244 核元素 c=(q_k)_{k≥1} 全部 n≥1 矩为零且和 =−e^{−1}≠0 ⟹ −e·c/k 即解；边界输入 Σ_{k≥0}q_k=Q(1)=0 由 **M-test 连续性路线**合法化——**无 Abel 求和、无解析延拓、无半平面唯一性**（#96 死因在本轮不存在）；#96 截断族恰为本构造的有限模型（顶矩失败正是平坦无限核移除之物），P245 原样不动。**P247（范围句强制）**：平方自由 n≥2 上 f(n)=Σ_k a_k d_k(n)=**1_{n 素数}** 精确（逐点、绝对收敛）——仅平方自由、无全整数主张、无计算性主张、无筛法内容；round-42 **Prop 2.4 原命题不动**（指数 NO、超多项式 YES）。**P248**：Q∈Wiener 代数且 w=1 处全部边界 Abel jet 为零；解的 G(w)=∫_0^w(1−R)/t 的边界 jet 恰为 λ+Log w——round-96 Abel 残余**关闭 YES**，并附勘误：其「necessarily Σ\|a_k\|=∞」句用的是**不存在的 Abel 定理之逆**且事实上为假（勘误块已入 tmp/round96/proof.md 两处）；Lead C(iii) 前提「Q ∉ Wiener」反向解决（q∈ℓ¹ 本就是 P244(ii)）。**P249**：解集 = a⁰+ker T、每个 λ∈ℚ^ℂ 可实现为 Σa_k、平移轨道 ⊂ 全核（n≥0）、强制填零双射 ker_{n≥0}≅ker_{n≥1}、连续统族 a^{(α)}（a₁=α 精确，α∈(0,1)）。Referee 三条独立验证路线（解析链复推 + exp-截断与 ODE 递推两条机器重算 + 脚本复跑逐字节 24/24 PASS，全 Fraction 零浮点）；更正 C-1..C-5 全部非承重、已应用（含 arXiv:1310.3496 引文尾部改逐字「so-called Gevrey norms」）。台账 282 → **286** 条（已证 217 → **221**）；开放残余：核 = 平移轨道的张？T 满射？r_k 渐近？λ 闭式？不证明孪生（平方自由检测器不携带任何筛法/孪生内容）。见 [`ROUND98-moment-kernel-explicit-solution.md`](docs/ROUND98-moment-kernel-explicit-solution.md) 与论文 [`docs/papers/detector-resolution-hierarchy.md`](docs/papers/detector-resolution-hierarchy.md) §2 闭合附记。

完整报告见 [`docs/REPORT.md`](docs/REPORT.md)；复现清单（环境 / 逐条命令 / 期望值来源 / 产物 SHA-256）见 [`docs/REPRODUCE.md`](docs/REPRODUCE.md)。**公开状态：已公开于 GitHub（https://github.com/MaoChen1980/twinsieve，分支 `main`，首个 commit `9f982c5`）、无 DOI、未经外部评审**。

**范围声明**：本项目覆盖孪生素数研究中的**计算 / 实验 / 筛法障碍量化**分支，**不是**解析数论全领域进展的综述；有界间隙（GPY / Maynard–Tao）、分布水平（BV / BFI / EH）、parity-breaking 与自守形式等主线未被系统覆盖。正确定位是「**孪生素数计算与筛法障碍的工程化现状**」这一分支的参考材料。

## 一、这个代码库是干什么的

**一句话**：把「孪生素数猜想」这个不可判真伪地"做完"的问题，拆成一堆**可独立判真伪的原子小命题**，逐条证明或证伪，并给出**任何人都能复跑的**代码、测试和结果文件。

**它产出什么**

1. **可计算的底座**：10¹–10¹² 的孪生对**精确计数**（分段筛 + checkpoint/resume），逐档与 OEIS A007508 逐位吻合。
2. **可执行的证伪检验**：HL 定量预言的偏差检验、孪生间隙分布检验（两样本 KS + 二阶矩 + 格点结构 + 2×2 负对照标定）。
3. **证明路径的障碍量化**：把"差多少"变成数字——筛法极限 β₂ 与证孪生所需 β = 2 的差距、奇偶屏障的可核验证书。
4. **新的第一性原理产线（E / G / H / I / J / K / M / M2 / M2b / M2c / R / S / U / V / W / X / Y）**：不沿既有路线加码，而是回到基本命题重推——构型障碍层级、筛法"看不见什么"、认证计数恒等式、可容许剩余类均匀性、奇偶屏障的形式化、函数域跨域检验台、统一筛状态元结构、阻碍裕度谱、裕度下界与极值、**可分辨性谱（元结构的第三层坐标）**、**余因子闭合（可分辨性谱的机制层）**。
5. **一份可查的台账**：§9 的 **286 条**原子命题，每条带状态、证据锚点、成立范围。

**它明确不产出什么**

- **不产出对孪生素数猜想的证明或证伪**。猜想公开未解；本项目把"卡在哪"量化，而不是假装跨过它。
- **不是解析数论全领域综述**。范围限于**计算 / 实验 / 筛法障碍量化**分支；有界间隙、分布水平、parity-breaking、自守形式等主线只做**指针式登记**（报告 §4.6 / §4.8）。
- **不主张"首次"**。所有"首次"表述一律降级为"项目内实测 / 显式化"，未经一手文献核查。

## 二、做到什么地步了

**进度快照（2026-12-24，#44c 产线 Y3b AI 反幻觉基准轮；新增 Z1–Z5 五条台账，并成稿英文论文 `docs/papers/sieve-trap-antihallucination-benchmark.md`；同批次完成 #44（异形簇极值）、#44b（跨算子簇排雷）与 #45–#49 轮报与论文的登记）**

| 项目 | 状态 |
|---|---|
| 台账命题 | **286 条**：已证 221 / 已证伪 23 / 开放 21 / 被阻塞 15 / 已复核 1（另 5 条特殊登记：P228 原证失效撤回、组 T 外部事实按已发表 / 预印本登记 4 条） |
| 产线 | **二十三条**（A 计数 / B 证伪检验 / C 障碍量化 / E 构型层 / F 内部结构 / G 筛遗留与视界 / H 认证计数 / I 可容许类均匀性 / J 奇偶屏障 / K 函数域 / M 元结构 / M2 阻碍裕度谱 / M2b 裕度下界极值 / **R 可分辨性谱** / **S 余因子闭合** / **U 稀疏尾闭式分类** / **V 次稀疏带闭式结构** / **W 第三层带半素数余因子闭合** / **X 正交算子簇（Type-II 双线性箱）** / **M2c 异形簇极值（宽度增益 / 紧素数压缩）** / **Y 三个对外接口** / **O 跨算子簇排雷（算子簇 ③ / ④ 边界测绘）** / **Y3b AI 反幻觉基准**） |
| 永久测试 | **777 项全绿**（数学测试 741【含 3 项站点守卫】 + 文档一致性测试 36） |
| 变异验证 | 关键产线的测试都做过**变异注入**：必须能被杀掉才认可是有效资产；**等价变异如实登记**，不伪装成 RED |
| 资产 | 库模块 36 / 测试 34 / CLI 31 / 结果 JSON 40，全部登记在报告 §8 与 `docs/REPRODUCE.md`（含 SHA-256） |
| 外部锚点 | OEIS A007508 / A007530 / A005597 / A008407；Franze 2010、Booker–Browning 2016、Lichtman 2025 等一手出处（报告 §4.2） |
| 公开状态 | **已公开：GitHub `https://github.com/MaoChen1980/twinsieve`（首个 commit `9f982c5`）、无 DOI、未经外部评审** |

**已经拿到的硬结果（挑代表性的）**

- 10¹² 以内孪生对 **1,870,585,220** 对，与 OEIS A007508 逐档逐位吻合。
- **认证计数恒等式**（H1）：`M11(z) = A(x) − P2(min(z, x))`，16 层 z 网格全部成立。
- **奇偶屏障盲区证书**（J1/J3）：幸存者两半的筛数据向量逐项相同 ⇒ 纯筛法原理上不可分辨；盲区边界的**正向半边已升级为定理**（模数素因子全 ≤ z ⇒ 筛数据恒为 0 ⇒ 不可分辨**任何**标签），**逆向半边已被证伪**（存在素数 p > z 仍不可辨的灰区，见产线 R）。
- **2/θ 上界**（J4）：13 条历史常数逐条满足 `C ≤ 2/θ`。
- **裕度下界与极值**（M2b）：`d_min` 与 OEIS A008407 逐档一致；「最窄 / 最贴下界 / 最密」是**三个不同**的极值问题（k=10、12 与 k=8、9 分别给出分离实例）。
- **余因子闭合**（S 线）：余因子层筛数据沿 p 方向**镜像**、flat 灰区由继承支与自由支**精确抵消**（170/170）、z 以上的可分辨性坐标由 x/p 处坐标**递降**支配；S3 给出**不需 Ω 标记**的单边盲区证书（排除 1301/2203 ≈ 59%）。
- **稀疏尾闭式分类**（U 线）：稀疏尾段里「哪些模数必然 flat、哪些必然 separating」从**逐个实测**升级为**闭式可判定**——判据（U1：`p+g` 与 `p−g` 皆 z-rough 且 `Ω(p−g)` 偶）、**mod-3 障碍**（U2：`3 ∤ g` 时尾段**无任何** flat 模数）、**剩余类密度乘积**（U3：`Π_{5≤q≤z, q∤g}(q−3)/(q−1)`；z = 30、gap = 6 实测 0.145819 vs 公式 0.145903，**渐近预测非精确计数**）、**带上界**（U4：`3 ∤ g` 时 flat 素数落在 `(z, (x+g)//(z+1)]`）、**完整四分**（U5）；同轮修复 `_base_residue` 的 mod-6 唯一剩余类缺陷（`3 | gap` 时为假）。
- **次稀疏带闭式结构**（V 线）：把 U 线的「余因子塌缩」放宽一层到**次稀疏带** `z < ⌊(x+g)/p⌋ < p₁²`，得到带内**余因子谱闭式**（V1：z-rough 余因子恰为 `{1} ∪` 带内素数，最小合数 z-rough = `p₁²`）、**闭式筛数据**（V2：`Δ_A = n_A − 2·I_A`）、**per-q XOR**（V3：`3 ∤ g` 时两支不共享余因子）、**mod-3 分情况定理**（V4）；同轮**证伪两条无条件命题**（V5a：`p = 101` 反例 `Δ_A = 5 ≠ n_A = 7`；V5b：298 个反例推翻「带内无 flat」）；**V6 覆盖率**＝带内全覆盖 + 尾段由 U2 覆盖，**稠密区仍开放**。

**还差什么（诚实清单）**

- 猜想本身（P0）仍开放——这是**领域问题**，不是本项目能单方面解决的。
- 20 条开放命题（K_n 解析式、正确的间隙分布模型、Granville 修正、q ≥ 13 层、10⁸ 级统计、灰区率渐近律、随机化模数集稳健性、稠密区闭式刻画、紧素数压缩的一般存在性等）；报告 §9.2 另给出 **65** 个下层可执行子项，可逐条推进。
- 15 条被阻塞命题（GEH-2 蕴含、parity-breaking 新方法、多维筛框架、条件链可测化、外部模型跨族盲测等）——需要本项目之外的理论输入。
- M2b 的 k > 14 枚举、直径间隙是否无界增长、k=13/14 的判据验证，都还没做。
- 资产已公开（GitHub `https://github.com/MaoChen1980/twinsieve`，分支 `main`，首个 commit `9f982c5`），但**无 DOI、无 release / tag、未经外部评审**——引用时必须注明这三条。

## 三、如何使用

### 3.1 环境

Python 3.13 + numpy + scipy + pytest，**不需要编译器**。

```bash
cd /e/claude/twinsieve
python -m pytest tests/ -q          # 先确认环境可跑（预期 777 passed）
```

### 3.2 五分钟上手

```bash

cd /e/claude/twinsieve

python -m pytest tests/ -q                 # 全部测试（当前 777 项，全绿：777 passed）
python run_sieve.py --max-n 1000000 --out results/sieve_1e6.json --block 200000
python run_sifting.py --out results/sifting.json
python run_stats.py --sieve-json results/sieve_1e6.json --collect-max 10000000 \
                    --workers 1 --out results/stats_1e6.json
python run_gapmodel.py --collect-max 10000000 --workers 1 --n-boot 2000 \
                    --n-boot-control 200 --out results/gapmodel.json
python run_lattice.py --collect-max 10000000 --workers 1 --n-boot 2000 \
                    --n-boot-control 2000 --seeds 200 --out results/lattice.json
python run_hlmodel.py --collect-max 10000000 --workers 1 --out results/hl_gapmodel.json
python run_clusters.py --out results/cluster_law.json     # 产线 E：构型层
python run_clusters.py --out results/cluster_law_v2.json  # 追加 P5 闭式判据交叉校验
python run_interior.py --collect-max 10000000 --k-max 40 --workers 1 \
                --out results/interior_model.json         # 产线 F：内部孪生结构（E18）
python run_leftover.py --x 10000000 \
                --out results/leftover_profile.json       # 产线 G：筛遗留层（单进程）
python run_horizon.py \
                --out results/leftover_horizon.json       # 产线 G2：筛视界（单进程）
python run_certcount.py --x 10000000 \
                --out results/certcount.json          # 产线 H：认证计数（单进程）
python run_uniform.py \
                --out results/uniform.json            # 产线 I：可容许剩余类均匀性（单进程）
python run_parity.py \
                --out results/parity.json              # 产线 J：奇偶屏障形式化（单进程）
python run_functionfield.py \
                --out results/functionfield.json      # 产线 K：函数域跨域检验台（单进程）
python run_sievestate.py --x 1000000 --levels 30 100 1000 \
                --out results/sievestate.json        # 产线 M0：统一筛状态七层坐标（单进程）
python run_dispersion.py --collect-max 10000000 --workers 1 --n-boot 2000 --seeds 20 \
                --out results/dispersion.json      # 产线 M1：余数普查 + 四零族 + 硬核零标定（单进程）
python run_obstruction.py \
                --out results/obstruction.json     # 产线 M2：连续阻碍强度谱（单进程）
python run_floorattain.py \
                --out results/floorattain.json    # 产线 M2b：裕度下界与贴下界簇极值（单进程）
python run_bottleneck.py \
                --out results/bottleneck.json     # 产线 M2b：最小直径与 A008407 交叉校验（单进程）
python run_resolvability.py \
                --out results/resolvability.json  # 产线 R：可分辨性谱 + 零定理 + 灰区（单进程，约 25s）
python run_cofactor.py \
                --out results/cofactor.json     # 产线 S：余因子闭合（单进程，约 5s）
python run_sparsetail.py \
                --out results/sparsetail.json   # 产线 U：稀疏尾闭式分类（单进程，约 6s）
python run_subsparse.py \
                --out results/subsparse.json   # 产线 V：次稀疏带闭式结构（单进程）
python run_thirdband.py \
                --out results/thirdband.json   # 产线 W：第三层带半素数余因子闭合（单进程）
python run_operators.py \
                --out results/operators.json   # 产线 X：正交算子簇 Type-II 双线性箱（单进程，约 4s）
python run_multibox.py \
                --out results/multibox.json    # 产线 X 多箱侧：多箱联合覆盖 + 优化器（单进程）
python run_leverage.py \
                --out results/leverage.json   # 产线 X 装置侧：可达域 / 盲区 / 代价（单进程）
python run_interfaces.py \
                --out results/interfaces.json  # 产线 Y：三个对外接口（单进程，约 165s）
```

跑完任何一条命令，`results/` 下会多出一个 JSON；`docs/REPRODUCE.md` 给出**每条命令的期望值来源**和**产物的 SHA-256**，可以逐条对照。

### 3.3 三种典型用法

| 你想做的事 | 怎么做 | 看哪里 |
|---|---|---|
| **读结论** | 先读 `docs/REPORT.md` 的 §0（结论）、§4（外部研究现状与归属）、§9（台账） | §0 结论表、§4.2 文献表、§9.1 台账 |
| **复跑验证** | 按 `docs/REPRODUCE.md` 逐条执行，比对 JSON 的 SHA-256 | REPRODUCE.md 的命令表 + 指纹表 |
| **加一条新命题** | ① 在 `twinsieve/` 写实现 → ② 在 `run_*.py` 出 JSON → ③ 在 `tests/test_*.py` 写测试（**期望值必须来自独立来源**：OEIS / 论文一手值 / 手工独立计算，**不能**取自本项目自己的输出）→ ④ 做**变异注入**，确认测试真能杀掉错误实现 → ⑤ 在 `docs/REPORT.md` §2 写推导、§9.1 加台账行（状态四选一：已证 / 已证伪 / 开放 / 被阻塞，必须带证据锚点与成立范围）→ ⑥ 跑 `tests/test_report_consistency.py` 确认文档与磁盘一致 | REPORT §2 / §9.1 + `tests/test_report_consistency.py` |

### 3.4 资源纪律（当前硬约束）

- 本项目一律 **单进程前台**（`--workers 1`），**不在后台同时跑多个计算进程**；长跑批用 `--resume` 接着 checkpoint 跑，不要新开进程。机器是共享的。
- 10⁸ 级统计**不启动**，需要显式放行。

## 四、二十三条产线一览

| 产线 | 做什么 | 状态 |
|---|---|---|
| **A 精确计数底座** | numpy 向量化分段筛，精确数出 x 以内的孪生对；与 OEIS A007508 逐档交叉校验 | **10¹–10¹² 共 12 档全部逐位吻合**（10¹² 以内 1,870,585,220 对）；另有 OEIS A036061、PrimePages 间隙表两个外部交叉校验点 |
| **B 证伪路径检验** | HL 定量预言偏差检验、孪生间隙分布检验（两样本 KS + 二阶矩 + 格点结构，含 2×2 负对照标定）、Brun 和收敛与尾部估计 | 已实跑，结论在报告 §2；HL 偏差比值在 10¹² 收敛到 **1.0000136** |
| **C 证明路径障碍量化** | 独立复算筛法极限 β₂，把"差多少"变成数字 | β₂ = 4.51605（复现 Franze 2010 的 4.516）；DHR 筛 β₂ = 4.26645028414864191641（一手值，Booker–Browning 2016 附属文件）；证孪生需 β = 2 |
| **E 构型层（第一性原理重推）** | 从"偏移集合被素数 q 完全覆盖 ⇒ 该形状绝迹"这一基本命题出发，推出障碍层级判据、密度分解律、构型计数律与闭式判据 | ✅ x ≤ 10⁷、k_max = 12 全枚举；**障碍层级判据**（5 ≤ q ≤ N，q=2,3 永不阻碍；标准可容许性判据的显式展开，**非新定理**）、**mod 7 层**（8 成员簇才具备资格）、**密度分解律** `li_n = li_n_asympt + K_n`、**构型计数律**（x₀ ≳ 10⁵ 时误差 < 2%）、**闭式判据 (*)**（受阻 ⟺ 块残差数 + 段数 = q，与枚举在 8,651 形状上 0 mismatch；q = 11 层最早出现在 N = 12） |
| **G 筛遗留层与筛视界（第一性原理重推）** | 回到筛法本身问「它看不见什么」：把幸存集按 Ω 分类，量化筛法**无法认证**为素数对的比例；再追问盲区何时消失，得到朴素视界 `L(x)`、真实视界 `z0(x)` 与最后一层例外结构 | ✅ **遗留比 leak**（x = 10⁷ 时 θ=0.2 → 0.834543，θ=0.5 → 0.000000）、**筛查律**（`excess = P11 − P1²` 的 \|值\| ≤ 0.0054，gap = 4 负对照同结论）、**Brun 筛积律**（θ ≤ 1/3 时比值 ∈ [0.9999, 1.0116]）、**视界律**（`leak(L(x)) ≡ 0`，`z0(x)` 比 `L(x)` 低 1–7）、**配对例外律**（最后一层例外必为「半素数 + 素数伙伴」，例外数 1–3）；`twinsieve/leftover.py` + `run_horizon.py` + `tests/test_leftover.py`（27 项）+ `tests/test_horizon.py`（19 项）。**定位**：标准筛法事实的精确量化 + 新测量，**不是新定理** |
| **F 内部孪生结构与密度口径** | 从 `li_n` 渐近展开重新求导，推出**密度抵消律**（K_n 只污染计数层、不进密度权重），并首次实测检验 HL 条件空隙因子模型 | ✅ **密度抵消律**（E17，推翻 E11 旧前提）、**内部结构实测**（E18：算术依赖可检出，arith max\|z\| = 2.74 vs const max\|z\| = 10.82；mod 5 受阻位置 0 未解释违例）；`run_interior.py` + `tests/test_interior.py` |
| **H 认证计数（第一性原理重推）** | 从「筛法看不见什么」重推到「筛法能不能计数」：把幸存集里**被认证为素数对**的个数与真值之间的关系写成恒等式，并量化精度与成本的取舍 | ✅ **认证计数恒等式（H1）**：`M11(z) = A(x) − P2(min(z, x))`——认证计数恰为「起点 > z 的孪生对数」，16 层 z 网格全部成立（x = 10⁷：A = 58,980 = OEIS A007508）、**浅筛优势律（H2）**：z = 5 即认证 58,978 / 58,980（相对误差 3.39×10⁻⁵），而该层筛法自己只认出 5.9% 的幸存者是素数对、**幸存者成本律（H3）**：\|S\| ≈ c·x/log²z，z ≥ 25 时 c_eff ∈ [0.365, 0.407]、**精度-成本非对称律（H4）**：误差/成本 ≈ z/x、**小端密度偏高律（H7）**：P2(z) 高于 HL 局部主项 2C₂z/log²z 约 28.50%（z=100）→ 16.05%（z=10⁷）、**交叉验证（H8）**：z = 3162 时认证比例 1.00000 ↔ G 线 leak@θ=0.5 = 0.000000；`twinsieve/certcount.py` + `run_certcount.py` + `tests/test_certcount.py`（27 项，5 变异全 RED）。**定位**：新工具 + 新测量，**不构成孪生素数猜想的证明或证伪**（H5） |
| **J 奇偶屏障的形式化、量化与边界（第一性原理重推）** | 把「纯筛法原理上永远看不见什么」变成**可核验证书**：幸存者按 Ω 奇偶切两半，筛数据向量逐项相同 ⇒ 不可分辨；量化奇偶泄漏；测出盲区边界**恰在 z**；用 2/θ 律交叉验证历史常数 | ✅ **盲区形式化（J1）**（两半筛数据向量逐项相同，witness 可核验）、**奇偶泄漏律（J2）**（z=100 时 0.4348，z=3162 时 0.0000）、**盲区边界的正向半边（J3，#34 已升级为定理）**（模数素因子全 ≤ z ⇒ 筛数据恒为 0 ⇒ 不可分辨任何标签；**逆向半边已被 J3.1 证伪**——存在 p > z 仍不可辨的灰区，见产线 R）、**2/θ 上界（J4）**（**已知线性筛关系 + 本项目历史常数核对，非本项目新规律**；BD 4.0 / BFI 3.5 / Lichtman 3.29956 逐条满足「常数 ≤ 2/θ 上界」）、**Poisson 参考失真（J5）**（负结果）；`twinsieve/parity.py` + `run_parity.py` + `tests/test_parity.py`（25 项，7 变异全 RED + 1 等价变异登记）。**定位**：奇偶屏障的**可执行化与边界测量**，**不是新的筛法原理**，**不构成**孪生素数猜想的证明或证伪（J7） |
| **K 函数域跨域检验台（第一性原理重推）** | 换一块数学土壤问同一个问题：在 `F_q[T]`（有限域多项式环）上，可容许性判据、局部因子、Euler 常数、孪生计数、Ω 奇偶泄漏是什么形状？函数域的孪生猜想**已被证明**，那里能给出确切答案，再搬回 ℤ 侧作**可检验的预言** | ✅ **跨域可容许性对应（K1）**（整数侧 p ≤ k 与函数域侧 `q^{deg π} ≤ k` 是同一形式判据，132 例对拍 0 mismatch；**标准判据的同构实例化，不是新定理**）、**局部因子跨域同构（K2）**（`2C₂ = 1.320323631693739` 在函数域复现）、**尾部外推律（K3）**（`V(X) − 2C₂ ≈ 1/(X log X)`，比值 1.194→1.220→1.236）、**因子集合依赖律（K4）**、**Ω 奇偶泄漏趋近 1/2（K5）**（0 → 0.4444，4–5 个观测点，**趋势非定理**）、**孪生计数精确枚举（K6）**；`twinsieve/functionfield.py` + `run_functionfield.py` + `tests/test_functionfield.py`（20 项）。**定位**：**跨域借力的检验台**，**不构成** ℤ 上孪生素数猜想的证明或证伪（K8） |
| **M 元结构层：统一筛状态 + 硬核零标定（第一性原理重推）** | 先找一个足够丰富的「元结构」，让原本孤立的逻辑命题在同一个对象上发生关联：把 E / I / G / H / J / G2 各线的量放进**统一筛状态七层坐标**（L1 阻碍 / L2 密度 / L3 类结构 / L4 幸存-leak / L5 认证 / L6 奇偶盲区 / L7 视界），7 个图案族共用一个对象；再把「零分布参照系」做对——硬核零必须**均值标定**才能当方差尺子 | ✅ **统一筛状态七层坐标（M0）**（同 ν 剖面 ⇒ 同 δ_Q；截断奇异级数尾项结构收敛；认证 residual ≡ 0 且边界项 z = 3/5/7/30 → 1/2/2/5 **不得丢弃**）、**硬核零均值标定（M1，old→new）**（标定后 `null_pooled_std_z = 0.94873 < 0.95` ⇒ **推翻**旧结论「剩余亏损不能由硬核 / 四元组奇异级数解释」，改写为「硬核零解释了约一半，残余 ≈ 8.3% 方差（≈ 4.2% 标准差）仍未解释」）、**gap = 6 率三族对照**（真实 1.5243% / 硬核零 1.60% / 几何 renewal 3.72%）、**离散零族负控误拒率 1.00**（零族自身欠离散，非数据性质）；`twinsieve/sievestate.py` + `twinsieve/dispersion.py` + `run_sievestate.py` + `run_dispersion.py` + `tests/test_sievestate.py`（24 项，5 变异全 RED）+ `tests/test_dispersion.py`（13 项，4 变异全 RED）。**定位**：元结构的可执行化 + **一条被推翻的旧结论**；**不是新的筛法原理**，**不构成**孪生素数猜想的证明或证伪（M1.8） |
| **M2 连续阻碍强度谱（第一性原理重推）** | 把二元可容许性判定**分级化**：引入阻碍裕度 `m_q = q − ν_q`（奇素数）与**紧度**，推出奇异级数 = 裕度之积 `δ_Q = ∏_q (m_q/q)(1−1/q)^{−k}`，把「被 q 阻碍」与「近阻碍（差一类）」放进同一坐标 | ✅ **阻碍裕度与二元判定等价**（m_q = 0 ⟺ 被 q 阻碍）、**奇异级数 = 裕度之积**（1,460 形状双实现最大相对偏差 9.26e-16）、**q = 2 退化坐标**（偶偏移恒 m_2 = 1，故最小裕度只在奇素数上取）、**7 图案锚点**（twin / gap4 / gap8 最小裕度 = 1；**gap6 = 2**，与 twin 的 δ_Q 之比**恰为 2**）、**固定跨度 24 下可容许比例随 k 单调下降**（1.0000 → 0.0909）；`twinsieve/margin.py` + `run_obstruction.py` + `tests/test_obstruction.py`（25 项，5 变异全 RED）。**定位**：标准可容许性判据的**分级化显式展开**，**不是新定理**；δ_Q 是 **q_limit = 1000 的项目截断标度**，**不是**教科书 C_k；读数是**有限范围枚举**，**是观测不是定理**；M2 **不构成**孪生素数猜想的证明或证伪（M2.8） |
| **M2b 裕度下界与贴下界簇极值（第一性原理重推）** | 把「最窄可容许簇」「最贴裕度下界的簇」「同直径内奇异级数最大的簇」**分成三个不同的极值问题**：引入裕度坐标 `ρ_q = (q − ν_q)/q` 与下界 `B(k) = min(1/P(k), 1 − k/P+(k))`，求每个 k 的**最小直径** `d_min`（与 OEIS A008407 逐档一致） | ✅ **最小直径 `d_min`**（k = 2..12 = 2/6/8/12/16/20/26/30/32/36/42，与 **OEIS A008407** 逐档一致；k = 13、14 由第二套实现对照亦 MATCH）、**直径间隙律** `d_floor ≥ d_min`（k = 10 时 +4、k = 12 时 +6 ⇒ **最窄簇不必贴下界**）、**最窄簇 ≠ 最密簇**（k = 8 比 8/3、k = 9 比 2）、**复合判据** `ρ_min = B(k)` ⟺ 可容许 且 分支条件（22 行 0 分歧）；`twinsieve/floorattain.py` + `run_floorattain.py` + `twinsieve/bottleneck.py` + `run_bottleneck.py` + `tests/test_floorattain.py`（16 项，7 变异全 RED + 1 等价变异登记）。**定位**：可容许性判据的**下界化与极值化**，**不是新筛法原理**，**不构成**孪生素数猜想的证明或证伪 |
| **I 可容许剩余类均匀性（第一性原理重推）** | 换一个基点：不用筛法，问**可容许剩余类**——孪生对在模 q 的可容许类之间是否均匀。可容许类枚举与闭式、非可容许孪生对集合、χ² 离散度与 Poisson 标尺（附**素数对照**）、对合轨道与自伴类、轨道不对称 z 分数 | ✅ **局部因子相等性（I1）**：HL 的局部因子在可容许类之间相等 ⇒ 应均匀（**标准论证的显式化，不是新定理**）、**可容许类数闭式（I2）**：`2^(a−1)·∏ p^(a−1)(p−2)`，与 gcd 暴力枚举在 q = 1..200 上 0 mismatch（q = 30/210/2310 → 3/15/135 类）、**非可容许对律（I3）**（q = 2310 → (3,5) 与 (11,13)）、**均匀性律（I4）**（x = 10⁷ 三模数 χ²/df 全在 Poisson 带内；x = 10⁶、q = 2310 亚 Poisson）、**离散度上升律（I6）**（0.177→1.078 等，仅 2 个 x 点，证据弱）、**孪生 vs 素数对照律（I7）**（孪生 χ²/df 恒大于素数对照）、**轨道无偏好（I8）**（\|z_sum\| ≤ 13.49 < 3√67 ≈ 24.6）；`twinsieve/uniform.py` + `run_uniform.py` + `tests/test_uniform.py`（30 项，7 变异全 RED）。**定位**：新工具 + 新测量 + 可证闭式，**不构成孪生素数猜想的证明或证伪**；Poisson 只是标尺，不是二者的真零假设 |
| **S 余因子闭合（可分辨性谱的机制层，第一性原理重推）** | 把 R 线的「可分辨性坐标」下沉到**余因子层**：模数 d 的筛数据 A_d 如何按 x/p 处的坐标**递降**；以及「flat 灰区」为什么会出现——继承支与自由支**精确抵消** | ✅ **镜像恒等式（S1）**（A_d 沿 p 方向镜像，仅在 `label="omega"` 下断言；`label="pair"` 显式 `identity_S1_holds=None`）、**乘法性**、**递降律（S4）**（z 以上的可分辨性坐标由 x/p 处坐标递降支配）、**flat 精确抵消（S2，条件 p ∤ gap）**（170/170）、**单边盲区证书（S3）**（C1 幅值 + C2 计数奇偶，**不需 Ω 标记**，排除 1301/2203 ≈ 59%）；`twinsieve/cofactor.py` + `run_cofactor.py` + `tests/test_cofactor.py`（21 项，9 变异：8 RED + 1 等价变异如实登记）。**定位**：R 线的机制升级，**不是新的筛法原理**；S3 是**单边证书、不是完备判据**；S4 只在一组网格实测成立，**不是普适定理**；S 线**不构成**孪生素数猜想的证明或证伪 |
| **U 稀疏尾闭式分类（可分辨性的闭式判据，第一性原理重推）** | 把「哪些模数必然 flat、哪些必然 separating」从**逐个模数实测**推进到**闭式可判定**：在稀疏尾段（`⌊(x+g)/p⌋ ≤ z`）内余因子塌成 `a = 1`，于是 flat 的充要条件写成一条初等判据；顺带给出 mod-3 障碍与剩余类密度乘积 | ✅ **闭式 flat 判据（U1）**（`p+g` 与 `p−g` 皆 z-rough 且 `Ω(p−g)` 偶，**不需全局 Ω 标记**）、**mod-3 障碍（U2）**（`3 ∤ g` 时尾段**没有任何** flat 模数）、**剩余类密度乘积（U3）**（`Π_{5≤q≤z, q∤g}(q−3)/(q−1)`；z = 30、gap = 6 实测 0.145819 vs 公式 0.145903，**渐近预测、非精确有限计数**）、**带上界（U4）**（`3 ∤ g` 时 flat 素数落在 `(z, (x+g)//(z+1)]`）、**完整四分（U5）**（inactive / trivial / flat / separating）；`twinsieve/sparsetail.py` + `run_sparsetail.py` + `tests/test_sparsetail.py`（16 项，7 变异：5 RED + 2 等价变异如实登记）+ `tests/test_residue_fix.py`（8 项）。**定位**：S 线坐标在尾段的闭式化，**不是新的筛法原理**，**不构成**孪生素数猜想的证明或证伪 |
| **R 可分辨性谱（元结构的第三层坐标，第一性原理重推）** | 把「纯筛法看不见什么」从**单个标签**推广到**整个坐标**：观测族 F、标签划分 λ → 可分辨性 R(F, λ)；J 线（F = A_d，λ = Ω 奇偶）、C 线（F = 筛函数，λ = parity-like 权重）、E/M2 线（F = ν_q，λ = 可容许性）因此落在**同一张表**上 | ✅ **零定理（R1）**：模数的素因子全 ≤ z ⇒ 幸存者上 `A_d ≡ 0` ⇒ 不可分辨**任何**标签（证明只需 gcd 论证，**对任意标签划分成立**）；**灰区三分类（R2）**：trivial（n = 1）/ separating（n ≥ 2 且 even ≠ odd）/ **flat 灰区**（n ≥ 2 且 even = odd）；**J3 逆向半边被证伪（R3）**——见证 p = 8219（x = 10⁶、z = 30、gap = 2）命中 6 个幸存者、even = odd = 3；灰区率与**随机奇偶零模型**（精确组合量 `C(n, ⌊n/2⌋)/2ⁿ`）同阶（六点网格 flat 409/419/125/45/3312/856 vs 零模型 499.2/480.2/155.2/45.4/4005.8/1248.9）⇒ 灰区是**偶然重合**、不是结构效应；**退化律（R4）**：92.1%–98.2% 的活动模数只命中 1 个幸存者（平凡可辨）；`twinsieve/resolvability.py` + `run_resolvability.py` + `tests/test_resolvability.py`（18 项，4 变异 RED + 1 等价变异 + 1 存活变异如实登记）。**定位**：坐标化 + **一次自我证伪**，**不是新的筛法原理**，**不构成**孪生素数猜想的证明或证伪 |
| **V 次稀疏带闭式结构（可分辨性的下一层，第一性原理重推）** | 把 U 线的「余因子塌缩」放宽一层到**次稀疏带** `z < ⌊(x+g)/p⌋ < p₁²`：区间内没有合数 z-rough 数，于是余因子谱精确塌成 `{1} ∪` 带内素数，带内筛数据因此可以闭式写出 | ✅ **余因子谱闭式（V1）**（最小合数 z-rough = `p₁²`）、**闭式筛数据（V2）**（`Δ_A = n_A − 2·I_A`）、**per-q XOR（V3）**（`3 ∤ g` 时两支不共享余因子）、**mod-3 分情况（V4）**、**两条已证伪（V5a / V5b）**（`p = 101` 推翻无条件版 `Δ_A = n_A`；298 个反例推翻「带内无 flat」）、**覆盖率（V6）**（带内全覆盖，稠密区**开放**）；`twinsieve/subsparse.py` + `run_subsparse.py` + `tests/test_subsparse.py`（21 项，7 变异：6 RED + 1 等价变异如实登记）。**定位**：U 线坐标在次稀疏带的闭式化，**不是新的筛法原理**，**不构成**孪生素数猜想的证明或证伪 |
| **W 第三层带半素数余因子闭合（可分辨性的再下一层，第一性原理重推）** | 把 V 线的「余因子塌缩」再放宽一层到**第三层带** `p₁² ≤ ⌊(x+g)/p⌋ < p₁³`：区间内开始出现半素数余因子，于是余因子谱精确塌成 `{1} ∪ 带内素数 ∪ 带内半素数`，A 支的筛数据因此仍可闭式写出 | ✅ **余因子谱闭式（W1）**（`Ω(a) ∈ {0,1,2}`）、**闭式筛数据（W2 / W3）**（`Δ_A = n_A − 2(I_A + n_semi)`）、**`Δ_B` 无层闭式（W4，结构性负面结论）**、**共享余因子二择一（W5）**、**跨带统一性（W6）**、**锁死存活条件（W8）**、**加性镜像不可能命题（W10）**；**两条已证伪**：W7 / W9 |
| **X 正交算子簇（Type-II 双线性箱，第一性原理重推）** | 把「纯筛法看不见什么」推进到「换一个算子能不能看见」：先对加性相位 / 模残差做正交性排雷，再造出第一个跳出乘性闭包的观测（Type-II 表示重数），并给出不相交双线性箱的闭式锁 | ✅ **排雷（X1–X3 与 X5）**：Kloosterman 相位差只是 `u(u+g)` 的函数 ⇒ 仍在乘性闭包内；固定模数不能决定 `Ω mod 2`；模残差剔除 0 类后退化为噪声；「加性相位破壁」已被证伪；**新算子（X4–X9）**：表示重数 `ν_B(u)` 跳出乘性闭包，一般不相交双线性箱定理 `ν_B ≥ 2 ⇒ 3 ≤ Ω(u) ≤ t+1`（t = 2 时恰为 `Ω = 3`），三条非定义式条件 `C1`/`C2`/`C3` 缺一不可（各一条最小反例见证），`C4` 在「`t` 取最小者」读法下由定义蕴含（不可违反）、其必要性以固定-`t` 见证 `W_d` 给出；**观测级（X10 / X11，开放）**：`u` 与 `u+g` 联合观测无系统偏斜、Box Packing 覆盖率扫描；`twinsieve/operators.py` + `run_operators.py` + `tests/test_operators.py`（79 项，12 变异全 RED）；**#42 轮多箱侧（X12 / X12.0 / X12.1 / X12.2 / X13）**：空真性界 `u ∈ L3 ⇒ u ≥ p₁(z)³`（`z = 50` 覆盖 0.0 由此改读为**层为空**、不是算法失效）、双覆盖算术限制、三阶容斥恒等式 `|∪Sᵢ| = Σc − Σd + Σt`（**无 ≥ 4 阶项**）、确定性贪心 + 受限池穷举优化器（5/5 网格点 = **受限池最优**，**全池最优未算**）；`twinsieve/multibox.py` + `run_multibox.py` + `tests/test_multibox.py`（14 项）；**#43 轮装置侧（X14 / X14.1–X14.6）**：**认证语义（X14.1）**——可容许箱覆盖 `u` ⇒ `u` 合数 + 显式素因子 `m` + `Ω(u) ≤ t+1` + 可达界 `u < p₁^(t+3)`（层记号 `p₁^(a+2)`），**证书单边**（只证合数，**永不证素性**）；**精确刻画（X14.2）**——被 **tier 恰为 `a−1`** 的箱覆盖 ⟺ ∃素因子 `m` 满足 `u/p₁^a < m < p₁²` 且 `m < √u`；**保证区 / 可达界（X14.3）**——`u < p₁^(a+1)` 必有证书（唯一例外：`a = 2` 的素数平方），`u ≥ p₁^(a+2)` 则无；**盲区刻画（X14.4）**——undecided ⟺ 素数 / 素数平方 / 每个素因子 `≥ p₁²` 的复合数；**代价（X14.5）**——算量估算 `幸存者数 × π(p₁²−1)` 对比 `x·log log x`：小 `z` 更便宜、经典区更贵；**成本趋势（X14.6，观测级）**——固定 `z` 递减、对角线 `z ≈ x^(1/4)` 递增（渐近形式**仅推导、未数值验证**）；**限制性结论**——认证值与真孪生对在两坐标上都 `z`-rough ⇒ 仅依赖残差类信息的 Brun / Selberg 型权重给同一权重 ⇒ **装置不能在筛法内部把二者分开**；`twinsieve/leverage.py` + `run_leverage.py` + `tests/test_leverage.py`（19 项）+ `results/leverage.json` + `docs/papers/parity-device-reach-and-blind-spot.md`。**定位**：只新增一个乘性闭包之外的观测并给出其**单向**闭式锁，**不是新筛法原理**，**不构成**孪生素数猜想的证明或证伪 |
| **Y 三个对外接口（第一性原理重推）** | 把 R–S–U–V–X 的内部成果翻译成三个领域外可直接使用的交付件：解析筛法接口 / 多维筛形状生成器 / AI 数学推理评测集 | ✅ **Y1**：不相交双线性箱族对 `Ω = 3` 三素数之积的显式积分上界公式 + 7 网格覆盖率记账（`α` 从 0.0333 到 1.0000）与**条件式**影响因子 `1 − α`（**未压低任何经典上界常数**）；**Y2**：Maynard–Tao 多维筛形状生成器（E16 闭式判据，`k = 50..200`），跨度匹配对照比恒为 1.0；**Y3**：Sieve-Trap Benchmark 50 题双盲（真 25 / 假 25、14 family、每题带可重算 checker，自检 50 / 50）；`twinsieve/sieve_interface.py` + `twinsieve/tuplegen.py` + `twinsieve/trapbench.py` + `run_interfaces.py` + `tests/test_interfaces.py`（18 项）；**Y1 已由 X12 升级为精确并集覆盖 + 精确重叠修正**（原 pair count 记账过计数 17.4% / 35.6% / 43.8%），但 `1 − α` **仍为条件式**，**未压低任何经典上界常数**（含 Lichtman 3.29956）。**定位**：对外可交付接口，**都不构成**孪生素数猜想的证明或证伪 |
| **M2c 异形簇极值（宽度增益 / 紧素数压缩）** | 把 Y2 的「放宽跨度 ⇒ 密度暴增」从观测推进成可判真伪的组合命题：宽度增益的**精确分解**（core / tail，**尾部永不亏损**）/ **一例外**剩余类判定式 / **碰撞素数集合**的三条界 / **紧素数压缩** / **CRT 扩张密度定理** | ✅ **M2c.1**–**M2c.7**（M2c.4 开放，其余已证；22 项永久测试；英文论文 `docs/papers/width-gain-tight-prime-compression.md`）；**定位**：纯组合极值 + 有限扫描，**不构成**孪生素数猜想的证明或证伪 |
| **O 跨算子簇排雷（算子簇 ③ / ④ 边界测绘，并行 #45 轮）** | 把 §12.1.2 剩余两个候选算子做「排雷」：整数算术导数 D（D(p)=1, D(ab)=aD(b)+bD(a)）与 Hasse–Schmidt 微分各能承载多少信息；残余弥散亏损归属哪一层 | ✅ **负结果定界（O1–O8 全已证）**：两算子都不带增量信息；残余弥散亏损归属 higher_order_effect（M = 210 下 97.4% 存活）⇒ 非低阶格点效应（Maier 型机制 / 更高阶相关 / 局部均值误差三者未区分）；`twinsieve/arithderivative.py` + `twinsieve/transfer.py` + `run_operaudit.py` + `tests/test_operaudit.py`（64 项）+ `results/operaudit.json` + 论文 `docs/papers/operator-cluster-boundary-audit.md` |
| **Y3b | AI 反幻觉基准（Y3 Sieve-Trap 打包 + 外部盲测 + 论文）** | 把 Y3 从「自检题库」升级成**可复现的盲测基准**：盲导出（题面与真值分离）、见证门控、截断感知两阶段协议、单模型盲测 | ✅ **已做单模型盲测**（§2.26）：accuracy **0.78**、陷阱检出 **0.84**、误报 **0.28**、弃答 **0.06**；**测量卫生结论**：naive 管线的 19 个「弃答」中 **16 个（84%）** 是管线产物（7 次 JSON 抽取失败 + 9 次 token 截断）；英文论文 `docs/papers/sieve-trap-antihallucination-benchmark.md`；**局限**：单模型、单次、temperature 0、与基准作者同族（自指性） |

> 报告 §2.6 记录产线 E/F 的完整推导与数据，§2.7 记录产线 G，§2.8 记录产线 H，§2.9 记录产线 I，§2.10 记录产线 J，§2.11 记录产线 K，§2.12 记录产线 M，§2.13 记录产线 M2（连续阻碍强度谱），§2.14 记录产线 M2b（裕度下界与贴下界簇极值），**§2.15 记录产线 R（可分辨性谱）**、**§2.16 记录产线 S（余因子闭合）**、**§2.17 记录产线 U（稀疏尾闭式分类）**、**§2.18 记录产线 V（次稀疏带闭式结构）**、**§2.19 记录产线 W（第三层带半素数余因子闭合）**、**§2.20 记录产线 X（正交算子簇：Type-II 双线性箱）**、**§2.21 记录产线 Y（三个对外接口）**、**§2.22 记录产线 X 多箱侧（多箱联合覆盖 X12 / X13）**、**§2.23 记录产线 X 装置侧（可达域 / 盲区 / 代价：X14 / X14.1–X14.6）**；**§2.24 记录产线 M2c（异形簇极值：宽度增益与紧素数压缩）**；台账组 E（E1–E18）、组 G（G1–G7）、组 H（H1–H8）、组 I（I1–I9）、组 J（J1–J7）、组 K（K1–K8）、组 M（M1.1–M1.8）、组 M2（M2.1–M2.8）、组 M2b（M2.9–M2.16）、**组 R（R1–R6，可分辨性谱）**、**组 S（S1–S4，余因子闭合）**、**组 U（稀疏尾闭式分类，U1–U5）**、**组 V（次稀疏带闭式结构，V1–V6，含 V5a / V5b 两条已证伪）**、**组 W（第三层带半素数余因子闭合，W1–W10，含 W7 / W9 两条已证伪）**、**组 X（正交算子簇，X1–X14.6，含 X5 已证伪、X10 / X11 / X14.6 开放；X12–X13 为 #42 轮新增的多箱侧，X14–X14.6 为 #43 轮新增的装置侧）**、**组 Y（三个对外接口，Y1–Y3）**、**组 M2c（异形簇极值，M2c.1–M2c.7）**、**组 T（T1–T6，2026 领域动态；外部事实登记，不属本项目贡献）**与组 N（N1–N8，全领域命题导航）是它们的命题级拆分。mod 5 可容许性规则、6 元组（sextuplet）奇异级数与异常实例枚举**不单列产线**：其内容归入产线 E（构型层：奇偏移 / mod 5 可容许性规则）与产线 M（统一筛状态下的 7 个图案裕度锚点、截断奇异级数尾项律），实现见 `twinsieve/sextuplet.py`（14 项测试）。 报告 §4.6 给出**全领域交叉地图**（八条主线 × 当前卡点 × 本项目可借力接口）。
>
> 报告 **§0.2 推进循环总览**给出「规律 ↔ 工具 ↔ 命题 ↔ 产物」的对应表：本工程**不是一条只加计数的单线**——每一轮先得到新规律或新工具 → 生成新小命题 → 产出新代码 / 测试 / 结果 JSON → 产物又暴露下一轮的规律。台账（§9）是命题集合，§8 是产物清单。

## 五、命题台账（工程化的主体）

猜想本身不可判真伪地"完成"，但可以拆成一批**可判真伪的原子小命题**。报告 **§9** 把整个工程拆成 **286 条**原子命题（组 0 / A / B / C / D / E / G / H / I / J / K / M / M2 / M2b / **M2c** / **R** / **S** / **U** / **V** / **W** / **X** / **Y** / **T** / N / **P** / **Z**），每条给：

- **陈述**：可独立判真伪的一句话；
- **状态**：已证 / 已证伪 / 开放 / 被阻塞（固定四词）；
- **证据锚点**：可复跑的测试名、结果 JSON 字段路径、外部一手文件位置；
- **范围**：命题成立的区间与口径。

**状态分布（286 条）**：**已证 221 条 / 已证伪 23 条 / 开放 21 条 / 被阻塞 15 条 / 已复核 1 条**（合计 281；另 5 条为特殊登记——P228 原证失效撤回、组 T 外部事实按已发表 / 预印本登记 4 条）。其中被明确**证伪**的 17 条是：B5（一阶指数 Poisson 间隙模型——口径已修正为格点零分布，两样本 KS 真实 vs 格点 D = 0.03554，同尺度对照 0.00571，6.2 倍）、B10（卡方律可作为指数样本方差零分布——实测 Var(S²) 比卡方预测大 4.2 倍）、B11.5（连续 Exp(1) 零假设可用于真实格点间隙的显著性检验）、C5（"只要把等分布水平提到完美就能证孪生猜想"——D = x 时线性筛只到 x^0.2344，仍不够 x^0.5）、E9、E11、H5（「认证计数构成猜想的证明或证伪」——认证需要素性判定，纯筛法禁止）、**J3.1（J3 旧表述的逆向半边——「含 > z 素因子后奇偶立刻可辨」——为假；见证 p = 8219）**、J7、K8、M1.8、M2.8（各产线**均不构成**猜想的进展）、**V5a（无条件版「`3 ∤ g` ⇒ `Δ_A = n_A`」，见证 `p = 101`：`Δ_A = 5 ≠ n_A = 7`）**、**V5b（「`3 ∤ g` ⇒ 次稀疏带内无 flat」，298 个反例）**、**W7（「`3 ∤ g` ⇒ 第三层带内 `Δ_A < n_A` 普遍成立」，反例 `x = 600, z = 3, gap = 2, p = 19`）**、**W9（「`3 ∣ g` ⇒ 共享余因子比例趋近 1」，共享密度实测 = U3 常数而非 1）**、**X5（「加性相位能打破奇偶屏障」——相位差只是 `u(u+g)` 的函数，仍在乘性闭包内）**。**注意：P0（孪生素数猜想本身）仍是「开放」，不是「已证」**。§9.2 给出每条开放命题的下一层可执行拆分。

**想了解「一路怎么走过来的、结论改过几次、我的思路与推导工具、下一步做什么、引用了谁」**：见 `docs/REPORT.md` 的 **§10 推进历程**（里程碑分期 + 推导节点链表 + 结论变更史 old→new）、**§11 思路与推导工具**（元结构范式实例化 + 可复用推导动作 10 步 + 每条产线的入口表 + 纪律清单 + 自创数学工具清单）、**§12 未来方向与接手指南**（开放命题三批优先级 + 接手步骤）、**§13 引用索引与引用守则**。

**组 E（构型层，E1–E18）** 是从基本命题重推出来的，示范了"不沿既有路线、靠新规律发现推进"的做法：**E1**（障碍层级判据：阻碍素数 5 ≤ q ≤ N，q = 2, 3 永不阻碍）、**E2**（8 成员簇首次具备 mod 7 障碍资格）、**E3–E8**（密度分解律 `li_n = li_n_asympt + K_n` 与构型计数律）、**E10**（mod 7 障碍闭式规则）、**E16**（闭式判据 (*) 与其推论）、**E17**（密度抵消律：K_n 只污染计数层，**推翻 E11 旧前提**）、**E18**（间距 6k 孪生对的内部结构：**算术依赖可被数据检出**）为已证；**E11** 重写为「旧前提已证伪 + 模型已由 E18 实测检验」；仍开放的是 **E13**（K_n 解析式）、**E14**（r ≥ 3 层的**实测**计数；枚举面已闭合）、**E15**（`li_n_asympt` 有效下界）。

**组 G（筛遗留层与筛视界，G1–G7）** 是另一条第一性原理产线：**G1**（F1 阈值律：`z ≥ isqrt(x+2)` ⇒ leak ≡ 0）、**G2**（F2 的 Ω 上界）、**G3**（遗留律 + 恒等式 `leak = 1 − P1² − excess`）、**G4**（筛查律：excess ≈ 0，gap = 4 负对照）、**G5**（Brun 筛积律）、**G6**（视界律：`leak(L(x)) ≡ 0` 且 `z0 < L`）、**G7**（配对例外律：最后一层例外必为半素数 + 素数伙伴）全部**已证**；下一层拆分见 §9.2 的 G7.1–G7.3（gap = 4 对照、差值分布统计、`z0/√x` 的界）。

**组 H（认证计数，H1–H8）** 是第三条第一性原理产线：**H1**（认证计数恒等式 `M11(z) = A(x) − P2(z)`，16 层全成立）、**H2**（浅筛优势律 / 计数误差律：误差恰为 −P2(z)）、**H3**（幸存者成本律）、**H4**（精度-成本非对称律）、**H6**（新工具资产 + 27 项永久测试 + 5 变异全捕获）、**H7**（小端密度偏高律）、**H8**（与 G 线 leak=0 的跨产线互证）为**已证**；**H5**（「认证计数构成猜想的证明或证伪」）为**已证伪**——认证需要素性判定，而这正是纯筛法禁止的，因此 H 线只是**计数工具 + 量化规律**；下一层拆分见 §9.2 的 H7.1 / H8.1–H8.4（gap ≠ 2 推广、x > 10⁷ 复验、z > 10⁷ 的 P2 阶梯、认证成本模型）。

**组 I（可容许剩余类均匀性，I1–I9）** 是第四条第一性原理产线：**I1**（HL 局部因子相等性在可容许类间的显式化——**标准论证，不是新定理**）、**I2**（可容许类数闭式 `2^(a−1)·∏ p^(a−1)(p−2)`，与 gcd 暴力枚举在 q = 1..200 上 0 mismatch）、**I3**（非可容许孪生对集合 = 含 q 素因子的那一对）、**I4**（均匀性律：x = 10⁷ 三个模数全在 Poisson 带内）、**I5**（对合轨道与自伴类结构）、**I6**（χ²/df 随 x 上升，仅 2 个 x 点、证据弱）、**I7**（孪生 χ²/df 恒大于素数对照）、**I8**（轨道 z 分数无一致符号偏好）、**I9**（新工具资产 + 30 项永久测试 + 7 变异全捕获）为**已证**；下一层拆分见 §9.2 的 I4.1 / I4.2 / I6.1 / I8.1 / I2.1（x > 10⁷ 功效、q > 2310、经验零分布替代 Poisson、gap ≠ 2、「可容许类上渐近均匀」的一手文献核实——**当前未核实，报告未引用任何具体文献**）。

**其余台账组**：组 F（内部结构，18 项内含 E17/E18）、组 K（函数域，K1–K8）、组 M / M2 / M2b（元结构与裕度，24 项）、**组 R（可分辨性谱，R1–R6）**、**组 S（余因子闭合，S1–S4）**、**组 U（稀疏尾闭式分类，U1–U5）**、**组 V（次稀疏带闭式结构，V1–V6，含 V5a / V5b 两条已证伪）**、**组 W（第三层带半素数余因子闭合，W1–W10，含 W7 / W9 两条已证伪）**、**组 X（正交算子簇，X1–X14.6，含 X5 已证伪、X10 / X11 / X14.6 开放；X12–X13 为 #42 轮新增的多箱侧，X14–X14.6 为 #43 轮新增的装置侧）**、**组 Y（三个对外接口，Y1–Y3）**、**组 M2c（异形簇极值，M2c.1–M2c.7）**、**组 T（2026 领域动态，T1–T6；外部事实登记，不属本项目贡献）**、组 N（全领域导航，N1–N8）。**组 N 只登记「落在哪一层 / 我们的锚点 / 可借力接口 / 下一步动作」，不对领域结论做判定。**

## 六、目录结构

```
twinsieve/   库：sieve / verify / analysis / collect / sifting / barrier / lattice
             + singular（HL 奇异级数）/ sextuplet（mod 5 算术化）
             + hlcount（高阶构型计数 + 密度抵消律）/ clusters（孪生簇障碍枚举 + 闭式判据）
              + leftover（筛遗留层：Ω-类别矩阵 / 遗留比 / 超额相关 / Brun 筛积主项）
              + certcount（认证计数：恒等式 / 成本律 / 精度-成本非对称律）
              + uniform（可容许剩余类均匀性：可容许类枚举与闭式 / 非可容许对 /
                离散度与 Poisson 带 / 对合轨道与自伴类 / 素数对照）
              + parity（奇偶屏障：盲区证书 / 奇偶泄漏 / sharpness 边界 / 2-θ 律历史常数）
              + functionfield（函数域 F_q[T] 跨域检验台：可容许性 / 局部因子 /
                2C2 尾部外推 / c_q(h) / Ω 奇偶泄漏 / 孪生计数精确枚举）
              + sievestate（统一筛状态七层坐标 L1–L7，7 图案族同对象）
              + margin（连续阻碍强度谱：阻碍裕度 m_q = q − nu_q / 紧度 / 裕度形式奇异级数）
              + bottleneck（裕度坐标 rho_q / floor 下界 / 迭代加深最小直径 / A008407 交叉校验）
              + floorattain（裕度下界 B(k) / 贴下界簇极值 / 复合判据）
              + dispersion（余数普查 + 四零族对照 + HL 二阶硬核零均值标定 + 分位/尾部剖面）
              + resolvability（可分辨性谱 R(F, λ)：坐标图 / 零定理 / 灰区三分类 / 随机奇偶零模型）
              + cofactor（余因子闭合：镜像恒等式 / flat 精确抵消 / 单边盲区证书 / 递降律）
              + sparsetail（稀疏尾闭式分类：闭式 flat 判据 / mod-3 障碍 / 密度乘积 / 带约束 / 四分）
              + subsparse（次稀疏带闭式结构：余因子谱 / 闭式筛数据 / per-q XOR / mod-3 分情况）
              + thirdband（第三层带半素数余因子闭合：W1 余因子谱 / W2-W3 闭式筛数据 /
                W4 Δ_B 无层闭式 / W5-W6 共享与跨带 / W7·W9 证伪 / W8 锁死条件 /
                W10 加性镜像反例）
              + operators（正交算子簇 X：乘性闭包排雷 / Type-II 表示重数 / 不相交箱定理）
              + multibox（多箱联合覆盖精确记账 / 三阶容斥恒等式 / 贪心 + 受限池穷举优化器）
              + leverage（装置侧可达域 / 盲区 / 代价：X14.1-X14.6）
              + widthgain（异形簇极值：宽度增益 / 紧素数压缩 / CRT 扩张）
              + sieve_interface（Y1 解析筛法接口：Ω=3 覆盖率积分上界 + 条件式影响因子）
              + tuplegen（Y2 形状生成器：E16 闭式判据 + 高维可容许元组表）
              + trapbench（Y3 Sieve-Trap Benchmark：50 题双盲 + 可重算 checker）
tests/       测试（期望值来自 OEIS、论文表格或手工独立计算）
             test_sieve / test_analysis / test_sifting / test_lattice /
             test_gapmodel / test_singular / test_sextuplet /
             test_hlcount / test_clusters / test_interior /
             test_leftover / test_horizon / test_certcount / test_uniform /
             test_parity / test_functionfield /
             test_sievestate / test_dispersion / test_obstruction / test_floorattain /
             test_resolvability / test_cofactor / test_sparsetail /
             test_subsparse / test_thirdband / test_operators /
             test_interfaces / test_residue_fix / test_report_consistency / test_multibox /
             test_leverage
             test_widthgain
             test_operaudit / test_antihallucination / test_site_guard
run_*.py     命令行入口（run_sieve / run_sifting / run_stats / run_gapmodel /
             run_lattice / run_hlmodel / run_clusters / run_interior /
             run_leftover / run_horizon / run_certcount / run_uniform /
             run_parity / run_functionfield / run_sievestate / run_dispersion /
             run_obstruction / run_bottleneck / run_floorattain / run_resolvability /
             run_cofactor / run_sparsetail / run_subsparse / run_thirdband /
             run_operators / run_interfaces / run_multibox / run_leverage / run_widthgain /
             run_operaudit / run_antihallucination）
results/     JSON 结果（counts、统计量、gapmodel、lattice、sifting 复算、
             hl_gapmodel、cluster_law、cluster_law_v2、interior_model、
             leftover_profile、leftover_horizon、certcount、uniform、parity、
             functionfield、sievestate、dispersion、obstruction、bottleneck、floorattain、
             resolvability、cofactor、sparsetail、subsparse、thirdband、operators、interfaces、multibox、leverage、widthgain）
logs/        长时间跑批的日志
docs/        REPORT.md（主报告，含 §4 文献与他人贡献归属章）
             REPRODUCE.md（复现清单：环境 / 逐条命令 / 期望值来源 / results SHA-256）
             Verification Discipline.md（验证纪律论文，英文；文中项数为上传时快照）
             papers/multibox-buchstab-optimizer.md（多箱联合覆盖与 Buchstab 扣除优化器，英文工具论文成稿）
             papers/parity-device-reach-and-blind-spot.md（装置可达域 / 盲区 / 代价，英文论文成稿）
             papers/width-gain-tight-prime-compression.md（异形簇极值：宽度增益与紧素数压缩，英文论文成稿）
```

### 6.1 全部 Markdown 文档与论文索引

本仓库的**全部** Markdown 文件与已成稿论文（**逐条可点开**）：

| 文件 | 内容 |
|---|---|
| [`README.md`](README.md) | 本文件：项目总览 / 进度快照 / 产线一览 / 命题台账导引 / 目录结构 / 口径与纪律 |
| [`docs/REPORT.md`](docs/REPORT.md) | **主报告**：§0 结论 / §2 各产线推导 / §9 命题台账 / §10–§13 推进账单（历程 / 思路与推导工具 / 未来方向 / 引用索引） |
| [`docs/REPRODUCE.md`](docs/REPRODUCE.md) | 复现清单：环境 / 逐条命令 / 期望值的独立来源 / `results/*.json` 的 SHA-256 指纹 |
| [`docs/Verification Discipline.md`](docs/Verification%20Discipline.md) | 验证纪律（英文论文）：期望值来源纪律 / 变异验证纪律 / 台账状态词纪律 |
| [`docs/papers/multibox-buchstab-optimizer.md`](docs/papers/multibox-buchstab-optimizer.md) | 论文（英文）：多箱联合覆盖与 Buchstab 扣除优化器（#42 轮成稿） |
| [`docs/papers/parity-device-reach-and-blind-spot.md`](docs/papers/parity-device-reach-and-blind-spot.md) | 论文（英文）：装置可达域 / 盲区 / 代价（#43 轮成稿） |
| [`docs/papers/width-gain-tight-prime-compression.md`](docs/papers/width-gain-tight-prime-compression.md) | 论文（英文）：异形簇极值——宽度增益与紧素数压缩（#44 轮成稿） |
| [`docs/ROUND45-bridge-audits.md`](docs/ROUND45-bridge-audits.md) | #45 轮报：组 P（P188–P190）完整推演 + 文献表 + 合并指南 |
| [`docs/ROUND46-archimedean-bridges.md`](docs/ROUND46-archimedean-bridges.md) | #46 轮报：组 P（P191–P193）+ Referee 逐字裁决书 + 盲核表 |
| [`docs/ROUND47-constructive-bridges.md`](docs/ROUND47-constructive-bridges.md) | #47 轮报：组 P（P194–P196）+ Referee #2 逐字裁决书 + 盲核表 |
| [`docs/ROUND48-singular-series-calculus.md`](docs/ROUND48-singular-series-calculus.md) | #48 轮报：组 P（P197–P199）奇异级数微扰演算 + Referee #3 逐字裁决 + 反例族 |
| [`docs/ROUND49-insertion-range.md`](docs/ROUND49-insertion-range.md) | #49 轮报：插入区间（插入范围）轮报 |
| [`docs/papers/archimedean-gate-and-reciprocity.md`](docs/papers/archimedean-gate-and-reciprocity.md) | 论文（英文）：阿基米德闸门与谱互反审计（#46 轮成稿） |
| [`docs/papers/constructive-archimedean-bridges.md`](docs/papers/constructive-archimedean-bridges.md) | 论文（英文）：积极构造桥梁——θ-传输律与对偶导数反比律（#47 轮成稿） |
| [`docs/papers/operator-cluster-boundary-audit.md`](docs/papers/operator-cluster-boundary-audit.md) | 论文（英文）：跨算子簇排雷——算子簇 ③ / ④ 的边界测绘（#44b 轮成稿） |
| [`docs/papers/singular-series-calculus.md`](docs/papers/singular-series-calculus.md) | 论文（英文）：奇异级数微扰演算与超集非单调性定理（#48 轮成稿） |
| [`docs/papers/uniformity-gate-bridge-audits.md`](docs/papers/uniformity-gate-bridge-audits.md) | 论文（英文）：三座跨界桥的对抗性审计与均匀性闸门（#45 轮成稿） |
| [`docs/papers/sieve-trap-antihallucination-benchmark.md`](docs/papers/sieve-trap-antihallucination-benchmark.md) | 论文（英文）：Sieve-Trap 反幻觉基准与评测管线的测量卫生（#44c 轮成稿） |
| [`docs/papers/simultaneous-small-shift-divisor-correlations.md`](docs/papers/simultaneous-small-shift-divisor-correlations.md) | 论文（英文，**已撤回**，见 #70）：同时小移位除子相关原稿（P215 反例使证明失效） |
| [`docs/papers/dual-gowers-counterexample.md`](docs/papers/dual-gowers-counterexample.md) | 更正短稿（英文）：局部 \(U^2\) 对偶 Gowers 上界的 Rademacher 反例（P222 / ROUND70） |
| [`docs/papers/model-divisor-correlation-short-intervals.md`](docs/papers/model-divisor-correlation-short-intervals.md) | 新论文（英文，P223）：MRSTT 除子近似 \(d_2^\sharp\) 的短区间一致相关定理（不依赖 P215） |
| [`docs/ROUND67-simultaneous-small-shifts.md`](docs/ROUND67-simultaneous-small-shifts.md) | #67 轮报（**已撤回**）：P219 原证；见 #70 撤回声明 |
| [`docs/ROUND68-extremal-small-shift-divisor-correlations.md`](docs/ROUND68-extremal-small-shift-divisor-correlations.md) | #68 轮报（**已撤回**）：P220 原证；见 #70 撤回声明 |
| [`docs/ROUND69-rate-range-tradeoff.md`](docs/ROUND69-rate-range-tradeoff.md) | #69 轮报（**已撤回**）：P221 原证；见 #70 撤回声明 |
| [`docs/ROUND70-retraction-dual-gowers.md`](docs/ROUND70-retraction-dual-gowers.md) | #70 更正轮报：P215 对偶 Gowers 引理反例（P222）、P216/P219–P221 原证撤回 |
| [`docs/ROUND71-model-only-salvage.md`](docs/ROUND71-model-only-salvage.md) | #71 轮报：从撤回稿中独立出有效的模型侧定理 P223 |
| [`docs/ROUND72-true-divisor-lower-bound.md`](docs/ROUND72-true-divisor-lower-bound.md) | #72 轮报：P224——真实除子相关的无条件下界 |
| [`docs/ROUND73-optimized-lower-bound-and-max.md`](docs/ROUND73-optimized-lower-bound-and-max.md) | #73 轮报：P224 常数优化（θ²/32 级）与最大移位下界 P225 |
| [`docs/ROUND74-exact-constant-and-long-windows.md`](docs/ROUND74-exact-constant-and-long-windows.md) | #74 轮报：P224/P225 精确常数 \(M_\theta^2/2\)、窗口上界扩展到 \(X/(\log X)^2\) |
| [`docs/ROUND75-no-eta-cap.md`](docs/ROUND75-no-eta-cap.md) | #75 轮报：去掉 \(\eta\le1/20\) 表面上限，P224/P225 常数统一为 \(\theta^2/32\) |
| [`docs/ROUND76-arbitrary-precision-constant.md`](docs/ROUND76-arbitrary-precision-constant.md) | #76 轮报：P224/P225 常数可任意接近 \(\theta^2/16\)（常数—移位范围权衡） |
| [`docs/ROUND77-sharp-dual-gowers-bound.md`](docs/ROUND77-sharp-dual-gowers-bound.md) | #77 轮报：正确阶的对偶 Gowers 上界 P226（带 H^{1/4}，不恢复 P216） |
| [`docs/papers/short-interval-additive-divisor-minorant.md`](docs/papers/short-interval-additive-divisor-minorant.md) | 新论文（英文，P227）：初等截断除子 minorant 的短区间加性除子下界 |
| [`docs/ROUND78-elementary-minorant-lower-bound.md`](docs/ROUND78-elementary-minorant-lower-bound.md) | #78 轮报：P227——常数 θ²/4、θ<1、H≤X 的初等下界 |
| [`docs/ROUND79-long-interval-upper-bound.md`](docs/ROUND79-long-interval-upper-bound.md) | #79 轮报：P228——**原范围已撤回**（ROUND88）；保留作错误留档 |
| [`docs/papers/short-interval-higher-divisor-minorant.md`](docs/papers/short-interval-higher-divisor-minorant.md) | 新论文（英文，P229）：d₃(n)d₂(n+g) 的短区间 minorant 下界 |
| [`docs/ROUND80-higher-divisor-minorant-lower-bound.md`](docs/ROUND80-higher-divisor-minorant-lower-bound.md) | #80 轮报：P229——高阶除子短区间下界 θ³/200 |
| [`docs/papers/short-interval-triple-divisor-lower-bound.md`](docs/papers/short-interval-triple-divisor-lower-bound.md) | 新论文（英文，P230）：d₃(n)d₃(n+g) 的短区间下界 θ⁴/640 |
| [`docs/ROUND81-triple-divisor-lower-bound.md`](docs/ROUND81-triple-divisor-lower-bound.md) | #81 轮报：P230——d₃d₃ 短区间下界 |
| [`docs/ROUND82-sharp-fixed-shift-constant.md`](docs/ROUND82-sharp-fixed-shift-constant.md) | #82 轮报：P231——固定移位 g=1 的精确 minorant 常数 C₃θ⁴/64 |
| [`docs/papers/short-interval-all-divisor-correlations.md`](docs/papers/short-interval-all-divisor-correlations.md) | 新论文（英文，P232）：任意固定阶 d_k d_l 的统一短区间下界（§7 为 #91 轮新增：全阶平均常数闭式 = Walsh/ΓΓ，P238） |
| [`docs/ROUND83-all-order-divisor-correlations.md`](docs/ROUND83-all-order-divisor-correlations.md) | #83 轮报：P232——统一任意阶除子相关下界 |
| [`docs/ROUND84-singular-series-all-order.md`](docs/ROUND84-singular-series-all-order.md) | #84 轮报：P233——任意阶奇异级数因子恢复 |
| [`docs/ROUND85-p233-full-range.md`](docs/ROUND85-p233-full-range.md) | #85 轮报：P233 移位范围扩至 ε<1/2，覆盖 P227 全部 ρ<1 |
| [`docs/ROUND86-max-shift-singular-series.md`](docs/ROUND86-max-shift-singular-series.md) | #86 轮报：P234——任意阶最大移位相关下界（Gronwall 极值） |
| [`docs/ROUND87-local-singular-series-identification.md`](docs/ROUND87-local-singular-series-identification.md) | #87 轮报：P235——minorant 常数=局部奇异级数（p-adic 恒等式） |
| [`docs/ROUND88-p228-erratum-nearfull-asymptotic.md`](docs/ROUND88-p228-erratum-nearfull-asymptotic.md) | #88 轮报：P228 指数方向错误撤回；P236 近全长区间两侧渐近 |
| [`docs/ROUND89-psw-averaged-short-interval-asymptotic.md`](docs/ROUND89-psw-averaged-short-interval-asymptotic.md) | #89 轮报：P237——中段区间 (x,g) 双重平均双侧渐近（PSW 导入；PSW (4.18) 误印勘误；P228 保持撤回） |
| [`docs/papers/detector-resolution-hierarchy.md`](docs/papers/detector-resolution-hierarchy.md) | 新论文（英文，#90 轮成稿，台账 Z6–Z11）：detector-delta 蒸馏——临界二分、解析逃逸与分辨力等级（含独立 Referee 修正与外部锚点实抓记录） |
| [`docs/ROUND90-detector-delta-distillation.md`](docs/ROUND90-detector-delta-distillation.md) | #90 轮报：detector-delta 蒸馏——round42 笔记 delta 的六项结果、Referee 修正清单与外部锚点核验摘要 |
| [`docs/ROUND91-psw-all-order-averaged-constant.md`](docs/ROUND91-psw-all-order-averaged-constant.md) | #91 轮报：P238——PSW (4.22) 平均奇异级数常数的全阶闭式 \(=\mathfrak S_{k,\ell}(h)/\Gamma(k)\Gamma(\ell)\)（= MRT-II \(C_{k,\ell,h}\)）；7/3→5/3 勘误清扫；P228 保持撤回 |
| [`docs/ROUND92-differencing-barrier.md`](docs/ROUND92-differencing-barrier.md) | #92 轮报：P239 差分屏障（全局→窗口传输的精确屏障；PSW 范围缺口 = 指数 1/6+ε−δ + (logX)²）+ P240 切片局限（ηG=o(1) 判据）；「两个幂」勘误（C-49）；P228 保持撤回 |
| [`docs/papers/differencing-barrier.md`](docs/papers/differencing-barrier.md) | 新论文（英文，#92 轮成稿，P239/P240）：The differencing barrier——全局尺寸型渐近到逐点窗口陈述的精确传输障碍与 P237 盒式 L¹ 的切片局限 |
| [`docs/ROUND93-window-scale-tool-inventory.md`](docs/ROUND93-window-scale-tool-inventory.md) | #93 轮报（侦察轮）：窗尺度谱工具清查——17 个已发表候选全 GLOBAL-ONLY / L²-ONLY（裁定 CONDITIONAL）；缺失输入具名 = ML-B（窗化 Motohashi 误差界）+ 子引理 ML-B1/ML-B2 + 预谱等价 ML-C；四陷阱；引文逐字核验表；台账 P241（开放） |
| [`docs/ROUND94-mlb-phase-structure.md`](docs/ROUND94-mlb-phase-structure.md) | #94 轮报（证明轮）：ML-B 谱内部——连续谱项（ML‑B2）与全纯项闭合（无条件，P243）、引理 A 相位表（φ = −κ·log x、支集 [0,X/H]）、方法类障碍 P242‑R/W（双形式；修正类 𝕀 不含 Hecke 关系；伪≠真）；剩余单门 = ML‑B1′（x^{1/2}(logX)²X^{−γ} 尺度，必要且充分）；独立 Referee ACCEPT WITH CORRECTIONS（C‑1..C‑8 落稿）；台账 P242/P243（已证） |
| [`docs/ROUND96-moment-kernel-counterexample.md`](docs/ROUND96-moment-kernel-counterexample.md) | #96 轮报（定向攻击轮，**headline REJECT**）：Theorem A「Problem 2.5 闭合」被独立 Referee 否决（约定混用——ℓ¹ 有界域与约束零点集分居两侧；1/Γ(s+2) 表明零点模式可被整函数实现）；Referee 新定理 **P244**（矩映射在 ℓ¹/快速衰减类不单射：Q(w)=exp(−(1−w)^{−1/2}) 系数构成非零快速衰减核，全矩 n≥1 为零）+ 存活项 **P245**（截断族逃逸律 V₁=2^N−1/V₂=N·2^{N−1}/ln(1+e^{−c})/ln 2/无权可用 + Step-1 归约 + 引理 A.1 修复/A.2 带边界）；**Problem 2.5 保持开放**（论文 §2 只加 Postscript）；源记录更正两条作者误归；台账 P244/P245（已证） |
| [`docs/ROUND98-moment-kernel-explicit-solution.md`](docs/ROUND98-moment-kernel-explicit-solution.md) | #98 轮报（定向攻击轮 **YES 闭合**，ACCEPT WITH CORRECTIONS）：层级 Problem 2.5 闭合 YES——显式解 a_k=−r_k/k（r = e·q 为 exp(1−(1−w)^{−1/2}) 的系数；精确有理、超多项式衰减、全矩绝对收敛、Σ a_k k^n=δ_{n,1}）；机制 = P244 核 + divide-by-k 矩平移；平方自由检测器推论 P247（范围句强制：仅平方自由、无筛法内容）；Wiener 零 jet + round-96 Abel 残余关闭 YES + 勘误（不存在的 Abel 定理之逆）P248；解集结构（λ-自由、平移轨道、强制填零双射、α-连续统）P249；台账 P246–P249（已证）；更正 C-1..C-5 已应用；论文 §2 闭合附记 + §2.5 状态改 closed-YES |

**口径**：以上论文**未经外部评审、无 DOI**；引用时必须同时注明仓库 URL + commit hash + 「未经外部评审、无 DOI」。
## 七、须知（口径与纪律）

- **资源纪律（当前硬约束）**：本项目一律 **单进程前台**（`--workers 1`），**不在后台同时跑多个计算进程**；长跑批用 `--resume` 接着 checkpoint 跑，而不是新开进程。机器是共享的，满宽进程池会抢光 CPU。
- **筛遗留层的口径**：G 线全部是**精确整数计算**，唯一出现的「预测值」是 Brun 筛积主项（比较对象是实测计数）；「excess ≈ 0」说的是**条件化之后**的残余关联，与未条件化的 HL 2C₂ 不是一回事；gap = 4 是**负对照**。视界口径见报告 §5 第 24–29 条。
- **认证计数的口径**：H 线全部是**精确整数计算**（认证 = 埃氏素性旗标），恒等式 `M11(z) = A(x) − P2(z)` 要求 z ≥ 3；`M11` 与真值差 `P2(z)` 是因为起点 ≤ z 的孪生对被小素数筛掉，**不是漏计**。H 线是**计数工具**，**不构成孪生素数猜想的证明或证伪**（台账 H5）；c 律只在 x = 10⁷、z ≥ 25 实测成立。
- **可容许类均匀性的口径**：I 线全部是**精确整数计算**（孪生对起点按模 q 的可容许类分箱）；x 界定**起点**（含 (3,5)，与 OEIS A007508 decade 约定一致）；期望值来源只用 **HL 局部因子相等性**（可容许类之间等量）——「素数 k 元组在可容许剩余类上渐近均匀」的**一手文献出处尚未核实**，报告**未引用**任何具体文献；**Poisson 带只是标尺、不是真零假设**（同口径素数对照的 χ²/df 仅 0.023–0.303，被解析结构强烈过度规整），故「落在带外」不能直接当作异常；I 线是**新工具 + 新测量**，**不构成孪生素数猜想的证明或证伪**。
- **奇偶屏障的口径**：J1 的「筛数据恒为 0」只对**非平凡** `d | P(z)`（`d > 1`）成立——`d = 1` 时 `A_1 = |S| ≠ 0`；J4 的 2/θ 是**上界**（`C ≤ 2/θ`），**不是等式**；J 线只量化「纯筛法为什么不够」，**不构成**孪生素数猜想的证明或证伪（J7）。
- **函数域跨域检验的口径**：K 线的结论**全部在 `F_q[T]` 上**——它是**借力工具**，不是 ℤ 上的进展；K3 / K5 是**观测律**（分别只有 3 档 / 4–5 个观测点），**不得**写成定理；K 线**不构成** ℤ 上孪生素数猜想的证明或证伪（K8）。
- **元结构层的口径**：M0 是**元结构的可执行化**（把各产线的量放进同一个七层坐标对象），**不是新的筛法原理**；M1 的硬核零**必须均值标定**才能当方差尺子（未标定时均值偏 6%，标定后 `null_pooled_std_z = 0.94873 < 0.95` ⇒ 旧结论「剩余亏损不能由硬核 / 四元组奇异级数解释」**已被推翻**，残余 ≈ 8.3% 方差**仍未解释**，见台账 M1.5 / M1.7）；离散零族（几何 / 资格格点 / 硬核）负控误拒率恒为 1.00，属**零族自身欠离散**的性质，不是数据的性质；M 线**不构成**孪生素数猜想的证明或证伪（M1.8）。
- **连续阻碍强度谱的口径**：M2 的 `m_q = q − ν_q`（奇素数）把二元可容许性判定**分级化**；**奇异级数 = 各素数裕度之积** `δ_Q = ∏ (m_q/q)(1−1/q)^{−k}`。`m_q = 1` 即「差一类」的近阻碍层，`m_q = 0` 即被 q 阻碍；q = 2 的裕度对偶偏移形状**恒为 1**（退化坐标），故最小裕度只在**奇素数**上取。M2 的 δ_Q 是 **q_limit = 1000 的项目截断标度**，**不是**教科书 C_k，**不可**与已发表奇异级数并列；全部读数是**有限范围枚举**（span ≤ 36、k ≤ 6），**是观测不是定理**；M2 **不构成**孪生素数猜想的证明或证伪（M2.8）。
- **裕度下界与极值的口径**：M2b 把「最窄可容许簇」「最贴裕度下界 `B(k)` 的簇」「同直径内奇异级数最大的簇」分成**三个不同的极值问题**——k = 10、12 上前两者分离（直径 36 vs 32、48 vs 42），k = 8、9 上后两者分离（比值 8/3、2），报告中**不得混用或互相代替**；`d_min` 与 OEIS A008407 的 a(2)–a(14) 逐档一致（A008407 在 a(342) 之后只有 best known，本项目**不主张**之后的值）；全部读数是**有限范围枚举**（k ≤ 12），**是观测不是定理**；k > 14 未枚举、k = 13、14 的判据未验、间隙是否无界增长未测；M2b **不构成**孪生素数猜想的证明或证伪。
- **可分辨性谱的口径（R 线）**：零定理（R1）只说「模数素因子全 ≤ z ⇒ 筛数据恒为 0 ⇒ 不可分辨**任何**标签」，**不**说「看得见 Ω 奇偶就能分辨一切」——它给出的是**不可分辨**的一侧；「可分辨」的一侧存在**灰区**（flat：n ≥ 2 且 even = odd），已实测存在（见证 p = 8219）且其密度与**随机奇偶零模型**同阶 ⇒ 灰区是**偶然重合**，**不得**写成结构效应；两支 even 率**同向下降**（A 支 0.600→0.299、B 支 0.461→0.181），A 支始终高于 B 支，**A/B 比值从 1.30 升到 1.65**；这种支路补偿**只是观测**，机制未证（R5.1）；验收条件（正比例可分辨 + flat 率不劣于零模型 + 至少一个**非平凡**可分辨模数）是**必要条件**，**通过不证明任何事**（R6）；R 线**不构成**孪生素数猜想的证明或证伪。

- **余因子闭合的口径（S 线）**：S1 的镜像恒等式**只在 `label="omega"` 下断言**（`label="pair"` 下显式 `identity_S1_holds=None`，不是失败而是不适用）；S2 的 flat 精确抵消条件收紧为 **p ∤ gap**（`p | gap` 时两支天然不交，单列 `kind="overlapping"`）；S3 是**不需 Ω 标记**的**单边**盲区证书（实测排除率 59%），**不是完备判据**；S4 的递降律只在 x = 10⁶、z = 30 一组网格实测成立，**不是普适定理**；S 线是 R 线的**机制层升级**，**不构成**孪生素数猜想的证明或证伪。
- **稀疏尾闭式分类的口径（U 线）**：U1 只在**稀疏尾段** `T(x,z,g)`（`z < p ≤ x`、`p ∤ g`、`⌊(x+g)/p⌋ ≤ z`）内成立——段外余因子不塌成 `a = 1`，**没有闭式**；U3 是**渐近预测**（依赖素数按剩余类等分布），**不是精确有限计数**，有限 `x` 下与公式的偏差属预期；U4 的带约束**只在 `3 ∤ g` 时适用**（`3 | g` 时记 `null`）；`p | g` 时两支重叠、单列 **overlapping**、**不发判决**；U 线**不构成**孪生素数猜想的证明或证伪。
- **次稀疏带闭式结构的口径（V 线）**：V1–V4 只在**次稀疏带** `z < ⌊(x+g)/p⌋ < p₁²` 内成立——区间外余因子谱重新变宽（合数余因子重新出现），**没有闭式**；V2 的 `Δ_B` 仍需逐项 `Ω` 判定，**不是**完全闭式；V3 / V4 额外要求 `3 ∤ g`（`3 ∣ g` 时实测出现共享余因子）；V5a / V5b 两条无条件表述**已被反例证伪**，正确表述是 V4 的**分情况**版本；V6 的**稠密区部分仍开放**（`z = 3` 实测 `dense_flat = 27`），`z ≥ 7` 的 coverage = 1.0 仅为**数值证据**；`p ∣ g` 时两支重叠、单列 **overlapping**、**不发判决**；V 线**不构成**孪生素数猜想的证明或证伪。
- **正交算子簇的口径（X 线）**：X1 / X2 / X3 是**排雷结论**——加性相位差、模残差分类**都跳不出乘性闭包**，"
    "「加性相位打破奇偶屏障」已被**证伪**（X5），这两条路**不必再投解析估计的篇幅**；X4 的表示重数 `ν_B(u)` 是**首个**跳出乘性闭包的观测，"
    "但 X6 / X7 的锁**只作用于 `Ω(u)` 单侧**，**不锁 `u+g` 的奇偶**（加性平移不保持 Ω 奇偶，见 W10）；"
    "`ν_B ≥ 2` 锁的是 **`Ω ≥ 3` 的合数层**，**不是素数层**（素数在 `M1 > 1` 的箱里重数恒为 0），因此它**不能**直接推出孪生对的下界；"
    "X10 / X11 是**观测级**记录，**不是定理**；Hasse–Schmidt 微分与 Ruelle 谱隙两类算子**已实装并完成边界测绘**（产线 O，结论为**负结果**：两者都不带增量可分辨信息；残余弥散亏损归属 higher_order_effect）。"
    "X 线**不构成**孪生素数猜想的证明或证伪。
- **多箱联合覆盖的口径（X 线多箱侧）**：X12 系列是**有限网格上的精确记账**（`x ≤ 10⁵`，5 个网格点），三阶容斥恒等式的 `identity_residual = 0` 是**逐点实测**；X13 优化器的「最优」**只指受限池内最优**（`gap_to_restricted_optimum = 0`），**全池最优未算**（候选池 20–30 > 2¹²，`gap_to_exhaustive_optimum = null`）；**不压低任何经典上界常数**（含 Lichtman 3.29956），`1 − α` 仍为**条件式**记账；**与孪生素数猜想无关**，**不构成**孪生素数猜想的证明或证伪。
- **装置侧的口径（X 线装置侧）**：X14.1–X14.4 是**定理**（认证语义与可达界 `u < p₁^(t+3)`、tier-`(a−1)` 锐证书的充要刻画、保证区 `u < p₁^(a+1)` 与可达界 `p₁^(a+2)`、盲区 = 素数 / 素数平方 / `p₁²`-粗复合数），**证书单边**——只证合数，**永不证素性**；X14.5 是**算量估算**（`幸存者数 × π(p₁²−1)` 对比 `x·log log x`），**不是复杂度定理**；X14.6 是**观测级**（有限网格实测，固定 `z` 递减、对角线递增），其渐近形式 `~ x^(1/2)/(log³x·log log x)` **仅推导、未数值验证**（`x = 10⁶` 处高估约 2.4 倍）；`p₁²`-粗复合数一类在本网格 `z ≥ 31` 时**为空**（`p₁⁴ > 10⁶`），**不可外推**；**未压低任何经典上界常数**（含 Lichtman 3.29956），`1 − α` 仍是**条件式记账**；**与孪生素数猜想无关**，**不构成**孪生素数猜想的证明或证伪。
- **异形簇极值的口径（M2c 线）**：M2c.1 / M2c.2 / M2c.6 是**精确有理数恒等式**，M2c.3 是**组合上界**（**不 sharp**、core 段**无一致上界**），M2c.4 / M2c.5 / M2c.7 是**有限范围实测**（`k = 20/50/100/200`）——**都是观测、不是定理**；M2c.4 的**一般存在性证明未给出**，台账状态为「**开放**」；局部搜索给出的最优值**只是下界**，**不主张最优性**；**无渐近主张**、**不主张任何筛法常数改进**；文献首次性**未经一手文献核查**，故**不主张首次**；M2c **不构成**孪生素数猜想的证明或证伪。
- **三个对外接口的口径（Y 线）**：Y1 的覆盖率 `α` 与影响因子 `1 − α` 是**条件式记账**——"
    "**未压低任何经典上界常数**（含 Lichtman 3.29956），覆盖率**无渐近上界定理**；Y2 的形状生成器给出的是**启发式下界**"
    "（随机对照是**单种子** 60 次），跨度匹配下密度增益为**宽度效应**、形状近乎唯一，**不是**奇异级数优势的证据；"
    "Y3 已升级为产线 Y3b 的**可复现盲测基准**（盲导出 + 见证门控 + 截断感知两阶段协议），并做了**单模型盲测**（Minimax-M2.7、单次、temperature 0）；**局限**：只有一个模型、与基准作者**同族**（自指性，不算独立第三方验证）、可机器核验的反例只覆盖 25 道假题中的 8 道、3 题在 12000 token 重查后仍截断；真值只在**显式有限范围**内判定。"
    "Y 线**不构成**孪生素数猜想的证明或证伪。
- **全领域导航（N 组）的口径**：§4.8 把八条领域主线放进 M 线坐标（L1–L7 + 裕度坐标），N 组台账**只登记位置与下一步动作**，**不**对领域结论做判定，**不**构成本项目对任何领域主张的证明。
- **构型层的密度口径**：高阶构型（N ≥ 6）必须用 `li_n_asympt`（大 t 渐近密度），不能直接用原始 `li_n`——后者被与 x 无关的常数项 K_n 污染，n = 8 时高估 705×（报告 §2.6.3、§2.6.4）。

- **工具默认并行度是 2**，不是 CPU 核数；本项目一律显式传 `--workers 1`（见上面的资源纪律）。`--resume` 可以接着上次 checkpoint 跑。
- 所有期望值都取自**独立来源**（OEIS A007508 / A007530 / A005597 / A065421 / A008407、Franze 论文表格、Booker–Browning 附属文件、手工孪生对列表），不取自本项目实现的输出——否则测试永远会通过，等于没测。
- **零分布口径**：孪生间隙只取 6 的倍数（除 `(3,5)`），所以间隙的零分布用**格点零分布**（几何间隔），不用连续 Exp(1)。实测标定：连续 Exp(1) 零分布对格点数据**过度拒绝 90.5%**（对真指数数据误报 4%，标定正常）；卡方律对指数样本方差也不是合法零分布（实测 Var(S²) 比卡方预测大 4.2 倍）。详见报告 §2.4 / §2.5 与台账 B10 / B11.5。
- **文献归属的口径**：报告 §4.2 逐条给出**谁证明了什么 + 一手出处 + 发表状态**；状态分三档——**已发表（期刊）/ 预印本（未评审）/ 声称（预印本作者的主张）**。Ebadi 的 arXiv:2612.25640v1 声称无条件证明孪生猜想，本项目只登记为「**声称、未经外部评审**」，**不据此改动任何结论**；Palimar 一文因 arXiv 管理员注记与另两文**文字重叠**，只作**指针**不作权威来源。
- 已知常量与本项目口径的对应关系：`β₂(DHR, κ=2) = 4.26645028414864191641`（Booker–Browning 2016 附属表，截断下界；Franze 表中的 4.266 是它的三位小数舍入），`β₂(Λ²Λ⁻, κ=2) = 4.516`（Franze 2010 Table 1/2）。本项目独立复算的是后者。
