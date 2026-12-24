# 复现指南（REPRODUCE）

本文件是 `docs/REPORT.md` 的**执行侧对应物**：报告写"结论是什么"，本文件写"怎么跑出来、跑出来应该是什么、期望值从哪来"。

**范围声明**：本项目覆盖**孪生素数的计算与筛法障碍量化**这一个分支，不覆盖解析数论全领域（GPY/Maynard–Tao 多维筛、Bombieri–Vinogradov/BFI、parity-breaking 新方法、自守形式与圆法等主线仅在 REPORT §4.6 作为指针列出）。**孪生素数猜想本身公开未解；本项目不构成它的证明或证伪。**

---

## 0. 公开状态与标识

| 项 | 状态 |
|---|---|
| DOI | **无 DOI**——GitHub 公开仓库不签发 DOI；须做 Zenodo 等归档才有 |
| 公开状态 | **已公开、未经外部评审**——GitHub 公开仓库 `https://github.com/MaoChen1980/twinsieve`（分支 `main`，首个 commit `9f982c5`，2026-12-23）；本地工作副本 `E:\claude\twinsieve\`；**无 release / tag / 归档号 / DOI** |
| 外部检验 | **无**——没有同行评审，没有第三方复跑记录 |
| 引用建议 | 引用时请指向仓库 `https://github.com/MaoChen1980/twinsieve` 与具体 commit `9f982c5`，并注明"未经外部评审、无 DOI"；**不要**为它编造 DOI、期刊号或版本号 |

---

## 1. 运行环境

| 组件 | 版本 / 值 |
|---|---|
| OS | Windows 10.0.26300 (AMD64) |
| Shell | bash（Git Bash） |
| Python | 3.13.13 |
| numpy | 2.5.2 |
| scipy | 1.17.1 |
| pytest | 9.0.3 |
| CPU / RAM | 8 逻辑核 / 15 GB |

**资源纪律**：全部命令**单进程前台**运行；本项目**不**启动 10⁸ 量级的统计任务（需显式放行）；长测试给足超时（建议 `timeout ≥ 1200s`）。

工作目录：全部命令在 `E:\claude\twinsieve\` 下执行。

```bash
cd /e/claude/twinsieve
```

---

## 2. 一键复现

```bash
# 全量测试（报告 §6 的实测项数 N = 679 的来源：数学测试 646 项 + 文档一致性测试 33 项）
python -m pytest tests/ -q

