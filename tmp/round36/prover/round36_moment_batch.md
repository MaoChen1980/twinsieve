# Round 36 prover：把 U-cap 4D 核化成“边界分支 + 矩表”的多项式闭式

- 起点：Round35 的 U-cap 4D 核 \(K^{\alpha,\beta}_{r,s}(A,B,p,q;q_1,q_2)\)
  （`tmp/round35/prover/round35_kernel_assembly.md` (3.1)–(3.4)）。
- 本轮只写 `tmp/round36/prover/`；未改 `docs/`。
- 本轮的 cap 始终是 accepted J 的 **U-cap**（active/large 坐标），不是 p.33
  \(T_{b,s}\) 的 \(V<D\)。没有使用或改变 paper \(T_{b,s}\)。

---

## 0. 结论（短版）

**能做到的是“把所有指数共用的几何部分先做完”，而不是得到一个与指数无关的
小闭式。** 对固定 pattern，Round35 的 \(x,y\) 分支只有有限个（≤16 个）凸多边形
\(P\subseteq\mathbb R^2_{U,V}\)，它们完全不含 \(A,B,p,q\)。把 \(x,y\) 积分后的
边界函数写成
\[
R^x_p=\frac{h_x^{p+1}-l_x^{p+1}}{p+1}
=\int_{l_x}^{h_x}t^pdt
=\frac{B_{p+1}(h_x)-B_{p+1}(l_x)}{p+1},
\tag{0.1}
\]
（\(B_n\) 为 Bernoulli 多项式；等价的一元多项式写法直接由二项式定理给出），则
\[
K=\sum_{\text{branches }b}\ \sum_{i,j,i',j'\ge0}
c^{x,b}_{p;i,j}\,c^{y,b}_{q;i',j'}\,
M_{P_b}(A+r-1+i+i',\,B+s-1+j+j'),
\tag{0.2}
\]
其中 \(c^{x,b}_{p;i,j}=[U^iV^j]R^x_p\)（branch 内的仿射线性式）；
\(M_P(a,b)=\int_P U^aV^b\,dUdV\) 是一张纯几何矩表。对固定 pattern，这张矩表只
需算一次，并可对全部 \((A,B,p,q)\) 共用。无需对每个指数重新三角剖分。

矩表有**直接可编码的边界有限和**（散度定理；若顶点逆时针）：
\[
\boxed{\ 
M_P(a,b)=\frac1{a+1}\sum_{e=(p_e\to q_e)}\Delta V_e\,
E_e(a+1,b),\ }
\tag{0.3}
\]
其中，若 \(e\) 从 \(p_e=(p_U,p_V)\) 到 \(q_e=(p_U+\Delta U,p_V+\Delta V)\)，
\[
\boxed{\ 
E_e(r,s)=\int_0^1(p_U+t\Delta U)^r(p_V+t\Delta V)^sdt
=\sum_{i=0}^{r}\sum_{j=0}^{s}\binom ri\binom sj
p_U^{r-i}\Delta U^i p_V^{s-j}\Delta V^j\frac1{i+j+1}.
\ }
\tag{0.4}
\]
（式 (0.4) 是 Beta 积分的幂形式：\(\int_0^1t^{i+j}dt=1/(i+j+1)\)；
(0.1) 也可用 Bernoulli 多项式直接生成系数。脚本
`moment_recurrence_check.py` 对单位正方形 \(\int U^aV^b=1/((a+1)(b+1))\) 和
单位三角形 \(\int U^aV^b=a!b!/(a+b+2)!\) 做了精确 Fraction 核对，全 PASS。）

**对 363×111,930 的减少（最多）**：
- 几何/三角剖分对象从“每个状态按 ≤16 branch 做”变成“每个 pattern 一次性”：
  \(363\times16=5808\) 个 branch polygon 实例（上限；很多为空），比
  \(59.2\)M kernel 状态少约 \(10^4\) 倍，且不含任何指数相关的顶点。
