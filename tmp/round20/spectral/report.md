# Round 20 / spectral

## 固定移位 \(d_2(n)d_2(n+g)\) 的局部相关：谱/双线性候选审计

**结论：BLOCKED；没有新的无条件 \(\varepsilon\)-推进。**  
三个自然原型都不能从当前已发表的谱大筛、Kuznetsov/Kloosterman 估计或 MRSTT 模型直接推出 S3 的可接受目标。把其中两个关键推断写成“命题”时，它们是 **FALSE**（下面给出反例），而不是只缺一个技术步骤。没有修改公共 `docs/`。

这里把 S3 写成以下三个目标之一；三者都固定非零整数 \(g\)，允许隐含常数依赖 \(g\)。

\[
S_g(x,H):=\sum_{x<n\le x+H}d(n)d(n+g),\qquad d=d_2 .
\]

* **(T1，全 \(x\))** 对每个固定 \(0<\delta<1/3\)、每个 \(x\in[X,2X]\)、每个 \(H\ge X^{2/3-\delta}\)，
  \[
  S_g(x,H)=H P_g(\log X)+o\bigl(H(\log X)^2\bigr),
  \]
  其中 \(P_g\) 的首项是 \(\frac{\sigma_{-1}(g)}{\zeta(2)}(\log X)^2\)。
* **(T2，统一 shift)** 在 \(H\ge X^{2/3+\varepsilon}\) 时，把 T1 型的渐近式统一到某个 \(1\le |g|\le X^{20/27+\delta}\)（而不只是 \(20/27\)）。
* **(T3，a.e. \(x\))** 对固定 \(g\)，在逐二进意义下（即每个 \(X\) 的 \([X,2X]\) 中例外集为 \(o(X)\)），把已有的 \(H\ge X^{3/4+\varepsilon}\) 边界严格推进；特别地，做到 \(H\ge X^{2/3-\delta}\) 即满足要求。

下文的 “a.e.” 明确指 `对每个 X，在 [X,2X] 中除去 o(X) 的 x`。若要求从某个大 \(x\) 起对 Lebesgue-a.e. \(x\) 成立，需对二进尺度求和（Borel–Cantelli），要求更强；这一点在 §2 也注明。

---

## 1. 立即的基线核对

固定 \(g\ne0\)，令
\[
D_g(t):=\sum_{1\le n\le t}d(n)d(n+g)=tP_g(\log t)+E_g(t),
\]
其中 \(P_g\) 是二次多项式，首项系数为 \(\sigma_{-1}(g)/\zeta(2)\)。Deshouillers–Iwaniec (1982) 给固定 \(g\) 的
\[
E_g(t)\ll_{g,\varepsilon}t^{2/3+\varepsilon}.
\]
Motohashi (1994) 的谱公式给同一误差在 \(1\le |g|\le X^{20/27}\) 上统一。P236 只在
\(H\ge X/(\log X)^{2-\eta}\) 上给 \(S_g(x,H)\) 的全 \(x\) 渐近式，因此比 T1/T2/T3 都远弱。

