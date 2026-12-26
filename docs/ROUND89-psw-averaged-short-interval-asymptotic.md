# 轮报 #89：中段区间除子相关的双侧渐近（(x,g) 双重平均形式，P237）——PSW 导入与 (4.18) 误印勘误

**日期**：2026-12-26　**执行**：Prover + 独立 Referee（裁定 **ACCEPT WITH CORRECTIONS**，两处强制修正 C1/C2 已落稿）  
**定位**：不是新突破，也不恢复 P228。本轮把「中段区间 \(H\ge X^{1/2+\delta}\) 的两侧渐近」问题转成文献导入：可取到的最强外部定理是 Pliego–Sun–Wang（arXiv:2503.02962v1，**未经评审预印本**）的 \((x,h)\) 双重平均渐近；主常数经 Referee 直接证明恰为 \(\sigma_{-1}(g)/\zeta(2)\)，并查出 PSW 印刷版 (4.18) 的一处误印。逐点（一切 x、固定移位）版本仍开放；P228 保持撤回。

## Stage 1：侦察结论——导入能做什么、不能做什么

本轮所有候选锚点均现场抓取（记录在 `tmp/round89/sources/`）。关于和式
\(\sum_{x<n\le x+H} d_2(n)d_2(n+h)\) 随区间位置 \(x\) 变化的最强可抓取陈述是 PSW 的 Theorem 1.2，逐字引用（sources/psw-2503.02962.md）：

> Theorem 1.2. Let k, l ⩾ 2 be natural numbers and 0 < ε₁, ε₂ < 1 be small constants. Suppose that Φ(X) → ∞ arbitrarily slowly as X → ∞. Then, whenever (log X)^{Φ(X)} ⩽ H₁ ⩽ X^{1−ε₁} and (log X)^{1000k log k} ⩽ H₂ ⩽ H₁^{1−ε₂} one has
>
> Σ_{x∼X} Σ_{0<|h|⩽H₂} | Σ_{x<n⩽x+H₁} d_k(n) d_l(n+h) − c_{k,l,h} (log X)^{k+l−2} H₁ | = o(X H₁ H₂ log^{k+l−2} X),
>
> where c_{k,l,h} > 0 is some explicit constant defined in (4.22).

其中约定逐字为 "We shall henceforth write x ∼ X to denote X < x ⩽ 2X"。左边是 \((x,h)\) 一起的**双重 \(L^1\) 和**（不是先平均 x 再平均 h 的两步）；两个平均都是真实的。

不能做什么（全部实抓核实）：**任何可抓取来源都不给出逐点 in x 的短区间二元加性除子渐近**——Drappeau Theorem B 与 PSW 引言引用 DI 1982 都只作为**全局**结果（误差 \(O(x^{2/3+\varepsilon})\)，逐字 "𝒯₂(x) = xP₂(log x) + O_ε(x^{2/3+ε})"）；Walsh 2610.40439 Theorem 1.1 是光滑窗全局陈述，误差常数依赖固定窗 Φ，不能落到 \(H=o(X)\) 的锐区间上；MRT-II 的 "short ranges" 指短**移位**范围（n 和是全局的）；全局误差界无法做差分局域化。故旧 P228 的逐点中段陈述**不能**由导入到达；P237 是已验证导入所能支持的最强命题，差距显式登记（Stage 6）。

## Stage 2：修正命题 P237（已证，平均形式）

**命题 P237（中段区间除子相关的双侧渐近，(x,g) 双重平均形式）**。对固定 \(\delta\in(0,1/2)\)、\(\varepsilon_1,\varepsilon_2\in(0,1)\)、一切大 \(X\)、一切
\[
X^{1/2+\delta}\le H\le X^{1-\varepsilon_1},\qquad
(\log X)^{2000\log 2}\le G\le H^{1-\varepsilon_2}
\]
有
\[
\sum_{X<x\le 2X}\sum_{1\le g\le G}
\Bigl|\sum_{x<n\le x+H}d_2(n)d_2(n+g)-\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2\Bigr|
= o\bigl(XHG(\log X)^2\bigr).
\tag{1}
\]
**推论**（Referee 修正 C1 后的量词形式）：对每个固定 \(\varepsilon\in(0,1)\)，存在 \(E_\varepsilon\subseteq(X,2X]\times[1,G]\)，\(|E_\varepsilon|=o_{\delta,\varepsilon_1,\varepsilon_2,\varepsilon}(XG)\)，使对一切 \((x,g)\notin E_\varepsilon\)，
\[
 \Bigl|\sum_{x<n\le x+H}d_2(n)d_2(n+g)-\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2\Bigr|
\le \varepsilon\cdot\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2.
\tag{2}
\]
（这就是「除 \(o(XG)\) 个对以外以相对误差 \(o(1)\) 成立渐近式」的标准形式；\(o(1)\) 按容差 \(\varepsilon\) 逐个量化，**不得**沿一列例外集取 \(\varepsilon\downarrow0\) 对角化——可数个例外集的并集未必还是 \(o(XG)\)。）

