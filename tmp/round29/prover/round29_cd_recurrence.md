# Round 29 prover：补出 Stadlmann §5.2 的 \(C_{m,i}/D_{m,i}\)：\(b=0\)、显式闭式与 \(T_{b,s}\)/B-cap 约定

- 一手源：Julia Stadlmann, *Bounded gaps between primes*, arXiv:2608.31126v1 (preprint, 34 pp)，
  §5.2 pp.31–33；TeX 源在
  `tmp/round27/prover/sources/stadlmann-src/Bounded_Gaps_2.0.tex`（行 1782–1834）。
- 本文件只写 `tmp/round29/prover/`；不改 `docs/`。
- **地位声明**：§2–§4 的公式是从定义（积分）直接推得的**恒等式**，并由
  `verify_cd_formula.py` 在小 \(k\)、精确有理数下对直接 SymPy 积分核验（输出在
  `verify_cd_formula_output.txt`）。它们**不是** arXiv 原文印出的公式；原文的
  \(b=0\) 和 \(D\) 的递推只写了 “Similarly…”。
- §5 的 \(T_{b,s}\)/B-cap 取向为最终支撑的 proof-consistent 约定；原文 p.33 的下标
  有矛盾，需作者确认处已标出。
- 本文件不涉及最终 \(k=49\) 的数值证书，也不重证 §3 的分布估计。

---

## 0. 结果速览

对
\[
T_s(k)=\{t\in[0,\delta]^k:|t|\le1\},\qquad
T_b(k)=\{t\in[\delta,1]^k:|t|\le1\},
\]
记
\[
F_s(k,a,b;\delta)=\int_{T_s(k)}t^a(1-|t|)^bdt
=\sum_{i=0}^{k+|a|+b}C_{m,i}(k,a,b)\delta^i,
\]
\[
F_b(k,a,b;\delta)=\int_{T_b(k)}t^a(1-|t|)^bdt
=\sum_iD_{m,i}(k,a,b)\delta^i,
\qquad m=\lfloor1/\delta\rfloor .
\]
本轮得到**完整、可直接编码的闭式**（对所有 \(b\ge0\)，包括 \(b=0\)）：
\[
\boxed{\begin{aligned}
F_s(k,a,b;\delta)
&=\sum_{\substack{J\subseteq[k]\\|J|\le m}}(-1)^{|J|}
  \sum_{\substack{0\le\beta_i\le a_i\\ i\in J}}
  \Bigl[\prod_{i\in J}\binom{a_i}{\beta_i}\Bigr]
  \delta^{\sum_{i\in J}(a_i-\beta_i)}
  \frac{\bigl(\prod_{i\in J}\beta_i!\bigr)\bigl(\prod_{i\notin J}a_i!\bigr)b!}
       {(P_J(\beta)+b+k)!}\\
&\hspace{28mm}\times(1-|J|\delta)^{P_J(\beta)+b+k},
\end{aligned}}
\tag{0.1}
\]
其中
\[
P_J(\beta):=\sum_{i\in J}\beta_i+\sum_{i\notin J}a_i=|a|-\sum_{i\in J}(a_i-\beta_i).
\]
对 \(k\le m\)（即 \(k\delta\le1\)），
\[
\boxed{\ 
F_b(k,a,b;\delta)
=\sum_{0\le\beta_i\le a_i}\Bigl[\prod_{i=1}^k\binom{a_i}{\beta_i}\Bigr]
\delta^{|a|-|\beta|}
\frac{\beta!\,b!}{(|\beta|+b+k)!}
(1-k\delta)^{|\beta|+b+k};\ }
\tag{0.2}
\]
对 \(k>m\)，\(T_b(k)=\varnothing\)，约定 \(F_b=0\) 且 \(D_{m,i}=0\)。
把 (0.1)/(0.2) 展开成 \(\delta\) 的多项式，便给出所有 \(C_{m,i},D_{m,i}\) 的显式
求和式（见 §3 的 (3.2)/(3.4)）。这补上了 \(b=0\) 的递推，并且完全绕开了
原文未写出的 \(D\) 递推。

