# 轮报 #93：窗尺度谱工具清查（17 候选全 GLOBAL-ONLY / L²-ONLY，裁定 CONDITIONAL）——P228 恢复的缺失输入具名为 ML-B（P241，开放）

**日期**：2026-12-26　**执行**：Scout（工具清查 + 实抓 + 分类）+ Writer（引文逐字核验 + 落稿入库）
**定位**：侦察轮，**非证明轮**——不证明新定理、不恢复 P228、不证明孪生。本轮兑现 ROUND92 §7 的接口（「下一轮侦察应盘点窗尺度色散的原料清单」）：对 2026-12-26 可抓取的已发表谱工具箱做穷举式清查，回答一个问题——**已发表工具箱里有没有任何一个窗尺度（sup_x / 逐窗）色散输入，可用于固定 \(g\) 的 \(S_g(x,H):=\sum_{x<n\le x+H}d(n)d(n+g)\) 逐点窗渐近（\(H\ge X^{1/2+\delta}\)，即 P228 恢复目标、被 P239 差分屏障挡住的那段）？** 答案：**没有**（17 个候选逐一实抓分类，全部 GLOBAL-ONLY 或 L²-ONLY）——但裁定是 **CONDITIONAL** 而非 NO，因为三个可抓事实使 Prover 路线良定义：恒等式已窗无关（Motohashi Thm 3/4）、谱大筛半边已在窗尺度备好（DI82b Thm 7）、无已知 Ω-屏障（Ivić–Zhai unary 先例）。缺失的恰好是**一个**精确解析命题，本轮把它具名：**ML-B（窗化 Motohashi 误差界）**，连同两个子引理（ML-B1 / ML-B2）、预谱等价门（ML-C）与四个检索陷阱。台账新增 **P241（开放）**；清查部分（17 候选全非窗尺度 + 无 Ω-屏障）已证。

## Stage 1：命题（台账形式）

> **P241（P228 恢复的缺失对象已精确命名：ML-B；开放）**。固定 \(g\ge1\)、\(\delta\in(0,1/2)\)，\(W\in C_c^\infty(0,1)\)、\(\|W^{(k)}\|_\infty\ll_k1\)、\(W_{x,H}(u)=W((u-x)/H)\)；设 \(e_{cont},e_{disc},e_{hol}\) 为 Motohashi 1994 Thm 3 恒等式（对任意紧支 \(C^\infty\) 权成立——恒等式本身窗无关）作用于 \(W_{x,H}\) 的连续 / 离散 / 全纯谱项。**ML-B**：存在 \(\gamma=\gamma(\delta)>0\) 使一切 \(X\ge2\)、\(H\in[X^{1/2+\delta},X]\) 一致地
> \[\sup_{x\in[X,2X]}\bigl(|e_{cont}|+|e_{disc}|+|e_{hol}|\bigr)\ \ll_{g,\delta,\varepsilon}\ H(\log X)^2X^{-\gamma+\varepsilon}.\]
> 则 **ML-B ⟹ ML-A（P228 恢复形态）直接成立**：恒等式精确且逐窗可用，缺的只是三项谱项的窗尺度误差估计。状态：**开放**（引理本身未证；清查部分已证：17 个已发表候选全部 GLOBAL-ONLY / L²-ONLY，无 Ω-屏障）。子引理具名：**ML-B1**（保 \(\Theta(\kappa_j;W_{x,H})\) 相位的逐点谱和界 = \(\sup_x\) 谱大筛；DI 大筛相位盲）、**ML-B2**（连续谱逐点界；频截 \(\asymp X/H\le X^{1/2-\delta}\)）。预谱等价门 **ML-C**：DI 谱大筛的「窗位 \(L^2\)」换成「窗位 \(\sup\)」+ 幂节省（P239 给 \(\sup\le X^{2/3+\varepsilon}\)，ML-C 要求 \(\ll H(\log X)^2X^{-\gamma}\)）；\(H=X\) 时必须退化为 DI82a / Drappeau Thm 5.1（内建一致性检查）。

证据锚点：`tmp/round93-scout/report.md`（清查表 + ML-A/B/C 精确陈述）+ `tmp/round93-scout/sources/`（6 份锚点记录）+ `tmp/round93-scout/raw/`（18 份 live fetch，2026-12-26，含 Motohashi 1994 numdam 全文 PDF + pdftotext）；论文 `docs/papers/differencing-barrier.md` §6–§7（英文版全表 + ML 章节）；引文逐字核验表见本轮报 Stage 5。

