# Round 36 theory：Walsh 2026 的固定 \(k,l\) 除子相关能否经 Selberg/奇偶检测筛推出孪生素数？

> **2026-12-26 audit retraction.** An independent audit (`tmp/round36/verifier2/audit_round36.md`)
> found that the "conditional theorem" in §5 below is **not proved**: the AP-Walsh error is too weak,
> Selberg weights give majorants rather than evaluations, and termwise main terms lose the exact
> moment cancellation. The algebraic sections §1–§4 and the no-go results remain valid. The
> corrected public account is `docs/papers/divisor-moment-parity-detectors.md` (revised 2026-12-26);
> do not cite §5 of this internal note as a theorem. Its "any positive θ" conclusion is withdrawn.

**答复对象**：关于 Walsh, *Shifted convolutions of divisor functions*,
arXiv:2610.40439v2 (12 Nov 2026) 的定理 1.1 与 Selberg / parity-detection 筛的
结构性可能性。文件只写 `tmp/round36_theory/`；未改 `docs/`。

**结论先行**：

1. 对一般（非平方自由）的 \(z\)-rough \(n\) 且 \(\Omega(n)\le C\)，**不存在**
   固定系数 \(c_k\) 使 \(\sum_{k=1}^{C+1}c_kd_k(n)=1_{\Omega(n)=1}\)（\(C\ge2\)）。
   平方自由情形可以（此时 \(d_k(n)=k^{\Omega(n)}\)，取“提取 \(k\) 的一次项”的
   Vandermonde 线性泛函）。非平方自由有精确恒等式
   \[
   k=d_k(p)=2d_k(p^2)-d_k(pq),
   \]
   说明 \(\Omega=1\) 的向量已经在 \(\Omega=2\) 的向量张成空间中（见 §2）。
2. 用 Selberg 权 \(W(n)=\bigl(\sum_{d\mid n(n+2),\,d\mid P_z,\,d\le R}\lambda_d\bigr)^2\)
   展开，\(d_k(n)d_l(n+2)\) 会要求对 \(q=[d,e]\) 的算术级数/可除性约束求和。
   Walsh 定理 1.1 只是 \(q=1\)、固定 \(h\)、固定光滑 \(\Phi(n/x)\) 的**全局光滑和**；
   没有给 AP 一致性、没有给模 \(q\) 的主项、没有给可和 \(\lambda\) 用的平均误差。
   这是首要的缺失输入。
3. 即使假设 AP 一致性，Walsh 的误差是
   \[
   O_{k,l,h,\Phi}\bigl(x(\log x)^{k+l-2-\eta(k,l)}\bigr)
   \quad(\eta>0),
   \]
   是 **\(\log\) 的幂节省，不是 \(x\) 的幂节省**。与孪生目标 \(x/\log^2 x\)
   相比，这个误差的相对大小是 \((\log x)^{k+l-\eta}\)。要从固定的 \(k,l\) 线性
   组合中读出素数，必须补偿到 \(x/\log^2x\)；至少需要 \(\eta>k+l\)（未加筛权）
   或 \(\eta>k+l-2\)（名义上二维 Selberg 权给 \(L^{-2}\) 后）。Walsh 只断言存在
   某个 \(\eta>0\)，没有这种量级的 log-saving。因此“power-saving Walsh 误差
   +正权筛”**不能**定量压到孪生尺度；正的 Selberg 权本身也只给上界/主项，
   不解除 parity barrier。
4. 有明确的**条件定理**：若在一个正 AP 水平 \(\theta>0\) 上有 sieve-usable、
   平均形式的 AP-Walsh 渐近（模 \(q\le x^\theta\)，带一个固定 log 幂节省），
   则结合平方自由筛选和 Selberg 筛的标准记账，可把孪生素数归约到它；取
   \(z=x^{\theta/2}\)（或更小）则 \(z\)-rough 数的 \(\Omega\le2/\theta=O_\theta(1)\)，
   平方自由数上上述 \(c_k\) 检测成立，非平方自由数由
   \(\sum_{p>z}1/p^2\ll1/(z\log z)\) 型界贡献 \(o(x/\log^2x)\)。**这是条件
   归约/新桥，不是无条件证明**：即使 \(\theta\) 很小也可；标准
   Bombieri–Vinogradov 的 \(\theta>1/2\) 是充分但非必要。假设本身若取
   \(q\le x^\theta\) 的全体 \(d_kd_l\)，至少和孪生素数一样强，不能声称已解决
   parity。
