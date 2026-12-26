# Round 27 prover：Stadlmann hybrid-support 的 \(M_2=kJ\)、\(K\)-terminal 与 \(k=49\) 状态空间

- 一手源：Julia Stadlmann, *Bounded gaps between primes*, arXiv:2608.31126v1 (2026-08-31, 34 pp)，
  <https://arxiv.org/abs/2608.31126>；本地 PDF/HTML/TXT 在
  `tmp/round26/stadlmann/sources/`；TeX 源 e-print（本次为核对公式下载）在
  `tmp/round27/prover/sources/stadlmann-src/Bounded_Gaps_2.0.tex`。
- 相关本地报告：`tmp/round26/stadlmann/stadlmann_report.md`。
- 本文件只写 `tmp/round27/prover/`。**只区分、不重算**分析数论的部分：
  下面 §1–§3 是 Definition 1/5、Lemma 1 证明、Section 5.1 的直接逐式核对或明确标出的修补；
  §4 的组合计数是本文件自己算的，不是论文结论；§5 列出仍缺的解析输入/数值证书。

> **状态**：arXiv:2608.31126v1 是预印本（arXiv 页面无 journal ref）。
> 我们只核对公式结构，不证明 \(H_1\le240\) 的最终数值特征向量（论文 p.34 没印出向量或矩阵）。

---

## 0. 速查结论

