# Round 33 prover：一般 \(k\) 的 U-cap 组装（accepted active-pattern J 的逐块求值）

- 起点：Round30 已获 verifier ACCEPT 的 active-pattern 公式（该文件 `tmp/round30/prover/round30_j_assembly.md` (1.3)–(1.4)）；
  Stadlmann arXiv:2608.31126v1 Definition 1 p.3、Definition 5 p.4。
- 本轮只写 `tmp/round33/prover/`；未改 `docs/`。
- **重要区分**：这里的 cap 是 J 的 **U-cap**：
  \[
  \textstyle\sum_{i\le r}s_i+\alpha u\le B_{r+\alpha},\quad
  \sum_{i\le r}s_i+\beta v\le B_{r+\beta},
  \]
  它是 Definition 1 的 active/large 坐标 cap，**不是** p.33 的 \(T_{b,s}\) 的
  \(V:=\sum v_j<D\) cap。本轮完全不使用 p.33 的 \(T_{b,s}\) 作为组装对象。

---

## 0. 本轮结果

1. 对 accepted 的 \(D_{r,\alpha,\beta}\) 积分，在完成 shift/box-IE 后，\(k-1\) 个共享
   \(z\)-变量只通过两个总和
   \[
   U:=\sum_{i=1}^{r}z_i,\qquad V:=\sum_{i=r+1}^{k-1}z_i,\qquad Z=U+V
   \]
   进入所有约束。对固定的 \(r,s=k-1-r\)、固定二项式展开项
   \(z^{c}x^{p}y^{q}\)（\(c\in\mathbb N^{k-1}\)），可用 Dirichlet 角积分把
   \(k-1\) 维积分压成 **4 维**积分：
   \[
   \int z^{c}x^py^q\,dzdxdy
   =\frac{c^{(r)}!\,c^{(s)}!}{(A+r-1)!(B+s-1)!}
     \int_{\mathcal R_{r,s}^{\alpha,\beta}}
       U^{A+r-1}V^{B+s-1}x^p y^q\,dU\,dV\,dx\,dy,
   \tag{0.1}
   \]
   其中 \(A=|c^{(r)}|\)、\(B=|c^{(s)}|\)，\(c^{(r)}\) 为前 \(r\) 个分量、
   \(c^{(s)}\) 为后 \(s\) 个分量；\(\mathcal R\) 见 (2.2)。这只适用于
   \(r,s>0\)；边界情形 §2.4 另行给出。
2. 这给出一个 **新的结构性压缩**：不再需要保留 \(k\)-维分区指数向量或
   69M 的 \((\lambda,b)\) 状态。每个 pattern 的积分核只依赖于四个总数
   \((A,B,p,q)\)，个数为
   \[
   \binom{2D+4}{4}=111\,930\ (D=19)\ \text{或}\ 163\,185\ (D=21).
   \]
   再利用最终外层界 \(Z\le M-(r+j)\delta\)（\(M=491/2000\)）可得
   \(r+j\le\lfloor M/\delta\rfloor=8\)，把 IE shift pattern
   \((r,\alpha,\beta,j,\varepsilon_u,\varepsilon_v)\) 从 2683 个截到 **363 个**。
   最坏（不利用稀疏性）核值数约
   \[
   363\cdot 111\,930=40\,630\,590\ (D=19),\qquad
   363\cdot 163\,185=59\,236\,155\ (D=21).
   \]
   这是比 Round28 的 69M 状态、158B 系数表大幅度的压缩；但是否能在本仓库
   实现为可跑程序还未验证，仍需实现 4D 有理多面体积分和系数聚合。
3. **原文/修补**：Definition 5 的 \(J\) 三重积分和 Definition 1 的 B-cap 是原文；
   active-pattern 分解、shift/IE、角积分和 (0.1) 是我们为求值做的推导。
   没有使用 paper \(T_{b,s}\) 的 \(V<D\)；本文件的 \(U\)-cap 不是它的替代解释，
   而是直接来自 accepted J 的 caps。