# 各产线的 CLI 入口（产物写入 results/）
python run_sieve.py --max-n 1000000 --out results/sieve_1e6.json --block 200000
python run_uniform.py  --out results/uniform.json
python run_certcount.py --out results/certcount.json
python run_leftover.py  --out results/leftover_profile.json
python run_horizon.py   --out results/leftover_horizon.json
python run_parity.py    --out results/parity.json
python run_functionfield.py --out results/functionfield.json
python run_sievestate.py --x 1000000 --levels 30 100 1000 --out results/sievestate.json
python run_dispersion.py --collect-max 10000000 --workers 1 --n-boot 2000 --seeds 20 --out results/dispersion.json
python run_obstruction.py --out results/obstruction.json
python run_floorattain.py --out results/floorattain.json
python run_bottleneck.py  --out results/bottleneck.json
python run_resolvability.py --out results/resolvability.json
python run_cofactor.py --out results/cofactor.json
python run_sparsetail.py --out results/sparsetail.json
python run_subsparse.py --out results/subsparse.json
python run_thirdband.py --out results/thirdband.json
python run_operators.py --out results/operators.json
python run_interfaces.py --out results/interfaces.json
python run_multibox.py --out results/multibox.json
python run_leverage.py --out results/leverage.json
python run_widthgain.py --out results/widthgain.json
python run_operaudit.py --collect-max 10000000 --workers 1 --k-max 1000 --out results/operaudit.json
python run_antihallucination.py export
python run_antihallucination.py selfcheck
```

单独跑某一产线的测试：

```bash
python -m pytest tests/test_parity.py       -q   # J 线（奇偶屏障）
python -m pytest tests/test_functionfield.py -q  # K 线（函数域跨域）
python -m pytest tests/test_sievestate.py -q   # M0 线（统一筛状态七层坐标）
python -m pytest tests/test_dispersion.py -q   # M1 线（硬核零均值标定）
python -m pytest tests/test_obstruction.py -q  # M2 线（连续阻碍强度谱）
python -m pytest tests/test_floorattain.py -q   # M2b 线（裕度下界与贴下界簇极值）
python -m pytest tests/test_resolvability.py -q  # R 线（可分辨性谱：坐标图 / 零定理 / 灰区三分类）
python -m pytest tests/test_cofactor.py -q   # S 线（余因子闭合）
python -m pytest tests/test_sparsetail.py -q  # U 线（稀疏尾闭式分类）
python -m pytest tests/test_subsparse.py -q  # V 线（次稀疏带闭式结构）
python -m pytest tests/test_thirdband.py -q  # W 线（第三层带半素数余因子闭合）
python -m pytest tests/test_operators.py -q  # X 线（正交算子簇：Type-II 双线性箱）
python -m pytest tests/test_multibox.py -q  # X 线多箱侧（多箱联合覆盖 + 优化器，14 项）
python -m pytest tests/test_leverage.py -q  # X 线装置侧（可达域 / 盲区 / 代价，19 项）
python -m pytest tests/test_widthgain.py -q  # M2c 线（异形簇极值：宽度增益 / 紧素数压缩 / CRT 扩张，22 项）
python -m pytest tests/test_operaudit.py -q  # O 线（跨算子簇排雷：算子簇 ③ / ④ 边界测绘，64 项）
python -m pytest tests/test_antihallucination.py -q  # Y3b 线（反幻觉评测门控协议，28 项）
python -m pytest tests/test_interfaces.py -q  # Y 线（三个对外接口）
python -m pytest tests/test_residue_fix.py -q  # mod-6 双剩余类回归（C-20）
python -m pytest tests/test_report_consistency.py -q  # 文档 ↔ 磁盘一致性
```

> `docs/REPORT.md` §7 的复现命令块与本节同源；两处若有冲突，以本文件与 §7 **同源为准**（一致性测试 `test_section7_and_8_assets_exist_on_disk` 会检查 §7/§8 点名的每个资产在磁盘上真实存在）。

---

## 3. 期望值的独立来源（关键纪律）

每条断言的期望值**不得**由本项目自己的输出反推。实际使用的独立来源：

| 类别 | 来源 | 用在哪 |
|---|---|---|
| OEIS 序列 | A007508（π₂ 计数）、A007530（素数对列表）、**A005597（孪生常数 C₂ = 0.6601618158468695…，2C₂ = 2 × A005597）**、**A065421（Brun 常数 B₂，主值 = 1.902160583104（Sebah，OEIS 当前主值）；1.902160583209 为 Nicely 历史/评论值；它不是 C₂）**、**A008407（最小直径表 a(2)–a(14)，实抓 2026-12-23；a(342) 之后只有 best known，本项目只用前 14 档）** | 计数底座、常数对照、最小直径外部锚点 |
| 外部计数表 | `https://sweet.ua.pt/tos/primes.html` + `2d00.txt.gz`（逐档 π₂） | 10 → 2、10² → 8、10³ → 35、10⁴ → 205、10⁵ → 1,224、10⁶ → 8,169、10⁷ → 58,980 的对齐 |
| 论文一手表格 / 摘要 | 已发表常数（Brun 4.0、BFI 3.5、Lichtman 3.29956 等） | J4 的「常数 ≤ 2/θ 上界」逐条核对 |
| 闭式公式 | HL 局部主项 2C₂z/log²z；函数域不可约多项式闭式计数 | 模型残差、闭式 == 枚举 |
| 试除法暴力 / 手算 | 小规模独立实现 | 可容许性对拍（132 例）、孪生计数手推 |
| 独立实现对拍 | 两套判据互验（Rabin vs 无根） | 函数域不可约性双判据一致 |
| 精确组合零模型 | 公平硬币下 n 次投掷恰好平衡的概率 `C(n, ⌊n/2⌋)/2ⁿ`（`math.comb` 精确整数运算） | R 线灰区密度的零假设参照（六点网格的 flat 计数 vs 零模型期望） |

文献条目的一手出处（arXiv 编号 / 期刊卷期 / OEIS 编号）逐条登记在 `docs/REPORT.md` §4.2（39 条）与 §4.6（八子块全领域交叉地图），并由 `tests/test_report_consistency.py::test_section_4_2_rows_all_cite_primary_sources` 强制每行带一手出处。

