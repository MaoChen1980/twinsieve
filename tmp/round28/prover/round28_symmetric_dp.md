# Round 28 prover：Stadlmann §5.2 的对称压缩递推、状态计数更正与 \(k=49\) 可行性

- 一手源：Stadlmann, arXiv:2608.31126v1（预印本，34 pp），§5.2 pp.31–33；TeX 源在
  `tmp/round27/prover/sources/stadlmann-src/Bounded_Gaps_2.0.tex`（行 1782–1834）。
- 前一轮本文件：`tmp/round27/prover/hybrid_M2_formulas.md`、`state_space_counts.py`。
- 本文件只写 `tmp/round28/prover/`；不改 `docs/`。
- **已核对/待证区分**：§1 的 active-count 界、§4 的计数都是精确组合计算（脚本
  `state_space_counts_v2.py`）；§2 的递推只重写原文有明确公式的变换，并明确指出
  原文缺失的转移；§5 是可行性判断，不是定理。没有实现 k=49 DP，也没有新数值证书。

---

## 0. 结论摘要

1. **最终参数下 active-set 可截断到 \(|I(t)|\le6\)。** 因为若 \(m\ge3\)，
   \(m\delta<\sum_{i\in I(t)}t_i\le B_{1,m}=0.17\)，故
   \(m<0.17/0.028=6.071\ldots\)，所以 \(m\le6\)（\(m=1,2\) 的 cap 是 0.15，不受此更强限制）。
   这把无对称枚举的 active 子集数从 \(2^{49}=5.63\times10^{14}\) 降到
   \(\sum_{m=0}^6\binom{49}{m}=16\,122\,226\)；对称化后的 M1 外层 (active 个数, IE mask 个数)
   类型从 1275 降到 **329**，paired-\(J\) 的 active-membership 类型（共享 active 数 \(r\) 与
   两个外层 flag）降到 **25**。这是本轮找到的**唯一无条件的结构性缩减**。

2. **但 §5.2 的系数递推仍很大。** Round27 的 \((\lambda,b)\) 计数只算固定 \(k=49\)，
   若按 §5.2 的 \(k\to k-1\) 递推做完整 memoization，则状态应累计 \(k=0,\dots,49\)：
   \[
   \begin{array}{c|ccc}
   &D=19&D=21&D=27\\\hline
   \sum_{k=0}^{49}\#\{(\lambda,b):\ell(\lambda)\le k,|\lambda|+b\le2D\}
   &31\,685\,293&69\,335\,340&594\,311\,704
   \end{array}
   \]
   (D=19/21 对应论文两个自相矛盾的口径 \(B_{19}\) vs degree≤21。)
   若再把 §5.2 的 δ-多项式系数 \(i\) 和 \(m=0,\dots,35\) 显式存入表，
   \(D=19/21\) 时约 \(6.82\times10^{10}\) / \(1.59\times10^{11}\) 个有理数
   （Round27 的 \(2.26\times10^9/5.26\times10^9\) 只算了固定 \(k=49\)）。
   这是巨大的，但**不是逻辑不可能**；作者 p.2 说 degree≤21 的矩阵计算“can still take days”。

3. **没有找到把 §5.2 的完整状态再降到可轻松负担的新恒等式。** 可做的实质压缩是：
   (i) 用对称性把指数向量 \(\alpha\) 换成分区 \(\lambda\)（Round27 已计）；
   (ii) 对最终参数利用 active count≤6 和 \(T_b(k)=0\) for \(k>35\) 截断外层；
   (iii) 不照搬 §5.2 的 δ-多项式 \(C,D\) 递推，而用 §3 的**固定 δ 直接核**
   （Round26 的 closed-form \(\Phi\)）计算所需积分；这有望消掉 \(k\)-累计维度与
   \(i\)-系数维度，但需要对分拆着色（把 \(\lambda\) 分配到 active/shift/unshift 三组）再做
   一个压缩 DP；本报告给出公式与状态定义，但没有完成这个实现，故只算**候选压缩**。
   无新的、已证明足以 affordable 的压缩。