**对抗性快检**：

- 未使用任何未证假设：PSW Theorem 1.2 的全部假设逐字满足——\((\log X)^{\Phi(X)}\le X^{1/2+\delta}\)（取任一固定 \(\Phi(X)=o(\log X)\)，如 \(\log\log X\)，则一次应用覆盖整个 \(H\) 范围）、\(H\le X^{1-\varepsilon_1}\)、\((\log X)^{1000k\log k}=(\log X)^{2000\log2}\le G\)（\(k=2\)）、\(G\le H^{1-\varepsilon_2}\)。
- 左边是 PSW 左边的**子和**：取 \(h=g\in[1,G]\subset(0,G]\)，被加项非负，故限制只缩左边；对 \(g\le G\) 求和合法。
- 上界 \(H\le X^{1-\varepsilon_1}\)、\(G\le H^{1-\varepsilon_2}\) 是 PSW 自己的假设（逐字在定理里），不是本项目外加的保守化；下界 \(H\ge X^{1/2+\delta}\) 是诚实的**弱化**——定理实际可达 \(H\ge(\log X)^{\Phi(X)}\)（任意 \(\Phi\to\infty\)），远低于中段。
- 不触碰奇偶屏障；不涉及素数、\(\Lambda\) 或素数间隙；不证明孪生。

## Stage 3：证明即归约（三步闭环）

