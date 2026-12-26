# 轮报 #98：**Problem 2.5 闭合 YES**——P244 核显式超多项式衰减解 **P246** + 平方自由检测器推论 **P247** + Wiener 零 jet/Abel 残余闭合 **P248** + 解集结构 **P249**（均已证）；round-96 Abel 残余关闭并附勘误

**日期**：2026-12-27（Prover/Referee 工作稿为 2026-12-26；Writer 本日落稿）。**执行**：Prover（纯理论轮）+ 独立 Referee（fresh context 盲审；裁定 **ACCEPT WITH CORRECTIONS**）+ Writer（应用全部更正后落稿入库）。**攻击设计（用户指令链 = Problem 2.5 定向攻击 #96→#98）**：接续 #96 被否决的「闭合 NO」尝试，orchestrator 给出四条 lead（A 泛函形式 / B 对偶零化子 / C Wiener 边界-jet / D Newton–二项式基），Prover 走**显式构造**路线闭合 #96 新登记的开放问题「核可否构造真解」。
**裁决**：**ACCEPT WITH CORRECTIONS（headline 存活）**——层级论文 Problem 2.5（(2.3) = round42 §2.3(b)）**闭合，答案 YES**：显式、逐项有理、超多项式衰减解由 **P244 核 + 两行精确代数（divide-by-k 矩平移）**给出。Referee 独立复推全链 + 脚本复跑逐字节一致（**24/24 PASS**）；要求的更正全部非承重（一处假显示句 C-1、一处非逐字引文 C-2、两处 cosmetic C-3/C-4、一处未设防的衰减率括注 C-5），均已在落稿前应用。**台账新增 P246–P249（均已证，计数 282 → 286；已证 217 → 221）**。

## Stage 1：headline——显式解与机制（P246，已证）

> **P246（Problem 2.5 的显式解；已证）**：取 $R(w)=\exp\bigl(1-(1-w)^{-1/2}\bigr)=\sum_{k\ge0}r_kw^k$（$r_k$ 为**精确有理数**；$r_1=-\tfrac12,\ r_2=-\tfrac14,\ r_3=-\tfrac{7}{48},\ r_4=-\tfrac{35}{384}$），令
> $$a_k:=-\frac{r_k}{k}=-\,e\,\frac{q_k}{k}\in\mathbb Q\qquad(k\ge1),$$
> 其中 $q_k=[w^k]\,Q(w)$、$Q(w)=\exp\bigl(-(1-w)^{-1/2}\bigr)$ 为 **P244 核函数**（$q_0=e^{-1}$）、$r=e\,q$。则 $\sum_k|a_k|k^R<\infty$ 对一切 $R\ge0$（超多项式衰减；且 $\limsup_k|a_k|^{1/k}=1$——恰为 Prop 2.4 强制的 subexponential 下限），每个矩级数**绝对收敛**，且
> $$\sum_{k\ge1}a_kk^{\,n}=\delta_{n,1}\qquad(\text{一切 } n\ge1)。$$
> 前四个值：$a_1=\tfrac12,\ a_2=\tfrac18,\ a_3=\tfrac{7}{144},\ a_4=\tfrac{35}{1536}$。等价形式：$D(s)=\sum_ka_kk^{-s}$ 全整、$D(-1)=1$、$D(-n)=0\ (n\ge2)$。