## Stage 2：清查方法

1. **候选池**：二元 ADP / shifted convolution 主线（DI82a/b、Meurman、Motohashi 1994、BF、Topacogullari 5 篇、Walsh、MRT-I/II、PSW）× 谱大筛 / Kuznetsov 侧（DI82b 全部定理形状、Drappeau Thm 2.1/5.1、Topacogullari Thm 4.3、Qi–Qiao 2608.29558、Linnik–Sarnak 色散线）× 短区间文献（unary：Ivić–Zhai；binary：PSW、MRT-II）× 相邻工具箱（BFKM 线、Estermann zeta、Titchmarsh 短区间检索）。
2. **live-fetch 门槛**：每个候选必须对到一份 fetch 到的陈述（2026-12-26 live fetch 存 `raw/`，或 round-89 本地存档当日重解析）；抓不到的一律**丢弃、不入表、不分类**（Scope 限定见 Stage 6）。
3. **分类词**（机械、可复查）：GLOBAL-ONLY = 误差只是全局端点 / 移位的函数，无窗位参数（P239 判不可用）；L²-ONLY = 对谱 / 窗位 / 移位的二阶矩（round-92 判固定 \(g\) 零密度内容）；WINDOW-SCALE = \(\sup_x\) 或逐窗陈述（可用）。附带：L¹-BOX（PSW 型，P240 判不可切片）、IDENTITY WINDOW-AGNOSTIC（恒等式本身无窗假设——不是误差陈述，单独记类）。
4. **Writer 复核**：对 scout 记录里每一句要进论文的引文，打开对应 raw 文件逐字核对（结果 = Stage 5 核验表）；两条承重外锚（Motohashi 1994 numdam PDF、Ivić–Zhai 1209.0872 Thm 1）逐字符核对。

## Stage 3：17 候选分类表（浓缩；全文与出处 per row 见 tmp/round93-scout/sources/）

