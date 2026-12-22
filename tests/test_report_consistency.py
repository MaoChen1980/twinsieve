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

clause 来源：用户对 REPORT.md 的 review 要求（文档一致性、数字统一、产物可复现、
             文献必须有出处）。
last-change: 2026-12-23 #33 轮：新增第 20 项 `test_bill_of_progress_chapters_present`
             （账单章 §10–§13 必须在位、README 必须给出入口指针）。
             2026-12-23 #33b 轮：新增第 21 项 `test_readme_directory_listing_matches_disk`
             （README §六 目录清单 ↔ 磁盘 `tests/test_*.py` 与根 `run_*.py` 逐项一致、清单内无重复）。
             此前：2026-12-23 #29 轮新增第 18 项 `test_m2b_line_ledger_rows_present`
             （台账组 M2b 的 8 行 M2.9–M2.16——贴下界簇的直径 / 密度 / 判据——
             必须在 §9.1 在位）；第 16/17 项 M2 / N 组、第 15 项 M 组、第 12 项 K 组、
             第 13/14 项 G2/H/I/J 组与 REPRODUCE 资产登记保持有效。当前共 21 项，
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
    for m in re.finditer(r"(twinsieve/[\w./-]+\.py|tests/test_[\w]+\.py|run_[\w]+\.py|results/[\w.]+\.json)", section_txt):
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