- 若每个 branch 都需要全部矩表，矩表项数（\(a+b\le N_{\max}=2D+k-1\)）为
  D19：\(3828\)，D21：\(4186\)；上限总项数
  \(363\times16\times N_{\text{矩}}\approx22.2\)M/24.3M。矩表还可以按
  (0.3) 用边界和直接生成，且一次性共享给该 pattern 的全部 163,185 个
  \((A,B,p,q)\)。
- 但状态数本身没有免费消失：最后仍要把矩表与系数数组 \(c^{x}_{p}c^{y}_{q}\) 作
  收缩。该收缩可用多项式卷积/递推实现，但本轮没有把它实测到“几步一个”。
  因此这是**实质性的几何预计算压缩**，不是“40M 消失”的证明。

---

## 1. 从 Round35 的 branch 公式出发

固定 \((r,s,\alpha,\beta,q_1,q_2)\)，记
\[
Z=U+V.
\]
Round35 (3.2)–(3.4) 给出 \(K\) 作为有限个分支的积分。把每个 branch 的四条
线性边界写成
\[
\ell_x(U,V),\quad h_x(U,V),\quad
\ell_y(U,V),\quad h_y(U,V),\quad
\]
以及 2D 多边形 \(P\subseteq\mathbb R^2_{U,V}\)。例如 \(\alpha=1\) 时
\[
\ell_x\in\{0,L_1-U-V\},\quad
h_x\in\{H_1-U-V,\ C_1-U\},
\]
\(\alpha=0\) 时 \(h_x=H_1-U-V\)（并加 \(U\le C_1\)）。各分支的条件全是
\(U,V\) 的线性不等式；它们**不含 \(A,B,p,q\)**。于是
\[
K=\sum_{b}\int_{P_b}
U^{A+r-1}V^{B+s-1}
\frac{h_x^{p+1}-\ell_x^{p+1}}{p+1}\,
\frac{h_y^{q+1}-\ell_y^{q+1}}{q+1}\,dU\,dV.
\tag{1.1}
\]

### 1.1 多项式/R(x) 系数

把每个 branch 的 \(h_x,\ell_x\) 分别记为仿射线性式 \(a_0+a_UU+a_VV\)。
定义
\[
R^x_p(U,V):=\frac{h_x^{p+1}-\ell_x^{p+1}}{p+1},
\qquad
R^x_p=\sum_{0\le i,j\le p+1,\,i+j\le p+1}
 c^{x,b}_{p;i,j}U^iV^j,
\tag{1.2}
\]
\(R^y_q\) 同理；系数 \(c^{x,b}_{p;i,j}\) 只依赖 branch 的线性式、\(\delta\)
（通过 \(L,H,C\)）和 \(p\)，**不含 \(A,B\)**。由 Bernoulli 多项式恒等式
\(B_{p+1}(h_x)-B_{p+1}(\ell_x)=(p+1)\int_{\ell_x}^{h_x}t^pdt=(p+1)R^x_p\)，
这就是 (0.1)。直接实现时，用 `poly_pow(affine,p+1)` 展开
\(h_x^{p+1}-\ell_x^{p+1}\) 比较直接；不需要 Bernoulli 多项式。
Bernoulli 只是把 \(R^x_p\) 作为等价的幂和/差分形式。

### 1.2 核的矩表收缩公式

由 (1.1)-(1.2)：
\[
\boxed{\ 
K^{\alpha,\beta}_{r,s}(A,B,p,q;q_1,q_2)
=\sum_{b}\sum_{i,j,i',j'\ge0}
c^{x,b}_{p;i,j}\,c^{y,b}_{q;i',j'}\,
M_{P_b}\!\left(A+r-1+i+i',\ B+s-1+j+j'\right).
\ }
\tag{1.3}
\]
这里 \(b\) 遍历该 pattern 的 branch（≤16），\(i+j\le p+1\)、
\(i'+j'\le q+1\)。当 \(p\) 或 \(q\) 变化时，只需换用对应系数数组；
几何与矩表 \(M_{P_b}\) 不变。这就是**(a) 可编码的闭式**；
式 (0.3)–(0.4) 是矩表的**递推/有限求和**实现。