| # | 候选 | 实际给什么 | 类 | 锚点 |
|---|---|---|---|---|
| 1 | DI82a 全局二元 ADP（1982，经 Drappeau Thm B） | \(\mathcal T_2(x)=xP_2(\log x)+O_\varepsilon(x^{2/3+\varepsilon})\)；和跑 \(n\le x\)，无窗参数 | GLOBAL-ONLY | drappeau_full.txt:249 逐字 |
| 2 | DI82b 谱大筛（Thm 5/6；Drappeau Lem 4.8/4.9） | \(q\)-平均谱 \(L^2\)：\(\ll(Qq_0^{-1}+N+NY^{1/2})\|a_N\|_2^2\) | L²-ONLY | drappeau_full.txt:1244 逐字 |
| 3 | **DI82b Thm 7 区间输入大筛**（Drappeau Lem 4.10） | \(q\)-平均谱 \(L^2\) + Y-限增强 \(\ll(Qq_0^{-1}+N+(NY)^{1/2})N\)，\(Y\le Q^2/N\)——**唯一带窗形状输入的已发表谱陈述**；但 Q/N 方向携带整块 \(N\) 而非窗长 \(H\) | L²-ONLY（区间输入特例） | drappeau_full.txt:1252–1258 逐字 |
| 4 | DI82b Thm 12 + 同余条件（Drappeau Thm 2.1） | 五线性 Kloosterman 形 \(\ll(qCDNRS)^{\varepsilon}q^{3/2}K(C,D,N,R,S)\|b\|_2\) | L²-ONLY | drappeau_full.txt:378/406/413 逐字 |
| 5 | Drappeau Thm 5.1（色散法输出） | \(\sum_{Q<q\le2Q}\sum\alpha_m\beta_n\mathfrak u_R\ll x(\log x)^{O(1)}R^{-1}\)，模平均 | L²-ONLY | drappeau_full.txt:2037–2050 逐字 |
| 6 | **Motohashi 1994 Thm 3/4 加权 Kuznetsov**（numdam 全文） | \(\sum d(n)d(n+f)W(n)\) 对**任意** \(C_c^\infty\) 权的精确谱恒等式（主项 + 连续 + 离散 + 全纯） | 恒等式窗无关；误差界 GLOBAL-ONLY | motohashi1994.txt:553/664 逐字（OCR 伪迹已标） |
| 7 | Motohashi 1994 Thm 1；Meurman（经 BF 重述） | \(D(N;f)=\int m+O((N(N+f))^{1/3+\varepsilon}+\cdots)\)，一致域 \(f\le N^{2/(1+2\alpha)}\) | GLOBAL-ONLY（一致性在移位 \(f\)） | motohashi1994.txt:192（OCR 伪迹如标）+ bf_full.html:102–111 |
| 8 | Balkanova–Frolenkov 1612.01143 | Motohashi 与 Meurman 方法「yield the same upper bound」；全文零「short interval」；BF 全线无窗化版本 | GLOBAL-ONLY | bf_full.html:67 逐字；grep 计数 0 |
| 9 | Topacogullari 1605.02364（\(k\ge4\)）、1506.02608、1512.05770、1807.09569、1909.11517 | Thm 1.1/1.2：\(xP(\log x)\)+幂节省，移位一致 \(h\ll x^{15/19}\)；权 \(w(n/x)\) 是尺度 \(x\) 的全局平滑窗 | GLOBAL-ONLY（移位一致） | topac_1605_full.html（alttext 逐字）；topac_all.xml（作者全集 5 篇） |
| 10 | Walsh 2610.40439 Thm 1.1 | 主项 \(+O_{k,l,h,\Phi}(x(\log x)^{k+l-2-\eta})\)——权固定，常数不对窗一致 | GLOBAL-ONLY | walsh_full.txt:315 逐字 |
| 11 | MRT I / II | II 的「short ranges」= 短**移位**（almost all \(h\in[-H,H]\)，\(H=(\log X)^{10000k\log k}\)），窗 \([X,2X]\) 全局；圆法 | 窗变量下 GLOBAL-ONLY | mrt2_full.html:213 逐字 |
| 12 | PSW 2503.02962 | \((x,h)\) 盒式 \(L^1\)；全文零「Kuznetsov」零「spectral」（grep 实证） | L¹-BOX（P240：不可切片到固定 \(g\)） | psw_full.html grep 计数 0 |
| 13 | **Ivić–Zhai 1209.0872 Thm 1（unary）** | \(\Delta(x+U)-\Delta(x)\ll_\varepsilon x^{1/4+\varepsilon}U^{1/4}\)（\(1\ll U\ll x^{3/5}\)）——**逐点 in \(x\)**，窗短至 \(U\asymp x^{1/3}\)；工具 = 截断 Voronoï；Ω-尺度 \(V\gg U^{1/2}\) 在 \(H\ge X^{1/2+\delta}\) 亚主项 | **WINDOW-SCALE（unary 先例）** | ivic_zhai_full.html（alttext 逐字） |
| 14 | Qi–Qiao 2608.29558（2026） | 扭曲谱大筛限制在**谱参数**窗 \(T<t_j\le T+M\)、\(\sqrt T<M\le T\) | L²-ONLY（短区间在 \(t_j\) 不在 \(n\)——陷阱①） | abs_2608.29558.html 摘要逐字 |
| 15 | BFKM 线短区间 Kloosterman（1601.05123、1608.06160、1612.05905、1801.05880） | Kloosterman 和自身参数跑短区间的相消——对象级代数几何界；无 Kuznetsov 内容、无固定 \(g\) 窗化相关应用 | 对象级；非谱；非逐点 ADP | q_kloo_short.xml（18 hit 全对象级） |
| 16 | Linnik 色散法；Sarnak Linnik–Selberg | 对移位的二阶矩；Kloosterman 和方差（均方）——色散 = 对移位平均，正是 P240 证明切不到固定 \(g\) 的运算 | L²-ONLY | kuznetsov-spectral-large-sieve-modern.md §5 |
| 17 | Estermann zeta 文献 | cotangent 和 / Nyman–Beurling（arXiv 9 hit）；无窗尺度 Ω 机器 | （无发现） | q_estermann.xml（9 hit） |

**负覆盖（live 2026-12-26，raw 落盘）**：abs「additive divisor」+「short interval」恰 1 个无关 hit（Rudnick 函数域 ICM 综述 1501.01769）；「divisor problem」+「short intervals」+「Omega」0 hit；au:Kumar + divisor + short 0 hit；ti:「Titchmarsh divisor」8 hit 全为素数上的全局和（无一为素数位置短区间版）。「1–12、14–16 合起来覆盖我们能找到的一切已发表谱输入；无一为二元问题的窗尺度陈述。」

