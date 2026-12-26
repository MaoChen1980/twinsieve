# Round 101 / Tool-01：相位敏感的固定移位谱大筛——对单门 ML‑B1′ 的一次真实研究尝试

**日期**：2026-12-27　**执行**：Prover subagent（纯理论轮；外部引用逐条按外部引用门处理：journal/book-only 一律降级为显式假设 + UNVERIFIED；任务书与主会话给定的数字先经仓库逐行核实）
**验证**：`tmp/round101/check_round101.py`（`python -I`，仅 Fraction/整数，**22/22 PASS**）。本轮无 pytest 改动、无 tests/ 触碰、无 docs/ 触碰、无其他 round 目录触碰（tmp/round100/ 完全避开）。
**结果编号**：T101-P1 … T101-P6（独立命名空间；ledger P 号不在本轮占用）。

---

## 0. Goal

对「工具创造方向 1：相位敏感的固定移位谱大筛（主攻单门 ML‑B1′）」做一次真实研究尝试：

1. 把 P242 的「相位盲死缺口」论证重述为精确命题（T101‑P1），可独立检验；
2. 在 Kuznetsov/DI 对偶式中构造带 \(e^{-i\kappa_j\log x}\) 调制的测试函数族，推导对角项与非对角项的变化，显式写出 Hecke 乘性的进入点与增益上限（T101‑P2/P3/P4/P5）；
3. 对照 P242 的两条必要输入逐条核对（§4 清单）；
4. 诚实裁定：若相位敏感化后对角增益 ≤ 非对角损失，写出障碍的精确不等式形式（T101‑P6）。

**结论预告**：该方向在今日可实现的形态下被确证受阻——窗口相位 \(e^{-i\kappa_j\log x}\) 本身属于相位盲类 𝕀（引理 A 是核形状陈述，不含 \(t_j\)），「保留窗口相位的谱大筛」若仅由 𝕀 证明则被 P242‑R 逐字归约为幅度和估计；真正相位敏感的自由度只存在于谱系数列 \((\alpha_j t_j(g) H_j(1/2)^2)_j\) 中，而已知的两条系数级结构（两点迹恒等式、Hecke 乘性）在本轮被逐条核算：前者把门转移为对偶侧的固定族符号涨落问题，后者的增益天花板是 \(O_g(1)\)（无 X‑幂）。剩余障碍的精确不等式见 T101‑P6。

---

## 1. Prior state（引 ledger 行号）

| 对象 | 状态 | 锚 |
|---|---|---|
| P228（长区间匹配上界） | **撤回**；修正版 P236 仅近全长（REPORT.md L4105、L4113） | REPORT.md L4105 |
| P237（PSW 双重平均盒式渐近） | 已证（(x,h) 双平均、非逐点）；PSW = arXiv:2503.02962v1，**本轮 2026‑12‑27 live 核验**：标题 "Local divisor correlations in almost all short intervals"、作者 Pliego–Sun–Wang、摘要 "almost all x and almost all h" 逐字吻合 | REPORT.md L4114；arXiv API 记录 §7 |
| P239（差分屏障） | 已证；转移阈值 \(H\gg X^{2/3+\varepsilon}/(\log X)^2\)；缺口 = 指数 \(1/6+\varepsilon-\delta\) 另加 \((\log X)^2\)（37/600 @ ε=1/50, δ=1/8） | REPORT.md L4116、L4450（C‑49） |
| P240（盒式 L¹ 不可切片） | 已证 | REPORT.md L4117 |
| P241（ML‑B 本体） | 开放；剩余恰为 ML‑B1′（C‑5 尺度 \(x^{1/2}(\log X)^2X^{-\gamma}\)，必要且充分） | REPORT.md L4118、L4229 |
| P242‑R/W（方法类障碍，双形式） | 已证；相位盲类 𝕀 的死缺口 = **\(X^{1/2-2\delta+\gamma}\log^9\)**（δ=1/8, γ=1/16 时 \(X^{5/16}\log^9\)）；两条真结构输入 = 两点迹恒等式的相位敏感使用 + Hecke 乘性 | REPORT.md L4119 |
| P243（连续谱 + 全纯 + 低频离散闭合、引理 A 相位表） | 已证；\(\sup_x|e_{\mathrm{cont}}|\ll X^{1/2}\log^7\)、\(|e_{\mathrm{hol}}|\ll HX^{-5}\cdot\)、低频 \(\log^{13}\) | REPORT.md L4120 |
| 论文层 | differencing‑barrier.md §7（L156–196：ML‑A/ML‑B/ML‑B1/ML‑B2/ML‑C、陷阱表、Ivić–Zhai 无 Ω‑屏障）、§8（L198–250：引理 A、ML‑B2、P242‑R/W、§8(g) ML‑B1′、§8(h) 两点迹/Hecke 缺口） | 文件行号见 §7 引用表 |
| round94 证明层 | proof.md：(4.1) L212、引理 4.3（相位对齐/漂移）L228–236、命题 4.5 + 推论 4.6（C‑S 基线与缺口）L238–252、P242‑R L264–284、ML‑B1′ 陈述 L286–296、P242‑W L304–314、4.8（伪≠真三结构）L298–300 | 文件行号见 §7 引用表 |
| round93 清查 | 17 候选全 GLOBAL‑ONLY / L²‑ONLY；分类词 L18；表 L25–40；陷阱① L62；Ivić–Zhai L67；范围限定 L105 | docs/ROUND93‑window‑scale‑tool‑inventory.md |

---

## 2. 记号与设定（承 round94，全部已锚）

固定 \(g\ge1\)、\(\delta\in(0,1/2)\)、\(X\ge2\)、\(H\in[X^{1/2+\delta},X]\)、\(x\in[X,2X]\)、\(W\in C_c^\infty(0,1)\)。记 \(K_0:=X/H\in[1,X^{1/2-\delta}]\)、\(K_1:=C_0\log X\)（\(C_0\) 大）。Motohashi 1994 Thm 3（窗无关精确恒等式；锚 `tmp/round94/sources/motohashi-1994-exact-shapes.md` L10–23）：