---

## 1. 记号：accepted \(D_{r,\alpha,\beta}\)

最终一壳（\(n=1\)）参数：
\[
a_0=0,\quad a_1=A_1+\varepsilon=\frac{521}{2000},\quad
M=A_1-\varepsilon=\frac{491}{2000},\quad
\delta=\frac{7}{250}.
\]
\[
B_0:=+\infty,\quad B_1=B_2=\frac{3}{20},\quad
B_m=\frac{17}{100}\ (3\le m\le6);
\]
若 \(r+\alpha>6\) 或 \(r+\beta>6\) 则区域为空。accepted 公式：
\[
J(G,H)=\sum_{r=0}^{k-1}\binom{k-1}{r}
\sum_{\substack{\alpha,\beta\in\{0,1\}\\r+\alpha\le6,\ r+\beta\le6}}
\int_{D_{r,\alpha,\beta}}G(s,u)H(s,v)\,ds\,du\,dv .
\tag{1.1}
\]
令 \(s=(t_1,\dots,t_{k-1})\)，\(D_{r,\alpha,\beta}\) 是满足
\[
\begin{gathered}
\delta\le s_i\le1\ (i\le r),\quad 0\le s_i\le\delta\ (i>r),\\
\delta\le u\le1\ (\alpha=1),\quad 0\le u\le\delta\ (\alpha=0),\\
\delta\le v\le1\ (\beta=1),\quad 0\le v\le\delta\ (\beta=0),\\
|s|\le M,\quad a_0\le |s|+u<a_1,\quad a_0\le |s|+v<a_1,\\
\sum_{i=1}^{r}s_i+\alpha u\le B_{r+\alpha},\quad
\sum_{i=1}^{r}s_i+\beta v\le B_{r+\beta}
\end{gathered}
\tag{1.2}
\]
的区域。**这里两条 cap 属于 active/shared 的 \(s_i\)（加上可能 active 的 \(u/v\)）；
从不变成 small 的 \(V=\sum v_j<D\)。** 记住两者的区别。

---

## 2. U-cap 组装的精确公式

### 2.1 单层 shift / box inclusion-exclusion（沿用 Round30）

对 \(i\le r\) 写 \(s_i=\delta+z_i\)；对 \(i>r\) 的 small 共享坐标，用
\[
\mathbf1_{0\le t\le\delta}=\mathbf1_{t\ge0}-\mathbf1_{t\ge\delta}.
\]
取 \(j\) 个（可用对称性固定前 \(j\) 个）small 共享坐标 shift：
\[
J\subseteq\{r+1,\dots,k-1\},\quad |J|=j\le s:=k-1-r;
\]
对 \(i\in J\) 写 \(s_i=\delta+z_i\)，否则 \(s_i=z_i\)。再用
\(\varepsilon_u\in\{0,1\}\)（若 \(\alpha=0\)；若 \(\alpha=1\) 则 \(u=\delta+x\)
已 shift，不再 IE）和 \(\varepsilon_v\) 处理 \(u,v\in[0,\delta]\)。符号为
\[
(-1)^{j+\varepsilon_u+\varepsilon_v}
\]
（\(\alpha=1\) 时不取 \(\varepsilon_u\)；\(\beta=1\) 同理）。
定义
\[
q_1:=r+j+\alpha+(1-\alpha)\varepsilon_u,\qquad
q_2:=r+j+\beta+(1-\beta)\varepsilon_v,
\tag{2.1}
\]
（各层被平移 \(\delta\) 的坐标数）。令
\[
U=\sum_{i=1}^{r}z_i,\quad V=\sum_{i=r+1}^{k-1}z_i,\quad Z=U+V,
\]
\[
M_0:=M-(r+j)\delta,\qquad
L_i:=a_0-q_i\delta,\qquad H_i:=a_1-q_i\delta\quad(i=1,2),
\]
\[
C_1:=B_{r+\alpha}-(r+\alpha)\delta,\qquad
C_2:=B_{r+\beta}-(r+\beta)\delta.
\tag{2.2}
\]
则 \(D_{r,\alpha,\beta}\) 经 shift/IE 后变成（所有变量非负）的限制：
\[
\boxed{\ 
\begin{gathered}
L_1\le Z+x<H_1,\qquad L_2\le Z+y<H_2,\qquad Z\le M_0,\\
U+\alpha x\le C_1,\qquad U+\beta y\le C_2,\\
z_i\ge0\ (1\le i\le k-1),\quad x\ge0,\quad y\ge0.
\end{gathered}}
\tag{2.3}
\]
若 \(\alpha=0\)，第一条 cap 是 \(U\le C_1\)（\(x\) 不出现）；\(\beta\) 同理。
若 \(r+\alpha=0\)，\(B_0=\infty\) 表示 cap 不存在。若 \(M_0<0\) 或
\(H_i\le0\)，该 IE 项为空。注意 (2.3) 中两个 cap 与两个 total band 是
**联立**的，不能把 cap 单独替换成“U 上界”；尤其当 \(\alpha=1\) 时 cap 限制的是
\(U+x\) 而不是 \(U\)。

