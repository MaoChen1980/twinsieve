# -*- coding: utf-8 -*-
"""站点产物守卫（artifact-based：只读磁盘产物，不调用 update_site.main()）。

clause 来源：Google Scholar 的爬虫只解析带 Highwire citation 元数据的 HTML 页面，
             而站点此前只有落地页 index.html 带元数据、每篇论文只是裸 .md 文件。
             本守卫把「每个源文档都有兄弟 .html 且带完整 citation_* / canonical /
             可解析 JSON-LD」「index.html 与 sitemap.xml 指向 .html 而非 .md」
             固化为永久检查，防止生成器回退后站点对 Scholar 静默失联。
期望值来源：**磁盘实际产物 + 源 .md 首行 `# ` 标题**（两者互为参照），不依赖外部数据。
scope：pass = 每个 docs/papers/*.md 与 docs/REPORT.md 都有兄弟 .html，且
            citation_title 与源文档首行标题逐字一致、citation_publication_date /
            citation_abstract / citation_fulltext_html_url / canonical 在位、
            JSON-LD 可 json.loads 解析且 headline 一致；index.html 与 sitemap.xml
            含全部 .html URL、不含 papers / REPORT 的 .md URL；index 的 JSON-LD
            可解析且每条 ScholarlyArticle 的 url 指向 .html；
           fail = 缺页 / 标题失配 / 缺元数据 / JSON-LD 不可解析 / 仍链到 .md。
失败分诊：缺页或链接回 .md ⇒ 改 tools/update_site.py 后重跑 `python tools/update_site.py`；
          标题失配 ⇒ 源 .md 首行标题与生成器取标题逻辑有一侧变了。
"""
import glob
import datetime
import io
import json
import os
import re
import xml.sax.saxutils as sx
import xml.etree.ElementTree as ET
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://maochen1980.github.io/twinsieve/"
SITEMAP_NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}


def _read(path):
    with io.open(path, encoding="utf-8") as f:
        return f.read()


def _site_url(rel):
    return BASE + quote(rel, safe="/:@-._~")


def _source_rels():
    """范围 = docs/papers/*.md + docs/REPORT.md（ROUND* / REPRODUCE 本轮不产页）。"""
    rels = [os.path.relpath(p, ROOT).replace(os.sep, "/")
            for p in sorted(glob.glob(os.path.join(ROOT, "docs", "papers", "*.md")))]
    if os.path.exists(os.path.join(ROOT, "docs", "REPORT.md")):
        rels.append("docs/REPORT.md")
    return rels


def _paper_count():
    return len(glob.glob(os.path.join(ROOT, "docs", "papers", "*.md")))


def _first_title(rel):
    lines = _read(os.path.join(ROOT, rel.replace("/", os.sep))).splitlines()
    if lines and lines[0].strip() == "---":
        for line in lines[1:]:
            if line.strip() in ("---", "..."):
                break
            match = re.match(r"^title\s*:\s*(.*?)\s*$", line)
            if match:
                value = match.group(1).strip()
                if value.startswith('"'):
                    return json.loads(value)
                if value.startswith("'") and value.endswith("'"):
                    return value[1:-1].replace("''", "'")
                return value
    for line in lines:
        if line.startswith("# "):
            return line[2:].strip()
    return None


def _source_is_retracted(rel):
    lines = _read(os.path.join(ROOT, rel.replace("/", os.sep))).splitlines()
    for line in lines[:20]:
        stripped = line.strip()
        if re.match(r"^>?\s*\*\*(?:RETRACTED|WITHDRAWN)\b", stripped, re.I):
            return True
        if re.match(r"^\*\*Status:\*\*\s*(?:\*\*)?(?:RETRACTED|WITHDRAWN)\b", stripped, re.I):
            return True
    return False


