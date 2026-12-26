# Round 17 prover：Maynard–Tao 变分问题的严格证书引理

- 工作目录：`E:\claude\twinsieve`
- 本文件只写在 `tmp/round17/prover/`；未改公共 `docs/`。
- 本文件只给**证书格式、精确积分公式、阈值核对和引用清单**，不声称任何新数值纪录。
- 引用页码均为 arXiv PDF 页码（与 PDF 页脚页码一致）：
  - J. Maynard, *Small gaps between primes*, arXiv:1311.4600v3, 25 pp.
  - D. H. J. Polymath, *Variants of the Selberg sieve, and bounded intervals containing many primes*, arXiv:1407.4897v4, 80 pp.

---

## 0. 三条关键结论（先给结论）

1. **精确 Gram 公式（已证）。** 对
   \[
   \Delta_k=\{t\in\mathbb R_{\ge0}^k:\ |t|:=\sum_{i=1}^k t_i\le1\},\qquad
   P_\lambda(t)=\sum_{\alpha\in\operatorname{Orb}(\lambda)}t^\alpha
   \]
   （\(P_\lambda\) 是对称单项式基，\(\lambda\) 为分拆/signature），令
   \[
   A_{\lambda\mu}=\int_{\Delta_k}P_\lambda P_\mu,\qquad
   B_{\lambda\mu}=\int_{\Delta_{k-1}}
   \Bigl(\int_0^{1-|s|}P_\lambda(s,u)\,du\Bigr)
   \Bigl(\int_0^{1-|s|}P_\mu(s,v)\,dv\Bigr)\,ds .
   \]
   则两矩阵的全部元素都是显式有理数：
   \[
   A_{\lambda\mu}
   =\frac{1}{(|\lambda|+|\mu|+k)!}
     \sum_{\alpha\in\operatorname{Orb}(\lambda)}
     \sum_{\beta\in\operatorname{Orb}(\mu)}
     \prod_{i=1}^k(\alpha_i+\beta_i)!,
   \]
   \[
   B_{\lambda\mu}
   =\sum_{\alpha\in\operatorname{Orb}(\lambda)}
    \sum_{\beta\in\operatorname{Orb}(\mu)}
    \frac{\prod_{i=1}^{k-1}(\alpha_i+\beta_i)!\,(\alpha_k+\beta_k+2)!}
         {(\alpha_k+1)(\beta_k+1)\,(|\lambda|+|\mu|+k+1)!}.
   \]
   它们直接来自 Dirichlet/Beta 积分；见 §1–§2。

2. **严格有理 Rayleigh 证书（已证，初等）。** 若
   \(F=\sum_{i=1}^n c_i\phi_i\)，\(c\in\mathbb Q^n\)，并定义
   \[
   A=(\langle\phi_i,\phi_j\rangle_I)=(\int_{\Delta_k}\phi_i\phi_j),\qquad
   B=(\langle\phi_i,\phi_j\rangle_J)=(\int_{\Delta_{k-1}}(\int_0^{1-|s|}\phi_i\,du)
   (\int_0^{1-|s|}\phi_j\,dv)).
   \]
   则
   \[
   I_k(F)=c^TAc,\qquad J_k(F)=c^TBc,\qquad
   M_k(F):=\frac{kJ_k(F)}{I_k(F)}=\frac{k\,c^TBc}{c^TAc}.
   \]
   对有理数 \(\lambda\)，
   \[
   c^TAc>0,\qquad c^T(B-\lambda A)c\ge0
   \quad\Longrightarrow\quad
   \frac{J_k(F)}{I_k(F)}\ge\lambda
   \quad\Longrightarrow\quad
   M_k(F)\ge k\lambda .
   \]
   若第二个不等式严格，则 \(M_k(F)>k\lambda\)。由于 \(A,B,c,\lambda\) 全有理，验算就是有限整数运算：
   清分母后检查两个整数二次型，不依赖浮点特征值、不依赖区间算术、不需要事先知道 \(A\) 的全部特征值。
   \(A\) 正定可由“对称单项式线性无关 + 非零多项式不能在一个开集上为零”证明；机器证书中也可用精确
   \(LDL^\mathsf T\) 的所有主元为正来核验。详见 §3。

3. **阈值核对（一手文本 + 严格化）。**
   - **至少两个素数（\(m=1\) gap，等价于 \(DHL[k,2]\)）**：在 level \(\theta=1/2\) 的归一化下，
     Maynard Prop. 4.2 给 \(r_k=\lceil\theta M_k/2\rceil\)，所以 \(M_k>4\) 严格成立时 \(r_k\ge2\)。
     Maynard Prop. 4.3(2) 已给 \(M_{105}>4\)，故 \(k=105\) 可取。
     无条件时 Bombieri–Vinogradov 只给每个 \(\theta<1/2\)，但因为不等式是严格 \(>4\)，可取
     \(\theta\in(4/M_k,1/2)\)，同样足够；**恰好 \(M_k=4\) 不够**。
   - **至少三个素数（\(m=2\) gaps，等价于 \(DHL[k,3]\)）**：在 \(\theta=1/2\) 归一化下需要
     \(M_k>8\)（不是 \(>4\)）。Maynard Prop. 4.3(3) 的渐近下界保证存在充分大的 \(k\)；
     显式地，Polymath8b Thm. 3.9(ix) 给 \(M_{41588}>8\)，配 Bombieri–Vinogradov 与
     Thm. 3.8 可得 \(DHL[41588,3]\)（这是由原文两条定理的直接推论，原文没有逐字写这句话）。
     原文更强的无条件 \(DHL[35410,3]\)（Thm. 3.2(ii)）用了超过 BV 的 MPZ 分布结果，不能只由
     “level \(1/2\)” 得到。
   - 因而：**若题中“\(m=2\)”是指“至少两个素数”（即 \(DHL[k,2]\)），阈值是 \(M_k>4\)；
     若 \(m=2\) 沿用 Maynard/Polymath8b 的 gap 编号（\(DHL[k,m+1]\)，即至少三个素数），阈值是 \(M_k>8\)。**
     两种编号必须分开写，不能混用。

   **待证/尚未给出的东西：** 本文件没有为 \(M_{105}>4\) 或 \(M_{41588}>8\) 重新生成一份新的证书向量；
   这里的数值下界全部引用已发表结果。§4 的末尾有完整的“已证 / 条件 / 待证”清单。