**机制（引理 98.1 + P244，两行）**：系数除以 $k$ 把矩序列**下移一位**（$\sum_ka_kk^n=\sum_kc_kk^{n-1}$）。P244 核元素 $c=(q_k)_{k\ge1}$ 的一切 $n\ge1$ 矩为零、且**和不为零**：$\sum_{k\ge1}c_k=\sum_{k\ge0}q_k-q_0=0-e^{-1}=-e^{-1}$。故 $a=-e\cdot c/k$ 的矩剖面为 $(-e)\cdot(-e^{-1})\cdot\delta_{n,1}=\delta_{n,1}$。**边界输入 $\sum_{k\ge0}q_k=Q(1)=0$ 的合法化是纯 M-test 连续性路线**（$q\in s$ ⟹ $\sum q_kw^k$ 于 $|w|\le1$ 一致收敛 ⟹ 和在闭圆盘连续 ⟹ 和 = 径向极限 = 0）——**无 Abel 求和、无解析延拓、无半平面唯一性**；#96 的死因（约束与有界域分居两侧）在本轮**不存在**：一切矩级数在正指标处经典绝对收敛。辅助锐化（引理 98.0）：一切 $n\ge1$ 矩经典收敛**自动**强制 $(a_k)\in s$——(2.3) 的两个条件本就重合。
**截断族的和解**：#96 的截断 $a_k^{(N)}=(-1)^{k+1}\binom Nk/k$ 恰是本构造的**有限模型**（$c^{(N)}=(-1)^{k+1}\binom Nk$ 是离散差分核：矩 $1..N-1$ 全零、顶矩 $(-1)^{N+1}N!\ne0$，故 $a^{(N)}$ 在 $n=N+1$ 失败）。平坦无限核**没有顶矩**，同一构造于是精确成立；P245 逃逸律（关于截断**族**）原样不动——「真解不是截断族的极限」。

## Stage 2：检测器推论与范围（P247，已证）

> **P247（平方自由检测器推论；已证——范围句强制）**：平方自由 $n$ 上 $d_k(n)=k^{\Omega(n)}$（有序分解），故 $f(n):=\sum_{k\ge1}a_kd_k(n)$ 对每个平方自由 $n$ 绝对收敛（$\sum_k|a_k|k^{\Omega(n)}<\infty$，$\Omega(n)$ 为固定整数），且
> $$f(n)=\sum_ka_kk^{\Omega(n)}=g(\Omega(n))=\delta_{\Omega(n),1}=\mathbf 1_{\{n\text{ 素数}\}}\qquad(\text{平方自由 } n\ge2)。$$

**范围（每处引用必带）**：**仅平方自由整数**、**逐点恒等式**、系数绝对收敛——**不是**全体整数上的素性检测器、**不是**新解析工具、**无**多项式时间/计算性主张（求值需全部 $k$）、**无筛法内容**；round-42 **Prop 2.4（指数衰减不可能）原命题不动**——解恰为 subexponential（$\limsup|a_k|^{1/k}=1$，由 Prop 2.4 的下限 + $C_Nk^{-N}\ \forall N$ 的上限合成），该命题作为「指数衰减不可能」的陈述原样成立，仅在范围上被本轮 subexponential 解**超越**（superseded in scope）。

## Stage 3：Wiener 零 jet 存在 + Abel 残余闭合 + round-96 勘误（P248，已证）

> **P248（Wiener 零 jet 函数 + Abel 残余闭合；已证）**：$Q\in$ Wiener 代数（$q\in s\subset\ell^1$，M-test）且在 $w=1$ 处**全部边界 Abel jet 为零**（jets⇄Abel jets⇄moments 的 Stirling 词典，引理 98.5：三组坐标经三角形 Stirling 矩阵互相确定）。解的 $G(w)=\sum_{k\ge1}a_kw^k=\int_0^w\frac{1-R(t)}{t}dt$ 属 Wiener 代数、$C^\infty$ 于闭圆盘、在 $w=1$ 的完整边界 jet **恰为 $\lambda+\Log w$ 的 jet**（$G^{(m)}(1)=(-1)^{m+1}(m-1)!$，$G(1)=\lambda=\int_0^1\frac{1-R(t)}t dt>0$）。故 **round-96 的 Abel 可求和变体残余关闭：YES**（同一解 $a\in s$ 在 $[0,1]$ 收敛且两种形式同时满足）。
> **附 round-96 勘误**：其 sharpened-residue 段的「任何此类序列必有 $\sum_k|a_k|=\infty$——否则经 Abel 定理恢复经典收敛后 Theorem A 适用」**被撤回**：该推断用的是 Abel 定理的**逆**（Abel 可求和 ⟹ 收敛），此逆**不存在**（「Converses to a theorem like Abel's are called Tauberian theorems: There is no exact converse…」——逐字抓取锚 `tmp/round98/sources/abel-summability.md`）；且该断言**事实上为假**——P246 的解就在 ℓ¹（甚至 $s$）中、矩级数全部绝对收敛、Abel jet 同时全部正确。勘误已以 ROUND98 标注块落入 `tmp/round96/proof.md`（第二份未标注副本处；第一份副本本就无此句，亦加指针注记）。