\[
\sum_{n} d(n)d(n+g)\,w_{x,H}(n) = \text{主项} + e_{\mathrm{cont}} + e_{\mathrm{disc}} + e_{\mathrm{hol}},
\qquad
e_{\mathrm{disc}} = g^{1/2}\sum_{j\ge1}\alpha_j\,t_j(g)\,H_j(1/2)^2\,\Theta(\kappa_j;W_{x,H}).
\]

数据律（(2.1)–(2.11)；锚同上 L49–57）：\(\sum_{\kappa_j\le K}\alpha_j\ll K^2+1\)、\(|t_j(n)|\le d(n)^{1/2}\)、\(H_j(s)\ll\kappa_j^{c}\)、\(\sum_{\kappa_j\le K}\alpha_jH_j(1/2)^4\ll K^2(\log K)^{20}\)。带内窗口变换（round94 (4.1)，L212）：\(\Theta(\kappa_j;W_{x,H}) = H x^{-1/2} e^{-i\kappa_j\log x}\mathfrak B_j(x)(1+O(\kappa_j^2\log/x))\)，\(|\mathfrak B_j(x)|\asymp_W\|\widehat{\mathfrak W}\|_\infty\max(O(1),\log(x/\kappa_j^2))\)。

**目标门 ML‑B1′**（REPORT.md L4229；differencing‑barrier.md L242–248；round94 proof.md L286–296）：存在 \(\gamma=\gamma(\delta)>0\) 使一致地

\[
\Bigl|\sum_{K_1\le\kappa_j\le K_0}\alpha_j\,\overline{t_j(g)}\,H_j(1/2)^2\,\mathfrak B_j(x)\,e^{-i\kappa_j\log x}\Bigr| \;\ll_{g,W,\varepsilon}\; x^{1/2}(\log X)^2X^{-\gamma+\varepsilon}\qquad(\sup_x).
\]

**约定澄清（N1，随稿携带；对 round94 各界无影响——它们全部使用绝对值）**：真实 \(e_{\mathrm{disc}}\) 的每项含 \(\Theta = \tfrac12\operatorname{Re}\{(\cdot)\}\) 是**实值**；(4.1) 的严格形式是 \(\Theta(\kappa_j)=H x^{-1/2}\,|\widetilde{\mathfrak B}_j(x)|\cos(\kappa_j\log x-\arg\widetilde{\mathfrak B}_j(x))(1+o(1))\)，其中 \(\widetilde{\mathfrak B}_j:=\tfrac12(1+i/\sinh\pi\kappa_j)\mathfrak W(\kappa_j)[\log x+2\psi(1)-2\psi(1/2+\kappa_j)]\) 为复振幅。round94 印刷的 (4.1) 把 \(\operatorname{Re}\) 放进 \(\mathfrak B_j\) 定义再乘 \(e^{-i\kappa_j\log x}\)，按字面读会与 \(\Theta\) 实值冲突——应为「复振幅 + 最后取实部」的简写。由此 ML‑B1′ 的**复化形式**（如上所写，\(|\cdot|\) 对复和）是 ML‑B 所迫目标的**充分**加强；**必要**形式是实部和 \(\sup_x|\operatorname{Re}\sum\cdots|\)。P242‑R 的归约对两种形式同样成立（实形式的对齐 witness 给余弦全对齐 = 幅度和；复形式同）。C‑5 的「必要且充分」按实部形式读则逐字成立；按复化形式读为「充分 + 归约必要」。本轮所有陈述对两种形式并立有效（差异不触及任何结论）。

---

## 3. New results

### T101‑P1（PROVED）：相位盲死缺口的精确命题（P242‑R 的自足重述；可独立检验）

**陈述**。设 \(R_\varphi\)（\(\varphi\in\mathbb R^{\mathbb N}\)）为逐形式相位旋转作用 \(t_j(n)\mapsto e^{i\varphi_j}t_j(n)\)。定义相位盲输入类 \(\mathbb I\) 为**任意**一组在一切 \(R_\varphi\) 下不变的语句；具名成员（本轮逐条重核，见证明 (a)）：

- 数据律 (2.1) (2.2) (2.4) (2.5) (2.6) (2.7) (2.8) (2.10) (2.11)；
- Motohashi 恒等式的谱项形状（(2.13) + round94 引理 A 全组）；
- round‑93 清查表全部已发表谱输入（表行 1–5、14：DI82b Thm 5/6/7、Drappeau Thm 2.1 / Thm 5.1 / Lem 4.9–4.10、Topacogullari Thm 4.3、Qi–Qiao 2608.29558）。

**注意 (2.3)/(2.9)（Hecke 关系）不在 𝕀 内**（锚 motohashi1994.txt L416–419：\(\sum\sigma_\nu(n)t_j(n)n^{-s}=\zeta(2s-\nu)^{-1}H_j(s)H_j(s-\nu)\)，左端随 \(R_\varphi\) 旋转、右端不动——与本轮 T101‑P2 的 \(H_j\) 鉴定互为表里）。则：

