# 轮报 #91：全阶平均奇异级数常数的闭式——PSW (4.22) = Walsh 归一化 ÷ ΓΓ（P238）+ 7/3→5/3 勘误清扫

**日期**：2026-12-26　**执行**：Prover（round 90 稿）+ 独立 Referee（裁定 **ACCEPT WITH CORRECTIONS**，修正全部为文档级）+ Writer（落稿入库）
**定位**：不是新突破，也不证明孪生。本轮把 round-89 导入的 PSW 平均渐近的**常数部分**从「k=ℓ=2 专项识别」推到**全阶闭式**：对一切固定 k,ℓ≥2、h≥1，PSW (4.22) 的平均奇异级数常数（以 round-89 修正后的系数计算）闭式求值为
\[
c_{h,k,\ell} \;=\; \frac{\mathfrak S_{k,\ell}(h)}{\Gamma(k)\Gamma(\ell)},\qquad
\mathfrak S_{k,\ell}(h)=\prod_p\Bigl(1-\frac1p\Bigr)^{k+\ell-2} I_{p,h},\qquad
I_{p,h}=\int_{\mathbb Z_p} d_k\bigl(p^{v_p(u)}\bigr)\,d_\ell\bigl(p^{v_p(u+h)}\bigr)\,du,
\]
**逐项等于同行评审的 MRT-II Theorem 1.1(i) 的显式常数 \(C_{k,\ell,h}\) 与 MRT-I (11) 预测的前导系数**。量词是**平均量词**（PSW Thm 1.2 与 MRT-II Thm 1.1(i) 都是平均定理）；无任何逐点 in x 或固定 h 的主张；P228 保持撤回。编号说明：docs/ 中的 #90 已被并行抢救轮 `docs/ROUND90-detector-delta-distillation.md` 占用，本轮为 **#91**。

## Stage 1：命题（P238，台账形式）

> **P238（PSW 平均移位除子常数的全阶闭式）**。设 k, ℓ ≥ 2、h ≥ 1 固定，d_r 为 r 重除子函数，Γ(r) = (r−1)!。令
> \(A_k(q) := \sum_{q_0q_1=q} \mu(q_1)\, a_{k,q_0,q_1}/(q_0\varphi(q_1))\)，其中 \(a_{k,q_0,q_1}\) 是 PSW 残差定义 \(P_{k,q_0,q_1}(x)=\operatorname{Res}_{s=1}x^sF_{k,q_0,q_1}(s)/s\) 的前导系数（即 (4.18) **修正版**；见 Stage 2①）。则 PSW 的 (4.22) 闭式求值为
>
> \[
> c_{h,k,\ell}=\frac{\mathfrak S_{k,\ell}(h)}{\Gamma(k)\Gamma(\ell)},\qquad
> \mathfrak S_{k,\ell}(h):=\prod_p\Bigl(1-\frac1p\Bigr)^{k+\ell-2}I_{p,h},
> \]
>
> 即 **逐项等于 MRT-II Theorem 1.1(i) 的显式常数 \(C_{k,\ell,h}:=\Gamma(k)^{-1}\Gamma(\ell)^{-1}\prod_p\mathfrak S_{k,\ell,p}(h)\)**，也等于 MRT-I (11) 预测的点式多项式前导系数。推论：(i) \(c_{h,2,2}=\sigma_{-1}(h)/\zeta(2)\)（恰为 P237）；(ii) \(c_{k,\ell,1}=C_{k,\ell}/((k-1)!(\ell-1)!)\)，\(C_{k,\ell}=\prod_p(1-r_{p,k}r_{p,\ell})\)（恰为 P235）；(iii) \(c_{h,k,\ell}>0\)（**解析**：\(I_{p,h}\ge\int 1\cdot1\,du=1\) 逐点成立，且 \(\prod_p|F_p-1|<\infty\)，故正性是定理不是网格事实）。

**锚点**（全部 round-89 已实抓存档，Referee 在原始 HTML 层逐字复核）：PSW Thm 1.2 + (4.22) + 残差定义 + 印刷版 (4.18)（`tmp/round89/psw_full.html`）；MRT-II Thm 1.1(i) 常数定义（`tmp/round89/mrt2_full.html`）；MRT-I Remark 1.2 + (11) + 脚注 \(\mathbb{E}d_{k,p}=(1-1/p)^{1-k}\) + Ingham \((6/\pi^2\sum_{d|h}1/d)t^2\)（`tmp/round89/mrt1_full.html`）；Walsh Thm 1.1 归一化。

