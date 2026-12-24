# -*- coding: utf-8 -*-
"""文档 ↔ 磁盘一致性检查（永久资产）。

目的：把「报告里写的数字/产物名/文献条目」与「磁盘上真实存在的东西」绑在一起，
防止出现「文档声称 267 项但实际不是」「§8 列了不存在的产物」「文献表里出现
无出处的行」这类静默失配。

期望值来源：**磁盘实际内容 + 文档字面**（两者互为参照），不依赖任何外部数据。

覆盖：
  A. 文档间数字一致（测试项数、台账条数）
  B. §7 / §8 提到的每个代码与 JSON 资产在磁盘上真实存在
  C. 磁盘上的每个库模块 / 测试文件 / CLI 入口都在 §8（§7 含 CLI）中被登记
  D. §4.2 文献归属表每行都带一手出处（arXiv / DOI / URL / OEIS）
  E. 定位纪律：范围声明在位、不得出现「堪称全领域现状」的旧表述
  G. 算术与口径自洽：§7 / §6 的项数分解、§0 产线表每行的算式、§12.1 的开放子项计数

clause 来源：用户对 REPORT.md 的 review 要求（文档一致性、数字统一、产物可复现、
             文献必须有出处）。
last-change: 2026-12-23 #33 轮：新增第 20 项 `test_bill_of_progress_chapters_present`
             （账单章 §10–§13 必须在位、README 必须给出入口指针）。
             2026-12-23 #33b 轮：新增第 21 项 `test_readme_directory_listing_matches_disk`
             （README §六 目录清单 ↔ 磁盘 `tests/test_*.py` 与根 `run_*.py` 逐项一致、清单内无重复）。
             此前：2026-12-23 #29 轮新增第 18 项 `test_m2b_line_ledger_rows_present`
             （台账组 M2b 的 8 行 M2.9–M2.16——贴下界簇的直径 / 密度 / 判据——
             必须在 §9.1 在位）；第 16/17 项 M2 / N 组、第 15 项 M 组、第 12 项 K 组、
             第 13/14 项 G2/H/I/J 组与 REPRODUCE 资产登记保持有效。
             2026-12-23 #41 轮：新增第 22–24 项（§7 / §6 项数分解自洽 + §0 产线表每行
             算式求和成立 + §12.1 开放子项计数 == §9.2 实际 ⏳ 数）；守卫项数从 21 更新到 24。
             2026-12-24 #42 轮：新增第 25–27 项（多箱侧资产与论文在 §7 / §8 登记且在盘上存在
             + X12·X13 台账行在 §9.1 且状态为「已证」 + §2.22 多箱章节在位）；守卫项数从 24 更新到 27。
             2026-12-24 #43 轮：新增第 28–30 项（装置侧 5 个资产与论文成稿在 §7 / §8 登记且在盘上存在
             + X14 与 X14.1–X14.6 七行在 §9.1 且状态合法（X14–X14.5「已证」/ X14.6「开放」）
             + §2.23 装置侧章节与 X14.1–X14.6 编号在位）；守卫项数从 27 更新到 30。
             2026-12-24 #44 轮：新增第 31–33 项（宽度侧 5 个资产与论文在 §7 / §8 登记且在盘上存在
             + M2c 台账七行在 §9.1 在位且状态合法（M2c.1–M2c.3 / M2c.5–M2c.7「已证」、M2c.4「开放」）
             + §2.24 章节与 M2c.1–M2c.7 编号在位）；守卫项数从 30 更新到 33。
             2026-12-24 #56 轮：新增第 36 项 `test_ledger_richness_invariants`
             （被阻塞行具名前提 / 开放行 9.2 ⏳ / 组 P 证伪行 C-xx 回链）；守卫项数从 35 更新到 36。
             当前共 36 项，
             覆盖面见 REPORT §7 末尾「文档一致性测试的覆盖面」表。
"""
import io
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORT = os.path.join(ROOT, "docs", "REPORT.md")
README = os.path.join(ROOT, "README.md")


def _read(path):
    with io.open(path, encoding="utf-8") as f:
        return f.read()


REPORT_TXT = _read(REPORT)
README_TXT = _read(README)


def _section(txt, start, end=None):
    i = txt.find(start)
    if i < 0:
        return ""
    j = txt.find(end, i + 1) if end else -1
    return txt[i:j] if j > 0 else txt[i:]


# --------------------------------------------------------------- A. 数字一致
def test_test_count_consistent_across_documents():
    """§6 的实测项数 N 必须在 §0 / §7 / README 中以同一 N 出现。"""
    m = re.search(r"pytest tests/ -q` → \*\*(\d+) passed in", REPORT_TXT)
    assert m, "§6 未找到 `pytest tests/ -q` 的实测项数"
    n = int(m.group(1))
    assert ("**%d passed" % n) in REPORT_TXT, "§0 产线表未写全量 %d passed" % n
    assert ("（%d 项" % n) in REPORT_TXT, "§7 复现命令块未写 %d 项" % n
    assert ("%d passed" % n) in README_TXT, "README 未写 %d passed" % n
    assert ("当前 %d 项" % n) in README_TXT, "README 快速开始未写当前 %d 项" % n


def test_ledger_count_consistent_across_documents():
    """台账条数在 §0 / §9.1 / README 三处必须一致。"""
    m = re.search(r"拆成 \*\*(\d+) 条\*\*?原子命题", REPORT_TXT)
    assert m, "§0 未找到台账条数"
    n = int(m.group(1))
    assert ("台账（%d 条）" % n) in REPORT_TXT, "§9.1 标题条数与 §0 不一致"
    assert ("拆成 **%d 条**原子命题" % n) in README_TXT, "README 台账条数与 §0 不一致"


def test_ledger_group_count_matches_rows():
    """§9.1 标题里的条数与实际台账行数（| X | ... 开头）一致。"""
    body = _section(REPORT_TXT, "### 9.1 台账", "### 9.2")
    rows = [ln for ln in body.splitlines()
            if ln.startswith("| ") and not ln.startswith("|---") and "|" in ln[2:]]
    # 台账行以组号或序号开头，形如 "| A1 | ..." / "| **A1** | ..."
    numbered = [ln for ln in rows
                if re.match(r"^\|\s*(\*\*)?[A-Z]\d+", ln)]
    m = re.search(r"### 9\.1 台账（(\d+) 条）", REPORT_TXT)
    assert m
    assert len(numbered) == int(m.group(1)), (
        "§9.1 标题写 %s 条，实际台账行 %d 行" % (m.group(1), len(numbered)))


# --------------------------------------------------------------- B. 资产存在
def _mentioned_paths(section_txt):
    """从代码块 / 正文里抽出本项目自己的文件路径。"""
    names = set()
    # .jsonl 盲导出数据集也是本项目交付物（#44c 轮新增），路径正则一并覆盖；
    # 断言仍是「文档点名的每个路径都必须在磁盘上存在」，强度未降低。
    for m in re.finditer(r"(twinsieve/[\w./-]+\.py|tests/test_[\w]+\.py|run_[\w]+\.py|results/[\w.]+\.jsonl?)", section_txt):
        names.add(m.group(1))
    return names