1. **导入与假设核查**：以 \(k=l=2\)、\(H_1=H\)、\(H_2=G\) 应用 [PSW2503, Thm 1.2]，得 \((x,h)\) 双重 \(L^1\) 渐近；限制 \(h\in[1,G]\) 只缩左边，得 (1)（常数先记为 \(c_{g,2,2}\)）。
2. **常数识别（Referee 直接证明，见 Stage 4）**：\(c_{g,2,2}=\sigma_{-1}(g)/\zeta(2)\)。
3. **Markov 双侧化**：主项 \(m(x,g)=\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2\ge H(\log X)^2/\zeta(2)\)，故 \(\#\{|S-m|\ge\varepsilon m\}\le o(XHG(\log X)^2)\cdot\zeta(2)/(\varepsilon H(\log X)^2)=o(XG)\)——对每个固定 \(\varepsilon\) 成立，即 (2)。

## Stage 4：常数识别与 PSW (4.18) 的误印（Referee 修正 C2）

**印刷版 (4.18) 是误印**。它对 \(p\mid q_0\) 一律给出局部因子 \((1-1/p)^k\sum_{j\ge0}d_k(p^{i+j})/p^j\)，但第二个乘积遗漏了 \(F_{k,q_0,q_1}(s)=\sum_{(n,q_1)=1}d_k(q_0n)/n^s\) 中的约束 \((n,q_1)=1\)。按 PSW 自己的残差定义 \(P_{k,q_0,q_1}=\operatorname{Res}_{s=1}x^sF_{k,q_0,q_1}(s)/s\)，在 \(p\mid q_1\) 的槽位上约束 \((n,q_1)=1\) 封死 \(v_p(n)\ge1\)，\(d_k(q_0n)\) 只贡献 \(d_k(p^i)\)——被强制的前导系数是
\[
a_{k,q_0,q_1}=(k-1)!^{-1}\prod_{p\mid q_0q_1}\Bigl(1-\frac1p\Bigr)^k
\prod_{\substack{p\mid q_0,\ p\nmid q_1\\ p^i\|q_0}}\Bigl(\sum_{j\ge0}\frac{d_k(p^{i+j})}{p^j}\Bigr)
\prod_{\substack{p\mid q_0q_1,\ p\mid q_1\\ p^i\|q_0}}d_k(p^i).
\]
反例（逐字核实）：\((k,q_0,q_1)=(2,3,3)\) 时 \(F_{2,3,3}(s)=2\zeta(s)^2(1-3^{-s})^2\)，残差展开给出前导系数 **8/9**，而印刷版 (4.18) 给出 \((4/9)(15/4)=\) **5/3**（round-89 原稿误记为 \((4/9)(21/4)=7/3\)——\(\sum_{j\ge0}d(3^{1+j})/3^j=\sum_{j\ge0}(j+2)/3^j=15/4\) 而非 21/4，#91 轮勘误；误印判定本身不受影响：残差强制值 8/9 与 5/3、7/3 均不等）。两者不等。误印对 PSW 的证明无害（其论证 evaluates 残差定义的 \(P\)，界 (4.27) 对修正后的系数仍真），故**其定理实际产生的常数就是修正后 (4.22) 的常数**。

**修正后 (4.22) 精确等于 \(\sigma_{-1}(g)/\zeta(2)\)**。一切量乘性，(4.22) 逐素数分解：令 \(A_2(q):=\sum_{q_0q_1=q}\mu(q_1)a_{2,q_0,q_1}/(q_0\varphi(q_1))\)，\(c_q(g)\) 为 Ramanujan 和，则 \(c_{g,2,2}=\sum_{q\ge1}c_q(g)A_2(q)^2\)。由定义精确计算得 \(A_2(p^e)=p^{-e}\) 恒成立，故
\[
c_{g,2,2}=\sum_{q\ge1}\frac{c_q(g)}{q^2}=\frac{\sigma_{-1}(g)}{\zeta(2)},
\]
末步是经典 Ramanujan 和恒等式 \(\sum_q c_q(g)q^{-s}=\sigma_{s-1}(g)/\zeta(s)\) 在 \(s=2\) 的取值。精确有理算术验证（Referee 独立复算，`python -I`，仅 Fractions）：局部恒等式 \((1-p^{-2})(1+p^{-1}+\cdots+p^{-a})\) 对 \(a\le20\)、十一个素数 \(\{2,3,5,7,11,13,17,19,23,29,31\}\) 全部成立；组装的 Euler 乘积对一切 \(h\le720\)（含 120/180/240/360/720）精确等于 \(\sigma_{-1}(h)\cdot\prod_{p\le300}(1-p^{-2})\)。用**印刷版** (4.18) 评估则从 \(a=1\) 起就失配（如 \(p=3,a=1\)：1187/972 vs 32/27），坐实误印诊断。

**独立旁证链**：Walsh Theorem 1.1 的奇异级数逐字为
\(\mathfrak S_{k,l}(h)=\prod_p(1-p^{-1})^{k+l-2}I_{p,h}\)，\(I_{p,h}=\int_{\mathbb Z_p}d_k(p^{v_p(u)})d_l(p^{v_p(u+h)})\,du\)（round 87 已审其归一化）；同行评审的 MRT-II Theorem 1.1(i) 给 \(C_{k,l,h}:=\Gamma(k)^{-1}\Gamma(l)^{-1}\prod_p\mathfrak S_{k,l,p}(h)\)，局部因子与 Walsh 逐项相同；MRT-I Remark 1.2 逐字引用 Ingham："a classical result of Ingham [31] shows that the leading term in the quadratic polynomial \(P_{2,2,h}(t)\) is \((6/\pi^2\sum_{d|h}1/d)t^2\)"——即 \((\sigma_{-1}(g)/\zeta(2))t^2\)。Prover 的 Lemma 2（局部计算 \((1-t)^2I_{p,h}=(1-t^2)(1+t+\cdots+t^a)\)，符号证明 \(a\le8\) + 精确有理抽查）成立，Referee 手推 p-进类表复核通过；它从「承重证据」降为旁证。

**被丢弃的路线**：PSW 正文中**从未**断言 \(c_{h,k,l}\) 等于其 Conjecture 1.1 的（未具名的）前导系数——那条间接路线从所有稿件中移除（Prover 原稿 Step 2(a) 的相应表述系过度陈述，Referee 核对实抓全文后确认必须删）。

## Stage 5：Referee 两处强制修正（已逐字落稿）

- **C1（推论量词）**：原稿「letting ε ↓ 0 through a sequence gives S = m(1+o(1)) for all but o(XG) pairs」不成立——\(o(XG)\) 例外集的可数并未必是 \(o(XG)\)。推论改写为 Stage 2 的 (2)：对每个**固定** \(\varepsilon\) 给出例外集 \(E_\varepsilon\)，\(o(1)\) 按容差逐个量化。一阶矩界本身无需改动（Markov 步对固定 \(\varepsilon\) 正确）。
- **C2（常数归属）**：原稿把常数归为「依赖 (a)–(d) 链 + 有损 HTML 阻塞再推导」。真实诊断是：HTML **无损**（(4.18) 的原始 LaTeX 无歧义），失败源于 PSW 印刷版自身的误印；按残差定义修正后 (4.22) 精确闭合，常数升格为**直接证明**。落稿位置：proof.md Step 2 与 Constant 段、§4 第 5 条、summary.md 第 4/8 条、sources/psw 记录的常数条目。

## Stage 6：限定、与 P228 的差距、归档判定与下一轮接口

### 限定（每处稿件必须带）

- **非逐点 in x**：结论只对除 \(o(XG)\) 外的 \((x,g)\) 对成立；在**指定**的 \(x\) 处或**一切** \(x\in[X,2X]\) 处的渐近未证，例外集可以在 x 上任意集中。
- **不含任何固定移位 \(g\)**：单一 \(g\) 是 PSW 的 \(h\)-平均的测零切片；\((x,h)\)-箱上的 \(L^1\) 控制不限制到切片。P227/P232/P233/P236 的逐点或移位一致声明不受本轮影响、也**不得**由本轮升级。
- **不是孪生结果**：纯粹是除子相关陈述；台账用途限于容忍 x 与移位双方向 \(o(1)\) 密度例外集的语境。
- **预印本风险**：[PSW2503] 是 arXiv v1（2025-03-04），未经评审，且其印刷版含至少一处已确认的误印；常数部分不依赖其印刷公式（Stage 4 直接证明），但**形状与范围**仍以该预印本的定理为源。
- **P228 保持撤回**；与 P236（逐点近全长）、P227/P233（逐点单边下界）互补不冲突：重叠区域主项相同，P236 在其适用范围严格更强（逐点），P237 把 \(H\) 向下延伸到 \(X^{1/2+\delta}\) 并更远，代价是双平均量词。

### 与撤回 P228 的精确差距

P228 原称：对每个 \(x\in[X,2X]\)、每个 \(1\le g\le X\)、\(H\ge X^{1/2+\delta}\) 有逐点渐近 \(S(x,g)=m(x,g)(1+o(1))\)。P237 交付的正是它——但只对除 \(o(XG)\) 对之外、且 \(g\le H^{1-\varepsilon_2}\le X^{(1/2+\delta)(1-\varepsilon_2)}\)。缺的对象是**局域化色散界**：
\[
 \sup_{x\in[X,2X]}\Bigl|\sum_{x<n\le x+H}d_2(n)d_2(n+g)-m(x,g)\Bigr|=o\bigl(H(\log X)^2\bigr)\qquad(\text{固定 } g).
\]
PSW 的方法只控制 \((x,h)\)-箱上的 \(L^1/L^2\) 质量（主弧对比 + Plancherel 转移的次弧二阶矩），设计上无法排除误差在稀疏窗位集合上集中；把全局二元加性除子渐近（最优误差 \(O(X^{2/3+\varepsilon})\)，DI 1982，经 Drappeau Theorem B 逐字引用）做差分换窗，损失 \(O(X^{2/3+\varepsilon})\) 对主项 \(H(\log X)^2\approx X^{1/2+\delta}\log^2X\) 的精确缺口 = 一个 \(X\)-指数 \(1/6+\varepsilon-\delta\) 外加 \((\log X)^2\) 因子（**ROUND92 勘误**：本段原记「差两个 \(X\) 的幂」系定量误导——\(\delta=1/8\)、\(\varepsilon=1/50\) 时缺口仅 \(37/600\approx1/16\) 个指数；精确化与屏障定理见 P239 / [`ROUND92-differencing-barrier.md`](ROUND92-differencing-barrier.md) 与 REPORT §10.3 C-49）；能在每个长 \(X^{1/2+\delta}\) 区间上恢复它的 Kloosterman/谱大筛相消正是 P228 原证明搁浅的那个公开问题。实抓来源（PSW 引言、Drappeau 全文、MRT-I/II、Walsh、failed-leads 日志）无一陈述或蕴含此逐点结果；P228 在本轮后**保持撤回且开放**。

### 归档判定

- P237 关于真实 \(d_2\) 无条件（导入了未经评审的外部定理陈述；常数部分完全独立直接证明），证明闭环，列为**已证引理/定理**；台账记 P237。
- 不记为实质突破：量词是双平均，范围与常数均来自导入；未触及核心障碍（大除子相消）。

### 下一轮接口

若要真正恢复 P228，必须供给上文的局域化色散界——即固定 \(g\)、逐点 in x、误差 \(o(H(\log X)^2)\) 的除子相关误差项，现状距可用为缺口 = 指数 \(1/6+\varepsilon-\delta\) 外加 \((\log X)^2\)（ROUND92 勘误替换旧语「差两个 \(X\) 的幂」；P239 已证明该缺口不可由全局尺寸信息的任何读法消除）。双平均渐近（P237）只提供可核查的边界：它说明平均意义下中段主项无误，任何逐点理论只需解释例外集的分布。
