# Round 35 prover：从 accepted U-cap J 到 \((A,B,p,q)\) 聚合 4D 核的精确组装

- 起点：Round33 的 U-cap 角积分式
  `tmp/round33/prover/round33_ucap.md` (2.5)–(2.10)，以及已被 verifier ACCEPT 的
  Round30 active-pattern J 公式（其 (1.3)–(1.4)）。
- 本轮只写 `tmp/round35/prover/`；未改 `docs/`。
- **注意**：这里的 cap 是 accepted J 的 **U-cap**
  \[
  \sum_{i\le r}s_i+\alpha u\le B_{r+\alpha},\quad
  \sum_{i\le r}s_i+\beta v\le B_{r+\beta},
  \]
  即 Definition 1 的 active/large 坐标 cap。**不是** p.33 \(T_{b,s}\) 的
  \(V=\sum_jv_j<D\) cap；本文没有使用 paper \(T_{b,s}\)。

---

## 0. 本轮交付的公式链

\[
\boxed{
J(G,H)=\sum_{r=0}^{k-1}\binom{k-1}{r}
\sum_{\substack{\alpha,\beta\in\{0,1\}\\r+\alpha\le6,\ r+\beta\le6}}
\mathcal U_{r,\alpha,\beta}(G,H)
}
\tag{0.1}
\]
（accepted，Round30 (1.3)–(1.4)）。本轮把每个 \(\mathcal U\) 写成

\[
\boxed{
\mathcal U_{r,\alpha,\beta}(G,H)
=\sum_{j=0}^{\min(k-1-r,\,8-r)}
\binom{k-1-r}{j}(-1)^j
\sum_{\varepsilon_u,\varepsilon_v}
(-1)^{\varepsilon_u+\varepsilon_v}
\sum_{A,B,p,q}
\frac{W^{\,r,j,\varepsilon_u,\varepsilon_v}_{A,B,p,q}}
     {(A+r-1)!(B+s-1)!}\,
K^{\alpha,\beta}_{r,s}(A,B,p,q;q_1,q_2),
}
\tag{0.2}
\]
其中 \(s=k-1-r\)，\(q_1=r+j+e_u,\ q_2=r+j+e_v\)，
\(e_u=\alpha+(1-\alpha)\varepsilon_u,\ e_v=\beta+(1-\beta)\varepsilon_v\)；
\(W\) 是从原 \(G,H\) 的对称单项式系数和 z-角归并精确算出的聚合系数（§2），
\(K\) 是 §3 的 4 维核；边界 \(r=0\) 或 \(s=0\) 的写法见 §4。式 (0.2) 是
**精确有限和**：\(j\le\min(s,8-r)\)，且次数有界，故 \(A,B,p,q\) 只在
\(A+B+p+q\le2D\) 中。

---

## 1. 记号与 accepted 的 \(D_{r,\alpha,\beta}\)

最终一壳（\(n=1\)）参数：
\[
a_0=0,\qquad a_1=\frac{521}{2000},\qquad
M=\frac{491}{2000},\qquad \delta=\frac{7}{250},
\]
\[
B_0=+\infty,\quad B_1=B_2=\frac{3}{20},\quad
B_m=\frac{17}{100}\ (3\le m\le6).
\]
\(k\ge2\)；final \(k=49\)，本轮另讨论 \(k=5\) 检查。令
\(s=(t_1,\dots,t_{k-1})\)，split \(1\le i\le r\) 为 shared active group，
\(r<i\le k-1\) 为 shared small group。accepted 块 \(D_{r,\alpha,\beta}\) 的
条件是
\[
\begin{gathered}
\delta\le s_i\le1\ (i\le r),\quad 0\le s_i\le\delta\ (i>r),\\
\delta\le u\le1\ (\alpha=1),\quad 0\le u\le\delta\ (\alpha=0),\\
\delta\le v\le1\ (\beta=1),\quad 0\le v\le\delta\ (\beta=0),\\
|s|\le M,\quad a_0\le |s|+u<a_1,\quad a_0\le |s|+v<a_1,\\
\sum_{i=1}^{r}s_i+\alpha u\le B_{r+\alpha},\quad
\sum_{i=1}^{r}s_i+\beta v\le B_{r+\beta}.
\end{gathered}
\tag{1.1}
\]
若 \(r+\alpha>6\) 或 \(r+\beta>6\) 则 \(D=\varnothing\)。