5. 已知 no-go 与此新桥的界线：Selberg 正权只给上界；一般 \(n\) 的线性
   \(d_k\)-检测失败（上面恒等式）；Walsh 只有全局光滑和。新东西只是条件
   定理的精确组装/充分假设，不是新的无条件 lemma 证明 \(\eta\) 或 AP
   Walsh。

---

## 1. Walsh 定理的精确量词

Walsh, arXiv:2610.40439v2，定理 1.1 在 **p.2**，式 (1.1)–(1.3)：

> 给定整数 \(k,l\ge1\)、\(h\ne0\)，存在 \(\eta=\eta(k,l)>0\)，使对每个
> \(\Phi\in C_c^\infty((0,\infty))\)，
> \[
> \sum_n \Phi(n/x)d_k(n)d_l(n+h)
> =\frac{\mathfrak S_{k,l}(h)}{(k-1)!(l-1)!}
> x(\log x)^{k+l-2}\int_0^\infty\Phi(u)\,du
> +O_{k,l,h,\Phi}\!\left(x(\log x)^{k+l-2-\eta}\right),
> \tag{1.1}
> \]
> 其中奇异级数由 (1.2) 的 \(p\)-进积分给出；并且对每个 \(h,k,l\) 有
> \[
> \sum_{n\le x}d_k(n)d_l(n+h)\sim
> \frac{\mathfrak S_{k,l}(h)}{(k-1)!(l-1)!}
> x(\log x)^{k+l-2}.
> \tag{1.3}
> \]

**从陈述直接可读到的限制**（这是本轮论证的关键）：

1. \(k,l\) 固定；\(\eta=\eta(k,l)\) 可以依赖于 \(k,l\)，并可能非常小。没有
   对所有 \(k,l\) 一致，也没有 \(\eta\) 的显式下界。
2. \(h\ne0\) 固定（这里只需 \(h=2\)，所以 h 一致性问题不是关键）；但
   \(O_{k,l,h,\Phi}\) 的常数依赖 \(h\) 与 \(\Phi\)。没有对 \(h\) 的一致渐近。
   §1.2.4 p.6 只是说方法“appears robust enough to give uniformity for
   \(0<|h|\ll x^{1-\varepsilon}\)”，且改进误差到
   \(O_\varepsilon(x(\log x)^{\max\{k,l\}-2+\varepsilon})\)；这仍是全局和，
   不是 AP-Walsh。
3. \(\Phi\) 固定且光滑紧支于 \((0,\infty)\)。没有对权重 \(\Phi\) 退化（例如
   逼近 \(1_{n\equiv a(q)}\)、短区间、尖截断）时的一致估计。
4. 求和是对**全体** \(n\)、无任何算术级数/可除性限制。Walsh 的证明内部当然
   用到局部分解与 \(p\)-进结构（§3–§5, pp.9–22），但 formal theorem 没有给出
   \[
   \sum_{\substack{n\le x\\ n\equiv a\pmod q}}d_k(n)d_l(n+h),
   \qquad q>1,
   \]
   的估计。没有模 \(q\) 均匀主项，也没有关于初等 Dirichlet 特征 twist 的
   版本；不能仅靠一两个 CRT 变换就得到。
5. 这是首项渐近（任何固定 \(k,l\ge1\) 有非零主项），不是上界；对固定
   \(k,l\) 其主项是 \(x(\log x)^{k+l-2}\)，远大于孪生目标 \(x/\log^2x\)。

这些限制是严格的：定理里没有 AP 求和（用 grep/全文检查只有证明内部余数类
计算，不是 AP 定理），也没有对 \(k,l\) 的 uniform \(\eta\)。
因此直接在 (1.1) 中乘 Selberg 权 \(\lambda_d\) 并把 \(d,e\) 展开是不可行的。

---

## 2. \(d_k\) 能否检测 \(\Omega=1\)？

### 2.1 多项式结构