**Lead C(iii) 前提更正**：orchestrator 预设「查 $Q\notin$ Wiener；若 $Q\notin$ 则核不给 Wiener 零 jet 函数」——**反向解决**：$q\in\ell^1$ 本就是 P244(ii) 的内容，$Q$ **是** Wiener 函数，核**确实**给出零 jet 函数；Wiener 问题从不难于 ℓ¹ 问题——由词典它们是同一问题，且对目标 $\delta_{n,1}$ 两者都已闭合。本轮 Wiener 代数**仅作术语**（唯一承重性质是 M-test bedrock）；抓取门按 live-fetch 诚实记录（Wikipedia/TLS 失败 → 三个 arXiv 定义性引文；其中 1310.3496 的引文尾部 post-audit 更正为逐字的「so-called Gevrey norms」——原记录的拼接尾部非逐字，更正注记已入源文件）。

## Stage 4：解集结构（P249，已证）

> **P249（解集结构；已证）**：解集 $\mathrm{Sol}=\{a\in s:\ T(a)=\delta_{n,1}\ \forall n\ge1\}$ 是**仿射空间** $a^0+\ker T_{n\ge1}$（线性）；**每个 $\lambda\in\mathbb C$ 可实现为某解的 $\sum_ka_k$**（$\lambda$ 是 (2.3) 不约束的 $n=0$ 矩；核元素和域为 $\mathbb C$，因 $c$ 之和 $=-e^{-1}\ne0$ 可任意缩放）；**平移轨道** $\{w^jQ\}_{j\ge0}$ 的系数全部落在**全**（$n\ge0$）核 $\ker_0$（二项式定理 + P244 在每个 $i\ge0$ 的零矩）；「去常数项」映射给出**强制填零双射** $\ker_{n\ge0}\cong\ker_{n\ge1}$（填 $\hat c_0=-\sum_{k\ge1}c_k$；单射因 $(t,0,\dots)\in\ker_0$ 强制 $t=0$；注意双射不保和）；**连续统解族** $a^{(\alpha)}_k=-e\,q^{(\alpha)}_k/k$（$Q_\alpha=\exp(-(1-w)^{-\alpha})$，$\alpha\in(0,1)$），且 **$a^{(\alpha)}_1=\alpha$ 精确**（$q^{(\alpha)}_1=-\alpha e^{-1}$）；$\alpha\ge1$ 时构造失效（$\alpha=1$：$|Q_1|=e^{-1/2}$ 无衰减且边界函数不连续 ⟹ $q^{(1)}\notin\ell^1$；$\alpha>1$：圆弧上 $\operatorname{Re}(1-e^{i\theta})^{-\alpha}<0$）。
> 附带精确公式（Lead D 交付）：任意解的二项式矩 $c_j=(-1)^j(\lambda-H_j)$（$j\ge0$，$H_j$ 调和数）。

**核与平移轨道的分离**：$\ker_{n\ge1}\setminus\ker_0\ni c=(q_k)_{k\ge1}$（和 $=-e^{-1}$）——#96 的自由参数 $\lambda$ 的来源即「/k-平移用哪个核元素的和」。

## Stage 5：独立 Referee 审计（ACCEPT WITH CORRECTIONS；验证面清单）

