# Round 42：平方自由整数上多项式素性检测器的全局不可能性
# ——独立重建、函数类加强、临界计数定理与筛法奇偶屏障的精确区分

> **状态横幅（2026-12-26）**：本笔记的**核心定理已发表为 N26**
> （`docs/papers/no-global-polynomial-prime-detector.md`，Theorems 1.1–1.3，
> 台账 Z9）；本文件的全部 **delta** 已按独立 Referee 裁定（ACCEPT WITH
> CORRECTIONS，`tmp/round42/referee-delta-audit.md`，修正清单 §11）逐条修正，
> 并蒸馏为英文论文 **`docs/papers/detector-resolution-hierarchy.md`**
> （2026-12-26；台账新增 Z6–Z11 六行）。

- 只写 `tmp/round42/prover/`；未改 `docs/`。
- **状态标记**：`[已证]` = 本文件给出完整证明；`[经典]` = 引用经典定理（给出文献，
  不重证）；`[开放]` = 未解决，给出精确表述。任何不确定处均已标注。
- **范围声明**：本文件不证明孪生素数猜想，不改进任何 \(H_1\) 上界，不使用也不
  推广任何 AP 条件归约（该路线已撤回）。

---

## 0. 结论速览

设 \(d_s(n)=\prod_i\binom{s+a_i-1}{a_i}\)（\(n=\prod p_i^{a_i}\)），平方自由
\(n\) 且 \(\Omega(n)=r\) 时 \(d_s(n)=s^r\)。记 moment 曲线
\[
w_r:=(d_1(n),\dots,d_m(n))=(1,2^r,\dots,m^r)\in\mathbb R^m
\qquad(\text{平方自由 },\Omega(n)=r).
\]

| # | 命题 | 状态 |
|---|---|---|
| 1 | **主定理**：任意有限个除子函数 \(d_{s_1},\dots,d_{s_m}\)（\(s_i\in\mathbb C\)）的多项式 \(P\)，若在所有复合平方自由 \(n\ge2\) 上为 0，则在所有素数上也为 0。故不存在在全部平方自由 \(n\ge2\) 上等于 \(1_{\rm prime}\) 的多项式（更强：只需对 \(n\ge N_0\) 正确即矛盾）。 | `[已证]` §1 |
| 2 | 结构性加强：整数矩下，"在复合曲线 \(\{w_r\}_{r\ge2}\) 上消没"的多项式空间**恰**为理想 \(J\)（同类签名差生成），且 \(w_1\in Z(\{w_r\}_{r\ge2})\)——Zariski 闭包包含素点。 | `[已证]` §1.4 |
| 3 | 有理函数、有限 Dirichlet 多项式/有限线性组合、指数多项式剖面（含 LRS 剖面 \(g(\Omega(n))\)）、以及 \(f(n)\) 本身是 LRS 的情形：全部不可能。 | `[已证]` §1.5–1.6 |
| 4 | **不能**推广到：任意剖面函数 \(g(\Omega(n))\)（平凡存在）；解析/整函数型 \(H(d_1,\dots,d_m)\)（插值反例）。 | `[已证]` §2.1–2.2 |
| 5 | 无穷矩级数 \(\sum_{k\ge1}a_kd_k(n)\)：系数指数衰减时不可能（已证）；仅超多项式衰减时 **开放**。 | `[已证]/[开放]` §2.3 |
| 6 | **临界正定理**：\(S\ni\) 素数时，多项式检测在 \(S\) 上存在 \(\iff\Omega(S)\) 有限（插值构造 + 主定理）。 | `[已证]` §3.1 |
| 7 | **临界计数**：任意固定 \(m,P\)，坏集 \(B_P(x)=\{n\le x\text{ 平方自由}:P(d(n))\ne1_{\rm prime}\}\) 满足 \(|B_P(x)|\ge\pi(x)\)（对大 \(x\)），且该界尖锐（某类 \(P\) 取等号）；二分：要么所有素数全坏（恰 \(\pi(x)\) 个），要么某个复合 profile \(r_0\ge2\) 全坏（\(\ge(1+o(1))\,x(\log\log x)^{r_0-1}/((r_0-1)!\log x)\) 个）。 | `[已证]` §3.2 |
| 8 | 与筛法奇偶屏障的区分：三层等级（除法数据类 = 常值 < 矩多项式类 < 矩全函数类 = 完全），两个屏障**逻辑独立**（双向分离例）。 | `[已证]` §4 |
| 9 | 筛法奇偶屏障的经典陈述（上界筛常数、下界不可能） | `[经典]` §4 引用 |

---

## 1. 主定理与其加强

### 1.1 记号

对 \(s\in\mathbb C\) 与 \(n=\prod_{i}p_i^{\alpha_i}\ge2\)，
\[
d_s(n):=\prod_i\binom{s+\alpha_i-1}{\alpha_i}
=\prod_i\frac{s(s+1)\cdots(s+\alpha_i-1)}{\alpha_i!}.
\tag{1.1}
\]
这是 \(s\) 的 \(\Omega(n)\) 次多项式，且对**平方自由** \(n\)（所有 \(\alpha_i=1\)）
\[
d_s(n)=s^{\Omega(n)}.
\tag{1.2}
\]
固定整数 \(m\ge2\) 与 \(P\in\mathbb C[x_1,\dots,x_m]\)；对平方自由 \(n\) 定义
\[
\varphi_P(r):=P\bigl(d_{s_1}(n),\dots,d_{s_m}(n)\bigr)
=P(s_1^r,\dots,s_m^r),\qquad r=\Omega(n),
\tag{1.3}
\]
（只依赖 \(r\)）。写 \(F(x_1,\dots,x_m):=P(x_1,\dots,x_m)\)，
\[
\varphi_P(r)=\sum_{\mathbf a}c_{\mathbf a}\bigl(\textstyle\prod_i s_i^{a_i}\bigr)^r
=\sum_{\mu}D_\mu\,\mu^r,
\tag{1.4}
\]
其中求和遍历 \(P\) 的单项式，\(\mu=\prod_i s_i^{a_i}\) 按**取值**合并
（不同单项式可给同一 \(\mu\)；这是有限和，\(D_\mu\) 为合并后的系数）。