def test_section7_and_8_assets_exist_on_disk():
    """§7 / §8 里出现的每个本项目文件都必须在磁盘上存在。"""
    for sec, txt in (("§7", _section(REPORT_TXT, "## 7.", "## 8.")),
                      ("§8", _section(REPORT_TXT, "## 8.", "## 9."))):
        for rel in sorted(_mentioned_paths(txt)):
            path = os.path.join(ROOT, rel.replace("/", os.sep))
            assert os.path.exists(path), "%s 提到但磁盘上不存在：%s" % (sec, rel)


def test_results_json_listed_in_section8_exist():
    """§8 的 results 说明里点名的 JSON 必须真实存在。"""
    sec8 = _section(REPORT_TXT, "## 8.", "## 9.")
    for rel in sorted(_mentioned_paths(sec8)):
        if rel.startswith("results/"):
            path = os.path.join(ROOT, rel.replace("/", os.sep))
            assert os.path.exists(path), "§8 点名但不存在：%s" % rel


# --------------------------------------------------------------- C. 磁盘被登记
def test_every_library_module_is_listed_in_section8():
    """磁盘上的每个 twinsieve 模块都要在 §8 产物清单里出现。"""
    sec8 = _section(REPORT_TXT, "## 8.", "## 9.")
    pkg = os.path.join(ROOT, "twinsieve")
    for name in sorted(os.listdir(pkg)):
        if not name.endswith(".py"):
            continue
        if name == "__init__.py":
            continue  # dunder 包初始化文件不是「产物模块」，不算登记项
        assert name in sec8, "twinsieve/%s 未登记在 §8" % name


def test_every_test_file_and_cli_is_listed():
    """每个测试文件与 CLI 入口都要在 §8（CLI 还要在 §7）被登记。"""
    sec8 = _section(REPORT_TXT, "## 8.", "## 9.")
    sec7 = _section(REPORT_TXT, "## 7.", "## 8.")
    tests_dir = os.path.join(ROOT, "tests")
    for name in sorted(os.listdir(tests_dir)):
        if name.startswith("test_") and name.endswith(".py"):
            assert name in sec8, "tests/%s 未登记在 §8" % name
    for name in sorted(os.listdir(ROOT)):
        if name.startswith("run_") and name.endswith(".py"):
            assert name in sec8, "%s 未登记在 §8" % name
            assert name in sec7, "%s 未登记在 §7 复现命令" % name


# --------------------------------------------------------------- D. 文献出处
def test_section_4_2_rows_all_cite_primary_sources():
    """§4.2 的每条文献归属行都必须带一手出处标记。"""
    sec = _section(REPORT_TXT, "### 4.2", "### 4.3")
    assert sec, "报告缺少 §4.2 文献归属表"
    rows = [ln for ln in sec.splitlines()
            if re.match(r"^\|\s*\d+\s*\|", ln)]
    assert len(rows) >= 10, "§4.2 只有 %d 条归属行" % len(rows)
    for ln in rows:
        assert re.search(r"arXiv|doi|http|OEIS", ln), (
            "文献行缺一手出处：%s" % ln[:80])


def test_literature_chapter_distinguishes_published_vs_preprint():
    """预印本 / 声称必须被显式标注（不得把声称当定理）。"""
    sec = _section(REPORT_TXT, "### 4.2", "### 4.3")
    assert "预印本" in sec, "§4.2 未区分预印本与已发表"
    assert "声称" in sec or "被阻塞" in sec, "§4.2 未标注「声称」类结论"


# --------------------------------------------------------------- E. 定位纪律
def test_scope_statement_present_and_no_overclaim():
    """范围声明必须在位；旧的过度表述不得复现。"""
    assert "范围声明" in REPORT_TXT, "报告缺少范围声明"
    assert "范围声明" in README_TXT, "README 缺少范围声明"
    assert "堪称当前孪生素数研究现状" not in REPORT_TXT
    assert "不是" in _section(REPORT_TXT, "### 4.4", "### 4.5")


def test_j_line_ledger_rows_present():
    """组 J 的 7 条台账行必须在 §9.1 出现。"""
    body = _section(REPORT_TXT, "### 9.1", "### 9.2")
    for j in range(1, 8):
        assert re.search(r"^\|\s*(\*\*)?J%d\b" % j, body, re.M), "台账缺 J%d 行" % j


def test_k_line_ledger_rows_present():
    """组 K 的 8 条台账行必须在 §9.1 出现（K 线入账的完整性检查）。

    clause 来源：用户要求「任何推进要记录到账本」+ 产线 K 入账（#26 轮）。
    期望值来源：文档字面（台账行必须存在），不依赖外部数据。
    scope：pass = 8 行在位；fail = 缺任意一行。不校验各行的数学内容。
    """
    body = _section(REPORT_TXT, "### 9.1", "### 9.2")
    for k in range(1, 9):
        assert re.search(r"^\|\s*(\*\*)?K%d\b" % k, body, re.M), "台账缺 K%d 行" % k


# --------------------------------------------------------------- F. 公开可复现资产
def test_reproduce_doc_lists_every_result_json():
    """`docs/REPRODUCE.md` 必须存在，且逐个列出 `results/` 下的每个 JSON 与其 SHA-256。

    clause 来源：用户要求「全领域公开可复现资产」（#26 轮）——复现资产不能只存在于
                 报告正文，必须有一份独立的、带哈希指纹的复现清单。
    期望值来源：磁盘实际文件名（`results/*.json`）+ 文档字面。
    scope：pass = 每个 results JSON 在复现清单里出现且带 64 位十六进制哈希；
           fail = 清单缺失/漏登记某产物/哈希格式不对。
           **不校验哈希与当前磁盘内容一致**——带运行耗时的产物重跑后哈希会变，
           清单里的指纹对应「登记时的那次运行」。
    """
    path = os.path.join(ROOT, "docs", "REPRODUCE.md")
    assert os.path.exists(path), "缺少 docs/REPRODUCE.md（公开可复现资产清单）"
    txt = _read(path)
    res_dir = os.path.join(ROOT, "results")
    names = sorted(n for n in os.listdir(res_dir) if n.endswith(".json"))
    assert names, "results/ 下没有 JSON 产物"
    for n in names:
        assert n in txt, "docs/REPRODUCE.md 未登记产物：results/%s" % n
    # 哈希必须是 64 位十六进制
    hashes = re.findall(r"`([0-9a-f]{64})`", txt)
    assert len(hashes) >= len(names), (
        "docs/REPRODUCE.md 的 SHA-256 条目 %d 条 < 产物数 %d" % (len(hashes), len(names)))


def test_reproduce_doc_states_publication_status():
    """复现清单必须如实写明公开状态与 DOI 状态（不得虚构 DOI）。"""
    txt = _read(os.path.join(ROOT, "docs", "REPRODUCE.md"))
    assert "DOI" in txt, "复现清单未说明 DOI 状态"
    assert "未发布" in txt or "无 DOI" in txt, "复现清单未如实标注 DOI 缺失"
    assert "未经外部评审" in txt, "复现清单未标注「未经外部评审」"