**可用的最佳工具（给未来 Prover 轮）**：① Motohashi 1994 Thm 3/4（窗无关精确谱恒等式，全文在盘）——免费起点，全部窗依赖经 \(W\in C_c^\infty\) 进入；② DI82b Thm 7（经 Drappeau Lem 4.10）——证明窗输入的谱 \(L^2\) 代价在窗尺度无超额，任何 Prover 路线从这里出发、必须再加相位敏感逐点层（ML-B1）；③ Ivić–Zhai Thm 1（unary 逐点先例 + 亚主项 Ω）——论证可行性并校准可达误差（\(\gamma\) 小；相对误差 \(o(1)\) 即目标）。

## Stage 4：ML-B / ML-B1 / ML-B2 / ML-C 与四个陷阱

**ML-B（窗化 Motohashi 误差界；谱形式的自然门）**——陈述见 Stage 1。新解析内容是**相位敏感**的：Bessel 变换 \(\Theta(\kappa_j;W_{x,H})\) 随窗位 \(x\) 在 \(\kappa_j\) 中振荡，引理断言该振荡在**每个单独窗**上产生有效相消——正是 round-92 具名的「窗尺度色散」对象。已发表大筛 \(\sum_j|\sum_na_n\rho_j(n)|^2\) 销毁逐点陈述必须保留的 \(t_j\)-相位（相位盲），逐点代入即付全谱密度——这正是每篇已发表证明停下的地方（它们对 \(x\) 或对 \(h\) 求和，即 P239/P240 恰好禁止的运算）。注意 ML-B 的「对 \(x\) 的 \(L^2\)」版本基本已知（即 P237 经经典机器的内容）；ML-B 是其逐点对应物。**任何固定 \(\gamma>0\) 足以恢复 P228**；且按 unary Ω 先例不应期待更好。

**ML-B1（相位敏感谱和）**：\(\sum_{|\kappa_j|\le K}\alpha_j\overline{t_j(g)}H_j^2(1/2)\Theta(\kappa_j;W_{x,H})\) 的逐点界、保留 \(\Theta\)-相位——「\(\sup_x\) 谱大筛」。无已发表类似物（第 2、3、14 行全是 \(L^2\)）；最近工具 = DI 大筛 + 观察 \(\Theta(\kappa_j;W_{x,H})\) 是尺度 \(H\) 检验函数的 Bessel 变换、故和在 \(K\asymp X/H\) 频率处谱局部化——合理但未证。

**ML-B2（窗尺度连续谱）**：\(|\zeta(1/2+ir)|^4\)-积分对 \(\Theta(r;W_{x,H})\) 的逐点 in \(x\) 界——需 zeta 四次矩被积函数在 \(\Theta\) 的实际振荡范围上有界；窗尺度 \(H\ge X^{1/2+\delta}\) 恰好使该范围有限（频截 \(\asymp X/H\le X^{1/2-\delta}\)）。

**ML-C（预谱等价门）**：固定 \(g\) 窗化 Kloosterman 大筛——对 \(|a_m|,|b_n|\ll d(\cdot)^A\)（尺度 \(\asymp X\)），Voronoi 变换后的窗权 \(\mathcal W_{x,H}(m,n,c)\)（Poisson/Kuznetsov 从 \(w_{x,H}(n)=W((n-x)/H)\) 产生的 Bessel/Vandermonde 因子，显式形状如 Topacogullari §4 / Drappeau §4）：
\[\sup_{x\in[X,2X]}\Bigl|\sum_{c\ge1}\frac1{c^2}\sum_{m,n\asymp X}S(m,n+g;c)a_mb_n\mathcal W_{x,H}(m,n,c)\Bigr|\ \ll_\varepsilon\ X^\varepsilon H(\log X)^2X^{-\gamma},\]
即 DI 谱大筛的「窗位 \(L^2\)」换成「窗位 \(\sup\)」+ 幂节省（P239 给 \(X^{2/3+\varepsilon}\)；ML-C 在 \(H=X^{1/2+\delta}\) 处要求省 \(X^{1/6+\delta-\gamma}\)）；\(H=X\) 时必须退化为 DI82a / Drappeau Thm 5.1——任何 Prover 尝试的内建一致性检查。