### 1.2 引理 A（尾部为零的指数多项式恒为零）`[已证]`

**引理 A.** 设 \(\mu_1,\dots,\mu_t\) 为互不相同的非零复数，若
\[
\sum_{j=1}^{t}D_j\mu_j^{\,r}=0
\qquad\text{对所有整数 } r=2,3,\dots,t+1,
\tag{1.5}
\]
则所有 \(D_j=0\)。

*证明.* 取 \(r=2,\dots,t+1\)，矩阵 \(M_{j,r}=\mu_j^r\)。提出
\(\mu_j^2\)：\(M=\operatorname{diag}(\mu_j^2)\cdot N\)，其中
\(N_{j,r}=\mu_j^{\,r-2}\)，\(r-2=0,1,\dots,t-1\)。于是
\[
\det N=\det\bigl[\mu_j^{\,i}\bigr]_{i=0..t-1}
=\prod_{i<j}(\mu_j-\mu_i)\neq0
\]
（Vandermonde，节点互异），且 \(\det\operatorname{diag}(\mu_j^2)=\prod\mu_j^2\neq0\)。
故 \(\det M\neq0\)，齐次方程组 (1.5) 只有零解。\(\square\)

**推论 A′（尾部版本）.** 若 \(\sum_{\mu\ne0}D_\mu\mu^r=0\) 对**所有**整数
\(r\ge2\) 成立（允许 \(\mu=0\) 的项：\(0^r=0\) 对 \(r\ge1\)，不贡献），则
\(D_\mu=0\) 对所有 \(\mu\ne0\)，从而
\[
\varphi_P(1)=\sum_{\mu\ne0}D_\mu\mu+D_0\cdot0=0 .
\tag{1.6}
\]

### 1.3 主定理 `已证`

**定理 B（全局不可能性，一般形式）.** 设 \(s_1,\dots,s_m\in\mathbb C\) 任意
（\(m\ge1\)），\(P\in\mathbb C[x_1,\dots,x_m]\)。若
\[
P\bigl(d_{s_1}(n),\dots,d_{s_m}(n)\bigr)=0
\quad\text{对所有复合平方自由 } n\ge2,
\tag{1.7}
\]
则同样地
\[
P\bigl(d_{s_1}(p),\dots,d_{s_m}(p)\bigr)=0
\quad\text{对所有素数 } p .
\tag{1.8}
\]
特别地：**不存在**在全部平方自由 \(n\ge2\) 上等于 \(1_{\{n\text{ prime}\}}\)
的多项式（因此对全部整数 \(n\ge2\) 也不存在）。

*证明.* 每个 \(r\ge2\) 都被复合平方自由数实现（前 \(r\) 个素数之积，或任取
\(r\) 个不同素数之积）。由 (1.3)–(1.4)，(1.7) 等价于
\(\varphi_P(r)=0\) 对所有整数 \(r\ge2\)。由推论 A′ 得
\(\varphi_P(1)=0\)。而任取素数 \(p\)，由 (1.2) 有
\(d_{s_i}(p)=s_i^1=s_i\)，故 (1.8) 成立。若 \(P\) 是素性检测器，则它在素数上
应为 1，矛盾。\(\square\)

**加强 1（只需对大 \(n\) 正确）.** 若 (1.7) 只要求对 \(n\ge N_0\)（任意固定
\(N_0\)）成立，结论不变。理由：对每个 \(r\ge2\)，取 \(r\) 个均 \(>N_0^{1/r}\)
的不同素数（欧几里得：素数无穷），其积 \(>N_0\) 且 \(\Omega=r\)，故仍有
\(\varphi_P(r)=0\ \forall r\ge2\)。\(\square\)

**加强 2（原题形式）.** 取 \(s_i=i\)（即 \(d_1,\dots,d_m\)），即得题面命题：
不存在 \(P(d_1(n),\dots,d_m(n))=1_{\rm prime}\) 对全部平方自由 \(n\ge2\)。
注意证明只用到"素数 \(\Omega=1\)、复合平方自由数可取遍一切 \(r\ge2\)"，
**不使用素数分布的任何解析信息**——这是 §4 中"代数屏障独立于筛法/解析输入"
的根据。

### 1.4 结构性加强：消没理想 \(J\) 与 Zariski 闭包 `已证`（限整数矩）

以下限 \(s_i\) 为整数 \(\ge1\) 的经典情形 \(d_1,\dots,d_m\)（把 \(x_1\equiv1\)
代入，等价于对 \(x_2,\dots,x_m\) 的多项式 \(F\)）。对单项式指数
\(\mathbf a=(a_2,\dots,a_m)\in\mathbb N^{m-1}\)，定义**签名**
\[
\operatorname{sig}(\mathbf a):=\Bigl(\text{整数 }\textstyle\prod_{k=2}^m
k^{a_k}\text{ 的素因子分解}\Bigr),
\]
等价地 \(\operatorname{sig}(\mathbf a)=\operatorname{sig}(\mathbf b)\iff
\prod k^{a_k}=\prod k^{b_k}\)（唯一分解定理）。定义
\[
J:=\Bigl(\,x^{\mathbf a}-x^{\mathbf b}\ :\ \operatorname{sig}(\mathbf a)
=\operatorname{sig}(\mathbf b)\,\Bigr)\subseteq\mathbb C[x_2,\dots,x_m].
\tag{1.9}
\]