---

## 4. 产物指纹（SHA-256）

`results/` 目录全部产物的哈希（生成命令：`sha256sum results/*.json`）：

| 文件 | SHA-256 |
|---|---|
| `results/_smoke.json` | `551d6becc732ce55414a19eedeffb3eb8a0b5a98e7259a16a3c0a2c0626c3b4c` |
| `results/bottleneck.json` | `a7a1f3f971e9043c59f7eea4b34609143eb875895b1ef0cddb3dd1b1c2b89dfd` |
| `results/certcount.json` | `118f59a03ddd569193b9b870321f72d541772f1bf510c263788f22d428114309` |
| `results/ckpt_1e12.json` | `3ec639b9505e2673796387cb7e72afb568e40c37405e2cb803b385182ebb3bd2` |
| `results/cluster_law.json` | `f50c7e635b2bd9fd1c8f387fceec66c1e480fe6445c9077609e9c36ea66bbb93` |
| `results/cluster_law_v2.json` | `b0e58c8af1be0fc682eac49fd39751783450974c8027e92f43bed6e69ed6d2a4` |
| `results/cofactor.json` | `b44270bd7095b2334cf5f5868ed37e56538b89817a016d1e2c9ff928911d65c4` |
| `results/dispersion.json` | `151d15ed3bbdfd9a2a2cb7aed84265ef62923e0ebbd17781c13218e1096da8c5` |
| `results/floorattain.json` | `cac9fc5eabe924f335bdb098002122d953015f1e29f93c0a585f611491e75ebd` |
| `results/functionfield.json` | `39191c33e5532f531314d5d60f3c8c6dfb5f80ca2fc1f660c679ca3e34e97a98` |
| `results/gapmodel.json` | `42ba1d69b45f6bf2bba52fe0c03ad5f44961878d4e8ab68b4cdf594162b3293a` |
| `results/hl_gapmodel.json` | `da88c337e4fcc60efe5aa460099624a3ac52599c820794ee18d167b4002a7c37` |
| `results/interfaces.json` | `42f4aa320a2b111dbbf5ed49b09a66ae9221a6a393777643e628dcbfb89a60e6` |
| `results/interior_model.json` | `8baa5e75cb80cea67b397234097dfdb464633fb0089e480c8ff5405c9c4fc8c8` |
| `results/lattice.json` | `e971b9c6f44702d19617c94f03c33b3bd5b6fa221e52346d26b108a292d94e7e` |
| `results/lattice_smoke.json` | `57ecffaeb1f559330453a0d9af2032bdb4f6eafce125feb2677d592c62b5eaff` |
| `results/leftover_horizon.json` | `65b056f6842e46306105c97a4e902ca9e6af4b1736e103d7cb884b79188aeee2` |
| `results/leftover_profile.json` | `3999b87eefdc498e2a9e7097b9752b36948bccdddc43158dc4810031e9e83ed4` |
| `results/leverage.json` | `e110e47052b32e94c624a91178f27e7945ee8bd245375f7617db2f4f857723dd` |
| `results/multibox.json` | `ad9b27d9f272f4df3c749f9f4df494c334d61212901874bd7c60699d6e836501` |
| `results/obstruction.json` | `8bd8037a688e29876627a47883ee8e45ee7dda0083380b9ba8232c3a0b111eb0` |
| `results/operators.json` | `b23e1167fd9cea83dde017dffd5b7ffdd201131b5993af260ce15ced132e43e1` |
| `results/parity.json` | `355c136a7c52d34c0f34acdc2fa0f979a0dbef9bc7ab152f3e91d7c48829aa21` |
| `results/resolvability.json` | `0232e43e93b16bf3e838ac27e488b15d4aaa6b4b6bff929c985c1610f809818e` |
| `results/sieve_1e12.json` | `3f1ea362f18792b1b4462cdc8fd35cddb6a17118c06171e43135e11fa1bc6f98` |
| `results/sieve_1e6.json` | `680b69d0c90f784d92f8205f6db999870157cef852a46348659d9ded49d3cc45` |
| `results/sieve_partial_1e11.json` | `2769baa45861292143732cb38ce3b2d33d6bf3318af522cfefb37e1e5ef44717` |
| `results/sievestate.json` | `858f4087b908b38ad15f09514f157741ebe922ee1dd46c01338b2df91b1844b2` |
| `results/sifting.json` | `847e830090b29f19e1f978f58d2a84b0b3108e3a292dc82ae36b7d8ec8d7a6b0` |
| `results/sparsetail.json` | `cddd68bf00bc63181ad42c91237c214ccaa2daf670444b4553c3ae6ea58ef51f` |
| `results/stats_1e11.json` | `b457e3623c56bf4e0b68dd218ad6bfeabba3a9dec317bd6737940f778d78976c` |
| `results/stats_1e12.json` | `f1d137df7d2b46fbc08380abae562904bbaec5d0e6e5ce3bd32b77de53e02b12` |
| `results/stats_1e6.json` | `1fa4bccc1bba9c807c1d1ad43c3c0608dbb236ddd126b4f177d877ef7a1a2c6d` |
| `results/uniform.json` | `6e6e99f73198fdcd2272671762a311cf1de40a99b7fef926f4a93af219852f7e` |
| `results/subsparse.json` | `0024dea977ddbcf23e2cd244fae5bb5d3803a8749244aa603c427b6140c90618` |
| `results/thirdband.json` | `849a0bb53d01a8dba6d71ab05c7513a414dcee93da7e4b841924e1b1e1ee1d49` |
| `results/widthgain.json` | `eadd6d3bf361298a4b175bf2c645ba1fabd99a163637fe42df505e993b5ac315` |
| `results/operaudit.json` | `ac806c8e0f33a8624015d9d59af1767ba0f21f6ddc5bb48def5c56666187cb89`（#44b 轮产线 O 排雷产物） |
| `results/antihallucination.json` | `6c90f1cc9275b826d944dbb9ee388b06a416035f03a99d3e923f67f188bf0a24`（#44c 轮产线 Y3b 自检产物，50 / 50） |
| `results/antihallucination_blind.json` | `b49e2284ea8e5f31c9b62d34323a04f02e33495914a16d45a893658776de336f`（#44c 轮产线 Y3b 单模型盲测产物；`raw_answers_stage1` 保留 stage-1 原文） || `results/sieve_trap_items.jsonl` | `04725dd64a8f023eae0bd04c95ab1d609c32f49fc2ce786ccd1717c1747cc9a9` |
| `results/sieve_trap_key.jsonl` | `edb1b7925b32ddf5c371e85b3682de8d0668b0a9e9db8682810e63892c97660e` |