令 \(n=\prod_{i=1}^{\omega(n)}p_i^{a_i}\)，\(\Omega(n)=\sum_i a_i\)。对整数
\(k\ge1\),
\[
d_k(n)=\prod_{i=1}^{\omega(n)}
 \binom{k+a_i-1}{a_i}.
\tag{2.1}
\]
每个 \(\binom{k+a_i-1}{a_i}\) 是 \(k\) 的 \(a_i\) 次多项式；故
\(k\mapsto d_k(n)\) 是 \(k\) 的 \(\Omega(n)\) 次多项式。对
\(n=p\)（\(\Omega=1\)）有 \(d_k(p)=k\)；对 \(n=1\) 有 \(d_k(1)=1\)。

### 2.2 平方自由：线性检测可行

若 \(n\) 平方自由（所有 \(a_i=1\)），则
\[
d_k(n)=k^{\Omega(n)}.
\tag{2.2}
\]
给定 \(C\)，取次数 \(\le C\) 的插值泛函，提取 \(k\) 的一次项。具体地，令
\(\ell_j(k)\) 为节点 \(1,\dots,C+1\) 上的 Lagrange 多项式，置
\[
c_k:=\ell_k'(0)\qquad (1\le k\le C+1).
\tag{2.3}
\]
则对每个 \(P\in\mathbb C[k]\)，\(\deg P\le C\)，
\[
\sum_{k=1}^{C+1}c_kP(k)=[k^1]P(k).
\tag{2.4}
\]
（等价地，\(\sum c_k 1=0\)、\(\sum c_kk=1\)、\(\sum c_k k^r=0\) 对
\(2\le r\le C\)。）于是对平方自由且 \(\Omega(n)\le C\) 的 \(n\)：
\[
\boxed{\sum_{k=1}^{C+1}c_kd_k(n)=1_{\Omega(n)=1}.}
\tag{2.5}
\]
这就是“平方自由、\(\Omega\le C\) 时可用固定系数检测素因子数”的精确版本。
注意 \(c_k\) 只依赖 \(C\)，不依赖 \(n\)；\(C\) 有限，故 \(c_k\) 是固定有界常数。

### 2.3 一般 \(n\)：线性检测不可能（关键 no-go）

对 \(n=p^2\)（\(\Omega=2\)）与 \(n=pq\)（\(p\neq q\)，\(\Omega=2\)）：
\[
d_k(p)=k,\qquad
d_k(p^2)=\frac{k(k+1)}2,\qquad
d_k(pq)=k^2.
\tag{2.6}
\]
因此对所有 \(k\) 有精确恒等式
\[
\boxed{d_k(p)=2d_k(p^2)-d_k(pq).}
\tag{2.7}
\]
于是若一组固定 \(c_k\)（\(1\le k\le C+1\)，\(C\ge2\)）要对所有
\(\Omega=2\) 的 \(z\)-rough 数都给出0，就必须
\(\sum c_kd_k(p^2)=0=\sum c_kd_k(pq)\)；由 (2.7) 立即迫使
\(\sum c_kd_k(p)=0\)，与 \(\Omega=1\) 时要为1矛盾。

更结构性地说，令
\[
V_r:=\operatorname{span}\bigl\{\bigl(d_k(n)\bigr)_{k=1}^{C+1}:
n\ge1,\Omega(n)=r\bigr\}.
\]
平方自由 \(n\) 给出 \(k^r\in V_r\)；而 (2.7) 已经给出 \(k\in V_2\)。所以
\(\Omega\le C\) 的全部“多项式值空间”中含 \(k\)，任何在 \(\Omega=2\) 上清零
的线性泛函也清零 \(\Omega=1\)。**没有线性 \(c_k\)-检测**（\(C\ge2\)）。

### 2.4 如果允许非线性/更高次相关呢？

对**单个** \(n\)，你可以把 \(k\mapsto d_k(n)\) 在 \(k=1,\dots,C+1\) 的值插值成
多项式并检查其零点阶数；这是对 \(n\) 的逐点非线性操作，不是固定线性组合。
若允许 \(d_k(n)\) 的乘积/多项式（如 \(d_{k_1}d_{k_2}\)），由于 \(\Omega\le C\)
是有限个指数分割，原则上可用 Lagrange 多项式的值函数把 \(\Omega=1\) 的向量
分离出来。但这需要**四因子**相关
\(\sum d_{k_1}(n)d_{k_2}(n)d_{l_1}(n+2)d_{l_2}(n+2)\)，不是 Walsh 定理 1.1
（只给一对 \(d_k d_l\)）的覆盖范围；而用 pair 的线性组合则有 (2.7) 的障碍。