**固定 \(U,V\) 的 \(x,y\) 区间（cap 与 total band 的交）：**
\[
x\in
\begin{cases}
[\max(0,L_1-Z),\ \min(H_1-Z,\ C_1-U)),&\alpha=1,\\
[\max(0,L_1-Z),\ H_1-Z),&\alpha=0,
\end{cases}
\tag{2.4}
\]
（若 \(\alpha=0\) 还需 \(U\le C_1\)）；\(y\) 同式把 \((1,\alpha,C_1)\) 换成
\((2,\beta,C_2)\)。只有在 \(\alpha=1\) 时 cap 会截断 \(x\) 的上端。
这就是“cap 与 total band 的交”的显式写法。

### 2.2 U/V 角积分（核心压缩）

对任意 \(c=(c_1,\dots,c_{k-1})\in\mathbb Z_{\ge0}^{k-1}\)、\(x^{p}y^{q}\)，
设
\[
c^{(r)}:=(c_1,\dots,c_r),\quad
c^{(s)}:=(c_{r+1},\dots,c_{k-1}),\quad
A:=|c^{(r)}|,\quad B:=|c^{(s)}|.
\]
记 \(c^{(r)}!:=\prod_{i=1}^{r}c_i!\)、\(c^{(s)}!:=\prod_{i=r+1}^{k-1}c_i!\)。
当 \(r,s>0\) 时，在固定 \(U,V\) 的角变量上有
\[
\int_{\substack{z_{1..r}\ge0\\ \sum z_i=U}}z_{1..r}^{c^{(r)}}d\sigma
=\frac{\prod_{i=1}^{r}c_i!}{(A+r-1)!}\,U^{A+r-1},
\tag{2.5}
\]
对 \(z_{r+1..k-1}\) 同理为
\(\prod_{i=r+1}^{k-1}c_i!\,V^{B+s-1}/(B+s-1)!\)。因此
\[
\boxed{\ 
\int_{\substack{z\in\mathbb R_{\ge0}^{k-1}\\\text{且满足 (2.3)}}}
z^{c}x^{p}y^{q}\,dz\,dx\,dy
=\frac{c^{(r)}!\,c^{(s)}!}{(A+r-1)!(B+s-1)!}
\int_{\mathcal R_{r,s}^{\alpha,\beta}}
U^{A+r-1}V^{B+s-1}x^p y^q\,dU\,dV\,dx\,dy ,
\ }
\tag{2.6}
\]
其中
\[
\mathcal R_{r,s}^{\alpha,\beta}=
\Bigl\{(U,V,x,y)\in\mathbb R_{\ge0}^4:
\text{ (2.3) holds with }Z=U+V\Bigr\}.
\tag{2.7}
\]
式 (2.6) 是**精确恒等式**（把 \(z\) 分成两个非负正交群的极坐标/Dirichlet 分解）；
Jacobi 因子已被 Dirichlet 积分吸收。它把原来 \(k-1\) 维的 \(z\)-积分变为 **4 维**
\((U,V,x,y)\) 积分，并且 (2.7) 的系数只依赖 \((A,B,p,q)\) 及
\((r,s,\alpha,\beta,q_1,q_2,C_1,C_2,M_0)\)，不依赖 \(c\) 的具体形状
（具体形状只通过 \(c^{(r)}!c^{(s)}!\) 的乘积因子进入）。
当 \(r=s=1\) 等也都适用；\(r=1\) 时 (2.5) 两边均为 \(U^{c_1}\)（因子
\(c_1!/(c_1+0)!=1\)），无需特殊处理。

