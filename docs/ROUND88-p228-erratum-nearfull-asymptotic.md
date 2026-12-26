# 轮报 #88（goal round 2）：P228 的指数方向错误与近全长区间的修正渐近（P236）

**日期**：2026-12-25　**执行**：Prover + 自审  
**定位**：不是新突破。上一轮已否决 minorant 系列作为“实质进展”的定位；本轮对其中唯一声称给出真实 \(d_2\) 上界的 P228 做误差复核，发现关键指数方向写反，原证明失效，并给出一个正确但范围较弱的两侧渐近式。

## Stage 1：现状审计与唯一障碍

P228（ROUND79）声称：对任意固定 \(\delta\in(0,1/2)\)，

\[
H\ge X^{1/2+\delta},\quad x\in[X,2X],\quad 1\le g\le X
\]

有

\[
\sum_{x<n\le x+H}d_2(n)d_2(n+g)
\le \frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
\left(1+O_\delta\!\left(\frac1{\log X}\right)\right).
\tag{1}
\]

复核发现证明最后一步把 \(X/H\) 的单调方向用反了。取 \(Y=2\sqrt X\) 后，CRT 误差为 \(O(Y^2)=O(X)\)，相对主项的比值为

\[
\frac{X}{H(\log X)^2}.
\]

由 \(H\ge X^{1/2+\delta}\) 只能得到

\[
\frac{X}{H(\log X)^2}\le
\frac{X^{1/2-\delta}}{(\log X)^2},
\]

它随 \(X\to\infty\) 发散；原轮报写成 \(O(X^{-1/2-\delta}/\log^2X)\)，方向相反。因此原证明不成立，(1) 不能再标为已证；本轮不宣称其陈述本身已被数值反例证伪，只撤回原证明与“已证”状态。

唯一核心障碍不变：真实加性除数问题中大除子项的相消。P228 企图在 \(Y=2\sqrt X\) 处截断，误差正是被丢掉的大除子尾项；该尾项在此范围内没有理由被吸收。

## Stage 2：路径决策

不是跨领域桥梁。只用除子配对与两个不同的截断点：

\[
D_-:=\sqrt X,\qquad D_+:=2\sqrt X,\qquad
g_D(m):=\sum_{\substack{d\mid m\\d\le D}}1.
\]

当 \(m>X\) 时 \(D_-<\sqrt m\)，每个 \(d\le D_-\) 都配对 \(m/d>\sqrt m\)，故
\(d_2(m)\ge2g_{D_-}(m)\)；当 \(m\le4X=D_+^2\) 时，把 \(d>D_+\) 映到
\(m/d\le D_+\)，故 \(d_2(m)\le2g_{D_+}(m)\)。两侧使用不同的截断点，并不需要
\(Y=2\sqrt X\) 处的除子切换恒等式。该论证仍只使用初等配对和 CRT，没有使用
Kloosterman 和或谱估计，故不构成对核心障碍的突破。

## Stage 3：修正命题 P236

**命题 P236（近全长区间的二元加性除数渐近）**。对每个固定 \(0<\eta<1\)，存在 \(X_0=X_0(\eta)\)，使对所有 \(X\ge X_0\)、所有 \(x\in[X,2X]\)、所有整数 \(1\le g\le X\) 以及

\[
\frac{X}{(\log X)^{2-\eta}}\le H\le X,
\]

有

\[
\sum_{x<n\le x+H}d_2(n)d_2(n+g)
=
\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2
\left(1+O_\eta\!\left(\frac1{(\log X)^\eta}\right)\right),
\tag{2}
\]

其中常数只依赖 \(\eta\)，不依赖 \(x,H,g\)。

**对抗性快检**：

- 未使用任何未证假设，只使用 CRT、初等互素和估计并调用 \(\tau(m)\le \exp(C\log X/\log\log X)\)。
- 不触碰奇偶屏障；没有把单边下界说成渐近等式。这里确实是两侧误差都压过主项，但只在 \(H\ge X/(\log X)^{2-\eta}\) 的近全长区间。
- 退化参数：\(g\le X\)，\(\sigma_{-1}(g)\ge1\)；对任一 \(D\in[D_-,D_+]\)，取 \(K>2C\)、\(\delta=K/\log\log X\)，则 \(d\mid g,d>D^\delta\) 的尾部用 \(\tau(g)/D^\delta=o(1)\) 统一控制；\(d\le D\) 时 \(L_d=\log(D/d)\ge0\)。
- 不包含 P228 原来的 \(H=X^{1/2+\delta}\) 范围，也不声称恢复该范围。

## Stage 4：严格推导

令 \(D_-=\sqrt X\)、\(D_+=2\sqrt X\)，\(I=(x,x+H]\)。因
\(n>X\) 且 \(n+g>X\)，有 \(\sqrt n,\sqrt{n+g}>D_-\)；又
\(n+g\le4X=D_+^2\)。由两侧除子配对，

\[
d_2(m)\ge2g_{D_-}(m)\quad(m=n,n+g),\qquad
d_2(m)\le2g_{D_+}(m)\quad(m=n,n+g).
\]

于是

\[
4g_{D_-}(n)g_{D_-}(n+g)
\le d_2(n)d_2(n+g)
\le 4g_{D_+}(n)g_{D_+}(n+g).
\tag{3}
\]

对任一 \(D\in[D_-,D_+]\)，CRT 给出

\[
\sum_{n\in I}g_D(n)g_D(n+g)
=H\,T_g(D)+O(D^2),\qquad
T_g(D):=\sum_{d\mid g}\frac1d S(D/d).
\tag{4}
\]