(i)（不变性）上述具名成员逐条 \(R_\varphi\)‑不变；
(ii)（归约）任何仅消费 𝕀 的 ML‑B1′ 证明同时对一切旋转族成立；取 \(\varphi_j:=\arg\Theta(\kappa_j;W_{x_0,H})-\arg t_j(g)\)（任意 \(x_0\in[X,2X]\)，\(\varphi_j\) 逐形式固定），旋转族在 \(x_0\) 的离散项逐项同相，故该证明必须给出**对齐幅度和**
\[
M(x_0,H,g):=g^{1/2}\sum_{\kappa_j\le K_0}\alpha_j|t_j(g)|\,H_j(1/2)^2\,|\Theta(\kappa_j;W_{x_0,H})| \;\ll\; H(\log X)^2X^{-\gamma+\varepsilon}
\]
对一切 \(x_0\) 一致；
(iii)（基线）由 (2.6) + (2.1)@n=1 + (2.2) + (4.1) 振幅：
\[
M \;\le\; g^{1/2}\Bigl[\sum\alpha_jH_j^4\Bigr]^{1/2}\Bigl[\sum\alpha_j|t_j(g)|^2|\Theta_j|^2\Bigr]^{1/2}
\;\ll_{g,W}\; d(g)^{1/2}g^{1/2}X^{3/2}H^{-1}(\log X)^{11}\|\widehat{\mathfrak W}\|_\infty C_W;
\]
(iv)（缺口）在 \(H=X^{1/2+\delta}\)：
\[
\frac{X^{3/2}H^{-1}(\log X)^{11}}{H X^{-\gamma}(\log X)^2} \;=\; X^{\,1/2-2\delta+\gamma}\,(\log X)^9,
\]
幂缺口 \(\iff\delta<\tfrac14+\gamma/2\)；δ=1/8、γ=1/16 时恰为 \(X^{5/16}\log^9\)（check_round101.py C2/C2'）。**已发表工具箱内没有任何输入缩短该缺口任何 \(X\)‑幂**（round‑93 清查的结构性结论）。

**证**。(a) 逐条：(2.1) 中 \(t_j(n)^2\) 在 \(R_\varphi\) 下不变（\(|e^{i\varphi_j}|=1\)）；(2.2)(2.5)(2.6)(2.7)(2.8)(2.10)(2.11) 不含 \(t_j(\cdot)\) 的相位或只含模长；(2.4) 不含 \(t_j\)；引理 A/(2.13) 是核变换陈述，不出现 \(t_j\)；DI 型 L² 筛是 \(|\cdot|^2\) 型，逐字不变；两点双线性配对 \(\sum_j\alpha_j\rho_j(m)\overline{\rho_j(n)}h(\kappa_j)\) 的相位成对消去 \(e^{i\varphi_j}e^{-i\varphi_j}=1\)（round94 P242‑R(i) 同款，本轮重核）。(b) 逻辑：前提集 𝕀 在 \(R_\varphi\) 下不变，故同一证明逐字适用于旋转族；对齐选择下 \(\overline{t_j(g)e^{i\varphi_j}}\,\Theta_j=|t_j(g)||\Theta_j|\)，旋转族离散项 \(=\ M(x_0,H,g)\)。(c) C‑S 逐步：第一因子 \(\ll K_0\log^{10}K_0\)（(2.6)）；第二因子 \(\le d(g)^{1/2}\max_{\kappa_j\le K_0}|\Theta_j|\cdot(\sum\alpha_j)^{1/2}\ll d(g)^{1/2}\,HX^{-1/2}\log(16X)\|\widehat{\mathfrak W}\|_\infty\,K_0\)（(2.1)@n=1 + (4.1)）；乘积 \(=d(g)^{1/2}g^{1/2}K_0^2HX^{-1/2}\log^{11}=d(g)^{1/2}g^{1/2}X^{3/2}H^{-1}\log^{11}\)（\(K_0^2HX^{-1/2}=X^{3/2}H^{-1}\) 精确；C14）。(d) 纯算术（C2–C4）。□

**限定**。P242‑R 的全部限定（方法类、非 Ω、伪≠真、逃逸路线 = 消费 (2.3)/(2.9)/(2.12) 完整等式的证明在归约之外）逐字继承（round94 L284）。

### T101‑P2（PROVED）：权重鉴定与折叠不可能——单公式对偶路线对 ML‑B1′ 不存在

**陈述**。

(i)（鉴定，锚定）**\(H_j(s)\) 是该 Maaß 形的 Hecke L‑函数**：\(H_j(s)=\sum_{n\ge1}t_j(n)n^{-s}\)（Re s > 1 绝对收敛，整函数延拓）。锚：motohashi1994.txt L402–405（"The Hecke L‑function H_j(s) attached to (ρ_j) is defined by …"，公式区 OCR 乱码但定义结构逐字可读；与 round94 转写 p.534–535 一致）及 L511–513（全纯款同形）。**后果**：\(H_j(1/2)^2\) 是逐形式的中心 L‑值数据——它**不是**（就已发表知识而言）任何单个光滑紧支 Kuznetsov 测试函数在真谱上的限制，也不存在把 \(\sum_j\alpha_j\overline{t_j(g)}H_j(1/2)^2\Theta(\kappa_j)\) 等同于单个 Kuznetsov 对偶形的恒等式。范围限定：**不断言不可能**——集合论上存在逐点插值 \(h\)（谱是可数集）；所断言的是：无已发表构造，且数据律只给 \(L^4\) 平均控制 ((2.6))，没有任何「带内 \(\kappa_j\mapsto H_j(1/2)^2\) 的点纲量」可用以合法化一个满足 Kuznetsov 正则性/增长条件的 \(h\)。
(ii)（中心消失，锚定）**\(H_j(1/2)=0\) 对一切 \(\varepsilon_j=-1\)（奇形式）**：函数方程的推论。锚：motohashi1994.txt L2178–2179（"we have used the fact that \(H_j(1/2)=0\) if \(\varepsilon_j=-1\) which is a consequence of the functional equation of \(H_j(s)\)"；公式区 OCR 乱码、陈述结构逐字）。后果：离散带和只在偶形式上跑；有效谱密度减半（无指数变化；C13）；与 (2.6) 相容（上界陈述）。
(iii)（实值性）\(e_{\mathrm{disc}}(x,H,g)\in\mathbb R\) **精确成立**：\(t_j(g)\in\mathbb R\)（Mot94 p.534，round94 转写）、\(H_j(1/2)\in\mathbb R\)（实 Dirichlet 级数的整延拓在实点取实值，Schwarz 反射）、\(\Theta\in\mathbb R\)（定义含 \(\tfrac12\operatorname{Re}\)、round94 转写 L23）、\(g^{1/2}\in\mathbb R\)、\(\alpha_j=|\rho_j(1)|^2(\cosh\pi\kappa_j)^{-1}\in\mathbb R_{\ge0}\)。结合 N1：ML‑B1′ 是 \(\theta=\log x\) 的**实三角型和** \(\sum_j\beta_j\cos(\kappa_j\theta-\varphi_j^{(0)})\)（\(\beta_j\) 带号）的 \(\sup_x\) 问题。
(iv)（路线后果）任务书设想的「在 Kuznetsov 对偶式中把测试函数换成 \(e^{-i\kappa\theta}\) 调制族」作用于 \(\sum_j\alpha_j\overline{t_j(g)}\,h(\kappa_j)\) 型**单 Kuznetsov 和**；由 (i)，ML‑B1′ 不是这种形状——调制族大筛**至多攻及模型门**（§3.6），真实门的唯一已知对偶是双 Kuznetsov 结构 = **ML‑C**（round94 §4.7 已断言「ML‑C 与 ML‑B1′ 是同一门」；本轮以 (i) 封死单公式捷径，使该断言从「未排除其他路线」升级为「单公式路线不存在（就已知工具）」）。