---

## 1. 约定

### 1.1 \(T_{b,s}\)、active 组和 B-cap

最终 hybrid support（Definition 1, p.3）的分块是：对 \(t\in T_k\)，记
\[
I(t)=\{i:t_i>\delta\},\quad m=|I(t)|,
\]
它给出 active（large）坐标和 inactive（small）坐标。写
\[
t_{\text{active},i}=\delta+u_i\quad(u_i\ge0),\qquad
t_{\text{small},j}\in[0,\delta].
\]
于是 Definition 1 的 B-cap 是
\[
\sum_{i\in I(t)}t_i\le B_{m,\text{index}}
\iff
\sum_{i\in I(t)}u_i\le B_{m,\text{index}}-m\delta.
\tag{1.1}
\]
**约定（proof-consistent，必须固定）：B-cap 属于 active 的 \(u\)-组，不属于 small 的
\(v\)-组。** 这与 Definition 1 在 \(t_i=\delta+u_i\) 下逐字一致，也是最终
\(c_1=c_2=0\) 路线中使用的支撑。下文所有 mixed-block 公式采用此约定。

原文 p.33 写
\[
T_{b,s}(k)=\{u\in[\delta,1]^r,\ v\in[0,\delta]^s:
 |u|+|v|<A,\ \boxed{v_1+\cdots+v_r<D}\}
\tag{1.2}
\]
却只有 \(s\) 个 \(v_j\)（\(r\) 个 \(u_i\)）；同页下面的积分式用
\(v_1+\cdots+v_s<D\)。这至少是一个 \(r/s\) 下标错误。更重要的是，按 (1.1) 最终
B-cap 应放在 \(u\)-组，即自然修补为
\[
\boxed{\quad |u|=\sum_{i=1}^r u_i<D\quad}
\tag{1.3}
\]
（若作者的原 \(T_{b,s}\) 里 \(v\) 才是活跃组，则需整体重命名；但 Definition 1
下不能把 active cap 放到 small 组）。这一点需要向作者确认；对我们最终
\(c_1=c_2=0\) 的支撑，采用 (1.3) 是唯一与 Definition 1 相符的取向。
本报告后续只把它作为**约定**，并把“不采用 (1.3)”列为需确认项。

### 1.2 区域

\[
T_s(k)=\{t_i\in[0,\delta]\ \forall i,\ |t|\le1\},\qquad
T_b(k)=\{t_i\in[\delta,1]\ \forall i,\ |t|\le1\}.
\]
在 \(T_s(k)\) 中 \(t_i\le\delta\)；在 \(T_b(k)\) 中 \(t_i\ge\delta\)。
\(m=\lfloor1/\delta\rfloor\) 与 \(1/\delta\notin\mathbb Z\)（最终 \(\delta=7/250\Rightarrow m=35\)）
无边界歧义。

### 1.3 与旧 \(b>0\) 变换的衔接

原文 p.32 已给（\(b>0\)）
\[
F_s(k,a,b;\delta)
=\sum_{\ell=0}^{m}\sum_{j=0}^{k+|a|}
C_{\ell,j}(k,a,0)\delta^j
\int_{\max\{0,(1-\delta(\ell+1))^b\}}^{(1-\delta\ell)^b}
(1-y^{1/b})^{k+|a|-j}dy.
\tag{1.4}
\]
不能把 \(b=0\) 直接代入 (1.4)（其中 \(y^{1/b}\) 退化）；因此下面从定义用
box inclusion-exclusion 给出同时覆盖 \(b=0\) 与 \(b>0\) 的闭式。
把 (1.4) 中的 \(C_{\ell,j}(k,a,0)\) 用 (0.1) 的 \(b=0\) 特例代入，应恰好等于
(0.1) 的一般 \(b\)。这是下面数值核验的一部分（k=1,2 多组 \((a,b)\) 通过）。
因此本报告不是另起一套公式，而是给原文 \(b>0\) 变换提供一个 **\(b=0\) 的闭式基座**，
同时给出 \(\delta\)-系数的直接求和。

