# 轮报 #64：路线 C 文献终查 + 路线 A 判死 + 转 B（[L_dec] 预研）

**日期**：2026-12-25　**执行**：Prover（arXiv API ≤2 检索 + 裁定）
**定位**：终墙（相位和次高斯尾 / L^p）的文献生死判定。**零数值计算**。

## 1. 路线 C 检索记录（arXiv API 渠道，≤2 次，全部命中如实登记）

**检索 1**：`all:"exponential sums" AND all:"short intervals" AND all:"mean value"` → 4 条：
1. Guo, *An Integral Mean Value Theorem for Weyl Sums over Broken Arcs*（2608.04948）——
   Weyl 和高阶矩，**对象不同**（k 次幂和，非除子）；
2. Zhang（2204.07715）——Vinogradov 均值定理用于计数，非矩估计本身；
3. **Matomäki–Radziwiłł–Tao, Correlations I（1707.01315）**——a.e.-h 渐近 + Jutila 短区间
   均值定理 + L² mean value：**已知机器**（本项目 MRT 线）；
4. **MRT, Averaged Chowla（1503.05121）**——`∫_0^X|Σ_{x≤n≤x+H}λ(n)e(αn)|dx = o(HX)`（α 一致）：
   **对 x 平均的一阶矩（L¹）**，衰减 loglog H/log H——**恰非所需的 L^p(p≥3)/尾部**。

**检索 2**：`all:"four-point" AND all:"divisor"` → 11 条**全部无关**（代数几何/物理的
four-point/divisor 词面碰撞）；**「四点带线性相位除子相关」零命中**。

**结论：≤2 检索内无先例**。注意事项入档：arXiv 元数据检索**看不到经典文献**
（Halász–Montgomery、Heath-Brown large values、Montgomery–Vaughan——但那些是 T-变位/
Dirichlet 多项式的 L^p，与本对象「固定 α、对窗位 x 取 L^p」不同轴）；fixed-Δ 的四点
除子相关经典可解（ζ^8 留数 → N(log N)^7 级），**但本对象需要相位加权 + Δ 一致到 X^θ +
(H−spread) 权重结构——经典 fixed-Δ ≠ 所需**。

## 2. 路线 A 判定：**不可行**

三条独立死因：
1. **文献零先例**（§1）；
2. **所需对象是未解难对象**：L^4 化归到「带 e(aΔ/q) 相位 + 权重的四点 f-相关」——
   甚至设计消去能否推广到四点层（C_f 的两点相消是 #62 的特殊结构）都未证明；
3. **量级疑虑**：即便四点设计消去，RMS 估计 (HX)^{1/4}-ish 在 θ=ε 处 ≈ X^{0.25}，
   目标 X^{0.999ε} —— 若典型值高于目标，任何尾部估计都无从谈起（典型 ≫ 目标时
   concentration 无意义）；Thm 1.8 保证典型 ≤ X^{0.999ε}（a.e.-x per-α），但把该界
   升级为 p-阶矩正是未解部分。

⇒ **终墙（L^p/次高斯尾）在文献侧与自证侧双死**；wall-vs-union 冲突无 L^p 解。

## 3. 转 B：[L_dec] 回炉预研（唯一未攻路线）

**[L_dec]**（#18 备选检查点）：θ=0 定量分解，type II 下端 `A_{II}^- ≥ X^{κ₀}`（κ₀ 与 δ
无关）——与 Turán–Kubilius 的 `κ = exp(−η^{−2})` 冲突。**#18 审计的既有事实**：
「只有 Turán–Kubilius 能到 θ=0」（2411pdf 行 831：θ=0 入口唯一）；非交换 machinery
对 k=2 无用；major arc 已 θ=0 ✓。
**B 预研的单点问题**（本轮派出）：θ=0 入口是否真的唯一？
- (a) 复核 2411pdf 的 θ=0 证明链：除 Turán–Kubilius（Lemma 4.5/4.7）外是否存在
  第二入口（例如 Thm 1.1(iv) 的 µ 分支、或 (iv)-(v) 之外的路径）；
- (b) 若唯一：[L_dec] 需要「不塌缩的 Turán–Kubilius 变体」——κ = exp(−η^{−2}) 的
  塌缩来自哪一步（行 4320 的哪个不等式），能否换成不依赖 η 的截断；
- (c) 若存在第二入口：其 type 结构与定量可行性。
**裁定形态**：[L_dec] 可行（给改造方向）/ 部分 / 被阻塞（θ=0 入口唯一且 κ 塌缩不可绕）。

## 4. 口径声明

- 检索恰 2 次（arXiv API），命中/零命中如实；经典文献盲区入档。
- 不改台账状态（P217 仍 = 开放；B 预研回来后一并修）。
- 不构成猜想的证明或证伪。