所以：

- 平方自由 \(\Rightarrow\) 线性检测存在（(2.5)）；
- 非平方自由 \(\Rightarrow\) 线性检测不存在；
- 想用非线性检测 \(\Rightarrow\) 需要 Walsh 之外的高阶相关。

这就是此路线中的第一处 parity/algebraic 障碍（不是通常意义下的“筛权符号”，
而是 \(\Omega=1\) 向量落在 \(\Omega=2\) 的值张成里）。

---

## 3. Selberg 权展开：需要什么，Walsh 没给什么

### 3.1 标准 Selberg 权

取 \(z\ge2\)，\(P_z=\prod_{p\le z}p\)，取变量 \(\Phi\) 无关的实系数
\(\lambda_d\)（\(d\mid P_z\)，\(d\le R\)，\(\lambda_1=1\)），定义
\[
W(n):=\left(\sum_{\substack{d\mid P_z,\ d\le R\\d\mid n(n+2)}}\lambda_d\right)^2
=\sum_{\substack{d,e\mid P_z,\ d,e\le R\\ [d,e]\mid n(n+2)}}
\lambda_d\lambda_e .
\tag{3.1}
\]
对 \(z\)-rough 的 \(n,n+2\)（即无 \(p\le z\) 整除两者），唯一可用的
\(d\mid n(n+2)\) 是 \(d=1\)，故 \(W(n)=1\)。对非 rough 的 n，\(W(n)\ge0\)
只是 upper-bound sieve 的 majorant；\(W(n)\) 并不等于 rough indicator。
（这是接下来“Selberg 权只给上界”的核心；标准 Selberg 筛正是用它给
\(\pi_2\) 上界。）

展开：
\[
\sum_{n\le x}W(n)d_k(n)d_l(n+2)
=\sum_{\substack{d,e\mid P_z\\d,e\le R}}\lambda_d\lambda_e
\sum_{\substack{n\le x\\ [d,e]\mid n(n+2)}}d_k(n)d_l(n+2).
\tag{3.2}
\]
对平方自由 \(q=[d,e]\)，条件 \(q\mid n(n+2)\) 分成 \(q\mid a(a+2)\) 的
\(\rho(q)\) 个剩余类 \(n\equiv a\bmod q\)（\(\rho(p)=2\) 对奇 \(p\)；
\(\rho(2)=1\)），于是 (3.2) 的每一项需要
\[
A_{k,l}(x;q,a):=\sum_{\substack{n\le x\\n\equiv a\bmod q}}d_k(n)d_l(n+2),
\qquad (a,q)\text{ compatible}.
\tag{3.3}
\]
这是带乘性局部分子的 AP 相关，主项应为
\(q^{-1}\times(\text{局部密度})\times x(\log x)^{k+l-2}\)。Walsh 定理 1.1
只给 (3.3) 的 \(q=1\) 光滑权重版本；完全不含 \(q,a\) 的 uniform 渐近。

### 3.2 具体缺什么

至少缺以下三项（任一弱化都足以阻断 (3.2) 的严格计算）：

1. **模 \(q\) 一致性（AP-uniformity）**：对所有 \(q\le R^2\) 的 \(q\) 及
   compatible \(a\) 给 (3.3) 的渐近；误差要对 \(q,a\) 一致。Walsh 没有 \(q>1\)
   定理。因为 \(\lambda\) 典型的 support 有 \(R=x^{\theta/2}\)，需要
   \(q\le R^2\le x^\theta\) 的整段 uniform，而不是每个固定 \(q\) 单独成立。
2. **平均/大筛形式**：即使对每个 \(q\) pointwise 有 (3.3)，(3.2) 要对
   \(d,e\le R\) 的许多项求和，误差会有 \(q\)-依赖。需要的应是一个
   Bombieri–Vinogradov 型（或 Selberg 大筛型）AP-Walsh 估计：
   \[
   \sum_{q\le Q}\max_{a\bmod q}
   \Bigl|A_{k,l}(x;q,a)-\text{expected main}(q,a)\Bigr|
   \ll x(\log x)^{k+l-2-\delta}
   \tag{3.4}
   \]
   之类（具体 norm 可按 Selberg 二次型选择），并且 \(\lambda\) 的二次型要
   能用这些误差。Walsh 完全没有这种“平均”陈述。