---

## 1. 设定、归一化与两个积分

### 1.1 记号

令
\[
\mathcal R_k:=\{t=(t_1,\ldots,t_k)\in[0,\infty)^k:\ |t|\le1\}
\]
（即题目里的 \(\Delta_k\)），并对对称的 \(F\) 定义
\[
I_k(F):=\int_{\mathcal R_k}F(t)^2\,dt,
\]
\[
J_k(F):=\int_{\mathcal R_{k-1}}
 \Bigl(\int_0^{1-\sum_{j<k}t_j}F(t_1,\ldots,t_{k-1},u)\,du\Bigr)^2dt_1\cdots dt_{k-1}.
\]
若 \(F\) 对称，则把第 \(m\) 个变量积掉得到的 \(J_k^{(m)}(F)\) 对每个 \(m\) 都相同，于是
\[
M_k(F):=\frac{kJ_k(F)}{I_k(F)}
        =\frac{\sum_{m=1}^kJ_k^{(m)}(F)}{I_k(F)}.
\]
这和 Maynard Prop. 4.1 的定义一致（见 §4）。本文把 Maynard 的**全局上确界**记为
\[
\mathcal M_k:=\sup_{0\ne F\in\mathcal S_k}\frac{\sum_{m=1}^kJ_k^{(m)}(F)}{I_k(F)}
             =\sup_{0\ne F\ \mathrm{sym}}\frac{kJ_k(F)}{I_k(F)}.
\]
题目中的 \(M_k(F)\) 是固定 \(F\) 的比值；证书给出的是 \(\mathcal M_k\ge M_k(F)\)。

> **归一化警告（重要）。** 题目里的 \(M_k(F)=kJ_k(F)/I_k(F)\)。
> 若写 \(M_k(F)\ge\lambda k\)，则 \(\lambda\) 是**单个坐标边界的比值** \(J_k(F)/I_k(F)\) 的下界，
> 而不是 \(\mathcal M_k\) 的下界。若阈值写成 \(T\)（例如 \(T=4\)），
> 必须检查 \(k\,c^TBc> T\,c^TAc\)，即 \(J_k/I_k>T/k\)。
> 等价地：\(\mathcal M_k>T\) 的证书目标是
> \[
> \frac{c^TBc}{c^TAc}>\frac{T}{k}.
> \]
> 本文件后文把 \(\lambda\) 保留为 \(J_k/I_k\) 的下界，把阈值记为 \(T\)。

### 1.2 Dirichlet / Beta 积分

对非负整数 \(a_1,\ldots,a_k\)，在 \(\Delta_k\) 上
\[
\boxed{\ \int_{\Delta_k}t_1^{a_1}\cdots t_k^{a_k}\,dt
=\frac{a_1!\cdots a_k!}{(|a|+k)!}\ }
\tag{1.1}
\]
更一般地（Polymath8b Lemma 7.2，p.57；这里写整数形式，用 \(b\) 表示松弛变量的指数）：
\[
\boxed{\ \int_{\Delta_k}(1-t_1-\cdots-t_k)^b\,t_1^{a_1}\cdots t_k^{a_k}\,dt
=\frac{b!\,a_1!\cdots a_k!}{(|a|+b+k)!}.
\ }
\tag{1.2}
\]
这里 \(|a|=\sum_{i=1}^k a_i\)。证明就是把 \(t_{k+1}=1-\sum_{i=1}^kt_i\) 作为松弛变量，用标准
Dirichlet 积分
\[
\int_{\substack{x_1,\ldots,x_{m+1}\ge0\\ x_1+\cdots+x_{m+1}=1}}
 x_1^{\gamma_1}\cdots x_{m+1}^{\gamma_{m+1}}\,d\sigma
 =\frac{\prod_{j=1}^{m+1}\Gamma(\gamma_j+1)}
        {\Gamma(\sum_j\gamma_j+m+1)},
\]
或直接用 Beta 函数 \(\int_0^1u^a(1-u)^bdu=a!b!/(a+b+1)!\) 归纳。本文将 (1.1) 称为“和式 Dirichlet 公式”，
(1.2) 称为“带松弛变量的 Beta/Dirichlet 公式”。

### 1.3 普通单项式的双线性型

记多重指标 \(\alpha=(\alpha_1,\ldots,\alpha_k)\in\mathbb Z_{\ge0}^k\)，
\(|\alpha|=\sum\alpha_i\)，\(\alpha!=\prod\alpha_i!\)，\(t^\alpha=\prod t_i^{\alpha_i}\)。

由 (1.1)，对任意 \(\alpha,\beta\)：
\[
\boxed{\ 
I(\alpha,\beta):=\int_{\Delta_k}t^{\alpha+\beta}\,dt
=\frac{(\alpha+\beta)!}{(|\alpha|+|\beta|+k)!}.
\ }
\tag{1.3}
\]
注意 \((\alpha+\beta)!:=\prod_i(\alpha_i+\beta_i)!\)，不是 \((\sum(\alpha_i+\beta_i))!\)。