## Stage 2：证明概要（五步；全部精确有理数验证）

① **修正 \(a_{k,q_0,q_1}\)**：印刷版 (4.18) 的第二个乘积遗漏 \(F_{k,q_0,q_1}(s)=\sum_{(n,q_1)=1}d_k(q_0n)/n^s\) 的约束 \((n,q_1)=1\)（round-89 已确认的误印；#91 勘误其数值，见 Stage 5）。按残差定义修正后 \(a_{k,q_0,q_1}=(k-1)!^{-1}\prod_{p|q_0q_1}(1-1/p)^k\cdots\)，与独立残差路（如 \(F_{2,3,3}(s)=2\zeta(s)^2(1-3^{-s})^2 \Rightarrow a_{2,3,3}=8/9\)）在 \(k\le5\)、\(q_0\in\{1,2,3,4,6,9,12\}\)、\(q_1\in\{1,2,3,5,6,9\}\) 网格上全部一致。

② **\(A_k\) 的闭式与非乘性陷阱**：\((k-1)!^{-1}\) 是**全局**因子，故
\[
A_k(q)=\frac{B_k(q)}{(k-1)!},\qquad B_k \text{ 乘性},\qquad
A_k(p^e)=\Bigl(1-\frac1p\Bigr)^{k-1}\sum_{j\ge e}\binom{j+k-2}{k-2}p^{-j}\Big/(k-1)!.
\]
**陷阱**：对 k ≥ 3，\(A_k\) **不乘性**（若乘性则 \((k-1)!^2=(k-1)!\) 强制 k=2；显式反例 \(A_3(4)=1/4\neq9/64=A_3(2)^2\)、\(A_4(9)=11/162\neq361/26244=A_4(3)^2\)、\(A_5(4)=13/384\neq25/16384\)）。若逐素数用 \(A\) 聚合 Euler 乘积，等于**每个素数除一次 ΓΓ**，得到错误常数（本轮早稿在此翻车，机器门 b 全乘积失配抓获）；\(B\)-归一化是唯一正确的 Euler 对象。注意 \(A_2(p^e)=p^{-e}\)（P237 所见即 k=2 特例）。

③ **关键局部恒等式**：记 \(t=1/p\)、\(x=1-t\)、\(K=k+\ell-2\)、\(a=v_p(h)\)，则
\[
F_p(h):=\sum_{e\ge0}c_{p^e}(h)\,B_k(p^e)\,B_\ell(p^e)\;=\;x^{K}\,I_{p,h}
\]
（解析证明：Tonelli \(d_k(p^v)=\sum_{i\le v}d_{k-1}(p^i)\)（hockey-stick）+ 几何和换序 + 余集测度 \(\mathrm{meas}\{v_p(u)\ge i,\ v_p(u+h)\ge j\}=t^{\max(i,j)}\cdot\mathbf 1_{\min(i,j)\le a}\)（CRT）；机器精确：k,ℓ∈{2..6}、p∈{2..13}、a≤10 共 **1650 点 0 失配**，I 由三条独立路计算（p-进类表闭式 / (‡) 公式 / 模 \(p^N\) 精确剩余类暴力和，N≤16）逐位一致；Referee 以独立代码复核 1650 点 + 三路暴力 + Newton 级数闭式）。

④ **Euler 化**：\(|B_k(p^e)|\le C_k d_k(p^e)/p^e\) ⇒ (4.22) 级数绝对收敛，且
\[
c_{h,k,\ell}=\sum_{q\ge1}c_q(h)A_k(q)A_\ell(q)=\frac{1}{\Gamma(k)\Gamma(\ell)}\prod_p F_p(h).
\]

⑤ **归一化识别**：MRT-I 的局部因子 \(\mathfrak S_{k,\ell,p}(h):=\mathbb E[d_{k,p}(n)d_{\ell,p}(n+h)]/(\mathbb E d_{k,p}\cdot\mathbb E d_{\ell,p})\)，其中 \(\mathbb E d_{k,p}=(1-t)^{1-k}\)（MRT-I 自己的脚注），故 \(\mathfrak S_{k,\ell,p}(h)=x^K I_{p,h}=F_p(h)\)——**Walsh 的、MRT-I 的、PSW-修正后的局部因子是同一个有理函数**。∎