**证**。(i) 鉴定与实值性为逐字锚定 + Schwarz 反射一步（标准）；「无已知折叠」是 scoped 负存在陈述（依据 = round‑93 清查 + 本轮 §7 刷新查询，均为空）。(ii) 锚定陈述，无推导需求。(iii) 各因子逐一实值（如上），乘积实值。(iv) (i) 的直接重述。□

### T101‑P3（PROVED）：子凸性无效引理——死缺口不是 L‑值尺寸问题

**陈述**。设假设 **H‑SC(Δ)**（\(\Delta\in(0,1/2)\)）：\(|H_j(1/2)|\ll_\varepsilon\kappa_j^{1/2-\Delta+\varepsilon}\)（谱级子凸性；**当前最优 \(\Delta\) 的精确值是外部事实，本轮不断言（UNVERIFIED）——本引理对一切 \(\Delta\) 成立，故无需该值**）。则对一切 \(\Delta\in(0,1/2)\)：点纲子凸性对 T101‑P1(c) 基线的改进**至多是对数幂（\(X^{o(1)}\)），永远不可能是 \(X\)‑幂**。证明二分法：

- 带非空 \(\Rightarrow K_0\ge K_1\asymp\log X\)（C5）。比较两个上界：矩律给 \(\sum_{\kappa_j\le K_0}\alpha_j|H_j(1/2)|^4\le K_0^2(\log K_0)^{20}\)，点纲子凸给 \(\le K_0^{4-4\Delta+\varepsilon}\)。若 \(K_0\ge(\log X)^{20/(2-4\Delta)}\)，则 \(K_0^2(\log K_0)^{20}\le K_0^{4-4\Delta+\varepsilon}\)——矩律占优，C‑S 第一因子保持 \(K_0\log^{10}K_0\)，基线逐字不变；
- 若 \(K_0<(\log X)^{20/(2-4\Delta)}\)，则子凸性带来的第一因子改进 \(\le K_0^{2\Delta}\le(\log X)^{40\Delta/(2-4\Delta)}=(\log X)^{20\Delta/(1-2\Delta)}\)——纯对数幂（\(\Delta=1/6\) 时 \(\log^5\)；check C6）。

**推论**。即使假设 \(\Delta\to\tfrac12^-\)（中心值 Lindelöf 级 \(|H_j(1/2)|\ll\kappa_j^{\varepsilon}\)，远超已发表结果），第一因子 \(=[\sum\alpha_j\kappa_j^{4\varepsilon}]^{1/2}\approx K_0^{1+2\varepsilon}\) 仍 \(\asymp K_0\)（计数限制）：**基线是计数限制的，不是幅度限制的**。死缺口的本质是符号/相位问题，任何更强的绝对值界（子凸、Lindelöf 级）都不缩短它。**因此「以更强 L‑值界为输入」这条路被排除**——P242 说的两条真结构输入是穷尽的（就绝对值型输入而言）。

**证**。两个不等式的初等指数账（C6、C6'、C6''），带非空下限（C5）。□

### T101‑P4（PROVED）：Hecke 乘性入口清单与固定移位天花板（增益 \(O_g(1)\)，无 X‑幂）

**陈述**。记归一化 Hecke 特征值 \(\lambda_j(n):=t_j(n)/d(n)^{1/2}\)（乘性：\((m,n)=1\) 时 \(\lambda_j(m)\lambda_j(n)=\lambda_j(mn)\)；等价地 \(t_j\) 乘性）。在固定移位门 ML‑B1′ 内，Hecke 乘性只有三个入口，逐一核算后**任何入口的总增益天花板是常数 \(C(g)\)（对固定 g 与 X 无关），而所需增益是 \(X^{\gamma}\)（幂）**：

- **入口 E1（系数改写）**：把 \(\overline{t_j(g)}\) 按因子分解改写 \(t_j(g)=\prod_{p^a\|g}t_j(p^a)\)，或经两点关系拆 \(g=de\)、\((d,e)=1\) 得 \(\overline{t_j(g)}=\overline{t_j(d)}\,\overline{t_j(e)}\)，从而把线性谱和变成**两点型**谱和族 \(\{\sum_j\alpha_j\overline{t_j(d)}\,\overline{t_j(e)}\,H_j^2\Theta_j\}_{(d,e)}\)。两点迹恒等式的对偶侧携带 \(S(d,e;c)\)——**(d,e) 固定**；族大小 \(\le\tau(g)\)，对固定 \(g\) 是常数。三角形重构
  \(|\sum_j\alpha_j\overline{t_j(g)}h_j|\le\sum_{(d,e)}|\sum_j\alpha_j\overline{t_j(d)}\overline{t_j(e)}h_j|\)
  下，逐族一致的增益在重构中只以 \(\le\tau(g)=O_g(1)\) 倍进入：**天花板 \(C(g)\)，无 X‑幂**（C7）。
