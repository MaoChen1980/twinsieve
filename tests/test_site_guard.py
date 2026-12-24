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
import io
import json
import os
import re
import xml.sax.saxutils as sx

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://maochen1980.github.io/twinsieve/"


def _read(path):
    with io.open(path, encoding="utf-8") as f:
        return f.read()


def _source_rels():
    """范围 = docs/papers/*.md + docs/REPORT.md（ROUND* / REPRODUCE 本轮不产页）。"""
    rels = [os.path.relpath(p, ROOT).replace(os.sep, "/")
            for p in sorted(glob.glob(os.path.join(ROOT, "docs", "papers", "*.md")))]
    rels.append("docs/REPORT.md")
    return rels


def _paper_count():
    return len(glob.glob(os.path.join(ROOT, "docs", "papers", "*.md")))


def _first_title(rel):
    with io.open(os.path.join(ROOT, rel.replace("/", os.sep)), encoding="utf-8") as f:
        for ln in f:
            if ln.startswith("# "):
                return ln[2:].strip()
    return None


def test_every_source_doc_has_sibling_html_with_citation_metadata():
    """每个源文档都有兄弟 .html，且带完整 citation_* / canonical / 可解析 JSON-LD。"""
    rels = _source_rels()
    assert len(rels) >= 11, "只解析到 %d 个源文档（glob 失效假绿？）" % len(rels)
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
        assert ('<meta name="citation_fulltext_html_url" content="%s%s">' % (BASE, html_rel)) in html, \
            "%s 缺 / 错 citation_fulltext_html_url" % html_rel
        assert ('<link rel="canonical" href="%s%s">' % (BASE, html_rel)) in html, \
            "%s 缺 / 错 canonical" % html_rel

        ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
        assert ld, "%s 缺 JSON-LD 块" % html_rel
        obj = json.loads(ld.group(1))
        assert obj.get("@type") == "ScholarlyArticle", \
            "%s 的 JSON-LD 不是 ScholarlyArticle：%r" % (html_rel, obj.get("@type"))
        assert obj.get("headline") == title, \
            "%s 的 JSON-LD headline 与源文档首行标题不一致" % html_rel


def test_index_and_sitemap_link_html_not_md():
    """index.html 与 sitemap.xml 指向全部 .html，且不再指向 papers / REPORT 的 .md。"""
    idx = _read(os.path.join(ROOT, "index.html"))
    sm = _read(os.path.join(ROOT, "sitemap.xml"))
    for rel in _source_rels():
        html_rel = rel[:-3] + ".html"
        assert (BASE + html_rel) in idx, "index.html 未链到 %s" % html_rel
        assert (BASE + html_rel) in sm, "sitemap.xml 未列 %s" % html_rel
        assert (BASE + rel) not in idx, "index.html 仍链到 .md：%s" % rel
        assert (BASE + rel) not in sm, "sitemap.xml 仍列 .md：%s" % rel
    # 报告页入口也必须是 .html
    assert (BASE + "docs/REPORT.html") in idx, "index.html 未链到 docs/REPORT.html"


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