**全局 Dirichlet 校验。** 若去掉 cap 和 total band，只留 \(Z\le T\)，则 (2.6)
右边
\[
\frac{c^{(r)}!c^{(s)}!}{(A+r-1)!(B+s-1)!}\cdot
\frac{(A+r-1)!(B+s-1)!}{(A+B+r+s)!}T^{A+B+r+s}
=\frac{c^{(r)}!c^{(s)}!}{(A+B+r+s)!}T^{A+B+r+s},
\]
正是 \(\int_{z_i\ge0,\ |z|\le T}z^c dz\) 的 Dirichlet 值。这核对 (2.6) 的
归一化。

### 2.3 对 \(G,H\) 的完整 exact finite formula

对每个 \((r,\alpha,\beta)\)、每个 \(j=0,\dots,s\)、每个
\(\varepsilon_u,\varepsilon_v\)，令
\[
G_{\rm sh}(z,x)
=G(s_{\rm sh},u_{\rm sh})\quad\text{（把所有规定变量 shift 为 }\delta+z,
\delta+x\text{ 或 }z,x\text{）},
\]
\[
H_{\rm sh}(z,y)
=H(s_{\rm sh},v_{\rm sh}).
\]
把它们相乘，按单项式
\[
G_{\rm sh}(z,x)H_{\rm sh}(z,y)
=\sum_{c,p,q} w^{\,j,\varepsilon_u,\varepsilon_v}_{c,p,q}\,
z^{c}x^{p}y^{q}
\tag{2.8}
\]
展开。则 \(D_{r,\alpha,\beta}\) 的积分为
\[
\boxed{\ 
\begin{aligned}
\mathcal U_{r,\alpha,\beta}(G,H)
&=(-1)^{j}\sum_{j=0}^{s}\binom{s}{j}
\sum_{\substack{\varepsilon_u\in E_\alpha\\\varepsilon_v\in E_\beta}}
(-1)^{\varepsilon_u+\varepsilon_v}
\sum_{c,p,q}w^{\,j,\varepsilon_u,\varepsilon_v}_{c,p,q}
\\
&\qquad\times
\frac{c^{(r)}!\,c^{(s)}!}{(A+r-1)!(B+s-1)!}
\int_{\mathcal R_{r,s}^{\alpha,\beta}}
U^{A+r-1}V^{B+s-1}x^p y^q\,dU\,dV\,dx\,dy ,
\end{aligned}}
\tag{2.9}
\]
其中 \(E_1:=\{0\}\)（不取 IE shift）、\(E_0:=\{0,1\}\)，\(s=k-1-r\)，
\(j\) 的有效值进一步由 \(M_0\ge0\) 截到 \(0\le j\le8-r\)，且 \(w\) 的系数已包含
shift 后的符号/二项式系数。