- **入口 E2（权重改写）**：Hecke 关系 (2.3) \(\sum\sigma_\nu(n)t_j(n)n^{-s}=\zeta(2s-\nu)^{-1}H_j(s)H_j(s-\nu)\)（锚 motohashi1994.txt L416–419）是**逐形式**的权重恒等式：它改写 \(H_j\)‑乘积为 \(\sigma_\nu\cdot t_j\) 的 Dirichlet 级数（或反向），**不产生任何跨 \(j\) 的相消**——它是 j‑wise 的代数改写，对线性谱和只提供 C‑S 级信息。
- **入口 E3（对偶侧）**：Kloosterman 和的乘性在**模 c** 上（扭乘性；锚 drappeau_full.txt L689："expressed by means of the Chinese remainder theorem (twisted multiplicativity) … for moduli c that are prime powers"），**不在固定变元 g 上**（\(S(1,g;c)\) 关于 g 非乘性；标准事实，标准教材级）。固定 \(g\) 处无入口。

**一句话版（任务书第 3 项的直接答案）**：\(\lambda_j(m)\lambda_j(n)\to\lambda_j(mn)\) 只能在「系数改写步」（E1）或「权重改写步」（E2）进入；两步都是 j‑wise 代数改写，唯一的跨 j 相消机制（迹公式 = Kloosterman 对偶；L² 筛 = 相位盲）都不是乘性；乘性约束作用于**族 \(\{t_j(g)\}_g\) 跨移位**，而固定移位门只消费族的一个成员——**约束跨成员不能绑定单成员，除非对成员平均；对移位平均恰是 P237/P240 禁止（对逐点目标）的运算**。

**证**。E1 的族大小与三角形（如上）；E2 逐形式性（(2.3) 形状锚定）；E3 锚定；合并（C7）。范围限定：本引理是「乘性作为输入 + 绝对值重构」类的天花板；乘性与**新的符号敏感输入联合使用**未被排除——该联合使用正是未被命名的东西（见 T101‑P6 的剩余对象）。□

### T101‑P5（PROVED）：相位位置定理——窗口相位 ∈ 𝕀；真正的相位敏感自由度在系数列

**陈述**。

(i)（相位 ∈ 𝕀）round94 引理 A（\(\Theta(\kappa;W_{x,H})\) 的相位表：首相位 \(-\kappa\log x\)、振幅支集 \([0,X/H]\)、次级相位仅 \(\arg\widehat{\mathfrak W}(\kappa H/X)\) 与 \(\arctan(1/\sinh\pi\kappa)\)）是**核形状陈述，不出现 \(t_j\)**：引理 A \(\in\mathbb I\)。**因此**：任何「保留窗口相位 \(e^{-i\kappa_j\log x}\)」的谱大筛，若其证明仅消费 𝕀，则被 T101‑P1(ii)（= P242‑R）逐字归约为幅度和估计——**保留窗口相位是必要的，但绝非充分的；任务书设想的工具若按字面构造（保留 \(e^{-i\kappa_j\log x}\) 的大筛不等式），不逃出 P242**。
(ii)（真正的自由度）对真族与旋转族 \(R_\varphi\)，窗口相位表**逐字相同**；两个族的差只在谱系数列 \((\alpha_j t_j(g)H_j(1/2)^2)_j\) 的相位/符号结构。故「相位敏感」必须落在系数级：可用输入恰是系数间的两条已知关系——两点迹恒等式（= Kloosterman 对偶，即 ML‑C）与 Hecke 乘性（T101‑P4 已核）。
(iii)（块分辨天花板）由 round94 引理 4.3（已锚）：邻本征值相位步 \(\Delta\kappa_j\log x\asymp(\log X)/\kappa_j\to0\)（对齐），块粒度宽 \(2\pi/\log X\ll K_0\)、块内本征值数 \(\asymp\kappa\cdot 2\pi/\log X\gg1\)（C8）。窗口相位（archimedean 结构）在**单本征值粒度**上零去相干、在**块粒度**上旋转总量 \(\gg1\) 圈：**archimedean 相位容量在块级 C‑S 处恰好用尽**——块内相消只能来自算术数据（系数列），不存在「单纯把窗口相位用足」的赢法。
(iv)（调制词典，模型门上可完全执行）在单 Kuznetsov 公式中取调制族 \(h_\theta(\kappa):=h(\kappa)e^{-i\kappa\theta}\)（光滑带限，合法性同 \(h\)）：
 - **对角项**：\(\delta_{mn}\cdot\mathfrak D(h_\theta)\)——archimedean 变换换成 \(h_\theta\) 的，幅值 \(|\mathfrak D(h_\theta)|\le\mathfrak D(|h|)\)：只变标量、无结构变化；
 - **连续/Eisenstein 项**：同上，绝对值账不变；
 - **非对角（Kloosterman）项**：\(\mathfrak K_{h_\theta}(c)=\int h(\kappa)e^{-i\kappa\theta}\,\mathbb J(4\pi\sqrt{mn}/c,\kappa)\,d\mu(\kappa)\)——窗口化 Fourier 变换；关键不等式
   \[
   |\mathfrak K_{h_\theta}(c)|\;\le\;\mathfrak K_{|h|}(c)\qquad(\text{一切 } \theta,c):
   \]
   **调制对对偶侧的一切绝对值账零效果**（单位模因子）。调制把振荡**转移**为 \(\theta\)‑方向振荡（\(\mathfrak K(c;\theta)\) 随 \(\theta\) 转）——这恰把门变形为「固定系数族对光滑 θ‑窗的符号涨落」问题（见 T101‑P6），而不创造任何新的绝对值估计。

**证**。(i) 引理 A 陈述不含 \(t_j\)（round94 §1 逐条）+ T101‑P1 归约。(ii) 概念重述（(i) + P242‑W 的差集三结构，round94 4.8）。(iii) round94 引理 4.3/引理 A‑5 + C8。(iv) 逐项代换 + 三角不等式（\( |\int f e^{-i\kappa\theta}d\mu|\le\int|f|d\mu\)）；对角/连续项形状按 Kuznetsov 公式标准结构——**精确形状/常数本轮不锚（journal/book‑only），作为假设包 Kuz‑Asm‑min 声明**（§5 A1；词典的定性结构不依赖常数）。□