**兼容性**：P239 不阻挡本组引理——P239 只挡「以全局尺寸型假设 (0.1) 为全部前提」的推断，ML-B 是真正逐点的解析输入（与 unary 的 Ivić–Zhai Thm 1 同逻辑类型）；P240 挡盒式 \(L^1\) 替代（PSW 型结果不可用）。

**四个陷阱（具名留档，未来检索者勿混）**：
1. **Qi–Qiao 2608.29558**（2026）「Luo's spectral large sieve inequality on **short intervals**」：短区间是**谱参数** \(t_j\) 的（\(T<t_j\le T+M\)），非算术变量的——标题级最接近的已发表匹配 + 错的区间种类（L²-ONLY）。
2. **BFKM 线**「Kloosterman sums with parameters in short intervals」（1601.05123、1608.06160、1612.05770→1612.05905、1801.05880）：Kloosterman 和作为对象的代数界；无谱 / 无 trace-formula 内容，非 shifted convolution 的逐点陈述。
3. **Linnik 色散法**（与 Sarnak 的 Linnik–Selberg）：色散 = 对移位 / 二元变量的二阶矩——正是 P240 证明切不到固定 \(g\) 的运算。
4. **Estermann zeta 文献**：arXiv 全部 9 hit 为 cotangent 和 / Nyman–Beurling / 卷积恒等式——极点结构从未被翻译成二元问题的窗尺度 Ω 结果。

**Ivić–Zhai 无 Ω-屏障观察**：unary 兄弟问题有已证的逐点窗渐近（Thm 1：\(x^{1/4+\varepsilon}U^{1/4}\) 级误差对主项 \(U\log X\) 在每个固定 \(\delta>0\) 为真渐近；工具 = 截断 Voronoï 公式 Lem 3.1——unary 的窗尺度 Voronoi/Kloosterman 色散，二元问题没有对应物：二元展开**本身就是**谱展开，故二元路线必经 ML-B）。已知 unary 窗误差 Ω-尺度 = \(V\gg U^{1/2}\)（其 (3.3) 大值假设；大值结果 \(|\Delta(x)|\ge c_3T^{1/4}\) 为全局尺度）：\(U=X^{1/2+\delta}\) 时 Ω 为 \(X^{1/4+\delta/2+o(1)}\)、对主项 \(X^{1/2+\delta}\) 相对发散 → 0，**亚主项** ⇒ 已知 Ω-结果不阻挡二元目标。**范围**：不主张 ML-B 为真——只主张它未证、不被已知 Ω-结果阻挡、且是唯一可行门；round-92 的抽象 witness 不构造对抗性算术序列，ML-B 若失败将是**新的障碍结果**而非已知屏障。

## Stage 5：引文逐字核验表（Writer 复核；**无一丢弃**）

对 scout 记录中进入论文的每条引文，Writer 打开对应 raw / round-89 存档逐字核对。结果：