对区间 \(I=(x,x+H]\)，直接做差：
\[
S_g(x,H)=D_g(x+H)-D_g(x)
=H\bigl(P_g(\log x)+P_g'(\log x)\bigr)
+O\!\left(\frac{H^2}{x}\log^2x\right)
+E_g(x+H)-E_g(x). \tag{1.1}
\]
固定 \(g\) 时，\(H^2\log^2x/x=o(H\log^2X)\) 对所有 \(H\le X\) 都成立。因此：

1. 用 DI 的全局误差，最多推出 \(H\gg X^{2/3+\varepsilon}/\log^2X\) 的 **全 \(x\)** 渐近式。它只到
   \(H\gtrsim X^{2/3+\varepsilon}\)，达不到 T1 的 \(H\ge X^{2/3-\delta}\)；而且它只是把已有全局渐近式做差，按任务口径没有新颖性。
2. Heath-Brown (1979) 的二阶矩
   \[
   \int_Y^{2Y}|E_g(t)|^2\,dt\ll_{g,\varepsilon}Y^{5/2+\varepsilon} \tag{1.2}
   \]
   给出逐二进 a.e. 的
   \[
   E_g(t)\ll_{g,\varepsilon}t^{3/4+\varepsilon}.
   \tag{1.3}
   \]
   证明只是 Markov：对 \(D=X^{3/4+2\varepsilon}\)，
   \(|E|>D\) 的测度 \(\ll X^{5/2+\varepsilon}/X^{3/2+4\varepsilon}=o(X)\)。
   代入 (1.1) 得到 a.e. \(x\) 的 \(H\ge X^{3/4+\varepsilon}\) 短区间渐近式。这正是题目要求超越的旧边界。
3. 若把 “a.e.” 解释成全 Lebesgue 意义，则 (1.2) 的二进 Markov 损失必须换成可求和的阈值：
   \(|E_g(t)|>t^\lambda\) 的测度至多 \(t^{5/2+\varepsilon-2\lambda}\)，对二进 \(t\) 求和要
   \(\lambda>5/4+\varepsilon/2\)。所以全 a.e. 版本的二阶矩结论不能覆盖任何 \(H\le X\) 的短区间。下文 T3 均按较弱的逐二进解释。

这两条是严格的已知推论，**不是新结果，也不能算 S3**。

---

## 2. 谱大筛 / Kuznetsov：已经用在旧结果里，且只有 shift-average

令 \(E_g(t)=D_g(t)-tP_g(\log t)\)。Ivić–Motohashi (1995) 用谱大筛证明了（固定 \(X\)，\(F\le X^{1/2-\varepsilon}\)）
\[
\sum_{1\le |g|\le F}|E_g(X)|^2
   \ll_{\varepsilon}F^{1/3}X^{4/3+\varepsilon}, \tag{2.1}
\]
\[
\sum_{1\le |g|\le F}\left(\int_X^{2X}E_g(t)\,dt\right)^2
   \ll_{\varepsilon}F\,X^{3+\varepsilon}. \tag{2.2}
\]
第一式在 \(F=1\) 时就是点态误差 \(X^{2/3+\varepsilon}\)，也就是 DI 的指数；它没有给任何更小的固定 \(g\) 误差。从 (2.1) 用 Cauchy–Schwarz 抽出单个 \(g\) 只会得到
\[
|E_g(X)|\le\left(\sum_{h\le F}|E_h(X)|^2\right)^{1/2}
   \ll F^{1/6}X^{2/3+\varepsilon},
\]
随 \(F\) 变坏。它只能说明大多数 \(g\le F\) 的 RMS 误差较小，不能推出某一个固定 \(g\)（尤其是 \(g=2\)）更小。

(2.2) 是被积的带符号误差 \(\int E_g\)，不是 \(\int |E_g|^2\)，不能代入 Markov 得到短区间阶矩。

### 2.1 要突破 a.e. 边界，缺少的是什么

如果对某个固定 \(g\ne0\) 有更好的二阶矩
\[
\int_X^{2X}|E_g(t)|^2\,dt\ll_{g,\varepsilon}X^{2+\beta+\varepsilon},
\qquad \beta<\frac12, \tag{2.3}
\]
则逐二进 Markov 给 a.e. \(E_g(t)\ll X^{(1+\beta)/2+\varepsilon}\)，于是 (1.1) 给
\[
H\ge X^{(1+\beta)/2+2\varepsilon}\quad\text{时的 a.e. 短区间渐近式}.
\]
当前 (1.2) 是 \(\beta=1/2\)，对应 \(H\ge X^{3/4+\varepsilon}\)。要到达 T3 的
\(H=X^{2/3-\delta}\)，需
\[
\beta<\frac13-2\delta.
\]
换言之，**缺少的正是 fixed-shift \(x\)-二阶矩从 \(X^{5/2}\) 到任意 \(X^{5/2-\eta}\) 的改进**。  
谱大筛 (2.1) 是 \(g\)-求和；它没有给出 (2.3) 的 fixed \(g\) 版本。Kuznetsov 公式本身是 DI/Motohashi 已经使用的输入，不是尚未使用的更强估计。

### 2.2 T1/T2 还缺什么

* 对 T1，足够的是点态
  \[
  E_g(t)\ll t^{2/3-\delta} \quad(g\ \text{固定})
  \tag{2.4}
  \]
  （至少对所有端点成立），或在短区间上直接做到同样的指数。现有固定 \(g\) 的点态指数就是 \(2/3+\varepsilon\)；没有已发表的谱大筛给出 \(2/3-\delta\)。
* 对 T2，要使 (1.1) 在 \(H\ge X^{2/3+\varepsilon}\) 时仍成立，需要
  \[
  |E_g(X)|\ll X^{2/3+\varepsilon'}
  \quad\text{对所有 }1\le |g|\le X^\theta,\ \theta>20/27
  \tag{2.5}
  \]
  的统一估计。Ivić–Motohashi 的 (2.1) 在 \(F=X^\theta\) 只给 RMS
  \(X^{2/3-\theta/3}\)；从它之到每个 \(g\) 的最大值最多回到 \(X^{2/3+\theta/6}\)，比统一目标差。Motohashi 的单点估计到 \(20/27\)，大筛只改进了“平均 shift”，没有延长“每个 shift”的范围。

**本节判定：** 直接把 Kuznetsov/谱大筛套在旧误差上，或其他已知的谱二阶矩上，不产生新的 (2.3)/(2.4)/(2.5)。把 (2.1) 的 shift 平均结论当成固定 \(g\) 的结论是逻辑上的 FALSE；见 §4 的函数反例。

### 2.3 固定移位算子本身是平凡的

在 \(I\) 上定义
\[
U_g^{(I)}f(n):=\mathbf 1_I(n)f(n+g).
\]
则 \(S_g(x,H)=\langle d,U_g^{(I)}d\rangle\)。\(U_g^{(I)}\) 是一个部分等距（把区间上的函数送到平移后的区间），所有非零奇异值都是 \(1\)。因此只看这个算子的算子范数不能产生任何相消；相消必须来自乘法算子 \(M_d\)（或 \(d\) 的 Dirichlet 卷积结构）的谱分解，而这一步正是移位卷积/行列式曲面/Kuznetsov 已经处理的同一对象。把 \(U_g\) 当成新的“谱算子”而不对 \(M_d\) 给出新的谱估计，只是重命名问题。

---

## 3. 原型一：Ganguly–Guria 行列式曲面 + 乘积薄片

Ganguly–Guria 的行列式曲面定理处理的是**方盒**（sharp 或光滑）
\[
\mathcal S_g(Y)=\#\{a,b,c,d\in[-Y,Y]:ad-bc=g\},
\qquad
\#\{|a|,|b|,|c|,|d|\le Y\},
\]
不是双曲薄片
\[
\mathcal H_{g,X,H}:=\{(a,b,c,d):ad-bc=g,\ X<ad\le X+H\}. \tag{3.1}
\]
两者的几何形状不同：

* 方盒主项 \(\asymp_gY^2\)；sharp 版本误差
  \(O(|g|^\theta Y^{3/2+\varepsilon})\)（\(\theta\le 7/64\)），光滑版本
  \(O(|g|^\theta Y^{1+\varepsilon})\)。带任意序列权 \(\alpha(a)\) 的 Theorem 1.2 误差是
  \(O(\max(Y^{5/3},|g|)Y^\varepsilon)\)。
* 我们的 \(S_g(x,H)\) 是 \(d(n)d(n+g)\) 在 \(n\) 的区间上的和，主项是
  \(H\sum_{d|g}d^{-1}\log^2X\)，即 \(X\log^2X\) 的量级；变量没有统一的 \(Y\) 上界。\(g\) 固定而 \(a,d\) 可分别到 \(1\) 和 \(X\) 的量级。

### 3.1 为什么“取 \(Y=\sqrt X\)”不是目标

若只取所有四元都 \(\le Y=\sqrt X\) 的平衡盒，其计数是 \(O(X)\)（更准确地说主项为常数乘 \(X\)），而
\[
S_g(X):=\sum_{n\le X}d(n)d(n+g)\asymp_g X(\log X)^2.
\]
平衡方盒漏掉一个 \((\log X)^2\) 因子。因此把 \(\mathcal S_g(\sqrt X)\) 当作 S3 的模型会丢掉全部主对数增长；这个等式/替换是 FALSE。乘性除数配对中真正产生 \((\log X)^2\) 的正是 \(a,d\) 尺度不平衡的薄片。

### 3.2 把双曲区分割成二进盒的误差

\(ad\in[X,2X]\) 迫使我们考虑所有二进尺度 \(A\sim a,D\sim d\)，且 \(A D\asymp X\)。其中必有
\[
\max(A,D)\ge\sqrt X,
\]
并且存在尺度不平衡的盒子，例如 \(a\asymp X,d\asymp1\)（或对称情形），其最大边长为 \(X\)。

* 若用光滑 GG 误差 \(O(M^{1+\varepsilon})\)（盒子边长 \(M\)），这些角落盒各自贡献的**已发表误差上界**就是 \(O(X^{1+\varepsilon})\)；sharp 版本给 \(M^{3/2+\varepsilon}=X^{3/2+\varepsilon}\)。把所有这些上界相加，已远超 \(X^{2/3}\)（这并不是声称真实误差有下界，而是说 GG 定理不能把这些项压到目标以下）。
* 若只保留最大边长 \(\lesssim X^{2/3-\delta}\) 的盒子，则漏掉一个除数尾部区域；要补上它必须做 \(d(n)\) 的 Dirichlet 双曲/除子切换。该切换的 CRT 误差是 \(O(X)\)（P236 的实际计算），不能达到 \(X^{2/3-\delta}\)，更不用说 \(H\) 的短区间相对误差。
* 任意序列权版本（Theorem 1.2, 误差 \(Y^{5/3+\varepsilon}\)）只允许权依赖一个变量，不能表达
  \(1_{X<ad\le X+H}\) 这种依赖乘积 \(ad\) 的截断。要处理乘积薄片，需要一个新的各向异性（矩形 \(A\times B\times C\times D\)）或乘积 Fourier 权重
  \(e(\xi ad)\) 的谱定理；Ganguly–Guria 的陈述没有给出这种统一误差。
* sharp Theorem 1.1 还要求 \( |g|=O(Y^{1/3})\)：若取 \(Y\asymp X\)，只到
  \(|g|\le X^{1/3}\)，远小于 Motohashi 的 \(X^{20/27}\)。光滑 Theorem 1.6 去掉了这个 \(g\)-范围限制，但代价是 \(Y^{1+\varepsilon}\) 的误差，仍不能在小误差下覆盖 T2。

**本节判定：** 行列式曲面谱分解是正确、漂亮的重整化，但在双曲薄片上没有可直接调用的误差估计；把它误当作方盒计数会丢失 \((\log X)^2\)，逐盒求和又会遇到 \(M\) 直到 \(X\) 的角落误差。它是 **BLOCKED**，不是 S3 的新定理。

---

## 4. 原型二：MRSTT 近似模型 + 固定 \(g\) 交叉项

取 Matomäki–Radziwiłł–Shao–Tao–Teräväinen (Invent. Math. 2026, arXiv:2411.05770) 的 \(d_2^\sharp\)。对 \(k=2\) 有
\[
d_2^\sharp(n)=\sum_{\substack{m\le R^2\\m\mid n}}P_m(\log n),
\qquad R=X^{\varepsilon/20},
\]
其中 \(P_m\) 是次数至多 \(1\) 的多项式（见该文 (1.1)–(1.2)）。令
\[
e(n):=d(n)-d^\sharp(n).
\]
该文 Theorem 1.1(iii)/(v) 与 Theorem 1.3(iii) 给出：

* 对 \(H\ge X^{1/3+\varepsilon}\)，逐二进 a.e. \(x\)，存在只依赖 \(\varepsilon\) 的 \(c=c_{2,\varepsilon}>0\)，使
  \[
  \|e\|_{U^s(I)}\le X^{-c}
  \tag{4.1}
  \]
  对每个固定 \(s\) 成立（在文中 \(s=2\) 的定量形式尤其明确）；
* 对 \(H\ge X^{\varepsilon}\)，更强但只到 \(o(1)\)：
  \[
  \|e\|_{U^s(I)}=o\bigl(\log X\bigr).
  \tag{4.2}
  \]

这里 \(I=(x,x+H]\)，Gowers 范数按该文对 \(\|1_I\|_{U^s}\) 归一化。

### 4.1 精确展开

\[
\begin{aligned}
S_g(x,H)
={}&\sum_{n\in I}d^\sharp(n)d^\sharp(n+g)\\
&+\sum_{n\in I}e(n)d^\sharp(n+g)
 +\sum_{n\in I}d^\sharp(n)e(n+g)
 +\sum_{n\in I}e(n)e(n+g).
\end{aligned} \tag{4.3}
\]
第一项是有限同余系统
\[
m_1\mid n,\qquad m_2\mid n+g,
\]
可解当且仅当 \((m_1,m_2)\mid g\)；此时模数是 \(\operatorname{lcm}(m_1,m_2)\)，可直接用 CRT 算主项和 \(O(\operatorname{lcm}(m_1,m_2))\) 的逐个误差。因为 \(m_1,m_2\le R^2\)，项数 \(R^4=X^{O(\varepsilon)}\)，这一项原则上可闭合；它给的是 \(d^\sharp\) 的局部主项，而不是原始 \(d_2\) 的交叉项。

问题全部在 (4.3) 的后三项。MRSTT 只给 \(e\) 的 \(U^s\)-小性；它没有给 \(e\) 的 \(L^1\)/\(L^2\) 小性，也没有给“固定移位 \(g\) 的自相关”小性。

### 4.2 为什么 \(U^s\) 不能控制固定乘子（明确的 FALSE 推断）

一个常见的错误推断是
\[
\left|\mathbb E_I e(n)b(n+g)\right|
\le C\|e\|_{U^2(I)}\|b\|_\infty. \tag{4.4}
\]
这是 **FALSE**，即使 \(e,b\) 都有界。取 \(e\) 为区间 \(I\) 上的随机 \(\pm1\) 序列（或任一 Fourier 四阶矩小的有界序列），并取
\(b(n)=e(n-g)\)。在循环模型上，
\[
\|e\|_{U^2(I)}\asymp H^{-1/4},\qquad
\frac1{|I|}\sum_{n\in I}e(n)b(n+g)=\frac1H\sum_{n\in I}|e(n)|^2=1.
\]
于是 \(\mathbb E_I e(n)b(n+g)=1\not\le C H^{-1/4}\|b\|_\infty\)。因此 (4.4) 失败；截断
\(d(n+g)\mathbf1_{d(n+g)\le K}\) 后虽把乘子变成有界，但该界必须乘 \(K\)，而 \(K\) 要随 \(X\) 增长来截断除数尾部，正好抵消 \(X^{-c}\) 的可用性。这是“unbounded divisor weight”的具体失效点。

若只用 \(U^2\) 控制 \(\mu\) 的 fixed shift，也同样不够。对长度为 \(H\) 的区间，令
\(C_I(h):=\sum_{n,n+h\in I}f(n)\overline{f(n+h)}\)，则精确地（相差绝对常数）
\[
\|f\|_{U^2(I)}^4=\frac{1}{H^3}\sum_{|h|\le H}|C_I(h)|^2,\qquad
\frac{|C_I(g)|}{H}\le H^{1/2}\|f\|_{U^2(I)}^2. \tag{4.5}
\]
所以 \(U^2(I)=o(1)\) 只给 fixed-\(g\) 相关 \(o(H^{1/2})\)，没有 \(o(1)\)。若使用 (4.1) 的幂节省 \(X^{-c}\)，要覆盖 \(H=X^{2/3}\) 还需
\[
c>\frac16
\]
（要覆盖所有 \(H\le X\) 则需 \(c>1/4\)）。MRSTT 只声明存在 \(c>0\)，没有给出这个下界；其证明中的 \(c\) 可能远小。故不能合法地把它当成固定移位相消定理。

### 4.3 一个具体的 \(U^2\) 反例（排除“平均 shift 小 \(\Rightarrow\) 某一个 shift 小”）

在循环群 \(\mathbb Z/H\mathbb Z\) 上取
\[
f(n)=\frac1{\sqrt M}\sum_{j=0}^{M-1}e\!\left(\frac{jn}{H}\right),
\qquad 1\ll M\ll H,\quad M\to\infty .
\]
按归一化 Fourier 坐标 \(\widehat f(j)=1/\sqrt M\)（\(0\le j<M\)）：
\[
\|f\|_{U^2}^4=\sum_{j=0}^{M-1}|\widehat f(j)|^4=\frac1M,
\qquad \|f\|_{U^2}=M^{-1/4}\longrightarrow0.
\]
但其在 \(h=1\) 的自相关为
\[
\frac1H\sum_n f(n)\overline{f(n+1)}
=\frac1M\sum_{j=0}^{M-1}e\!\left(-\frac jH\right)
=\frac{\sin(\pi M/H)}{M\sin(\pi/H)}
\longrightarrow1
\quad(M/H\to0).
\]
因此，一个函数可以有 \(U^2\to0\) 而某个固定非零移位的相关仍趋于 1。MRSTT 的 \(U^s\) 小性不能单独排除固定 \(g\)；必须另有关于固定移位的 \(L^\infty\) 或加权大筛信息。这个反例不是声称真实的 \(\mu\) 或 \(d_2-\sharp\) 有这个行为；它严格证明了从已发表假设到固定 \(g\) 的推理链是 FALSE。

### 4.4 最近的 “almost all short intervals” 结果也不覆盖固定 \(g\)

Pliego–Sun–Wang（arXiv:2503.02962）在 \(H_1\ge(\log X)^{\Phi(X)}\)、
\((\log X)^{1000k\log k}\le H_2\le H_1^{1-\varepsilon}\) 下证明的是
\[
\sum_{x\sim X}\sum_{0<|h|\le H_2}
\left|\sum_{x<n\le x+H_1}d_k(n)d_l(n+h)-\text{主项}\right|
=o\bigl(XH_1H_2(\log X)^{k+l-2}\bigr).
\]
这里求和是对 \(h\) 的；它给“大多数 \(h\)”或 \(h\)-平均，不给固定的 \(h=2\)。而且 \(H_2\) 是短区间以外的第二平均变量，和 S3 的固定 \(g\)、短 \(n\)-区间是交换了两个变量。对固定的 \(g\)，从总误差除以 \(H_2\) 仍差 \(H_2\) 个对数因子。这个结果不能替代 S3，也不能被误引为固定 shift 的 T3。

**本节判定：** 近似模型 + CRT 能算出 \(d^\sharp d^\sharp\) 项，但固定 \(g\) 的交叉项
\(e(n)d(n+g)\) 与 \(e(n)e(n+g)\) 仍是缺口；MRSTT 的 \(U^s\) 平均估计在固定 shift 上损失 \(H^{1/2}\)，在无界除数权上又不能用。**BLOCKED**。

---

## 5. 如果一定要写“候选命题”，它们应精确是这些

下面不是把猜想当输入；它们只是把上述阻塞点写成可检验的充分条件，**均未证明**。

### C1（fixed-shift 二阶矩）
存在固定 \(g\ne0\) 及 \(\beta<1/2\)（为 T3 的 \(2/3\) 目标甚至需 \(\beta<1/3\)），使
\[
\int_X^{2X}|E_g(t)|^2\,dt\ll_{g,\varepsilon}X^{2+\beta+\varepsilon}.
\]
它 **蕴含** 逐二进 a.e. \(H\ge X^{(1+\beta)/2+2\varepsilon}\) 的短区间渐近式（Markov + (1.1)）。已有值为 \(\beta=1/2\)（Heath-Brown 1979）。

### C2（fixed-shift 点态改进）
存在 \(\delta>0\) 使每个固定 \(g\ne0\) 成立
\[
E_g(t)\ll_{g,\varepsilon}t^{2/3-\delta+\varepsilon}.
\]
它足以推出 T1（用 (1.1)）。这与 DI 的 \(2/3+\varepsilon\) 相比是一个实质的全局误差突破，现有文献没有。

### C3（shift-uniform continuation）
存在 \(\theta>20/27\) 及 \(\delta>0\)，使
\[
\max_{1\le |g|\le X^\theta}|E_g(X)|\ll_{\varepsilon}X^{2/3-\delta+\varepsilon}.
\]
它足以推出 T2。Motohashi 只到 \(\theta=20/27\); Ivić–Motohashi 的 (2.1) 只在 \(g\)-平均意义下有效。

### C4（MRSTT 的固定左乘子大筛）
对 \(I=(x,x+H]\)、\(e=d_2-d_2^\sharp\) 以及 \(X^\varepsilon\le H\le X\)，有
\[
\left|\sum_{n\in I}e(n)d_2(n+g)\right|
\ll_{g,\varepsilon}X^{-\eta}H\log^2X
\]
或至少带截断的二阶矩版本，其中 \(g\ne0\) 固定。若能证明 C4，且
\(e(n)e(n+g)\) 项也有 \(o(H\log^2X)\) 界，则 MRSTT 路线可以闭合。但 MRSTT (1.9)/(4.1) 给的是 \(e\) 对 **nilsequence** 的 \(U^s\)-小性，不是 C4；§4.2–§4.3 给出从前者推出后者的反例。C4 本身需要新的“固定移位加权大筛”，目前没有。

---

## 6. 与已有文献的最短比较

| 对象 | 已发表/可直接推出 | 是否满足 S3 |
|---|---|---|
| 固定 \(g\) 全局 \(D_g(X)\) | DI 1982: \(E_g(X)\ll X^{2/3+\varepsilon}\) | 否；只是旧基线 |
| 固定 \(g\)、统一到 \(g\le X^{20/27}\) | Motohashi 1994: 同一误差 | 否；T2 要严格超过 \(20/27\) |
| 固定 \(g\) 短区间、全 \(x\) | 由 DI 做差只到 \(H\gtrsim X^{2/3+\varepsilon}\) | 否；弱于 T1 |
| 固定 \(g\) 短区间、a.e. \(x\) | Heath-Brown 1979 二阶矩给 \(H\gtrsim X^{3/4+\varepsilon}\) | 否；题目明确要求推进此界 |
| \(g\)-平均 | Ivić–Motohashi 1995: (2.1) | 否；只对平均 shift |
| 局部二元除数、几乎处处 \(h\) | Pliego–Sun–Wang, arXiv:2503.02962 | 否；平均 \(h\)，不是固定 \(g\) |
| MRSTT 短区间 Gowers | Matomäki–Radziwiłł–Shao–Tao–Teräväinen, Invent. Math. 2026 | 给 \(U^s\) 小性，但不等于固定 shift 相关 |
| 行列式曲面方盒 | Ganguly–Guria, arXiv:2410.04637 | 几何/误差均不匹配双曲薄片 |

**最终判定：** 以现有公开无条件定理，找不到一个可严格调用、尚未被 DI/Motohashi 覆盖的 Kuznetsov/Kloosterman/谱大筛估计来实现 T1–T3；三个原型的自然改写分别阻塞于
fixed-shift 二阶矩（C1）、固定 \(g\) 与平均 \(g\) 的量化（C3）、以及 \(U^s\)-平均无法控制固定移位/无界 Div 权（C4）。若报告为已完成 S3 或宣称新的 \(\varepsilon\)-推进，则为 **FALSE**；作为研究状态应为 **BLOCKED**。

---

### 主要引用

1. J.-M. Deshouillers and H. Iwaniec, *An additive divisor problem*, J. London Math. Soc. (2) **26** (1982), 1–14. DOI: 10.1112/jlms/s2-26.1.1.
2. D. R. Heath-Brown, *The fourth power moment of the Riemann zeta function*, Proc. London Math. Soc. (3) **38** (1979), 385–422; 其中包含固定移位的二阶矩 (1.2)。DOI: 10.1112/plms/s3-38.3.385.
3. Y. Motohashi, *The binary additive divisor problem*, Ann. Sci. Éc. Norm. Supér. (4) **27** (1994), 529–572. DOI: 10.24033/asens.1700.
4. A. Ivić and Y. Motohashi, *On some estimates involving the binary additive divisor problem*, Quart. J. Math. Oxford Ser. (2) **46** (1995), 471–483; (2.1)–(2.2). DOI: 10.1093/qmath/46.4.471; summary: https://zbmath.org/pdf/00867856.pdf.
5. S. Ganguly and R. Guria, *Lattice points on determinant surfaces and the spectrum of the automorphic Laplacian*, arXiv:2410.04637v3 (2026), https://arxiv.org/abs/2410.04637.
6. K. Matomäki, M. Radziwiłł, X. Shao, T. Tao and J. Teräväinen, *Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*, Invent. Math. **244** (2026), 967–1091; arXiv:2411.05770, https://arxiv.org/abs/2411.05770.
7. J. Pliego, Y.-C. Sun and M. Wang, *Local divisor correlations in almost all short intervals*, arXiv:2503.02962 (2025/26), https://arxiv.org/abs/2503.02962.
8. P236 in the project ledger (near-full interval only), `docs/ROUND88-p228-erratum-nearfull-asymptotic.md`; P228's reversed-rate proof is withdrawn there.