4. **外部工具/资源不可避免**：需要（a）作者承诺但 v1 未附的代码；或（b）自行用
   C++/GMP/FLINT 实现；单靠 Python `Fraction` 的完整表不可行。需要 64+ GB 级内存
   或多模/CRT 的流式实现，并把 \(i\)-方向用 FFT/多点求值加速。纯符号积分器
   （Mathematica 风格）不能用于 49 维。

---

## 1. active-set 截断的精确证明与组合计数

最终参数（p.34）：\(\delta=7/250=0.028\), \(B_{1,1}=B_{1,2}=3/20=0.15\),
\(B_{1,m}=17/100=0.17\ (m\ge3)\)，总区间 \([0,521/2000)=[0,0.2605)\)。
对 \(t\in T_{49}\)，令 \(I(t)=\{i:t_i>\delta\}\)，\(m=|I(t)|\)。若 \(m\ge3\)，则
\[
m\delta<\sum_{i\in I(t)}t_i\le B_{1,m}=0.17
\quad\Longrightarrow\quad
m<0.17/0.028=6.0714\ldots,
\]
故 \(m\le6\)。对 \(m=1,2\) 只有 \(B=0.15\) 约束，单独检查亦相容：
\(m\delta<0.15\) 对 \(1,2\) 均成立。总区间也给出 \(m<0.2605/0.028=9.30\)，
但 cap 给出的 6 更强。因此
\[
\max_{t\in T_{49}}|I(t)|\le6.
\tag{1.1}
\]
注意这里利用的是最终参数与 \(0.17/0.028\) 的数值；不是一般 \(\delta,B\) 的定理。

**外层组合计数（精确整数）：**

- 无对称 active sets：\(\sum_{m=0}^6\binom{49}{m}=16\,122\,226\)（vs \(2^{49}=562\,949\,953\,421\,312\)）。
- 无对称的 active+inclusion-exclusion 项：
  \(\sum_{m=0}^6\binom{49}{m}2^{49-m}=165\,480\,264\,708\,101\,505\,024\)
  （vs \(3^{49}\approx2.393\times10^{23}\)）。
- 利用 \(S_k\) 对称性，M1 的 (m,s) 类型（active 大小 \(m\le6\) 与 IE mask 大小
  \(s\le49-m\)）数
  \[
  \sum_{m=0}^6(49-m+1)=329
  \quad(\text{无截断为 }1275).
  \]
- paired \(J\)：共享 base 的 active 数 \(r\)，两个外层标志 \(u,v\in\{0,1\}\)，
  \(r+u,r+v\le6\)。允许的 \((r,u,v)\) 个数
  \[
  \sum_{\substack{0\le r\le49,\ u,v\in\{0,1\}\\r+u\le6,\ r+v\le6}}1=25
  \quad(\text{无截断为 }196).
  \]
- 大坐标 block \(T_b(k)=\{t_i\in[\delta,1],\sum t_i\le1\}\) 在 \(k\delta>1\) 时为空。
  因此 \(D\)-表只需 \(k\le\lfloor1/\delta\rfloor=35\) 才可能非零；最终 cap 还使
  实际进入 \(T\) 的 large 组 \(r\le6\)。若只计 \((\lambda,b)\) 状态：
  \[
  \#\{(\lambda,b):\ell(\lambda)\le k,\ |\lambda|+b\le2D\}
  \]
  \(k=0..35\) 时为 20,690,398（D19）/44,813,352（D21）；
  \(k=0..6\) 时为 385,084（D19）/639,743（D21）。但小坐标 \(C\)-表仍要 \(s=0..49\)。

> 计数脚本 `state_space_counts_v2.py` 已跑并保存 `state_space_counts_v2_output.txt`。
> 这些只是外层类型/状态数量，不是数值积分成本。

---

## 2. §5.2 的精确状态对象与可写出的转移