| 引文 | raw 位置 | 核验结果 |
|---|---|---|
| **Motohashi 1994** 引言「Our aim in the present paper…D(N;f)…」 | motohashi1994.txt:28 | **逐字确认** |
| Motohashi Thm 1（含 OCR 伪迹「uniformly/or 1 < f < N 1 2」如 scout 所标） | motohashi1994.txt:192 | **确认**（OCR 伪迹与 scout 记录一致；一致域经 BF 重述交叉锚定） |
| Motohashi Thm 1 一致域交叉锚「Motohashi [9, Eq. 2.18]…E(M,f)≪(M²+Mf)^{1/3+ε}+f^{1/8+α/2}(M²+Mf)^{1/4+ε}+f^{1/2+α}M^{ε}」+「uniformly for 1≤f≤M^{2/(1+2α)}」 | bf_full.html:102–111（round-89 存档） | **逐字确认** |
| **Motohashi Thm 3 权假设**「If W is a C^∞ function with a compact support on the positive real axis, then we have, for any f > 1」（OCR「wth」「C°°」如标） | motohashi1994.txt:553 | **确认**（承重锚 #1 之一） |
| Motohashi 紧支注记「…the requirement of the compactness of the supports…is by no means restrictive…」 | motohashi1994.txt:664 | **逐字确认**（整句无 OCR 损伤） |
| Motohashi 论 Kuznetsov Thm 3.5「highly sketchy…」段 | motohashi1994.txt:182 | **逐字确认** |
| **Ivić–Zhai Thm 1 (3.1)/(3.2)**：≪_ε x^{1/4+ε}U^{1/4}（1≪U≪x^{3/5}）/ ≪_ε x^{2/9+ε}U^{1/3}（1≪U≪x^{2/3}） | ivic_zhai_full.html（alttext） | **逐字确认**（承重锚 #2，逐字符） |
| Ivić–Zhai (3.3) 假设 V ≫ U^{1/2}；Thm A 环境（HB–Tsang c₃T^{1/4}；≫T^{1/2}log⁵T 子区间） | ivic_zhai_full.html:189–195 | **逐字确认** |
| Ivić–Zhai Lem 3.1 截断 Voronoï（含 O_ε(x^{1/2+ε}N^{-1/2})） | ivic_zhai_full.html（alttext） | **逐字确认** |
| Ivić–Zhai Thm 2 与 Theorem B（Jutila；含 O 项 HU^{1/2}T^ε 等） | ivic_zhai_full.html:812 / 198 | **逐字确认** |
| Drappeau Thm B（DI82a）T₂(x)=xP₂(logx)+O_ε(x^{2/3+ε}) | drappeau_full.txt:249（round-89 存档） | **逐字确认** |
| Drappeau Lem 4.9 界 (QN)^ε(Qq₀⁻¹+N+NY^{1/2})‖a_N‖₂² | drappeau_full.txt:1244 | **逐字确认** |
| Drappeau Lem 4.10（区间输入；(Qq₀⁻¹+N+(NY)^{1/2})N；Y 大至 Q²/N；「characteristic sequence of an interval」框架句） | drappeau_full.txt:1252–1258 | **逐字确认** |
| Drappeau Thm 2.1（「extends [DI82b, Theorem 12]」；q^{3/2}K(C,D,N,R,S)‖b‖₂；K² 展开式） | drappeau_full.txt:378/406/413 | **逐字确认** |
| Drappeau Thm 5.1（含条件 x^η≤N≤Q^{2/3−η}、Q≤x^{1/2+δ}、R,|a₁|,|a₂|≤x^δ） | drappeau_full.txt:2037–2050 | **逐字确认** |
| Drappeau「systematic use of the Kuznetsov formula」 | drappeau_full.txt:535 | **逐字确认** |
| BF 摘要「yield the same upper bound」；全文「short.interval」计数 | bf_full.html:67；grep = 0 | **逐字确认 / 计数确认** |
| Topacogullari Thm 4.3（含原文排版 a_nρ_j(m) 对 |a_m|² 的笔误——scout 忠实保留） | topac_1605_full.html | **逐字确认** |
| Topacogullari Thm 1.1/1.2（15/19；1−4/(15k−9)；56/57；1/(3k−2)；37/38+θ/19；θ=7/64） | topac_1605_full.html | **逐字确认** |
| Walsh Thm 1.1（含 O_{k,l,h,Φ}(x(logx)^{k+l−2−η})） | walsh_full.txt:315（round-89 存档） | **逐字确认** |
| MRT-II 摘要（almost all h∈[−H,H]，H=(logX)^{10000k log k}；「short ranges」标题） | mrt2_full.html:213（round-89 存档） | **逐字确认** |
| Qi–Qiao 摘要（T<t_j≤T+M、√T<M≤T、'Eisenstein–Kloosterman'） | abs_2608.29558.html（og:description） | **逐字确认** |
| PSW 全文零「Kuznetsov」零「spectral」 | psw_full.html；grep 计数 = 0 | **确认** |
| 检索计数：adp_short=1（1501.01769）、omega=0、estermann=9、kloo_short=18、titchmarsh=8、kumar=0 | raw/*.xml | **确认** |

**两处对账注记（不涉引文、不影响任何分类，如实记录）**：① failed-leads 第 8 条称「spectral large sieve 近期论文 40 hits」——盘中 q_sls.xml totalResults = **14**（该处 40 疑为多查询聚合口径，与单文件不 reconciliation；分类不受影响——14 条全为 L²）；② binary-adp 记录称「Balkanova 19 entries」——盘中 q_balkanova.xml entries = 20、totalResults = 26（条数口径差异；实质结论「BF 全线无窗化版本」由标题逐一核对支撑，不受影响）。

## Stage 6：限定（每处稿件必带）

1. **文学清查口径**：本清查限于**可抓取来源**。DI82a/DI82b、Meurman、Motohashi 1994、Linnik 均 pre-arXiv——经抓取的二手精确重述（Drappeau、BF、Topacogullari）与 Motohashi 1994 numdam 全文锚定（OCR 伪迹已标、引文逐字核对）；抓不到的一律丢弃、不入表、不分类。
2. **不主张 ML-B 为真**：只主张它未证、不被已知 Ω-结果阻挡、且是（在已发表工具箱内）唯一可行门——二元问题无 Voronoi 型替代展开。失败将是新障碍结果，非已知屏障。
3. **清查是时点的**：覆盖 2026-12-26 可达文献；「无一窗尺度」是可被单篇反例论文证伪的总结，检索式已文档化可重跑（raw/ 落盘）。
4. 不证明孪生；不触碰奇偶屏障；P228 保持撤回且开放（其恢复 = ML-A）；P236（近全长逐点）不受影响。

## Stage 7：下一轮接口（#94 攻 ML-B 偏引理）

**起点（全部在盘、逐字锚定）**：① Motohashi 1994 Thm 3/4（窗无关恒等式；numdam 全文 PDF + txt）——无新恒等式工作；② DI82b Thm 7（Drappeau Lem 4.10）——大筛半边已备（窗输入谱 \(L^2\) 无超额，\(Y\le Q^2/N\)）；③ Ivić–Zhai Thm 1——可行性校准（\(\gamma\) 可小、目标 = 相对误差 \(o(1)\)）。**目标偏引理**：先攻 **ML-B2**（连续谱逐点界——频截 \(\asymp X/H\le X^{1/2-\delta}\) 使 \(\Theta\) 振荡范围有限，zeta 四次矩被积函数在该范围上的界是经典素材的组装），再攻 **ML-B1**（保相位 \(\sup_x\) 谱大筛——真正开放内容）；**一致性检查**：任何路线在 \(H=X\) 必须退化为 DI82a / Drappeau Thm 5.1。陷阱对照表见 Stage 4（四条具名，检索时勿混）。若 ML-B1/ML-B2 之一被证，按「ML-B ⟹ ML-A 直接」组装 P228 恢复；若反证受阻，按 Stage 6.2 登记新障碍。

## Stage 8：入库清单

- Scout 稿：`tmp/round93-scout/report.md`（17 行分类表 + verdict + ML-A/B/C 精确陈述）+ `summary.md`；锚点记录 `tmp/round93-scout/sources/`（6 份：di82a-di82b-via-drappeau / motohashi-1994-ann-ens / kuznetsov-spectral-large-sieve-modern / ivic-zhai-1209.0872 / binary-adp-papers-global / failed-leads）；raw fetch `tmp/round93-scout/raw/`（18 份 live fetch，2026-12-26，含 motohashi1994.pdf 全文 3.7 MB + pdftotext）。
- 台账：REPORT.md §9.1 新增 **P241**（计数 277 → **278**：§0、§9 导语、§9.1 标题同步；状态分布 开放 20 → **21**）；§9.2 新增 **P241.1** ⏳ 行（§12.1 开放子项计数 74 → **75** 同步）。
- 论文：`docs/papers/differencing-barrier.md` §6 扩为 **17 候选全表**（原 5 行工具清单并入），新增 **§7 The missing input: ML-B**（ML-B/ML-A/ML-B1/ML-B2/ML-C + 四陷阱 + Ivić–Zhai 无 Ω 观察），§7→§8 顺延，References 增 [Mot94]/[IZ14]/[QQ26]/[S93]/[W26]。
- README：#93 轮 bullet（侦察轮定位 + 清查 + ML-B 具名 + CONDITIONAL）+ §6.1 索引行 + 计数（277 → 278；开放 20 → 21）。
- 覆盖图：`docs/LEDGER-COVERAGE-MAP.md` §1 障碍登记册新增 **O-I** 行（固定 \(g\) 逐点窗尺度色散缺失 = P228 恢复门，锚 P241）。
- 引文核验：本轮报 Stage 5（Writer 复核；全部确认、零丢弃；两处计数对账注记如实记录）。