> **取整核对。** \(M/\delta=(491/2000)/(7/250)=491/56=8.7678...\)，所以
> \(r+j\le8\)。若 \(r+j=8\)，\(M_0=491/2000-224/1000
> =491/2000-448/2000=43/2000>0\)；若 \(r+j=9\)，\(M_0<0\)。因此
> \(0\le j\le8-r\)。Round28 的 global active bound \(r+\alpha\le6\) 仍先用。

对 J 的总和：
\[
\boxed{\ 
J(G,H)=\sum_{r=0}^{k-1}\binom{k-1}{r}
\sum_{\substack{\alpha,\beta\\r+\alpha\le6,\ r+\beta\le6}}
\mathcal U_{r,\alpha,\beta}(G,H).
\ }
\tag{2.10}
\]
这就是把 accepted active-pattern J 化为有限个 **4 维有理多面体积分** 的精确
公式。因子 \(\binom{k-1}{r}\) 来自 shared active set 的对称性；
\(\binom{s}{j}\) 来自 small shared coordinates 的 IE 子集对称性（固定 active set
后所有 \(j\)-元子集积分相同）。

### 2.4 \(r=0\)、\(r=1\)、\(s=0\) 的边界

- **\(r\ge1,s\ge1\)**：直接用 (2.6)/(2.9) 的四维式。\(r=1\) 已包含在其中。
- **\(r=0,s=k-1>0\)**：没有 \(z_{1..r}\)、没有 \(U\) 变量；令 \(U=0\)、
  \(\sum_{i=1}^r\to0\)。角积分只作用于 \(V\)：
  \[
  \int z^{c}\cdots dz
  =\frac{c^{(s)}!}{(B+s-1)!}
  \int_{\mathcal R_{0,s}^{\alpha,\beta}\cap\{U=0\}}
  V^{B+s-1}x^p y^q\,dV\,dx\,dy
  \tag{2.11}
  \]
  （\(c^{(r)}!=(A+r-1)!:=1\)，不要套用 \(r=0\) 的 \((-1)!\)）。
  cap (2.3) 变成 \(\alpha x\le C_1\)、\(\beta y\le C_2\)（
  \(C_1=B_\alpha-\alpha\delta\)；\(\alpha=0\) 时 \(B_0=\infty\) 无 cap）。
- **\(s=0,r=k-1\)**：没有 \(V\)、令 \(V=0\)；只用
  \[
  \int z^{c}\cdots dz
  =\frac{c^{(r)}!}{(A+r-1)!}
  \int_{\mathcal R_{r,0}^{\alpha,\beta}\cap\{V=0\}}
  U^{A+r-1}x^p y^q\,dU\,dx\,dy .
  \tag{2.12}
  \]
  （如 \(k=2,r=1\) 就是此形：\(U=z_1\)。）
- \(r=s=0\) 只发生于 \(k=1\)，本问题 \(k\ge2\) 不用。
- 若 \(r+\alpha=0\) 或 \(r+\beta=0\)，对应 cap 空（\(B_0=\infty\)）；若
  \(r+\alpha>6\) 或 \(r+\beta>6\)，该 \(D_{r,\alpha,\beta}\) 为空，直接跳过。

### 2.5 如何真正算 4 维积分（可编码内核）

对每个固定参数 \((\alpha,\beta,r,s,q_1,q_2,M_0,C_1,C_2)\)，\(\mathcal R\) 是
4 维 rational polytope，由 (2.3) 的线性不等式给出。可用两种完全有限的方法：

1. **精确顶点枚举 + 三角剖分**（同 Round27 `polytope_triangulation.py` 的
   方法，维度降到 4 后更小）：枚举顶点，选一个 triangulation（Delaunay 仅
   用于选组合；顶点/行列式/积分全部为有理数），每个 4-simplex 上用
   \[
   \int_{\Delta_d}\lambda_0^{e_0}\cdots\lambda_d^{e_d}\,d\lambda
   =\frac{\prod_i e_i!}{(d+\sum_i e_i)!}
   \tag{2.13}
   \]
   乘以顶点 Jacobian 绝对值和多项式系数。有限求和得到精确有理数。
