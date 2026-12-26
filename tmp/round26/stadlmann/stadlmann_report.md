# Round 26 / Stadlmann：smooth moduli + hybrid support 拆解与移植判断

**主源**：Julia Stadlmann, *Bounded gaps between primes*, arXiv:2608.31126v1, 31 Aug 2026, 34 pp.
<https://arxiv.org/abs/2608.31126>（PDF: <https://arxiv.org/pdf/2608.31126v1>，HTML: <https://arxiv.org/html/2608.31126v1>）。
本地快照：`tmp/round26/stadlmann/sources/stadlmann-2608.31126v1.pdf` / `.html` / `.txt`。

> **状态/引用纪律。** 这是 **2026-08-31 的 arXiv 预印本 v1**；截至 2026-12-25 arXiv 页面未列期刊出处。它是“预印本主张”，不是已发表结果。
> 论文所依赖的旧结果：Polymath8b、Polymath8a、Maynard、Baker–Irving 是已发表文献；Stadlmann [6] *On primes in arithmetic progressions and bounded gaps between many primes*, Adv. Math. 468 (2025) 110190 是已发表文献。下文所有页码均为 arXiv PDF 页码。
> 论文声称 Theorem 1 **无条件**（不使用 EH/GRH）：其解析输入是已证明的 BV 与 Zhang 型/光滑模数估计；但最后 \(k=49\) 的矩阵特征向量验证只以“存在”陈述，未在正文给出数据（见 §6）。

本文只做**读文、公式核对、移植性判断**；没有重算数值，也没有验证预印本中未印出的矩阵/向量。

---

## 0. 一句话结论

Stadlmann 没有把普通的 \(M_{49}\) 提高到 \(4\)，也没有降低 Maynard–Tao 的普适阈值 \(M_k>4\)。她做的是：**把“只用 BV 的全支撑”与“只适用于光滑/大光滑因子的高指数分布估计”两组互斥的可用模数族，放进一个 hybrid support \(T_k(\delta,A,B,\varepsilon)\) 里**；对每一对支撑点 \((t,s)\)，模数要么小到可直接用 BV，要么因为某一侧的大坐标子集和受 \(B_{j,|I|}\) 控制而带出足够大的 \(x^\delta\)-smooth 因子，从而可用**放宽了模数条件**的 Zhang 型估计。这样，在 \(k=49\) 上就有一个支撑自适应的特征值判据（Proposition 1 的比值 \(>1\)，不是 \(>4\)）通过。最终得到（预印本声称）\(H_1\le240\)。

对 d2/μ 的固定短区间或两点相关：**目前不能无条件移植。** 可复用的只是组合/几何骨架（分区引理 11–13、混合支撑模板、积分递推）；真正需要的**目标特定分布输入**（对 d2、μ 或两个移位乘积在同样模数族上的均匀分布/相关估计）以及短区间一致版本，文中没有。精确阻塞见 §5。

---

## 1. 论文在做什么：一句话定位

**Caveat（预印本原文的排版/口径）**：Theorem 1（p.1）的提取文本有 “\(H_m\le240\)” 的疑似笔误，摘要与上下文明确说的是
\[
H_1=\liminf_{n\to\infty}(p_{n+1}-p_n)\le240.
\]
下文按 \(H_1\) 理解。

- 引言 p.1：Polymath8b 的 \(H_1\le246\) 只用 BV；已有 Zhang 型（smooth-moduli）估计有更大的分布指数 \(>1/2\)，但只对受限模数（如 \(x^\delta\)-smooth 或 dense-divisible）成立；对 \(m\ge2\) 光滑模数的收益超过支撑损失，对 \(m=1\) 则不然。
- 本文：把 BV 的“全模数但只到 \(x^{1/2}\)”和 Zhang 型的“只对带大光滑因子的模数但到 \(x^{1/2+2\omega}\)”拼在一起，构造 hybrid support。得到 \(H_1\le240\)（p.1 Theorem 1）。
- \(240=H(49)\)（最短可容许 49-元组直径；p.1 说 246 对应 50-元组，240 对应 49-元组）。因此相对 246 是“最小可能的改进”。本文没有声称更进一步的 H1 纪录。
- 论文 §6.2（p.34）的最终证明**实际只用到**：
  \[
  k=49,\quad \varepsilon=0.0075,\quad A=(-\varepsilon,0.253),\quad
  \delta=0.028,
  \]
  \[
  B_{1,1}=B_{1,2}=0.15,\quad B_{1,m}=0.17\ (m\ge3),
  \]
  \[
  \xi_1=0.38,\qquad \xi_2=\xi_3=0.40,
  \]
  以及 \(\rho(n;x)=\mathbf 1_{\mathbb P}(n)\)、\(c_1=c_2=0\)。最后只需 \(k=49\) 时的矩阵比值 \(>1\)。
- 论文 §5.2 p.31 说使用基 \(B_{19}\)，但引言 p.2 说次数截断是“\(2a+b\le21\)”（Polymath 为 27）。这是 v1 的内部不一致；不影响“比 B27 小”的定性结论，但引用精确次数时必须向作者确认。**不要把它写成已核实的 “degree 19” 或 “degree 21” 参数。**

---

## 2. 精确的 hybrid support

### 2.1 形式定义：Definition 1（p.3）