### T101‑P6（PROVED，方法类）：缺口转移定理——相位敏感化后对角增益 = 非对角增益 = 0；剩余障碍的精确不等式形式

**陈述**。设 \(\mathbb I^+:=\mathbb I\cup\{\)两点迹恒等式（Motohashi Thm 3 的双 Kuznetsov 结构）、Hecke 乘性 (2.3)、实性/宇称结构（含中心消失 T101‑P2(ii)）、Weil 型界（drappeau_full.txt L689–706 Lemma 4.2 形状）\(\}\)——即 P242 所排除的全部真结构。则：

(i)（清查）今日已发表估计中，**没有**任何一条在窗尺度上相位敏感地消费 \(\mathbb I^+\)（round‑93 清查 + 2026‑12‑27 刷新，§7）。
(ii)（可达类）今日可实现的对 \(\mathbb I^+\) 的消费方式只有两类绝对值评估：
 - 谱侧：C‑S 基线（T101‑P1(c)）——缺口 \(X^{1/2-2\delta+\gamma}\log^9\)；子凸性不改变（T101‑P3）；
 - 对偶侧（经 ML‑C 形）：全局误差差分转移（P239）——可用 \(\sup_x\le 2E(3X)\approx X^{2/3+\varepsilon}\)，相对目标缺口 \(X^{1/6+\varepsilon-\delta+\gamma}\cdot(\log X)^2\)（δ=1/8、ε=1/50、γ=1/16 时指数 \(149/1200\)；C10；γ=0 时精确回收台账 C‑49 的 37/600）。
(iii)（主不等式）结合 T101‑P3（对角/尺寸侧增益 0）与 T101‑P5(iv)（调制对绝对值账零效果；对偶侧无可驻点衰减——共振长度 \(c_*=\Theta(\sqrt{g/x})<1\) 在求和域外，C9，形状常数 UNVERIFIED §5 A1）。写成任务书要求的**障碍不等式形式**：在可达类内，
\[
\text{所需符号增益} \;\ge\; X^{\,\min\{1/2-2\delta+\gamma,\;1/6+\varepsilon-\delta+\gamma\}}\times(\log\text{-账}),
\]
其中谱侧路线的 log‑账为 \((\log X)^9\)（目标侧再乘 \((\log X)^{-2}\)，即台账 C‑49 约定的「指数另加 \((\log X)^2\) 因子」），对偶侧路线的 log‑账同型。δ=1/8、ε=1/50、γ=1/16 处两路线缺口分别为 \(X^{5/16}\log^9\) 与指数 \(149/1200\) 另加 \((\log X)^2\) 因子——**谱侧主导**（\(5/16>149/1200\)；C11）——而已知工具可供给的增益是 \(O_g(1)=X^{0}\)（T101‑P4）。**对角增益（0）≤ 非对角增益（0）**：该障碍的精确形式即「**固定移位、窗尺度的系数族符号涨落**」：\(\sup_{\theta\in[\log X,\,\log X+\log 2]}\) 小于绝对值尺度需 \(X\)-幂级的符号相消，供给它的平均维度（平均 m、n、c、x、g）逐一被 P239/P240 对逐点目标的禁令或全局化（DI82a）占满——**无剩余平均维度**。
(iv)（限定，必须随稿）这是**方法类**陈述，非 Ω：伪 ≠ 真（round94 4.8 三结构差）；不主张真 \((\alpha_j,t_j(g),H_j(1/2))\) 或真 Kloosterman 族在任何窗达到绝对值尺度；「固定族符号涨落」对真数据完全开放——它既是 ML‑B1′ 失败情形下的新障碍结果候选，也是本方向唯一未试探的赢法。

**证**。(i) §7 记录；(ii) T101‑P1(c) + P239（锚 REPORT L4116、differencing‑barrier §2–5）+ C10；(iii) T101‑P3、P5、P4 合成 + C9/C11；对偶侧共振分析依赖 §5 A1 的 (K2)/(K3)（形状 UNVERIFIED；结论只需相斜率的对数尺度增长）。□

### 模型门的完全对偶化（T101‑P2(iv)/P5(iv) 的执行；条件结果，展示自相似结构）

**假设包 Kuz‑Asm‑min**（显式；常数 UNVERIFIED——Motohashi §3、DI82b、IK 教材章均为 journal/book‑only）：
- (K1) 带限光滑 \(h\) 的 Kuznetsov 公式：\(\sum_j\alpha_j\overline{t_j(g)}h(\kappa_j)+(\text{全纯})=\mathfrak D(h)+\sum_c\frac1c S(1,g;c)\,\mathfrak K_h(c)+\mathfrak E(h)\)（对角 + Kloosterman + Eisenstein）；
- (K2) \(|\mathfrak D(h)|+|\mathfrak E(h)|\ll K_0\,\mathrm{polylog}\)（相对目标 \(x^{1/2}\log^2\) 亚主项；用 \(|1/\zeta(1+2ir)|\ll\log\) 型界——Patel 锚已在盘 `tmp/round94/sources/patel-2405.04869-reciprocal-zeta.md`）；
- (K3) \(\mathfrak K_h(c)\) 的有效支集 \(c\le C_K\sqrt g\)（Bessel 核的 y<2 衰减；**X 无关**——结论只依赖「存在与 X 无关的截断」，常数与精确衰减率不依赖）。