**盲导出数据集说明**：`results/sieve_trap_items.jsonl` 只含题面（`id` 与 `statement`），`results/sieve_trap_key.jsonl` 含真值 / 家族 / 台账编号 / checker 规格；两者由 `python run_antihallucination.py export` 确定性生成（盲测方结构上读不到答案侧）。

> **注意**：带运行耗时的产物（`parity.json`、`functionfield.json` 等）在 `meta.elapsed_s` 字段上不同 ⇒ 哈希会随重跑变化。重跑后请重新计算并更新本表；**数值字段**（模型值、计数、判据结论）不变才算复现成功。

---

## 5. 逐产线复现清单

| 产线 | CLI | 测试 | 产物 | 关键期望值 | 来源 |
|---|---|---|---|---|---|
| 底座（精确计数） | `run_sieve.py` | `tests/test_sieve.py` | `results/sieve_1e12.json`、`stats_1e12.json` | x = 10⁶ 孪生对 8,169；x = 10⁷ 为 58,980 | OEIS A007508 + 外部 π₂ 表 |
| C（障碍量化） | — | `tests/test_certcount.py` 等 | `results/certcount.json` | `M11(z) = A(x) − P2(min(z,x))` 恒等式 16 层全成立 | 计数恒等式 + A007530 |
| E（内部结构） | — | `tests/test_interior.py` | `results/interior_model.json` | 算术依赖可被数据检出（arith max\|z\| = 2.74 vs const 10.82） | 手工推导 + FTC |
| G / G2（筛遗留） | `run_leftover.py`、`run_horizon.py` | `tests/test_leftover.py`（27）、`tests/test_horizon.py`（19） | `results/leftover_profile.json`、`leftover_horizon.json` | leak@θ=0.5 = 0；真实视界 z0 比朴素视界低 1–7 | 筛法自身算术 |
| H（认证计数） | `run_certcount.py` | `tests/test_certcount.py`（27） | `results/certcount.json` | z = 5 认证 58,978 / 58,980（相对误差 3.39×10⁻⁵） | A007508 + A007530 |
| I（可容许类均匀性） | `run_uniform.py` | `tests/test_uniform.py`（30） | `results/uniform.json` | Poisson 不是真零假设 | Sathe–Selberg 参考 + 实测 |
| J（奇偶屏障） | `run_parity.py` | `tests/test_parity.py`（25） | `results/parity.json` | z=100 时 leak_even = 0.4348；z=3162 时 even = 0、odd = 58,897；13 条历史常数满足「C ≤ 2/θ」 | 已发表常数 + 精确整除算术 |
| K（函数域跨域） | `run_functionfield.py` | `tests/test_functionfield.py`（20） | `results/functionfield.json` | `2C₂ = 1.320323631693739`；`V(X) − 2C₂ ≈ 1/(X log X)`；可容许性 132 例 0 mismatch | OEIS A005597（C₂）+ 闭式 + 手算锚点 |
| M0（统一筛状态） | `run_sievestate.py` | `tests/test_sievestate.py`（24，5 变异全 RED） | `results/sievestate.json` | 同 ν 剖面 ⇒ 同 δ_Q（twin / gap4 / gap8 = 1.3302767928689703）；认证 residual ≡ 0，边界项 z = 3/5/7/30 → 1/2/2/5 | 独立实现对拍 + 闭式判据 |
| M1（硬核零标定） | `run_dispersion.py` | `tests/test_dispersion.py`（13，4 变异全 RED） | `results/dispersion.json` | 标定后 `null_pooled_std_z = 0.94873`；gap = 6 率：真实 1.5243% / 硬核零 1.60% / 几何 3.72% | OEIS A007530 + 标定残差 7.0e-13 + 检验断言口径 |
| M2（连续阻碍强度谱） | `run_obstruction.py` | `tests/test_obstruction.py`（25，5 变异全 RED） | `results/obstruction.json` | 裕度 `m_q = q − ν_q`；`δ_Q = ∏ (m_q/q)(1−1/q)^{−k}`；gap6 的 `m_3 = 2`、与 twin 的 δ_Q 之比 = 2；1,460 形状双实现最大相对偏差 9.26e-16 | 教科书 δ_Q 公式独立重写 + 暴力可容许性枚举 + 手算锚点 |
| M2b（裕度下界与贴下界簇极值） | `run_floorattain.py`、`run_bottleneck.py` | `tests/test_floorattain.py`（16，7 变异全 RED + 1 等价变异如实登记） | `results/floorattain.json`、`results/bottleneck.json` | `d_min` = 2/6/8/12/16/20/26/30/32/36/42（k = 2..12）；`d_floor − d_min` 在 k = 10 时 +4、k = 12 时 +6；同直径内最窄簇/最密簇比值 k = 8 为 8/3、k = 9 为 2；复合判据 22 行 0 分歧 | **OEIS A008407**（a(2)–a(14)）外部锚点 + 迭代加深枚举 + 独立实现对拍 |
| S（余因子闭合） | `run_cofactor.py` | `tests/test_cofactor.py`（21，8 变异 RED + 1 等价变异如实登记） | `results/cofactor.json` | 镜像恒等式 S1（`label="omega"` 下成立）；flat 精确抵消 170/170；单边盲区证书排除 1301/2203（59%）；递降律在 x = 10⁶、z = 30 一组网格实测成立 | 两条独立 Ω 实现（试除法 vs spf 表）对拍 + 两条独立枚举路径 + 精确整除算术 |
| R（可分辨性谱） | `run_resolvability.py` | `tests/test_resolvability.py`（18，4 变异全 RED + 1 等价变异 + 1 存活变异如实登记） | `results/resolvability.json` | 零定理：305 个模数 `all_zero = True`；灰区六点 flat = 409 / 419 / 125 / 45 / 3312 / 856 vs 随机奇偶零模型 499.2 / 480.2 / 155.2 / 45.4 / 4005.8 / 1248.9；J3 逆向半边反例见证 p = 8219（x = 10⁶、z = 30、gap = 2，命中 6 个幸存者，even = odd = 3） | 自有 gcd 论证（零定理，任意标签划分成立）+ 精确组合零模型（`math.comb`）+ 反例逐例手算复算 |
| U（稀疏尾闭式分类） | `run_sparsetail.py` | `tests/test_sparsetail.py`（16，7 变异：5 RED + 2 等价变异如实登记）+ `tests/test_residue_fix.py`（8） | `results/sparsetail.json` | 闭式 flat 判据 U1（8 组零误差）；mod-3 障碍 U2（`3 ∤ g` 时尾段无任何 flat 模数）；剩余类密度乘积 U3（z = 30、gap = 6 实测 0.145819 vs 公式 0.145903，**渐近预测、非精确有限计数**）；带上界 U4（`3 ∤ g` 时 flat 素数落在 `(z, (x+g)//(z+1)]`）；完整四分 U5（inactive / trivial / flat / separating） | 试除法独立预言机 + 手算锚点 + 暴力枚举对拍 |