**shift/box-IE（沿用 Round30/33）**。取 \(0\le j\le s\) 个 small shared
坐标（由对称性固定为 \(i=r+1,\dots,r+j\)）作 IE shift，再取
\(\varepsilon_u\in E_\alpha\)、\(\varepsilon_v\in E_\beta\)，其中
\[
E_1=\{0\},\qquad E_0=\{0,1\}
\]
（\(\alpha=1\) 时 \(u=\delta+x\) 已 shift，不再取 IE；\(\alpha=0\) 时
\(\varepsilon_u=1\) 表示 IE 的 shift 项）。写
\[
e_u=\alpha+(1-\alpha)\varepsilon_u,\quad
e_v=\beta+(1-\beta)\varepsilon_v,
\]
\[
q_1=r+j+e_u,\qquad q_2=r+j+e_v,\qquad
M_0=M-(r+j)\delta,
\tag{1.2}
\]
\[
L_i=a_0-q_i\delta,\qquad H_i=a_1-q_i\delta\quad(i=1,2),
\]
\[
C_1=B_{r+\alpha}-(r+\alpha)\delta,\qquad
C_2=B_{r+\beta}-(r+\beta)\delta .
\tag{1.3}
\]
（\(B_0=\infty\) 时如果 \(r+\alpha=0\)，则 \(C_1=\infty\)，cap 不存在。）
除符号 \((-1)^{j+\varepsilon_u+\varepsilon_v}\) 外，shift/IE 后的约束为
\[
z_i\ge0\ (1\le i\le k-1),\quad x,y\ge0,
\]
\[
L_1\le U+V+x<H_1,\qquad L_2\le U+V+y<H_2,\qquad U+V\le M_0,
\]
\[
U+\alpha x\le C_1,\qquad U+\beta y\le C_2,
\]
\[
U:=\sum_{i=1}^{r}z_i,\qquad V:=\sum_{i=r+1}^{k-1}z_i.
\tag{1.4}
\]
\(z_i\) 是 shift 后的非负变量：\(i\le r\) 为 \(\delta+z_i\)；
\(i>r\) 在 IE 子集内为 \(\delta+z_i\)，否则为 \(z_i\)。\(x,y\) 是 \(u,v\)
经（可能的）shift 后的非负变量。**注意 (1.4) 的两条 cap 是 U-cap；没有
\(V<D\) 的 cap。**

若 \(M_0<0\) 或 \(j>\min(s,8-r)\)，该 IE 项必为0（因为 \(U+V\ge0\)）：
\[
\frac{M}{\delta}=\frac{491/2000}{7/250}=\frac{491}{56}=8.7678\ldots,
\quad\text{所以 }r+j\le8.
\tag{1.5}
\]

---

## 2. 用 \(G,H\) 的对称单项式系数精确组装 \(W\)

### 2.1 对称单项式展开约定

对 \(k\) 个变量 \(t=(t_1,\dots,t_k)\)，用标准单项式对称函数
\[
m_\lambda(t)=\sum_{\substack{\alpha\sim\lambda\\\alpha\text{ distinct}}}
t^\alpha
\]
（对 \(\lambda\) 的互异排列求和；**不乘**重数）。写
\[
G(t)=\sum_{\lambda}g_\lambda m_\lambda(t),\qquad
H(t)=\sum_{\mu}h_\mu m_\mu(t).
\tag{2.1}
\]
每个 \(\lambda\) 是长度 \(\le k\) 的非增整数分拆。若使用别的对称基
（如 \(p_\lambda,e_\lambda\)），先换成 \(m_\lambda\) 系数即可。记
\(\operatorname{Orb}(\lambda)\) 为 \(\lambda\) 的互异排列集；则
\(G(t)=\sum_{\alpha}g_{\mathrm{sort}(\alpha)}t^\alpha\)。

### 2.2 一对指数向量的生成多项式