---

## 2. 从定义推导 (0.1)：\(T_s(k)\)

用一维 box inclusion-exclusion
\[
{\bf1}_{0\le t_i\le\delta}={\bf1}_{t_i\ge0}-{\bf1}_{t_i\ge\delta}
\quad\Longrightarrow\quad
\prod_i{\bf1}_{[0,\delta]}(t_i)
=\sum_{J\subseteq[k]}(-1)^{|J|}
{\bf1}\{t_i\ge\delta\ (i\in J),\ t_i\ge0\ (i\notin J)\}.
\]
对固定 \(J\)，令 \(t_i=\delta+u_i\)（\(i\in J\)）、\(t_i=u_i\)（\(i\notin J\)）。于是
\[
|t|=|J|\delta+|u|,\qquad |u|\le1-|J|\delta.
\]
若 \(|J|\delta>1\)，这个区域为空；在 \(m=\lfloor1/\delta\rfloor\) 的区间内
\(\delta\ge1/(m+1)\)，故只有 \(|J|\le m\) 有贡献。对 \(i\in J\) 展开
\[
(\delta+u_i)^{a_i}
=\sum_{\beta_i=0}^{a_i}\binom{a_i}{\beta_i}\delta^{a_i-\beta_i}u_i^{\beta_i}.
\]
因此
\[
F_s(k,a,b;\delta)
=\sum_{\substack{J\subseteq[k]\\ |J|\le m}}(-1)^{|J|}
\sum_{0\le\beta_i\le a_i\ (i\in J)}
\Bigl[\prod_{i\in J}\binom{a_i}{\beta_i}\Bigr]
\delta^{\sum_{i\in J}(a_i-\beta_i)}
\int_{\substack{u_i\ge0\\|u|\le S_J}}u^{p_J}\,(S_J-|u|)^b\,du,
\tag{2.1}
\]
\[
S_J=1-|J|\delta,\qquad
(p_J)_i=\begin{cases}\beta_i,&i\in J,\\ a_i,&i\notin J.\end{cases}
\]
Dirichlet 公式（\(k\) 个非负变量的单纯形，松弛变量指数 \(b\)）给
\[
\int_{\substack{u_i\ge0\\|u|\le S}}u^{p}(S-|u|)^b\,du
=\frac{p!\,b!}{(|p|+b+k)!}S^{|p|+b+k}\qquad(S\ge0).
\tag{2.2}
\]
把 \(|p_J|=P_J(\beta)\)、\(p_J!=\prod_{i\in J}\beta_i!\prod_{i\notin J}a_i!\)、
\(S_J=1-|J|\delta\) 代入即得 (0.1). 对于 \(S_J=0\)（边界）且指数为正，值按0取。
\(\square\)

**关键点**：这里没有积分次序/上界歧义；inclusion-exclusion 逐点成立，且
\(b=0\) 与 \(b>0\) 同一公式。原文 \(b>0\) 变换 (1.4) 不是必需，但和 (0.1) 相容
（数值核验见 §6）。

---

## 3. 显式系数 \(C_{m,i},D_{m,i}\)（可直接编码）

### 3.1 \(C_{m,i}\)

把 (0.1) 中的二项式 \((1-|J|\delta)^{P_J(\beta)+b+k}\) 展开：
\[
C_{m,i}(k,a,b)=
\sum_{\substack{J\subseteq[k]\\|J|\le m}}(-1)^{|J|}
\sum_{\substack{0\le\beta_j\le a_j\\ j\in J}}
\Bigl[\prod_{j\in J}\binom{a_j}{\beta_j}\Bigr]
\frac{\bigl(\prod_{j\in J}\beta_j!\bigr)
      \bigl(\prod_{j\notin J}a_j!\bigr)b!}
     {(P_J(\beta)+b+k)!}
\binom{P_J(\beta)+b+k}{r_J}(-|J|)^{r_J},
\tag{3.1}
\]
其中
\[
r_J:=i-\sum_{j\in J}(a_j-\beta_j),
\tag{3.2}
\]
并约定 \(r_J\notin\{0,\dots,P_J(\beta)+b+k\}\) 时该二项式系数为0。
这里 \(i=0,\dots,k+|a|+b\)。此式在 \(b=0\) 时就是原文省略的 \(C(k,a,0)\)；
对所有 \(b\ge0\) 同时成立（所以也可替代 (1.4)）。
对 \(\delta\) 的具体值，如 \(m=35\)，只用到 \(|J|\le35\)。 
若 \(|J|\delta=1\) 的边界且 \(P_J+b+k>0\)，对应项 \((1-|J|\delta)^{...}=0\)；
公式仍一致。

