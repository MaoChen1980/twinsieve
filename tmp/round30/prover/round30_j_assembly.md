# Round 30 prover：把 Round29 的 \(C_{m,i},D_{m,i}\) 接到两层 \(J(G,H)\)：active-pattern 组装、\(T_{b,s}\) 修补与 \(k=2,3\) 手工检查

- 一手源：Stadlmann, arXiv:2608.31126v1（预印本，34 pp），Definition 5 p.4，§5.2 pp.31–33；
  另用 Round29 报告 `tmp/round29/prover/round29_cd_recurrence.md` 的 \(C_{m,i},D_{m,i}\) 闭式
  （本轮没有改它）。
- 本轮只写 `tmp/round30/prover/`；未改 `docs/`。
- **约定**：最终只讨论一壳 \(n=1\) 的最终参数；一般 \(n\) 的公式是把 \(m,m'\) 求和并逐壳代入同样公式。
  不声称 \(k=49\) 的任何数值证书。

---

## 0. 结论先列

1. 对最终一壳参数，\(J\) 的精确 active-pattern 表达式是下面的 **(J1)**：
   \[
   J(G,H)=\sum_{r}\binom{k-1}{r}
   \sum_{\alpha,\beta\in\{0,1\}}
   \int_{D_{r,\alpha,\beta}}G(s,u)H(s,v)\,ds\,du\,dv ,
   \qquad s=(t_1,\dots,t_{k-1}).
   \]
   其中 \(D_{r,\alpha,\beta}\) 由 (1.3) 给出：前 \(r\) 个共享坐标 \(>\delta\)，其余共享坐标
   \(\le\delta\)；\(u\) 的 active flag \(\alpha\)、\(v\) 的 \(\beta\)；它同时含
   \[
   |s|\le M=A_1-\varepsilon,\quad a_0\le |s|+u<a_1,\quad a_0\le|s|+v<a_1,
   \]
   以及两个 **active cap**：
   \[
   \sum_{i=1}^r s_i+\alpha u\le B_{r+\alpha},\qquad
   \sum_{i=1}^r s_i+\beta v\le B_{r+\beta}.
   \]
   这是 Definition 5 的 \(J\) 与 Definition 1 的 B-cap 的联立；\(r+\alpha,r+\beta\le6\) 否则
   该区域为空（Round28 的 active 上限）。
2. 把每个 \(D_{r,\alpha,\beta}\) 中用
   \[
   s_i=\delta+z_i\ (i\le r),\qquad u=\delta+x\ (\alpha=1),\quad
   v=\delta+y\ (\beta=1),
   \]
   以及对小坐标的 box inclusion-exclusion 展开，会得到有限个“非负变量的截断单纯形”
   积分；再用 Round26 的 \(\Phi_{a,b}(T;C)\) 闭式（或它的带 slack 扩展）逐项积分。
   这就是可编码的**组装公式**。原文 p.33 的 \(T_{b,s}\) 公式是这一组装的一维
   version；它写 \(v_1+\cdots+v_r<D\) 但只有 \(s\) 个 \(v_j\)，最自然的修补是
   \(V:=\sum_{j=1}^s v_j<D\)（p.32–33 的推导确实只用 \(V<D\)，没有 \(U<D\) 上界）。
   **(此前把 \(T_{b,s}\) 的 cap 改到 large \(u\)-组的读法是错误的，现更正。)** 
   本文的 J active-pattern 公式 (1.4) **独立于 \(T_{b,s}\)**（直接从 Definition 5 与
   Definition 1 得到）；它里面的 active cap 是 Definition 1 本来就有的条件。
   修正后的 \(T_{b,s}\) 见 (2.6)–(2.9)。
3. 对 \(k=2,3\)，令 \(G=H=1\) 时
   \[
   L(s)=\mathbf1_{\{S_A\le B_r\}}\min\{\delta,a_1-|s|\}
   +\mathbf1_{\{a_1-|s|>\delta\}}
   \Bigl[\min\{a_1-|s|,B_{r+1}-S_A\}-\delta\Bigr]_+ ,
   \qquad
   J(1,1)=\int_{s\in[0,1]^{k-1},\,|s|\le M}L(s)^2ds,
   \tag{(J11)}
   \]
   其中 \(r=|\{i:s_i>\delta\}|\)、\(S_A=\sum_{i:s_i>\delta}s_i\)、\(B_0=+\infty\)；
   \([x]_+=\max(x,0)\)。对 \(k=2\) 可逐段积出
   \[
   J(1,1)=\frac{468719}{375000000},
   \]
   与 Round27 的 exact small-\(k\) 三角剖分值逐字相同；对 \(k=3\) 同一公式的数值积分
   与 Round27 值 \(9947101/150000000000\) 相符到 \(<5\times10^{-10}\)（见 §4）。
4. **原文/修补的界线**：Definition 5 的 \(J\) 三重积分、p.32 的 \(T_s,T_b\) 与
   \(b>0\) 变换、p.33 的 \(T_{b,s}\) 总思路属原文；本文件的 active-pattern **求和**、
   (2.1)–(2.5) 的 shift/IE 显式组装是补写。p.33 的 \(v_1+\cdots+v_r<D\)
   修成 \(V:=\sum_{j=1}^s v_j<D\) 是原文的 \(r/s\) 下标修正（与同页推导一致）；
   把 \(T_{b,s}\) cap 改成 \(U<D\) 的说法作废——那是一个不同的块，需作者确认。
   J 公式里的 active cap 来自 Definition 1，不是 \(T_{b,s}\) 的 cap。

---

## 1. 最终一壳的记号

最终参数（p.34）：
\[
k=49,\quad \varepsilon=\frac{3}{400}=0.0075,\quad
A_1=\frac{253}{1000},\quad
a_1=A_1+\varepsilon=\frac{521}{2000}=0.2605,
\]
\[
a_0=A_0+\varepsilon=0,\qquad
M=A_1-\varepsilon=\frac{491}{2000}=0.2455,
\]
\[
\delta=\frac{7}{250}=0.028,\quad
B_1=B_2=\frac{3}{20}=0.15,\quad
B_m=\frac{17}{100}=0.17\ (3\le m\le6).
\]
（一般 \(k\) 的这些常数相同；\(B_m\) 只在 \(m\le6\) 时用于最终支撑。）
Definition 5 的 \(J\) 用第一坐标 \(k\) 作 paired coordinate：
\[
J(G,H)=\sum_{m,m'=1}^{n}\int_{\substack{s\in[0,1]^{k-1}\\
 |s|\le\max\{A_m-\varepsilon,A_{m'}-\varepsilon\}}}
\Bigl[\int_{\substack{u\in[0,1]\\ |s|+u\in[a_{m-1},a_m)}}G(s,u)\,du\Bigr]
\Bigl[\int_{\substack{v\in[0,1]\\ |s|+v\in[a_{m'-1},a_{m'})}}H(s,v)\,dv\Bigr]ds .
\tag{1.1}
\]
\(F\) 在 \(T\) 外为零（或把 \(G,H\) 视为仅由 T 上的值定义），所以每个内层积分自动含
\(I(s,u)=\{i\le k-1:s_i>\delta\}\cup(\{k\}\text{ if }u>\delta)\) 的 active cap
\[
\sum_{i\in I(s,u)}t_i\le B_{m,|I(s,u)|}.
\tag{1.2}
\]

**一壳化。** 由 Round28，最终 \(m\le6\)；\(n=1\) 时
\(M_{1,1}=A_1-\varepsilon=M\)。用 \(s=(t_1,\dots,t_{k-1})\)，对
\(r=|\{i\le k-1:s_i>\delta\}|\) 及 \(\alpha=\mathbf1_{u>\delta}\)、
\(\beta=\mathbf1_{v>\delta}\) 分组。由 \(G,H\) 对称，固定前 \(r\) 个共享坐标为 active，
其余情况乘 \(\binom{k-1}{r}\)。定义
\[
\boxed{\ 
\begin{aligned}
D_{r,\alpha,\beta}:=\Bigl\{(s,u,v):\ 
&0\le s_i\le\delta\ (i>r),\quad \delta\le s_i\le1\ (i\le r),\\
&\delta\le u\le1\ (\alpha=1),\quad 0\le u\le\delta\ (\alpha=0),\\
&\delta\le v\le1\ (\beta=1),\quad 0\le v\le\delta\ (\beta=0),\\
&|s|\le M,\quad a_0\le|s|+u<a_1,\quad a_0\le|s|+v<a_1,\\
&\sum_{i=1}^{r}s_i+\alpha u\le B_{r+\alpha},\quad
 \sum_{i=1}^{r}s_i+\beta v\le B_{r+\beta}
\Bigr\}.
\end{aligned}}
\tag{1.3}
\]
（未写出的 \(t_i\in[0,1]\) 上界由 \(|s|+u<a_1<1\) 自动；若 \(r+\alpha>6\) 或
\(r+\beta>6\) 区域为空；\(B_0=+\infty\)。）于是
\[
\boxed{\ 
J(G,H)=\sum_{r=0}^{k-1}\binom{k-1}{r}
\sum_{\substack{\alpha,\beta\in\{0,1\}\\ r+\alpha\le6,\ r+\beta\le6}}
\int_{D_{r,\alpha,\beta}}G(s,u)H(s,v)\,ds\,du\,dv .
\ }
\tag{1.4}
\]
这是 Definition 5 (1.1) 的**精确 active-pattern 展开**，对一般 \(n\) 只需在
(1.4) 前对 \((m,m')\) 求和，并把 \(M,a_{m-1},a_m,B_{m,\cdot}\) 换成对应壳；
\(n=1\) 时上式就是全部。注意这里用了 \(\max\) 条件 \(|s|\le A_1-\varepsilon=M\)；
不是 \(A_1+\varepsilon=a_1\)。B-cap 用在**共享 active 和 \(+\) 本层的 \(u\)（若
\(\alpha=1\)）**上，即 (1.3) 的两条 cap。**这是 Definition 1 的直接条件（不是 \(T_{b,s}\) 的 cap）。**

---

## 2. 从 \(D_{r,\alpha,\beta}\) 到可编码的有限求和

### 2.1 一个 \(D_{r,\alpha,\beta}\) 的坐标平移与 IE

在 (1.3) 中令
\[
s_i=\delta+z_i\quad(i\le r),\qquad
u=\delta+x\ (\alpha=1),\qquad
v=\delta+y\ (\beta=1).
\]
对剩余的小坐标用
\[
\mathbf1_{0\le t\le\delta}=\mathbf1_{t\ge0}-\mathbf1_{t\ge\delta}.
\]
具体地，设
\[
I_{\rm small}=\{r+1,\dots,k-1\},\quad
J\subseteq I_{\rm small},\quad
\varepsilon_u\in\{0,1\}\ (\text{only if }\alpha=0),\quad
\varepsilon_v\in\{0,1\}\ (\text{only if }\beta=0).
\]
对 \(j\in J\) 写 \(s_j=\delta+w_j\)，否则 \(s_j=w_j\)；若 \(\alpha=0\) 且
\(\varepsilon_u=1\) 写 \(u=\delta+x\) 否则 \(u=x\)；\(v\) 同理。所有变量于是非负。
符号是 \((-1)^{|J|+\varepsilon_u+\varepsilon_v}\)（对 \(\alpha=1\) 视为该层已 shift、
不取 IE；令 \(\varepsilon_u=0\) 或直接计1个 \(\delta\)）。记
\[
q_1:=r+|J|+\alpha+(1-\alpha)\varepsilon_u,\qquad
q_2:=r+|J|+\beta+(1-\beta)\varepsilon_v.
\tag{2.1}
\]
（每个 \(q\) 是这一层被平移了 \(\delta\) 的坐标数；共享坐标计入两层。）
以下把 \(u\) 经上述 shift 后的非负变量记为 \(x\)（即 \(\alpha=1\) 或
\(\alpha=0,\varepsilon_u=1\) 时 \(u=\delta+x\)，否则 \(x=u\)）；把 \(v\) 的对应变量
记为 \(y\)。令
\[
Z=\sum_{i=1}^{k-1}z_i,\qquad
U=\sum_{i=1}^{r}z_i.
\]
则 (1.3) 的线性约束变为（全部变量 \(\ge0\)）
\[
\boxed{\begin{aligned}
&Z+x\in[a_0-q_1\delta,\ a_1-q_1\delta)
 \ \Longleftrightarrow\ 
a_0\le q_1\delta+Z+x<a_1,\\
&Z+y\in[a_0-q_2\delta,\ a_1-q_2\delta),\\
&Z\le M-(r+|J|)\delta,\\
&U+\alpha x\le B_{r+\alpha}-(r+\alpha)\delta,\\
&U+\beta y\le B_{r+\beta}-(r+\beta)\delta,\\
&z_i\ge0,\ x\ge0,\ y\ge0.
\end{aligned}}
\tag{2.2}
\]
可见一般 \(D_{r,\alpha,\beta}\) 是一个
**有理多面锥**：两个“共享 \(+\) 各自层”的总数区间、一个共享总数上限、
两个共享 active 和 cap；不是单一 \(T_{b,s}\)。p.33 的 \(T_{b,s}\) 是忽略第二层/外层
后的单层 building block。

### 2.2 展开成单项式后的 exact finite sum

对单项式 \(G(s,u)=s^a u^p\)、\(H(s,v)=s^b v^q\)（\(a,b\in\mathbb N^{k-1}\)，
\(p,q\in\mathbb N\)），(2.2) 中的被积函数在每次 shift 后用二项式展开为
\(z,x,y\) 的单项式：
\[
(\delta+z_i)^{a_i}=\sum_{\beta_i=0}^{a_i}\binom{a_i}{\beta_i}\delta^{a_i-\beta_i}z_i^{\beta_i},
\quad\text{etc.}
\tag{2.3}
\]
于是每个有限项都是以下**带多面锥约束的 monomial 积分**：
\[
\mathcal M_{r,\alpha,\beta;q_1,q_2}
(a,p;b,q)
:=
\int_{\substack{z\in\mathbb R_{\ge0}^{k-1},\ x,y\in\mathbb R_{\ge0}\\
a_0\le q_1\delta+Z+x<a_1\\
a_0\le q_2\delta+Z+y<a_1\\
Z\le M-(r+|J|)\delta\\
U+\alpha x\le C_1,\ U+\beta y\le C_2}}
z^a x^p y^q\,dz\,dx\,dy ,
\tag{2.4}
\]
其中
\[
C_1=B_{r+\alpha}-(r+\alpha)\delta,\qquad
C_2=B_{r+\beta}-(r+\beta)\delta.
\]
（这里把 IE 后的指数仍记作 \(a,b,p,q\)；每次 shift 的符号/二项式系数在求和外。）
(1.4) 中
\[
J(G,H)=\sum_{r,\alpha,\beta}\binom{k-1}{r}
\sum_{\text{shifts, IE}}\text{sign}\sum_{\text{binomial terms}}\text{coeff}\,
\mathcal M_{r,\alpha,\beta;q_1,q_2}(\cdot)\,,
\tag{2.5}
\]
这是对 \(r,\alpha,\beta\)、\(J\subseteq I_{\rm small}\)、\(\varepsilon_u,\varepsilon_v\)
以及 (2.3) 的有限二项式指标的**精确有限求和**。每一项 \(\mathcal M\) 是一个
有理 polytope（顶点由 (2.2) 的线性不等式解出）；对 \(k=2,3\) 可直接手算/三角剖分。
一般 \(k\) 可把 \(\mathcal M\) 的积分用精确的顶点枚举/三角剖分（Round27 所用的
barycentric 公式）或把 (2.2) 再作 inclusion-exclusion 化为 \(\Phi\) 求和。**这里
没有新的解析数论假设；只是精确有理多面体积分。**

> 若要只用 §5.2 的单层 building block：对每项 \(\mathcal M\) 先对
> \(x,y\) 积分（它们只出现在两个线性区间和 cap 中，见 (2.4)），把结果写成对
> \(z\) 的多项式乘指示函数；剩下的 \(z\)-区域带的是 Definition 1 的
> **large-coordinate (U) cap**。这是从 J 直接得到的 \(U\)-cap mixed block，
> **不是** p.33 的 \(T_{b,s}\)：原文 \(T_{b,s}\) 的 cap 是 small 的
> \(V=\sum v_j<D\)（见下一小节）。\(U\)-cap block 可按 (2.2) 的有理多面体
> 或直接用 \(\Phi\) 计算；本轮不再把它称作 \(T_{b,s}\)。
> 这一步是精确的有限分段，但会产生多个 min/max 分支；在 \(k=2,3\) 不需要做高维
> 化简（直接 (2.4) 即可手算）。

### 2.3 p.33 的 \(T_{b,s}\)：按 \(V:=\sum v_j<D\) 的正确修正

按 p.32–33 的推导，定义（cap 在 small 的 \(v\)-组；这是原文最自然的
\(r/s\) 下标修正）
\[
\mathfrak T_{r,s}([L,H),D;a,b)
:=\int_{\substack{u\in[\delta,1]^r,\ v\in[0,\delta]^s\\
 L\le |u|+|v|<H,\quad V:=|v|=\sum_{j=1}^s v_j\le D}}u^a v^b\,du\,dv .
\tag{2.6}
\]
（\(r\) 个 large、\(s\) 个 small。原文印的 \(v_1+\cdots+v_r<D\) 只有 \(s\) 个
\(v_j\)，正确下标是 \(v_1+\cdots+v_s\)。p.32–33 的推导确实只用 \(V<D\)，
**没有 \(U=\sum u_i<D\) 上界**。此前把它改成 \(|u|\le D\) 的读法是错误的、
现已撤回；若要另做 \(U\)-cap block，须另行声明，不能称为 \(T_{b,s}\)。）
令
\[
u_i=\delta+z_i\ (i\le r),\qquad
v_j=\delta+w_j\ (j\in J),\quad v_j=w_j\ (j\notin J),\quad J\subseteq[s].
\]
则
\[
\begin{aligned}
\mathfrak T_{r,s}([L,H),D;a,b)
&=\sum_{J\subseteq[s]}(-1)^{|J|}
\int_{\substack{z\in\mathbb R_{\ge0}^r,\ w\in\mathbb R_{\ge0}^s\\
 L-r\delta-|J|\delta\le |z|+|w|<H-r\delta-|J|\delta\\
 |w|\le D-|J|\delta}}
\prod_{i=1}^{r}(\delta+z_i)^{a_i}
\prod_{j\in J}(\delta+w_j)^{b_j}
\prod_{j\notin J}w_j^{b_j}\,dz\,dw .
\end{aligned}
\tag{2.7}
\]
（这是对小 \(v\) 的 box IE 后再 shift；若 \(D<|J|\delta\) 该 \(J\) 项为零。
这里 \(|v|=|J|\delta+|w|\)，故 cap 变成 \(|w|\le D-|J|\delta\)，仍是
small 的 \(w\)-组 cap。）
把 \((\delta+z_i)^{a_i},(\delta+w_j)^{b_j}\) 用 (2.3) 展开，每一项的积分为
（**被 cap 的组是 \(w\) 组**）
\[
\mathcal V_{p,q}^{r,s}(T;C):=
\int_{\substack{z\in\mathbb R_{\ge0}^r,\ w\in\mathbb R_{\ge0}^s\\
 |z|+|w|\le T,\ |w|\le C}}z^p w^q\,dz\,dw .
\tag{2.8}
\]
即 Round26 的 \(\Phi\)（cap 在第一个变量组）互换 \(z,w\) 两组与 \(r,s\)。对
\(P=|p|,Q=|q|\)：
\[
\mathcal V_{p,q}^{r,s}(T;C)=
\begin{cases}
\displaystyle \frac{\prod p_i!\prod q_j!}{(P+Q+r+s)!}\,T^{P+Q+r+s},
 & C\ge T\ \text{或无 cap},\\[2ex]
\displaystyle
\frac{\prod p_i!\prod q_j!}{(Q+s-1)!(P+r)!}
\sum_{j=0}^{P+r}(-1)^j\binom{P+r}{j}
\frac{T^{P+r-j}C^{Q+s+j}}{Q+s+j},
 & 0<C<T ,
\end{cases}
\tag{2.9}
\]
（另：\(r=0\) 或 \(s=0\) 分别退化为 \(T^?/?!\) 的 Dirichlet 式；\(T\le0\) 或 \(C\le0\)
为0）。这就是 p.33 所说“用 \(C,D\) 系数可算”的精确、逐项可编码实现；与 Round29
的 \(C_{m,i},D_{m,i}\) 的关系是：若 \(r=0,s=k\)，把 (2.7)–(2.9) 中的上界缩放
\(H\) 后就是 \(C_{m,i}\)；若 \(s=0\)，同理是 \(D_{m,i}\)。具体地
\[
\int_{\substack{v\in[0,\delta]^s\\ |v|<B}}v^b(B-|v|)^c dv
=B^{s+|b|+c}F_s(s,b,c;\delta/B),
\qquad
\int_{\substack{u\in[\delta,1]^r\\ |u|<B}}u^a du
=B^{r+|a|}F_b(r,a,0;\delta/B)
\tag{2.10}
\]
（分别代入 \(\sum_i C_{\ell,i}\delta^i\)、\(\sum_iD_{\ell,i}\delta^i\)；
\(\ell=\lfloor B/\delta\rfloor\)）。式 (2.10) 正是 Round29 的 C/D 系数接到
\(T_{b,s}\) 的接口；混合 \(r,s>0\) 的情形由 (2.7)–(2.9) 给出。

---

## 3. 与原文的对应（明确原文/修补）

**原文（直接来自 Definition 5 p.4, §5.2 pp.31–33）**

- \(J(G,H)\) 的三重积分形式 (1.1) 与 \(m,m'\) max 条件；
- \(T_s(k),T_b(k)\) 的定义，\(C_{m,i},D_{m,i}\) 的 δ-多项式 (Round29 (2.1));
- p.32 \(b>0\) 的 \(y\)-积分变换；
- p.33 \(T_{b,s}(k)\) 与“用 C,D 系数算”的总思路。

**补写与下标修正（本文件）**

- (1.3)–(1.4) 的 active-pattern 求和（用 \(r,\alpha,\beta\) 和 \(\binom{k-1}{r}\)；
  原文未写出 J 的这层展开）。其中两条 B-cap 直接来自 Definition 1 的
  active（large）坐标条件，是 **J 公式自身的 cap**，不是 \(T_{b,s}\) 的 cap；
- (2.1)–(2.5) 的 shift/IE 显式组装；
- p.33 的 \(T_{b,s}\) 下标修正：\(v_1+\cdots+v_r<D\) 应读作
  \(V:=\sum_{j=1}^s v_j<D\)（p.32–33 推导只用 \(V<D\)，没有 \(U<D\)）。
  修正后的 \(T_{b,s}\) 与显式求和见 (2.6)–(2.9)（原文只说“can be expressed
  in terms of”，没给完整 \(\mathcal V\) 公式）。
- **撤回**：把 \(T_{b,s}\) 的 cap 改为 \(|u|\le D\) 的“U-cap proof-consistent”
  解释是错的；那是一个不同的块。J 的 active-pattern 公式不依赖 \(T_{b,s}\)，
  仍由 Definition 5 + Definition 1 独立成立（已获 verifier ACCEPT）。

**对最终 \(c_1=c_2=0\) 的影响**

- 最终只用 \(M_2=kJ\)、\(J\) 定义如 (1.1)；\(K\)-terminal（Round27/29）不进入。
  \(T_{b,s}\) 的 V-cap 修正不是 J active-pattern 公式的推导前提；J 公式独立。
  它也不影响 \(K\) 的修补；
- 原文 p.34 的最终数值证书（有理 \(c\) 或比值）仍未印出；本报告只是 J 的
  exact assembly，不声称 \(H_1\le240\) 的数值已验证。

---

## 4. \(k=2,3\) 手工/伪代码检查

### 4.1 标量 \(G=H=1\) 的约化公式

对固定 \(s\in[0,1]^{k-1}\)，令
\[
r=|\{i:s_i>\delta\}|,\qquad
S_A=\sum_{i:s_i>\delta}s_i,\quad
B_0:=+\infty,\quad
t:=a_1-|s|.
\]
第一层允许的 \(u\) 的长度为
\[
\boxed{\ 
L(s)=\mathbf1_{\{S_A\le B_r\}}\min\{\delta,t\}
+\mathbf1_{\{t>\delta\}}
  \Bigl[\min\{t,B_{r+1}-S_A\}-\delta\Bigr]_+,
\qquad [z]_+:=\max(z,0).
\ }
\tag{4.1}
\]
理由：\(u\in[0,\delta]\) 段 active 数仍为 \(r\)，cap 只要 \(S_A\le B_r\)；
长度 \(\min(\delta,t)\)。\(u\in[\delta,\min(t,B_{r+1}-S_A)]\) 段 active 数 \(r+1\)，
长度正是上式第二项。于是
\[
J(1,1)=\int_{\substack{s\in[0,1]^{k-1}\\ |s|\le M}}L(s)^2\,ds .
\tag{4.2}
\]
这是对 \(k=2,3\) 可手算的：\(k=2\) 只有一维分段积分；\(k=3\) 是二维分段多项式
积分（可按 \(s_i>\delta\)、\(|s|=\delta\)、\(|s|=a_1-\delta\)、\(|s|=M\) 等
超平面切分）。一般 \(k\) 同样可按 (2.4) 做。

### 4.2 \(k=2\) 的显式分段值

最终参数下 \(k=2\)，\(s\in[0,M]=[0,491/2000]\)，\(M< a_1\)。由 (4.1) 分段得
（\(r=0\) on \(s\le\delta\); \(r=1\) on \(s>\delta\)）：
\[
L(s)=
\begin{cases}
3/20, & 0\le s\le 7/250,\\
3/20-s, & 7/250\le s\le 61/500,\\
7/250, & 61/500\le s\le 3/20,\\
0, & 3/20< s\le 491/2000.
\end{cases}
\tag{4.3}
\]
因此
\[
\begin{aligned}
J(1,1)
&=\frac{3}{20}^{\!2}\frac{7}{250}
+\int_{7/250}^{61/500}\Bigl(\frac{3}{20}-s\Bigr)^2ds
+\Bigl(\frac{7}{250}\Bigr)^{\!2}
 \Bigl(\frac{3}{20}-\frac{61}{500}\Bigr)\\
&=\frac{468719}{375000000}.
\end{aligned}
\tag{4.4}
\]
这与 Round27 的 exact final-support \(J(1,1)\) 值
\(468719/375000000\) **完全一致**（`check_j_pattern.py` 已精确断言）。

### 4.3 \(k=3\) 与伪代码

同一 (4.1)–(4.2) 的二维分段积分给出
\[
J(1,1)=\frac{9947101}{150000000000}
\]
（Round27 exact 值）。`check_j_pattern.py` 用 SciPy 两次数值积分得到
\(6.63140096\ldots\times10^{-5}\)，与 exact 值 \(6.63140067\ldots\times10^{-5}\)
差 \(2.96\times10^{-12}\)；< \(5\times10^{-10}\)。这不是证明，而是对公式形状的
独立数值核对；k=2 的断言是精确的。

**可直接抄写的伪代码（对任意对称 \(G,H\)，最终一壳）**

```text
J(G,H) = 0
for r in 0..k-1:
  if r > 6: continue
  for alpha in {0,1}:
    for beta in {0,1}:
      if r+alpha > 6 or r+beta > 6: continue
      # canonical active shared set {1,...,r}; multiply by C(k-1,r)
      # split D_{r,alpha,beta} defined by (1.3).
      for each pair of monomials of G,H (or use polynomial representation):
         integrate monomial s^a u^p * s^b v^q over D_{r,alpha,beta}
         # via shift s_i=delta+z_i, u=delta+x (alpha=1), etc.
         # and box inclusion-exclusion on small coordinates (2.1)-(2.4);
         # each term is K_{p,q}^{r,s}(T,C) from (2.9) with rational inputs.
      add C(k-1,r) * integral
```

对 \(k=2,3\) 也可以**根本不展开多项式**，直接用 (4.1)–(4.2) 对
\(G=H=1\) 检查；若 \(G,H\) 为 \(s,u\) 的多项式，把 (4.1) 换成一元
\(\int u^p du\) 的分段原函数即可（对 k=2 手算；k=3 对 s 的二重积分）。

---

## 5. 已核对/未完成/需确认

- **已严格写出**：最终一壳的 (1.3)–(1.4) active-pattern J 公式；
  (2.1)–(2.5) 的 shift/IE finite sum；
  (2.6)–(2.9) 的 \(T_{b,s}\) 修正公式与 \(\Phi\) 闭式；
  (4.1)–(4.4) 的 \(k=2\) 精确分段值、\(k=3\) 的数值核对。
- **已与已有工具对照**：Round27 final-support exact \(J(1,1)\) 值
  \(468719/375000000\) (k=2)、\(9947101/150000000000\) (k=3) 与 (4.2) 一致。
- **已修正的原文下标问题**：p.33 \(T_{b,s}\) 的 \(v_1+\cdots+v_r<D\) 应读作
  \(V:=\sum_{j=1}^s v_j<D\)（p.32–33 的推导只用 \(V<D\)，无 \(U<D\)）。
  此前“U-cap 是 proof-consistent”的解释已撤回；若有人确实要使用 \(U\)-cap 的
  另一个混合块，那需要作者另行确认，不能称为原文的 \(T_{b,s}\)。
  J active-pattern 公式（§1）与此无关、独立成立。
- **未完成**：没有把 (2.4) 的高维 polytope 积分在 k=49 实际算出；没有 k=49
  的数值 J 或 \(M_2\) 证书。没有证明任何新的分布输入。
- **备注**：原文 p.34 的 \(c\) 仍未给出；本报告不把它作为已验证数值。

---

## 6. 引用位置

- Stadlmann, arXiv:2608.31126v1：Definition 5 p.4（\(I,J,K\) 与三重积分），
  §5.2 pp.31–33（\(T_s,T_b\)，\(C_{m,i},D_{m,i}\) 与 \(T_{b,s}\) 公式），
  p.33 的 \(r/s\) 下标；最终参数 p.34。
- 本仓库：Round27 `hybrid_M2_formulas.md`（Definition 5 的 J/ K 修补），
  Round28 `round28_symmetric_dp.md`（active count / state counts），
  Round29 `round29_cd_recurrence.md`（C/D 闭式）。
- 验证脚本：`tmp/round30/prover/check_j_pattern.py`（k=2 exact + k=3 quadrature）；
  输出 `check_j_pattern_output.txt`。