def test_m_line_ledger_rows_present():
    """台账组 M（元结构层）的 8 行（M1.1–M1.8）必须在 §9.1 在位。

    clause 来源：用户指令「用元结构范式把孪素领域所有命题推进」→ 新增产线 M，
                 必须有独立的命题级拆分（与 J / K 组同纪律）。
    期望值来源：文档字面（§9.1 的表格行）+ 编号清单（M1.1..M1.8）。
    scope：pass = 8 个编号行全部在 §9.1 区间出现；
           fail = 缺行 / 编号写错 / 行落在 §9.1 之外。
    """
    body = REPORT_TXT.split("### 9.1")[1].split("### 9.2")[0]
    for i in range(1, 9):
        pat = r"\|\s*(\*\*)?M1\.%d\b" % i
        assert re.search(pat, body), "§9.1 缺少台账行 M1.%d" % i


def test_m2_line_ledger_rows_present():
    """台账组 M2（连续阻碍强度谱）的 8 行（M2.1–M2.8）必须在 §9.1 在位。

    clause 来源：用户指令「用元结构方法把孪生领域所有命题推进一下」→ M2 把 E 线的
                 二元可容许性判定分级化为连续阻碍强度，必须有独立的命题级拆分。
    期望值来源：文档字面（§9.1 的表格行）+ 编号清单（M2.1..M2.8）。
    scope：pass = 8 个编号行全部在 §9.1 区间出现；
           fail = 缺行 / 编号写错 / 行落在 §9.1 之外。
    """
    body = REPORT_TXT.split("### 9.1")[1].split("### 9.2")[0]
    for i in range(1, 9):
        pat = r"[|][ ]*M2[.]%d[ ]*[|]" % i
        assert re.search(pat, body), "§9.1 缺少台账行 M2.%d" % i


def test_m2b_line_ledger_rows_present():
    """台账组 M2b（贴下界簇的直径 / 密度 / 判据）的 8 行（M2.9–M2.16）必须在 §9.1 在位。

    clause 来源：用户指令「用元结构方法把孪生领域所有命题推进一下」→ 产线 M2b 把
                 可容许性判据**下界化与极值化**（d_min / d_floor / 密度极值 / 复合判据），
                 必须有独立的命题级拆分。
    期望值来源：文档字面（§9.1 的表格行）+ 编号清单（M2.9..M2.16）。
    scope：pass = 8 个编号行全部在 §9.1 区间出现；
           fail = 缺行 / 编号写错 / 行落在 §9.1 之外。
    """
    body = REPORT_TXT.split("### 9.1")[1].split("### 9.2")[0]
    for i in range(9, 17):
        pat = r"[|][ ]*M2[.]%d[ ]*[|]" % i
        assert re.search(pat, body), "§9.1 缺少台账行 M2.%d" % i


def test_n_line_ledger_rows_present():
    """台账组 N（全领域命题导航）的 8 行（N1–N8）必须在 §9.1 在位。

    clause 来源：用户指令「我们最终要在孪生素数全领域推进，全领域交叉引导推进」→
                 §4.8 的导航图必须落到台账层，形成可逐条推进的入口。
    期望值来源：文档字面（§9.1 的表格行）+ 编号清单（N1..N8）。
    scope：pass = 8 个编号行全部在 §9.1 区间出现；
           fail = 缺行 / 编号写错 / 行落在 §9.1 之外。
    """
    body = REPORT_TXT.split("### 9.1")[1].split("### 9.2")[0]
    for i in range(1, 9):
        pat = r"[|][ ]*N%d[ ]*[|]" % i
        assert re.search(pat, body), "§9.1 缺少台账行 N%d" % i


def test_readme_pipeline_table_matches_report_section0():
    """README §四 的产线表必须与 REPORT §0 的产线表**逐键一致**（集合相等 + 数量相等）。

    clause 来源：用户指令「更新 Readme：这个代码库是干什么的，做到什么地步了，如何使用」，
                 以及此前 #27 轮 review 指出的同类错位（REPORT §0 残留「D 线」指向不存在章节）。
                 该错位在 README 侧复发过一次（README 旧版残留「D 奇异级数 / 算术化建模」产线行，
                 而 REPORT §0 只有 13 条产线、无 D 产线；台账「组 D」是台账组、不是产线）。
    期望值来源：文档字面（REPORT §0 表格行与 README §四 表格行的产线键）——两者互为参照，
                 不依赖任何外部数据；键取表格行首的 `| **<键>` 形式。
    scope：pass = 两张表的产线键集合相等，且键数与 REPORT §0 行数相同；
           fail = README 多出 / 缺少产线键，或键名写错（例：README 有 D、REPORT 无）。
    失败分诊：若 REPORT §0 真的新增了产线而 README 未跟上 → 改 README；
              若 README 有 REPORT 未登记的「产线」→ 多半是**旧版残留行**，应删或并入既有产线。
    last-change: 2026-12-23 #30 轮新增（README 重构轮）。
    """
    sec0 = REPORT_TXT.split("## 0. 结论")[1].split("## 1. 产线 A")[0]
    report_keys = set(re.findall(r"[|][ ]*[*][*]([A-Za-z0-9]+)[.][ ]", sec0))
    readme_sec = README_TXT.split("## 四、")[1].split("## 五、")[0]
    readme_keys = set(re.findall(r"[|][ ]*[*][*]([A-Za-z0-9]+)[ ]", readme_sec))
    assert report_keys, "REPORT §0 未解析到任何产线键"
    assert readme_keys, "README §四 未解析到任何产线键"
    assert readme_keys == report_keys, (
        "README 产线表与 REPORT §0 不一致；README 多出 %s / 缺少 %s"
        % (sorted(readme_keys - report_keys), sorted(report_keys - readme_keys))
    )
    assert len(readme_keys) == len(
        [l for l in sec0.split("\n") if re.match(r"[|][ ]*[*][*][A-Za-z0-9]+[.][ ]", l)]
    ), "README 产线键数与 REPORT §0 产线行数不一致"


def test_bill_of_progress_chapters_present():
    """账单章 §10–§13 必须在位，且 README 必须给出指向它们的入口指针。

    clause 来源：用户指令「更新 docs 下面文档：这是你前进的账单，一路走来的过程，推导的节点，
                 所有的成果，未来的方向，对别人的引用」+「还有你的思路，你的推导工具都写进去，
                 后续拿着这个文档就能直接开工继续」（#33 轮）。
    期望值来源：文档字面（四个章节标题 + README 指针句），不依赖任何外部数据。
    scope：pass = REPORT 同时含 §10/§11/§12/§13 四个标题，且 README 同时提到 §10 与 §13；
           fail = 任一章节缺失，或 README 没有入口指针（接手人找不到账单章）。
    不校验各章的数学内容——那由台账与永久测试负责。
    """
    for ch in ("## 10. ", "## 11. ", "## 12. ", "## 13. "):
        assert ch in REPORT_TXT, "报告缺少账单章节：%s" % ch.strip()
    assert "§10" in README_TXT and "§13" in README_TXT, "README 未给出 §10–§13 的入口指针"