## Stage 3：归一化词典（PSW ↔ Walsh ↔ MRT-I/II ↔ Ingham）

| 对象 | 归一化位置 | 值 |
|---|---|---|
| PSW (4.22) \(c_{h,k,\ell}\) | 乘在 \(H_1(\log X)^{k+\ell-2}\) 上 | \(\mathfrak S_{k,\ell}(h)/(\Gamma(k)\Gamma(\ell))\) |
| Walsh \(\mathfrak S_{k,\ell}(h)\)（Thm 1.1 光滑窗全局） | 乘在窗口化主项上 | \(\prod_p x^K I_{p,h}\) |
| MRT-I (11) 预测的 \(P_{k,\ell,h}\) 前导项（启发式） | \(t^{k-1}/(k-1)!\cdot t^{\ell-1}/(\ell-1)!\cdot\prod\mathfrak S_p\) | \(\mathfrak S_{k,\ell}(h)/(\Gamma(k)\Gamma(\ell))\) |
| MRT-II Thm 1.1(i) \(C_{k,\ell,h}\)（**已发表**、h-平均、全局 n-和） | 乘在 \(X(\log X)^K\) 上 | \(\Gamma(k)^{-1}\Gamma(\ell)^{-1}\prod_p\mathfrak S_{k,\ell,p}(h)\) = 同一 |
| Ingham（MRT-I Remark 1.2），k=ℓ=2 | \(t^2\) 系数 | \((6/\pi^2)\sigma_{-1}(h)=\sigma_{-1}(h)/\zeta(2)\) |
| P235/P232 \(C_{k,\ell}\)（h=1） | \(\mathfrak S_{k,\ell}(1)\) | \(\prod_p(1-r_{p,k}r_{p,\ell})\)；minorant 常数 = \(\mathfrak S_{k,\ell}(1)/(2^K\Gamma(k)\Gamma(\ell))\) |

词典法则：**PSW 的平均常数 = Walsh/MRT 奇异级数 ÷ ΓΓ**；ΓΓ 正是 \((\log X)^K\) 归一化的痕迹（\(d_k(n)\) 平均意义 \(\sim(\log n)^{k-1}/(k-1)!\)）。k=ℓ=2 时 Γ(2)Γ(2)=1，故 \(c_{h,2,2}=\mathfrak S_{2,2}(h)\) 的 \(\zeta(2)^{-1}\) 来自 Euler 乘积 \(\prod_p(1-p^{-2})\) 而非 ΓΓ——与 Ingham 的 \(6/\pi^2\) 一致。

## Stage 4：四门一致性检查（全闭）+ Referee 端到端严格认证

- **门 a（k=ℓ=2 → P237）**：\(F_p(h)=(1-t^2)(1+t+\cdots+t^a)\)，全 Euler 乘积对 h ≤ 240 精确等于 \(\sigma_{-1}(h)\prod_{p\le149}(1-p^{-2})\)。**闭。**
- **门 b（h=1 → P235）**：\(F_p(0)=1-r_{p,k}r_{p,\ell}\)（两种独立推导），六对 (k,ℓ) 全乘积精确。**闭。**
- **门 c（一般 (k,ℓ,h)：Euler 乘积 vs 独立部分 Dirichlet 和）**：比较为**截断带 slack 主导误差**，由 **Referee 的独立端到端精确检查严格认证（16 行，Q=600）**：\(\sum_{q\le600}c_q(h)A_k(q)A_\ell(q)\)（定义式计算 A）vs \(\prod_{p\le309}x^K I_{p,h}/\Gamma\Gamma\)，尾部闭式覆盖**全部** e ≥ 1、全部非光滑 q ≤ 600 精确计入、素数尾部闭式——16 行全部 prod == 词典精确且 \(|psum-prod|\le\) 界。诚实登记：Prover 脚本自带的尾部证书有三处数值可忽略的未计入尾部（majorant 的 e ≥ 12 部分、p ≥ 30007、ΓΓ 尺度二次项），**非承重**——识别建立在解析 Step ③ + 精确局部网格上。**闭。**
- **门 d（MRT-I/II 交叉核对）**：Step ⑤ 逐项同一 ⇒ P238 常数 **就是** MRT-II 的常数与 MRT-I 的预测前导系数（脚本中「门 d」的 `check(...,True)` 是占位标记，内容由 Step ⑤ + Step ③ 网格承载）。**闭。**