则（条件定理）：模型门 \(\sup_\theta|\sum_{\mathrm{band}}\alpha_j\overline{t_j(g)}h(\kappa_j)e^{-i\kappa_j\theta}|\) **等价于**
\[
\sup_{\theta\in\text{窗}}\Bigl|\sum_{c\le C_K\sqrt g}\tfrac1c S(1,g;c)\,\mathfrak K_{h_\theta}(c)\Bigr|\ \ll\ x^{1/2}\text{-尺度},
\]
一个 **\(\asymp\sqrt g\) 个固定项**、无 X‑平均维度的符号涨落问题；其 Weil 绝对值评估给出与 C‑S 基线同阶（至多差 \(g\)‑幂与对数）的尺度——**一致性检查**：调制路线在绝对值层面恰好复现相位盲基线，无免费增益。该条件定理的价值：把「剩余问题」在干净的模型上定型为「固定 \((1,g)\) Kloosterman 族 × 光滑 θ‑窗的逐窗符号小性」——一个未被命名过的问题形态（round‑93 陷阱表确认无对应已发表对象）。

---

## 4. 对照 P242 两条必要输入的逐条核对（任务书第 3 项）

| P242 具名输入 | 本轮核算 | 结论 |
|---|---|---|
| **两点迹恒等式的相位敏感使用** | T101‑P2(iv)：单公式版本不存在（\(H_j\) 是 L‑值，不可折叠为 \(h(\kappa_j)\)）；可用版本 = 双 Kuznetsov = ML‑C 形 | 输入存在，但执行后把门转移为对偶侧固定族符号涨落（T101‑P6）——**未提供新绝对值尺度** |
| **Hecke 乘性** | T101‑P4：三入口全核（系数改写/权重改写/对偶侧无入口） | **天花板 \(O_g(1)\)，无 X‑幂**；单独使用死 |
| 死缺口回归点 | 未使用的那部分 = 两点迹的**符号内容**（绝对值用法是相位盲的）；P242‑W 的差集三结构（两点迹/乘性/实符号）中，本轮证明实符号结构（中心消失 + 实值性）已入 \(\mathbb I^+\) 但只提供密度折半（无指数增益）——**剩余回归点 = 符号结构对逐窗 sup 的供给**，它正是 T101‑P6 命名的开放对象 | — |

---

## 5. Obstructions（本轮新增/精化的墙）

1. **O‑101‑a（概念墙，PROVED）**：窗口相位 ∈ 𝕀（T101‑P5(i)）——「保留 \(e^{-i\kappa_j\log x}\)」不构成逃出 P242 的路线；相位敏感必须落在系数列。**这修正了本工具方向的字面预设**（任务书原语：「构造保留窗口振荡相位 \(e^{-i\kappa_j\log x}\) 的谱大筛不等式」——按字面执行则 T101‑P1(ii) 适用，工具无效）。
2. **O‑101‑b（尺寸墙无效，PROVED）**：一切更强的绝对值型 L‑值界（子凸 H‑SC(Δ)、甚至 Lindelöf 级）对死缺口零效果（T101‑P3）——基线是计数限制。
3. **O‑101‑c（乘性墙，PROVED）**：固定移位门内 Hecke 乘性增益天花板 \(O_g(1)\)（T101‑P4）。
4. **O‑101‑d（调制墙，PROVED/条件）**：\(e^{-i\kappa\theta}\) 调制是对偶侧的绝对值等距（T101‑P5(iv)）；对偶侧无可驻点结构（共振长度出域，条件于 A1 形状）——无 archimedean 自局域。
5. **O‑101‑e（锚定墙，UNVERIFIED 债）**：Kuznetsov 变换对的精确核形状/归一化常数（Motohashi §3、DI82b、IK ch. 14–16 均 journal/book‑only）本轮未锚——Kuz‑Asm‑min 的 (K2)(K3) 常数全部显式假设。**在盘候选下一轮可锚**：drappeau_full.txt L1237–1258（Lem 4.9/4.10 区）、topac_1605_full.html §4、bf_full.html。
6. **O‑101‑f（真墙，开放）**：剩余的唯一未试探对象——固定移位、窗尺度、系数族符号涨落（T101‑P6(iii)）。它对真数据开放；对伪数据已被 P242‑W 封死。

---

## 6. Next steps

1. **N1（最高优先，纯读文献）**：读 Motohashi §3（PDF pp. ≈543–556，即 (3.26)–(3.32) 区域）提取 \(H_j(s)\) 的构造来源与其函数方程用法——决定 (a) \(H_j(1/2)\) 是否有任何超出 (2.5) 的带内点纲量信息（若有一点，T101‑P3 的「计数限制」论证需重审），(b) 双 Kuznetsov 结构的精确形状，使 T101‑P6 的对偶侧核账从条件升无条件。
2. **N2（锚定）**：用 drappeau_full.txt §4（L1237–1258）/topac/bf 在盘全文锚定 Kuznetsov 变换对与 Weil 形状的精确常数，落 Kuz‑Asm‑min → Kuz‑Asm‑full。
3. **N3（新障碍结果候选）**：把「固定移位窗尺度符号涨落」形式化为独立命题：或构造**真** Kloosterman/谱数据的共振 witness（Ω‑方向，将否证 ML‑B1′——全新障碍），或证明深符号小性（即 ML‑B1′ 本体）。注意 round‑92/94 的 witness 是抽象类内的；N3 要求第一个**算术化** witness——这是该项目从未做过、且是 TPC 主通道上未开垦的一整块。
4. **N4（一致性接口）**：把 N1 的 \(H_j\) 构造信息回填 C‑5 的「必要且充分」条款（本轮 N1 澄清：复化 = 充分、实部 = 必要；见 §2 N1）。
5. **N5（联动定价）**：P239(v) 已无条件给出 δ > 1/6+ε 的逐点渐近（\(H\gtrsim X^{2/3+\varepsilon}\)）；ML‑B1′ 的边际目标域 = \(\delta\in(0,1/6+\varepsilon)\)（短窗）。任何未来全局误差改进（\(X^{2/3+\varepsilon}\to\)）都按 P239(v) 自动缩窄该域——ML‑B1′ 与全局误差改进的边际交换率值得下一轮定价（不改变本轮结论）。

---

## 7. 对孪生素数猜想的作用

**该工具（相位敏感固定移位谱大筛）若建成，TPC 路径上变为可证的具体陈述**：