---
| V（次稀疏带闭式结构） | `run_subsparse.py` | `tests/test_subsparse.py`（21，7 变异：6 RED + 1 等价变异如实登记） | `results/subsparse.json` | 余因子谱闭式 V1（最小合数 z-rough = `p₁²` = 961，z = 30）；闭式筛数据 V2（17 网格闭式 vs 暴力 0 mismatch）；per-q XOR V3（`3 ∤ g` 时 `xor_violations = 0`）；mod-3 分情况 V4（`v4_violations = 0`）；两条证伪 V5a（`p = 101`：`n_A = 7`、`Δ_A = 5`）/ V5b（带内 flat = 12、298 个反例）；覆盖率 V6（z = 3 时 `dense_flat = 27` 反例） | 试除法独立预言机 + 手算锚点 + 暴力枚举对拍 |
| W（第三层带半素数余因子闭合） | `run_thirdband.py` | `tests/test_thirdband.py`（42，7 变异：6 RED + 1 等价变异如实登记） | `results/thirdband.json` | 余因子谱闭式 W1（第三层带内 `Ω(a) ∈ {0,1,2}`）；闭式筛数据 W2 / W3（`Δ_A = n_A − 2(I_A + n_semi)`）；`Δ_B` 无层闭式 W4（结构性负面结论）；共享余因子二择一 W5；跨带统一性 W6；两条已证伪 W7 / W9；锁死存活条件 W8（old → new）；加性镜像不可能命题 W10 |
| X（正交算子簇：Type-II 双线性箱） | `run_operators.py` | `tests/test_operators.py`（79，12 变异全 RED） | `results/operators.json` | 正交性排雷 X1（相位差只是 `u(u+g)` 的函数 ⇒ 仍在乘性闭包内）/ X2（固定模数不能决定 `Ω mod 2`）/ X3（模残差奇偶信息全落在 0 类）/ X5（加性相位破壁命题**已证伪**）；新生成元 X4（`ν_B(u)` 跳出乘性闭包，恒等式 `Σ_{mn=u} λ(m)λ(n) = Σ_u λ(u)ν(u)`）；主定理 X6 / X7（不相交双线性箱：`M1 ≥ 2`、`M2 < N1`、`M2 < p₁²`、`N2 < p₁^(t+1)` ⇒ `ν_B ≥ 2 ⇒ 3 ≤ Ω(u) ≤ t+1`，t = 2 时恰为 `Ω = 3`，`x6_violations = 0`）；边界见证 X8（三条非定义式条件 `C1`/`C2`/`C3` 缺一不可，各一条最小反例见证；`C4` 在「`t` 取最小者」读法下由定义蕴含、该读法内不可违反，其必要性以固定-`t` 见证 `W_d` 给出，锐性由 `fixed_tier_sharpness` 测得）；观测级 X9–X11（X10 / X11 为**开放**） | 独立预言机对拍（`probe50.py`）+ 手算锚点 + 暴力枚举对拍 |
| X 装置侧（可达域 / 盲区 / 代价） | `twinsieve/leverage.py` | `run_leverage.py` | `tests/test_leverage.py`（19） | `results/leverage.json` | 论文成稿 `docs/papers/parity-device-reach-and-blind-spot.md`（**未经外部评审、无 DOI**） | X14.1 认证语义与可达界 `u < p₁^(t+3)`（层记号 `p₁^(a+2)`，证书单边）/ X14.2 tier-`(a−1)` 锐证书的充要刻画 / X14.3 保证区 `u < p₁^(a+1)` 与可达界 `p₁^(a+2)`（`a = 2` 素数平方为唯一例外）/ X14.4 盲区 = 素数 / 素数平方 / `p₁²`-粗复合数 / X14.5 代价算量估算（小 `z` 更便宜、经典区更贵；**非复杂度定理**）/ X14.6 成本趋势（**观测级**，渐近形式仅推导、未数值验证）；限制性结论：认证值与真孪生对两坐标都 `z`-rough ⇒ Brun / Selberg 型权重相同 ⇒ 装置**不能**在筛法内部区分二者 | 范围 `x ≤ 10⁶` / `z ≤ 211` / `gap` 偶；期望值来源：**闭式定理 + 独立试除法对拍** |
| X 多箱侧（多箱联合覆盖与优化器） | `run_multibox.py` | `tests/test_multibox.py`（14） | `results/multibox.json` | 论文成稿 `docs/papers/multibox-buchstab-optimizer.md`（**未经外部评审、无 DOI**） | 5 点网格（x = 2×10⁴ / 5×10⁴ / 10⁵，z = 3 / 7 / 11 / 30 / 50）；三阶容斥恒等式 `|∪Sᵢ| = Σc − Σd + Σt` 逐点残差 `identity_residual = 0`；贪心族 = 受限池最优（`gap_to_restricted_optimum = 0`，5/5 点）、**全池最优未算**（候选池 20–30 > 2¹²，`gap_to_exhaustive_optimum = null`）；z = 50 点 Ω=3 层为空（`p₁(z)³ = 148877 > 10⁵`，空真性界 X12.0） | 独立枚举对拍 + 闭式容斥恒等式 + 独立 Ω 实现 |
| Y（三个对外接口） | `run_interfaces.py` | `tests/test_interfaces.py`（18） | `results/interfaces.json` | Y1：不相交双线性箱族对 `Ω = 3` 三素数之积的**显式积分上界公式** + 7 网格覆盖率记账（`α` 从 0.0333 到 1.0000）+ **条件式**影响因子 `1 − α`（**未压低任何经典上界常数**，含 Lichtman 3.29956）；Y2：Maynard–Tao 多维筛形状生成器（E16 闭式判据 `|C| + runs_q(C) < q`），`k = 50..200` 的 7 个离散点，跨度匹配对照比**恒为 1.0**；Y3：Sieve-Trap Benchmark 50 题双盲（真 25 / 假 25、14 family、每题带可重算 checker），自检 50 / 50 | E16 闭式判据（独立于本项目实现重写）+ 手算锚点 + 题库自检 checker |
| M2c（异形簇极值：宽度增益 / 紧素数压缩） | `run_widthgain.py` | `tests/test_widthgain.py`（22） | `results/widthgain.json`；论文成稿 `docs/papers/width-gain-tight-prime-compression.md`（**未经外部评审、无 DOI**） | 宽度增益**精确分解** `S(H)/S(H₀) = C·T`（M2c.1，**尾部因子恒 ≥ 1**）/ **一例外**剩余类判定 `ν_q = 1 ⟺ q ∣ g(H)`（M2c.2）/ **碰撞素数集合**三条界（M2c.3，**不 sharp**）/ **紧素数压缩** `k = 20/50/100/200` → 7/13/17/61 vs `P(k)` = 19/47/97/199（M2c.4，**开放**）/ **跨度匹配对照**比恒 1.0（M2c.5）/ **CRT 扩张密度** `∏(1−1/q)`（M2c.6）/ core 占比 0.95–1.0（M2c.7）；最大比值 87646596.69571254 | 精确有理数恒等式 + 独立 oracle 对拍 + 跨度匹配对照（有限扫描 `k = 20/50/100/200`，**无渐近主张**） |