### 2.1 状态

Stadlmann §5.2（p.32）定义
\[
T_s(k)=\{t\in[0,\delta]^k:|t|\le1\},\qquad
T_b(k)=\{t\in[\delta,1]^k:|t|\le1\}.
\]
对多重指标 \(\alpha\in\mathbb Z_{\ge0}^k\)，令
\[
F_s(k,\alpha,b;\delta)
=\int_{T_s(k)}t^\alpha(1-|t|)^b\,dt
=\sum_{i=0}^{k+|\alpha|+b}C_{m,i}(k,\alpha,b)\delta^i
\quad(m=\lfloor1/\delta\rfloor),
\tag{2.1}
\]
\[
F_b(k,\alpha,b;\delta)
=\int_{T_b(k)}t^\alpha(1-|t|)^b\,dt
=\sum_i D_{m,i}(k,\alpha,b)\delta^i .
\tag{2.2}
\]
一个压缩后的状态是
\[
\boxed{\ (k,\lambda,b,m,i)\quad\text{或}\quad(k,\lambda,b,m,i,D),\qquad
\lambda=\operatorname{sort}(\alpha),\ |\lambda|=\sum\alpha_j\ }
\tag{2.3}
\]
（\(C\) 对 \(T_s\)，\(D\) 对 \(T_b\)）。对称化后系数只依赖 \(\lambda\)，不依赖排列；
\(\delta=0.028\Rightarrow1/\delta=250/7=35.714\notin\mathbb Z\)，\(m=35\) 无边界歧义。

### 2.2 原文给出的 \(b>0\) 转移（可直接实现）

对 \(b\in\mathbb Z_{>0}\)，把 \((1-|t|)^b\) 写成 \(\int_0^{(1-|t|)^b}dy\)，令
\(t_i=(1-y^{1/b})u_i\)，并设 \(\alpha=(a_1,\dots,a_k)\)。对
\(\ell=\lfloor(1-y^{1/b})/\delta\rfloor\in\{0,\dots,m\}\)，有
\(y\in[\max\{0,(1-\delta(\ell+1))^b\},(1-\delta\ell)^b]\)。原文得到（p.32，变量名 \(s=y\)）
\[
F_s(k,\alpha,b;\delta)
=\sum_{\ell=0}^{m}\sum_{j=0}^{k+|\alpha|}
 C_{\ell,j}(k,\alpha,0)\delta^j
\int_{\max\{0,(1-\delta(\ell+1))^b\}}^{(1-\delta\ell)^b}
(1-y^{1/b})^{k+|\alpha|-j}\,dy .
\tag{2.4}
\]
（原文求和到 \(j=k+|\alpha|+b\)；\(b=0\) 时 \(C_{\ell,j}=0\) 对 \(j>k+|\alpha|\)，故可截到 \(k+|\alpha|\)。）
每个一维积分是 δ 的多项式：令 \(z=y^{1/b}\)，则
\[
\int_{\dots}^{\dots}(1-y^{1/b})^N\,dy
=b\sum_{r=0}^N(-1)^r\binom Nr
\frac{(1-\delta\ell)^{b+r}-\bigl(\max\{0,1-\delta(\ell+1)\}\bigr)^{b+r}}
     {b+r}.
\tag{2.5}
\]
于是从 \(C_{\ell,j}(k,\alpha,0)\) 到 \(C_{m,i}(k,\alpha,b)\) 的**精确状态转移**是
\[
C_{m,i}(k,\alpha,b)
=\sum_{\ell=0}^{m}\sum_{j=0}^{k+|\alpha|}
 C_{\ell,j}(k,\alpha,0)\,[\delta^{\,i-j}]
 \Bigl(\text{(2.5) 中 }N=k+|\alpha|-j\Bigr).
\tag{2.6}
\]
注意：(2.4)–(2.6) 只改写原文已有的公式；它只处理 \(b>0\)。\(b=0\) 的 \(k\to k-1\)
递推在 arXiv v1 中只写了一句 “Similarly, \(C_{m,i}(k,\ldots,0)\) can be expressed in
terms of ... \(k-1\) ... \(m-1\)”，**没有写出显式转移**；\(D\) 的递推同样没有展开。
复现时这是一个具体缺口。