**命题 C（消没空间恰为 \(J\)）.** 对 \(F\in\mathbb C[x_2,\dots,x_m]\)：
(i) \(F(w_r)=0\) 对所有整数 \(r\ge2\) 与 (ii) \(F\in J\) 等价；两者都蕴含
(iii) \(F(w_1)=0\)，但 (iii) 不反过来（例 \(F=x_2-2\)：\(F(w_1)=0\) 而
\(F(w_2)=2\ne0\)）。

*证明.* (i)⟹(ii)：\(F(w_r)=\sum_{\mathbf a}c_{\mathbf a}e^{\lambda_{\mathbf a}r}\)，
\(\lambda_{\mathbf a}=\sum_k a_k\ln k\)；相同签名 ⟺ 相同 \(\lambda\) ⟺ 相同
\(\mu=\prod k^{a_k}\)。按 \(\mu\) 合并系数 \(D_\mu\)，由引理 A（\(\mu>0\) 互异）
得每个合并系数为零。每个签名类是**有限集**（\(\prod k^{a_k}=N\) 固定则
\(a_k\le\log_2N\)），故类内系数和为零意味着该类部分可写成类内差
\(x^{\mathbf a}-x^{\mathbf a^{(0)}}\) 的组合，即 \(F\in J\)。
(ii)⟹(i)：生成元 \(x^{\mathbf a}-x^{\mathbf b}\) 在 \(w_r\) 处取值
\(\mu^r-\mu^r=0\)。\(\square\)

**推论 C′（几何表述）.** \(J\) 的每个生成元在 \(w_1=(2,\dots,m)\) 处为零
（因 \(\prod k^{a_k}=\prod k^{b_k}\) 是同一个整数），故 \(F\in J\Rightarrow
F(w_1)=0\)：**复合曲线 \(\{w_r\}_{r\ge2}\) 的 Zariski 闭包包含素点 \(w_1\)**。
这就是主定理的几何内核：任何在复合 profile 上消没的多项式被迫在素点上消没，
因为素点在 Zariski 拓扑下"贴着"复合曲线。反例说明该闭包陈述是**精确**的：
\(F=d_2^2-d_4\)（即 \(x_2^2-x_4\)，生成元）在**全部**平方自由数上为零
（\(4^r-4^r=0\)），包括素数——它落在 \(J\) 中，故检测器无法逃离 \(J\)。

### 1.5 有理函数 `已证`

**推论 D.** 设 \(R=N/D\)（\(N,D\) 多项式），且 \(R(d_{s_1}(n),\dots,d_{s_m}(n))\)
对每个平方自由 \(n\ge2\) 都**有定义**（\(D\ne0\)）且等于 \(1_{\rm prime}\)。
则不可能。

*证明.* 对所有复合平方自由 \(n\)：值为 0 且分母非零 ⇒ \(N\) 在全部 \(r\ge2\)
上为零（分母非零由"有定义"保证）。由定理 B 的推论 A′（对 \(N\)）得
\(N(s_1,\dots,s_m)=0\)，即 \(N\) 在素点为零。若 \(D(s_1,\dots,s_m)\ne0\)，则
\(R\) 在素点为 0 ≠ 1；若 \(D(s_1,\dots,s_m)=0\)，则 \(R\) 在素点**无定义**。
两种情形都不是检测器。\(\square\)

### 1.6 有限 Dirichlet 多项式、指数多项式剖面、LRS `已证`

**(a) 有限线性组合** \(f(n)=\sum_{j}a_jd_{s_j}(n)\)：属定理 B 的一次特例。
等价地直接看：平方自由 \(n\) 上 \(f(n)=g(\Omega(n))\)，\(g(r)=\sum_ja_js_j^r\)
是指数多项式；\(g(r)=0\ \forall r\ge2\) 由引理 A′ 得 \(g\equiv0\)（含 \(g(1)=0\)）。

**(b) 指数多项式剖面/LRS 剖面**：设 \(g(r)=\sum_{j=1}^{J}p_j(r)\rho_j^{\,r}\)
（\(p_j\) 多项式，\(\rho_j\) 互异；这包含任意有限阶线性递推序列作为
\(\Omega\)-剖面）。若 \(g(r)=0\) 对所有 \(r\ge2\)，去掉 \(\rho_j=0\) 的项
（它们对 \(r\ge1\) 恒零），\(g\) 满足特征多项式为 \(\prod_j(x-\rho_j)^{\deg p_j+1}\)
的常系数递推，其常数项 \(c_0=\pm\prod_j\rho_j^{\deg p_j+1}\neq0\)。由递推式
\[
g(r)=\frac{g(r+D)-c_{D-1}g(r+D-1)-\cdots-c_1g(r+1)}{c_0}
\]
从尾部 \(\{r\ge2\}\) **反向**递推得 \(g(1)=0\)。故 \(g(\Omega(n))\) 不可能是
素性检测器（需要 \(g(1)=1\)）。`（反向递推是标准事实；此处给出完整两行证明。）`