**可编码常数**：对最终 \(\delta=7/250\Rightarrow m=35\)，\(k\le49\)，\(a_i\) 只在
\(\mathcal B_D\) 乘积展开中出现（总次数 ≤2D）。每个 \((k,a,b)\) 的和是有限的：
\(|J|\le35\)，\(\beta_i\le a_i\)；没有无限和/没有浮点。

### 3.2 \(D_{m,i}\)

在 \(T_b(k)\) 中令 \(t_i=\delta+u_i\)，则
\[
u_i\ge0,\qquad |u|\le1-k\delta=:S_k.
\]
（\(T_b(k)\neq\varnothing\) 需 \(S_k\ge0\)，即 \(k\le m\)；若 \(k>m\) 则
\(D_{m,i}=0\)）。展开 \((\delta+u_i)^{a_i}\) 得
\[
F_b(k,a,b;\delta)
=\sum_{0\le\beta_i\le a_i}
\Bigl[\prod_{i=1}^k\binom{a_i}{\beta_i}\Bigr]
\delta^{|a|-|\beta|}
\int_{\substack{u_i\ge0\\|u|\le S_k}}u^\beta(S_k-|u|)^b\,du.
\]
再用 (2.2)：
\[
D_{m,i}(k,a,b)=
\sum_{0\le\beta_i\le a_i}
\Bigl[\prod_{i=1}^k\binom{a_i}{\beta_i}\Bigr]
\frac{\beta!\,b!}{(|\beta|+b+k)!}
\binom{|\beta|+b+k}{s_\beta}(-k)^{s_\beta},
\tag{3.3}
\]
其中
\[
s_\beta:=i-(|a|-|\beta|),
\qquad
0\le s_\beta\le|\beta|+b+k,
\tag{3.4}
\]
否则该项为0。若 \(k>m\)，直接置0。
这即 \(D\) 的显式“递推/闭式”；无需原文未写的 \(D\) 递推。且 \(b=0\) 与 \(b>0\)
同一公式（原文只说“similarly”）。 

---

## 4. 与原文公式的关系和可直接用的算法

### 4.1 为什么不需要“k→k−1”的缺失递推

(0.1)–(0.2) 直接给出每个 \(C_{m,i},D_{m,i}\) 的有限闭式。原文 §5.2 的
\(C(k,a,b)\leftarrow C(k,a,0)\) 变换（(1.4)）只是另一种计算路径；其 \(b=0\) 的
\(k\to k-1\) 递推虽然没写出，但不再必要。**因此“原文缺失的 \(b=0\) 转移”可被
(0.1)/(3.1) 绕过。** 这对小 \(k\) 可实现性最直接：对任意 \((k,a,b,m)\) 用有限和
直接算 \(F_s\) 的系数；不需要猜作者的递推。

### 4.2 算法伪代码

```text
C(k,a,b,m):
  out[0..k+|a|+b] = 0
  for J subset of {0,...,k-1}, |J| <= m:
    for beta_j in 0..a_j for j in J:
       P = sum_{i in J} beta_i + sum_{i not in J} a_i
       coeff = (-1)^|J| * prod_{j in J} C(a_j,beta_j)
              * (prod_{j in J} beta_j!) * (prod_{j not in J} a_j!) * b!
              / (P+b+k)!
       for r=0..P+b+k:
          i = sum_{j in J}(a_j-beta_j) + r
          out[i] += coeff * C(P+b+k,r) * (-|J|)^r
  return out
```