固定 \(r,j,\varepsilon_u,\varepsilon_v\)，固定 \(G\) 的一个指数向量
\(\alpha=(\alpha_1,\dots,\alpha_k)\in\mathbb N^k\) 和 \(H\) 的一个指数向量
\(\beta=(\beta_1,\dots,\beta_k)\in\mathbb N^k\)。两者共享前 \(k-1\) 个
\(z\)-变量，且 \(G\) 还依赖 \(x\)（旧 \(u\)）、\(H\) 还依赖 \(y\)（旧 \(v\)）。
令
\[
n_i:=\alpha_i+\beta_i\quad(1\le i\le k-1),\qquad
A_u:=\alpha_k,\quad B_v:=\beta_k.
\]
对共享坐标定义（有两个变量 \(X,Y\)；\(X\) 追 \(A=\sum_{i\le r}c_i\)，
\(Y\) 追 \(B=\sum_{i>r}c_i\)）：
\[
F_n(T):=\sum_{\ell=0}^{n}\binom n\ell\delta^{n-\ell}\,\ell!\,T^\ell,
\qquad
U_{\rm unshift,n}(T):=n!\,T^n .
\tag{2.2}
\]
对 \(u\)（\(x\)）坐标，令
\[
\Phi^{u}_{e,a}(S)=
\begin{cases}
\displaystyle\sum_{p=0}^{a}\binom ap\delta^{a-p}S^p,&e=1,\\[1ex]
S^a,&e=0,
\end{cases}
\qquad e=e_u=\alpha+(1-\alpha)\varepsilon_u,\quad a=A_u.
\tag{2.3}
\]
对 \(v\)（\(y\)）坐标同理用 \(\beta_k,B_v,e_v,\Phi^v\)。注意 **\(x,y\) 的指数
不做角积分，因此这里不乘 \(p!\)**；而 \(z_i\) 的指数要做角并，因此 (2.2)
的每一项含 \(\ell!\)（shifted）或 \(n!\)（unshifted）的角因子。
定义
\[
\begin{aligned}
\mathcal P^{\,r,j}_{\alpha,\beta}(X,Y,S,T)
:={}&\prod_{i=1}^{r}F_{n_i}(X)
\prod_{i=r+1}^{r+j}F_{n_i}(Y)
\prod_{i=r+j+1}^{k-1}n_i!\,Y^{n_i}
\\
&\qquad\times \Phi^u_{e_u,\alpha_k}(S)\,
           \Phi^v_{e_v,\beta_k}(T).
\end{aligned}
\tag{2.4}
\]
把该多项式展开，系数就是 shift/IE 后（并乘了所有 \(z\)-角因子
\(\prod_{i=1}^{k-1}c_i!\)）的聚合权重。精确地，定义
\[
\boxed{
W^{\,r,j,\varepsilon_u,\varepsilon_v}_{A,B,p,q}
:=
\sum_{\substack{\alpha\sim\lambda\\ \beta\sim\mu}}
 g_\lambda h_\mu\,
 [X^A Y^B S^pT^q]\,
 \mathcal P^{\,r,j}_{\alpha,\beta}(X,Y,S,T).
}
\tag{2.5}
\]
（求和遍历所有 \(\lambda,\mu\) 的 \(\alpha\in\operatorname{Orb}(\lambda)\)、
\(\beta\in\operatorname{Orb}(\mu)\)。若 \(m_\lambda\) 的定义不同，把
\(g_\lambda\) 相应归一化。）由 (2.2)-(2.4)，若某单项式贡献
\(z_1^{c_1}\cdots z_{k-1}^{c_{k-1}}x^p y^q\)，则
\[
A=\sum_{i\le r}c_i,\qquad B=\sum_{i>r}c_i,
\]
且系数已经含 \(\prod_i c_i!\)。因此 (2.5) 的 \(W\) 就是 Round33 (2.6)
所需的所有角因子聚合；不用保留 \(c\) 的完整分区形状。

