# 轮报 #84（goal round 19）：任意阶除子相关的奇异级数因子恢复（P233）

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：在 P232 任意阶统一短区间下界基础上，对较小的移位范围 \(g\le X^{\varepsilon\theta}\)，用 gcd 分解恢复奇异级数因子 \(\sigma_{-1}(g)\)，并纠正 P232 对 P227（一般 \(g\)）的过强比较。

## Stage 1：现状审计与瓶颈

- P232：对任意固定 \(k,\ell\ge2\)，有
  \[
  \sum_I d_k(n)d_\ell(n+g)\ge
  c_{k,\ell}\theta^{K}H(\log X)^K-o(H(\log X)^K),
  \]
  \(K=k+\ell-2\)，但主常数不含 \(g\) 的奇异级数因子。
- P227 在 \(k=\ell=2\) 时对一般 \(g\) 有额外因子 \(\sigma_{-1}(g)\)，所以在 \(g>1\) 时 P227 更强，P232 只在 \(g=1\) 恢复其极限常数。
- 瓶颈：如何在不丢正确阶的前提下，把 CRT 主和中 gcd 条件 \((a,b)\mid g\) 的贡献按 \(d=(a,b)\mid g\) 分解并恢复 \(\sigma_{-1}(g)\)。

## Stage 2：桥梁设计（gcd 分层）

把满足 \((a,b)\mid g\) 的互素和按 \(d=(a,b)\mid g\) 分层：
\[
 a=da',\quad b=db',\quad (a',b')=1.
\]
此时
\[
 \frac{d}{ab}=\frac1{d\,a'b'},\qquad
 d_{k-1}(da')\ge d_{k-1}(a'),\quad
 d_{\ell-1}(db')\ge d_{\ell-1}(b').
\]
因此第 \(d\) 层的贡献至少为 \(\frac1d S_{k,\ell}(Y/d)\)，对 \(d\mid g\) 求和得到 \(\sigma_{-1}(g)\) 因子。

## Stage 3：命题 P233

固定 \(k,\ell\ge2\)，\(0<\theta<1\)，\(0<\varepsilon<1/2\)，令
\(\delta=\varepsilon\theta\)。对所有充分大 \(X\)、所有
\(X^\theta\le H\le X\)、一切 \(x\in[X,2X]\)、一切
\(1\le g\le X^\delta\)，有
\[
 \sum_{x<n\le x+H}d_k(n)d_\ell(n+g)
 \ge
 \left(c_{k,\ell}(1-2\varepsilon)^K\theta^K\sigma_{-1}(g)-o(1)\right)
 H(\log X)^K,
 \tag{3.1}
\]
其中 \(K=k+\ell-2\)，\(c_{k,\ell}\) 为 P232 的 Euler 乘积常数。

对抗性快检：

- \(d_{k-1}(da')\ge d_{k-1}(a')\) 由素数幂指数上的二项式系数单调性成立；
- \(g\le X^{\varepsilon\theta}\Rightarrow d\le g\le Y^{2\varepsilon}\)，故 \(Y/d\ge Y^{1-2\varepsilon}\to\infty\)，P232 中的渐近对 \(d\) 一致；
- 仅用了 \(g\) 的较小幂范围；不把 \(\sigma_{-1}(g)\) 恢复误写成主项渐近；
- \(k=\ell=2\) 时恢复（允许 \((1-2\varepsilon)^2\) 损失）P227 的 \(\sigma_{-1}(g)\) 因子；\(\varepsilon<1/2\) 覆盖 P227 的全部固定 \(\rho=2\varepsilon<1\) 范围。令 \(\varepsilon\to0\) 回到极限常数和任意小的 subpower shift 范围。

## Stage 4：证明要点

令 \(Y=\sqrt H\)。P232 的 CRT 展开给出主和
\[
 T_g(Y)=\sum_{\substack{a,b\le Y\\(a,b)\mid g}}
 \frac{(a,b)}{ab}d_{k-1}(a)d_{\ell-1}(b).
\]
按 \(d=(a,b)\mid g\) 分层并使用上述两个单调性，得到
\[
 T_g(Y)\ge\sum_{d\mid g}\frac1d S_{k,\ell}(Y/d).
\]
由 Lemma2.2 的一致渐近（对 \(Y^{1-2\varepsilon}\le Z\le Y\) 也成立）和
\[
 \log(Y/d)\ge(1-2\varepsilon)\log Y
 \ge(1-2\varepsilon)\frac\theta2\log X,
\]
得
\[
 S_{k,\ell}(Y/d)\sim
 \frac{C_{k,\ell}}{(k-1)!(\ell-1)!}(\log(Y/d))^{K}
 \ge
 c_{k,\ell}(1-2\varepsilon)^K\theta^K(\log X)^K.
\]
对 \(d\mid g\) 求和 \(\sum1/d=\sigma_{-1}(g)\)，代回 CRT 下界即得 (3.1)。\(\square\)

## Stage 5：归档、验证、下一棒

- 论文 `docs/papers/short-interval-all-divisor-correlations.md` 新增 §5 / Theorem5.1；并修正 P227 比较：一般 \(g>1\) 时 P227 有 \(\sigma_{-1}(g)\)，P232 不声称统一压倒它；修正后的 P233 才恢复该因子（对小幂范围 shift）。
- REPORT 新增 P233，台账 263→264；README 与覆盖图更新。
- 独立 Referee 审计：**ACCEPT WITH CORRECTIONS**。确认 gcd 分层、\(d_{k-1}(da')\ge d_{k-1}(a')\)、Lemma2.2 在 \(Z\in[Y^{1/2},Y]\) 的一致应用、CRT 误差吸收及所有常数；要求注明参数范围；ROUND85 进一步确认原证明只需 \(\varepsilon<1/2\)，从而覆盖 P227 的全部 \(\rho<1\) 范围。审计 `tmp/round84/audit.md`。
- 自动验证：`python tools/update_site.py` → 19 papers / 20 doc pages / 63 urls；`python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**。本轮无代码改动，全量 777 passed 沿用 #67 同代码树记录。
- **下一棒（大胆方向）**：P233 仍只是下界。下一步仍要直接处理大除子尾项，目标为真实 \(d_kd_\ell\) 的匹配上界/主项渐近或明确奇偶屏障障碍定理；不再做小常数微调。