def test_readme_directory_listing_matches_disk():
    """README §六 的目录清单必须与磁盘上的测试文件 / CLI 入口**逐项一致**（集合相等 + 清单内无重复）。

    clause 来源：用户 review 指出「`test_singular` 在可见目录清单里仍出现两次 …… 删一次」，
                 并指出 README §六 目录清单与磁盘实际文件的逐项一致性**从未被自动校验**
                 （#31 轮 §0.2 行末已把这条记为「可选补的一致性测试」）。
    处置口径：核验发现该重复项在**当前磁盘上已不存在**（#31 轮已删；README §六 中
                 `test_singular` 恰好出现 1 次，REPORT §8 的 21 个测试文件各 1 次）⇒ 本轮
                 **不删任何条目**（删除会造成资产缺失，反而使第 7 项守卫失败），改为把
                 「清单集合 == 磁盘集合 且 清单内无重复」固化成永久守卫（第 21 项），
                 使 #31 轮的修复不再依赖记忆。
    期望值来源：**磁盘实际内容**（`tests/test_*.py`、根目录 `run_*.py`）+ README §六 代码块字面，
                 两者互为参照，不依赖任何外部数据。
    scope：pass = README §六 清单里的 `test_*` / `run_*` 名称集合与磁盘集合相等，且清单内无重复项；
           fail = 清单重复列了某项 / 清单漏了磁盘上某项 / 清单写了磁盘上不存在的项。
    失败分诊：disk 有而 README 无 ⇒ README 漏登记（补 README）；
              README 有而 disk 无 ⇒ README 是残留项（删 README 那行，不动磁盘资产）。
    last-change: 2026-12-23 #33b 轮新增（第 21 项）。
    """
    sec = README_TXT.split("## 六、")[1]
    parts = sec.split("```")
    assert len(parts) >= 3, "README §六 未找到目录结构代码块"
    block = parts[1]
    listed = re.findall(r"\b(?:test|run)_[A-Za-z0-9_]+", block)
    assert listed, "README §六 目录结构块未解析出任何 test_*/run_* 名称"
    dup = sorted(set(n for n in listed if listed.count(n) > 1))
    assert not dup, "README §六 目录清单里有重复项：%s" % dup
    disk_tests = set(
        f[:-3] for f in os.listdir(os.path.join(ROOT, "tests"))
        if f.startswith("test_") and f.endswith(".py")
    )
    disk_runs = set(
        f[:-3] for f in os.listdir(ROOT)
        if f.startswith("run_") and f.endswith(".py")
    )
    listed_tests = set(n for n in listed if n.startswith("test_"))
    listed_runs = set(n for n in listed if n.startswith("run_"))
    assert listed_tests == disk_tests, (
        "README §六 的测试文件清单与磁盘不一致；README 多出 %s / 缺少 %s"
        % (sorted(listed_tests - disk_tests), sorted(disk_tests - listed_tests))
    )
    assert listed_runs == disk_runs, (
        "README §六 的 CLI 入口清单与磁盘不一致；README 多出 %s / 缺少 %s"
        % (sorted(listed_runs - disk_runs), sorted(disk_runs - listed_runs))
    )


# --------------------------------------------------------------- G. 算术 / 口径自洽
def _count_defined_tests(path):
    """统计一个文件里实际定义的 `def test_...` 函数个数。"""
    src = _read(path)
    return len(re.findall(r"^def (test_\w+)\s*\(", src, re.M))


def test_section7_test_count_split_is_arithmetically_consistent():
    """§7 / §6 的项数分解必须自洽：N = 数学测试 M + 文档一致性测试 D；「其余 K」= M；
    D = 磁盘上 `tests/test_report_consistency.py` 实际定义的守卫数；§6 与 §7 口径一致。

    clause 来源：#41 轮实测失配——§7 同段写「612 项 = 数学测试 591 项 + 文档一致性测试 21 项」
                 却把「其余」写成 581 项（#40 轮 602 项时代的残留值），同段自相矛盾。
    期望值来源：**文档字面**（§7 / §6 的分解式）+ **磁盘实际内容**（本文件里 `def test_` 的条数），
                 两者互为参照，不依赖任何外部数据。
    scope：pass = §7 与 §6 的 N / M / D 三元组相同、M + D == N、「其余 K」== M、
            D == 磁盘守卫函数数、§6 实测 passed 数 == N；
           fail = 任一分解式不成立 / §6 与 §7 口径分叉 / 文档声明的守卫数与磁盘不符。
    失败分诊：磁盘守卫数变了但文档没改 ⇒ 改文档的 D 与 N；文档算式自相矛盾 ⇒ 改算式本身
              （先核对 `pytest --collect-only -q` 实测条数再改）。
    last-change: 2026-12-23 #41 轮新增（第 22 项）。
    """
    sec7 = REPORT_TXT.split("## 7. 复现命令")[1].split("## 8. 产物清单")[0]
    m = re.search(r"单元测试（(\d+) 项 = \*\*数学测试 (\d+) 项 \+ 文档一致性测试 (\d+) 项\*\*", sec7)
    assert m, "§7 未找到「单元测试（N 项 = 数学测试 M 项 + 文档一致性测试 D 项）」"
    n, math_n, doc_n = (int(m.group(i)) for i in (1, 2, 3))
    assert math_n + doc_n == n, "§7 项数分解不自洽：%d + %d != %d" % (math_n, doc_n, n)
    mk = re.search(r"其余 (\d+) 项全部针对独立来源的期望值", sec7)
    assert mk, "§7 未找到「其余 K 项全部针对独立来源的期望值」"
    k = int(mk.group(1))
    assert k == math_n, "§7「其余 %d 项」应等于数学测试 %d 项" % (k, math_n)
    disk_doc = _count_defined_tests(os.path.join(ROOT, "tests", "test_report_consistency.py"))
    assert doc_n == disk_doc, "§7 声明文档一致性测试 %d 项，磁盘实际定义 %d 项" % (doc_n, disk_doc)
    sec6 = REPORT_TXT.split("## 6. 未验证")[1].split("## 7. 复现命令")[0]
    m6 = re.search(r"\*\*口径\*\*：(\d+) = \*\*数学测试 (\d+) 项\*\*.*?\+ \*\*文档一致性测试 (\d+) 项\*\*",
                   sec6, re.S)
    assert m6, "§6 未找到「口径：N = 数学测试 M 项 + 文档一致性测试 D 项」"
    assert (int(m6.group(1)), int(m6.group(2)), int(m6.group(3))) == (n, math_n, doc_n), \
        "§6 与 §7 的项数口径不一致"
    m6b = re.search(r"pytest tests/ -q` → \*\*(\d+) passed", sec6)
    assert m6b and int(m6b.group(1)) == n, "§6 实测 passed 数与 §7 的 N 不一致"


def test_section0_pipeline_row_totals_are_arithmetically_consistent():
    """§0 产线表每行「本轮后全量 N passed（= a + b + …）」的求和必须等于 N。

    clause 来源：#41 轮实测失配——§0 产线表 Y 行写「612 passed（= 591 + 18）」，求和为 609，
                 算式不成立；且 X / Y 两行把 #40b 之后的当前总数 612 写成了「本轮后」的完成快照。
    期望值来源：**文档字面**（§0 产线表每行自己声明的 total 与加数），不依赖外部数据；
                 口径（各行 passed 数是「该行完成时的快照」）取自 §0 上方的说明句。
    scope：pass = 所有带「本轮后全量 N passed（= …）」的产线行，其加数之和 == N，
            且解析到的行数不少于 10（防止正则失效导致的假绿）；
           fail = 某一行的算式求和 ≠ 它声明的 total（Y 行即由此捕获）。
    失败分诊：算式不成立 ⇒ 按该产线真实完成时的快照重写算式（不要改守卫去迁就文档）；
              解析行数不足 ⇒ 文档的写法变了（措辞漂移），需同步更新本守卫的匹配式。
    last-change: 2026-12-23 #41 轮新增（第 23 项）。
    """
    sec0 = REPORT_TXT.split("## 0. 结论")[1].split("## 1. 产线 A")[0]
    rows = [ln for ln in sec0.split("\n") if re.match(r"\|\s*\*\*[A-Za-z0-9]+\.\s", ln)]
    assert rows, "§0 未解析到任何产线表行"
    checked = 0
    for ln in rows:
        m = re.search(r"本轮后全量\s*\**(\d+)\s*passed\**\s*（=\s*([^；：）]+)", ln)
        if not m:
            continue
        total = int(m.group(1))
        nums = [int(x) for x in re.findall(r"\d+", m.group(2))]
        assert nums, "§0 产线表行的算式里没有数字：%s" % ln[:100]
        assert sum(nums) == total, (
            "§0 产线表行的算式不成立（求和 %d != 声明 %d）：%s" % (sum(nums), total, ln[:120]))
        checked += 1
    assert checked >= 10, "只解析到 %d 行带算式的产线行（守卫失效？）" % checked