**显式展开写法（用于核对/实现）**：对 \(i\le r\) 的因子，
\[
F_{n_i}(X)=\sum_{c_i=0}^{n_i}\binom{n_i}{c_i}\delta^{n_i-c_i}
c_i!\,X^{c_i},
\]
对 \(i\in\{r+1,\dots,r+j\}\) 同理用 \(Y\)；对 \(i>r+j\) 因子
\(n_i!Y^{n_i}\)（唯一指数 \(c_i=n_i\)）；对 \(u\) 因子
\[
\Phi^u_{e_u,\alpha_k}(S)=\sum_{p=0}^{\alpha_k}
\binom{\alpha_k}{p}\delta^{\alpha_k-p}S^p
\quad(e_u=1),\quad\text{or }S^{\alpha_k}\ (e_u=0),
\]
对 \(v\) 因子同理。故一个 \((\alpha,\beta)\) 对 \(W\) 的贡献是一段很短的
有限 DP：在 \(i=1,\dots,k-1\) 逐坐标卷积 (X/Y 次数)，再做 x/y 的短卷积。
**这不需要枚举 \(\operatorname{Orb}(\lambda)\times\operatorname{Orb}(\mu)\)
的全部排列**：可对每个 \(\lambda\) 出发把指数分配给四个点名变量并乘
\(\binom{\text{可用坐标数}}{\text{该类坐标数}}\) 的组合数；但最直接的
实现就是逐单项式取差分系数（小 \(k\) 时足够）。本轮不把该优化写成代码。

### 2.3 式 (0.2) 的核对

把 (2.4)-(2.5) 代回 (0.2)：对一个 \(z^cx^py^q\) 项，由 Round33 (2.5)
\[
\int z^{c}x^p y^q dzdxdy
=\frac{\prod_{i\le r}c_i!\,\prod_{i>r}c_i!}
       {(A+r-1)!(B+s-1)!}\,
 K^{\alpha,\beta}_{r,s}(A,B,p,q;q_1,q_2)
\]
（对 \(r,s>0\)）。在 (2.5) 里把这些 \(\prod c_i!\) 并入 \(W\) 后，正好剩下
分母 \((A+r-1)!(B+s-1)!\)，即 (0.2)。这正是 Round33 (2.6) 的
\((A,B,p,q)\)-聚合形式。**没有额外重数/归一化因子**。

---

## 3. 4D kernel 的定义与可实现求值

### 3.1 定义（\(r,s\ge1\)）

令
\[
\mathcal R_{r,s}^{\alpha,\beta}(q_1,q_2)
:=\Bigl\{(U,V,x,y)\in\mathbb R_{\ge0}^4:
\text{ the four inequalities in (1.4) hold}\Bigr\}.
\tag{3.1}
\]
定义
\[
\boxed{
K^{\alpha,\beta}_{r,s}(A,B,p,q;q_1,q_2)
:=\int_{\mathcal R_{r,s}^{\alpha,\beta}(q_1,q_2)}
 U^{A+r-1}V^{B+s-1}x^p y^q\,dU\,dV\,dx\,dy .
}
\tag{3.2}
\]
这里 \(A,B,p,q\ge0\)，且 \(A+r-1\ge0\)、\(B+s-1\ge0\)（因 \(r,s\ge1\)）。
对 \(r=0\) 或 \(s=0\) 的边界核 §4 有专门定义；绝不能把缺组的指数取成
\((-1)!\)。每个 \(K\) 是有限个有理系数线性不等式的有界凸多面体上的多项式
积分，故只要上面的 shift 参数给出非空区域，它就有限且为有理数。

**可积性/零值条件**（用于早停，不是改变定义）：

- \(r+\alpha>6\) 或 \(r+\beta>6\)：块空。
- \(j>s\)：IE 项无定义；\(r+j>8\)（即 \(M_0<0\)）：块空。
- \(H_i\le0\)（即 \(q_i\delta\ge a_1\)）：第一条/第二条 total band 无可行点。
- 若 cap 存在而对应的 \(C_i<0\)，空；\(C_i=0\) 时的积分视为0（至多低维边界）。
- \(L_i\) 可负；\(a_0=0\) 时 \(L_i=-q_i\delta\le0\)，无需截断。
- 若 \(U\) 的可行区间退化或 \(x,y\) 的上下界相等，积分0；按 (3.4) 的
  branch polygon 处理即可。端点取开/闭不影响积分。

### 3.2 把 4D 核化成 2D 多边形上的多项式积分（cap 分支）

固定 \((r,s,\alpha,\beta,q_1,q_2)\)，令 \(Z=U+V\)。先对 \(x\) 积分：