对 \(J\)，固定把第 \(k\) 个变量积掉。先算
\[
\int_0^{1-|s|}s^{\alpha'}u^{\alpha_k}\,du
 =\frac{s^{\alpha'}(1-|s|)^{\alpha_k+1}}{\alpha_k+1},
 \qquad s=(t_1,\ldots,t_{k-1}),\quad
 \alpha'=(\alpha_1,\ldots,\alpha_{k-1}).
\]
于是
\[
J(\alpha,\beta)
 =\int_{\Delta_{k-1}}
  s^{\alpha'+\beta'}
  \frac{(1-|s|)^{\alpha_k+\beta_k+2}}{(\alpha_k+1)(\beta_k+1)}\,ds.
\]
对 \(\Delta_{k-1}\) 用 (1.2)，其中松弛变量指数是 \(\alpha_k+\beta_k+2\)，变量个数是 \(k\)（\(k-1\) 个
\(t_i\) 再加松弛变量），得
\[
\int_{\Delta_{k-1}}s^{\alpha'+\beta'}(1-|s|)^{\alpha_k+\beta_k+2}\,ds
 =\frac{\prod_{i=1}^{k-1}(\alpha_i+\beta_i)!\,(\alpha_k+\beta_k+2)!}
        {(|\alpha|+|\beta|+k+1)!}.
\]
所以
\[
\boxed{\ 
J(\alpha,\beta)=
\frac{\displaystyle\prod_{i=1}^{k-1}(\alpha_i+\beta_i)!\;
      (\alpha_k+\beta_k+2)!}
     {\displaystyle(\alpha_k+1)(\beta_k+1)\,
      (|\alpha|+|\beta|+k+1)!}.
\ }
\tag{1.4}
\]
这里 \(J(\alpha,\beta)\) 是二次型 \(J_k\) 的极化双线性型；对实系数展开
\(F=\sum_\alpha f_\alpha t^\alpha\) 有
\[
J_k(F)=\sum_{\alpha,\beta}f_\alpha f_\beta J(\alpha,\beta).
\]
由于右侧对第 \(k\) 个坐标的选取是固定的，若 \(F\) 对称，则它也就是所有坐标向量的共同值。
用分数计算时，分母只会是阶乘的乘积，自动是有理数。

---

## 2. 对称单项式（signature/monomial symmetric）基

### 2.1 定义

一个 signature（Polymath8b p.57–58）是非增序列
\(\lambda=(\lambda_1\ge\lambda_2\ge\cdots\ge\lambda_k\ge0)\)；末尾的 \(0\) 通常省略。
令
\[
\operatorname{Orb}(\lambda):=
 \{\alpha\in\mathbb Z_{\ge0}^k:\ \alpha
   \text{ 是 }(\lambda_1,\ldots,\lambda_k)\text{ 的一个排列}\}
\]
（**不同**排列的集合，没有重数）。定义
\[
P_\lambda(t_1,\ldots,t_k):=\sum_{\alpha\in\operatorname{Orb}(\lambda)}t^\alpha.
\tag{2.1}
\]
例如 \(P_{(1)}=\sum_i t_i\)，\(P_{(1,1)}=\sum_{i<j}t_it_j\)，\(P_{(2,1)}=\sum_{i<j}(t_i^2t_j+t_it_j^2)\)
（最后这个是在 \(k\ge2\) 时，\(P_{(2,1)}\) 的项按 \(i<j\) 成对出现但展开后与按有序对求和一致）。
固定 \(k\) 和截断次数 \(D\)，\(\{P_\lambda:|\lambda|\le D\}\) 是对称多项式空间的一组有理基。

### 2.2 精确 Gram 矩阵

由 (1.3)–(1.4)，直接对轨道求和得到对任意两个 signature \(\lambda,\mu\)：
\[
\boxed{\ 
A_{\lambda\mu}
 =\int_{\Delta_k}P_\lambda P_\mu
 =\frac{1}{(|\lambda|+|\mu|+k)!}
  \sum_{\alpha\in\operatorname{Orb}(\lambda)}
  \sum_{\beta\in\operatorname{Orb}(\mu)}
  \prod_{i=1}^k(\alpha_i+\beta_i)! .
\ }
\tag{2.2}
\]
\[
\boxed{\ 
B_{\lambda\mu}
 =\int_{\Delta_{k-1}}
   \Bigl(\int_0^{1-|s|}P_\lambda(s,u)\,du\Bigr)
   \Bigl(\int_0^{1-|s|}P_\mu(s,v)\,dv\Bigr)\,ds
 =\sum_{\alpha\in\operatorname{Orb}(\lambda)}
   \sum_{\beta\in\operatorname{Orb}(\mu)}
 \frac{\prod_{i=1}^{k-1}(\alpha_i+\beta_i)!\,
       (\alpha_k+\beta_k+2)!}
      {(\alpha_k+1)(\beta_k+1)\,
       (|\lambda|+|\mu|+k+1)!}.
\ }
\tag{2.3}
\]
（这里固定了“积掉第 \(k\) 个坐标”；\(P_\lambda,P_\mu\) 对称，故换任何一个坐标结果相同。）
这同时给出了 \(I_k\) 与 \(J_k\) 在**对称单项式基**下的完整精确公式。

### 2.3 与其他常用对称基的转换

Polymath8b pp.56–58 实际使用的基是
\[
b_{(a,\alpha)}(t)=(1-P_1(t))^aP_\alpha(t),\qquad
\alpha\text{ 只含偶指数},\quad
 a+\deg\alpha\le d .
\tag{2.4}
\]
它仍然是 \(P_\lambda\) 的有理（其实整数）线性组合：用
\(P_\alpha P_\beta=\sum_\gamma c_{\alpha\beta\gamma}P_\gamma\)
的整数结构常数，再把 \((1-P_1)^a\) 展开即可。若
\(b_i=\sum_\lambda U_{i\lambda}P_\lambda\)（\(U\in\mathbb Q^{n\times r}\)），则矩阵按
\[
A^{(b)}=U A^{(P)}U^{\mathsf T},\qquad
B^{(b)}=U B^{(P)}U^{\mathsf T}
\tag{2.5}
\]
变换；一切都是有理数。Maynard 的小 \(k\) 计算使用幂和 \(P_1,P_2\)（见其 §8），也就落在同一个对称
多项式空间内。若使用正交基/幂和基，同样用 (2.5) 或直接对单项式展开。

### 2.4 两个校验（不是新纪录）

**(i) \(k=2\)，\(P_{(1)}=t_1+t_2\)。** (2.2)–(2.3) 给
\[
A_{(1),(1)}=\frac14,\qquad B_{(1),(1)}=\frac{2}{15},\qquad
M_2(P_{(1)})=\frac{2\cdot(2/15)}{1/4}=\frac{16}{15}.
\]
这与直接计算 \(\int_{\Delta_2}(t_1+t_2)^2=1/4\) 及
\(\int_0^1(\int_0^{1-t}(t+u)du)^2dt=2/15\) 一致。

**(ii) 用 Maynard 的 \(k=5\) 多项式做公式级校验。** 取 Maynard (8.16)，p.24：
\[
P=(1-P_1)P_2+\frac{7}{10}(1-P_1)^2+\frac1{14}P_2-\frac3{14}(1-P_1).
\tag{2.6}
\]
把它展开成 \(P_\lambda\) 基（\(k=5\)）：
\[
P=\frac{17}{35}P_\varnothing-\frac{83}{70}P_{(1)}
 +\frac{62}{35}P_{(2)}+\frac75P_{(1,1)}-P_{(3)}-P_{(2,1)}.
\tag{2.7}
\]
用 (2.2)–(2.3) 精确求和得到
\[
I_5(P)=\frac{29509}{1222452000},\qquad
J_5(P)=\frac{40493}{4191264000},
\tag{2.8}
\]
从而
\[
M_5(P)=\frac{5J_5(P)}{I_5(P)}
 =\frac{1417255}{708216}
 =2.0011620748\ldots>2 .
\tag{2.9}
\]
这与 Maynard 原文 (8.17)（p.24）的精确数
\(1417255/708216>2\) **逐字一致**。这条校验只验证本文件的 (2.2)–(2.3) 与符号约定，不是新数值纪录；
它也不是对 \(M_5\) 最优值的重新证明。

---

## 3. 严格证书引理与 Cholesky/正交化

### 3.1 基本证书引理

取对称多项式 \(\phi_1,\ldots,\phi_n\in\mathbb Q[t_1,\ldots,t_k]\)，假定它们在
\(\mathcal R_k\) 上线性无关。定义
\[
A_{ij}:=\int_{\mathcal R_k}\phi_i\phi_j,\qquad
B_{ij}:=\int_{\mathcal R_{k-1}}
 \Bigl(\int_0^{1-|s|}\phi_i(s,u)\,du\Bigr)
 \Bigl(\int_0^{1-|s|}\phi_j(s,v)\,dv\Bigr)\,ds.
\tag{3.1}
\]
即 \(B_{ij}=\int_{\mathcal R_{k-1}}(G\phi_i)(G\phi_j)\)，其中
\((G\phi)(s):=\int_0^{1-|s|}\phi(s,u)\,du\)；这正是题目中的 \(B=\int G\phi_i\,G\phi_j\)。
（即 \(A=I\)-Gram，\(B=J\)-Gram；与 \(B\) 相对的“含 \(k\) 倍”矩阵就是
\(kB\)，也等于 Polymath8b (127) 的 \(M_2\)：注意该式把积分写在**全空间**
\(\mathbb R^{k+1}\) 上，而 \(b_i\) 支撑在 \(\mathcal R_k\) 上，故实际支撑域是
\(\{(s,u,v): |s|+u\le1,\ |s|+v\le1\}\)，这正是上式的 \(B\)。）

对 \(c\in\mathbb R^n\) 定义 \(F_c:=\sum_{i=1}^n c_i\phi_i\)。则
\[
I_k(F_c)=c^TAc,\qquad J_k(F_c)=c^TBc,\qquad
M_k(F_c)=\frac{k\,c^TBc}{c^TAc}.
\tag{3.2}
\]

**引理 3.1（有理 Rayleigh 下界）.** 设 \(c\in\mathbb Q^n\setminus\{0\}\)，
\(\lambda\in\mathbb Q\)。若
\[
c^TAc>0,\qquad
c^{\mathsf T}(B-\lambda A)c\ge0,
\tag{3.3}
\]
则
\[
\frac{J_k(F_c)}{I_k(F_c)}\ge\lambda,\qquad\text{即}\qquad
M_k(F_c)\ge k\lambda.
\tag{3.4}
\]
若第二个不等式严格（\(>0\)），则两个不等式均为严格。若 \(A\) 已由某条方式证明为正定，则对任意
\(c\ne0\) 第一式自动成立，只需验第二个二次型。

**证明.** 由 (3.2) 及 \(c^TAc>0\)，
\[
\frac{c^TBc}{c^TAc}-\lambda
 =\frac{c^{\mathsf T}(B-\lambda A)c}{c^TAc}\ge0.
\]
两边乘以 \(k>0\) 即得 (3.4)。严格性从同一等式得。∎

**“逆命题”/固定 \(c\) 的最优证书.** 对固定的 \(c\)，上述方法能得到的最好下界就是
\[
\lambda_c:=\frac{c^TBc}{c^TAc}\in\mathbb Q.
\]
所以只需精确计算两个有理数并比较；不存在需要浮点特征值才能验证的隐藏步骤。

**为什么 \(A\) 正定.** 若 \(c^TAc=0\)，则 \(\int_{\Delta_k}|F_c|^2=0\)，故多项式 \(F_c\) 在
\(\Delta_k\) 的内部（非空开集）为零，因而恒等于零；再由 \(\phi_i\) 线性无关得 \(c=0\)。
所以 \(A\) 正定。实际计算中也可用精确 \(LDL^\mathsf T\) 的 \(n\) 个正主元来核验（§3.3）。

### 3.2 清分母后的整数核验

设对所有 \(i,j\) 有 \(A_{ij},B_{ij}\in\mathbb Q\)。取公分母 \(D\in\mathbb Z_{>0}\)，使
\(\widehat A:=D A,\ \widehat B:=D B\) 均为整数矩阵。写
\[
c=\frac{u}{N},\qquad u\in\mathbb Z^n,\ N\in\mathbb Z_{>0},
\qquad \lambda=\frac{p}{q},\qquad p,q\in\mathbb Z,\ q>0.
\]
则
\[
c^TAc>0 \iff u^{\mathsf T}\widehat A u>0
\]
且
\[
c^{\mathsf T}(B-\lambda A)c\ge0
\iff
q\,u^{\mathsf T}\widehat B u-p\,u^{\mathsf T}\widehat A u\ge0.
\tag{3.5}
\]
严格不等式同理。故整个证明只需要：整数加减乘、精确比较与整数正性，完全可机器核验。
若要证 \(M_k(F_c)>T\)（\(T\in\mathbb Q\)），等价于
\[
k\,c^TBc-T\,c^TAc>0
\iff
kq\,u^{\mathsf T}\widehat B u-p_T\,u^{\mathsf T}\widehat A u>0
\quad\text{（其中 \(T=p_T/q\)）}.
\]
一条证书可以就是
\[
\texttt{(basis, }\widehat A,\widehat B,u,N,p,q\texttt{)}.
\tag{3.6}
\]
为了节省体积，也可以只公布 \(\widehat A,\widehat B,u\) 及声称的 \(\lambda=p/q\)；\(p,q\) 由精确
二次型比值算出。**不要求**任何浮点平方根、特征值区间或数值容差。

### 3.3 平方根自由 Cholesky（\(LDL^\mathsf T\)）与正交化

设 \(A\in\mathbb Q^{n\times n}\) 对称正定。精确的对称 Gaussian 消元（不需要开平方）给出
\[
A=L\,D\,L^{\mathsf T},
\tag{3.7}
\]
其中 \(L\) 是对角元全为 \(1\) 的下三角有理矩阵，\(D=\operatorname{diag}(d_1,\ldots,d_n)\)
是正有理数对角矩阵。递推为：\(d_1=A_{11}\)，
\(\ell_{i1}=A_{i1}/d_1\)；在第 \(r\) 步令
\[
d_r=A_{rr}-\sum_{s<r}\ell_{rs}^2d_s,\qquad
\ell_{ir}=\Bigl(A_{ir}-\sum_{s<r}\ell_{is}d_s\ell_{rs}\Bigr)/d_r\quad(i>r).
\tag{3.8}
\]
所有 \(d_r>0\) 就是 \(A\) 正定的精确证书（即平方根自由/symmetric pivoting 的 Cholesky）。

令
\[
C:=L^{-1}BL^{-\mathsf T},\qquad y:=L^{\mathsf T}c,\qquad
\rho(c):=\frac{c^TBc}{c^TAc}=\frac{y^{\mathsf T}Cy}{y^{\mathsf T}Dy}.
\tag{3.9}
\]
所以 \(A\)-正交化（用 \(L,D\) 消去 \(A\)）把广义 Rayleigh 商化为\((C,D)\) 的广义商；若作
\(D^{1/2}\) 缩放，就得到普通对称矩阵
\[
\widehat C:=D^{-1/2}CD^{-1/2}
\tag{3.10}
\]
的特征值问题。注意 \(D^{1/2}\) 可能无理，但**证书中不必开方**：只需在 \(y\) 坐标中使用
(3.9)，所有 \(L,D,C,y\) 仍为有理数。

在 Whiten 后的坐标里：
- **下界（对最大值）**：给出有理向量 \(y\)，若
  \(y^{\mathsf T}(C-\lambda D)y>0\)，则 \(\rho(c)>\lambda\)。这就是把引理 3.1 搬到 \(y\) 坐标；
  取 \(c=L^{-\mathsf T}y\) 即等价。
- **严格上界（可选，用来确认已接近最优）**：若
  \(\lambda D-C\) 为半正定（用精确带对称置换的 \(LDL^\mathsf T\) 检查所有主元非负；处理零主元时
  该行/列余项必须为零），则对所有 \(y\) 有 \(y^{\mathsf T}Cy\le\lambda\,y^{\mathsf T}Dy\)，因而
  \(\lambda_{\max}(C,D)\le\lambda\)。若为负定则严格小于。
- **注意方向**：\(B-\lambda A\succeq0\) 只说明 \(\lambda\) 低于广义**最小**特征值，不能用来证明
  “最大值 \(\ge\lambda\)”。要证最大 Rayleigh 商的下界，必须给一个向量 \(c\)（或 \(y\)）作试探。
  \( \lambda A-B\succeq0\) 才是“最大值不超过 \(\lambda\)”的方向。

### 3.4 实际生成证书的流程（浮点只作候选）

1. 选 \(k\) 和截断次数，列出 \(\phi_i=P_\lambda\)（或 (2.4) 的基）；用 (2.2)–(2.3) 以整数/有理数
   精确生成 \(A,B\)。
2. 用精确 \(LDL^\mathsf T\) 检查 \(A\) 正定（全部 \(d_r>0\)）；若只用引理 3.1 的向量形式，也至少要精确
   算出 \(c^TAc>0\)。
3. 用浮点广义对称特征值求解器对 \((B,A)\) 求最大特征向量的近似 \(v\)（这步只是**猜测**）。
   将 \(v\) 有理化（例如取大的公分母四舍五入，或连分数逼近）得到 \(c\in\mathbb Q^n\)。
4. 用 (3.5) 精确计算
   \[
   \lambda_c=\frac{c^TBc}{c^TAc}\in\mathbb Q,\qquad
   M_k(F_c)=k\lambda_c.
   \]
   若要证阈值 \(T\)（如 \(4\) 或 \(8\)），检查 \(k\lambda_c>T\) 是否严格。若是，记录
   \((\phi_i,A,B,c,\lambda_c)\) 即完成证书。
5. 可选地，用 §3.3 的 \(\lambda D-C\succeq0\) 给出同一有限维子空间最优值的严格上界，从而确认
   差距；上界不是 Maynard–Tao 定理所必需的，且不能代替第 4 步的下界向量证书。
6. 若 \(k\lambda_c\) 不够大：扩大基/提高截断次数（\(M_k(F)\) 单调不降），或换更好的有理化分母。
   任何数值求解器的精度都不是证明的一部分；**只有第 4 步的精确二次型比较才是证书**。

Maynard 原文 p.24 也明确采用了完全相同的哲学：在 (8.15) 算得
\(\lambda\approx4.0020697\ldots>4\) 后写道：“by taking a rational approximation to the corresponding
eigenvector, we can verify this lower bound by calculating the ratio ... using only exact arithmetic.”
Polymath8b p.58 也写：取特征向量的有理逼近 \(a\)，然后“do the quick (and exact) arithmetic to verify
that (125) holds for some constant \(C>4\).” 因此本证书不是新格式，而是把两篇论文的精确算术步骤
抽象成可复现的引理。

---

## 4. 阈值核对：\(M_k>4\) 到底推出多少个素数？

这一节全部以 **Maynard Prop. 4.2 / Prop. 4.3** 和 **Polymath8b Thm. 3.8 / Thm. 3.9** 为准；
不凭记忆引用阈值。

### 4.1 Maynard 的一手文本

**定义与 Prop. 4.2（arXiv:1311.4600v3, p.5）。** Maynard 写
\[
M_k=\sup_{F\in\mathcal S_k}
 \frac{\sum_{m=1}^kJ_k^{(m)}(F)}{I_k(F)},\qquad
r_k:=\Bigl\lceil\frac{\theta M_k}{2}\Bigr\rceil,
\tag{4.1}
\]
并断言：若 primes 有 level of distribution \(\theta\)，则存在无穷多 \(n\) 使至少 \(r_k\) 个
\(n+h_i\) 为素数。这里 \(F\) 支撑在
\(\mathcal R_k=\{(x_1,\ldots,x_k)\in[0,1]^k:\sum_i x_i\le1\}\)，
\[
I_k(F)=\int_{[0,1]^k}F^2,\qquad
J_k^{(m)}(F)=\int_{[0,1]^{k-1}}\Bigl(\int_0^1F(t_1,\ldots,t_k)\,dt_m\Bigr)^2
dt_1\cdots dt_{m-1}dt_{m+1}\cdots dt_k.
\tag{4.2}
\]
由于 \(F\) 支撑在 \(\mathcal R_k\)，内层 \(\int_0^1\) 的有效上限正是 \(1-\sum_{i\ne m}t_i\)。
故 (4.2) 与题目的 \(I,J\) 完全一致（差一个变量编号）。对对称 \(F\)，
\(\sum_{m=1}^kJ_k^{(m)}=kJ_k\)，正是题目中的 \(M_k(F)\)。

**Prop. 4.3（p.6）。** Maynard 证明（数值来自 p.24 的 42×42 有理矩阵计算）：
\[
M_5>2,\qquad M_{105}>4,\qquad
 M_k>\log k-2\log\log k-2\quad(k\ \text{充分大}).
\tag{4.3}
\]
这里 \(M_k\) 是 (4.1) 的全局上确界。

**p.6–7 的推理（Theorem 1.3 与 (4.5)）。**
- 取 \(k=105\)，\(M_{105}>4\)。Bombieri–Vinogradov 给每个
  \(\theta=1/2-\epsilon\) 的 level of distribution。取 \(\epsilon\) 足够小使
  \(\theta M_{105}/2>1\)，于是 \(r_k\ge2\)，得到无穷多次至少两个 \(n+h_i\) 为素数
  （原文由此再取一个直径 600 的 admissible 105-tuple，得 Theorem 1.3；我们不把 600 当作
  当前纪录）。
- p.7 式 (4.5)：
  \[
  \frac{\theta M_k}{2}
  \ge\Bigl(\frac14-\frac{\epsilon}{2}\Bigr)
    \bigl(\log k-2\log\log k-2\bigr).
  \tag{4.4}
  \]
  取 \(\epsilon=1/k\)，则 \(\theta M_k/2>m\) 在 \(k\ge C m^2e^{4m}\) 时成立（\(C\) 为绝对常数）。
  这给出对每个固定 \(m\)，存在充分大的 \(k\) 使至少 \(m+1\) 个 \(n+h_i\) 为素数。
- Maynard 的 level of distribution 定义在其 p.2 (1.3)；Bombieri–Vinogradov 只给任意
  \(\theta<1/2\)，并不给 \(\theta=1/2\) 本身。因为阈值是严格的，只要 \(M_k>4m\)，就可选
  \(\theta\in(2m/M_k,1/2)\) 应用 Prop. 4.2。

### 4.2 Polymath8b 的一手文本

**定义（p.13, (31)–(33)）。**
\[
I(F)=\int_{[0,\infty)^k}F(t_1,\ldots,t_k)^2dt,\qquad
J_i(F)=\int_{[0,\infty)^{k-1}}\Bigl(\int_0^\infty F(t_1,\ldots,t_k)\,dt_i\Bigr)^2
dt_1\cdots\widehat{dt_i}\cdots dt_k,
\]
\[
M_k=\sup_{F\ne0,\ \operatorname{supp}F\subseteq\mathcal R_k}
\frac{\sum_{i=1}^kJ_i(F)}{I(F)}.
\tag{4.5}
\]
这与 Maynard 的 \(M_k\) 完全相同（只是把积分域写成 \([0,\infty)^k\) 并用支撑限制）。

**Theorem 3.8（p.13，“Sieving on the standard simplex”）。** 原文：
“Suppose that there is a fixed \(0<\vartheta<1\) such that \(EH[\vartheta]\) holds, and such that
\(M_k>\frac{2m}{\vartheta}\). Then \(DHL[k,m+1]\) holds.”
其中 \(DHL[k,m+1]\) 表示每个 admissible \(k\)-tuple 有无穷多个平移含至少 \(m+1\) 个素数
（p.8 Claim 3.1）。所以一般关系是
\[
M_k>\frac{2m}{\vartheta}\qquad\Longrightarrow\qquad DHL[k,m+1].
\tag{4.6}
\]
在 \(\vartheta\to1/2\) 的归一化下，阈值是 \(M_k>4m\)：\(m=1\Rightarrow4\)，\(m=2\Rightarrow8\)。

**Bombieri–Vinogradov 的准确形状（p.6 Theorem 2.3）。** 原文：
“The Bombieri-Vinogradov theorem ... \(EH[\vartheta]\) holds for every fixed
\(0<\vartheta<1/2\).” p.2 也明确说已知的 \(EH[\vartheta]\) 只来自 BV，且只到
\(0<\vartheta<1/2\)。因此要用 Theorem 3.8 时，总是取 \(\vartheta<1/2\)，不能把
\(\vartheta=1/2\) 当作无条件成立的输入；但只要 \(M_k>4m\) 严格，就可选
\(\vartheta\in(4m/M_k,1/2)\) 并满足 (4.6)。（若 \(M_k=4m\) 恰好等于阈值，BV 不足以推出结论。）

**Theorem 3.9（p.14）的数值下界。** 原文列出的前几条是
\[
M_{54}>4.00238,\quad
M_{5511}>6,\quad
M_{41588}>8,\quad
M_{309661}>10.
\tag{4.7}
\]
这些是关于变分问题的无条件计算结论（不假设 EH）。同一页也复述
\(M_5>2,\ M_{105}>4\) 与 \(M_k\ge\log k-C\)。

**精确算术段落（p.58）。** Polymath8b §7 明确用 signature
\[
P_\alpha(t_1,\ldots,t_k)=\sum_{a:\,s(a)=\alpha}t_1^{a_1}\cdots t_k^{a_k}
\]
作为对称多项式基（正是本文的 \(P_\lambda\)），用 Lemma 7.2 的 Beta 积分精确计算矩阵；
p.58 写：“Taking a rational approximation \(a\) to \(a_1\), we then do the quick (and exact)
arithmetic to verify that (125) holds for some constant \(C>4\).” 其中 (125) 是
\(a^{\mathsf T}M_2a-Ca^{\mathsf T}M_1a>0\)，p.56 (126)–(127) 给 \(M_1,M_2\) 的积分定义。
这说明：**有理向量 + 精确二次型比较**正是论文已有的严格证书记录格式。

### 4.3 把阈值翻译成“素数个数”

Maynard 的 Prop. 4.2 给
\[
r_k=\Bigl\lceil\frac{\theta\,\mathcal M_k}{2}\Bigr\rceil
\tag{4.8}
\]
个素数（\(\mathcal M_k\) 是 (4.1) 的全局上确界）。

- **至少 2 个素数（\(DHL[k,2]\)，Maynard/Polymath 的 \(m=1\) gap）**：
  要 \(r_k\ge2\)。在 \(\theta=1/2\) 的归一化下
  \[
  r_k\ge2\iff \frac{\mathcal M_k}{4}>1
  \iff \mathcal M_k>4.
  \]
  无条件地用 BV：必须找 \(\theta<1/2\) 使 \(\theta\mathcal M_k/2>1\)，即
  \(\theta>4/\mathcal M_k\)，可行当且仅当 \(\mathcal M_k>4\)。
  Maynard Prop. 4.3(2) 已给 \(\mathcal M_{105}>4\)，故 \(k=105\) 足以得到无穷多对素数；
  这正是原文 p.6 的 Theorem 1.3 的起点。严格 \(>\) 不可换成 \(=\)：若
  \(\mathcal M_k=4\)，则对任意 \(\theta<1/2\) 有 \(\theta\mathcal M_k/2<1\)，且
  \(r_k=\lceil1\rceil=1\)。
- **至少 3 个素数（\(DHL[k,3]\)，Maynard/Polymath 的 \(m=2\) gap）**：
  要 \(r_k\ge3\)。在 \(\theta=1/2\) 归一化下
  \[
  r_k\ge3\iff \frac{\mathcal M_k}{4}>2
  \iff \mathcal M_k>8.
  \]
  无条件地，\(\mathcal M_k>8\) 允许选 \(\theta\in(8/\mathcal M_k,1/2)\)，仍由 BV 得到 3 个素数。
  存在性：Maynard Prop. 4.3(3) 的 \(\mathcal M_k>\log k-2\log\log k-2\) 最终超过 8，
  故某个充分大的 \(k\) 足够；显式地，Polymath8b Thm. 3.9(ix) 给
  \(\mathcal M_{41588}>8\)。取任意
  \[
  \frac{4}{\mathcal M_{41588}}<\vartheta<\frac12
  \]
  （由 \(\mathcal M_{41588}>8\) 保证区间非空；BV 给 \(EH[\vartheta]\)），
  Theorem 3.8（\(m=2\)）给 \(DHL[41588,3]\)。这是两条已发表定理的直接推论；
  原文没有逐字列出这个 BV-only 推论，故在“状态”栏标为“直接推论（本笔记）”。
  原文更强的无条件 \(DHL[35410,3]\)（Theorem 3.2(ii), p.8）使用了 MPZ 型分布结果
  （Theorem 3.11 等），并不是 level \(1/2\) 单独给出的；不要把它当成 BV 的结论。
- **若“m=2”是指“至少两个素数”**：那对应 \(DHL[k,2]\)，阈值仍是
  \(\mathcal M_k>4\)（Maynard 的 \(m=1\) gap）。请勿把它和 \(DHL[k,3]\) 的 \(>8\) 混写。

### 4.4 已证 / 条件 / 待证 清单

| 命题 | 状态 | 依据 |
|---|---|---|
| Dirichlet/Beta 公式 (1.1)–(1.2) | 已证（标准积分；本文件给推导） | §1.2；Polymath8b Lemma 7.2, p.57 |
| 普通单项式 Gram 公式 (1.3)–(1.4) | 已证（直接代入 Dirichlet） | §1.3 |
| 对称单项式 Gram 公式 (2.2)–(2.3) | 已证；并用 Maynard (8.17) 做了精确数值核对 | §2；Maynard p.24 |
| 有理证书引理 3.1 | 已证（初等） | §3.1 |
| 精确整数检验 (3.5) | 已证（清分母） | §3.2 |
| 平方根自由 Cholesky/\(LDL^\mathsf T\) 与上下界 | 已证（标准；给出递推和方向） | §3.3 |
| \(\mathcal M_k>4\Rightarrow\) 至少 2 个素数 | 在 Maynard Prop. 4.2 + BV 下已证；严格 \(>4\) 是关键 | Prop. 4.2, p.5；p.6–7 |
| \(\mathcal M_k>8\Rightarrow\) 至少 3 个素数 | 同上；\(k=41588\) 由 Polymath8b Thm. 3.9(ix) 显式可取 | Prop. 4.2；Thm. 3.8, p.13；Thm. 3.9, p.14 |
| “level \(\theta=1/2\)” 本身的无条件成立 | 未证，且 BV 只给 \(\theta<1/2\)；但严格阈值使我们只需接近 \(1/2\) 的 \(\theta\) | Polymath8b p.2, p.6 |
| 为 \(\mathcal M_{105}>4\) 或 \(\mathcal M_{41588}>8\) 重新生成新证书向量 | 本文件未做（只引用已发表数值；不声称独立重算） | Maynard p.24；Polymath8b p.58 |
| 任何新的 \(M_k\) 数值下界 / 新的 prime-gap 纪录 | 未做、未声称 | 本任务范围声明 |
| 精确最优值/最优特征函数 | 未做；本文件只给下界证书格式 | — |

---

## 5. 可复现性：本文件的本地来源文件

下载到 `tmp/round17/prover/sources/`（只读参考）：

- `maynard-1311.4600v3.pdf` / `.html` / `.txt`
  - 关键页：p.5（Prop. 4.1–4.2、\(I_k,J_k^{(m)}\) 定义），p.6（Prop. 4.3、BV 推出至少 2 素数），
    p.7（(4.5) 和 \(k\ge Cm^2e^{4m}\)），p.23–24（Lemma 8.3、\((8.15)\)–\((8.17)\)、
    有理逼近 + exact arithmetic 的说明）。
- `polymath8b-1407.4897v4.pdf` / `.html` / `.txt`
  - 关键页：p.6（Theorem 2.3：BV 给 \(EH[\vartheta]\) for \(0<\vartheta<1/2\)），
    p.8（\(DHL[k,m+1]\) 定义、Claim 3.1），p.13（(31)–(33)、Theorem 3.8），
    p.14（Theorem 3.9 的数值下界），p.56–58（\(M_1,M_2\)、精确算术证书、
    signature 基 \(P_\alpha\)、Lemma 7.2）。

复算本文件中的两个校验（\(k=2\) 和 Maynard 的 \(k=5\) 精确比值）只需用 (2.2)–(2.3) 对轨道作
整数/分数求和；其中 \(k=5\) 的系数向量在 (2.7)，结果是 (2.8)–(2.9)。

---

## 6. 引用清单（一手文本）

1. **James Maynard**, *Small gaps between primes*, arXiv:1311.4600v3 (v1: 2013-11-19; v3: 2019-10-28),
   25 pp.
   - Abstract / 版本信息：<https://arxiv.org/abs/1311.4600>
   - HTML：<https://arxiv.org/html/1311.4600v3>
   - 本文件引用的具体位置：
     - p.2：level of distribution 定义 (1.3)；BV 给每个 \(\theta<1/2\)。
     - p.5：Prop. 4.1（\(I_k,J_k^{(m)}\) 与 \(S_1,S_2\)）；Prop. 4.2（\(M_k\) 与
       \(r_k=\lceil\theta M_k/2\rceil\)）。
     - p.6：Prop. 4.3（\(M_5>2,\ M_{105}>4,\ M_k>\log k-2\log\log k-2\)）；
       \(k=105\) 推出至少两个素数（Theorem 1.3 的推导）。
     - p.7：式 (4.5) 与 \(k\ge Cm^2e^{4m}\)。
     - p.23–24：Lemma 8.3（广义特征值最大化）、(8.15)（\(\lambda\approx4.0020697>4\)）、
       (8.16)–(8.17)（\(M_5\ge1417255/708216>2\)）、
       “rational approximation ... exact arithmetic”的说明。
2. **D. H. J. Polymath**, *Variants of the Selberg sieve, and bounded intervals containing many primes*,
   arXiv:1407.4897v4 (2014-07-18; v4: 2014-12-22), 80 pp.; Res. Math. Sci. 1:12 (2014).
   - Abstract / 版本信息：<https://arxiv.org/abs/1407.4897>
   - HTML：<https://arxiv.org/html/1407.4897v4>
   - 本文件引用的具体位置：
     - p.2：已知 \(EH[\vartheta]\) 只由 BV 给到 \(0<\vartheta<1/2\)。
     - p.6：Claim 2.2（\(EH[\vartheta]\) 的定义）；Theorem 2.3（BV）。
     - p.8：Claim 3.1（\(DHL[k,j]\)）；Theorem 3.2（无条件结果，其中 (ii) \(DHL[35410,3]\)
       用了更强分布结果）。
     - p.13：式 (31)–(33)（\(I,J_i,M_k\)）；Theorem 3.8（若 \(EH[\vartheta]\) 且
       \(M_k>2m/\vartheta\)，则 \(DHL[k,m+1]\)）。
     - p.14：Theorem 3.9（\(M_{54}>4.00238,\ M_{5511}>6,\ M_{41588}>8,\ M_{309661}>10\)），
       以及 \(M_5>2,M_{105}>4\) 的复述。
     - p.56–58：\(M_1,M_2\) 定义 (125)–(127)、广义特征值说明、精确算术证书段落；
       p.57 Lemma 7.2（Beta/Dirichlet 积分）；p.58 的 signature 基 \(P_\alpha\) 与
       “rational approximation ... exact arithmetic”。

（页码是上述 arXiv PDF 的页脚页码；HTML 没有固定页码，故引用 PDF 页码。）

---

## 7. 给主代理的一句话使用说明

若要生成一条**新的**严格下界证书：先固定 \(k\) 和基（例如 \(P_\lambda\) 或 (2.4) 的
\(b_{(a,\alpha)}\)），用 (2.2)–(2.3)/(2.5) 精确构造 \(A,B\)，用浮点广义特征向量只做候选 \(c\)，
然后用 (3.5) 精确检查
\[
c^TAc>0,\qquad
c^{\mathsf T}(B-\lambda A)c>0
\]
（或直接对目标 \(T\) 检查 \(k\,c^TBc-T\,c^TAc>0\)）。一旦通过，就严格得到
\(\mathcal M_k\ge M_k(F_c)>T\)；再按 §4 的阈值表把 \(T\) 翻译成素数个数即可。若只做
\(M_k>4\) 的“至少两个素数”，记得 \(T=4\)；若做 \(DHL[k,3]\)（至少三个），需要 \(T=8\)。