3. **权重/截断一致性**：Walsh 是固定光滑 \(\Phi(n/x)\)，\(O\) 的常数依赖
   \(\Phi\)。Selberg/IE 需要尖锐的 \(d\mid n\)、\(1_{n\equiv a(q)}\)、短加权和
   的一致版本；把 (1.1) 用于光滑化 AP 指示需要先有 AP Fourier 展开或
   对大模数的 uniform Fourier 估计，Walsh 没有。此外 (3.1) 只给 _upper-bound_
   majorant；从 \(\sum W(n)d_kd_l\) 到粗糙指示的 exact 权重（或 to
   twin primes）还涉及标准 Sieve 的 fundamental lemma / 下界问题，本轮不能
   把这件事伪装成 Walsh 的推论。
4. 另外，若要使用 §2.2 的线性 \(c_k\) 检测，必须排除非平方自由；
   Walsh 的 \(d_k\)-AP 定理本身也不含 \(\mu^2(n)\) 或 \(p^2\mid n\) 的约束。
不过如 §5 所说，在选择了 \(z=x^{c}\)（\(c>0\) 固定小）后，非平方自由 \(z\)-rough 数
   的加权贡献可由初等界压到 \(o(x/\log^2x)\)；这不是主要障碍，但需要单独
   写下（不能用 \(c_k\) 对一般 \(n\) 直接做 (2.5)）。

**用词提醒**：Walsh 说“methods are rather general and can be extended to
other shifted convolution problems”（p.2 引 p.6），但这不是 AP uniform 定理；
把它当 AP-Walsh 用是超出陈述的推断。

---

## 4. 量级：power-saving 的 \(\log\) 误差能压到 \(x/\log^2x\) 吗？

Walsh 的固定 \(k,l\) 主项是
\[
M_{k,l}(x)\asymp
\frac{\mathfrak S_{k,l}(h)}{(k-1)!(l-1)!}x(\log x)^{k+l-2},
\]
而误差只保证
\[
E_{k,l}(x)=O_{k,l,h,\Phi}\bigl(x(\log x)^{k+l-2-\eta(k,l)}\bigr).
\]
孪生主项预测/目标尺度是
\[
T(x)\asymp 2C_2\frac{x}{(\log x)^2}=x(\log x)^{-2}.
\tag{4.1}
\]

### 4.1 直接比较

\[
\frac{E_{k,l}(x)}{T(x)}
\asymp_{x\to\infty}
(\log x)^{k+l-\eta(k,l)}.
\tag{4.2}
\]
若用最小的有关 \(k,l\)：即使 \(k=l=2\)，也需要
\(\eta(2,2)>4\) 才能让 (1.1) 的误差小于 (4.1)（更准确地说，
\(k+l-2-\eta<-2\Rightarrow\eta>k+l\)）。Walsh 只断言
\(\eta(k,l)>0\)，甚至没有给出一个数值下界；完全不够。若取一个有限系数组合
中最大 \(k,l\le K\)，误差的 crude bound 是
\[
O_K\bigl(x(\log x)^{2K-2-\eta_{\min}}\bigr),
\qquad
\eta_{\min}:=\min_{k,l\le K}\eta(k,l)>0,
\tag{4.3}
\]
它仍远大于 \(x/\log^2x\)，因为指数差 \(2K-2-\eta_{\min}+2>0\)。如果取
\(K\) 随 \(x\) 增长（这会由很多 Selberg 层次引起），Walsh 的
\(\eta(k,l)\) 及常数依赖 \(k,l\)，对 \(x\)-增长的 \(K\) 根本不稳定；更不能
统一。

### 4.2 Selberg 权能补偿多少？