Referee（fresh context）从盘面 + 自行推导/抓取验证：**脚本复跑逐字节一致（CRLF 剥除后），24 PASS / 0 FAIL，全 Fraction 零浮点**；**解析链独立复推**（边界求值的精确路线逐行核对——分支、切向平坦性 $\operatorname{Re}X(\theta)\ge2^{-1/2}|\theta|^{-1/2}$、$N$ 次分部积分边界项全零、M-test 连续性；无符号/指标混淆）；**$r_k/a_k$ 的两条独立机器重算路线**（exp-截断 $K=45$ 与 ODE 系数递推，互相一致且与 Remark 98.3b 的 8 项逐项吻合——合计三条独立验证路线）；$P_n$ 递推来源核实（$w\partial_w=P_1(x)\partial_x$、$P_1=(x^3-x)/2$ 有理恒等式）；$\psi_j$ 全部 $j<44$ 精确对拍；$\alpha$ 族抽查（$\alpha=\tfrac13,\tfrac14$ 的 $a_1$ 精确）；$\lambda$-自由有限模型核对；**24/24 项内容与声称一致**。一致性清扫：P245 和解（截断 = 有限核平移模型）、Theorem A′ 不受触碰、Prop 2.4 强制的 subexponentiality 恰被满足、引理 98.0 是 Step-1/P245(vii) 的锐化、P232/P233/P236–P240 等行主题不相交、P228（撤回态）与 P241（开放）均与本轮无关。**台账定位**：最高已用编号 P245 ⟹ P246–P249 分配如上（orchestrator 指令）。

**更正清单（全部非承重，落稿前已应用）**：
- **C-1**（proof.md Remark 98.3b 假显示句）：「cutoff 39 的部分和已在 $\approx1.1\cdot10^{-2}$ 之内」对 $n\ge2$ 为假（精确复核：$|S_{39}(1)-1|=1.14\cdot10^{-2}$、$S_{39}(2)\approx0.364$、$S_{39}(3)\approx72.5$、$S_{39}(4)\approx2315$）——已改为仅 $n=1$ 的表述 + 高矩部分和的如实数字 + Writer 复核注记；
- **C-2**（sources/wiener-algebra.md）：1310.3496 引文尾部改为逐字的「so-called Gevrey norms」（原「s[tandard iterative schemes]」拼接非逐字；承重的定义部分全程逐字），更正注记入源文件，summary 第 9 条同步；
- **C-3**（sources/abel-summability.md）：形式陈述补回遗漏的「with radius of convergence 1」从句（cosmetic）；
- **C-4**：raw XML 路径改注为 `tmp/round98/raw/raw-arxiv-wiener-search.xml`；
- **C-5**（proof.md Cor 98.3g）：未设防的「衰减如 $e^{-\Theta(\sqrt k)}$」括注改为「超多项式（已证 $C_Nk^{-N}\ \forall N$）；精确渐近（推测 $\sqrt k$ 量级）开放——§5 OPEN 3」。

**round-96 勘误确认**：假句存在于 `tmp/round96/proof.md` ≈700–709（第二份未标注副本）；第一份（≈668–683）本就无此句。两处均已加 ROUND98 标注块（标注不重写）。

## Stage 6：源记录（round-98 抓取门）

- `sources/abel-summability.md`：Abel 定理（可求和形式）+「无精确逆（Tauberian）」逐字引文（Wikipedia；URL + 日期）——**仅**用于 P248 的 round-96 勘误，不承重于主定理。
- `sources/wiener-algebra.md`：Wiener 代数术语记录 + 抓取状态（诚实日志：Wikipedia/curl TLS 失败 → 三个 arXiv v1 定义性引文；1310.3496 尾部 post-audit 更正注记）。**承重内容：无**（M-test bedrock 足够）。
- 盘面锚（P244/P245、Prop 3d.1/3d.2、3c.1）：已验证记录，引用不重抓。raw 附件在 `tmp/round98/raw/`。

## Stage 7：限定（每处稿件必带）