**递推批量生成系数**：固定 branch，\(R^x_p\) 满足
\[
(p+2)R^x_{p+1}
=(h_x+\ell_x)(p+1)R^x_p
 -h_x\ell_x\,p R^x_{p-1}
\quad(p\ge1),
\tag{1.4}
\]
（由 \(h^{p+2}-\ell^{p+2}=(h+\ell)(h^{p+1}-\ell^{p+1})-h\ell(h^p-\ell^p)\)）。
初值 \(R^x_0=h_x-\ell_x\)，
\(R^x_1=(h_x^2-\ell_x^2)/2\)。于是所有 \(p\le D\) 的系数数组可在
\(O(D^3)\) 量级生成（degree≤\(p+1\) 的二维系数），不需要每个 \(p\) 重新做幂。
\(R^y_q\) 同理。生成后对 (1.3) 的求和可用多项式卷积/逐项乘做批量收缩。

```text
# one pattern (r,alpha,beta,j,eps_u,eps_v) at a time
branches = build_branches(...)                 # Round35, <=16; no A,B,p,q inside
for br in branches:
    P = br.polygon                             # rational 2D polygon in (U,V)
    M = moment_table(P, Nmax=2*D+k-1)          # (0.3)-(0.4), once per P
    for p in 0..D:  cx[p] = poly_R(br.lx, br.hx, p)   # via (1.4), coeff matrix
    for q in 0..D:  cy[q] = poly_R(br.ly, br.hy, q)
    for (A,Btot,p,q) with A+Btot+p+q <= 2*D:
        K[pattern][A,Btot,p,q] +=
            sum_{i,j,i2,j2} cx[p][i,j]*cy[q][i2,j2]*
                M[A+r-1+i+i2, Btot+s-1+j+j2]   # (1.3)
```

（实际实现可把最内层看成矩表与 `cx[p]cy[q]` 的二维卷积，用 FFT 或
按 `(A,Btot)` 分块的 DP；变量名不要与外层 `B_m` 混用。）

---

## 2. 矩表 \(M_P(a,b)\) 的精确有限公式

设 \(P\) 为有界有理多边形，顶点逆时针。对 \(a,b\ge0\)，取向量场
\(F=(U^{a+1}V^b,0)\)。散度定理给
\[
(a+1)\int_P U^aV^b\,dUdV
=\int_{\partial P}U^{a+1}V^b n_Uds.
\]
在边 \(e\) 上逆时针走，\((n_U,n_V)ds=(\Delta V,-\Delta U)dt\)。因此
\[
(a+1)M_P(a,b)=\sum_{e}\Delta V_e
\int_0^1 U_e(t)^{a+1}V_e(t)^bdt,
\]
\(U_e(t)=p_U+t\Delta U,\ V_e(t)=p_V+t\Delta V\)。把一元积分展开即 (0.4)，
这就得到 (0.3)。

**对称形式（可防溢出/便于代码）**：
\[
(a+b+2)M_P(a,b)
=\sum_{e}\Bigl[\Delta V_e E_e(a+1,b)
-\Delta U_e E_e(a,b+1)\Bigr].
\tag{2.1}
\]
（由 \(F=(U^{a+1}V^b,U^aV^{b+1})\) 的散度即 \(a+b+2\) 倍被积函数。）
式 (0.3)/(2.1) 对所有 \(a,b\ge0\) 有效；无须对每个指数调用三角剖分。
对于简单矩形/正方形，例如 \(P=[0,1]^2\)，(2.1) 给
\(M(a,b)=1/((a+1)(b+1))\)；`moment_recurrence_check.py` 已用精确有理数核对。