def test_open_item_count_matches_section9_2():
    """§12.1 声明的开放子项数必须等于 §9.2 区间内 `⏳` 标记的实际计数。

    clause 来源：§12.1 把 §9.2 称为「权威的开放项清单」并声明子项总数，两处必须一致，
                 否则读者按 §12.1 的数字规划工作量会与 §9.2 的实际条数对不上。
    期望值来源：**文档字面**（§9.2 区间内 `⏳` 标记的实际出现次数），不依赖外部数据。
    scope：pass = §12.1 声明的 N == §9.2 区间内 `⏳` 标记数；
           fail = 两处不一致（说明 §12.1 的数字过期，或 §9.2 增删了子项但未回填 §12.1）。
    失败分诊：以 §9.2 的实际条数为准，回填 §12.1 的声明（§9.2 是权威清单）。
    last-change: 2026-12-23 #41 轮新增（第 24 项）。
    """
    sec92 = REPORT_TXT.split("### 9.2")[1].split("### 9.3")[0]
    actual = sec92.count("\u23f3")
    m = re.search(r"共\s*(\d+)\s*个\s*`\u23f3 未完成` 子项", REPORT_TXT)
    assert m, "§12.1 未找到「共 N 个 `⏳ 未完成` 子项」的声明"
    claimed = int(m.group(1))
    assert claimed == actual, (
        "§12.1 声明 %d 个开放子项，§9.2 区间实际 %d 个 ⏳ 标记" % (claimed, actual))


# --------------------------------------------------------------- H. #42 轮多箱侧登记
def test_multibox_assets_and_paper_are_registered():
    """§7 / §8 必须登记本轮多箱侧资产与论文成稿，且每个都在磁盘上真实存在。

    clause 来源：#42 轮交付了多箱侧代码 + CLI + 测试 + 结果 + 英文工具论文；
                 报告 §7（复现命令）与 §8（产物清单）是读者的入口，两处都必须能指到它们。
    期望值来源：**文档字面 + 磁盘实际存在性**（不依赖外部数据）。
    scope：pass = 5 个资产在 §7 / §8 都被点名、且磁盘上全部存在；
           fail = 任一资产漏登记或磁盘上不存在（读者照文档跑会失败）。
    失败分诊：漏登记 → 补 §7 / §8；磁盘缺失 → 重跑 CLI 重新生成产物。
    last-change: 2026-12-24 #42 轮新增（第 25 项）。
    """
    sec7 = _section(REPORT_TXT, "## 7.", "## 8.")
    sec8 = _section(REPORT_TXT, "## 8.", "## 9.")
    # §7 用完整相对路径登记（复现命令块）；§8 用「目录树 + 裸文件名」登记（产物清单），
    # 故两处各用各自的文件名口径匹配；磁盘存在性一律用完整相对路径判定。
    required = [
        # (磁盘相对路径, §7 匹配式, §8 匹配式)
        ("twinsieve/multibox.py", r"twinsieve/multibox\.py", r"(?<![\w/])multibox\.py"),
        ("run_multibox.py", r"run_multibox\.py", r"(?<![\w/])run_multibox\.py"),
        ("tests/test_multibox.py", r"tests/test_multibox\.py", r"(?<![\w/])test_multibox\.py"),
        ("results/multibox.json", r"results/multibox\.json", r"results/multibox\.json"),
        ("docs/papers/multibox-buchstab-optimizer.md",
         r"docs/papers/multibox-buchstab-optimizer\.md",
         r"docs/papers/multibox-buchstab-optimizer\.md"),
    ]
    for rel, pat7, pat8 in required:
        assert re.search(pat7, sec7), "§7 未登记多箱侧资产：%s" % rel
        assert re.search(pat8, sec8), "§8 未登记多箱侧资产：%s" % rel
        assert os.path.exists(os.path.join(ROOT, rel.replace("/", os.sep))), \
            "文档登记但磁盘上不存在：%s" % rel


def test_multibox_ledger_rows_present():
    """台账组 X 必须含 X12 / X12.0 / X12.1 / X12.2 / X13 五行且状态为「已证」。

    clause 来源：§9 是「报告里所有可判真伪原子命题」的权威清单；#42 轮的 5 条新命题
                 必须逐条在位，缺任一行即视为台账与正文脱节。
    期望值来源：**文档字面**（§9.1 表格行的编号与状态列），不依赖外部数据。
    scope：pass = 五行都在位且状态列均为「已证」；
           fail = 缺行 / 状态不是「已证」（状态词只有已证 / 已证伪 / 开放 / 被阻塞四个）。
    失败分诊：以 §9.1 表格为准补行；状态不符说明结论被推翻，应改为「已证伪」或「开放」。
    last-change: 2026-12-24 #42 轮新增（第 26 项）。
    """
    sec91 = _section(REPORT_TXT, "### 9.1", "### 9.2")
    assert sec91, "报告缺少 §9.1 台账表"
    rows = {}
    for ln in sec91.splitlines():
        m = re.match(r"^\|\s*\*{0,2}([A-Z][0-9]+(?:\.[0-9]+)?)\*{0,2}\s*\|", ln)
        if m:
            rows[m.group(1)] = ln
    for key in ["X12", "X12.0", "X12.1", "X12.2", "X13"]:
        assert key in rows, "§9.1 缺少台账行：%s" % key
        assert "已证" in rows[key], "§9.1 台账行 %s 的状态不是「已证」：%s" % (key, rows[key][:120])
        assert "已证伪" not in rows[key].split("|")[2], \
            "§9.1 台账行 %s 的状态被标成「已证伪」：%s" % (key, rows[key][:120])


def test_section2_22_multibox_section_present():
    """报告必须含 §2.22 章节与 `X12.0` / `X13` 两个编号。

    clause 来源：#42 轮新增「产线 X 多箱侧」章节（§2.22），它是台账 5 条新命题的正文依据；
                 章节被后续编辑误删时台账会变成「无出处」，故固化为永久守卫。
    期望值来源：**文档字面**（章节标题与命题编号），不依赖外部数据。
    scope：pass = §2.22 标题在位且文中出现 X12.0 与 X13；
           fail = 章节被删 / 编号被删（台账失去正文依据）。
    失败分诊：从版本快照或 git 恢复 §2.22 章节。
    last-change: 2026-12-24 #42 轮新增（第 27 项）。
    """
    assert "### 2.22" in REPORT_TXT, "报告缺少 §2.22（产线 X 多箱侧）章节"
    sec = _section(REPORT_TXT, "### 2.22", "## 3.")
    assert sec, "§2.22 章节内容为空"
    for key in ["X12.0", "X13"]:
        assert key in sec, "§2.22 章节缺少编号 %s" % key