标准二维 Selberg 筛在 level \(R=x^{o(1)}\) 或 \(x^{\theta/2}\) 会引入
一个量级 \(O((\log x)^{-2})\) 的 density factor（确切常数和锥形见
Selberg 筛理论；这里只看 log 尺度的指数）。因此加权后的 \(d_kd_l\)
主项数量级从
\[
x(\log x)^{k+l-2}
\]
降为至少/约
\[
x(\log x)^{k+l-4}.
\tag{4.4}
\]
对应误差为 \(x(\log x)^{k+l-4-\eta}\)，若要小于
\(x(\log x)^{-2}\) 仍需
\[
\eta>k+l-2.
\tag{4.5}
\]
而且 (4.4) 的主项还必须在取线性组合 \(c_kc_l\) 后抵消到 \(x/\log^2x\)。
误差项是一个绝对值的和，不能因为主项的理想代数抵消而消除；它仍是
\(x(\log x)^{k+l-4-\eta}\) 这一量级（或至少没有保证更小）。所以
\(\eta>k+l-2\) 是必要型；Walsh 的“\(\eta>0\)”不满足。

（若有一强得多的 \(x\)-幂节省 \(O(x^{1-\delta})\)，当然可以；但 Walsh
定理不是这种 saving。把 \(\eta>0\) 当作“可任意大”或误认为 \(x\) 的幂节省
是常见误读。）

### 4.3 正权筛为什么不能替代

- Selberg 上界筛的 \(W(n)\ge0\) 只是 majorant，给出
  \(\pi_2(x)\le\sum W(n)\) 型的上界；它的常数严格大于预期孪生主项
  （parity barrier 的经典形态）。仅凭 \(W\ge0\) 没有 lower bound。
- 若试图用线性 \(d_k\)-检测在非平方自由集合上，§2.3 的恒等式导致
  \(\Omega=1\) 与 \(\Omega=2\) 不可分；所以只用正权 Selberg + \(d_k\)
  线性组合，即使误差无限小，也不能给出所需的 exact prime indicator。
- 若改成非线性 \(d_k\) 多项式/高次相关，Walsh 的 pair 结果不覆盖。
- 所以 Walsh 的 power-saving 即便很大，也必须在每一项上先有 AP uniform
  估计；目前没有，且 log-saving 的量级也不够。

---

## 5. 严格的**条件**定理（新桥，不是无条件结果）

下面明确写一个可核的 conditional reduction。它的目的不是证明孪生，而是
把“还需什么”写成可验证的假设。

### 5.1 一条充分的 AP-Walsh 假设

**假设 \(\mathrm{APW}(\theta,C,\delta)\)**：固定 \(\theta>0\)、整数 \(C\ge2\)、
\(\delta>0\)。对每个 \(1\le k,l\le C+1\) 和每个 \(q\le x^\theta\)，所有
compatible 的剩余类 \(a\bmod q\)，有
\[
\sum_{\substack{n\le x\\n\equiv a\bmod q}}d_k(n)d_l(n+2)
=\frac1q\,\mathfrak M_{k,l}(q,a)\,x(\log x)^{k+l-2}
+O_{k,l,C,\theta,\delta}
\bigl(x(\log x)^{k+l-2-\delta}q^{-1+\epsilon}\bigr)
\tag{5.1}
\]
的 sieve-usable 版本；其中 \(\mathfrak M_{k,l}(q,a)\) 是局部密度
（\(\prod_{p\mid q}\dots\)），且误差在足够的平均 norm 下对 \(q\) 可控
（例如 (3.4) 型；具体 norm 由标准 Selberg 二次型选择）。
此外可同样要求带光滑 \(\Phi(n/x)\) 的一致版本（或用分部求和从尖截断推出）。
**若 \(k,l\) 随 \(x\) 增长，Walsh 没有相关定理；此处只取固定的
\(C\le C(\theta)\)。**

### 5.2 为什么它强于纯 Erdős–Turán 型结果

取 \(z=x^{\theta/2}\)（更稳妥可取 \(x^{\theta/4}\) 并令 \(C\) 相应增大）。
若 \(n\le x\) 是 \(z\)-rough，则任何素因子 \(>z\)，所以
\[
\Omega(n)<\frac{\log x}{\log z}=\frac{2}{\theta};
\tag{5.2}
\]
因此只要 \(C\ge2/\theta\)，所有 \(z\)-rough \(n\le x\) 自动满足
\(\Omega(n)\le C\)。再设 \(n\) 平方自由（下面 5.3 说明非平方自由可忽略）。
由 §2.2 的 \(c_k\)，
\[
\sum_{k=1}^{C+1}c_kd_k(n)=1_{\Omega(n)=1}=\mathbf1_{n\text{ prime}},
\tag{5.3}
\]
对每个 \(z\)-rough 平方自由 \(n\le x\) 成立（注意 \(n\) 的素数性对 \(n\le x\)
是逐点的；不需要“素数计数”输入）。

