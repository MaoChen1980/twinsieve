# twin_cover_search — 有界覆盖系统搜索

## 运行方式

```bash
python twin_cover_search.py [--m-max 43] [--n0 45] [--l-max 1000000] [--prefix 500000] [--out manifest.json]
```

- 环境：Python 3（标准库 only，无第三方依赖）。本机实测 Python 3.13.13。
- 退出码：`0` = 干净跑完；`3` = 找到 COVERING；`2` = 参数非法。
- 确定性：同参数 → 字节级相同 manifest（已实测 `cmp` 一致）。
- 运行时间：默认参数实测 4.5 s（门槛 ≤ 10 min）。

## 搜索对象

系统 S = [3, M_max] 内奇模数的非空子集。对奇数 n > max(S)，模 m **杀伤** n 当且仅当
m | n 或 m | (n+2)（此时 n 或 n+2 是合数，(n, n+2) 不可能是孪生对）。

空间 = 所有 lcm(S) ≤ L_max 的非空子集。程序对每个 S 找 ≥ N0 的最小未杀伤奇数 n：

- 找到 → `WITNESS`（该 S 不覆盖）；
- 一个完整周期内没有 → `COVERING`（S 覆盖 N0 之上全部奇数）。

## 找到 COVERING 时为何构成反例（可靠性论证）

1. 覆盖窗口长度 = lcm(S)（杀伤关系只依赖 n 模各 m），一个周期全杀伤 ⇒ 对一切奇数 n ≥ N0 成立。
2. 每次杀伤都经由 n > m 保证除数真小于 n（或 n+2），故被杀伤的数确为合数。
3. 偶数 n > 2 恒为合数，不携带孪生对。
4. 综上：对一切 p > N0，¬(Prime p ∧ Prime (p+2))——这正是孪生素数猜想的逻辑否定
   ∃N ∀p>N ¬(...)，witness 取 N = N0。该结论**不依赖任何搜索界**：M_max / L_max 只限定
   "去哪里找"，找到的对象本身全局有效。

## 未找到时能声明什么（且仅能声明什么）

manifest 的 `completeness_ok: true`（enumerated == subsets_total == 2^|pool|−1）
+ `chain_sha256`（逐子集判定的滚动哈希）构成**空间被完整枚举**的证书：
第三方用同参数复跑即可逐位复核。

这**只**说明"该有界空间内不存在覆盖系统"。它既不证明、也不暗示孪生素数猜想为真；
"未找到"包装成"不可能"是协议明令禁止的（那是 Stage 4 的活，需要独立的无 sorry 证明）。

## 变异测试（改输入必须改输出）

| 运行 | 参数 | checked | chain_sha256 前 16 位 |
| --- | --- | --- | --- |
| 默认 | m_max=43, l_max=1e6 | 65409 | `98587e908051eb44` |
| 变异 1 | m_max=17, n0=19 | 255 | `48fb0600b5afc429` |
| 变异 2 | l_max=1e7, prefix=5000001 | 163741 | `f6907d3c7b41247e` |

三者互不相同（`all_distinct=True`），manifest 分别存于 `out/`。

## manifest 字段

`params` / `pool` / `space`（subsets_total, enumerated, lcm_pruned, checked, completeness_ok）/
`verdicts` / `coverings`（找到时的系统列表）/ `first_witnesses`（前 10 个未覆盖见证）/
`chain_sha256`（全部判定顺序的 SHA-256，确定性核心；runtime 不入 manifest，记于 PROGRESS）。