\[
x\in
\begin{cases}
[\max(0,L_1-Z),\ \min(H_1-Z,\ C_1-U)),&\alpha=1,\\
[\max(0,L_1-Z),\ H_1-Z),&\alpha=0
\end{cases}
\tag{3.3a}
\]
（\(\alpha=0\) 时还需 \(U\le C_1\)，若该 cap 存在）。**所有分支都是
线性的**。具体地，下端点有两种：
\[
\ell_x=0 \quad (Z\ge L_1),\qquad
\ell_x=L_1-Z\quad (Z\le L_1).
\tag{3.3b}
\]
上端点：
- 若 \(\alpha=0\)：仅 \(h_x=H_1-Z\)（并加 cap \(U\le C_1\)）。
- 若 \(\alpha=1\)：
\[
h_x=\begin{cases}
H_1-Z,& V\ge H_1-C_1,\\
C_1-U,& V\le H_1-C_1.
\end{cases}
\tag{3.3c}
\]
后一条等价性：
\(H_1-Z\le C_1-U\iff V\ge H_1-C_1\)，所以分支只依赖 \(V\)。
对 \(y\) 完全同样：把 \((1,\alpha,C_1,L_1,H_1)\) 换成
\((2,\beta,C_2,L_2,H_2)\)；注意 \(\beta=1\) 时上端 min 的分界也仍由
\(V\ge H_2-C_2\) 给出（不是 \(U\)）。
（若 \(r+\alpha=0\)，没有 cap，走“无 cap”支；\(C_1=\infty\)。）

枚举 \(x\) 的 lower/upper 支与 \(y\) 的 lower/upper 支（每层最多
\(2\times2=4\) 支，二者合起来最多 16 支）。对每个组合取线性形式
\(\ell_x,h_x,\ell_y,h_y\)，要求
\[
h_x\ge\ell_x,\quad h_y\ge\ell_y,
\]
并把以下线性不等式都放入多边形 \(P\subseteq\mathbb R^2_{U,V}\)：
\[
U\ge0,\ V\ge0,\ U+V\le M_0,
\]
lower/upper 分支的 \(U,V\)-条件 (3.3b)-(3.3c)，
以及（有 cap 时）\(U\le C_1\)、\(U\le C_2\)。于是
\[
\boxed{
K^{\alpha,\beta}_{r,s}(A,B,p,q;q_1,q_2)
=
\sum_{\text{branches}}
\int_{P_{\mathrm{branch}}}
\frac{h_x^{p+1}-\ell_x^{p+1}}{p+1}
\frac{h_y^{q+1}-\ell_y^{q+1}}{q+1}
U^{A+r-1}V^{B+s-1}\,dU\,dV .
}
\tag{3.4}
\]
这是有效的：积分 \(x\) 的原函数正是
\((h_x^{p+1}-\ell_x^{p+1})/(p+1)\)；在每支内 \(h_x,\ell_x\) 是
\((U,V)\) 的线性式，所以被积函数是 \((U,V)\) 的多项式。
分支线 \(V=H_1-C_1\), \(V=H_2-C_2\), \(Z=L_i\), \(Z=H_i\),
\(h_x=\ell_x\) 等把 (U,V) 平面切成有限个凸多边形；边界重复仅差零测集。
每个 \(P\) 是 2D 有理多边形，可用顶点排序+三角形剖分精确积分（例如
三角形上的 \(\int\lambda^e=\prod e_i!/(2+|e|)!\) 乘 Jacobian）。
**不需要做 4D 三角剖分**；这是本轮的“可实现 4D kernel 求值方案”。
（当然也可以直接把 (3.1) 作 4D 顶点枚举；2D 分支法更易实现。）

### 3.3 算法伪代码

```text
# exact integer/rational arithmetic; a0=0, a1=521/2000, M=491/2000, delta=7/250
# B[0]=+inf, B[1]=B[2]=3/20, B[3..6]=17/100

def K4(r, al, be, A, B, p, q, q1, q2):
    if r < 1 or s<1: return boundaryK(...)   # see §4
    L1 = a0-q1*delta; H1=a1-q1*delta
    L2 = a0-q2*delta; H2=a1-q2*delta
    C1 = cap(r+al); C2=cap(r+be)  # cap(m)=B[m]-m*delta, cap(0)=+inf
    M0 = M - (r+j)*delta           # pass j; L/H/C also depend on j via q1,q2
    ans=0
    for lx,hx,condx in x_branches(L1,H1,C1,al):    # 1 or 2 lower × upper
      for ly,hy,condy in y_branches(L2,H2,C2,be):
         P = {U>=0,V>=0,U+V<=M0} + condx + condy
         P += {hx>=lx, hy>=ly, hx>=0, hy>=0, lx>=0, ly>=0}
         if al==0 and C1 finite: P += {U<=C1}
         if be==0 and C2 finite: P += {U<=C2}
         if al==1 finite: P += {U<=C1}
         if be==1 finite: P += {U<=C2}
         if empty(P): continue
         # expand (hx^(p+1)-lx^(p+1))/(p+1)
         #        * (hy^(q+1)-ly^(q+1))/(q+1)
         #        * U^(A+r-1)*V^(B+s-1)
         # into monomials; integrate each over rational polygon P exactly
         ans += integrate_polygon(P, polynomial)
    return ans
```