`D(k,a,b,m)` 同理由 (3.3)，仅需 \(k\le m\) 否则全零。
注意 \(m=\lfloor1/\delta\rfloor\) 控制 \(J\) 的截断；最终 \(m=35\)。
\(F_s/F_b\) 的系数 \(C/D\) 只需做有限整数/有理数加法、组合数与阶乘，无浮点。

### 4.3 与原文 \(b>0\) 变换的等式核对

由 (0.1) 取 \(b=0\) 得 \(C_{\ell,j}(k,a,0)\)，代入原文 (1.4) 得一般 \(b\) 的
\(F_s(k,a,b)\)。等价性可由 beta 积分直接证明；数值上我们对多组小 \(k\) 用
SymPy 做独立积分，见 §6，全部 PASS。因此 (0.1) 与原文没有冲突。

---

## 5. \(T_{b,s}\) 的修正和 B-caps 约定（需作者确认处）

- **原文 p.33 的式子**：
  \(T_{b,s}(k)=\{(u_1,\dots,u_r,v_1,\dots,v_s)\in[\delta,1]^r\times[0,\delta]^s:
  \sum u+\sum v<A,\ v_1+\cdots+v_r<D\}\)；
  只有 \(s\) 个 \(v_j\)，但第二式用到 \(v_r\)。同页积分公式使用的是
  \(v_1+\cdots+v_s<D\)。这至少是一个 \(r/s\) 下标错误。
- **与最终支撑一致的取向**：Definition 1 的 cap 是
  \(\sum_{i\in I(t)}t_i\le B_{m,|I(t)|}\)，而 \(I(t)\) 是**大/active**坐标
  （\(t_i>\delta\)）。写 \(t_i=\delta+u_i\)（\(i\in I\)），就是 (1.1) 的
  \(|u|\le B_{m,|I|}-m\delta\)。所以若有 \(T_{b,s}\) 的 cap 参数 \(D\)，它应作用于
  \(u\) 组（large），不是 small 的 \(v\) 组：
  \[
  \boxed{\quad |u|\le D.\quad}
  \tag{5.1}
  \]
  这是 proof-consistent 的自然修补。若作者本意把 \(D\) 放在 \(v\) 组（如
  同页某些公式所示），或 \(T_{b,s}\) 的变量命名与 Definition 1 相反，需要作者确认；
  在本报告中所有与最终 \(T_k\) 的连接一律用 (5.1)。
- **B-cap 数值**：最终 \(m\delta=0.028m\)，故阈值
  \(B_{1,m}-m\delta\)：\(m=1,2\): \(0.15-0.028m\ge0.094,0.056\)；
  \(m=3,\dots,6\): \(0.17-0.028m>0\)（m=6 时为0.002）。超过 \(m=6\) 时
  \(0.17-m\delta<0\)，该 active 数无可行点——这与 Round28 的
  \(|I(t)|\le6\) 一致（可以从 (5.1) 直接看出）。
- 若采用错误的 cap 取向（放在 small 组），最终 active 区域会不同，所以这不是
  仅改符号的笔误；必须按 Definition 1 的 (5.1)。

---

## 6. 小 \(k\) 精确验证（已跑）

脚本：`tmp/round29/prover/verify_cd_formula.py`；输出：
`verify_cd_formula_output.txt`。使用 \(\delta=1/10,m=10\)，以及一个
**总和约束真正生效**的 \(\delta=3/5,m=1\) 检查；所有等式均为精确有理数/
SymPy 符号积分。

验证内容与结果：

1. **(0.1)/(3.1) 对 \(F_s\) 的系数和值**：对
   \(k=1,2\)，\((a,b)=(0,0),((1,0),0),((0,0),1),((1,0),1)\) 等，由 (3.1) 算出的
   \(F_s\) 多项式在 \(\delta=1/10\) 的值与直接 SymPy 积分一致：
   - \(F_s(1,(0),2)=271/3000\)；
   - \(F_s(2,(0,0),1)=9/1000\)；
   - \(F_s(2,(1,0),1)=53/120000\)；等。