def test_every_source_doc_has_sibling_html_with_citation_metadata():
    """每个源文档都有兄弟 .html，且带完整 citation_* / canonical / 可解析 JSON-LD。"""
    rels = _source_rels()
    assert len(rels) >= 1 and _paper_count() >= 1, "未解析到任何论文（glob 失效假绿？）"
    for rel in rels:
        html_rel = rel[:-3] + ".html"
        html_path = os.path.join(ROOT, html_rel.replace("/", os.sep))
        assert os.path.exists(html_path), "缺少兄弟页：%s" % html_rel
        html = _read(html_path)

        title = _first_title(rel)
        assert title, "源文档没有 # 标题：%s" % rel
        esc = sx.escape(title, {'"': "&quot;"})
        m = re.search(r'<meta name="citation_title" content="([^"]*)">', html)
        assert m, "%s 缺 citation_title" % html_rel
        assert m.group(1) == esc, \
            "%s 的 citation_title 与源文档首行标题不一致：%r != %r" % (html_rel, m.group(1), esc)

        assert re.search(r'<meta name="citation_publication_date" content="\d{4}-\d{2}-\d{2}">',
                         html), "%s 缺 citation_publication_date" % html_rel
        assert '<meta name="citation_abstract" content="' in html, "%s 缺 citation_abstract" % html_rel
        assert ('<meta name="citation_fulltext_html_url" content="%s">' % _site_url(html_rel)) in html, \
            "%s 缺 / 错 citation_fulltext_html_url" % html_rel
        assert ('<link rel="canonical" href="%s">' % _site_url(html_rel)) in html, \
            "%s 缺 / 错 canonical" % html_rel

        ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
        assert ld, "%s 缺 JSON-LD 块" % html_rel
        obj = json.loads(ld.group(1))
        assert obj.get("@type") == "ScholarlyArticle", \
            "%s 的 JSON-LD 不是 ScholarlyArticle：%r" % (html_rel, obj.get("@type"))
        assert obj.get("headline") == title, \
            "%s 的 JSON-LD headline 与源文档首行标题不一致" % html_rel
        assert html.count("<h1>") == 1, "%s 不得重复显示论文一级标题" % html_rel
        assert 'class="paper-layout"' in html, "%s 缺阅读版布局" % html_rel
        assert 'class="toc"' in html, "%s 缺章节目录" % html_rel
        assert 'tex-chtml.js' in html and "window.MathJax" in html, \
            "%s 缺数学公式渲染支持" % html_rel


def test_index_and_sitemap_link_html_not_md():
    """index.html 与 sitemap.xml 指向全部 .html，且不再指向 papers / REPORT 的 .md。"""
    idx = _read(os.path.join(ROOT, "index.html"))
    sm = _read(os.path.join(ROOT, "sitemap.xml"))
    for rel in _source_rels():
        html_rel = rel[:-3] + ".html"
        url = _site_url(html_rel)
        assert url in idx, "index.html 未链到 %s" % html_rel
        assert url in sm, "sitemap.xml 未列 %s" % html_rel
        assert _site_url(rel) not in idx, "index.html 仍链到 .md：%s" % rel
        assert _site_url(rel) not in sm, "sitemap.xml 仍列 .md：%s" % rel
    # 报告页入口也必须是 .html
    assert (BASE + "docs/REPORT.html") in idx, "index.html 未链到 docs/REPORT.html"
    assert "api.github.com/repos/MaoChen1980/twinsieve/contents/docs/papers" not in idx, \
        "index.html 不得用无排序的运行时 GitHub API 追加论文"
    assert "tex-chtml.js" in idx and "window.MathJax" in idx, \
        "index.html 必须为论文标题和摘要提供 MathJax 公式渲染"
    assert '<span class="math-inline">\\(Q_C\\)</span>' in idx, \
        "首页论文卡片中的 TeX 必须进入 MathJax，不得显示原始反斜杠"
    summaries = re.findall(r'<p class="paper-summary">(.*?)</p>', idx, re.S)
    assert len(summaries) == _paper_count(), "每篇论文都必须有可阅读的首页摘要"
    for summary in summaries:
        visible_without_math = re.sub(
            r'<span class="math-inline">.*?</span>', "", summary, flags=re.S
        )
        assert "\\(" not in visible_without_math and "\\[" not in visible_without_math, \
            "首页摘要不得残留未处理的 TeX 定界符"

    root = ET.fromstring(sm)
    locs = [node.text for node in root.findall("sm:url/sm:loc", SITEMAP_NS)]
    assert len(locs) == len(set(locs)), "sitemap.xml 含重复 URL"
    assert not any(re.search(r"\s", loc or "") for loc in locs), \
        "sitemap.xml 的 loc 必须做 URL 编码，不得含原始空白"
    for node in root.findall("sm:url/sm:lastmod", SITEMAP_NS):
        datetime.date.fromisoformat(node.text)

    latest_url = re.search(r'<meta name="citation_abstract_html_url" content="([^"]+)">', idx).group(1)
    first_card = re.search(
        r'<div id="paper-list">\s*<div class="paper latest-paper">\s*'
        r'<div class="latest-label">Latest preprint</div>\s*<h3><a href="([^"]+)"',
        idx,
    )
    assert first_card and first_card.group(1) == latest_url, \
        "index.html 的首张最新论文卡片与 citation_abstract_html_url 不一致"