`x_branches` 的 lower 支：
```
lower 0        if Z>=L
lower L-U-V    if Z<=L
```
upper 支：
```
if flag==0:  h=H-U-V
if flag==1:
   h=H-U-V     if V>=H-C
   h=C-U       if V<=H-C
```
再加 `h>=lower`（并保留 `h>=0`, `lower>=0` 作为线性条件）。
（对于 α=0 的 cap，通过 `U<=C` 加入；对于 α=1，cap 已在 h 的 min 支里，
仍可安全加 `U<=C`。）上述阈值/上下界全部是 \((U,V)\) 的线性形式。
`integrate_polygon`：
```
polygon vertices -> triangulate -> for each triangle (v0,v1,v2):
  # x = v0 + lambda1*(v1-v0)+lambda2*(v2-v0), lambda>=0, sum<=1
  expand monomial in lambda; integral = |det(v1-v0,v2-v0)| * e1!e2!/(2+e1+e2)!
```

（预代码里的 `j` 要作参数传入；\(M_0,q_1,q_2\) 同。\(r=0,s=0\) 用 §4。）

---

## 4. 端点 \(r=0\)、\(s=0\) 与其它边界

### 4.1 \(r=0\)（无 shared active group）

此时 \(U=0\)、没有 \(U\) 积分，也没有 \(A\) 与 \((A+r-1)!\) 的除法。
令 \(s=k-1\)。公式 (0.2) 改为
\[
\mathcal U_{0,\alpha,\beta}(G,H)
=\sum_{j=0}^{\min(s,8)}\binom{s}{j}(-1)^j
\sum_{\varepsilon_u,\varepsilon_v}(-1)^{\varepsilon_u+\varepsilon_v}
\sum_{B,p,q}\frac{W^{(0),\,j,\varepsilon}_{B,p,q}}{(B+s-1)!}\,
K^{(0),\alpha,\beta}_{0,s}(B,p,q;q_1,q_2),
\tag{4.1}
\]
\[
K^{(0),\alpha,\beta}_{0,s}(B,p,q;q_1,q_2)
:=\int_{\substack{V\ge0,\ x,y\ge0\\ \text{(1.4) with }U=0}}
V^{B+s-1}x^p y^q\,dV\,dx\,dy .
\tag{4.2}
\]
这时 cap 变成 \(\alpha x\le C_1\)、\(\beta y\le C_2\)；若 \(\alpha=0\)
没有 x 的 cap（\(U=0\le C_1\) 自动）。\(W^{(0)}\) 的生成多项式 (2.4) 取
\(r=0,j\) 的 shifted/unshifted 规则；\(A=0\)，不要把 \((-1)!\) 写进去。
求值：与 §3.2 相同，令 \(U\equiv0\)，把 \(x,y\) 上下界的分支切在单变量
\(V\) 上；每支是 1D 区间上的多项式积分（或直接在 (V,x,y) 3D 上三角剖分）。
\(j\le8\)；否则 \(M-(j)\delta<0\) 空。

### 4.2 \(s=0\)（无 shared small group；\(r=k-1\)）