**矩表规模**：\(M_P(a,b)\) 只需到
\[
a+b\le N_{\max}=2D+k-1
\tag{2.2}
\]
（因为 (1.3) 的总次数 \(A+B+p+q+2+k-3\le 2D+k-1\)）。因此每个 branch
多边形需要
\[
\#\{(a,b):a+b\le N_{\max}\}=\binom{N_{\max}+2}{2}
\]
个矩：
\[
D=19:\ N_{\max}=86,\quad 3828;\qquad
D=21:\ N_{\max}=90,\quad 4186.
\tag{2.3}
\]
（注意 \(N_{\max}\) 用的是 \(k=49\)，不是 \(2D\)；若只为 D19 则 \(N=86\)。）
用 **三角形剖分**也可生成矩表：把 \(P=\sum_T\) 后，对三角形上的单项式用
单纯形/Beta 公式
\(\int_{\Delta_2}\lambda_1^r\lambda_2^s d\lambda=r!s!/(r+s+2)!\)
一次过；但(2.3)的边界和避免了在每个指数上都做剖分。

**边界细节**：
- 对 \(P\) 的边界在坐标轴上或 R35 的阈值（\(0,L_i,H_i,M_0,C_i\)）上时，边界
  仍为线性；重合边按一次计；若某边长度0，\(\Delta V=0\) 贡献0。
- (0.3)/(2.1) 中 \(a+1\) 或 \(a+b+2\) 永不为0（\(a,b\ge0\)）；被积函数为
  多项式，端点无奇点。边界/顶点上的零测集不影响积分。
- 对退化多边形（面积0）所有 \(M=0\)；三角剖分也为0。
- 若用坐标交换/对称，请保持顶点CCW；若用CW要变号。

---

## 3. 是否能进一步“按有序边界得到 Beta/Bernoulli 闭式”？

可以。把 (1.1) 的多边形 \(P\) 做**竖向分解**：将 \(P\) 的所有边界的
\(V\)-坐标（顶点和边界交点）从小到大排序：
\[
v_0<v_1<\cdots<v_m.
\]
在每一竖条 \(V\in[v_i,v_{i+1}]\) 内，\(P\) 的左右边界是两条仿射直线
\[
U_{\rm lo}(V)=\alpha_iV+\beta_i,\qquad
U_{\rm hi}(V)=\gamma_iV+\eta_i.
\]
对任意指数 \(a,b\)（以及在 (1.3) 之前的 \(R^x_pR^y_q\) 多项式）可以先对
\(U\) 积分，得到 \(V\) 的多项式；再对 \(V\) 在固定有理端点 \([v_i,v_{i+1}]\)
积。一个竖条被 \(U_{\rm lo}(V)=\gamma_{\!-}V+\eta_{\!-}\) 与
\(U_{\rm hi}(V)=\gamma_{\!+}V+\eta_{\!+}\) 夹住时，
\[
\int_{v_i}^{v_{i+1}}\!\!\!\int_{U_{\rm lo}(V)}^{U_{\rm hi}(V)}
U^aV^b\,dU\,dV
=\frac1{a+1}\sum_{t=0}^{a+1}\binom{a+1}{t}\Bigl[
\gamma_{\!+}^{\,t}\eta_{\!+}^{\,a+1-t}
-\gamma_{\!-}^{\,t}\eta_{\!-}^{\,a+1-t}\Bigr]
\frac{v_{i+1}^{b+t+1}-v_i^{b+t+1}}{b+t+1}.
\tag{3.2}
\]
这就是每个竖条的 exact finite sum；每一项是 \(V^t\) 的积分（初等幂/Beta 多项式；若写成
\(\sum\) 的整数值，可用 Bernoulli 多项式
\(\sum_{k=A}^{B}k^m=(B_{m+1}(B+1)-B_{m+1}(A))/(m+1)\) 做同样的批量）。
所以**不需要在指数层面调用多面体三角剖分**；只需一次竖向分解，然后不断
代入一维 Beta/Bernoulli 闭式。这给出一个“有限有序分支和”的实现。
也可把外层变量换成 \(Z=U+V\)；分支边界仍是线性的，得到同样的有限有序和。