# --------------------------------------------------------------- I. #43 轮装置侧登记
def test_leverage_assets_and_paper_are_registered():
    """§7 / §8 必须登记本轮装置侧资产与论文成稿，且每个都在磁盘上真实存在。

    clause 来源：#43 轮交付了装置侧代码 + CLI + 测试 + 结果 + 英文论文；
                 报告 §7（复现命令）与 §8（产物清单）是读者的入口，两处都必须能指到它们。
    期望值来源：**文档字面 + 磁盘实际存在性**（不依赖外部数据）。
    scope：pass = 5 个资产在 §7 / §8 都被点名、且磁盘上全部存在；
           fail = 任一资产漏登记或磁盘上不存在（读者照文档跑会失败）。
    失败分诊：漏登记 → 补 §7 / §8；磁盘缺失 → 重跑 CLI 重新生成产物。
    last-change: 2026-12-24 #43 轮新增（第 28 项）。
    """
    sec7 = _section(REPORT_TXT, "## 7.", "## 8.")
    sec8 = _section(REPORT_TXT, "## 8.", "## 9.")
    # §7 用完整相对路径登记（复现命令块）；§8 用「目录树 + 裸文件名」登记（产物清单），
    # 故两处各用各自的文件名口径匹配；磁盘存在性一律用完整相对路径判定。
    required = [
        # (磁盘相对路径, §7 匹配式, §8 匹配式)
        ("twinsieve/leverage.py", r"twinsieve/leverage\.py", r"(?<![\w/])leverage\.py"),
        ("run_leverage.py", r"run_leverage\.py", r"(?<![\w/])run_leverage\.py"),
        ("tests/test_leverage.py", r"tests/test_leverage\.py", r"(?<![\w/])test_leverage\.py"),
        ("results/leverage.json", r"results/leverage\.json", r"results/leverage\.json"),
        ("docs/papers/parity-device-reach-and-blind-spot.md",
         r"docs/papers/parity-device-reach-and-blind-spot\.md",
         r"docs/papers/parity-device-reach-and-blind-spot\.md"),
    ]
    for rel, pat7, pat8 in required:
        assert re.search(pat7, sec7), "§7 未登记装置侧资产：%s" % rel
        assert re.search(pat8, sec8), "§8 未登记装置侧资产：%s" % rel
        assert os.path.exists(os.path.join(ROOT, rel.replace("/", os.sep))), \
            "文档登记但磁盘上不存在：%s" % rel


def test_leverage_ledger_rows_present():
    """台账组 X 必须含 X14 与 X14.1–X14.6 七行；X14–X14.5 为「已证」、X14.6 为「开放」。

    clause 来源：§9 是「报告里所有可判真伪原子命题」的权威清单；#43 轮的 7 条新命题
                 必须逐条在位，且状态必须与正文一致——X14.6 是**观测级**趋势命题，
                 其渐近形式仅推导未验证，故必须登记为「开放」而非「已证」。
    期望值来源：**文档字面**（§9.1 表格行的编号与状态列），不依赖外部数据。
    scope：pass = 七行都在位，且六个定理行状态为「已证」、X14.6 状态为「开放」；
           fail = 缺行 / 状态越界（状态词只有已证 / 已证伪 / 开放 / 被阻塞四个）。
    失败分诊：以 §9.1 表格为准补行；X14.6 若已被数值验证并写进 §2.23.8，可改为「已证」
               （同时必须把渐近形式的校准状态一并更新）。
    last-change: 2026-12-24 #43 轮新增（第 29 项）。
    """
    sec91 = _section(REPORT_TXT, "### 9.1", "### 9.2")
    assert sec91, "报告缺少 §9.1 台账表"
    rows = {}
    for ln in sec91.splitlines():
        m = re.match(r"^\|\s*\*{0,2}([A-Z][0-9]+(?:\.[0-9]+)?)\*{0,2}\s*\|", ln)
        if m:
            rows[m.group(1)] = ln
    proved = ["X14", "X14.1", "X14.2", "X14.3", "X14.4", "X14.5"]
    for key in proved:
        assert key in rows, "§9.1 缺少台账行：%s" % key
        assert "已证" in rows[key], "§9.1 台账行 %s 的状态不是「已证」：%s" % (key, rows[key][:120])
        assert "已证伪" not in rows[key].split("|")[2], \
            "§9.1 台账行 %s 的状态被标成「已证伪」：%s" % (key, rows[key][:120])
    assert "X14.6" in rows, "§9.1 缺少台账行：X14.6"
    status56 = rows["X14.6"].split("|")[3].strip()
    assert status56 == "开放", \
        "§9.1 台账行 X14.6 的状态应为「开放」（观测级 / 渐近形式未验证），实为「%s」：%s" % (
            status56, rows["X14.6"][:120])


def test_section2_23_device_section_present():
    """报告必须含 §2.23 章节与 `X14.1`–`X14.6` 六个编号。

    clause 来源：#43 轮新增「产线 X 装置侧」章节（§2.23），它是台账 7 条新命题的正文依据；
                 章节被后续编辑误删时台账会变成「无出处」，故固化为永久守卫。
    期望值来源：**文档字面**（章节标题与命题编号），不依赖外部数据。
    scope：pass = §2.23 标题在位且文中出现 X14.1–X14.6 六个编号；
           fail = 章节被删 / 编号被删（台账失去正文依据）。
    失败分诊：从版本快照或 git 恢复 §2.23 章节。
    last-change: 2026-12-24 #43 轮新增（第 30 项）。
    """
    assert "### 2.23" in REPORT_TXT, "报告缺少 §2.23（产线 X 装置侧）章节"
    sec = _section(REPORT_TXT, "### 2.23", "## 3.")
    assert sec, "§2.23 章节内容为空"
    for key in ["X14.1", "X14.2", "X14.3", "X14.4", "X14.5", "X14.6"]:
        assert key in sec, "§2.23 章节缺少编号 %s" % key