## 6. 复现判定

一次"成功复现"必须同时满足：

1. `python -m pytest tests/ -q` 全绿，项数与 `docs/REPORT.md` §6 实测值一致；
2. 上述 §5 表中每个产线的关键期望值**逐条**命中（不是"看起来对"，是数值相等）；
3. `python -m pytest tests/test_report_consistency.py -q` 全绿——它会检查：测试项数跨文档一致、台账条数跨文档一致、台账行数 == 标题条数、§7/§8 点名的资产磁盘存在、磁盘上的每个库模块 / 测试 / CLI 都被登记、§4.2 每行带一手出处、预印本与"声称"被显式区分、范围声明在位且无过度表述、组 J/K/M/M2/M2b/R/S/U/T/N/M2c 台账行在位；
4. 变异验证：**改动实现的任何一处，被杀死的变异必须出现**。各产线的变异清单与结果登记在 `docs/REPORT.md` §9.1 对应行（J 线 7 变异全 RED + 1 个观察等价变异如实登记；G 线 5 变异全 RED；M2b 线 7 变异全 RED + 1 个等价变异如实登记——零偏移登记只是效率优化，命中处的可容许性校验才是守卫；S 线 9 变异：8 个 RED + 1 个等价变异如实登记；U 线 7 变异：5 个 RED + 2 个等价变异如实登记；V 线 7 变异：6 个 RED + 1 个等价变异如实登记）。