1. **检测器仅平方自由、逐点**：$f(n)=\mathbf 1_{\{n\text{ 素数}\}}$ 只在平方自由 $n\ge2$ 上成立；不是全整数检测器、无计算性主张、无筛法内容。
2. **round-42 Prop 2.4 原命题不动**：作为「指数衰减不可能」的陈述原样成立；仅在范围上被 subexponential 解超越——「指数 NO、超多项式 YES」。
3. **P228 撤回态不动**（原证失效 ROUND88、由 P236 更正）；**P241 开放态不动**（ML-B；P241.1 已由 P243 部分回填、余 ML-B1′）——本轮均不触碰。
4. **零孪生内容**：本轮只碰除子矩层级；不证明也不证伪任何孪生素数陈述、不改进任何 $H_1$ 上界。
5. **数值数字不是收敛证明**：收敛本身是引理 98.2(3)（解析）；脚本第 4 节的部分和仅作显示（全 Fraction），经 C-1 更正后的表述如实区分「第一矩已近极限」与「高矩部分和仍远离（已证的）极限」。
6. **本轮为全 ACCEPT 落地**（非 #96 式轮内否决）：headline 进入台账（P246–P249 已证），层级论文 §2 加**闭合附记**（round-98 closure postscript），§2.5 状态行改 closed-YES。

## Stage 8：下一轮接口（#99+）

1. **核的结构**：$\ker T_{n\ge1}$（等价地 $\ker_{n\ge0}$，经强制填零双射）是否为 $Q$ 的平移轨道的（闭）线性张？——#96 接口 #2 的精化。
2. **一般满射性**：$T:s\to\mathbb C^{\mathbb N}$ 是否满（每个目标矩序列，不只 $\delta_{n,1}$）？等价于 $T(s)$ 在乘积拓扑下是否闭（Lead B 要的精确拓扑归宿）。
3. **$r_k$ 的精确渐近**：目前只录得 $|r_k|\le C_Nk^{-N}\ \forall N$；推测 $\Theta(k^{-3/4}e^{-2\sqrt k})$ 量级（Stirling/鞍点型）——未证。
4. **$\lambda$ 的闭式**（若有）：$\lambda=\int_0^1(1-R(t))dt/t>0$，积分/级数是精确规格。
5. **检测器计算后果**：本轮不主张任何；求值代价与 $a_k$ 渐近挂钩（接口 3）。

## Stage 9：入库清单

- Prover 稿：`tmp/round98/proof.md`（C-1/C-5 已应用，含更正注记）+ `summary.md`（post-audit 状态）。
- 独立 Referee 审计：`tmp/round98/audit.md`（ACCEPT WITH CORRECTIONS 全案 + C-1..C-5 精确替换行 + round-96 勘误措辞）。
- 机械核验：`tmp/round98/verify_round98.py` + `verification-output.txt`（python -I，仅 Fraction，八节 24 PASS；Referee 复跑逐字节一致）。
- 锚点记录：`tmp/round98/sources/`（abel-summability / wiener-algebra；C-2/C-3 更正注记已入）；raw 附件在 `tmp/round98/raw/`（本轮不随 commit 入库，路径已在记录中留痕）。
- 勘误：`tmp/round96/proof.md` 两处 ROUND98 标注块（第二副本撤回句 + 第一副本指针注记）。
- 台账：REPORT.md §9.1 新增 **P246、P247、P248、P249** 四行（计数 282 → **286**：§0、§9 导语、§9.1 标题同步；已证 217 → **221**）。
- 论文：`docs/papers/detector-resolution-hierarchy.md` §2 末加**日期闭合附记（round-98 closure postscript, 2026-12-27）**（诚实弧线：#96 NO-闭合被否决 → #98 显式 YES 构造经验证）；§2.5 状态行 + Problem 2.5 标题改 closed-YES（带显式 $a_k$ 与 P244 依赖）；Abstract/Status 行更新；Prop 2.4 加范围注记；References 增 [W98]/[A98]。
- README：#98 bullet（YES 叙事）+ 文档表行 + 计数（282 → 286；已证 217 → 221）。
- 覆盖图：`docs/LEDGER-COVERAGE-MAP.md` detector 行更新（#98 闭合事件注记）。