# --------------------------------------------------------------- J. #44 轮宽度侧登记
def test_widthgain_assets_and_paper_are_registered():
    """§7 / §8 必须登记本轮宽度侧资产与论文成稿，且每个都在磁盘上真实存在。

    clause 来源：#44 轮交付了宽度侧代码 + CLI + 测试 + 结果 + 英文论文；
                 报告 §7（复现命令）与 §8（产物清单）是读者的入口，两处都必须能指到它们。
    期望值来源：**文档字面 + 磁盘实际存在性**（不依赖外部数据）。
    scope：pass = 5 个资产在 §7 / §8 都被点名、且磁盘上全部存在；
           fail = 任一资产漏登记或磁盘上不存在（读者照文档跑会失败）。
    失败分诊：漏登记 → 补 §7 / §8；磁盘缺失 → 重跑 CLI 重新生成产物。
    last-change: 2026-12-24 #44 轮新增（第 31 项）。
    """
    sec7 = _section(REPORT_TXT, "## 7.", "## 8.")
    sec8 = _section(REPORT_TXT, "## 8.", "## 9.")
    # §7 用完整相对路径登记（复现命令块）；§8 用「目录树 + 裸文件名 / 完整结果路径」登记，
    # 故两处各用各自的文件名口径匹配；磁盘存在性一律用完整相对路径判定。
    required = [
        # (磁盘相对路径, §7 匹配式, §8 匹配式)
        ("twinsieve/widthgain.py", r"twinsieve/widthgain\.py", r"(?<![\w/])widthgain\.py"),
        ("run_widthgain.py", r"run_widthgain\.py", r"(?<![\w/])run_widthgain\.py"),
        ("tests/test_widthgain.py", r"tests/test_widthgain\.py", r"(?<![\w/])test_widthgain\.py"),
        ("results/widthgain.json", r"results/widthgain\.json", r"results/widthgain\.json"),
        ("docs/papers/width-gain-tight-prime-compression.md",
         r"docs/papers/width-gain-tight-prime-compression\.md",
         r"docs/papers/width-gain-tight-prime-compression\.md"),
    ]
    for rel, pat7, pat8 in required:
        assert re.search(pat7, sec7), "§7 未登记宽度侧资产：%s" % rel
        assert re.search(pat8, sec8), "§8 未登记宽度侧资产：%s" % rel
        assert os.path.exists(os.path.join(ROOT, rel.replace("/", os.sep))), \
            "文档登记但磁盘上不存在：%s" % rel


def test_m2c_ledger_rows_present():
    """台账组 M2c 必须含 M2c.1–M2c.7 七行；M2c.1–M2c.3 / M2c.5–M2c.7 为「已证」、M2c.4 为「开放」。

    clause 来源：§9 是「报告里所有可判真伪原子命题」的权威清单；#44 轮的 7 条新命题
                 必须逐条在位，且状态必须与正文一致——M2c.4 是「紧素数压缩的一般存在性」，
                 其一般证明未给出（仅四个 k 的实测），故必须登记为「开放」而非「已证」。
    期望值来源：**文档字面**（§9.1 表格行的编号与状态列），不依赖外部数据。
    scope：pass = 七行都在位，且六个定理行状态为「已证」、M2c.4 状态为「开放」；
           fail = 缺行 / 状态越界（状态词只有已证 / 已证伪 / 开放 / 被阻塞四个）。
    失败分诊：以 §9.1 表格为准补行；M2c.4 若已被一般性证明闭合，可改为「已证」
               （同时必须把 §2.24.4 的口径一并更新）。
    状态重读注意：部分行内含**未转义**的 `|`（如 M2c.3 的 `|𝒬(H)|`），机械 `split("|")` 会错位，
               故改用首个状态词匹配取值（要求状态词两侧均为 `|`，因而「已证」不会误吞「已证伪」）。
    last-change: 2026-12-24 #44 轮新增（第 32 项）。
    """
    sec91 = _section(REPORT_TXT, "### 9.1", "### 9.2")
    assert sec91, "报告缺少 §9.1 台账表"
    rows = {}
    for ln in sec91.splitlines():
        m = re.match(r"^\|\s*\*{0,2}(M2c(?:\.[0-9]+)?)\*{0,2}\s*\|", ln)
        if m:
            rows[m.group(1)] = ln
    stat = re.compile(r"\|\s*(已证|已证伪|开放|被阻塞)\s*\|")
    proved = ["M2c.1", "M2c.2", "M2c.3", "M2c.5", "M2c.6", "M2c.7"]
    for key in proved:
        assert key in rows, "§9.1 缺少台账行：%s" % key
        st = stat.search(rows[key])
        assert st, "§9.1 台账行 %s 找不到状态词：%s" % (key, rows[key][:120])
        assert st.group(1) == "已证", \
            "§9.1 台账行 %s 的状态应为「已证」，实为「%s」：%s" % (key, st.group(1), rows[key][:120])
    assert "M2c.4" in rows, "§9.1 缺少台账行：M2c.4"
    st4 = stat.search(rows["M2c.4"])
    assert st4 and st4.group(1) == "开放", \
        "§9.1 台账行 M2c.4 的状态应为「开放」（一般存在性证明未给出）：%s" % rows["M2c.4"][:160]


def test_section2_24_widthgain_section_present():
    """报告必须含 §2.24 章节与 `M2c.1`–`M2c.7` 七个编号。

    clause 来源：#44 轮新增「产线 M2c 异形簇极值」章节（§2.24），它是台账 7 条新命题的正文依据；
                 章节被后续编辑误删时台账会变成「无出处」，故固化为永久守卫。
    期望值来源：**文档字面**（章节标题与命题编号），不依赖外部数据。
    scope：pass = §2.24 标题在位且文中出现 M2c.1–M2c.7 七个编号；
           fail = 章节被删 / 编号被删（台账失去正文依据）。
    失败分诊：从版本快照或 git 恢复 §2.24 章节。
    last-change: 2026-12-24 #44 轮新增（第 33 项）。
    """
    assert "### 2.24" in REPORT_TXT, "报告缺少 §2.24（产线 M2c 异形簇极值）章节"
    sec = _section(REPORT_TXT, "### 2.24", "## 3.")
    assert sec, "§2.24 章节内容为空"
    for key in ["M2c.1", "M2c.2", "M2c.3", "M2c.4", "M2c.5", "M2c.6", "M2c.7"]:
        assert key in sec, "§2.24 章节缺少编号 %s" % key


def test_operaudit_assets_and_ledger_rows_registered():
    """排雷轮（产线 O）的新增资产必须逐条在 §7 / §8 登记、在磁盘存在，且 §9.1 含 O1–O8。

    clause 来源：#46 轮「跨算子簇排雷」新增了 5 个代码资产 + 1 个结果 JSON + 1 篇论文，
                 并在 §9.1 增加 O1–O8 八条台账行；文档登记与磁盘实况必须一致。
    期望值来源：**文档字面 + 磁盘存在性**（路径清单来自本轮交付清单），不依赖外部数据。
    scope：pass = 6 条资产在 §7 与 §8 各被登记、磁盘上全部存在、§9.1 有 O1–O8 八行；
           fail = 任一资产漏登记 / 磁盘缺失 / 台账行缺失。
    失败分诊：把缺失资产的行补进 §7 / §8（照相邻资产的写法），并确认磁盘路径拼写。
    last-change: 2026-12-24 #46 轮新增（第 34 项）。
    """
    sec7 = _section(REPORT_TXT, "## 7.", "## 8.")
    sec8 = _section(REPORT_TXT, "## 8.", "## 9.")
    required = [
        ("twinsieve/arithderivative.py", r"twinsieve/arithderivative\.py", r"twinsieve/arithderivative\.py"),
        ("twinsieve/transfer.py", r"twinsieve/transfer\.py", r"twinsieve/transfer\.py"),
        ("run_operaudit.py", r"(?<![\w/])run_operaudit\.py", r"(?<![\w/])run_operaudit\.py"),
        ("tests/test_operaudit.py", r"tests/test_operaudit\.py", r"tests/test_operaudit\.py"),
        ("results/operaudit.json", r"results/operaudit\.json", r"results/operaudit\.json"),
        ("docs/papers/operator-cluster-boundary-audit.md",
         r"docs/papers/operator-cluster-boundary-audit\.md",
         r"docs/papers/operator-cluster-boundary-audit\.md"),
    ]
    for rel, pat7, pat8 in required:
        assert re.search(pat7, sec7), "§7 未登记排雷轮资产：%s" % rel
        assert re.search(pat8, sec8), "§8 未登记排雷轮资产：%s" % rel
        assert os.path.exists(os.path.join(ROOT, rel.replace("/", os.sep))),             "文档登记但磁盘上不存在：%s" % rel
    sec91 = _section(REPORT_TXT, "### 9.1", "### 9.2")
    rows = {}
    for ln in sec91.splitlines():
        m = re.match(r"^\|\s*\*{0,2}(O[1-8])\*{0,2}\s*\|", ln)
        if m:
            rows[m.group(1)] = ln
    for key in ["O1", "O2", "O3", "O4", "O5", "O6", "O7", "O8"]:
        assert key in rows, "§9.1 缺少台账行：%s" % key
        assert re.search(r"\|\s*(已证|已证伪|开放|被阻塞)\s*\|", rows[key]),             "§9.1 台账行 %s 找不到状态词：%s" % (key, rows[key][:120])
    assert "### 2.25" in REPORT_TXT, "报告缺少 §2.25（产线 O 跨算子簇排雷）章节"