def test_index_jsonld_parses_and_articles_point_at_html():
    """index.html 的 JSON-LD 可解析，每条 ScholarlyArticle 的 url 指向 .html。"""
    idx = _read(os.path.join(ROOT, "index.html"))
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', idx, re.S)
    assert blocks, "index.html 缺 JSON-LD 块"
    obj = json.loads(blocks[0])
    graph = obj.get("@graph")
    assert isinstance(graph, list) and len(graph) >= 2, "index JSON-LD @graph 结构异常"
    articles = [g for g in graph if g.get("@type") == "ScholarlyArticle"]
    assert len(articles) == _paper_count(), \
        "index JSON-LD 的 ScholarlyArticle 数 %d != 论文数 %d" % (len(articles), _paper_count())
    for a in articles:
        assert a.get("url", "").endswith(".html"), \
            "ScholarlyArticle url 仍指向非 .html：%r" % a.get("url")
        assert a.get("headline"), "ScholarlyArticle 缺 headline"

    latest = articles[0]
    assert latest["datePublished"], "最新论文缺 datePublished"
    assert latest["dateModified"], "最新论文缺 dateModified"
    assert ('<meta name="citation_title" content="%s">'
            % sx.escape(latest["headline"], {'"': "&quot;"})) in idx
    assert ('<meta name="citation_abstract_html_url" content="%s">' % latest["url"]) in idx

    cff = _read(os.path.join(ROOT, "CITATION.cff"))
    block = cff.split("preferred-citation:", 1)
    assert len(block) == 2, "CITATION.cff 缺 preferred-citation"
    title_match = re.search(r'^  title: (".*")$', block[1], re.M)
    url_match = re.search(r'^  url: (".*")$', block[1], re.M)
    year_match = re.search(r"^  year: (\d{4})$", block[1], re.M)
    assert title_match and url_match and year_match, "CITATION.cff preferred-citation 字段不完整"
    assert json.loads(title_match.group(1)) == latest["headline"], \
        "CITATION.cff 没有跟随 index.html 的最新论文标题"
    assert json.loads(url_match.group(1)) == latest["url"], \
        "CITATION.cff 没有跟随 index.html 的最新论文 URL"
    assert int(year_match.group(1)) == int(latest["datePublished"][:4]), \
        "CITATION.cff 的最新论文年份与发布日期不一致"

    by_url = {article["url"]: article for article in articles}
    for rel in _source_rels():
        if not rel.startswith("docs/papers/") or not _source_is_retracted(rel):
            continue
        url = _site_url(rel[:-3] + ".html")
        article = by_url[url]
        assert article["creativeWorkStatus"].startswith("Retracted"), \
            "撤回论文必须明确标注 Retracted：%s" % rel
        assert article["url"] != latest["url"], "撤回论文不得成为最新 preferred-citation"

    dual = by_url[_site_url("docs/papers/dual-gowers-counterexample.html")]
    assert dual["creativeWorkStatus"] == "Preprint (unreviewed)", \
        "仅提到另一篇 withdrawn preprint 的更正说明不得误判为撤回稿"
    assert "U^{2,*}(I)" in dual["description"], "摘要清理不得破坏 LaTeX 数学表达式"

    singular = by_url[_site_url("docs/papers/singular-series-calculus.html")]
    assert "be its singular series" in singular["description"], \
        "Abstract 的显示公式跨空行时不得截断摘要"
    sieve_trap = by_url[_site_url("docs/papers/sieve-trap-antihallucination-benchmark.html")]
    assert sieve_trap["description"].startswith("We introduce Sieve-Trap"), \
        "必须识别 **Abstract.** 段首及其续行"
    operators = by_url[_site_url("docs/papers/operator-cluster-boundary-audit.html")]
    assert operators["description"].startswith("We audit two operator clusters"), \
        "**Abstract.** 的首句不得被丢弃"

    squarefree_html = _read(
        os.path.join(ROOT, "docs/papers/squarefree-collapse-layer-reduction.html")
    )
    assert '<span class="math-inline">\\(Q_C\\)</span>' in squarefree_html, \
        "行内 TeX 必须完整进入 MathJax，不得退化为 (Q_C)"
    assert '<div class="math-display">\\[d_{k_1}(n)d_{k_2}(n)=d_{k_1k_2}(n) \\tag{1.1}\\]</div>' in squarefree_html, \
        "显示公式必须保留定界符和编号"
    assert "c'_<em>" not in squarefree_html and "M^<em>_" not in squarefree_html, \
        "公式内的下划线不得被 Markdown 当作斜体"
    assert 'id="3-exact-layer-reduction"' in squarefree_html, "章节必须可直接链接"
