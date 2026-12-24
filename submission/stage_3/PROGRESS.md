# PROGRESS — Stage 3

**日期**：2026-12-24　**CLAIM**: `STAGE3_INCREMENT`

## 产物哈希（SHA-256）

| 文件 | SHA-256 |
| --- | --- |
| `search/twin_cover_search.py` | `e24912f7031102c3e3118be35854f790ccaf0a7e262be9e36575c5124b94a907` |
| `search/out/manifest_default.json` | `4868aba20da42daf550cce5cdcf4f5c663e3b8869c4b4ce8f3a0fdfb3e4de17a` |
| `search/out/manifest_mut_m17.json` | `70c0fdffad81fde49b260142f3c43674f1205b3ccffc12fbaa1a2618f6396f98` |
| `search/out/manifest_mut_l1e7.json` | `5be18161f9498c4da63153f243f90114158cef4ae8fdd479c05fd3a9e2c6ea50` |
| `search/README.md` | `e1e8512741945094f7ea796dd724ef0b0512421eb957db2597bc3f326be4683f` |
| `CLAIM.md` | `6bba84e070222764e764a53159580f9fa27fa530ffbb30013b3a4a008b937dd7` |
| `FORBIDDEN_CHECK.md` | `c8b450657fa85ef95c6a9de636a7d007d170fd1a4ebe5711612b199f10a6320b` |

（`PROGRESS.md` 自身哈希按定义不自含。）

## 运行环境

- Python 3.13.13（Anaconda MSC v.1942），标准库 only，确定性程序。
- 三组运行全部在标准硬件上完成，均远低于 10 min 门槛。

## Gate 结果（全部实跑）

| Gate | 结果 | 实测证据 |
| --- | --- | --- |
| Gate 1 禁区扫描 | **PASS** | `FORBIDDEN_CHECK.md` 逐条对照，含"未找到 ≠ 不可能"专项与 Gate 4 可靠性论证条目。 |
| Gate 2 可运行 | **PASS** | 默认 4.5 s、变异 1 0.9 s、变异 2 27.9 s；均退出码 0，无崩溃无超时，输出完整 manifest。 |
| Gate 3 变异测试 | **PASS** | 改输入 → 改输出：三条 `chain_sha256` 互不相同（`all_distinct=True`），checked 数 65409 / 255 / 163741 随参数变化。 |
| Gate 4 目标等价性 | **PASS（Stage 分支）** | 无 REFUTATION 声明，走 Stage 分支：增量即搜索证书本体，manifest 携带 params/pool/chain 可独立复核；"找到 ⇒ 反例"的逻辑可靠性论证见 README（witness = N0 满足猜想否定的存在量词形式）。 |
| Gate 5 人工复核 | 未触发 | 自动门全过后才触发。 |

## 三组运行实测输出

```
RUN 1 default (m_max=43, n0=45, l_max=1e6, prefix=5e5):
  subsets_total=2097151 enumerated=2097151 lcm_pruned=2031742 checked=65409
  WITNESS=65409 COVERING=0  runtime=4.5s  exit=0
  chain_sha256=98587e908051eb44787c8abe552a4166ffbcdb8fc950edc5db2c47c792e803a6

RUN 2 mutated m_max=17 n0=19:
  subsets_total=255 enumerated=255 lcm_pruned=0 checked=255
  WITNESS=255 COVERING=0  runtime=0.9s  exit=0
  chain_sha256=48fb0600b5afc4294944bd2f9ab70ab71ae618c3c39cca2cc0fe56ae39967433

RUN 3 mutated l_max=1e7 prefix=5000001:
  subsets_total=2097151 enumerated=2097151 lcm_pruned=1933410 checked=163741
  WITNESS=163741 COVERING=0  runtime=27.9s  exit=0
  chain_sha256=f6907d3c7b41247e615ffd811e875f9ed516aeebe940435a53875067d5a0a294

确定性复跑：默认参数二次运行与首跑 cmp → BYTE_IDENTICAL。
证书样例：系统 {3}（mask=1）的首个未覆盖奇数 n=47（47,49 均不被 3 整除，独立可核）。
完整性：三份 manifest 均 completeness_ok=true（enumerated == subsets_total == 2^|pool|−1）。
```

## 严格新增可验证对象（相对 Stage 2）

1. **确定性搜索程序** `search/twin_cover_search.py`：穷举有界覆盖系统空间，逐子集判定，滚动哈希链。
2. **三份 manifest 证书**：默认 + 两组变异；每份含 completeness 等式与 chain_sha256，第三方同参数复跑逐位可核。
3. **可靠性论证**（README）：找到 COVERING ⇒ 无条件反例对象（witness = N0），搜索界不削弱已找到对象的有效性。
4. **语义护栏**：未找到的声明范围被显式限制在有界空间内，"不可能"留给 Stage 4 独立证明。

## 结果读数（如实）

- 默认空间内**未找到**任何覆盖系统（65,409 个界内系统全部给出具体未覆盖见证）。
- 这是有界空间的穷举事实，**不是**关于孪生素数猜想的结论。
- Stage 4 候选已在望：孪生对 (59, 61) 可望给出"以 N0 ≤ 59 起步的覆盖证书空间为空"的无 sorry Lean 证明——把本次"未找到"升级为对某一切空间的**无条件不可能**片段。

## 复跑方式

```bash
cd submission/stage_3/search
python twin_cover_search.py --out out/manifest_default.json          # 期望 exit=0，chain 前缀 98587e90…
python twin_cover_search.py --m-max 17 --n0 19 --out out/manifest_mut_m17.json
python twin_cover_search.py --l-max 10000000 --prefix 5000001 --out out/manifest_mut_l1e7.json
```