2. **嵌套一维积分**：例如先按 (2.4) 对 \(x\) 积、对 \(y\) 积（二者只各出现在
   一个区间和一个 cap 中）；余下是 \(U,V\) 上带 \(\min/\max\) 分段边界的
   多项式积分。按所有边界直线 \(Z=L_i,H_i,M_0\)、\(U=C_j\)（以及
   \(\alpha=1\) 时的 \(U\le C_1\)）切分，逐段用 Beta/Dirichlet 原点幂公式。
   这也可直接写成程序；会产生有限个 min/max 分支，但维度只有 2。

在 \(r=0\) 或 \(s=0\) 时同样做 3 维版本；公式 (2.5) 的退化已在 §2.4 给出。
注意不能用未修正的 p.33 \(T_{b,s}\)：它的 cap 是 \(V<D\)，而这里是
\(U+\alpha x\le C_1\)（以及 \(U+\beta y\le C_2\)）；\(V\) 只通过 total band
\(Z=U+V\) 进入。两者不可互换。

### 2.6 与 \(\Phi\)、C/D 的关系

Round26 的 \(\Phi_{p,q}(T;C)\) 是 (2.6) 在一组变量已经积分掉时的特例：
若把 \(x,y\) 也先积分或把 \(V\) 去掉，剩下
\[
\int_{\substack{z,w\ge0\\ |z|+|w|\le T,\ |z|\le C}}z^pw^q dz\,dw=\Phi_{p,q}(T;C)
\]
（Round26 闭式）。Round29 的 \(C_{m,i},D_{m,i}\) 系数是边界情形
\(r=0/s=0\)（纯 small/纯 large）的 δ-多项式编码；在本压缩公式里，我们直接
用 (2.5) 的角积分 + 4D polytope，无需先把它们组装成 69M 个
\((\lambda,b)\) 状态。若做小 \(k\) 检查，可用 Round29 的 \(C/D\) 独立复算
纯 large/small block，再用 (2.10) 汇总。

---

## 3. \(k=49\) 的状态复杂度（本轮新压缩）

1. **pattern 数**：由 (1.1) 的 \(r+\alpha,r+\beta\le6\)，
   \((r,\alpha,\beta)\) 有 25 种。再加 \(j=|J|\) 与两个 IE shift 标志：
   - 未用外层界：2683 个 \((r,\alpha,\beta,j,\varepsilon_u,\varepsilon_v)\)
     （见 `state_counts_round33.py`）。
   - 用 \(M_0=M-(r+j)\delta\ge0\) 截断：
     \[
     r+j\le\frac{M}{\delta}=\frac{491/2000}{7/250}
     =\frac{491}{56}=8.767\ldots
     \quad\Longrightarrow\quad 0\le j\le8-r.
     \]
     合法的 pattern 只有 **363** 个。这是本轮的新增截断；之前 Round28
     只用了 \(r+\alpha\le6\)，没有用 \(r+j\le8\) 的 IE 截断。
2. **每 pattern 的积分核状态**：由于 (2.6) 只依赖四个总数
   \((A,B,p,q)\)，其中 \(A+B+p+q\le 2D\)。个数：
   \[
   \#\{(A,B,p,q)\in\mathbb N^4:\ A+B+p+q\le2D\}
   =\binom{2D+4}{4}.
   \]
   对论文两个口径：
   \[
   D=19:\ \binom{42}{4}=111\,930,\qquad
   D=21:\ \binom{46}{4}=163\,185.
   \]
   因此不利用稀疏性时最坏 kernel 数：
   \[
   363\cdot111\,930=40\,630\,590\ (D=19),\qquad
   363\cdot163\,185=59\,236\,155\ (D=21).
   \]
   对比 Round28 的 \((k,\lambda,b,m,i)\) 全表：69,335,340 个
   \((\lambda,b)\) 状态（D21）与约 \(1.59\times10^{11}\) 个标量系数；本压缩
   把“状态”降为 4 元组总数并消掉 \(k\)-累计递推维度。这个数字仍未证明是
   “可负担”的最终成本，但小了约三个数量级；它给出了 **新的结构性压缩**。