数值上(3.1)通常比 (2.3) 的矩表少一个维度的求和吗？不：在实现上它等价于
先把 \(M_P\) 的递推/闭式先算出来；优势仍是相同的——所有
\((A,B,p,q)\) 共享同一组竖条边界。

---

## 4. 估计：如何减少 363×111,930 / 163,185 的求值

### 4.1 原来与现在的对象数

| 项目 | D=19 | D=21 |
|---|---:|---:|
| patterns（r+j≤8 截断） | 363 | 363 |
| 每 pattern 的 (A,B,p,q) 状态 | 111,930 | 163,185 |
| 原 Round35 最坏 kernel 状态 | 40,630,590 | 59,236,155 |
| branch 实例（每 pattern ≤16） | ≤5,808 | ≤5,808 |
| 每 branch 矩表（Nmax=2D+k−1） | 3,828 | 4,186 |
| 矩表上限 363×16×Nmax-table | 22,233,024 | 24,312,288 |

（数值来自 `state_counts_round36.py`，只计 geometry 的 **上限**，不比实际
状态数；很多 branch 可能为空/退化，没算。）

因此：

1. **三角剖分/顶点枚举**从“每个 (A,B,p,q) 状态做”降到“每个 pattern 的
   ≤16 branch 做一次”：对象数从 40–59M 级变成 ≤5808，降低约 \(10^4\) 倍。
   且 (1.3) 的多项式系数不依赖 A,B, 只需对 p,q 变化。
2. 取代每状态三角剖分的是矩表：最多 ~22–24M 个精确矩 (D19/D21)。它们
   对同一 pattern 的 112k/163k 状态**完全共享**；每状态只需按 (1.3) 做系数
   收缩，不再做有理多边形几何。
3. 这不是“免费把 59M 全消掉”：最终还要产生 / 使用 59M 个 K 值（或把它们
   吸收进 W），(1.3) 的系数收缩仍需算。若直接对每个状态展开 \(R^x_pR^y_q\)，
   每个状态的项数约 \((p+q)^2/2\)，总算术可能仍很大。需要：
   - 固定 branch 预先生成 \(R^x_p\) 的系数数组 for all p（(1.4) 递推）；
   - 把 (1.3) 的 4 重求和看作矩表与系数数组的 2D 卷积（可用多项式乘法/
     NTT/分块 DP，或对每个 (A,B) 做一次批量 FFT）；
   - 实际稀疏：并非所有 \((A,B,p,q)\) 和所有 branch 都非零。
   这些实现尚未做，不能给出“已可将 k=49 跑完”的声明。

### 4.2 可共享的离散状态

由最终参数和 Round35 的 pattern 计数，`state_counts_round36.py` 给出：

- `q_1` 取值数：**10**；
- `(q_1,q_2)` 取值数：**28**；
- `(q_1,q_2,M_0)` 取值数：**36**（分组大小最多 **25** 个 pattern）；
- 但完整几何
  \[
  (\alpha,\beta,q_1,q_2,M_0,C_1,C_2)
  \]
  的取值数：**363**（与 pattern 数相同，即全部唯一；换用
  \((A',B')=(A+r-1,B+s-1)\) 语义下也没有重复的完整几何）。
- 这里有：\(L_i=a_0-q_i\delta,\ H_i=a_1-q_i\delta\) 只依赖 \(q_i\)；
  \(M_0=M-(r+j)\delta\) 只依赖 \(r+j\)；
  \(C_1=B_{r+\alpha}-(r+\alpha)\delta\) 只依赖 \(r+\alpha\)（同理 \(C_2\)）；
  min 分支的阈值 \(H_i-C_i=a_1-B_{r+...}+(r+...-q_i)\delta\) 依赖
  \((q_i,r+\alpha)\)。

**因此**：

- **同 pattern 内**：所有 \((A,B,p,q)\) 共用同一 branch 集、同一矩表
  \(M_{P_b}\)、同一阈值/几何，必可共享。