没有 \(V\)、\(j=0\)、\(B=0\)。此时
\[
\mathcal U_{r,\alpha,\beta}(G,H)
=\sum_{\varepsilon_u,\varepsilon_v}(-1)^{\varepsilon_u+\varepsilon_v}
\sum_{A,p,q}\frac{W^{(1),\,0,\varepsilon}_{A,p,q}}{(A+r-1)!}\,
K^{(r,0),\alpha,\beta}_{r,0}(A,p,q;q_1,q_2),
\tag{4.3}
\]
\[
K^{(r,0),\alpha,\beta}_{r,0}(A,p,q;q_1,q_2)
:=\int_{\substack{U\ge0,\ x,y\ge0\\ \text{(1.4) with }V=0}}
U^{A+r-1}x^p y^q\,dU\,dx\,dy .
\tag{4.4}
\]
求值：令 \(V\equiv0\)，§3.2 中所有 \(V\)-阈值变成常量条件；剩下 \(U\)
的一维区间积分（或 3D 三角剖分）。\(k=2,r=1\) 就是此形（\(U=z_1\)）。

### 4.3 其它端点条件

- \(r=s=0\) 只在 \(k=1\)；本问题 \(k\ge2\)，不用。
- \(r=0,s=0\) 的 \((-1)!\) 不能出现：§4.1/4.2 专门处理。 
- \(r,s\ge1\)、\(A=B=0\) 时指数 \(A+r-1\ge0,B+s-1\ge0\)，无奇点。 
- \(L_i\) 可为负；\(M_0\), \(H_i\) 为负的空块；见 §3.1。
- `C_i=B_{r+...}-...δ` 可能为0（当 r+α=6 时：\(0.17-6\times0.028=0.002>0\)
  实际不0；若其他参数变体为0，按积分0处理）。
- \(j\) 的上界同时受 \(j\le s\) 和 \(r+j\le8\) 限制；\(k=49\) 的
  \(s=48-r\) 下即 \(j\le8-r\)。

---

## 5. 状态数与大 k 复杂度

沿用 Round33 的计数。对 \(k=49\)、最终参数：

| 对象 | D=19 | D=21 |
|---|---:|---:|
| pattern \((r,\alpha,\beta,j,\varepsilon_u,\varepsilon_v)\)，用 \(r+j\le8\) 截断 | 363 | 363 |
| 每个 pattern 的 \((A,B,p,q)\) 四元组（\(A+B+p+q\le2D\)） | \(\binom{42}{4}=111\,930\) | \(\binom{46}{4}=163\,185\) |
| 最坏 kernel 计算次数（不利用稀疏性） | 40,630,590 | 59,236,155 |

这里 \(363\) 来自：
- \(r+\alpha,r+\beta\le6\) 共 25 个 \((r,\alpha,\beta)\)；
- 对每个的 \(j=0,\dots,\min(s,8-r)\) 与 \(\varepsilon_u,\varepsilon_v\) 分支；
- \(r+j\le8\) 把原先 2683 个 pattern 截到 363（Round33 脚本）。

**这些数字的含义**：

- Round28 的 \((\lambda,b)\) 状态在固定 \(k=49\) 是 785,350 / 1,751,584，
  累计 \(k=0..49\) 是 31,685,293 / 69,335,340；完整系数表约
  \(6.8\times10^{10}/1.59\times10^{11}\) 个有理数。本轮 (0.2)+(3.2) 不经过
  \(k\)-累计递推；每个 pattern 只要一个 4D 核。**这是新的结构性压缩**
  （Round28 末尾也已猜测 \(\Phi\) 只依赖总次数；本轮把它落实成 U-cap 角归并
  和显式 \(W\) 生成式 (2.4)）。
- 但 59M 个核仍需真正实现；在 Python/Fraction 下逐个 2D 三角剖分不可行。
  需要有理 C++/FLINT + 缓存、稀疏化实际出现的 \((A,B,p,q)\)，并把同参数
  的核合用同一多边形。
- 从对称单项式系数构造 \(W\) 本身还有成本：\(\deg\le2D\) 的对称单项式
  数为 146,785 (D19)/313,065 (D21)（Round27）；基函数数
  \(N=568/846\)，对称矩阵自由度 161,596/358,281。本压缩不等同于把这些
  都除掉——它只是把每个 pattern 的积分核状态压到四元组。因此不能宣称
  k=49 已经可跑。

---

## 6. \(k=5\)：可以做独立 check，及本轮给出的直接参照