**(c) \(f(n)\) 本身是 \(n\) 的 LRS**：设 \(f(n)=1_{\rm prime}\)（\(n\ge2\)）且
\(f\) 是 LRS。`[经典]` Skolem–Mahler–Lech 定理（特征 0）：LRS 的零集是有限个
完整算术级数之并 \(\cup\) 有限集。于是 \(Z(f)=\{\text{复合数}\}\cup\{\text{有限}\}\)
在某 \(N\) 后是有限个 AP 之并 \(U\)；取 \(D=\) 各周期的 lcm，\(U\) 在 \(+D\) 下
不变，故 \(f\) 最终 \(D\)-周期：\(f(n+D)=f(n)\)（\(n\ge N'\)；这一步用到
\(f\in\{0,1\}\)——零集周期对取值 \(\{0,1\}\) 的函数蕴含值周期，一般 LRS 不然）。
取素数
\(p\ge N'\)，反复用周期性得 \(f(p+pD)=f(p)=1\)，但 \(p+pD=p(1+D)\) 是复合数，
\(f=0\)，矛盾。故素性指示不是 LRS。`（本证明只需 SML 的"零集最终是有限个
AP 之并"部分。）`

---

## 2. 诚实边界：哪些放宽不成立

### 2.1 任意剖面函数 \(g(\Omega(n))\)：**可能**（平凡）`已证`

取 \(g(r)=1_{\{r=1\}}\)，则 \(f(n)=g(\Omega(n))=1_{\rm prime}\) 对所有 \(n\ge2\)
成立。所以"剖面函数"这一类**太广**，不可能有不可能性定理。定理 B 禁止的不是
剖面本身，而是**通过矩的表示**：多项式诱导的剖面恰为
\(\{r\mapsto P(s_1^r,\dots,s_m^r)\}\)，即 (1.4) 型指数多项式，它不能是
\(1_{\{r=1\}}\)。正确的表述是：**信息不缺（矩向量单射于 \(\Omega\)），缺的是
代数可表达性**（见 §4）。

### 2.2 解析/整函数型 \(H(d_1,\dots,d_m)\)：**可能**（插值反例）`已证，引经典`

设 \(m\ge2\)。点集 \(E=\{w_r=(1,2^r,\dots,m^r):r\ge1\}\subset\mathbb C^m\)
两两互异且无有限聚点，是**闭离散集**。`[经典]` Weil 整函数插值定理
（A. Weil, *Sur certains théorèmes de M. Cartan*, C. R. Acad. Sci. Paris
**200** (1935), 918–920；同卷另有主题不同的 Weil 注记 *Démonstration
topologique d'un théorème fondamental de Cartan*（ibid. **200** (1935),
518–520），引用时页码不可省略；姊妹篇 A. Weil, *L'intégrale de Cauchy et les
fonctions de plusieurs variables*, Math. Ann. **111** (1935), 178–182；现代
标准出处：Fornæss–Forstnerič–Wold 综述 *Holomorphic approximation*,
arXiv:1802.03924v3（其 ref [171] 即上述 Math. Ann. 条目）。注意：原刊扫描本
环境不可抓取，归属系**间接多源确认**（Zbl/JFM 记录 + 综述 + Audin 文档，见
`tmp/round42/referee-delta-audit.md` §F.2）；\(m\ge2\) 时闭离散集上
任意取值可被整函数实现）给出整函数 \(H:\mathbb C^m\to\mathbb C\) 使
\(H(w_1)=1,\ H(w_r)=0\ (r\ge2)\)。取实部 \(\operatorname{Re}H|_{\mathbb R^m}
:\mathbb R^m\to\mathbb R\)
实解析且满足同一组值。于是
\[
1_{\{n\text{ prime}\}}=H(d_1(n),\dots,d_m(n))\qquad(\text{全部平方自由 }n\ge2)
\]
成立。**结论：从"多项式"放宽到"解析/整函数"，不可能性立刻消失**——因为曲线
点是离散的，解析函数可以在其上任意插值。障碍是纯代数的（Zariski 闭包），
对解析函数类不存在。若要保住定理，必须坚持**有限次代数结构**
（多项式/有理/有限指数和），不能只说"解析"。

### 2.3 无穷矩级数 \(f(n)=\sum_{k\ge1}a_kd_k(n)\)

**(a) 指数衰减系数：不可能 `[已证]`。** 设存在 \(c>0\) 使
\(\sum_k|a_k|e^{ck}<\infty\)，且检测条件给出
\(g(r):=\sum_k a_kk^r\) 满足 \(g(1)=1,\ g(n)=0\ \forall n\ge2\)。对 \(|t|<c\)：
\[
\sum_k|a_k|\,k\,e^{k|t|}
=\sum_k\bigl(|a_k|e^{ck}\bigr)\,k\,e^{-(c-|t|)k}
\le\Bigl(\sup_k k e^{-(c-|t|)k}\Bigr)\sum_k|a_k|e^{ck}<\infty,
\]
故可绝对求和并交换次序：
\[
\sum_{k}a_k k e^{kt}
=\sum_{n\ge1}g(n)\frac{t^{n-1}}{(n-1)!}=g(1)=1\qquad(|t|<c).
\]
令 \(x=e^t\)：幂级数 \(\sum_{k\ge1}(a_kk)x^k\)（无常数项）对
\(|x|<e^c\) 绝对收敛（\(\sum(|a_k|e^{ck})\,k\,(|x|e^{-c})^k<\infty\)），
且在区间 \((e^{-c},e^c)\) 上恒等于 1。由恒等定理它在 \(|x|<e^c\) 上恒等于 1，
比较常数项得 \(0=1\)，矛盾。

**(b) 仅超多项式衰减（如 \(a_k=e^{-\sqrt k}\)，即 \(\sum|a_k|k^R<\infty\ \forall R\)）
：`[开放]`。** 上述证明在 \(t<0\) 处的交换需要
\(\sum|a_k|ke^{k|t|}<\infty\)，超多项式衰减不保证（\(e^{k|t|}\) 吃掉
\(e^{-\sqrt k}\)），论证失效。精确问题：
\[
\exists\,(a_k)\ \text{使}\ \sum_k|a_k|k^R<\infty\ \forall R\ \text{且}\
\sum_k a_kk^n=\delta_{n,1}\ \ (n\ge1)\ ?
\]
等价地：整 Dirichlet 级数 \(D(s)=\sum a_kk^{-s}\)（全平面收敛）能否在
\(s=-2,-3,\dots\) 全部为零而 \(D(-1)=1\)。有限截断总可解（Vandermonde 行满秩：
矩阵 \([k^n]_{n=1..N,\,k=1..M}\) 的 \(N\times N\) 子式非零），问题在于无限系
是否有满足衰减的解。**本文件未能证明或证否，标为开放。**（Müntz–Szász 型
稠密性只给逼近，不给精确无穷解；不在此断言其结论。）

---

## 3. 临界正定理

### 3.1 检测存在的精确刻画 `已证`

**定理 E（临界准则）.** 设 \(S\subseteq\{n\ge2: n\text{ 平方自由}\}\) 且 \(S\)
至少含一个素数，\(m\ge2\)，矩取经典整数矩 \(d_1,\dots,d_m\)。则存在多项式
\(P\) 使
\[
P(d_1(n),\dots,d_m(n))=1_{\{n\text{ prime}\}}\quad\forall n\in S
\]
**当且仅当** \(\Omega(S):=\{\Omega(n):n\in S\}\) 是**有限集**。

*证明.*
(⇐) 设 \(\Omega(S)=\{r_1,\dots,r_t\}\)。点
\(w_{r_i}=(1,2^{r_i},\dots,m^{r_i})\) 两两互异（第 2 坐标严格随 \(r\) 增）。
对 \(t\) 个互异点作多项式插值：对每对 \(i\ne j\) 取线性泛函
\(\ell_{ij}(x)=\langle w_{r_i}-w_{r_j},x\rangle\)，则
\(\ell_{ij}(w_{r_i})\ne\ell_{ij}(w_{r_j})\)；令
\[
L_i(x)=\prod_{j\ne i}\frac{\ell_{ij}(x)-\ell_{ij}(w_{r_j})}
{\ell_{ij}(w_{r_i})-\ell_{ij}(w_{r_j})},
\]
则 \(L_i(w_{r_i})=1,\ L_i(w_{r_j})=0\ (j\ne i)\)。取
\(P=\sum_i 1_{\{r_i=1\}}L_i\) 即可（因 \(S\) 含素数，某 \(r_i=1\)）。
(⇒) 若 \(\Omega(S)\) 无限：由 \(S\) 含素数，检测要求 \(\varphi_P(1)=1\) 且
\(\varphi_P(r)=0\) 对 \(S\) 中出现的无穷多个 \(r\ge2\)（复合 profile）。
但 \(\varphi_P(r)=\sum_\mu D_\mu\mu^r\)（整数矩 ⇒ \(\mu=\prod k^{a_k}>0\)
互异）。从这些零值中任取 \(t=\#\{\mu\ne0\}\) 个不同整数
\(r_1<\dots<r_t\)。若并非全 \(D_\mu=0\)，令
\(h(r)=\sum_{j}c_j\mu_j^r\) 遍历 \(c_j\ne0\) 的项（\(t'\le t\) 个互异正
节点），则 \(h(r)=\sum_j c_j e^{(\ln\mu_j)r}\) 是 \(t'\) 个互异实指数的
指数和：它是 \(\mathbb R\) 上的 Chebyshev 系统（等价地，正节点的广义
Vandermonde \([\mu_j^{r_i}]\) 非奇异，标准事实；亦可由反复 Rolle 得
"非零指数和的实零点个数 \(<\) 指数个数"）。于是 \(h\) 至多 \(t'-1\) 个
实零点，与 \(h(r_1)=\dots=h(r_t)=0\)（\(t\ge t'\) 个不同零点）矛盾。
故 \(D_\mu=0\ \forall\mu\ne0\)，从而 \(\varphi_P(1)=0\ne1\)，矛盾。\(\square\)

**推论（"恰好"的条件）.** 多项式检测的可能存在性**恰**由 profile 集的有限性
决定：有界 \(\Omega\le C\)（\(\Omega(S)\subseteq\{1,\dots,C\}\) 有限）⇒ 存在
（已知的 \(Q_C\) 是其中二次、且二次者唯一的特例——注意定理 E 只覆盖**平方自由
层** \(S\)；\(Q_C\) 在**整层** \(\{n\ge2:\Omega(n)\le C\}\)（含非平方自由数）
上的正确性来自 **[Q26] (2.4)**，其唯一性对每个 \(C\ge2\) 由 **U26
Theorem 1.1**（REPORT §2.27.3 Z6）证明）；无界（含全部平方自由数）
⇒ 不存在（定理 B）。这就是临界线：**有限 profile ⇔ 可检测；无限 profile ⇔
不可检测**（在 \(S\ni\) 素数的前提下；\(S\) 无素数时 \(P\equiv0\) 平凡正确）。

### 3.2 临界计数定理 `已证`（输入：Sathe–Selberg 经典渐近 `[经典]`）

设 \(B_P(x):=\{n\le x:\ n\text{ 平方自由},\ P(d_1(n),\dots,d_m(n))\ne
1_{\{n\text{ prime}\}}\}\)。

**定理 F（坏集至少素数那么多，且尖锐）.** 对任意固定 \(m\ge1\) 与多项式
\(P\)，存在 \(x_0=x_0(P,m)\) 使对 \(x\ge x_0\)
\[
\boxed{\ |B_P(x)|\ \ge\ \pi(x).\ }
\tag{3.1}
\]
且精确二分：

- **情形 B（P 在全部复合 profile 上为零）**：由定理 B，\(P\) 在素点也为零，
  故 \(B_P(x)=\{\text{素数}\}\)，**恰有 \(|B_P(x)|=\pi(x)\)**——(3.1) 取等号，
  尖锐。显式取等例：\(P=d_2^2-d_4\)（在所有平方自由数上恒零）。
- **情形 A（存在复合 profile \(r_0\ge2\) 使 \(P(w_{r_0})\ne0\)）**：所有
  平方自由 \(n\) 且 \(\Omega(n)=r_0\) 都坏，由经典渐近 `[经典]`
  （固定 \(r\) 情形属 **Landau 型**经典估计（Sathe–Selberg 在 \(r\) 固定时的
  退化），出处：Hardy–Wright *An Introduction to the Theory of Numbers*
  Thm 437；均匀版见 Montgomery–Vaughan *Multiplicative Number Theory I*
  §7.4 Thm 7.19——平方自由情形的生成因子满足 \(F(0)=1\)，故固定 \(r\) 的
  **主项常数为 1**（\(r=1\) 时即 \(\pi(x)\sim x/\log x\)，这一 sanity check
  决定性排除 \(6/\pi^2\)；10⁶ 处实算 \(\omega=1,2,3\)：78498 / 209867 /
  206964，与常数 1 的慢收敛一致，见 `tmp/round42/referee-delta-audit.md`
  §F.1）。\(r\) 固定时
  \(\#\{n\le x:\ n\text{ 平方自由},\ \omega(n)=r\}\sim
  \frac{x}{\log x}\frac{(\log\log x)^{r-1}}{(r-1)!}\)）
  \[
  |B_P(x)|\ \ge\ (1+o(1))\,\frac{x}{\log x}\,
  \frac{(\log\log x)^{r_0-1}}{(r_0-1)!}\ \ge\ \pi(x)
  \quad(\text{因 }(\log\log x)^{r_0-1}/(r_0-1)!\to\infty).
  \tag{3.2}
  \]

*证明.* 二分 exhaustive：要么 \(P\) 在某复合平方自由 \(n_0\) 上非零（取
\(r_0=\Omega(n_0)\ge2\)，情形 A），要么在全部复合平方自由数上为零（情形 B）。
情形 B 用定理 B；情形 A 用 profile 只依赖 \(\Omega\)（平方自由）⇒ 该 profile
的全部平方自由数都坏，再用经典渐近。两者对大 \(x\) 都 \(\ge\pi(x)\)。\(\square\)

**密度注记.** (3.1) 的比例 \(\pi(x)/x\sim1/\log x\to0\)：坏集密度为 0（情形 B
恰为素数），但计数在**素数尺度**上——任何多项式检测器的失败集至少和它想识别
的集合一样大。这是"临界"的定量含义。

**具体例（有界层检测器的全局失败）.** 对 \(C\ge2\) 的 \(Q_C\)：由 **[Q26]
(2.4)** 它在整层 \(\{n\ge2:\Omega(n)\le C\}\) 正确（定理 E 只给平方自由层的
插值检测器，此处引用系 Referee 更正）；但 \(\varphi_{Q_C}(r)\) 是正节点指数
多项式，主导项
使 \(\varphi_{Q_C}(r)\ne0\) 对一切大 \(r\)，故存在 \(R\ge2\) 使
\(\{n\le x:\text{平方自由},\Omega(n)\ge R\}\subseteq B_{Q_C}(x)\)，其计数
\(\sim\frac{6}{\pi^2}x\)：**\(Q_C\) 作为全局检测器在密度 \(6/\pi^2\) 的集合上
失败**。这定量解释了为什么 \(\Omega\)-限制（roughness）不可省略，也与定理 F
不冲突（定理 F 只给统一下界）。

---

## 4. 与筛法奇偶屏障的精确联系与区分

### 4.1 三类测试函数与它们的分辨力 `已证`

固定 \(z\ge2\)、\(x\ge1\)，sifted 集
\[
\mathcal S_z(x)=\{n\le x:\ n\text{ 平方自由},\ (n,P(z))=1\},\qquad
P(z)=\prod_{p\le z}p .
\]

**(a) 除法/筛权重类** \(\mathcal D_z:=\{f(n)=\Phi((1_{d\mid n})_{d\mid P(z)})\}\)
（含一切 Selberg/Brun 上界筛权重：\(w(n)=(\sum_{d\mid n,\,d\mid P(z)}\lambda_d)^2\)
展开后是 \(\mathbf1_{[d,e]\mid n}\) 的组合，属此类）。

**命题 G.** \(\mathcal D_z\) 中每个函数在 \(\mathcal S_z(x)\) 上是**常值**，
故分辨力为零：不能区分其中任何两个数，特别不能区分素数与半素数。

*证明.* 若 \(n\in\mathcal S_z(x)\) 则 \((n,P(z))=1\)，故对每个 \(d\mid P(z)\)
且 \(d>1\) 有 \(d\nmid n\)；除法向量 \((1_{d\mid n})\) 恒为 \((1,0,\dots,0)\)，
\(\Phi\) 取同一值。\(\square\)

（这是奇偶屏障的**信息论内核**：sifted 集内，筛权重类看不见任何东西。完整
经典陈述——上界筛不能给出正确常数的下界——见 `[经典]` Selberg 1947、
Iwaniec–Kowalski 2004 第 VII 章；本文件不重证。）

**(b) 矩多项式类** \(\mathcal P_m=\{n\mapsto P(d_1(n),\dots,d_m(n))\}\)。

**命题 H（中间分辨力）.** 在 \(\mathcal S_z(x)\) 上：
1. 矩向量 \(n\mapsto(1,2^{\Omega(n)},\dots,m^{\Omega(n)})\) 对 \(\Omega(n)\)
   **单射**（第 2 坐标严格增），故信息完备；
2. 若 \(\bigcup_{x\ge x_0}\mathcal S_z(x)\) 含**无界** profile（例如 \(z\)
   增长慢于任何 \(x^\varepsilon\)，如 \(z=\log x\)：每个 \(r\ge2\) 最终都被
   某 \(\mathcal S_z(x)\) 实现），则**不存在单个**
   \(P\in\mathcal P_m\) 对全部 \(x\ge x_0\) 正确——注意
   \(S^*=\bigcup_x\mathcal S_z(x)\ne\) 全部平方自由数，故定理 B 的**陈述**
   不直接适用；正确引用是**定理 E 的 (⇒) 方向**（\(S^*\) 含素数且
   \(\Omega(S^*)\) 无限；证明思路与定理 B 相同——每个 \(r\ge2\) 在 \(S^*\)
   中实现 ⟹ \(\varphi_P(r)=0\ \forall r\ge2\) ⟹ \(\varphi_P(1)=0\ne1\)；
   引用归属系 Referee 更正）；对单个固定 \(x\)，
   \(\Omega(\mathcal S_z(x))\) 总是有限，插值（定理 E）给出依赖 \(x\) 的
   \(P_x\)，但这些 \(P_x\) 不能统一为一个多项式；
3. 若 \(z=x^\alpha\)（\(\alpha\in(0,1)\)），则每个 \(n\in\mathcal S_z(x)\)
   的素因子均 \(>x^\alpha\)，故 \(x\ge n>x^{\alpha\Omega(n)}\)，即
   \(\Omega(n)<1/\alpha\)：取 \(C\ge1/\alpha\) 则**整层**
   \(\mathcal S_z(x)\subseteq\{\Omega\le C\}\)，此时**同一个固定多项式**
   \(Q_C\) 对全部 \(x\) 在整个 \(\mathcal S_z(x)\) 上正确（\(\alpha<1\) 时
   该层含无穷多素数；\(\alpha<1/2\) 时并含无穷多半素数——半素数
   \(pq\in\mathcal S_z(x)\) 要求 \(p,q>x^\alpha\) 且 \(pq\le x\)，即
   \(x>x^{2\alpha}\)，故 \(\alpha\ge1/2\) 时该层**不含任何**半素数；
   \(\alpha\ge1\) 时该层不含任何 \(n\ge2\)。筛权重仍常值——命题 G；
   「无穷多素数与半素数」括注的原表述在 \(\alpha\ge1/2\) 为假，系 Referee
   更正）。

*证明.* 1 显式；2 是定理 B/F；3 是 \(Q_C\) 的已证性质（有限 profile 插值，
定理 E 的特例）。\(\square\)

**(c) 矩全函数类** \(\mathcal M=\{n\mapsto G(d_1(n),\dots,d_m(n)):G\text{ 任意}\}\)：
由 1，\(G=\mathbf1_{\{x=(1,2,\dots,m)\}}\) 即是完全检测器，分辨力为 1。

于是得到**按分辨力严格分级的三层**。分辨力记号（Referee 更正后）：对固定
测试集 \(T\)（按 \(1_{\rm prime}\) 标定），令
\(\operatorname{pow}(\mathcal C;T):=\sup_{f\in\mathcal C}\rho(f;T)\)，
\(\rho(f;T)\) 为 \(f\) 在 \(T\) 上正确赋值的比例——**pow 相对测试集**，
不是函数类的绝对数值，跨集合的「成功/失败」按逐层陈述读（注意：这是分辨力
的比较，不是集合包含——\(\mathcal D_z\) 与 \(\mathcal P_m\) 建立在不同
数据源上，作为函数类互不包含）：
\[
\operatorname{pow}(\mathcal D_z;\mathcal S_z(x))=0\ \ (\forall x)
\ <\
\begin{array}{c}
\operatorname{pow}(\mathcal P_m;\mathcal S_z(x))=1\ \ (\forall x,\ \text{且层有界时同一个 }Q_C\text{ 覆盖全部 }x)\\
\operatorname{pow}(\mathcal P_m;S^*)=0\ (\text{无统一多项式})
\end{array}
\ <\
\operatorname{pow}(\mathcal M;T)=1\ \ (\forall T),
\tag{4.1}
\]
其中第一层由命题 G、第二层两端由命题 H-3 与定理 E(⇒)/F、第三层由 §4.1(c)
给出。

### 4.2 两个屏障逻辑独立 `已证`

**命题 I（独立性；语义统一为集合实例化——Referee 更正后）.** 记两个屏障的
集合实例化陈述：**筛法屏障在 \(T\) 上为真** := 筛权重类 \(\mathcal D_z\) 在
\(T\) 上分辨力为零；**代数屏障在 \(T\) 上为真** := 不存在矩多项式在 \(T\) 上
检测素数。两个方向在同一语义下各有显式集合：

1. **筛真 / 代假**：在有界层
   \(\mathcal S_z(x)\cap\{1\le\Omega\le C\}\) 上，筛权重类仍是常值（命题 G，
   因它是 \(\mathcal S_z(x)\) 的子集），分辨力为零；而矩多项式类在此层**成功**
   （\(Q_C\)）。故存在自然的集合使"筛法失败而矩多项式成功"：在该集合上代数
   屏障为假而筛法屏障为真。
2. **代真 / 筛假**（对称例，Referee 补）：取**未筛**测试集
   \(S=\{n\le x:\ n\text{ 平方自由}\}\)、筛参数 \(z=x\)。此时除法数据向量
   \((1_{d\mid n})_{d\mid P(x)}\) 编码 \(n\) 的完整素因子分解（平方自由
   \(n\le x\) 的素因子全部 \(\le x\)），故 \(\mathcal D_x\) **含素性检测器**
   （\(\Phi=\)「向量恰含两个 1」——两个 1 即 \(d=1\) 与 \(d=p\)，对应
   \(n\) 恰有一个素因子，即素数）：
   **筛法屏障在该集合上为假**；而矩多项式类在同一集合上不可检测
   （\(\Omega(S)\) 无限且 \(S\) 含素数，定理 E 的 (⇒) 方向）：
   **代数屏障为真**。
3. **稳健性半边（证明论语义，另行标注，不与 1–2 混用）**：定理 B 的证明只用
   "素数 \(\Omega=1\)、复合平方自由数取遍 \(r\ge2\)"，对素数的分布规律
   **零依赖**——即使给定素数的任何解析信息（甚至假设孪生素数猜想已证），该
   证明逐字不变。它是一个关于 moment 曲线的纯代数定理。

两者共同的深层来源都是 profile \(\Omega=1\) vs \(\Omega\ge2\)（"奇偶"味道），
但**机制不同**：筛法屏障是其权重类的**信息丧失**（sifted 集内数据恒同，由
构造决定）；代数屏障是矩多项式类的**描述力丧失**（信息完好、单射可恢复
\(\Omega\)，但多项式受 Zariski 闭包约束提取不出 \(1_{\{r=1\}}\)）。
方向 1–2 说明：在集合实例化语义下，**任一屏障的成立都不能作为另一屏障成立的
推论引用**——两个方向各有一个使「一真一假」的显式集合；方向 3 是关于证明
输入的稳健性陈述，独立于该语义。

### 4.3 本节不意味着什么（明确不夸大）

- **不证明、也不削弱孪生素数方向**：定理 B/F 只约束"一个多项式在全部平方自由
  整数上"的检测；它**不否定** \(Q_C\)+roughness 的策略——那是在有限 profile 层
  上使用检测器（定理 E 允许），正是 §3 的临界正面结果。四因子相关/ quartic-Walsh
  类的解析路线若在有界层上求值，与本文件完全相容。
- 不改进任何筛法上界常数，不构造任何新的筛权重，不涉及 \(H_1\)。
- §4(a) 只刻画除法数据类；经典奇偶屏障的完整解析版本是被引用的背景，
  不在本文件的证明范围内。

---

## 5. 开放问题（精确表述）

1. **无穷矩级数（§2.3(b)）**：是否存在超多项式衰减（非指数）的 \((a_k)\) 使
   \(\sum_k a_kk^n=\delta_{n,1}\) 对全部 \(n\ge1\)？等价：全平面收敛的整
   Dirichlet 级数 \(D(s)=\sum a_kk^{-s}\) 能否在 \(s=-2,-3,\dots\) 全为零而
   \(D(-1)=1\)？指数衰减已证不可能；此范围未决。**[仍开放]**（Referee 复核：
   截断解闭式 \(a_k=(-1)^{k+1}\binom Nk/k\) 随 \(N\) 指数爆炸、朴素取极限
   失败；Referee 独立尝试的 Hankel 正性 / 赋值泛函 / Carlson 型唯一性三条否证
   路线均失败，见 `tmp/round42/referee-delta-audit.md` §4.4）。
2. **有限层二次检测器唯一性的全 \(C\) 证明**：**[已解决——U26 Theorem 1.1]**
   （本条原标"开放"已过时，Referee 更正）。`docs/papers/unique-quadratic-prime-detector.md`
   对**每个 \(C\ge2\)** 证明了唯一性（两族剖面点的二次 poisedness 归纳；顶层
   仿射行列式闭式 \((-1)^{\lceil n/2\rceil}/(n+1)!\) 与 \(\pm1/C!\)），
   REPORT §2.27.3（Z6）已记「已证」；本笔记参考文献本已列出 U26，正文却仍写
   "本文件未做"，属内部不一致，现更正。本笔记 §1.4 签名类方法的推广建议已被
   U26 的 poisedness 路线取代，留作另一证明的备注即可。
3. **解析类的结构化子类**：在整函数插值反例（§2.2）之后，若对 \(H\) 加上
   乘性/增长阶/Dirichlet 级数结构等算术条件，是否存在仍可检测的非多项式类，
   或反而恢复不可能性？未研究。**[仍开放]**（仓库内无后续工作触及）。

---

## 6. 参考文献

- 本仓库：`docs/papers/no-global-polynomial-prime-detector.md`（N26，核心定理）、
  `docs/papers/detector-resolution-hierarchy.md`（本 delta 的论文成稿）、
  `docs/papers/quadratic-divisor-prime-detector.md`
  （[Q26] 有界层二次检测器 \(Q_C\)、(2.4) 整层正确性、SOS 次数 4）、
  `docs/papers/unique-quadratic-prime-detector.md`（[U26] Theorem 1.1 唯一性）、
  `docs/papers/divisor-moment-parity-detectors.md`（平方自由 Lagrange 检测器、
  prime-power no-go、G1–G3）。
- `[经典]` A. Skolem (1933), K. Mahler (1935), C. Lech, *A note on recurring
  series*, Ark. Mat. **2** (1953)：线性递推零集的结构（特征 0，SML）。
- `[经典]` A. Weil, *Sur certains théorèmes de M. Cartan*, C. R. Acad. Sci.
  Paris **200** (1935), 918–920：\(\mathbb C^m\ (m\ge2)\) 闭离散集上的整函数
  插值；姊妹篇 Math. Ann. **111** (1935), 178–182；现代出处 arXiv:1802.03924v3
  （归属间接确认，见 `tmp/round42/referee-delta-audit.md` §F.2）。
- `[经典]` 固定 \(\omega(n)=r\) 的平方自由计数
  \(\sim\frac{x}{\log x}\frac{(\log\log x)^{r-1}}{(r-1)!}\)（常数 1；
  Landau 型，Sathe–Selberg 的固定 \(r\) 退化）：Hardy & Wright,
  *An Introduction to the Theory of Numbers*, Thm 437；均匀版 H. L.
  Montgomery, R. C. Vaughan, *Multiplicative Number Theory I*, §7.4,
  Thm 7.19（**不得**写 \(6/\pi^2\)——Referee 实抓与 10⁶ 实算双重排除）。
- `[经典]` A. Selberg (1947) 上界筛；H. Iwaniec, E. Kowalski,
  *Analytic Number Theory* (2004), Ch. VII（奇偶屏障的经典陈述）。
- 被本文件明确排除的路线：AP-Walsh 条件归约（已撤回，见
  `docs/papers/divisor-moment-parity-detectors.md` §5–6）。