- **跨 pattern**：可以使用 `(q1,q2,M0)` 的 36 组共享一部分边界/阈值计算
  （最大25个 pattern同组），但完整几何（加入 α,β,C）每个 pattern 都不同，
  故不能直接共享最终 K 表。若要按“阈值排序类型”（order type）共享，
  需要另外枚举/哈希，本轮没有做，也尚未证明有大幅重叠。
  可安全共享的跨 pattern 计算是 `L_i,H_i`（由q_i）、`M0`（由r+j）、
  `C_i`（由r+α）的查表/分支 sign 表；K 的主积分仍按 363 个完整几何类。
- **跨 D=19/21**：D19 的 111,930 个四元组是 D21 的 163,185 的子集（同一
  \(k=49\) 和相同阈值），K 表可复用，只是要把 D19 范围截到
  \(A+B+p+q\le38\)（D19） vs \(\le42\)（D21）。
- **跨 G,H / 所有 basis**：几何 K 只依赖 pattern 与 q1,q2（以及 D 的次数
  范围），不依赖 \(G,H\) 的对称多项式系数、也不依赖 L/M1 的 b 指数。
  故 K 表在所有 \(\mathcal B_D\) 基（N=568/846）之间共用；需要重算的只是
  W 与最后的线性组合。

---

## 5. 端点/数值条件/直接编码摘要

- 本矩表方案仅适用于 \(r,s\ge1\) 的 4D 核。\(r=0\) 或 \(s=0\) 的边界
  （Round35 §4）在 1D 端点上照做：\(M_P(a)\) 用散度公式
  \[
  (a+1)M_{[v_0,v_1]}(a)=v_1^{a+1}-v_0^{a+1},
  \]
  \(N_{\max}\) 的计数相应按 1D；不要用 \((-1)!\)。 
- \(K\) 的零化/可积条件见 Round35 §3.1：
  \(r+\alpha>6\)、\(r+\beta>6\)、\(r+j>8\)、\(H_i\le0\)、cap \(C_i<0\)，
  空多边形 \(\Rightarrow K=0\)。所有分支的端点相等/零面积积分按0。
- \(M_P(a,b)\) 中的 \(a,b\ge0\)；本文所有次数都是整数，无奇点；除法仅为
  \(a+1,a+b+2\) 与有限阶乘，全部是 rational。
- Bernoulli 多项式只用于 \(R^x_p\) 的等价表达；若实现，用二项式
  `poly_pow` 更直接。Beta 公式是 (0.4) 与三角形矩的根据。

---

## 6. 已核对/未完成

**已严格给出**：

- \(R^x_p\) 的 Bernoulli/二项式形式 (0.1)–(1.2)；
- \(K\) 的矩表收缩公式 (1.3)；系数递推 (1.4)；
- 矩表的边界有限和 (0.3)–(0.4)/(2.1)，以及在矩形/三角形上的精确核对；
- 矩表次数上界 \(N_{\max}=2D+k-1=86/90\)，矩表大小 3,828/4,186
  （D19/D21）；geometry 共享计数和共享参数统计。

**未完成/不能声称**：

- 未实现 k=49 的矩表生成与 (1.3) 的全状态卷积；未测实际运行时间。
- `q1/q2/M0` 只有 36 组但完整几何 363 个；没有找出 363 个完整几何类的
  阈值 order-type 是否更少（order-type 枚举未做）。
- 没有新的数值 \(J\) 或 \(H_1\) 证书；没有 k=49 可跑程序。
- 没有使用 paper \(T_{b,s}\) 的 V-cap；本文件只处理 accepted J 的 U-cap。

---

## 7. 文件

- `round36_moment_batch.md`（本文件）
- `moment_recurrence_check.py` / `_output.txt`：`(0.3)-(0.4)` 的精确
  正方形/三角形校验。
- `state_counts_round36.py` / `_output.txt`：363/10/28/36/唯一几何数、
  Nmax 与矩表计数。
- 前序：`tmp/round35/prover/round35_kernel_assembly.md`（4D 核与 branch 公式），
  `tmp/round33/prover/round33_ucap.md`（角归并）。