`tmp/round90/verify_constants.py`（`python -I`，仅 Fractions，55 项检查）55/55 通过；Referee 在仓库外独立重写全部机器检查（`E:\tmp\r90referee\`，网格/路点/抽查均独立选定）。

## Stage 5：7/3 → 5/3 勘误清扫（#91 轮）

round-89 各文档把印刷版 (4.18) 在 (2,3,3) 的值记为 **7/3**，系把 \(\sum_{j\ge0}d(3^{1+j})/3^j\) 评估为 21/4（对应 \(\sum(j+3)/3^j\)，除子值 \(d(3^{j+1})=j+2\) 差一）。正确值：
\[
\sum_{j\ge0}\frac{j+2}{3^j}=\frac{2}{1-t}+\frac{t}{(1-t)^2}\Big|_{t=1/3}=\frac{15}{4},
\qquad \frac49\cdot\frac{15}{4}=\frac53.
\]
**误印判定本身不变**（残差强制 8/9 ≠ 5/3 ≠ 7/3，无论取哪个印刷值都与残差矛盾）。Prover 稿早已写 5/3；本轮清扫 10 个承载 7/3 的已提交文件：

1. `tmp/round89/proof.md`（2 处，行内修正）
2. `tmp/round89/summary.md`（1 处，行内修正）
3. `tmp/round89/sources/psw-2503.02962.md`（1 处，行内修正）
4. `tmp/round89/audit.md`——**历史裁定文件不改写正文**，顶部加 ROUND91 勘误注（同 `tmp/round79/audit.md` 的 ROUND88 注先例）
5. `docs/ROUND89-psw-averaged-short-interval-asymptotic.md`（含 (4/9)(21/4) 算式 → (4/9)(15/4)）
6. `docs/REPORT.md`（P237 台账行）
7. `docs/REPORT.html`（站点再生成修复）
8. `docs/LEDGER-COVERAGE-MAP.md`（P237 行）
9. `docs/papers/short-interval-additive-divisor-minorant.md`（误印段；并加指向伴随论文 §7 的交叉引用）
10. `docs/papers/short-interval-additive-divisor-minorant.html`（站点再生成修复）

（其它 7/3 命中——ROUND50/ROUND47、singular-series-calculus.*、REPORT.md:2867、REPRODUCE.md:189——为无关量或子串如 17/30，不动。）

## Stage 6：Referee 裁定与修正清单（ACCEPT WITH CORRECTIONS，全部文档级）

Referee（fresh context、重推导不信任、独立代码、`python -I` 仅 Fractions）复核结论：**P238 的数学内容全部成立**——逐步独立重推（a 系数五点闭式抽查、A_k 结构、主恒等式 1650 点、归一化词典、ρ_p 五值 Newton 级数精确）、机器检查精确性确认、误印无害性 (4.19) 重验。修正清单：

| # | 位置 | 缺陷 | 修正（已落稿） |
|---|---|---|---|
| C1 | proof.md 门 c / summary 条 7 | 「rigorous exact tail bounds」作为证书不成立（三处未计入尾部：e≥12 majorant 质量 ≈ 3.2e−7…1.2e−3、p ≥ 30007、ΓΓ 尺度二次项） | 降格为「截断带 slack 主导误差，由 Referee 独立端到端精确检查严格认证（16 行，Q=600）」；识别不依赖门 c |
| C2 | proof.md 限定 4 | 网格描述过宽：p ≤ 11 是**正性**网格 | 单调性网格改为 **p ∈ {2,3,5}**（a ≤ 30）、饱和缺口检查 p ∈ {2,3}（a ∈ {12,20,30}） |
| C3 | 十文件 | 7/3 应为 5/3（(4/9)(21/4) → (4/9)(15/4)） | 见 Stage 5 清扫 |
| C4 | 多处（建议级） | ① 正性只有网格检查；② 脚本「门 d」是空标记；③ 「塌缩到 0」叙事不严谨（朴素 A-乘积本身收敛、只是收敛到错误常数）；④ PSW Lemma 4.5 量词为 k ≥ ℓ ≥ 2 而 Thm 1.2 为 k, ℓ ≥ 2 | ① 加一行解析正性证明（I_{p,h} ≥ 1）；② 加脚本标记注；③ 措辞软化（逐素数 A-聚合 = 每素数多除一次 ΓΓ → 错误常数）；④ 加量词注 |

## Stage 7：后果

1. **平均理论携带完整 Walsh 归一化——P235 的 \(2^{-K}\) 缺口在大除子尾部，平均意义已识别。** P232/P235 的截断 minorant 常数是 \(\mathfrak S_{k,\ell}(1)/(2^K\Gamma(k)\Gamma(\ell))\)，即全常数的 \(2^{-K}\) 份额；P238 证明后者正是平均理论携带的常数（c_{k,ℓ,1}），且经同行评审的 MRT-II 归一化锚定。**平均意义下，Selberg 截断 minorant 恰好丢掉全部大除子贡献**（支撑约束 (a,b) ≤ √H），不是奇异级数归一化的缺陷。逐点恢复全常数需要大除子相消——P228 搁浅的同一个 Kloosterman/谱屏障——保持开放。
2. **h-依赖性：σ₋₁ 因子是 k=ℓ=2 特有。** \(\rho_p(a):=I_p(a)/I_p(0)\)（即 Walsh 局部积分之比）对 k=ℓ=2 精确塌缩为 \(1+t+\cdots+t^a\)（⇒ 解析证明；⇐ 在 (2,3),(3,2),(3,3),(4,2),(5,2)、p∈{2,3,5}、a≤5 精确反例，如 \(\rho_2(1)=9/5\neq3/2\) @ (3,2)；59/59 个 h∈[2,60] 的全常数证伪）；k+ℓ>4 时 ρ_p 逐素数**饱和**于显式 \(\rho_p(\infty)<\infty\)（p=2 精确值：2, 16/5, 52/7, 40/9, 5136/31 对 (2,2),(3,2),(3,3),(4,2),(5,5)）——远比 \(\sigma_{-1}(h)\)（Gronwall：log log h 增长）温和，也非 \(\sigma_{3-K}\) 型（σ₀(p^a)=a+1 无界而 ρ_p 有界）。故 **P233 型 σ₋₁(g) 移位因子不延续到高阶**。
3. **\(A_2(q)=1/q\) 推广为干净但非乘性的 \(A_k\)**；乘性对象是 \(B_k=(k-1)!\,A_k\)，最终常数里的 \(1/\Gamma\Gamma\) 是全局因子的痕迹。

## Stage 8：限定（每处稿件必须带）

- **PSW 是未经评审预印本（arXiv:2503.02962v1）**：形状与范围风险继承；若 PSW §4 另有误印，其后的平均**定理**弱化——但**常数求值**（Step ①–⑤）只用 PSW 的残差定义与负二项级数、不依赖其证明，会存活。
- **平均量词，无逐点主张**：P238 对指定 x、固定 h 一律无主张（PSW 与 MRT-II 都是平均定理）；Conjecture 1.1 的逐点前导系数仍开放；MRT-I (11) 仍是启发式。
- **P228 保持撤回且开放**（缺局域化色散界）；P227/P232/P233/P236 的逐点/移位一致声明不被升级也不被触碰。\(2^{-K}\) 缺口是**平均解释**，不是逐点闭合。
- **ρ_p 单调性/饱和是网格事实**：仅在 (k,ℓ≤5、p∈{2,3,5}、a≤30) 机器验证 + 显式解析缺口公式网格核对；一般 (k,ℓ) 解析证明未写出。
- **不是孪生结果**：无素数、无 Λ、无素数间隙内容；台账用途 = 需要平均移位除子常数**值**的语境（平均主项标定 / 截断常数缺口识别）。

## Stage 9：入库清单

- Prover 稿：`tmp/round90/proof.md`（C1–C4 已落稿）+ `tmp/round90/summary.md` + `tmp/round90/verify_constants.py`（55 项）；Referee 裁定留痕 `tmp/round90/audit.md`。
- 台账：REPORT.md §9.1 新增 **P238** 行（计数 274 → **275**：§0、§9 导语、§9.1 标题同步）；`docs/LEDGER-COVERAGE-MAP.md` §2a 新增 P238 行。
- 论文：`docs/papers/short-interval-all-divisor-correlations.md` 新增 **§7**（Theorem 7.1 = P238；导出概要；归一化词典；ρ_p 饱和表；限定；引用 PSW/MRT-I/II/Referee 路径）+ minorant 论文误印段交叉引用；站点再生成 `.html`。
- README：#91 轮 bullet + §6.1 索引行 + 过时计数清理（226 → 275 及真实状态分布）。