2. **总和约束生效的 \(k=2,\delta=3/5,m=1\)**：
   \(F_s(2,(0,0),0)=17/50\)，\(F_s(2,(1,0),0)=73/750\)，
   \(F_s(2,(0,0),1)=109/750\)，与直接分段积分一致（PASS）。这同时验证了
   inclusion-exclusion 截断 \(|J|\le m\) 的必要性。
3. **(0.2)/(3.3) 对 \(F_b\)**：\(\delta=1/10\)、\(k=1,2\) 的多组 \((a,b)\)
   与直接 SymPy 积分一致（如 \(F_b(1,(0),1)=81/200\)，
   \(F_b(2,(0,0),1)=32/375\)）。
4. **原文 \(b>0\) 变换 (1.4) 与 (0.1) 的相容性**：
   对 \((k,a,b)=(1,(0),2),(2,(0,0),1),(2,(1,0),1)\)，用每个 \(\ell\) 的
   \(C_{\ell,j}(k,a,0)\) 代入 (1.4) 并对 \(y\) 分段精确积分，得到
   \(271/3000,9/1000,53/120000\)，与 (0.1) 一致（PASS）。

这些是**小 \(k\) 的精确恒等式核验**，不是 k=49 数值；它们不出现在文献中，
是本轮补出的公式的证据。

---

## 7. 已推得 / 需作者确认 / 未完成

**已严格推得（本文件+脚本可核对）**

- (0.1) 的 \(F_s\) 闭式：由 box inclusion-exclusion + Dirichlet (2.2) 严格推得；
  覆盖 \(b=0\) 与所有 \(b>0\)，并给出 \(C_{m,i}\) 的 (3.1)/(3.2)。
- (0.2)/(3.3) 的 \(D_{m,i}\) 闭式：由 \(t_i=\delta+u_i\) 平移 + Dirichlet 推得；
  \(k>m\) 时 \(F_b=D=0\)（因 \(T_b(k)=\varnothing\)）。
- \(B\)-cap 在 active 的 \(u\)-组时的移位公式 (1.1)，以及
  \(B_{1,m}-m\delta\) 的可行条件（最终给 \(|I|\le6\)）。
- 上述小 \(k\) 数值核验（精确有理数）。

**需作者确认的约定**

- p.33 的 \(T_{b,s}\) 第二约束究竟应作用在 \(u\) 组（最终支撑所需）还是 \(v\) 组；
  本报告采用 \(u\) 组的 proof-consistent 修补，并标明若原文另有约定，所有
  涉及 mixed block 的公式需整体重命名/重算。
- 原文没有印出 \(b=0\) 的递推/\(D\) 的递推；我们给出的闭式是否与作者实现中的
  系数归一化完全一致（应一致，因定义相同）。若作者代码有额外的零测度端点约定，
  需核对。

**未完成**

- 仅验证小 k；未实现 k=49 的矩阵。没有新的 \(H_1\) 数值证书。
- (0.1)/(3.1) 的求和成本仍随 \(|J|\) 与 \(\beta\) 的组合增长；本报告不把它
  宣称为对 k=49 的可行算法，只补全了局部递推/闭式。可行性仍需 Round28 的
  状态空间压缩/外部工具讨论。

---

## 8. 引用位置

- Stadlmann, arXiv:2608.31126v1：
  - §5.2 pp.31–33：\(T_s(k),T_b(k)\) 定义（p.32），\(C_{m,i},D_{m,i}\)
    的 δ-多项式（p.32），原文 \(b>0\) 变换（p.32，\(s\) 变量公式），
    \(T_{b,s}\) 的 p.33 公式（有 \(r/s\) 下标问题）。
  - Definition 1 p.3 和 p.34 的最终参数用于 §1/§5 的 B-cap 约定。
- 本地 TeX 源：`tmp/round27/prover/sources/stadlmann-src/Bounded_Gaps_2.0.tex`
  行 1782–1834；本文件相关行 1793–1834。
- 本报告脚本：`tmp/round29/prover/verify_cd_formula.py`（依赖 SymPy）及输出。