def test_antihallucination_assets_paper_and_ledger_rows_registered():
    """反幻觉基准轮（Y3b）的新增资产必须逐条在 §7 / §8 登记、在磁盘存在，且 §9.1 含 Z1–Z5。

    clause 来源：#48 轮「AI 反幻觉基准」新增了 1 个库模块 + 1 个 CLI + 1 个测试文件 + 2 个结果 JSON
                 + 1 篇论文，并在 §9.1 增加 Z1–Z5 五条台账行；文档登记与磁盘实况必须一致。
    期望值来源：**文档字面 + 磁盘存在性**（路径清单来自本轮交付清单），不依赖外部数据。
    scope：pass = 5 条资产在 §7 与 §8 各被登记、磁盘上全部存在、§9.1 有 Z1–Z5 五行；
           fail = 任一资产漏登记 / 磁盘缺失 / 台账行缺失。
    失败分诊：把缺失资产的行补进 §7 / §8（照相邻资产的写法），并确认磁盘路径拼写。
    last-change: 2026-12-24 #48 轮新增（第 35 项）。
    """
    sec7 = _section(REPORT_TXT, "## 7.", "## 8.")
    sec8 = _section(REPORT_TXT, "## 8.", "## 9.")
    required = [
        ("twinsieve/antihallucination.py", r"twinsieve/antihallucination\.py", r"twinsieve/antihallucination\.py"),
        ("run_antihallucination.py", r"(?<![\w/])run_antihallucination\.py", r"(?<![\w/])run_antihallucination\.py"),
        ("tests/test_antihallucination.py", r"tests/test_antihallucination\.py", r"tests/test_antihallucination\.py"),
        ("results/antihallucination.json", r"results/antihallucination\.json", r"results/antihallucination\.json"),
        ("results/antihallucination_blind.json",
         r"results/antihallucination_blind\.json", r"results/antihallucination_blind\.json"),
        ("docs/papers/sieve-trap-antihallucination-benchmark.md",
         r"docs/papers/sieve-trap-antihallucination-benchmark\.md",
         r"docs/papers/sieve-trap-antihallucination-benchmark\.md"),
    ]
    for rel, pat7, pat8 in required:
        assert re.search(pat7, sec7), "§7 未登记反幻觉轮资产：%s" % rel
        assert re.search(pat8, sec8), "§8 未登记反幻觉轮资产：%s" % rel
        assert os.path.exists(os.path.join(ROOT, rel.replace("/", os.sep))),             "文档登记但磁盘上不存在：%s" % rel
    sec91 = _section(REPORT_TXT, "### 9.1", "### 9.2")
    rows = {}
    for ln in sec91.splitlines():
        m = re.match(r"^\|\s*\*{0,2}(Z[1-5])\*{0,2}\s*\|", ln)
        if m:
            rows[m.group(1)] = ln
    for key in ["Z1", "Z2", "Z3", "Z4", "Z5"]:
        assert key in rows, "§9.1 缺少台账行：%s" % key
        assert re.search(r"\|\s*(已证|已证伪|开放|被阻塞)\s*\|", rows[key]),             "§9.1 台账行 %s 找不到状态词：%s" % (key, rows[key][:120])


def test_ledger_richness_invariants():
    """账本富度三不变量（standing clause：用户「账本要丰富，否则会漏掉突破点」指令的机械化）。

    clause 来源：2026-12-24 用户指令——账本是记录，必须丰富扎实，否则漏掉突破点与方向。
    期望值来源：**文档字面**（§9.1 状态列 + §9.2 ⏳ 标记 + §10.3 C-xx 表），不依赖外部数据。
    scope：
      ① 被阻塞行（状态列含「被阻塞」）必须具名外部前提——行内含 arXiv id / §4.x 引用 /
         「阻塞点」/「权重边界」/ 交叉命题号 P19x / GEH-2 / 零点对相关 之一；
      ② 开放主行（状态列含「开放」且不含「已证」「被阻塞」）必须在 §9.2 有带 ⏳ 的
         同号子行；
      ③ 组 P 的证伪主行（状态列以「已证伪」开头且 id 以 P 开头）必须回链 §10.3 的 C-xx
         （新约定自 #45 起；历史组不溯及——它们早于 C-xx 回链约定）。
    失败分诊：缺前提 → 行内补具名前提；缺 ⏳ → §9.2 加行（同步 §12.1 计数）；
              缺 C-xx → §10.3 建条目并回链。
    last-change: 2026-12-24 #56 轮新增（第 36 项；守卫项数从 35 更新到 36）。
    """
    sec91 = _section(REPORT_TXT, "### 9.1", "### 9.2")
    sec92 = _section(REPORT_TXT, "### 9.2", "### 9.3")
    rows = []
    for m in re.finditer(r"^\| (\*\*)?([A-Za-z]+\d[\w.]*)\*{0,2} \|.*$", sec91, re.M):
        cells = m.group(0).split("|")
        if len(cells) >= 4:
            rows.append((m.group(2), cells[3], m.group(0)))
    assert len(rows) >= 230, "只解析到 %d 行（解析器失效？）" % len(rows)
    premise = re.compile(r"arXiv:\d{4}\.\d+|§4\.\d|阻塞点|权重边界|\bP19\d\b|GEH-2|零点对相关")
    for rid, st, ln in rows:
        if "被阻塞" in st:
            assert premise.search(ln), "被阻塞行 %s 未具名外部前提" % rid
    for rid, st, ln in rows:
        if "开放" in st and "已证" not in st and "被阻塞" not in st:
            base = rid.split(".")[0]
            assert re.search(r"⏳[^\n]*\b" + re.escape(base) + r"\b", sec92), \
                "开放行 %s 在 §9.2 缺 ⏳ 下一步" % rid
    for rid, st, ln in rows:
        if rid.startswith("P") and st.lstrip("*").startswith("已证伪"):
            assert re.search(r"C-\d{2}", ln), "组 P 证伪行 %s 缺 §10.3 C-xx 回链" % rid