1. 对固定对称支撑 \(T_k(\delta,A,B,\varepsilon)=\bigsqcup_m S_m\)，Stadlmann 的带 \(k\) 倍 paired marginal 是
   \[
   \boxed{\ J(G,H)=\sum_{m,m'=1}^n
   \int_{\substack{s\in[0,1]^{k-1}\\ |s|\le \max\{A_m-\varepsilon,A_{m'}-\varepsilon\}}}
   \Bigl[\int_{\substack{u\in[0,1]\\ |s|+u\in[a_{m-1},a_m)}}G(s,u)\mathbf1_{S_m}(s,u)\,du\Bigr]
   \Bigl[\int_{\substack{v\in[0,1]\\ |s|+v\in[a_{m'-1},a_{m'})}}H(s,v)\mathbf1_{S_{m'}}(s,v)\,dv\Bigr] ds.
   \ }
   \tag{0.1}
   \]
   其中 \(a_m:=A_m+\varepsilon\)，而
   \(S_m:=\{t\in[0,1]^k:|t|\in[a_{m-1},a_m),\ \sum_{i\in I(t)}t_i\le B_{m,|I(t)|}\}\)，
   \(I(t)=\{i:t_i>\delta\}\)。注意区间条件作用于**总和** \(|s|+u\)，不是 \(u\) 本身；
   在 Definition 5 (p.4) 的原始三重积分写法里这一点最清楚。对于 \(F=\sum_i c_iG_i\)，
   \(J(F)=\sum_{m,m'} \mathcal J_{m,m'}(F,F)\)，而 Section 5.1 的
   \[
   (M_2)_{ij}=k(1-c_1)\,\mathcal J_{ij}\ \text{（paired marginal）}-k c_2\,\mathcal K_{ij},
   \qquad
   (M_1)_{ij}=\int_T G_i(t)G_j(t)\,dt .
   \tag{0.2}
   \]
   因此 \(F=\sum_i c_iG_i\) 时
   \(c^{\mathsf T}M_2c=k(1-c_1)J(F)-kc_2K(F)\)、\(c^{\mathsf T}M_1c=I(F)\)。
   在最终路线 \(c_1=c_2=0\) 下就是 \(M_2=kJ\)。

2. **\(K\) 的原文公式有一个不能按字面编码的缺陷。** Definition 5 (p.4) 的第三条限制里有
   \(t'_k\)，但积分测度只有 \(dt_1\cdots dt_k\)（没有 \(dt'_k\)；\(t'_k\) 既未积分也未固定）。
verifier 追加核对：p.31 的 \(M_2\) 第二行实际写的是 \(t'_k\)（不是 \(t'_i\)），而积分测度不含 \(dt'_k\)。这是未定义表达式，**不能直接实现**。同页第一行（\(J\) 项）还存在条件用 \(t_i,t'_i\)、积分函数/测度却用 \(t_k,t'_k\) 的下标不一致；自然修正是把两处都统一到最后的坐标 \(k\)。
   与 Lemma 1 证明（p.6 的无编号定义 \(K_i(F,G;B)\)，以及 p.6–7 对 \(\sum_i\mathcal K_i\) 的推导）
   相容的可编码版本是
   \[
   \boxed{\ K_\partial(F):=\sum_{m=1}^n
   \int_{S_m\cap\{|t_{\hat k}|>A_m-\varepsilon\}}F(t)^2\,dt,
   \qquad t_{\hat k}=(t_1,\dots,t_{k-1}).
   \ }
   \tag{0.3}
   \]
   对基函数（双线性形式）把 \(F^2\) 换成 \(G_iG_j\)。在 Definition 5 原来的
   \((m,m')\) 写法中，这相当于把 \(K\) 域中最后一个 \(t'_k\) 改为 \(t_k\)：
   因壳层 \(S_m\) 两两不交，\(m\ne m'\) 项为空，只剩 \(m=m'\) 的对角项。
   最终路线 \(c_2=0\)，\(K\) 不进入数值判定；但一般 minorant 的 \(c_2>0\) 需要这一修补。
   详见 §2。

3. **退化**：去掉 \(B\)-caps 后 \(\delta\) 自动无关（它只通过 cap 进入支撑）；再令
   \(\varepsilon\to0\)、用一层或多层壳覆盖整个单纯形 \(\{|t|\le S\}\)，则 (0.1) 变为
   \[
   J(F)=\int_{\{|s|\le S\}}
   \Bigl(\int_0^{S-|s|}F(s,u)\,du\Bigr)^2ds,
   \quad
   \text{从而 }M_k(F)=\frac{kJ(F)}{I(F)}
   \]
   即普通 Maynard–Tao 的 \(k J_1/I\)。这是**\(\varepsilon\to0\) 的极限**：有限 \(\varepsilon\) 时 (0.1) 的
   \(|s|\le\max(A_m-\varepsilon,A_{m'}-\varepsilon)\) 截去一个宽度 \(O(\varepsilon)\) 的边条，
   \(K_\partial\) 正是那个边条项；不能声称有限 \(\varepsilon\) 下与普通 simplex 逐点相同。§3 给出推导和一个小核对。

4. **\(k=49\) 的状态空间**：Round26 的朴素 active-set+inclusion-exclusion 计数是
   \(2^{49}\approx5.6295\times10^{14}\) 个 active sets、总共 \(3^{49}\approx2.393\times10^{23}\) 个项，
   不可行。利用对称性后，“外层次数”可压到 \(O(k^2)\)，但真正的整表递推状态仍大：
   \(D=19\) 时有 \(146\,785\) 个对称单项式状态（\(\le2D\)），
   \(785\,350\) 个 \((\lambda,b)\) 状态；\(D=21\) 时分别为 \(313\,065\) 和 \(1\,751\,584\)。
   若把 Section 5.2 的 \(m=0,\dots,35\) 与 δ-多项式系数 \(i\) 也显式展开，粗略则是
   \(2.26\times10^9\)（\(D=19\)）或 \(5.26\times10^9\)（\(D=21\)）个有理数表项。
   这不是数学上的不可能；但它是很大的工程。Stadlmann p.2 自己说 degree≤21 的
   矩阵计算已“can still take days”，且代码没有附在 v1。详见 §4。

---

## 1. 输入参数和壳层

以下全部使用 Definition 1（p.3）的记号：
\[
-\varepsilon=A_0<A_1<\cdots<A_n<\frac12-\varepsilon,\qquad
a_m:=A_m+\varepsilon,
\]
\[
\delta<B_{j,m}\le B_{j,m+1}\le B_{j,m}+\delta,
\qquad m\le\lfloor1/\delta\rfloor.
\tag{1.1}
\]
定义 \(I(t):=\{1\le i\le k:t_i>\delta\}\)，以及
\[
\boxed{\ S_j:=\{t=(t_1,\dots,t_k)\in[0,1]^k:
 |t|=\sum_i t_i\in[a_{j-1},a_j),\quad
 \sum_{i\in I(t)}t_i\le B_{j,|I(t)|}\ \}\ }
\tag{1.2}
\]
则 \(T_k=\bigsqcup_{j=1}^nS_j\)（半开区间给出不相交；边界零测度不影响积分）。
注意 (1.2) 的第二个条件只看 \(t_i>\delta\) 的大坐标；\(t_i\le\delta\) 的小坐标不进入该 cap。
并且由 \(B_{j,m}\le B_{j,m+1}\)，若 \(I'\subset I(t)\)，也自动有
\(\sum_{i\in I'}t_i\le B_{j,|I'|}\)。

最终参数（§6.2, p.34）：\(k=49,n=1,\varepsilon=0.0075,A_1=0.253,\delta=0.028\),
\(B_{1,1}=B_{1,2}=0.15,B_{1,m}=0.17\ (m\ge3)\)；所以
\(I(t)\) 的条件是 \(|I(t)|=0,1,2\) 时和 \(\le0.15\)，\(|I(t)|\ge3\) 时和 \(\le0.17\)。
这里 \(|t|\in[0,0.2605)\)。以下一般公式允许 \(n>1\)。

---

## 2. 精确的 \(M_1,M_2,J,K\) 公式

### 2.1 \(M_1\)

对支撑上的对称函数 \(G,H\)（约定在 \(T_k\) 外为零），
\[
\boxed{\ (M_1)_{ij}=\sum_{m=1}^{n}\int_{S_m}G_i(t)G_j(t)\,dt,
\qquad
I(F)=\sum_{m=1}^{n}\int_{S_m}F(t)^2\,dt.\ }
\tag{2.1}
\]
若基函数 \(G_i\) 是 \(\mathbb R^k\) 上的多项式而不自动“support=T”，就乘上
\(\mathbf1_{S_m}\)（或约定 \(G_i\) 已按 \(T_k\) 外零延拓）。这等于 Round26 的 M1。

### 2.2 Paired marginal \(J\)（Definition 5，p.4）

Definition 5 的三重积分（完全照抄其条件）是：对对称 \(F\)，
\[
J(F;\delta,A,B,\varepsilon)=
\sum_{m=1}^n\sum_{m'=1}^n
\int_{\substack{t_1+\cdots+t_{k-1}\le \max\{A_m-\varepsilon,A_{m'}-\varepsilon\}\\
t_1+\cdots+t_{k-1}+t_k\in[a_{m-1},a_m)\\
t_1+\cdots+t_{k-1}+t'_k\in[a_{m'-1},a_{m'})}}
F(t_1,\ldots,t_{k-1},t_k)\,
F(t_1,\ldots,t_{k-1},t'_k)\,
dt_1\cdots dt_{k-1}dt_kdt'_k .
\tag{2.2}
\]
这里 (和所有下面的公式一样) \(F\) 在 \(T_k\) 外为零；所以“\(F(s,u)\ne0\)”自动要求
\((s,u)\in S_m\) 的 active-set cap。用 \(s=(t_1,\dots,t_{k-1})\) 写开就是可直接编码的两层形式：
\[
\boxed{\ 
\begin{aligned}
J(G,H)
&=\sum_{m,m'=1}^n
 \int_{\substack{s\in[0,1]^{k-1}\\ |s|\le M_{m,m'}}}
 \mathcal I_m(G;s)\,\mathcal I_{m'}(H;s)\,ds,\\
\mathcal I_m(G;s)
&:=\int_{\substack{u\in[0,1]\\ a_{m-1}\le |s|+u<a_m}}
 G(s,u)\,
 \mathbf1_{\bigl\{\sum_{r\in I(s,u)}t_r\le B_{m,|I(s,u)|}\bigr\}}\ du,\\
&\hspace{25mm}t=(s,u),\qquad I(s,u)=\{r\in\{1,\dots,k-1\}:s_r>\delta\}
 \cup\bigl(\{k\}\ \text{if }u>\delta\bigr),\\
M_{m,m'}&:=\max\{A_m-\varepsilon,\ A_{m'}-\varepsilon\}.
\end{aligned}
\ }
\tag{2.3}
\]
对二次型 \(J(F)=J(F,F)\)；这里把两因子写成 \(G,H\) 是为了直接得到矩阵
\((M_2)_{ij}\)。注意：

- 不是把 \(u\) 直接从 \(A_{m-1}\) 积到 \(A_m\)：壳层区间是 \(s+u\) 的总和区间
  \([a_{m-1},a_m)\)。等价地，固定 \(s\) 时 \(u\) 的限为
  \([a_{m-1}-|s|,a_m-|s|]\) 与 \([0,1]\) 的交。
- 外层上限 \(M_{m,m'}\) 里用的是 \(A_m-\varepsilon\)，不是 \(a_m=A_m+\varepsilon\)。
  后者是边条，进入 \(K_\partial\) 与证明的误差；见 §3。
- \(I(s,u)\) 和 cap 是“每个 active set”的精确约束；积分器可按
  \(I_0=\{r<k:s_r>\delta\}\)（由对称性只用它的基数、或在使用一般基时用实际集合）
  与 \(u>\delta\) 的布尔值分成 \(2\cdot2=4\) 类，再在每类内套总和区间和 cap。
- 若把 \(B\)-caps 继续留着，以上已经完整；若用 \(F\) 只在 \(T\) 上给定，则 \(\mathbf1\) 可以省。

**双线性形式完全写开**（直接替换 (2.3)）：
\[
\mathcal J_{m,m'}(G,H)
=\int_{\substack{s\in[0,1]^{k-1}\\ |s|\le M_{m,m'}}}
\int_{\substack{u\in[0,1]\\ |s|+u\in[a_{m-1},a_m)}}
\int_{\substack{v\in[0,1]\\ |s|+v\in[a_{m'-1},a_{m'})}}
G(s,u)H(s,v)\,
\mathbf1_{S_m}(s,u)\mathbf1_{S_{m'}}(s,v)\,
du\,dv\,ds.
\tag{2.4}
\]
于是
\[
\boxed{\ 
(M_{2,J})_{ij}=k(1-c_1)\sum_{m,m'=1}^{n}\mathcal J_{m,m'}(G_i,G_j),
\ }
\tag{2.5}
\]
且 \(F=\sum_i c_iG_i\) 时
\(\sum_{ij}c_ic_j(M_{2,J})_{ij}=k(1-c_1)J(F)\)。

### 2.3 \(K\)-terminal：原文的缺陷、正确修补、证明级定义

**原文（Definition 5, p.4）字面为**
\[
K_{\rm printed}(F)=\sum_{m,m'=1}^n
\int_{\substack{t_1+\cdots+t_{k-1}>\max\{A_m-\varepsilon,A_{m'}-\varepsilon\}\\
t_1+\cdots+t_{k-1}+t_k\in[a_{m-1},a_m)\\
t_1+\cdots+t_{k-1}+t'_k\in[a_{m'-1},a_{m'})}}
F(t_1,\ldots,t_k)^2\,dt_1\cdots dt_k.
\tag{2.6}
\]
**这一写法不是良定义的积分**：积分变量是 \(t_1,\dots,t_k\)，没有 \(dt'_k\)，\(t'_k\) 也未固定。
p.31 的 \((M_2)_{ij}\) 第二行（\(K\)-项）实际写的是 \(t'_k\) 但测度 \(dt_1\cdots dt_k\)；同页第一行（\(J\)-项）的条件用 \(t_i,t'_i\)，积分函数/测度却用 \(t_k,t'_k\)，也有下标不一致；
所以不能机械照抄成可运行代码。Stadlmann 的证明从未直接使用 \(K_{\rm printed}\)；
Lemma 1 证明使用的是（p.6，无编号显示）：
\[
J_i(F,G;B)=\int_{\substack{t\in\mathbb R_{\ge0}^k\\ \sum_{r\ne i}t_r<B}}
F(t_1,\dots,t_{i-1},t_i,t_{i+1},\dots,t_k)\,
G(t_1,\dots,t_{i-1},t'_i,t_{i+1},\dots,t_k)\,
dt'_i\,dt_1\cdots dt_k,
\tag{2.7}
\]
\[
K_i(F,G;B)=\int_{\substack{t\in\mathbb R_{\ge0}^k\\ \sum_{r\ne i}t_r>B}}
F(t_1,\dots,t_k)\,G(t_1,\dots,t_k)\,
dt_1\cdots dt_k.
\tag{2.8}
\]
这两式没有自由的 \(t_i'\)（\(J_i\) 的 \(t_i'\) 有 \(dt_i'\)；\(K_i\) 根本没有第二个变量）。

**从证明得到可编码的 \(K_\partial\)。** 证明先把 \(F\) 分成壳层 \(F=\sum_j F_j\)、\(F_j:=F\mathbf1_{S_j}\)，
并使用阈值
\[
B^*_{j,j'}=(1-\varepsilon_0)\max\{A_j-\varepsilon,A_{j'}-\varepsilon\}
\tag{2.9}
\]
（p.6；Definition 5/p.31 把 \((1-\varepsilon_0)\) 吸收为 1）。最终不等式用的是
\(\sum_{i=1}^k\mathcal K_i\)，其中 \(\mathcal K_i\) 来自 \(\sum_{j,j'}K_i(F_j,F_{j'};B^*_{j,j'})\)。
由于 \(S_j\cap S_{j'}=\varnothing\)（\(j\ne j'\)），\(F_jF_{j'}=0\)，只有 \(j=j'\) 项：

\[
\sum_{i=1}^k\sum_{j,j'}K_i(F_j,F_{j'};B^*_{j,j'})
=\sum_{i=1}^k\sum_{j=1}^n
 \int_{S_j\cap\{\sum_{r\ne i}t_r>(1-\varepsilon_0)(A_j-\varepsilon)\}}F(t)^2\,dt
\ =\ k\sum_{j=1}^n
 \int_{S_j\cap\{|t_{\hat k}|>(1-\varepsilon_0)(A_j-\varepsilon)\}}F(t)^2\,dt,
\tag{2.10}
\]
最后一步用 \(F\) 对称（每个 \(i\) 的积分相同）。故定义
\[
\boxed{\ 
K_\partial(F):=
\sum_{m=1}^{n}\int_{\substack{t\in S_m\\ |t_{\hat k}|>A_m-\varepsilon}}
F(t)^2\,dt,
\qquad t_{\hat k}=(t_1,\dots,t_{k-1}),
\ }
\tag{2.11}
\]
以及双线性版
\[
\boxed{\ 
(M_{2,K})_{ij}:=k\,c_2\sum_{m=1}^{n}\int_{\substack{t\in S_m\\ |t_{\hat k}|>A_m-\varepsilon}}
G_i(t)G_j(t)\,dt.
\ }
\tag{2.12}
\]
这就是可编码的 \(K\)-terminal。等价地，(2.6) 若将第三个条件中的 \(t'_k\)
**改为同一个 \(t_k\)**，则因为总和壳层不相交，\(m\ne m'\) 的项自动为 0，剩下正是 (2.11)。
这是与 Lemma 1 证明的 \(K_i\) 以及 p.6 的 \(\sum_i\mathcal K_i\) 相容的读法
（除非作者另有未公开的重新定义）。
(严格地，证明级阈值还有因子 \((1-\varepsilon_0)\) 在 \(B^*\) 中；Definition 5/p.31 取 \(\varepsilon_0=0\)。
若按证明的有限 \(\varepsilon_0\) 实现，把 (2.11)–(2.12) 的 \(A_m-\varepsilon\) 换成
\((1-\varepsilon_0)(A_m-\varepsilon)\) 即可；差为证明中由 \(\varepsilon_4\) 吸收的边界项。)

> **重要但有限的保留。** 我们只能从原文的 *证明* 逐式推出 (2.11) 是应当实现的对象；
> 原文 p.4/p.31 没有明说“这里把 \(t'_k\) 改成 \(t_k\)”的勘误。这个修补在最终
> \(c_2=0\) 路线完全无关；若将来要用 \(c_2\ne0\) 的 Harman minorant，必须先向作者确认
> 或在文稿中声明这是 proof-consistent correction。

### 2.4 总矩阵

由 (2.1), (2.5), (2.12)：
\[
\boxed{\ 
(M_2)_{ij}=k(1-c_1)\sum_{m,m'=1}\mathcal J_{m,m'}(G_i,G_j)
-k c_2\sum_{m=1}^n\int_{\substack{t\in S_m\\ |t_{\hat k}|>A_m-\varepsilon}}
G_i(t)G_j(t)\,dt,
\qquad
(M_1)_{ij}=\sum_m\int_{S_m}G_iG_j.
\ }
\tag{2.13}
\]
于是 \(F=\sum_i c_iG_i\) 有恒等式
\[
\boxed{\ 
\frac{c^{\mathsf T}M_2c}{c^{\mathsf T}M_1c}
=\frac{k(1-c_1)J(F)-kc_2K_\partial(F)}{I(F)}.
\ }
\tag{2.14}
\]
最终路线 \(c_1=c_2=0\) 即
\[
(M_2)_{ij}=k\sum_{m,m'}\mathcal J_{m,m'}(G_i,G_j),\qquad
\frac{c^{\mathsf T}M_2c}{c^{\mathsf T}M_1c}=k\frac{J(F)}{I(F)}.
\tag{2.15}
\]
这正是 Proposition 1 (p.5) 的 \(>1\) 判据。注意所有因子 \(k\) 已经在 (2.13) 的
\(M_2\) 公式外层；Definition 5 的 \(J\) 没有额外的 \(k\)。

### 2.5 编码伪代码（按 (2.3)–(2.4)）

对每一对壳层 \(m,m'\) 和每一项 \((G_i,G_j)\)：

```text
for m in 1..n:
  for mp in 1..n:
    M = max(A[m]-eps, A[mp]-eps)
    for (active set I0 of shared s coordinates) / by |I0| if using symmetry:
      for flag_u in {0,1} (u > delta), flag_v in {0,1}:
        region on s,u,v:
          0 <= s_r <= 1,  sum(s) <= M
          flag_u=1: u >= delta else 0<=u<=delta
          flag_v=1: v >= delta else 0<=v<=delta
          a[m-1] <= sum(s)+u < a[m]
          a[mp-1] <= sum(s)+v < a[mp]
          sum_{r in I0} s_r + flag_u*u <= B[m, |I0|+flag_u]
          sum_{r in I0} s_r + flag_v*v <= B[mp, |I0|+flag_v]
        integrate G_i(s,u) G_j(s,v) over this polytope.
```

其中 \(a_m=A_m+\varepsilon\)。把所有 \(I_0\)（或对称压缩后的 \(|I_0|\)）、
四个 flag、所有 \((m,m')\) 相加就是 \(\sum_{m,m'}\mathcal J_{m,m'}(G_i,G_j)\)。
每个块的被积函数是多项式；积分可交给 Round26 的 clipped-simplex kernel 或 Section 5.2 的递推。
注意这一段是**编码结构**，本身不是对数论估值的证明；见 §5。

---

## 3. 退化为普通 simplex 的精确核对

### 3.1 去掉 caps、取极限 \(\varepsilon\to0\)

**去掉 \(B\)-caps**（即令所有 \(B_{j,m}\) 都不起约束），则 \(\delta\) 不再出现在任何条件里
（它只用于 \(I(t)\) 的定义，而 cap 已删），所以可同时取 \(\delta=0\)。为简单取 \(n=1\) 或任意
外壳分割 \(0=A_0<A_1<\cdots<A_n=S\le1\)，并先保持 \(\varepsilon>0\)。则
\[
S_j=\{t\in[0,1]^k: a_{j-1}\le |t|<a_j\},\qquad
T_k=\{t\in[0,1]^k: |t|<S+\varepsilon\}.
\]
令 \(\varepsilon\to0\)（或看 \(\varepsilon\) 的误差界）。对任意固定 \(s\)，若 \((s,u)\in S_m\)，则
\(|s|+u<A_m+\varepsilon\)，即 \(|s|<A_m+\varepsilon-u\le A_m+\varepsilon\)。
当 \(\varepsilon\to0\)，外层条件 \(|s|\le\max(A_m-\varepsilon,A_{m'}-\varepsilon)\)
在所有 \(u\) 满足的区域内最终自动成立（有限 ε 时有宽度 \(O(\varepsilon)\) 的边条）。
所以 (2.3) 中先对 \(u,v\) 在壳层上求和，得到对固定 \(s\) 的完整边际：
\[
\lim_{\varepsilon\to0}J_\varepsilon(F)
=\sum_{m,m'}\int_{\{ |s|\le S\}}
\int_{\substack{u\ge0\\ |s|+u\le S}}F(s,u)\,du\,
\int_{\substack{v\ge0\\ |s|+v\le S}}F(s,v)\,dv\,ds
=\int_{\{|s|\le S\}}
\Bigl(\int_0^{S-|s|}F(s,u)\,du\Bigr)^2ds.
\tag{3.1}
\]
这里用了 \(F\) 在 \(\{|t|\le S\}\) 外为 0，以及所有壳层覆盖 \([0,S)\)。
于是
\[
\lim_{\varepsilon\to0}M_k(F)=\frac{k J_1(F)}{I(F)},\qquad
J_1(F)=\int_{\{|s|\le S\}}\Bigl(\int_0^{S-|s|}F(s,u)\,du\Bigr)^2ds.
\tag{3.2}
\]
若取 \(S=1\)，这就是 Maynard–Tao/Round17 的 \(k J_1/I\)；若只是 \(S<1\)，则是同一单纯形按整体尺度 \(S\) 缩放后的公式。
这里没有用 \(F\) 的对称性来得到 (3.1) 的等式；它逐项对壳层和成立。

**有限 \(\varepsilon\) 的边条。** 在 \(\varepsilon>0\) 时 (2.3) 的外层上限是
\(\max(A_m-\varepsilon,A_{m'}-\varepsilon)\)，而不是 \(\max(A_m+\varepsilon,A_{m'}+\varepsilon)\)。
所以它丢掉了满足 \( |s|>A_m-\varepsilon\) 的薄区域；其 \(s\)-测度至多 \(O(\varepsilon)\)（边界）。
(2.11) 的 \(K_\partial\) 正是这个边条上的平方积分（外面乘 \(kc_2\)）。
在 \(\varepsilon\to0\) 时 \(|t|\le A_m+\varepsilon\) 且 \(|s|>A_m-\varepsilon\)
要求 \(|t|-|s|=t_k<2\varepsilon\)，故其体积 \(\to0\)；若 \(F\in L^2\)，由控制收敛
\(K_\partial\to0\)。因此“\(M_2\to kJ\)”只在极限意义成立；说有限 ε 的 (2.3) 等于普通
\(J\) 会是错的。

### 3.2 一个可核算的小检查（\(k=2\)）

取 \(k=2,S=3/5,\varepsilon=0,\delta=0\),无 caps，三层壳
\[
A_0=0,\quad A_1=1/5,\quad A_2=2/5,\quad A_3=3/5,
\]
以及 \(F(s,u)=s+u\) 在 \(0\le s+u\le S\) 上（其余为 0）。则 (2.2) 或 (3.1) 给出
\[
J(F)=\int_0^{3/5}\Bigl(\int_0^{3/5-s}(s+u)\,du\Bigr)^2ds
=\int_0^{3/5}\frac{(9/25-s^2)^2}{4}\,ds
=\frac{162}{15625}.
\]
直接用 (2.3) 的壳层和（把 \(s+u\) 与 \(s+v\) 分别落在各壳中，外层条件
\(s\le\max(A_m,A_{m'})\) 在 \(s+u,s+v\le3/5\) 时自动满足）逐段积分得到同一个
\(162/15625\)；我们用数值求积也得到差分 \(<1.5\times10^{-15}\)。这个检查验证了
“壳层条件的区间对象是总和 \(s+u\)”这一容易写错的点。

---

## 4. \(k=49\) 的 DP/递推状态空间

状态空间不是论文显式给出的；以下是**本文件的组合计数**（脚本
`state_space_counts.py`，输出 `state_space_counts_output.txt`），
用 \(\delta=0.028\Rightarrow \lfloor1/\delta\rfloor=35\) 以及
\(k=49>2D\)（分区长度不受限）。它们是**规模估计**，不是运行时间定理。

### 4.1 朴素 active-set + inclusion-exclusion（Round26 backend）

Round26 后端对所有 \(I\subseteq\{1,\dots,k\}\) 枚举，再对 \(k-|I|\) 个小坐标用
\(2^{k-|I|}\) 个 inclusion-exclusion mask。因此总项数
\[
\sum_{I}2^{k-|I|}
=\sum_{m=0}^{k}\binom{k}{m}2^{k-m}
=3^k.
\]
对 \(k=49\)：
\[
2^{49}=562\,949\,953\,421\,312\approx5.63\times10^{14},
\qquad
3^{49}=239\,299\,329\,230\,617\,529\,590\,083\approx2.393\times10^{23}.
\]
这条路线在 k=49 **完全不可行**（仅枚举就超过任何现实内存/时间）；Round26 的后端只可当
小 k 参考。仅用对称性把“具体 active 子集”压成“大坐标个数” \(m\) 与
“小坐标 inclusion-exclusion mask 大小” \(s\)（\(m+s\le k\)），外层类型数为
\[
\frac{(k+1)(k+2)}2=1275.
\tag{4.1}
\]
这 1275 只是外层类型计数，**不是**完整的数值状态空间：每个类型还要做多项式矩/壳层积分。
对 \(J\) 还要多一个被选出的第 \(k\) 坐标和它的两个 flag（见 §2.5），同样是 \(O(k)\) 量级。

### 4.2 多项式/递推状态规模

论文的 basis（Section 5.1, p.31）是
\[
\mathcal B_D=\{\,p(t)^2(1-|t|)^b:\ p\ \text{对称多项式},\ \deg p=a,\ 2a+b\le D\,\}.
\tag{4.2}
\]
用分区数 \(p(d)\) 作规模估计（\(D\le27<49\)，所以 \(k\) 不截断分区）：

| 量 | \(D=19\)（§5.2 的 `B19`） | \(D=21\)（引言 p.2 的 degree \(\le21\)） | \(D=27\)（Polymath 旧 B27，对照） |
|---|---:|---:|---:|
| 对称单项式 \(\deg\le D\) 的个数 \(\sum_{d\le D}p(d)\) | 2,087 | 3,506 | 14,742 |
| 形式生成元 \(\mathcal B_D\) 的个数 \(\sum_{2a\le D}p(a)(D-2a+1)\) | 568 | 846 | 2,526 |
| 对称矩阵 \((M_1)\) 的自由项 \(\frac{N(N+1)}2\) | 161,596 | 358,281 | 3,191,601 |
| 对称单项式 \(\deg\le2D\) 的个数 | 146,785 | 313,065 | 2,533,589 |
| \((\lambda,b)\) 状态：\(|\lambda|+b\le2D\) | 785,350 | 1,751,584 | 15,877,562 |
| 全部 \((m,i)\) 表项（若显式存：\(m=0..35,\ i\le k+|\lambda|+b\)） | 2,257,415,640 | 5,256,334,224 | 53,742,052,728 |

（表前两列包含预印本 p.2 与 p.31 的 \(D=21\) vs \(B_{19}\) 内部歧义；两种都列，不采信某一个。
\(\mathcal B_D\) 计数把 \(p\) 当作 degree \(a\) 的对称多项式基；若按“所有 \(\deg\le a\)”重复计数会更大。
表是上界/规模感知，不是严谨的线性无关维数定理。）

**为什么这些状态够用（若做 Section 5.2 的递推）**：该节定义
\[
\int_{T_s(k)} t_1^{a_1}\cdots t_k^{a_k}(1-|t|)^b\,dt
 =\sum_{i=0}^{k+|\alpha|+b}C_{m,i}(k,\alpha,b)\delta^i,
\]
\[
\int_{T_b(k)} \cdots=\sum_i D_{m,i}(k,\alpha,b)\delta^i,
\qquad m=\lfloor1/\delta\rfloor.
\tag{4.3}
\]
两个 \(\mathcal B_D\) 元素的乘积展开后的单项式满足 \(|\lambda|+b\le2D\)；对称性允许
把指数向量 \(\alpha\) 换成其排序（分区 \(\lambda\)），于是上表的
\((\lambda,b)\) 状态就是这些递推需要存储的主状态。\(m\) 与 \(i\) 是 (4.3) 的
系数下标。k=49 时 \(i\le k+|\lambda|+b\)，因此最后一行的计数据此而来：
\[
\sum_{\lambda,b:|\lambda|+b\le2D}
 36\,(k+|\lambda|+b+1)\quad
 =\text{上表“全部}(m,i)\text{表项”}.
\tag{4.4}
\]
（这里把 \(m=0,\dots,35\) 都算了；只算目标 \(m=35\) 可以少一个因子36，但递推内部
通常仍需要其依赖的 \(m\) 层。）

**不建议做的无对称展开**：若不把指数向量商掉置换对称性，\(\deg\le2D\) 的普通单项式数为
\[
\binom{49+38}{38}=6\,625\,143\,108\,704\,848\,953\,788\,550\quad(D=19),
\]
\[
\binom{49+42}{42}=158\,195\,490\,327\,367\,003\,067\,292\,450\quad(D=21),
\]
完全不可行。因此 DP 必须以对称多项式/分区作为状态，而不是指数向量。

### 4.3 结论：可行/不可行

- **不可行**：直接照 Round26 的 \(2^k\) active-set + \(2^{k-|I|}\) inclusion-exclusion；
  \(k=49\) 时 \(2^{49}\) 个 active sets、\(3^{49}\) 个项。
- **有条件可行**：Section 5.2 的递归 + 对称性把状态降到上表量级。仅 \((\lambda,b)\)
  状态就在 \(7.9\times10^5\)（D19）/\(1.75\times10^6\)（D21）量级，且 Section 5.2 的
  完整显式 \((m,i)\) 系数表更大（约 \(2.3\times10^9\)/\(5.3\times10^9\) 个有理数）。
  论文 p.2/p.31 自述 degree≤21 的 matrix entries 计算“can still take days”且耗内存；
  这说明它是实质性的工程，不是瞬间可算，但**不是数学上的不可行**。
- **本仓库状态**：Round26 只完成了小 k 的 M1 backend；M2/J 的双层积分与 K 尚未实现。
  目前没有 \(k=49\) 的 \(M_1,M_2\)、有理向量 \(c\) 或数值比值的任何已核验证书。
  所以不能从这些计数声称 \(H_1\le240\) 已在本地复核。

---

## 5. 已核对 / 待证 / 待实现 清单（严格区分）

**已逐式核对（只读原文并推导）**

- Definition 1 的 \(T_k(\delta,A,B,\varepsilon)\)，Definition 2 的 \(Q,Q^*\)，Final params p.34。
- Definition 5 的 \(I,J\) 以及 p.31 \((M_1),(M_2)\) 中的 paired marginal 公式；
  (2.3)–(2.5), (2.13)–(2.15) 是逐式重写/代数整理。
- 发现并记录了 \(K\) 在 Definition 5 与 p.31 中的 \(t'_k\)/测度不匹配；
  Lemma 1 证明中 \(K_i\) 与 (2.10) 的 shell-diagonal 推导给出一致修补 (2.11)–(2.12)。
  这是“proof-consistent correction”，不是原文已印出的勘误。
- 退化 (3.1)–(3.2) 是 \(\varepsilon\to0\) 的极限；有限 ε 边条由 \(K_\partial\) 承担，
  这一点已核对。\(k=2,S=3/5\) 的数值校验（§3.2）一致。
- 状态计数表由本文件 `state_space_counts.py` 用精确整数分区数计算；
  这是组合计数，不是论文数值。

**待证/待核（不能从本文件得到）**

- \(H_1\le240\) 的最终数值事实：p.34 只说存在有理向量 \(c\) 使比值 \(>1\)，未给 \(c\)、
  \(M_1,M_2\)、精确比值或代码（p.33 说以后上传）。**本报告没有验证这个数值。**
- Proposition 1 的解析前提——Stadlmann Lemmas 3–8 / Prop.3 的等分布和参数检查——
  属于预印本证明内容；本文件只核对定义和矩阵公式，不重证分布估计。
- 本文件没有实现 k=49 的 DP/递推或 M2；状态空间数字只是规模估计。
- 若要用 \(c_2\ne0\) 的 minorant：需先确认 (2.11) 的 K 修补是作者意图，并按
  (2.9) 恢复 \((1-\varepsilon_0)\) 阈值及证明中的 \(\varepsilon_4\) 误差处理。
  最终 \(c_2=0\) 路线不需要 K。

**引用页码**

- Definition 1: p.3；Definition 2: pp.3–4；Definition 5: p.4；
  Proposition 1: p.5；Lemma 1 / \(J_i,K_i\): p.6（以及 pp.6–7 的 \(\sum_i\mathcal K_i\)）；
  Section 5.1 matrices: p.31；§6.2 final parameters: p.34；\(B_{19}\) p.31 vs degree≤21 p.2。
- 本地 TeX 行：Definition 5 在 `Bounded_Gaps_2.0.tex` 行 210–217；
  Section 5.1 矩阵在 1764–1767；两处 \(K\) 的 \(t'_k\)/\(t'_i\) 与缺少的
  \(dt'_k\)/\(dt'_i\) 也可在原文直接看到。