取 \(k\in\mathbb N\)、\(\delta>0\)、\(\varepsilon>0\)。取 \(n\in\mathbb N\) 及
\[
A=(A_0,A_1,\ldots,A_n),\qquad
-\varepsilon=A_0<A_1<\cdots<A_n<\frac12-\varepsilon,
\]
和矩阵 \(B=(B_{j,m})_{1\le j\le n,\ 1\le m\le\lfloor1/\delta\rfloor}\)，满足（对所有适用的 \(m\)）
\[
\delta<B_{j,m}\le B_{j,m+1}\le B_{j,m}+\delta.
\tag{2.1}
\]
定义
\[
\boxed{\ 
T_k(\delta,A,B,\varepsilon):=
\bigcup_{j=1}^{n}
\left\{
\begin{aligned}
&(t_1,\dots,t_k)\in[0,1]^k:\\
&\sum_{i=1}^k t_i\in[A_{j-1}+\varepsilon,\ A_j+\varepsilon),\\
&\sum_{i\in I(t)}t_i\le B_{j,|I(t)|},
\qquad I(t):=\{i: t_i>\delta\}.
\end{aligned}
\right\}.
\ }
\tag{2.2}
\]
因为（2.1）的单调性，对 \(I'\subset I(t)\) 也自动有 \(\sum_{i\in I'}t_i\le B_{j,|I'|}\)（p.3 原文强调这一点，§2 的证明反复使用）。

**要点：**

- 这是参数化的“壳层”支撑，不是固定常数。\(k,\delta,A,B,\varepsilon\) 全是符号参数。
- \(A_0=-\varepsilon\) 使第一壳层可以从总和的 \(0\) 开始；每一壳层端点平移 \(+\varepsilon\)，正是把 Polymath 的 epsilon-enlargement 吸收到支撑定义里。
- \(A_n<1/2-\varepsilon\) 保证总和控制 \(<1/2\)，并留下边界缓冲；\([0,1]\) 单坐标限制也保留。
- \(B_{j,m}\) 只控制“\(t_i>\delta\) 的大坐标”的和。小坐标不被控制，它们会落入 \(x^\delta\)-smooth 因子；这正是 hybrid 的接口。

### 2.2 论文 p.2 的直观版本：\(S=S_{BV}\cup S_Z\)

在 Definition 1 之前，p.2 用下式解释几何直觉：
\[
S_{BV}=\Bigl\{t\in[0,1]^k:\sum_{i=1}^k t_i\le\frac14\Bigr\},
\tag{2.3}
\]
\[
S_Z(\delta,\omega,b)=\Bigl\{t\in[0,1]^k:
 \sum_{i=1}^k t_i\in\Bigl[\frac14,\frac14+\omega\Bigr],
 \ \sum_{i\in I}t_i\le b_{|I|}
 \ \text{for }I=\{i:t_i>\delta\}\Bigr\}.
\tag{2.4}
\]
对 \((t,s)\in S_{BV}\times S_{BV}\)，相应模数可直接用 BV；对
\((S\times S)\setminus(S_{BV}\times S_{BV})\)，子集和条件给出足够大的 \(x^\delta\)-smooth 因子，供光滑模数估计使用（p.2 原话）。实际证明所使用的是 Definition 1 的 \(T_k\)，不是直接拿这个并集；二者共享同一“小坐标→光滑因子，大坐标→受控”的思想。

### 2.3 相应模数集：Definition 2（p.3–4）

对 \(j,j'\in\{1,\dots,n\}\)、\(0\le m,m'\le\lfloor1/\delta\rfloor\)（论文中 \(Q\) 的定义对 \(m,m'\) 包括 0），令
\[
Q=Q(x;\delta,A,B,\varepsilon,j,j',m,m',\varepsilon_0)
\]
为所有
\[
ee'\prod_{i=1}^{m}f_i\prod_{i'=1}^{m'}f'_{i'}\in[1,x]
\]
且满足
\[
\log_x(f_1\cdots f_m)\le(1-\varepsilon_0)B_{j,m},\quad
\log_x(f'_1\cdots f'_{m'})\le(1-\varepsilon_0)B_{j',m'},
\]
\[
\log_x(f_1\cdots f_m e)\le(1-\varepsilon_0)(A_j-\varepsilon),\quad
\log_x(f'_1\cdots f'_{m'}e')\le(1-\varepsilon_0)(A_{j'}+\varepsilon),
\]
\[
ee'\text{ 是 }x^\delta\text{-smooth},\qquad
\log_x f_i,\ \log_x f'_{i'}\ge\delta
\tag{2.5}
\]
的整数；再定义
\[
Q^*(x;\delta,A,B,\varepsilon,\varepsilon_0)
=\bigcup_{j,j',m,m'}Q(\cdots).
\tag{2.6}
\]
（细节见 p.3–4 的 Definition 2；\(m=m'=0\) 可能出现。）

Definition 3（p.4）把“\(\rho\) 对与 \(T_k\) 对应的模数等分布”精确化为：对所有 \(q\in Q^*\)（squarefree）上，\(\rho(n;x)\) 对模 \(q\) 的误差一致为 \(O_{A,\varepsilon_0}(x/\log^A x)\)。

### 2.4 最终证明中的参数（§6.2, p.34）

- \(n=1\)，\(\varepsilon=0.0075\)，\(A_1=0.253\)，所以
  \[
  \sum_{i=1}^k t_i\in[0,\ 0.2605)
  \]
  （即 \(A_0+\varepsilon=0\) 到 \(A_1+\varepsilon=0.2605\)）。
- \(\delta=0.028\)，\(\lfloor1/\delta\rfloor=\lfloor35.714\ldots\rfloor=35\)；\(B\) 是一行 \(35\) 列：
  \[
  B_{1,1}=B_{1,2}=0.15,\qquad
  B_{1,m}=0.17\quad(3\le m\le35).
  \tag{2.7}
  \]
  检查：\(0.028<0.15\le0.15\le0.178\)，\(0.15\le0.17\le0.178\)，之后 \(0.17\le0.17\le0.198\)。
- 于是最终支撑是
  \[
  T_{49}(0.028,(-0.0075,0.253),B,0.0075)
  =\Bigl\{t\in[0,1]^{49}:\sum t_i<0.2605,\ 
  \sum_{i\in I(t)}t_i\le
  \begin{cases}
  0.15,& |I(t)|\le2,\\
  0.17,& |I(t)|\ge3
  \end{cases}
  \Bigr\}.
  \tag{2.8}
  \]
  这是§6.2 的全部支撑参数。

**最终有效分布指数（读文换算，不是论文另行宣布的数）**：对 \(j=j'=1\)，
\[
\omega_{\max}=\frac{A_1+A_1}{2}-\frac14=0.253-0.25=0.003,
\]
模数上界是
\[
q\le x^{A_1+A_1}=x^{0.506}
\quad(\text{忽略 }(1-\varepsilon_0)\text{ 因子}).
\]
§3 的分布估计都按 \(q\le x^{1/2+2\omega}\) 表述，所以这里 \(\omega=0.003\)、指数 \(1/2+2\omega=0.506\)。没有用到 MPZ 的 \(\varpi\) 参数；见 §3。

---

## 3. 两组分布输入怎样被拼起来

### 3.1 为什么原本“不兼容”

- **BV**（Bombieri–Vinogradov；Polymath8b p.6 Theorem 2.3）：对所有模数到 \(q\le x^{1/2-\epsilon}\) 都成立（等价地 \(EH[\vartheta]\) for every \(\vartheta<1/2\)），但指数到 \(1/2\) 为止。
- **Zhang 型/光滑模数估计**：可到 \(x^{1/2+2\omega}\)（Polymath8a；Stadlmann [6] 的指数 \(1/2+1/40\)；本文实际只需 \(\omega=0.003\)），但只对 \(x^\delta\)-smooth（或原论文的 dense-divisible）模数成立。取“只用光滑模数”的路线，就要把 \(F\) 的支撑截断到小区域：Polymath8b p.14 Theorem 3.10（截断 simplex）和 p.15–16 的 enlarged/truncated 版本。
- 因此，若 \(F\) 的支撑取一般 hybrid 区域，模数 \(m=ee'\prod f_i\prod f_i'\) 只会有一个**大** \(x^\delta\)-smooth 因子 \(ee'\)，其余因子 \(f_i\) 是“大块”，模数本身不一定 smooth，也不一定 dense-divisible。Polymath8b 的原有光滑模数定理不能直接套。Stadlmann §3 的开头（p.11–12）明确说这是她必须修改分布估计的原因。

### 3.2 放宽后的分布输入：Lemmas 3–8（§3, p.11–21）

她的 Lemmas 3–7 是把原来“模数本身必须 \(x^\delta\)-smooth / dense-divisible”的条件，换成“模数有一个落在指定区间内的因子 \(r\)”的 divisor-existence 条件。每个都是**参数化**的（\(\omega,\gamma,\delta\) 是符号变量），不绑定某一组数值：

| 编号 | 类型 | 模数集合（简述） | 参数充分条件（原文） |
|---|---|---|---|
| Lemma 3, p.12 | Polymath Type II | \(\exists r\mid d\) with \(x^{\gamma-3\epsilon-\delta}<r<x^{\gamma-3\epsilon}\) | \(24\omega+7\delta-5\gamma<-2\), \(8\omega+3\delta-\gamma<0\) |
| Lemma 4, p.13 | Polymath Type I(ii) | \(\exists r\mid d\), \(\exists u\mid d/r\) in two specified intervals | \(24\omega+7\delta-3\gamma<-1\), \(8\omega+3\delta-\gamma<0\) |
| Lemma 5, p.13 | Baker–Irving Type I | \(d\) has a divisor \(r\) in a \(\gamma\)-interval (piecewise \(\gamma\le1/2\), \(>1/2\)) | \(3\gamma-12\omega-3\delta>1\) (if \(\gamma\le1/2\)); \(68\omega+14\delta<1\) (if \(\gamma>1/2\)) |
| Lemma 6, p.13 | S. Type I (Stadlmann [6]) | \(\exists r\mid d,\exists u\mid d/r,\exists d_1\mid r\) with three intervals | \(8\omega+4\delta+2\gamma<1\), \(32\omega+10\delta-\gamma<0\), \(48\omega+16\delta-4\gamma<-1\) |
| Lemma 7, p.13 | Polymath Type III | \(\exists r\mid d\) with \(x^{1/3+4\delta/3-4\omega/3-\delta}<r<x^{1/3+4\delta/3-4\omega/3}\) | \(28\omega+9\gamma+8\delta<4\) |
| Lemma 8, p.14 | Polymath Thm 5.8 alternative | a relaxed divisor-condition set \(D(x;\omega,\gamma,\delta;\epsilon)\) | gives a master exponential-sum condition under which convolution \(f=\alpha\star\beta\) has equidistribution |

（各行只摘录判据，不是完整陈述；完整定义与证明见原文 pp.12–21。Lemma 3 的 “\(24\omega+7\delta-5\gamma<-2\)” 等就是“relaxed modulus conditions”的精确参数边界。）

**关键措辞（p.11–12）**：若 \(B\) 的条目够小，则对应的模数要么本身小于 \(x^{1/2}\)（于是用 BV），要么有一个大的 \(x^\delta\)-smooth 因子（于是用 Lemmas 3–8）。这正是 hybrid support 的数学接口。最终参数下，后者覆盖到指数 \(1/2+2\omega=0.506\)。**这里没有用到 Polymath8b 的 MPZ[\(\varpi,\delta\)] / \(600\varpi+180\delta<7\) 路线；用的是 \([4]\) 的 Type I/II/III（Zhang 型）与 [6] 的 Type I（光滑模数）及其放宽版。** 注意 \(\omega\)（超过 \(1/2\) 的指数一半）与 \(\varpi\)（MPZ 的光滑模数增益）不是同一个符号/参数。

### 3.3 把支撑几何转成模数条件的“桥”

- **Definition 10（p.24）**：
  \[
  \Xi(B_1,B_2,m_1,m_2,\delta)
  =\{(y_1,\dots,y_{m_1+m_2})\in[\delta,1]^{m_1+m_2}:
  \sum_{i\le m_1}y_i\le B_1,\ 
  \sum_{i>m_1}y_i\le B_2\}.
  \]
- **Lemma 11（p.24，2 因子分拆）**：若每个 \(y\in\Xi\) 都有 \(I_1\cup I_2\) 分拆使
  \(\sum_{I_1}y\le b\)、\(\sum_{I_2}y\le 1/2-a\)，则大模数 \(q\in Q\) 必有因子 \(r\in[x^a,x^b]\)。
- **Lemma 12（p.25，3 因子分拆）**：类似，把 \(q\) 分解为 \(uvr\)，\(r\in[x^{a_1},x^{b_1}]\)、\(u\in[x^{a_2},x^{b_2}]\)，条件是 \(y\) 有三块分拆以及相应的 \(b_1-b_2\ge a_1-a_2\), \(b_1+b_2<1/2\) 等。
- **Lemma 13（p.25，4 因子分拆）**：更细的 \(d_1\mid r\) 条件，用于 \(D_{IIc}\) 的模数结构。
- **Proposition 3（p.26–30）**：把这些分拆性质（条件 (A)–(E)，还有 (I)–(III) 的全局参数不等式）作为对 \(\Xi\) 的有限个“分拆存在性”检查，推出：对所有 \(f\in\mathcal H(\xi_1,\xi_2,\xi_3)\)（Definition 9, p.21 的 Type I/II/III 序列类），都有对 \(Q^*\) 的等分布。它把“分布估计”化为**有限维参数不等式**；最终参数下可手算（见 §3.4）。
  Proposition 3 的证明本身也给出确切配对：Type I 用 Lemma 5（Baker–Irving）；Type II 按 \(\gamma\) 分三段，分别用 Lemma 3（IIa）、Lemma 4（IIb）、Lemma 6（Stadlmann Type I, IIc）；Type III 用 Lemma 7。每个 case 都用 Lemma 11–13 把“\(\Xi\) 的分拆”翻译为“模数有相应区间因子”，再套对应估计。
- **Definition 9（p.21）**：\(\mathcal H(\xi_1,\xi_2,\xi_3)\) 是三类系数序列（Type I、II、III）的参数化集合；**Proposition 2（p.21–23）** 用它们构造素数 minorant \(\rho\)，条件包括
  \[
  2\xi_1+3\xi_2<2,\quad \xi_2\le\xi_3,\quad \xi_1+9\xi_2<4,\quad
  2\xi_1+\xi_2>1,\quad 17\xi_2<7,
  \tag{3.1}
  \]
  以及所有 \(f\in\mathcal H(\xi_1,\xi_2,\xi_3)\) 对 \(Q^*\) 等分布（(4.1)）。
- **Proposition 1（p.5）** 的 master criterion：若 \(F\) 支撑在 \(T_k(\delta,A,B,\varepsilon)\)，且
  \[
  \frac{k(1-c_1)J(F;\delta,A,B,\varepsilon)-k c_2K(F;\delta,A,B,\varepsilon)}
       {I(F;\delta,A,B,\varepsilon)}>1,
  \tag{3.2}
  \]
  便有 \(H_1\le H(k)\)（这里 \(I,J,K\) 是 Definition 5, p.4 的积分）。这就是“阈值 \(>1\)”（\(c_1=c_2=0\) 时是 \(kJ/I>1\)）。注意这**不是**未缩放的标准 \(M_k>4\)：坐标/支撑不同，不要直接把它写成 \(M_{49}>4\)。

### 3.4 最终参数如何过 Proposition 3 / 2

§6.2 p.34 取
\[
\varepsilon=0.0075,\quad A_1=0.253,\quad \delta=0.028,\quad
\xi_1=0.38,\quad \xi_2=\xi_3=0.40.
\]
直接代入可核对（均为原文不等式）：

- Proposition 2 的 (3.1)：\(2(0.38)+3(0.4)=1.96<2\)；\(0.4\le0.4\)；\(0.38+9(0.4)=3.98<4\)；\(2(0.38)+0.4=1.16>1\)；\(17(0.4)=6.8<7\)。全部通过。
- Proposition 3 的全局条件 (I)–(III)（\(e_0=10^{-10}\)）：
  - (I) \(\min(0.38-4(0.253)+2/3,\ 9/7-34(0.253)/7)-2e_0=0.034666...>0.028=\delta\)；
  - (II) \(19/2-36(0.253)-13(0.028)+100e_0=0.028>0\)，且
    \(\min(0.0304,0.0285)-2e_0=0.0285-2e_0>0.028\)；
  - (III) \(11/8-(7/2)(0.253)-(9/8)(0.4)-2e_0=0.0395-2e_0>0.028=\delta\)。
- 对 (A),(B),(C),(E) 的 \(I_1\) 上界，在 \(\omega=0.003\) 时分别约为
  \(0.38,\ 0.4536,\ 0.42267,\ 0.382\)，均 \(>0.34\ge B_{1,m}+B_{1,m'}\)，故可取 \(I_1=\{1,\dots,m+m'\}\)。对 (D)，原文用 \(B\) 的和 \(\le0.32\)（当 \(m\le2\) 或 \(m'\le2\)）以及 \(m,m'\ge3\) 时存在 \(0.02\) 到 \(0.07\) 的子和来满足两块分拆。p.34 声称这些检查都通过。
- 因 \(\xi_2=0.4\le0.4\)，Proposition 2 的构造给出
  \[
  \rho(n;x)=\mathbf 1_{\mathbb P}(n),\qquad c_1=c_2=0.
  \]
  所以§6.2 的最终证明不需要真正的 Harman-sieve minorant；Proposition 2 的一般机器只用来确认这一点。
- 然后对 \(k=49\) 计算矩阵 \(M_1,M_2\)，求出有理向量 \(c\) 使 (3.2) 的比值 \(>1\)。p.34 没有打印 \(c\) 或矩阵数值：原文只说“we are able to obtain a vector \(c\) with ... >1”。

### 3.5 “降低了什么门槛”

- **不是**把普通 \(M_k>4\) 改小为某个 \(<4\) 的数。最终判据是 (3.2) 的缩放后比值 \(>1\)，它对应的是**不同归一化/不同支撑**上的特征值问题；不要把它直接等同为标准单纯形上的 \(M_{49}>4\)。
- **是**通过 hybrid support 把可用分布指数从 BV 的 \(1/2\) 提到 \(1/2+2\omega_{\max}=0.506\)（对最终参数）。若只看 Maynard 的标量阈值 \(M_k>2m/\vartheta\)，在 \(m=1\) 时从 \(\vartheta=1/2\) 的 \(4\) 变成 \(2/0.506\approx3.9526\)（这只是一个对照换算；她的实际判据是 (3.2)）。等价地说，**在 \(k=49\) 上所需的变分强度降低了**，因为支撑区域被扩大到混合区域；这也是 Intro 所说“smooth-moduli 的指数收益在 m=1 原本抵不过支撑损失，现在被 hybrid support 弥补”的意思。
- 旧结果对照：Polymath8b 用 \(\varepsilon=1/25\) 的 enlarged simplex 和 \(M_{50,1/25}>4.0043\)（Theorem 3.12(i), 3.13(i), pp.15）得到 \(H_1\le246\)；Stadlmann 用 hybrid \(T_{49}\) 得到 \(H_1\le240\)。她并未证明 \(M_{49}>4\)（也没有给出“plain simplex \(M_{49}\)”的任何新下界）。

---

## 4. 一般性中间件（哪些不依赖特定常数）

> 这里“抽象”指“以参数/任意集合书写、可替换数值”，**不等于**“对任何目标都成立”。

把 Proposition 1–3 的逻辑压缩成一个条件性模板：

> 若 (i) 参数 \((\delta,A,B,\varepsilon;\xi_1,\xi_2,\xi_3)\) 满足 Proposition 3 的 (I)–(III) 与 (A)–(E)；
> (ii) 因而所有 \(f\in\mathcal H(\xi_1,\xi_2,\xi_3)\) 对 \(Q^*\) 等分布（Definition 3）；
> (iii) 由 Proposition 2 得到素数 minorant \(\rho\)（最终被特意选成 \(\rho=\mathbf 1_{\mathbb P}\)、\(c_1=c_2=0\)）；
> (iv) 存在支撑在 \(T_k(\delta,A,B,\varepsilon)\) 上的 \(F\) 使 (3.2) \(>1\)；
> 则 \(H_1\le H(k)\)。

这个模板的**参数部分**（Definition 1, Lemma 11–13, Proposition 3）是通用的组合/几何机器；
**(i)–(iii) 的解析输入**则是素数、Siegel–Walfisz、Type I/II/III 专属的，不能脱离素数语境自动复用。

1. **混合支撑模板 Definition 1 + 相关模数 Definition 2/3**（pp.3–4）。
   它把“总大小分层 \(A_j\)、按 \(>δ\) 的大坐标子集和 \(B_{j,m}\)、epsilon-enlargement”参数化；给定任何一族满足“小模数用全局分布、含大光滑因子用另一估计”的模数，都可以尝试这种模板。纯粹是对支撑/模数的组合几何定义。
2. **\(\Xi\) 与分拆引理 Lemma 11–13**（pp.24–26）。
   把“每个支撑块的最大子集和”化成“每个模数必有指定区间的因子”；完全初等、与素数无关，理论上可服务其他具有乘性因子分解的模数族。
3. **Proposition 3 的充分判据**（pp.26–30）。
   把若干类等分布估计（参数集 \(D_I,D_{IIa},D_{IIb},D_{IIc},D_{III}\)）统一转成对 \(\Xi\) 的分拆条件；不绑定具体数值。但它的输入估计是针对素数卷积型的，不能自动给别的函数。
4. **Proposition 1 + Lemma 1（master GPY criterion / epsilon-enlarged support）**（pp.5–11）。
   给定一个素数 minorant \(\rho\) 与支撑上的变分函数 \(F\)，判据 (3.2) 推出 \(H_1\le H(k)\)。给任意 \(c_1,c_2\) 和参数化支撑。其结论仍旧是“素数对/短 gap”，不是一般相关。
5. **参数化的 Harman-sieve minorant：Definition 9 + Proposition 2**（pp.21–23）。
   \((\xi_1,\xi_2,\xi_3)\) 的符号条件 (3.1)；可替换数值。但它专门构造“素数指示的 minorant”，对 d2/μ 没有直接对应物；最终证明还退化到 \(\rho=1_{\mathbb P}\)。
6. **放宽后的系数序列分布引理 Lemmas 3–8**（pp.12–21）。
   用 \((\omega,\gamma,\delta)\) 的线性不等式表述，把“whole modulus smooth/densely divisible”放松到“存在某区间因子”；这是本文最具可复用性的解析接口，但每条只适用特定卷积类型（Type I/II/III），并不是对任意序列的抽象等分布定理。
7. **积分递推 / 矩阵乘法（§5, pp.31–33）**。
   对 \(T_s(k),T_b(k),T_{b,s}(k)\) 等基本多面体上的多项式积分给出递归与矩阵表达；对“由多个盒子/单纯形拼接成的混合支撑”可复用，避免高维符号积分。它与解析数论无关。

---

## 5. 能否移植到固定短区间 \(d_2/\mu\)，或两点的其他 S3 目标？

**判断（基于 Stadlmann 原文）：不能“直接”移植；目前只能把它当作一个还需额外解析输入的设计模板。** 具体阻塞如下。

### 5.1 对象层级不同

- Stadlmann 的筛子处理的是**一个线性形式**（每个 \(n+h_i\) 是否为素数）：权重
  \(\nu(n)=(\sum_l c_l\prod_i\lambda_{F_{l,i}}(n+h_i))^2\)，以及
  \(\sum_i\rho(n+h_i)\)（Definition 4, p.4；Proposition 1, p.5）。她最终证明的是 DHL[49,2]/\(H_1\le240\)。
- \(d_2\) 的两点相关/固定短区间要求控制 \(d_2(n)d_2(n+h)\)（或 \(d_2\) 的短区间平均），\(\mu\) 更要求 \(\mu(n)\mu(n+h)\) 的符号抵消。**这些量在 Stadlmann 全文没有出现，也不在任何 Lemma 的假设/结论中。** 
- 她的“等分布”是单个序列 \(f(n;x)\) 在 AP \(n\equiv a(q)\) 中的一阶平均（Definition 3 / Definition 7: 对 \(n\in[x,2x]\) 求和，减去 \(1/\phi(q)\) 主项）。两点相关是二阶、移位乘积对象；一阶 AP 等分布不蕴含它。

### 5.2 缺少目标特定的解析输入

- Lemmas 3–7 的每一条都必须验证相应 Type I/II/III 估计。它们的证明来自 Zhang/Polymath8a 的指数和分解、Baker–Irving 的 Type I、Stadlmann [6] 的光滑模数 Type I 等；这些全是**素数**（或素数指示的卷积）的估计。论文没有给出 \(d_2\)、\(\mu\) 或“两点乘积”的对应估计。
- 即使只想把 \(d_2\) 或 \(\mu\) 放进 Definition 3 的 \(Q^*\) 等分布，也需要对所有 \(q\in Q^*\)（可能到 \(x^{1/2+2\omega}\)、只带大 \(x^\delta\)-smooth 因子）证明各自的 AP 误差 \(\ll x/\log^A x\)。Stadlmann 的 Lemmas 3–8 不提供这个；本文也没有给出 d2/μ 的相应 BV/光滑模数替代（对 μ 还多一层符号/奇偶障碍；这里不是声称文献中完全没有别的 d2 分布结果）。
- **μ 额外障碍**：GPY/Selberg 论证依赖非负平方权重和素数 minorant \(\rho\le1_\mathbb P\)；对 μ 没有类似的正性结构；\(\mu\) 在 AP 中的分布也受 Siegel–Walfisz/奇偶性限制，不能由这套正性筛法代替。

### 5.3 “固定短区间”不是这套证明的一个参数

- 全文所有筛和/等分布和都在整段 \(n\in[x,2x]\)（长度 \(\asymp x\)）上；误差项是 \(x/\log^A x\)（Definition 3、Lemma 2 等）。若改成固定短区间 \(x<n\le x+H\)，\(H=X^\theta\)（\(\theta<1\)），这些误差远大于主项。
- 把 \([x,2x]\) 直接替换为 \([x,x+H]\) 不是“调小参数”：所有 Lemmas 3–8 的证明、Siegel–Walfisz 误差、Type I/II/III 的分布估计都需要短区间一致版本；原文没有这类定理。
- Stadlmann 的“support”是**筛权函数在 \(t=(\log d_i/\log x)\) 空间中的形状**，不是 \(n\) 的物理区间长度。她的 hybrid support 不涉及短区间 \(H\)，因此不能把 \(H\) 代进 \(T_k\) 或 \(B_{j,m}\)。

### 5.4 两点相关所需的“二阶”结构不在 GPY 判据里

- GPY/Maynard–Tao 的最终步骤是：若加权计数 \(N(x;\rho,\nu)>0\)，则存在平移的 \(k\)-元组里至少两个素数；这给出 \(H_1\) 上界。它不产生两点相关的主项渐近，也不控制乘积 \(d_2(n)d_2(n+h)\) 或 \(\mu(n)\mu(n+h)\)。
- 若想通过“把 \(M_{49}\) 的支撑换成 hybrid”来得到 \(d_2/\mu\) 的两点估计，必须另有一个目标函数/二次型和一个对应的 sieve fundamental lemma；原文没有。把 Proposition 1 的变量换成 d2/μ 也不合法：Definition 4 的 \(\rho\) 是素数 minorant，Definition 5 的 \(K\) 也是素数非负性误差项。
- 两个移位乘积的 off-diagonal/第二矩通常需要完全不同的相关估计（如 Chowla/加性除子问题），不是“bypass 一次 BV 到 smooth 模数”的产物。

### 5.5 可以/不可以移植的清单

**可复用（不保证产生目标定理）：**

- 用 Def.1 的“壳层 + 大坐标子集和”结构来组织一个**乘积型模数族**；把 \(Q^*\) 拆成“小模数（BV 可管）/大模数（带大 smooth 因子）”。
- 引理 11–13 的分拆存在性证明：纯组合，可把“大 smooth 因子”条件翻译成若干区间因子条件。
- Proposition 3 的“把等分布估计的区间参数变成 \(\Xi\) 分拆检查”的思维方式；给定新目标自己的 \(D\)-类估计可以仿写。
- §5 的积分递推/矩阵乘法，处理由截断单纯形和直角盒子拼成的区域。
- Proposition 1 的“给出一个**有理测试向量** + 精确二次型比值”的证书思想（与 Round17 的严格证书同型）：若新目标也能化成一个有限维二次型判据，这个思路可用。

**目前不可移植（阻塞）：**

1. **没有 d2/μ 版的 Lemmas 3–8 / Type I–III 等分布输入**；BV 只给素数型/全模数情形，不能补这个洞。
2. **没有短区间一致版本**：原证明的误差 \(x/\log^A x\) 远大于 \(H=X^\theta\) 的主项；把 \(n\in[x,2x]\) 换成 \(x<n\le x+H\) 需要重证整套解析估计。
3. **没有两点相关的二阶对象/正性结构**；GPY 判据 (3.2) 与 \(H_1\le H(k)\) 的推导不能用于 \(d_2(n)d_2(n+h)\) 或 \(\mu(n)\mu(n+h)\)。
4. **\(\mu\) 的符号/奇偶问题**：非负 Selberg 平方权与素数 minorant 这套正性工具不适用；即使有 d2 的广义分布，μ 也不是同一路线。
5. **与“bounded gaps / \(k=49\)”换算无关**：这些目标的参数不是 admissible tuple 的 \(k,H(k)\)，也没有“两个素数落在 diameter 内”的终局步骤。

**结论**：Stadlmann 的论文可作为“**如果我能证明目标函数在带大 \(x^\delta\)-smooth 因子的模数族上的相应 AP 等分布，则可以用 hybrid support 把两套分布估计拼起来**”的模板；但它**没有**给出 d2/μ 或两点相关所需的解析定理。对目前项目里“固定短区间 \(d_2\)”的阻塞（缺少 \((d_2-d_2^\sharp)(n)d_2(n+g)\) 的短区间相关估计）以及 μ 的两点/短区间目标，Stadlmann 的 hybrid 机制**不解决**这些缺口。若有人声称“移植成功”，必须明确给出上面 1–3 中至少对应的新估计，否则只是重复了组合/支撑的壳层。

具体到本项目 ROUND89 记录的真实 \(d_2\) 固定短区间阻塞：所需的是
\[
\sum_{x<n\le x+H}\bigl(d_2(n)-d_2^\sharp(n)\bigr)d_2(n+g)
=o_g\!\bigl(H(\log X)^2\bigr)
\]
（\(H=X^\theta\) 的短区间）。Stadlmann 的模数等分布引理（Lemmas 3–8）既不涉及 \(d_2\) 与 \(d_2^\sharp\) 的差，也不涉及任意短的 \(H\)，所以它不能替代这个缺失输入；它最多提供一个**条件性**的支撑/分拆模板，前提是先有该短区间相关估计。对 μ 的两点/短区间目标同理，且还多一层正性/符号障碍。

---

## 6. Caveats 与核验状态

1. **预印本，未同行评审**：arXiv:2608.31126v1；截至 2026-12-25 无期刊 ref。不要把 \(H_1\le240\) 写成已发表定理，也不要在对外版本声称“已发表”。
2. **最终数值证明的证书未印出**：p.34 最后一步只说“we are able to obtain a vector \(c\) with ratio \(>1\)”，没有给 \(c\)、\(M_1,M_2\) 数值、也没有给比值的十进制；p.33 说完整代码以后上传。因此从 arXiv 正文无法独立复核 \(k=49\) 的特征值 >1；本报告只能核对参数条件和逻辑链。若 Lead 要采用，需等代码或向作者索取具体向量并做 Round17 型精确有理核验。
3. **次数截断自相矛盾**：引言 p.2 说“degree≤21”，§5.2 p.31 说 “basis \(B_{19}\)”。不要把任一个当作已核实精确参数；只可写“比 Polymath 的 \(B_{27}\) 小”。
4. **最终证明比论文一般框架简单得多**：因为 \(\xi_2=0.4\)，Proposition 2 直接给 \(\rho=1_{\mathbb P}\)、\(c_1=c_2=0\)；没有真正使用 Harman-sieve minorant。不要对外宣称最终 H1≤240 需要复杂的 Harman 筛。
5. **没有用 MPZ[\(\varpi,\delta\)] / \(600\varpi+180\delta<7\)**：Stadlmann 走的是直接放宽的 Zhang 型 Type I/II/III + smooth Type I 路线，参数是 \(\omega=0.003\)、\(\delta=0.028\)。不要把 Polymath8b 的 \(\varpi\) 或截断 simplex 阈值套到本文。
6. **“降低门槛”不要误读**：没有证明普通的 \(M_{49}>4\)；证据只是定义于 \(T_{49}\) 的二次型比值 \(>1\)。若用标准 Maynard–Tao 阈值作比较，只能写“effective exponent \(1/2+2\omega=0.506\) 的启发式标量门槛 \(2/0.506\approx3.9526\)”，并注明不是原文的命题。
7. **\(H(49)=240\) 的外部输入**：本文采用最短可容许 49-元组直径 240（p.1 说 246/240 对应最短 50/49 tuple）；这不是本文新构造的 tuple。若引用具体 tuple，需另看 Polymath8b Appendix/tuples 或独立核验。
8. **我们没有验证** §3 中所有 Lemmas 的证明更改（原文 §3.3 说只改 Polymath/Baker–Irving/Stadlmann 证明中的若干处、省略完整重写），也没有验证 Lemmas 3–8 的每一条；这里只按原文对照了其陈述、参数和最终代入。

---

## 7. 一手引用位置（本报告用到的页码/定理号）

### Stadlmann, arXiv:2608.31126v1（预印本）

- p.1：Theorem 1（\(H_1\le240\)）；1.1 的 proof strategy。
- p.2：\(S_{BV}\)、\(S_Z(\delta,\omega,b)\) 的直观 hybrid 设定；degree≤21 的说法。
- p.3：Definition 1（\(T_k(\delta,A,B,\varepsilon)\)，式 (2.2)）；Definition 2 起。
- pp.3–4：Definition 2（\(Q,Q^*\)）；Definition 3（等分布）。
- p.4：Definition 4（GPY sieve）、Definition 5（\(I,J,K\)）。
- p.5：Proposition 1（master criterion，式 (3.2)）；Lemma 1。
- pp.8–11：Lemma 2 及 Proposition 1 的证明（GPY 权重/epsilon enlargement）。
- p.11：§3 开头：模数要么 \(<x^{1/2}\) 要么有大 smooth factor，以及为何原分布定理不适用。
- pp.12–14：Lemmas 3–8（各参数判据与 relaxed modulus sets）。
- p.21：Proposition 2（Harman minorant）、Definition 9（\(\mathcal H(\xi_1,\xi_2,\xi_3)\)）。
- p.24：Definition 10（\(\Xi\)）；Lemma 11（2 因子分拆）。
- p.25：Lemma 12（3 因子）、Lemma 13（4 因子）。
- pp.26–30：Proposition 3 及其证明（条件 (I)–(III), (A)–(E)）。
- p.31：§5.1 的 \(M_1,M_2\) 与 basis \(B_D\)、`B19`；p.31–33：积分矩阵乘法（§5.2）。
- p.34：§6.2 最终参数（\(\varepsilon=.0075,A=(-\varepsilon,.253),\delta=.028,B_{1,1}=B_{1,2}=.15,B_{1,m}=.17\) for \(m\ge3,\xi_1=.38,\xi_2=\xi_3=.4\)）；\(k=49\)，最后 \(c\) 比值 \(>1\)。

### 被引用的已发表背景（按论文 reference 编号）

- [3] J. Maynard, *Small gaps between primes*, Ann. of Math. 181 (2015), 383–413.
- [4] D. H. J. Polymath, *New equidistribution estimates of Zhang type*, Algebra Number Theory 8 (2014), no. 9, 2067–2199.
- [5] D. H. J. Polymath, *Variants of the Selberg sieve, and bounded intervals containing many primes*, Res. Math. Sci. 1 (2014), 1–83（arXiv:1407.4897v4；本仓库 Round17 快照；Theorem 3.12/3.13, pp.15）。
- [6] J. Stadlmann, *On primes in arithmetic progressions and bounded gaps between many primes*, Adv. Math. 468 (2025), 110190（已发表）。
- [1] R. C. Baker, A. J. Irving, *Bounded intervals containing many primes*, Math. Z. 286 (2017), 821–841.
- [2] D. A. Goldston, J. Pintz, C. Y. Yıldırım, *Primes in tuples I*, Ann. of Math. 170 (2009), 819–862.

### 本地快照与本次新增

- `tmp/round26/stadlmann/sources/stadlmann-2608.31126v1.pdf`（34 pp）
- `tmp/round26/stadlmann/sources/stadlmann-2608.31126v1.html`
- `tmp/round26/stadlmann/sources/stadlmann-2608.31126v1.txt`（按页抽取）
- 本报告 `tmp/round26/stadlmann/stadlmann_report.md`

本次只读一手源，没有联网重算文献表、没有修改公共 `docs/`。