### 5.3 非平方自由项可忽略

若 \(n\) 是 \(z\)-rough 但非平方自由，则存在素数 \(p>z\) 与 \(p^2\mid n\)。
对固定 \(k,l\)，用 \(d_k(p^2m)\le d_k(p^2)d_k(m)\)、Cauchy–Schwarz 以及标准
除子二次矩
\[
\sum_{m\le X}d_k(m)^2\ll_{k}X(\log X)^{O_k(1)}
\]
得
\[
\sum_{\substack{n\le x\\ \exists p>z:p^2\mid n}}d_k(n)d_l(n+2)
\ll_{k,l} x(\log x)^{O_{k,l}(1)}
\sum_{p>z}\frac1{p^2}
\ll_{k,l}\frac{x(\log x)^{O_{k,l}(1)}}{z\log z}.
\tag{5.4}
\]
取 \(z=x^{\theta/2}\)，这是 \(x^{1-\theta/2}(\log x)^{O(1)}
=o(x/\log^2x)\)；\(n+2\) 的非平方自由情况用同样界。故平方自由
限制不影响主项。这不需要 Walsh 的 \(\mu^2\)-AP 版本，是一个初等附加
lemma（本轮只写界，未逐步证明二次矩的常数；属标准）。
小素数 \(n<z\) 或 \(n+2<z\) 的贡献 \(O(z)\) 也可忽略（\(z=x^{\theta/2}=o(x/\log^2x)\)）。

### 5.4 把 rough 条件代入 Selberg/IE

用 Selberg 权重 \(W\)（3.1）在 level \(R\asymp x^{\theta/2}\)、以及标准
sieve fundamental lemma，将 z-rough 条件换成 \(W\) 的带权渐近；或直接用
（截断的）包含排除。两种做法都需要 (5.1) 的 AP-Walsh 型输入，因为
Selberg 展开的每项是 (3.3)，\(q\le R^2\le x^\theta\)。

在假设下，展开
\[
\sum_{\substack{n\le x\\ n,n+2\ \text{z-rough}\\ n,n+2\ \text{squarefree}}}
\Bigl(\sum_{k\le C+1}c_kd_k(n)\Bigr)
\Bigl(\sum_{l\le C+1}c_ld_l(n+2)\Bigr)
\tag{5.5}
\]
按 \(d_kd_l\) 的 AP 渐近逐项计算；由 (5.3) 它等于 \(\pi_2(x)\)（忽略
\(n<z\) 的小素数项），由 (5.4) 平方自由限制无损。于是得到
\[
\boxed{\ \pi_2(x)=C_{\rm tw}\,x(\log x)^{-2}+o(x/\log^2x),
\qquad C_{\rm tw}>0,\ }
\tag{5.6}
\]
（常数由 AP 主项与 \(c_k\) 线性组合确定；这里不需要假定额外素数分布）。
即 \(\mathrm{APW}(\theta,C,\delta)\)（加上标准 Selberg/矩估计）推出孪生
素数定理。反过来说，若 AP-Walsh 的假设只在一个很小的 \(\theta>0\)
上有界，也可选足够大的固定 \(C=O(1/\theta)\)；从逻辑上说，**任意正的
\(\theta\) 足够**，不需要 \(\theta>1/2\)。标准 BV 的 \(\theta>1/2\) 当然是
充分且更强的量级，但并不是这条条件论证的内在阈值。

### 5.5 条件的强度/是否“严格”

- 未知性：\(k=l=2\) 时，\(d_2(n)d_2(n+2)\) 的 AP 一致渐近（尤其是所有
  \(q\le x^\theta\) 平均）远超 Walsh 定理 1.1 的全局光滑情况；它至少会通过
  上面的 \(c_k\) 线路蕴含孪生素数，所以不能期待它是比孪生更弱的问题。
