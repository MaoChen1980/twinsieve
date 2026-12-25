# 轮报 #86（goal round 21）：任意阶最大移位相关下界（P234）

**日期**：2026-12-25　**执行**：Prover + 独立 Referee
**定位**：把 P233 的奇异级数因子按 \(g\le X^{\varepsilon\theta}\) 取最大，用 Gronwall 定理得到任意固定 \(k,\ell\ge2\) 的最大移位相关下界，比任一固定 \(g\) 多出 \(\log\log X\) 因子。

## Stage 1：现状

- P233：固定 \(k,\ell\ge2\), \(0<\theta<1\), \(0<\varepsilon<1/2\), \(\delta=\varepsilon\theta\):
  \[
  \sum_I d_k(n)d_\ell(n+g)
  \ge
  \left(c_{k,\ell}(1-2\varepsilon)^K\theta^K\sigma_{-1}(g)-o(1)\right)
  H(\log X)^K.
  \]
- 已知对 \(k=\ell=2\)，P225 用过最大移位 + Gronwall；但一般 \(k,\ell\) 没有对应极值结论。

## Stage 2：桥梁

对每个 \(1\le g\le X^\delta\) 使用 P233，然后取最大值；由
\[
 \max_{1\le g\le G}\sigma_{-1}(g)=(e^\gamma+o(1))\log\log G
\]
（Gronwall）即可。没有新的外部工具，但把下界从固定 \(g\) 提升为极值形式。

## Stage 3：命题 P234

固定 \(k,\ell\ge2\)、\(0<\theta<1\)、\(0<\varepsilon<1/2\)，令
\(K=k+\ell-2\)、\(\delta=\varepsilon\theta\)。则对所有充分大 \(X\)、所有
\(X^\theta\le H\le X\)、一切 \(x\in[X,2X]\)，
\[
 \max_{1\le g\le X^\delta}
 \sum_{x<n\le x+H}d_k(n)d_\ell(n+g)
 \ge
 c_{k,\ell}(1-2\varepsilon)^K\theta^K e^\gamma
 H(\log X)^K\log\log X\,(1+o(1)).
 \tag{3.1}
\]

对抗快检：

- 对每个 \(g\) 的下界是 P233 的已证结果；
- Gronwall 常数 \(e^\gamma\) 对 \(\sigma_{-1}(g)=\sum_{d|g}1/d\) 适用；
- 仍仅单边、极值下界；不声称固定 \(g\) 的主项渐近。

## Stage 4：证明

取 \(g_*\) 使 \(\sigma_{-1}(g_*)=\max_{g\le X^\delta}\sigma_{-1}(g)\)。由 P233，
\[
 \max_{g\le X^\delta}\sum_I d_k(n)d_\ell(n+g)
 \ge\sum_I d_k(n)d_\ell(n+g_*)
 \ge
 c_{k,\ell}(1-2\varepsilon)^K\theta^K
 \sigma_{-1}(g_*)H(\log X)^K(1-o(1)).
\]
再用 \(\max_{g\le G}\sigma_{-1}(g)=(e^\gamma+o(1))\log\log G\) 且
\(\log\log(X^\delta)=\log\log X+O(1)\) 得 (3.1)。\(\square\)

## Stage 5：归档、验证、下一轮

- 论文 `docs/papers/short-interval-all-divisor-correlations.md` 新增 Corollary 5.2。
- REPORT 新增 P234，台账 264→265；README 与覆盖图更新。
- 独立 Referee 审计：**ACCEPT**。确认 P233 对每个 \(g\le X^{\varepsilon\theta}\) 一致，取到最大 \(\sigma_{-1}\) 的整数 \(g^*\) 即得；常数为 \(c_{k,\ell}(1-2\varepsilon)^K\theta^K e^\gamma\)，无额外 ζ 因子；Gronwall 给出 \(e^\gamma\log\log X(1+o)\)。并确认这只是直接的极值推论，不是对每个 \(g\) 或上界。审计 `tmp/round86/audit.md`。
- 自动验证：`python tools/update_site.py` → 19 papers / 20 doc pages / 65 urls；`python -m pytest tests/test_report_consistency.py tests/test_site_guard.py -q` → **39 passed**。本轮无代码改动，全量 777 passed 沿用 #67 同代码树记录。
- **下一轮**：仍是 P233/P234 的极值下界，不是主项渐近；继续向真实 \(d_kd_\ell\) 主项渐近/奇偶屏障目标推进。
