# 轮报 #87（goal round 22）：minorant 的 \(g=1\) 常数的 \(p\)-进奇异级数识别（P235）

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：证明 P232 中的 Euler 乘积常数 \(C_{k,\ell}\) 恰好等于移位 \(h=1\) 的局部奇异级数 \(\mathfrak S_{k,\ell}(1)\)，从而把任意阶 minorant 下界与 Hardy–Littlewood 型主项精确对齐：截断 minorant 保留了 \(2^{-(k+\ell-2)}\) 的主常数。

## Stage 1：现状审计与缺口

- P232 给出任意阶 \(d_kd_\ell\) 下界，常数
  \[
  C_{k,\ell}=\prod_p(1-r_{p,k}r_{p,\ell}),\qquad
  r_{p,k}=1-(1-1/p)^{k-1}.
  \]
- 近期预印本 Walsh arXiv:2610.40439v2 给出所有固定 \(k,\ell\ge1\) 的完整主项渐近（依赖未评审手稿 [38]）；其 \(h=1\) 奇异级数由 \(p\)-进积分定义。我们**不依赖其定理**，只核对局部因子。
- 缺口：\(C_{k,\ell}\) 是否正是 \(\mathfrak S_{k,\ell}(1)\)？这决定 minorant 下界距主常数差什么因子。

## Stage 2：局部计算

对固定素数 \(p\)，令 \(x=1-1/p\)，计算
\[
 I_p=\int_{\mathbb Z_p}d_k(p^{v_p(u)})d_\ell(p^{v_p(u+1)})\,du.
\]
将 \(u\) 分成：\(p\mid u\)、\(u\) 为单位且 \(p\mid u+1\)、以及 \(u\bmod p\notin\{0,-1\}\)，三类。由
\[
 d_k(p^a)=\binom{a+k-1}{k-1},\quad
 \sum_{a\ge0}\binom{a+k-1}{k-1}p^{-a}=x^{-k},
\]
得
\[
 I_p=x^{1-k}-x+x^{1-\ell}-x+(1-2/p)
 =x^{1-k}+x^{1-\ell}-1.
\]

## Stage 3：命题 P235

**命题 P235.** 对所有固定 \(k,\ell\ge2\)，
\[
 \mathfrak S_{k,\ell}(1)
 =\prod_p(1-p^{-1})^{k+\ell-2} I_p
 =\prod_p(1-r_{p,k}r_{p,\ell})=C_{k,\ell}.
\]

快检：\(p=2,k=\ell=2\) 给局部因子 \(1-1/4=3/4\)；\(p=2,k=3,\ell=2\) 给 \(1-(3/4)(1/2)=5/8\)。常数均为正。只用了局部积分恒等式，不依赖 Walsh 的全局渐近陈述。

## Stage 4：证明

由
\[
 x^{k+\ell-2}I_p
 =x^{\ell-1}+x^{k-1}-x^{k+\ell-2}
 =1-(1-x^{k-1})(1-x^{\ell-1})
 =1-r_{p,k}r_{p,\ell},
\]
对 \(p\) 取乘积即得。于是 \(g=1\) 时 P232 的 minorant 下界常数为
\[
 \frac{\mathfrak S_{k,\ell}(1)}{2^{k+\ell-2}(k-1)!(\ell-1)!},
\]
即相对预期奇异级数主项恰少 \(2^{-(k+\ell-2)}\)。这是 cutoff \(Y=\sqrt H\) 的自然损失。

## Stage 5：归档、验证、下一轮

- 论文 `docs/papers/short-interval-all-divisor-correlations.md` 新增 §6 / Proposition 6.1；补充 Walsh 预印本引用 [W]。
- REPORT 新增 P235，台账 265→266；README 与覆盖图更新。
- 独立 Referee 审计：**ACCEPT，无需修正**。核对 \(p\)-进测度分拆（\(v_p(u)=a\) 测度 \(x p^{-a}\)，中间测度 \(1-2/p\)，总和1）、\(d_k(p^0)=1\)、生成函数、\(I_p=x^{1-k}+x^{1-\ell}-1\) 的符号、绝对收敛及 Walsh 式(1.2)的归一化；并确认 \(k=\ell=2\) 给 \(1/\zeta2\)。审计 `tmp/round87/audit.md`。
- 自动验证：站点重建与文档/站点守卫复跑（见提交）。
- **下一轮**：此恒等式将“真实主项常数”与“minorant 常数”精确对齐，剩余缺口 \(2^{-K}\) 来自截断。下一步应直接处理被截掉的大除子贡献；若做不到，至少可将此作为障碍的显式定量形式。