其中

\[
S(Z):=\sum_{\substack{a,b\le Z\\(a,b)=1}}\frac1{ab},
\qquad S(Z)=0\ (Z<1),
\]

且一致地

\[
S(Z)=\frac{(\log Z)^2}{\zeta(2)}+O(1+\log Z).
\tag{5}
\]

下面在 \(D_-\le D\le D_+\) 上一致求 \(T_g(D)\)。令 \(L_d=\log(D/d)\)。由 (5)，

\[
T_g(D)=\frac1{\zeta(2)}
\sum_{\substack{d\mid g\\d\le D}}\frac{L_d^2}{d}
+O\bigl(\sigma_{-1}(g)(1+\log X)\bigr).
\tag{6}
\]

上界直接为 \(\sum_{d\le D}L_d^2/d\le(\log D)^2\sigma_{-1}(g)\)。对下界取固定常数 \(K>2C\) 并令

\[
\delta=\frac{K}{\log\log X}.
\]

当 \(d\le D^\delta\) 时 \(L_d\ge(1-\delta)\log D\)。而

\[
\sum_{\substack{d\mid g\\d>D^\delta}}\frac1d
\le \frac{\tau(g)}{D^\delta}=o(1),
\]

这里用了 \(\tau(g)\le\exp(C\log X/\log\log X)\)、\(\log D\ge\frac12\log X\)，并且 \(K>2C\) 使指数为 \((C-K/2)\log X/\log\log X\to-\infty\)。故

\[
\begin{aligned}
\sum_{\substack{d\mid g\\d\le D}}\frac{L_d^2}{d}
&\ge (1-\delta)^2(\log D)^2
   \sum_{\substack{d\mid g\\d\le D^\delta}}\frac1d\\
&=(1-o(1))(\log D)^2\sigma_{-1}(g).
\end{aligned}
\]

于是，对 \(D_-\le D\le D_+\) 与 \(g\le X\) 一致，

\[
T_g(D)=\frac{\sigma_{-1}(g)}{\zeta(2)}(\log D)^2(1+o(1))
+O\bigl(\sigma_{-1}(g)\log X\bigr),
\tag{7}
\]

由于 \(\log D=\frac12\log X+O(1)\)，

\[
4(\log D)^2
=(\log X)^2(1+O(1/\log X)),
\]

对 (3) 的下界取 \(D=D_-\)、上界取 \(D=D_+\)，代入 (4) 与 (7)，并用
\(D^2\le4X\)，得到

\[
\sum_{n\in I}d_2(n)d_2(n+g)
=\frac{\sigma_{-1}(g)}{\zeta(2)}H(\log X)^2(1+o(1))
+O(X).
\tag{8}
\]

最后

\[
\frac{X}{H(\log X)^2}\le(\log X)^{\eta-2},
\]

因 \(0<\eta<1\)，\(X=O_\eta(H(\log X)^2(\log X)^{-\eta})\)，证毕。

## Stage 5：原子化、归档判定与下一轮接口

### 原子引理

- **A1（两侧除子配对）**：\(D_-=\sqrt X\)、\(D_+=2\sqrt X\)；对 \(m>X\) 有 \(d_2(m)\ge2g_{D_-}(m)\)，对 \(m\le4X\) 有 \(d_2(m)\le2g_{D_+}(m)\)。输入：除子配对；输出：(3)。
- **A2（CRT）**：对 \(a,b\le D\)，同余组可解 iff \((a,b)\mid g\)，区间内解数
  \(=H(a,b)/(ab)+O(1)\)；输出：(4)、误差 \(O(D^2)\)。
- **A3（互素和）**：\(S(Z)=(\log Z)^2/\zeta(2)+O(1+\log Z)\)；输入：Möbius 反演；输出：(5)。
- **A4（除子尾界）**：对 \(g\le X\)、\(D\ge\sqrt X\) 与固定 \(K>2C\)，取 \(\delta=K/\log\log X\)，则 \(\sum_{d\mid g,d>D^\delta}1/d\le\tau(g)D^{-\delta}=o(1)\)；输入：标准 \(\tau(g)\) 上界；输出：下界中的 \(1-o(1)\)。
- **A5（误差吸收）**：在 \(H\ge X/(\log X)^{2-\eta}\) 下，\(X/(H\log^2X)\le(\log X)^{\eta-2}\)，与 \(O(H\sigma\log X)\) 同阶不大于 \((\log X)^{-\eta}\)；输出：(2)。

### 成果判定

- P236 是关于真实 \(d_2\) 的无条件渐近式，证明闭环，故可列为**已证引理/定理**。
- 但它只覆盖近全长区间 \(H\ge X/(\log X)^{2-\eta}\)，没有改进已知文献最优的短区间指数，也没有使用任何大除子相消的新机制；按第 3 节硬标准，**不记为实质突破**，只是 P228 的撤回后的正确修正。
- P228 原范围 \(H\ge X^{1/2+\delta}\) 的陈述未证；原证明失效，**不再作为已证上界引用**。

### 下一轮接口

下一轮仍从真实大除子尾项出发：若要覆盖 \(H=X^{1/2+\delta}\) 或直接触及加性除数猜想，就必须引入能在 \(Y=2\sqrt X\) 截断之外工作的谱/指数和相消，而不是继续改换 \(Y\) 或 minorant 权重。P236 只提供了一条可核查的边界：当误差允许被 \(H(\log X)^2\) 吸收时，两侧除子配对恰好恢复预期主常数。