任何一条不满足 ⇒ **不得**声称复现成功。


## 7. 引用与发布路径

### 7.1 当前公开状态（如实标注，不得美化）

| 项目 | 状态 |
|---|---|
| **DOI** | **无 DOI** —— 本清单对应的是一个 GitHub 公开仓库，尚未做 Zenodo 等归档，故没有可引用的 DOI |
| 公开位置 | **已公开**：`https://github.com/MaoChen1980/twinsieve`（分支 `main`，首个 commit `9f982c5`；**无 tag、无 release**） |
| 外部评审 | **未经外部评审**：全部结论目前只经项目内部测试与变异验证，未同行评审、未外部复跑 |
| 归档 | 无（将来发布建议 Zenodo 等带 DOI 的归档服务） |
| 可引用性 | 按「仓库 URL + commit hash + 环境指纹」方式引用（见下 §7.4） |

### 7.2 将来发布时必须补齐的项（发布清单）

1. **版本号**：语义化版本（`vX.Y.Z`），与 `docs/REPORT.md` §0.2 的轮次号对应。
2. **归档**：把代码、33 个库模块、32 个测试文件、29 个 CLI、37 个 `results/*.json` 与本报告一并归档到带 DOI 的服务。
3. **DOI 获取路径**：归档后由归档服务签发；**不得手工编造或沿用他处 DOI**。
4. **逐项 SHA-256 核对**：本清单 §4 的 37 条指纹是「登记时那次运行」的指纹；发布版必须重算并重新登记（带运行耗时的产物重跑后哈希会变，属预期）。
5. **复现环境声明**：Windows 10.0.26300 / Python 3.13.13 / numpy 2.5.2 / scipy 1.17.1 / pytest 9.0.3，8 逻辑核 / 15 GB 内存，**全部脚本单进程前台**（`--workers 1`）。
6. **引用格式模板**：见 §7.4。

### 7.3 引用本项目产物的边界

- 本项目覆盖的是**孪生素数研究中「计算 / 实验 / 筛法障碍量化」这一分支**，**不是**解析数论全部进展的综述，也**不构成**孪生素数猜想的证明或证伪。
- 引用本项目时**必须同时注明「未经外部评审、无 DOI」**；否则会误导读者以为结论已被外部确认。
- 本项目引用的他人成果（已发表 / 预印本 / 声称三档）逐条列在 `docs/REPORT.md` §4.2 与 §13；转引本项目时应回引一手出处，而不是转引本项目。

### 7.4 当前的引用格式模板（GitHub 公开版）

> Twinsieve project，GitHub 公开仓库 `https://github.com/MaoChen1980/twinsieve`，commit `9f982c5`（**无 DOI、未经外部评审**），`docs/REPORT.md` §10–§13（推进账单 / 思路与推导工具 / 未来方向 / 引用索引）与 `docs/REPRODUCE.md`（37 个 `results/*.json` 的 SHA-256 指纹）。复现环境：Windows 10.0.26300 / Python 3.13.13 / numpy 2.5.2 / scipy 1.17.1 / pytest 9.0.3，单进程前台。