3. **开销仍未解决的两种**：
   - 每个 pattern 的 4D 核都要做一次（或有理缓存的）精确积分；对
     59M 个核，不可能逐个在 Python Fraction 中做。需要 C++/FLINT、GTX
     式的批处理、稀疏只算实际出现的 \((A,B,p,q)\)，以及把多数
     4D 积分用统一分段公式批算。
   - 从 \(G,H\) 的对称多项式基展开出 (2.8) 的聚合系数 \(w_{c,p,q}\) 仍是
     另一个组合问题；理论上可以按 \((A,B,p,q)\) 聚合（(2.6) 对同一
     \((A,B,p,q)\) 的 \(c\) 共用核），但这需要实际的 DP/实现。
4. **小 k 与验证**：Round30 的 accepted J 公式与 k=2 exact / k=3 numeric
   \(J(1,1)\) 检查不受本压缩改变；(2.6) 的归一化可由去掉 caps/band 后
   与普通 Dirichlet 公式相等（§2.2 末）核对。本轮没有运行新的 k=49 数值。
5. **外部工具**：若要把 363 × 163,185 个核压进实际运行，需
   C++/GMP/FLINT（或 Rust+大整数）、精确 4D 多面体顶点/三角剖分库、
   rational reconstruction；Python `Fraction` 只适合小 k 原型。与此前一样，
   论文的最终 \(c\)、矩阵和数值证书仍未给出；本压缩不改变这一事实。

---

## 4. 已核对/未完成

- **已严格推得**：角积分恒等式 (2.5)–(2.6)（由 Dirichlet 积分直接分解）；
  U/V 组 4 维区域 (2.3)/(2.7) 的约束；边界 \(r=0,s=0\) 的公式
  (2.11)/(2.12)；\(r+j\le8\) 的截断；新状态计数 363、111,930/163,185。
- **已给出的原文边界**：accepted J 公式 (1.1) 来自 Round30（已 ACCEPT）；
  U-cap 是 Definition 1 的 active cap，不是 p.33 \(T_{b,s}\) 的 \(V<D\)。
  本轮没有使用或改动 paper \(T_{b,s}\)。
- **未完成**：真正计算 D21 的 363×163,185 个 4D 核；未实现聚合系数 DP；
  无 k=49 数值证书。没有新的解析数论定理。
- 需要小心：若误把 U-cap 写成 p.33 \(T_{b,s}\) 的 V-cap，会算出完全不同的
  区域；本文件的 (2.3)/(2.4) 是正确 U-cap 约束。之前的 U-cap/Tbs 混淆
  已在 Round30 修订；本文件不再重复该错误。

---

## 5. 引用/文件

- Stadlmann, arXiv:2608.31126v1：Definition 1 p.3（\(T_k\)、B-cap），
  Definition 5 p.4（\(I,J,K\)），§5.2 pp.31–33；final params p.34。
- 本地前序：`tmp/round30/prover/round30_j_assembly.md`（accepted J active-pattern，
  已按 verifier 修正 \(T_{b,s}\) V-cap；其 (1.3)–(1.4) 是本报告起点），
  `tmp/round29/prover/round29_cd_recurrence.md`（C/D 闭式），
  `tmp/round28/prover/round28_symmetric_dp.md`（旧状态计数）。
- 本轮脚本：`tmp/round33/prover/state_counts_round33.py` 及
  `state_counts_round33_output.txt`（363 patterns、四元组计数、最坏乘积）。