### 2.3 \(b=0\) 的精确一步积分（可作补推的起点）

把最后一个坐标积掉，记 \(\alpha=(a_1,\dots,a_{k-1},a_k)\)、\(\alpha'=(a_1,\dots,a_{k-1})\)：
\[
F_s(k,\alpha,0;\delta)
=\frac{\delta^{a_k+1}}{a_k+1}F_s(k-1,\alpha',0;\delta)
+\frac{1}{a_k+1}
\int_{\substack{0\le t_i\le\delta\\1-\delta<t_1+\dots+t_{k-1}\le1}}
t'^{\alpha'}(1-|t'|)^{a_k+1}\,dt' .
\tag{2.7}
\]
后一项是边界层积分，不是原论文的 \(T_s/T_b\) 形状；需另展开（或直接用 §3 的
直接核）。原文没有给出把它化成 \(C,D\) 的系数公式，因此任何“完整 DP”都必须
补这一步并对小 k 做数值验证。**本报告不声称 (2.7) 已化为 C/D 闭式。**

### 2.4 另一种补法：不要 C/D 递推，直接用固定 δ 的 Dirichlet 核

对 \(T_s(k)\) 用 box inclusion-exclusion \(1_{0\le t_i\le\delta}
=1_{t_i\ge0}-1_{t_i\ge\delta}\)：对每个 \(J\subseteq[k]\)，
\[
F_s(k,\alpha,b;\delta)
=\sum_{J\subseteq[k]}(-1)^{|J|}
\int_{\substack{u_i\ge0\\ |u|\le1-|J|\delta}}
\prod_{i\in J}(\delta+u_i)^{a_i}\prod_{i\notin J}u_i^{a_i}
\bigl(1-|J|\delta-|u|\bigr)^b\,du .
\tag{2.8}
\]
把 \((\delta+u_i)^{a_i}\) 二项展开后，每一项是
\[
\int_{\substack{u\ge0\\ |u|\le S}}u^A(1-|u|)^b\,du
=\frac{A!\,b!}{(|A|+b+\ell)!}
\tag{2.9}
\]
的 Dirichlet 值（\(\ell=k\) 时）。同样，\(T_b(k)\) 令 \(t_i=\delta+u_i\) 得
\(u_i\ge0,\ |u|\le1-k\delta\)，再用 (2.9)。对 mixed \(T_{b,s}\) 则用
Round26 的 \(\Phi_{A,B}(T;C)\)（后者的 closed form 见
`tmp/round26/tool/clipped_simplex_gram.py`，已独立自测）。
这条路线**不使用 \(C,D\)**，从而消掉 \(k\)-累计表和 δ-系数 \(i\) 表；
代价是 (2.8) 中对 \(J\) 的求和变成对指数分配的求和（见 §3 的候选）。

---

## 3. 直接固定-δ 路线：最有希望但仍未完成的压缩

对任意对称单项式 \(m_\lambda=\sum_{\alpha\in\mathrm{Orb}(\lambda)}t^\alpha\)
（不同排列之和），因为 \(T\) 对称，所有 orbit 项的积分相等：
\[
\int_T m_\lambda
=\frac{k!}{\prod_e \mathrm{mult}_\lambda(e)!}\,
\int_T t^{\lambda_{\rm sorted}}\,dt .
\tag{3.1}
\]
对单个单项式（有序指数 \(\lambda\)）分解 active/inclusion-exclusion：
\[
\int_T t^\lambda\,dt
=\sum_{m=0}^6\sum_{\substack{I\subset[k]\\|I|=m}}
\sum_{J\subset[k]\setminus I}(-1)^{|J|}
\int_{\mathcal R_{m,|J|}}
\prod_{i\in I}(\delta+u_i)^{\lambda_i}
\prod_{j\in J}(\delta+w_j)^{\lambda_j}
\prod_{\ell\notin I\cup J}w_\ell^{\lambda_\ell}
\,du\,dw ,
\tag{3.2}
\]
其中
\[
\mathcal R_{m,s}=\Bigl\{(u,w)\in\mathbb R_{\ge0}^m\times\mathbb R_{\ge0}^{k-m}:
L-(m+s)\delta\le |u|+|w|<H-(m+s)\delta,\quad
|u|\le B_m-m\delta\Bigr\}
\tag{3.3}
\]
（\(L=0,H=0.2605\)；低于0的端不积）。对 (3.2) 每个被积项用二项展开
\((\delta+u_i)^{\lambda_i}\)，每个单项式积分为
\[
\int_{\mathcal R_{m,s}}u^A w^B\,du\,dw
=\Phi_{A,B}(\max\{0,H-(m+s)\delta\};B_m-m\delta)
-\Phi_{A,B}(\max\{0,L-(m+s)\delta\};B_m-m\delta),
\tag{3.4}
\]
而 \(\Phi_{A,B}(T;C)\) 就是 Round26 已实现的 \(\Phi_{a,b}(T;C)\) 闭式（直接用
factorial 与 binomial sum，不需要递归）；其定义是
\[
\Phi_{a,b}(T;C)=\int_{\substack{u\ge0,\ w\ge0\\ |u|+|w|\le T,\ |u|\le C}}u^a w^b\,du\,dw .
\tag{3.5}
\]
**因此 (3.2)–(3.4) 是一个不需要 §5.2 的 \(C,D\) 系数表、只需要对称分拆状态与
Round26 核的直接公式。** 它把状态从 69M（累计 k）降到固定 \(k=49\) 的
\(\sum_{d\le2D}p(d)=146\,785\)（D19）/313,065（D21）个对称单项式，
且 δ 不再是符号（不用 i-方向）。

**新的未完成部分**：(3.2) 的 \(I,J\) 求和若按具体子集枚举又回到 \(3^{49}\)。
按对称性应把“\(\lambda\) 的各部分分配到 active / shifted-small / unshifted-small
三组”做 DP。设三组分配的多重集为 \((\lambda^{(1)},\lambda^{(2)},\lambda^{(3)})\)，
总组大小 \(m\le6,s\le k-m\)。粗略的最坏情况是**三色分拆**的个数
\[
\sum_{n\le 2D}(\text{3-coloured partitions of }n)
=892\,498\,322\ (D=19)\quad/\quad 3\,281\,087\,236\ (D=21).
\tag{3.6}
\]
这是直接枚举三组分配的粗糙上界，不是不可约下界；可以用按重数分组的 DP/生成函数
共享状态，减少多少目前**未实现、未证明**。所以 (3.2) 给出一个**有希望的架构**：
它避开 \(\delta\)-系数和 \(k\)-累计爆炸，把问题降为“313k 个分区状态 + 分配 DP”；
但要把 k=49 变成实际可跑，仍需实现并度量这个分配 DP。不能把它当成已完成压缩。

一个进一步的候选压缩来自 Round26 \(\Phi\) 闭式的结构：对固定 \((m,s)\)，\(\Phi_{A,B}(T;C)\)
只依赖两个**总次数** \(|A|,|B|\)、两组变量个数 \(m,k-m\)，以及阶乘乘积
\(\prod a_i!\prod b_j!\)（见 `clipped_simplex_gram.py` 的 `_cumulative_capped`）。
因此二项展开后的分配求和不必保留具体的三组指数多重集，而可以尝试按四元组
\((m,s,|A|,|B|)\) 聚合，把每个坐标的贡献作为多项式/阶乘权乘入一个小 DP。
这样候选状态从三色分拆降到 \(O(k\cdot D^2)\) 量级（乘上处理的 λ/分组）。
**这是方向，不是已完成的算法**：还需验证权重的多线性/可乘性、处理 \(m+s\) 中
\(s\) 的 inclusion-exclusion 符号，并在小 k 与 Round27 的结果对齐；目前没有代码。

---

## 4. 对 Round27 状态计数的核对

Round27 的表（`state_space_counts.py`）在 D=19、21 的固定 \(k=49\) 数字是对的；
本轮补充三点：

1. **累计 \(k\)**：§5.2 的递推是 \(k\to k-1\)。如果对所有中间 k 做完整 memoization，
   状态数不是 785,350 / 1,751,584，而是 31,685,293 / 69,335,340（累计 \(k=0..49\)）。
   完整 \((m,i)\) 系数表相应为约 \(6.82\times10^{10}\) / \(1.59\times10^{11}\) 个有理数，
   不是 Round27 的 \(2.26\times10^9/5.26\times10^9\)。后者只是固定 k=49 的切片，
   Round27 报告没有问题地指明了“固定 k=49”，这里补充递归所需的真实累计量。
2. **D 状态可截断**：\(T_b(k)=\varnothing\) 当 \(k\delta>1\)，故 D 只需 \(k\le35\)；
   用最终 active cap 后进入支撑的 large 组只需 \(k\le6\)。
   D 的 \((\lambda,b)\) 状态数为 \(k\le6\): 385,084(D19)/639,743(D21)；
   \(k\le35\): 20,690,398/44,813,352。C（小坐标组）仍要 \(k\le49\)，所以总状态
   不会被这个截断减半。
3. D=27 的 fixed-k 数字 Round27 用了所有分拆（长度≤54），但 k=49 的合适计数
   应限制长度≤49：少了 51 个（15,877,562 → 15,877,511）。D=19/21 不受影响。

**计数含义**：这些是“若显式存 \((\lambda,b)\) + 系数表”的大小，不是算法复杂度定理；
\(B_{19}\) vs \(D=21\) 仍是论文 p.31/p.2 的自相矛盾，两个都列。

---

## 5. 复杂度/可行性与外部工具

### 5.1 实际大小

- 朴素 Round26 路线：\(2^{49}\) active sets，\(3^{49}\) 总项；连 active count≤6
  截断后仍有 \(16.1\)M subsets / \(1.65\times10^{20}\) IE 项。**不可行**。
- 对称压缩后，M1 外层只要 329 种 (m,s)，paired J 外层 25 种 (r,u,v)。
  这说明外层枚举不是主要问题。
- §5.2 递推的**系数表**才是主成本：累计 \((\lambda,b)\) 约 3.17e7 / 6.93e7；
  带 m,i 的全表约 \(6.8e10/1.59e11\) 个有理数。**单靠 Python `fractions.Fraction` 不行**；
  即使 C++ 大整数也需要压缩、分块、并行。
- 如果只用 (3.2) 的直接核（§3），理论上可把主状态降到 (D19/D21) 的 146,785/313,065
  个分区状态加 329/25 外层类型，**但这需要把三组分配的 DP 做出来**；
  naive 3-colour 上界约 8.92e8/3.28e9，也不能直接循环。这是一个**尚未解决的
  工程/组合压缩问题**。

### 5.2 复杂度下界（限定说法）

- 对当前对称多项式表示，degree≤2D 的对称多项式空间维数为
  \(\sum_{d\le2D}p(d)=146\,785\ (D19)/313\,065\ (D21)\)；
  basis \(\mathcal B_D\) 形式生成元约 568/846，M1 对称矩阵自由项约
  161,596/358,281。因此任何“展开所有 product 到对称单项式基再逐个积分”的方案
  至少要携带这个量级的状态。
- 但不声称这是任意算法的信息论下界；用固定有理向量 \(c\) 的证书只需要
  \(I(F),J(F)\) 两个积分，不必求出全部矩阵条目。若能用数值方法找到 \(c\)，
  精确部分可只算这两个积分（仍需把 \(F^2\) 等展开/积分）。
- 对 (3.2) 的“分配”问题，naive 三色分拆上界是 3.28e9（D21），但存在共享
  DP 的余地；未证明不可降。因此**没有严格下界证明 k=49 不可能**；只是目前没有
  已实现的可行路线。

### 5.3 需要的外部工具（若继续 k=49）

1. **作者完整代码**：p.33 说以后上传。当前 v1 没有，是最直接/最可信的来源；
   应向作者索取并核对代码里的 \(b=0\) 递推与 \(B\)-cap 处理。
2. **C++ / FLINT (fmpq/fmpz) / GMP**：精确有理数 + 多模算术。 
   - 整数/有理数的稠密大表用 GMP/FLINT，不要 Python Fraction；
   - 用 CRT（多个 64-bit 素数）+ rational reconstruction 代替大有理数运算，最后恢复精确值。
3. **FFT/多点求值**：若仍用 §5.2 的 δ-多项式 \(C_{m,i}\)，多项式乘法/取值可并行向量化；
   但状态数量本身不减。
4. **内存/并行**：≥64 GB RAM 级别；把 \(m\) 层和 \(k\) 层流式化，不并存全表；
   使用磁盘/分块；尽量只算目标 k=49 的链路。
5. **可验证性**：任何最终数值都应用 Round17 型有理 Rayleigh 证书：
   给出具体有理 \(c\) 并精确验证 \(c^TM_2c-c^TM_1c>0\)。
   仅 p.34 的“存在 c”不足；v1 没印出 c 或矩阵。

### 5.4 推荐路线（按优先级）

1. **先向作者索取代码/向量**。若得到，直接用 FLINT 的精确核验重放，避免重建。
2. 若必须自建：优先实现 §3 的固定 δ 直接核 + 对称分区 DP；先做 k=2..6 与 Round27
   的 J/M2 结果逐项对照，再逐步升 k；不做 §5.2 的完整 \(k\)-累计系数表，除非
   证明这是必要的。
3. 若时间/资源有限：只做**数值近似搜索**找 \(c\)（不要求精确），然后对单个 \(F\)
   做精确 \(I(F),J(F)\) 证书；这比全 M1/M2 精确矩阵便宜，但仍需一个 k=49
   的对称多项式积分器。当前仓库没有这个积分器。

---

## 6. 本轮已证/未证清单

- **已核对**：最终参数的 active-count 界 \(|I(t)|\le6\)（用 \(B_{1,m}=0.17,\delta=0.028\)）；
  (2.4)–(2.6) 的 \(b>0\) 转移是 Stadlmann §5.2 原文公式的逐项重写；
  §4 的所有计数由整数分区数精确算得；\(T_b(k)=\varnothing\) for \(k>35\) 是
  \(k\delta>1\) 的直接结果。
- **已指出的原文缺口/typo**：
  (a) §5.2 没有给出 \(b=0\) 的 \(C\)-递推的显式系数公式（只有一句 “Similarly…”），
  \(D\) 递推同样裁掉；要完整实现须补推并用小 k 验证。
  (b) p.33 的 \(T_{b,s}(k)\) 第二个约束写 \(v_1+\cdots+v_r<D\)，但只有 \(s\) 个
  \(v\)-变量，同段积分公式用的是 \(v_1+\cdots+v_s<D\)。这至少是一处 \(r/s\) 下标错误；
  而且最终 \(B\)-cap 位于 active（large）坐标，需确认该 building block 的 cap 应放在
  \(u\)-组还是 \(v\)-组（按最终支撑应为 \(u\)-组）。代码不能照字面这个约束使用。
  (c) \(B_{19}\) vs degree≤21 的截断口径仍自相矛盾。
- **未证/未实现**：任何新的 k=49 压缩到位；§3 的三组分配 DP；k=49 的 \(M_1,M_2\)
  数值；\(H_1\le240\) 的数值证书。它们不能从本报告推出。