- 若仅对大的 \(q\) 有“逐点固定 \(q\)”的渐近但没有平均，无法对 (3.2)
  的 \(\lambda\) 二次型求和；本报告把它列为必须。
- 仅假设“Walsh in AP + theta”但不规定平均/光滑权一致，不足以形式化
  推出 (5.6)——这一点必须保留；它不是本文已证明的无条件定理。

---

## 6. 新 lemma/proof 与已知 no-go 的界线

**本报告真正新写出的（理论层）**：

1. §2.2–2.3 的精确奇异结构：平方自由时 \(d_k=k^{Ω}\) 有 Vandermonde
   线性检测，非平方自由时由 \(k=2d_k(p^2)-d_k(pq)\) 导致不可能；
2. §3 的 Selberg/IE 展开所需的 AP-Walsh 缺失清单；
3. §4 的误差尺度比较：Walsh 的 log-幂节省不足
   （需 \(\eta>k+l\) 或筛后 \(\eta>k+l-2\)）；
4. §5 的条件归约（APW\(\Rightarrow\)孪生），以及非平方自由 \((5.4)\) 可忽略
   的初等路线。这是新条件桥，不是现成定理。

**已知 no-go / 不能声称的**：

- 仅用 Selberg 正权（没有 AP-Walsh 型 parity-breaking 新输入）不能得到
  孪生下界；纯 Selberg 给的是上界/上界常数（parity barrier）。
- 对一般 \(z\)-rough \(n\)，\(d_k\) 有线性恒等式 (2.7)，故不能用固定
  \(c_k\) 线性检测 \(\Omega=1\)；任何说“因为 \(d_k(n)\) 是 k 的
  \(\Omega\) 次多项式所以直接线性插值即可”的说法是错误的（除非加平方自由
  或允许非线性高阶相关）。
- Walsh 定理没有 AP 一致、没有 uniform \(k,l\)、没有对 \(\Phi\) 退化的一致性；
  不能把定理 1.1 当作 AP-Walsh 或“局部”定理引用。
- 该条件结果并不证明无条件孪生素数，也不改进任何上界常数。

---

## 7. 引用与来源

- **Walsh**, *Shifted convolutions of divisor functions*,
  arXiv:2610.40439v2, 12 Nov 2026：
  - Theorem 1.1, p.2, equations (1.1)–(1.3)：本报告 (1.1) 的原文；
  - §1.2.1, pp.3–4（density model/证明机制）；
  - §1.2.4, p.6：关于 h-uniform/较强误差的展望（仍非 AP）；
  - §5–§7, pp.19–41（major-arc、comparison graphs）。
- Selberg 筛/奇偶屏障：标准 Selberg 上界筛与 parity problem
  （例如 Selberg 1947；Iwaniec–Kowalski *Analytic Number Theory* 的筛法章节）。
  本轮用的是 (3.1) 的 standard Selberg majorant 与 (4.1) 的孪生预测尺度
  \(2C_2x/\log^2x\)（Hardy–Littlewood）。
- 本报告没有使用 paper \(T_{b,s}\) 的 \(V<D\) 之类无关代码/筛权；
  也没有声称任何 \(k=49\) 数值结果。
- 本地 Walsh 文本：`tmp/round20/graph/refs/walsh.txt`；PDF
  `tmp/round36_theory/walsh-2610.40439v2.pdf`（页号按该 PDF）。

---

## 8. 最终判断（一句话）

Walsh 1.1 给的是固定 \(k,l\)、固定 h、固定光滑权下的**全局**
\(d_kd_l\) 首项；它既不提供 AP-uniformity，也不提供足以压到
\(x/\log^2x\) 的 log-saving。平方自由 rough 数上可以（线性）用 d_k 检测
Ω=1，但一般 rough 数上有 (2.7) 的精确线性障碍；Selberg 正权展开需要
AP/大筛-uniform Walsh 这一额外输入。把这一输入以及标准筛法记账加上去，
可以得到一个**严格的条件归约**（任意正 AP level θ 足够，非平方自由项
可用 (5.4) 压掉）；但在没有该新输入时，Walsh 定理 + Selberg/parity
detection **不能**证明孪生素数，也不能给出达到 \(x/\log^2x\) 的严格减少。