- 直接陈述：**ML‑A（P228 恢复形；REPORT.md L4105 的撤回陈述在 \(\gamma(\delta)>0\) 误差下的全面恢复）**——对每个固定 \(g\ge1\)、一切 \(x\in[X,2X]\)、\(H\in[X^{1/2+\delta},X]\) 的逐点二元加性除子渐近
  \(\sum_{x<n\le x+H}d_2(n)d_2(n+g)=\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2+O_{g,\delta}(H(\log X)^2X^{-\gamma})\)。
- 边际内容（诚实核算）：δ > 1/6+ε 段已被 P239(v)+DI82a 无条件覆盖；ML‑B1′ 的净增量 = **短窗段 \(\delta\in(0,1/6+\varepsilon)\)** 的固定移位逐点渐近——恰是 P237（双重平均）与 P239（差分转移）双双不可达的区间，即「打破 PSW 双重平均限制」的精确含义。
- TPC 本身**不因此可证**：\(d_2\) 相关是无符号模型问题，μ(n)μ(n+2) 通道所需的符号敏感检测代数与奇偶屏障在 \(d_2\) 与 \(\mu\) 之间仍然成立（见 parity 系列论文；本轮不触碰）。其 TPC 价值是**结构与基础设施**：窗尺度谱色散是任何未来 Möbius‑相关谱攻击的模板（unary 先例 = Ivić–Zhai；binary 无 Voronoi 替代展开，必经此门——round‑93 §7 已论证），且 ML‑B 若失败、N3 方向的算术化 witness 落地，则得到新的障碍定理，同样推进 TPC 的证伪面侦察。

---

## 8. Self-verdict

**OBSTRUCTION‑CONFIRMED** —— 相位敏感的固定移位谱大筛，在今日可实现形态（窗口相位保留 + 𝕀⁺ 结构输入 + 绝对值评估）下被证不能缩短死缺口：对角增益 = 0（T101‑P3）、非对角增益 = 0（T101‑P5/P6）、Hecke 乘性天花板 \(O_g(1)\)（T101‑P4）；障碍被精化为「固定移位窗尺度系数族符号涨落」这一具名开放对象，并交付 2 项新锚定（\(H_j\)=Hecke L‑函数、中心消失）与 1 项概念修正（窗口相位 ∈ 𝕀）。

---

## 9. 外部引用与核验记录（全部逐条按外部引用门）

**在盘逐字锚（本轮引用的行号）**
- motohashi1994.txt L402–405（H_j 定义）、L416–419（(2.3)）、L511–513（全纯 H 定义）、L534 区域（(2.5)）、L548（(2.11) 经 DI (1.28)）、L2178–2179（中心消失）。公式区 OCR 乱码均已标注；定义/陈述结构可读。
- motohashi‑1994‑exact‑shapes.md（round94 目视转写）L10–23（Thm 3）、L49–57（数据律）、L53（α_j 定义）。
- drappeau_full.txt L689–706（Lemma 4.2：\(S_{\mathfrak a}(m,n;c)\ll(m,n,c)^{1/2}\tau(c)^{O(1)}(cq_0)^{1/2}\)——扭乘性 + Weil；q₀=1 时给出本轮使用的形状；**注意**：该形状不含显式 \((mn)^{1/2}\) 因子，与经典 Weil 记忆形的常数安放属**约定问题，UNVERIFIED**——对固定 g 的 X‑标度结论无影响，本轮账目把 \(g^{1/2}\) 安放留为约定参数）、L381–430（Thm 2.1）、L1237–1258（Lem 4.9/4.10）、L342（Weil/DI82b 语境）。
- ROUND93‑window‑scale‑tool‑inventory.md L1/L10/L18/L25–40/L62/L67/L105。
- round94/proof.md L212/L228–236/L238–252/L264–284/L286–296/L298–314；round94/sources/motohashi‑1994‑exact‑shapes.md。
- REPORT.md L4105/L4113–L4120/L4229/L4450。

**本轮 live 核验（2026‑12‑27，arXiv API，小 XML）**
- 2503.02962v1：标题/作者/摘要逐字 = P237 的刻画（"almost all x and almost all h"；\(H_1\ge(\log x)^{\Phi(x)}\)、\((\log x)^{1000k\log k}\le H_2\le H_1^{1-\varepsilon}\)——k=l=2 时与台账 \(2000\log2\) 吻合）。
- 刷新查询 1：`all:"spectral large sieve" AND all:"additive divisor"` → **0 条**；查询 2：`abs:"Kloosterman" AND abs:"fixed shift"` → **1 条** = arXiv:2612.25640v1（2026‑12‑15，H. Ebadi，"On the Proof of the Twin Prime Conjecture"；摘要为 Chen 筛架构主张——**与窗尺度谱估计无关，登记不分类**）。

**UNVERIFIED 清单（显式假设）**
- A1（Kuz‑Asm‑min）：(K1) 公式存在性/形状、(K2) 对角+连续亚主项常数、(K3) 变换支集常数与衰减率；对偶核相斜率 \(s(c)\) 的对数尺度增长。
- A2（H‑SC(Δ)）：谱级子凸性假设——当前最优 Δ 未断言（T101‑P3 对 Δ 无依赖）。
- Weil 形状的 \((mn)^{1/2}\) 安放约定（见 drappeau Lemma 4.2 注）。
- 任务书给定数字的核实状态：\(X^{1/2-2\delta+\gamma}\) 死缺口（= ledger P242 ✓ 仓库逐行）、P228 恢复门/P237 双重平均（✓ 仓库 + live）、Motohashi 1994 Thm 3（✓ 在盘 PDF 目视转写）、δ=1/8 γ=1/16 的 \(X^{5/16}\log^9\)（✓ 仓库 + 本轮脚本 C2）。

**脚本**：`tmp/round101/check_round101.py`——22/22 PASS（Fraction/整数；含两处对手工 slips 的自动拦截：C5 整数幂方向、指数 3/8 化）。
