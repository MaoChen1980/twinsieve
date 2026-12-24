# Referee #17 任务书：P213 / P216 / P215-引理 新颖性核验轮（提案 A）

你是匿名审稿人（Referee #17），任务 = **新颖性核验**（不是重证数学——数学已由 #15/#16-R
裁定并被采纳）。本轮**允许并要求网络检索**。

## 纪律

- 每个查询项最多 **2 次**检索尝试；工具失败（429/ECONNRESET/超时）如实记「未核验」，
  不要无限重试；总时间盒 ≈ 25 分钟。
- 每条结论必须给**检索式 + 命中/零命中记录**；禁止凭记忆断言文献状态。
- 摘要页/HTML 优先（小页面）；若需全文，先抓摘要与定理陈述，不要下载多 MB 文件。
- 不改任何文件；最终回复 = 完整核验报告（中文）。

## 待核验的三个对象（数学内容已证，只问「是否已有先例」）

### 对象 1：P216 定理（最重要）

**陈述**：固定 g ≠ 0，`X^{1/3+ε} ≤ H ≤ X^{1−ε}`，对 1−O(X^{−c}) 比例的 x ∈ [X,2X]：
`Σ_{x<n≤x+H} d₂(n)d₂(n+g) = C(g,2,2)(log X)²H·(1+o(1)) + o(H log²X)`，
C(g,2,2) = σ_{−1}(g)/ζ(2)（显式）。

**必查**：
1. **PSW arXiv:2503.02962**（Pliego–Sun–Wang, *Local divisor correlations in almost all
   short intervals*）：抓其 Abstract + Theorem 1.1/1.2 陈述，**逐字确认 h 的量词**
   （是 a.e. h、most h、还是 all fixed h？窗长下界？）。若其对**固定 h**（或 all h ≤ H₂ 的
   一致陈述）已给 a.e.-x 短区间主项，则 P216 **不新颖**——这是决定性检查。
   另注意其窗长下界（摘要称 H₁ ≥ 任意慢对数幂）与本定理 H ≥ X^{1/3+ε} 的关系：
   若 PSW 覆盖更短窗且 h-量词固定，则完全覆盖。
2. **经典短区间除子相关**：检索 `divisor correlation short intervals`、`"d(n)d(n+h)"
   short interval asymptotic`、`tau(n) tau(n+h) short intervals fixed h` 等：
   Ingham 1937（全尺度）、Jia / Sundaram / 圆法学派的短区间 τ-相关、
   以及 2024–2026 引用 PSW 的后续。
3. **a.e.-x 二点矩的 MRT/Matomäki 系**（移位平均、short intervals II 等）是否已含固定 g。

### 对象 2：P213 的筛法闭合（e·Λ♯ 交叉项）

**陈述**：`Σ_{n∈I}(Λ−Λ♯)(n)·Λ♯(n+2)`（I 长 N）由 Bonferroni + 模 N^{o(1)} AP-PNT +
短区间 PNT 闭到 ≪ N/log^A（任意 A）；Λ♯ = Cramér 模型 P(R)/φ(P(R))·1_{(n,P)=1}。

**必查**：`Cramér model cross term sieve`、`"Lambda - Lambda sharp" correlation`、
`Cramér model von Mangoldt shifted correlation`——该特定交叉项的已知计算；
另查 Cramér 模型自相关/交叉相关的经典文献（Selberg–Delange 型）是否已含此结果。
**预判**：这可能是「标准筛法的直接应用」（即组合是新的、零件全是旧的）——如实分级：
「零件经典、组合未见先例」vs「整体已有」vs「未核验」。

### 对象 3：P215 的核心引理

**陈述**：对窗 I（任意长度 H），概率归一对偶 Gowers 范数
`‖w‖_{U^{2,*}(I)} ≪ ‖w‖_{L⁴(I)}`（绝对常数）；证明 = Plancherel(Z) + Hölder +
恒等式 `‖f‖_{U²(Z)}⁴ = ∫|f̂(α)|⁴dα` + Hausdorff–Young(p=4→4/3) +（应用侧）Shiu。

**必查**：`dual Gowers norm L4 bound`、`U^2 dual norm Hausdorff Young`、
`Gowers norm Fourier L4 identity`——该恒等式与对偶上界是否为 folklore
（Gowers 原始工作、Tao/Green–Tao 笔记、Montgomery–Vaughan 类）。注意：
恒等式 `U²(f)⁴ = ∫|f̂|⁴` 本身极可能标准（甚至 U² 的 Fourier 定义式）；
要区分「恒等式标准」vs「对偶上界作为引理被明确陈述过」vs「两者都 folklore」。

## 输出格式

每对象一节：检索式（逐条）→ 命中内容（引文 + 出处 URL）/ 零命中 → **判定
（新颖 / 非新颖-先例=… / 部分-… / 未核验-工具失败）** → 对入账文本的修订建议
（P213/P216/P215 行的「新颖性未核验」如何改写、防误引条款是否需加）。
最后一节：**总裁定**——P216 能否对外主张为新定理（含条件）？P213、P215-引理各如何定位？