**可以做，且本轮建议这样做。** 由于 accepted 公式是现有的 J 定义，
取 \(G=H=1\)，Round30 的标量约化仍成立：
\[
J(1,1)=\int_{s\in[0,1]^4,\ |s|\le M}L(s)^2\,ds,
\tag{6.1}
\]
其中 \(L(s)\) 由 Round30 (4.1) 给：
\[
L(s)=\mathbf1_{S_A\le B_r}\min(\delta,a_1-|s|)
+\mathbf1_{a_1-|s|>\delta}
[\min(a_1-|s|,B_{r+1}-S_A)-\delta]_+ .
\]
这是 **4 维**积分；可直接用 QMC 或分段积分作为独立参照。另一方面，在新
(U,V) 路径，\(G=H=1\) 的对称单项式展开只有 \((\alpha,\beta)=0\)，
所以 (2.5) 只剩 \(A=B=p=q=0\) 的 \(W=1\) 项；只需把 135 个
\(k=5\) 的 pattern 的 \(K\) 代入 (0.2)（r=0 用 (4.1)，s=0 用 (4.3)）：
\[
\sum_{r,\alpha,\beta}\binom{4}{r}\dots
\]
应等于 (6.1)。这就是新路径的独立数值检查：同一 accepted integral
identity 经角归并 + IE + 分支；不是另一套理论。

本轮只给了直接 QMC 参照（脚本 `k5_direct_qmc.py`，4D Sobol，种子固定）：

| Sobol 样本数 | \(J(1,1)\) 估计 |
|---:|---:|
| \(2^{16}\) | \(1.4766059149\times10^{-7}\) |
| \(2^{18}\) | \(1.4794475642\times10^{-7}\) |
| \(2^{20}\) | \(1.4791937248\times10^{-7}\) |
| \(2^{22}\) | \(1.4779798090\times10^{-7}\) |

这只是 **rough QMC**（不连续边界，误差约 \(0.1\%\) 量级），**不是证书**；
但足以供新路径一个独立 order-of-magnitude check。要真正独立验证，需把
135 个 4D 核按 §3.2 的分支-2D 多边形算法精确算出，再与上表比较。
本轮没有实现/跑这个新的 4D 核求和；上述 135 个 pattern 数可用
`state_counts_round35.py` 复算。

**k=5 的计数**：\(k=5,r=0..4\)，允许的
\((r,\alpha,\beta,j,\varepsilon_u,\varepsilon_v)\) 共 135 个（按同样的
\(r+j\le8,q_i\delta<a_1\) 过滤；\(k=5\) 的 \(s=4-r\) 使 \(j\le s\)）。
对 \(G=H=1\) 每个 pattern 只有一个 \((A,B,p,q)=(0,0,0,0)\) 核，故只
需 135 个 K。实现完 §3.2 后，这个 check 的运行量非常小，适合作为第一个
新路径回归测试。

---

## 7. 原文/推导状态与限制

**从 accepted 结构直接推得/给出**：

- 由 Round33 角积分，聚合系数 \(W\) 的生成式 (2.4)-(2.5)；
- 4D 核 \(K\) 的定义 (3.1)-(3.2) 与 cap 分支求值 (3.3)-(3.4)；
- \(r=0,s=0\) 边界核 (4.1)-(4.4)；
- 状态计数 363 / 111,930 / 163,185 / 59,236,155；
- \(k=5\) 的 135 pattern 计数与 direct QMC 参照。

**原文来源**：Definition 1 p.3 的 B-cap；Definition 5 p.4 的 J 三重积分；
p.32–33 的 \(T_s,T_b,C/D\) 只作为边界/验证背景。**没有使用 p.33 \(T_{b,s}\)
的 \(V<D\) cap**；本文件的 U-cap 直接是 accepted J 的 constraints。

**未完成**：没有实现 \(W\) 的对称单项式 DP；没有实现 §3.2 的分支/多边形
内核；没有跑 k=5 新路径数值（只给了 QMC 参照）；没有 k=49 数值证书。无新
解析数论结论。

---

## 8. 文件

- `round35_kernel_assembly.md`（本文件）
- `k5_direct_qmc.py`、`k5_direct_qmc_output.txt`（只作 k=5 direct QMC 参照）
- 前序：`tmp/round33/prover/round33_ucap.md`（U-cap 角归并、363/四元组计数），
  `tmp/round30/prover/round30_j_assembly.md`（accepted J 公式），
  `tmp/round29/prover/round29_cd_recurrence.md`（C/D 背景）。
