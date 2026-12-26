# -*- coding: utf-8 -*-
"""Regenerate the GitHub Pages landing page and paper metadata from the repo.

Design goal (user instruction, round #45): every paper dropped into
``docs/papers/`` must become visible on the site without any hand editing.
Run ``python tools/update_site.py`` to regenerate the paper pages, index.html,
sitemap.xml, robots.txt, and the preferred-citation entry in CITATION.cff.
The GitHub Action ``.github/workflows/update-site.yml`` does this automatically
when papers change, once a day as a recovery run, and on manual dispatch.

Honesty discipline: the generated page carries the same scope notice as the
report (unreviewed, no DOI, no claim toward proving or disproving the twin
prime conjecture). Paper titles and abstracts come from each document. An
explicit publication/status date takes precedence over the date on which a
paper was first added to git. ``lastmod`` and JSON-LD ``dateModified`` instead
use the last git change, so an edit to an old paper does not promote it above
a genuinely newer preprint. Same-day papers are ordered by first-addition
timestamp recorded in ``docs/papers/paper-order.json``, never by an arbitrary
filesystem glob or by a previous CITATION.cff value. Machine-derived dates use
UTC; an explicit paper publication date remains the human-facing publication date.
"""
import argparse
import datetime
import glob
import html
import io
import json
import os
import re
import subprocess
import sys
import xml.sax.saxutils as sx
from collections import namedtuple
from urllib.parse import quote, unquote

try:
    import markdown
except ImportError:
    sys.exit("update_site.py needs the 'markdown' package to render doc pages: pip install markdown")

BASE = "https://maochen1980.github.io/twinsieve/"
REPO = "https://github.com/MaoChen1980/twinsieve"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUTHOR_FAMILY = "Chen"
AUTHOR_GIVEN = "Mao"
ISO_DATE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")

# One record per source document, built once, driving every output
# (per-doc HTML page, index.html card, JSON-LD entry, sitemap entry). The first
# seven fields preserve the original public shape; the appended fields default
# safely for callers constructing Doc directly.
Doc = namedtuple(
    "Doc",
    "src_rel out_rel title date abstract lang body_html modified sort_order retracted",
)
Doc.__new__.__defaults__ = ("", 0, False)

MD_EXTENSIONS = ["tables", "fenced_code", "sane_lists", "md_in_html"]

MATHJAX_URL = "https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"
MATHJAX_SCRIPT = """<script>
    window.MathJax = {
      tex: {
        inlineMath: [['\\\\(', '\\\\)'], ['$', '$']],
        displayMath: [['\\\\[', '\\\\]'], ['$$', '$$']],
        processEscapes: true,
        tags: 'ams'
      },
      chtml: { scale: 1 },
      options: {
        skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code']
      }
    };
  </script>
  <script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>"""

REPORT_REL = "docs/REPORT.md"
PAPER_ORDER_REL = "docs/papers/paper-order.json"

INTRO_ROWS = [
    ("Exact counting",
     "1,870,585,220 twin-prime pairs below 10<sup>12</sup> — all 12 decimal decades match OEIS A007508 digit-for-digit"),
    ("Barrier quantification",
     "Sieve limits re-computed from primary sources (beta2 = 4.26645028…, 4.516…); reachable depth x^0.2344 &lt; x^0.5, so distribution level alone cannot close the parity gap"),
    ("Certificates &amp; devices",
     "Bilinear-box device: full semantics — what it can certify, its exact blind spot, and its cost (one-sided; never certifies primality)"),
    ("Adversarial audits",
     "Cross-domain proof strategies audited with exponent ledgers: one falsified (prismatic channel), two blocked with named missing theorems"),
    ("Reproducibility",
     "<strong>679 permanent tests, all green</strong>; every artifact carries an expected-value source independent of the code under test"),
]

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Twinsieve — Computational Twin-Prime Sieve Lab (exact counting to 10^12, quantified barriers, preprints)</title>
  <meta name="description" content="Open-source computational number theory lab: exact twin-prime counting up to 10^12 (OEIS-verified), quantified sieve-parity barriers, and unreviewed preprints on bilinear-box coverage, device reachability, width gain of admissible tuples, and adversarial audits of cross-domain proof strategies. Fully reproducible: 679 permanent tests. Makes no claim toward proving or disproving the twin prime conjecture.">
  <meta name="author" content="Mao Chen">
  <meta name="keywords" content="twin primes, sieve theory, parity barrier, Selberg sieve, Buchstab, bilinear box, inclusion-exclusion, computational number theory, reproducibility">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="%(BASE)s">
  <!-- GENERATED FILE: regenerate with `python tools/update_site.py`
       (automated by .github/workflows/update-site.yml when papers change).
       Edit the template inside tools/update_site.py, never this file. -->

  <!-- Google Scholar: flagship (latest) preprint; the full list is in JSON-LD below -->
  <meta name="citation_title" content="%(FLAG_TITLE)s">
  <meta name="citation_author" content="Chen, Mao">
  <meta name="citation_publication_date" content="%(FLAG_DATE)s">
  <meta name="citation_abstract_html_url" content="%(FLAG_URL)s">
  <meta name="citation_language" content="en">

  <script type="application/ld+json">
%(JSONLD)s
  </script>
%(MATHJAX_SCRIPT)s
  <style>
    body { font-family: system-ui, sans-serif; line-height: 1.6; max-width: 900px; margin: 2rem auto; padding: 0 1.2rem; color: #222; }
    header { border-bottom: 1px solid #ddd; padding-bottom: 1rem; margin-bottom: 1.5rem; }
    .links a { display: inline-block; margin: 0.3rem 0.6rem 0.3rem 0; padding: 0.45rem 0.9rem; border: 1px solid #ccc; border-radius: 5px; text-decoration: none; color: #0969da; font-weight: 600; }
    .links a.primary { background: #0969da; color: #fff; border-color: #0969da; }
    .warn { background: #fff8e6; border-left: 4px solid #d4a72c; padding: 0.8rem 1rem; margin: 1rem 0; font-size: 0.92rem; }
    pre { background: #f6f8fa; padding: 0.9rem; border-radius: 5px; overflow-x: auto; }
    .paper { border: 1px solid #e1e4e8; border-radius: 8px; padding: 0.9rem 1.1rem; margin: 0.9rem 0; }
    .paper h3 { margin: 0 0 0.3rem 0; font-size: 1.05rem; }
    .paper h3 a { color: #0969da; text-decoration: none; }
    .latest-label { color: #1a7f37; font-size: 0.82rem; font-weight: 700; margin-bottom: 0.25rem; }
    .retracted-label { color: #b42318; font-size: 0.82rem; font-weight: 700; margin-bottom: 0.25rem; }
    .retracted-paper { border-color: #f1b4ad; background: #fff7f6; }
    .meta { color: #57606a; font-size: 0.88rem; margin-bottom: 0.4rem; }
    .paper-summary { line-height: 1.65; overflow-wrap: anywhere; }
    .paper-summary .math-inline { display: inline-block; max-width: 100%%; overflow-x: auto; overflow-y: hidden; vertical-align: middle; }
    .paper-summary mjx-container { max-width: 100%%; overflow-x: auto; overflow-y: hidden; }
    .math-inline { white-space: normal; }
    mjx-container { max-width: 100%%; }
    table { border-collapse: collapse; font-size: 0.95rem; }
    td, th { border: 1px solid #e1e4e8; padding: 0.35rem 0.7rem; text-align: left; }
  </style>
</head>
<body>
  <header>
    <h1>Twinsieve — a computational twin-prime sieve lab</h1>
    <p><strong>Author:</strong> Mao Chen &bull; <strong>License:</strong> MIT &bull; <strong>Status:</strong> public, unreviewed, no DOI &bull; <strong>Code:</strong> <a href="%(REPO)s">MaoChen1980/twinsieve</a></p>
    <div class="warn">
      <strong>Scope Notice:</strong> All preprints below are <em>unreviewed</em> and claim no DOI or peer review. The project quantifies barriers and builds certificates — it makes <strong>no claim toward proving or disproving the twin prime conjecture</strong>.
    </div>
    <div class="links">
      <a class="primary" href="%(REPO)s">GitHub Repository</a>
      %(REPORT_LINK)s
      %(REPRODUCE_LINK)s
      %(ROUND_REPORT_LINK)s
      <a href="%(BASE)sCITATION.cff">Citation metadata (CFF)</a>
    </div>
  </header>

  <main>
    <h2>What this repo does</h2>
    <table>
      <tr><th>Capability</th><th>Headline result</th></tr>
%(INTRO_ROWS)s
    </table>

    <h2>Preprints (unreviewed — newest first, auto-generated from docs/papers/)</h2>
    <p class="meta"><strong>%(PAPER_COUNT)s preprints.</strong> The newest entry is labelled below.</p>
    <div id="paper-list">
%(PAPER_CARDS)s
    </div>
    <p style="color:#57606a;font-size:0.88rem;">Generated automatically whenever a preprint is added or updated. Paper order uses publication date, then first-addition time; editing an older paper does not silently make it the newest preprint. Retracted manuscripts remain listed at the end and are never selected as the latest citation.</p>

    <h2>Reproduce</h2>
    <pre><code>git clone %(REPO)s
cd twinsieve
python -m pytest tests/ -q          # 679 passed (snapshot 2026-12-24)
python run_multibox.py --out results/multibox.json
python run_leverage.py --out results/leverage.json
python run_widthgain.py --out results/widthgain.json</code></pre>
    <p>Per-artifact SHA-256 fingerprints and expected-value sources: <a href="%(BASE)sdocs/REPRODUCE.md">docs/REPRODUCE.md</a>.</p>
  </main>
</body>
</html>
"""

# Per-document page: no YAML front matter, so GitHub Pages copies it verbatim.
DOC_TEMPLATE = """<!DOCTYPE html>
<html lang="%(LANG)s">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>%(PAGE_TITLE)s</title>
  <meta name="description" content="%(C_ABSTRACT)s">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="%(SELF_URL)s">
  <!-- GENERATED FILE: regenerate with `python tools/update_site.py`
       (automated by .github/workflows/update-site.yml when papers change).
       Edit the template inside tools/update_site.py, never this file. -->

  <!-- Google Scholar: full citation metadata for this document -->
  <meta name="citation_title" content="%(C_TITLE)s">
  <meta name="citation_author" content="Chen, Mao">
  <meta name="citation_publication_date" content="%(DATE)s">
  <meta name="citation_abstract" content="%(C_ABSTRACT)s">
  <meta name="citation_fulltext_html_url" content="%(SELF_URL)s">
  <meta name="citation_language" content="%(LANG)s">

  <script type="application/ld+json">
%(JSONLD)s
  </script>
%(MATHJAX_SCRIPT)s
  <style>
    :root { color-scheme: light; --ink: #20252b; --muted: #5d6875; --line: #d9dee5; --accent: #175cd3; }
    * { box-sizing: border-box; }
    html { scroll-behavior: smooth; }
    body { margin: 0; background: #f1f4f7; color: var(--ink); font-family: Georgia, 'Times New Roman', serif; font-size: 18px; line-height: 1.72; }
    .site-shell { max-width: 1240px; margin: 0 auto; padding: 28px 28px 56px; }
    .paper-header { margin-bottom: 28px; }
    .breadcrumbs { font-family: system-ui, sans-serif; font-size: 0.85rem; color: var(--muted); margin-bottom: 22px; }
    .breadcrumbs a { color: var(--accent); text-decoration: none; }
    .breadcrumbs span { padding: 0 0.45rem; color: #9aa4b2; }
    h1 { font-family: system-ui, sans-serif; font-size: clamp(1.9rem, 3.2vw, 2.65rem); line-height: 1.23; letter-spacing: -0.025em; max-width: 1050px; margin: 0 0 18px; }
    .paper-meta { display: flex; flex-wrap: wrap; gap: 8px 22px; font-family: system-ui, sans-serif; font-size: 0.9rem; color: var(--muted); padding-bottom: 18px; border-bottom: 1px solid var(--line); }
    .paper-meta strong { color: var(--ink); font-weight: 650; }
    .paper-actions { display: flex; flex-wrap: wrap; gap: 10px; margin: 18px 0; font-family: system-ui, sans-serif; }
    .button { appearance: none; border: 1px solid #c8d0da; background: #fff; color: #263342; border-radius: 7px; padding: 8px 13px; font: 600 0.86rem system-ui, sans-serif; text-decoration: none; cursor: pointer; }
    .button:hover { border-color: var(--accent); color: var(--accent); }
    .scope-note { max-width: 1050px; background: #fff8e6; border: 1px solid #ecd9a3; border-left: 4px solid #d4a72c; padding: 12px 16px; margin-top: 18px; border-radius: 5px; font-family: system-ui, sans-serif; font-size: 0.86rem; line-height: 1.55; }
    .paper-layout { display: grid; grid-template-columns: 220px minmax(0, 820px); gap: 32px; align-items: start; justify-content: center; }
    .toc { position: sticky; top: 22px; max-height: calc(100vh - 44px); overflow: auto; background: #fff; border: 1px solid var(--line); border-radius: 10px; padding: 17px 18px; font-family: system-ui, sans-serif; }
    .toc-title { margin: 0 0 12px; font-size: 0.78rem; font-weight: 750; letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); }
    .toc ol { list-style: none; margin: 0; padding: 0; }
    .toc li { margin: 0.52rem 0; line-height: 1.4; }
    .toc li.level-3 { padding-left: 0.9rem; font-size: 0.9em; }
    .toc a { color: #354455; text-decoration: none; }
    .toc a:hover { color: var(--accent); text-decoration: underline; }
    .paper-body { min-width: 0; background: #fff; border: 1px solid #e0e5eb; border-radius: 12px; box-shadow: 0 4px 18px rgba(25, 38, 53, 0.05); padding: clamp(24px, 4vw, 54px); overflow-wrap: anywhere; }
    .paper-body h2, .paper-body h3, .paper-body h4 { font-family: system-ui, sans-serif; line-height: 1.3; letter-spacing: -0.015em; scroll-margin-top: 24px; }
    .paper-body h2 { font-size: 1.58rem; margin: 2.35em 0 0.8em; padding-bottom: 0.38em; border-bottom: 1px solid #e6eaf0; }
    .paper-body h3 { font-size: 1.23rem; margin: 1.9em 0 0.65em; }
    .paper-body h4 { font-size: 1.06rem; margin: 1.5em 0 0.55em; }
    .heading-anchor { margin-left: 0.45rem; color: #9aa4b2; text-decoration: none; font-weight: 400; opacity: 0; }
    h2:hover .heading-anchor, h3:hover .heading-anchor, h4:hover .heading-anchor, .heading-anchor:focus { opacity: 1; }
    .paper-body p { margin: 1.05em 0; }
    .paper-body ul, .paper-body ol { padding-left: 1.5em; }
    .paper-body li { margin: 0.45em 0; }
    .paper-body a { color: var(--accent); text-underline-offset: 0.15em; }
    .source-author { color: #465465; font-family: system-ui, sans-serif; font-size: 0.94rem; margin-bottom: 0.35em !important; }
    .source-status { color: var(--muted); font-family: system-ui, sans-serif; font-size: 0.9rem; line-height: 1.6; }
    .abstract-box { background: #f7f9fc; border: 1px solid #dfe6ef; border-radius: 9px; padding: 20px 24px; margin: 22px 0 30px; }
    .abstract-box h2 { border: 0; padding: 0; margin: 0 0 0.7em; font-size: 1.18rem; }
    .abstract-box p:first-of-type { margin-top: 0; }
    .abstract-box p:last-child { margin-bottom: 0; }
    .theorem { background: #f8fafc; border-left: 4px solid #91a7d0; padding: 13px 17px; margin: 1.35em 0 !important; border-radius: 0 6px 6px 0; }
    .proof { color: #35414e; font-size: 0.97em; }
    .math-display { margin: 1.45rem 0; padding: 0.9rem 1rem; overflow-x: auto; overflow-y: hidden; background: #f7f9fc; border: 1px solid #e5eaf1; border-radius: 7px; text-align: center; font-size: 1.04em; }
    .math-inline { white-space: normal; }
    mjx-container { max-width: 100%%; }
    mjx-container[display="true"] { margin: 0 !important; overflow-x: auto; overflow-y: hidden; }
    .table-scroll { width: 100%%; overflow-x: auto; margin: 1.4em 0; }
    table { border-collapse: collapse; font-family: system-ui, sans-serif; font-size: 0.9rem; line-height: 1.5; }
    td, th { border: 1px solid #dce2e9; padding: 0.5rem 0.7rem; text-align: left; vertical-align: top; }
    th { background: #f4f6f9; }
    blockquote { margin: 1.3em 0; padding: 0.2em 1.2em; border-left: 4px solid #c8d3df; color: #4b5968; background: #f8fafb; }
    pre { background: #f4f6f9; border: 1px solid #e1e6ed; padding: 1rem; border-radius: 7px; overflow-x: auto; line-height: 1.55; font-size: 0.88rem; }
    code { font-family: 'Cascadia Code', Consolas, monospace; font-size: 0.88em; background: #f1f3f6; border-radius: 4px; padding: 0.12em 0.3em; }
    pre code { background: transparent; padding: 0; }
    footer { max-width: 1050px; margin: 32px auto 0; padding-top: 18px; border-top: 1px solid var(--line); font-family: system-ui, sans-serif; font-size: 0.86rem; color: var(--muted); }
    footer a { color: var(--accent); }
    @media (max-width: 1000px) {
      .paper-layout { grid-template-columns: minmax(0, 820px); }
      .toc { position: static; max-height: none; margin-bottom: 20px; }
    }
    @media (max-width: 640px) {
      body { font-size: 17px; }
      .site-shell { padding: 18px 12px 36px; }
      .paper-body { padding: 22px 18px; border-radius: 8px; }
      .paper-meta { display: block; }
      .paper-meta span { display: block; margin: 4px 0; }
      .abstract-box { padding: 17px 18px; }
      .math-display { padding: 0.75rem 0.25rem; font-size: 1em; }
    }
    @media print {
      body { background: #fff; font-size: 11pt; }
      .site-shell { max-width: none; padding: 0; }
      .paper-actions, .toc, .breadcrumbs { display: none; }
      .paper-layout { display: block; }
      .paper-body { border: 0; box-shadow: none; padding: 0; }
      .math-display { background: #fff; border-color: #ddd; break-inside: avoid; }
      .theorem, .abstract-box { break-inside: avoid; }
      .heading-anchor { display: none; }
      a { color: #000; }
    }
  </style>
</head>
<body>
  <div class="site-shell">
    <header class="paper-header">
      <nav class="breadcrumbs" aria-label="Breadcrumb">
        <a href="%(BASE)s">Twinsieve</a><span>/</span><a href="%(BASE)s#paper-list">Papers</a>
      </nav>
      <h1>%(H_TITLE)s</h1>
      <div class="paper-meta">
        <span><strong>Author</strong> Mao Chen</span>
        <span><strong>Date</strong> %(DATE)s</span>
        <span><strong>Status</strong> %(STATUS)s</span>
      </div>
      <div class="paper-actions">
        <a class="button" href="%(SRC_URL)s">View Markdown source</a>
        <button class="button" type="button" onclick="window.print()">Print / Save as PDF</button>
      </div>
      <div class="scope-note">
%(RETRACTION_NOTICE)s
        <strong>Scope notice:</strong> This document is <em>unreviewed</em> and claims no DOI or peer review. The project quantifies barriers and builds certificates — it makes <strong>no claim toward proving or disproving the twin prime conjecture</strong>.
      </div>
    </header>
    <main>%(BODY)s</main>
    <footer>
      <p>Source: <a href="%(SRC_URL)s">%(SRC_REL)s</a> (Markdown) &bull; <a href="%(BASE)s">Back to the Twinsieve landing page</a></p>
    </footer>
  </div>
</body>
</html>
"""


def _run_git(args):
    """Return a completed git process, or None when git is unavailable."""
    try:
        return subprocess.run(
            ["git"] + args,
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=30,
        )
    except (OSError, subprocess.SubprocessError):
        return None


def _mtime(path):
    timestamp = int(os.path.getmtime(path))
    # Machine-derived dates use UTC, independent of the runner's local timezone.
    value = datetime.datetime.fromtimestamp(timestamp, datetime.timezone.utc)
    return value.date().isoformat(), timestamp


def _git_history(rel):
    """Return (last-modified date, first-added date, first-added timestamp).

    The workflow uses a full checkout. If a tracked file has no visible history
    in a shallow clone, fail loudly instead of stamping every old paper with the
    checkout time. An untracked, newly written paper deliberately uses mtime.
    """
    path = os.path.join(ROOT, rel.replace("/", os.sep))
    mtime_date, mtime_timestamp = _mtime(path)

    toplevel = _run_git(["rev-parse", "--show-toplevel"])
    own_repository = bool(
        toplevel and toplevel.returncode == 0
        and os.path.realpath(toplevel.stdout.strip()) == os.path.realpath(ROOT)
    )
    if not own_repository:
        # --root may intentionally point at a non-git fixture. Never inherit
        # history from an unrelated parent repository.
        return mtime_date, mtime_date, mtime_timestamp

    last = _run_git(["log", "-1", "--format=%cI", "--", rel])
    modified = mtime_date
    if last and last.returncode == 0 and last.stdout.strip():
        modified = datetime.datetime.fromisoformat(
            last.stdout.strip()
        ).astimezone(datetime.timezone.utc).date().isoformat()

    # --diff-filter=A identifies the commit that actually added this path.
    # Some Git versions include unrelated root-commit history when --follow is
    # combined with this query, which would incorrectly backdate new papers.
    history = _run_git(["log", "--diff-filter=A", "--format=%ct", "--", rel])
    timestamps = []
    if history and history.returncode == 0:
        timestamps = [int(value) for value in history.stdout.splitlines() if value.strip()]

    if timestamps:
        # git log is newest-first; the final entry is the first addition.
        added_timestamp = timestamps[-1]
        added_date = datetime.datetime.fromtimestamp(
            added_timestamp, datetime.timezone.utc
        ).date().isoformat()
        return modified, added_date, added_timestamp

    tracked = _run_git(["ls-files", "--error-unmatch", "--", rel])
    shallow = _run_git(["rev-parse", "--is-shallow-repository"])
    if (tracked and tracked.returncode == 0 and shallow
            and shallow.returncode == 0 and shallow.stdout.strip() == "true"):
        raise RuntimeError(
            "Full git history is required to date %r; use fetch-depth: 0 or "
            "a non-shallow clone." % rel
        )
    return modified, mtime_date, mtime_timestamp


def _git_date(path):
    """Return the last git modification date, with mtime as the untracked fallback."""
    return _git_history(path)[0]


def _read_text(path):
    with io.open(path, encoding="utf-8", errors="replace", newline="") as handle:
        return handle.read()


def _yaml_scalar(value):
    """Read the small scalar subset used by Markdown front matter and CFF."""
    value = value.strip()
    if value.startswith('"'):
        try:
            loaded, end = json.JSONDecoder().raw_decode(value)
            remainder = value[end:].strip()
            if isinstance(loaded, str) and (not remainder or remainder.startswith("#")):
                return loaded
        except (ValueError, TypeError):
            pass
        return value
    if value.startswith("'"):
        match = re.match(r"^'((?:[^']|'')*)'\s*(?:#.*)?$", value)
        if match:
            return match.group(1).replace("''", "'")
        return value
    return re.split(r"\s+#", value, maxsplit=1)[0].strip()


def _valid_date(value):
    match = ISO_DATE.search(value or "")
    if not match:
        return None
    try:
        return datetime.date.fromisoformat(match.group(1)).isoformat()
    except ValueError:
        return None


def _front_matter(lines):
    """Parse simple key: value front matter without requiring PyYAML."""
    if not lines or lines[0].strip() != "---":
        return {}, 0
    result = {}
    for index in range(1, len(lines)):
        if lines[index].strip() in ("---", "..."):
            return result, index + 1
        match = re.match(r"^([A-Za-z][A-Za-z0-9_-]*)\s*:\s*(.*?)\s*$", lines[index])
        if match:
            result[match.group(1).lower()] = _yaml_scalar(match.group(2))
    return {}, 0


def _declared_date(lines, front):
    for key in ("date-published", "published", "publication-date", "date"):
        value = _valid_date(front.get(key))
        if value:
            return value
    status_key = re.compile(
        r"^(?:\*\*(?:Status|Date|Published|Publication date):\*\*|"
        r"(?:Date|Published|Publication date):)\s*",
        re.IGNORECASE,
    )
    for line in lines[:100]:
        stripped = line.strip()
        if status_key.match(stripped):
            value = _valid_date(stripped)
            if value:
                return value
    return None


def _iso_timestamp(value):
    text = str(value).strip()
    if re.fullmatch(r"-?\d+", text):
        return int(text)
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        parsed = datetime.datetime.fromisoformat(text)
    except ValueError as exc:
        raise ValueError("Invalid paper-order timestamp: %r" % value) from exc
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=datetime.timezone.utc)
    return int(parsed.timestamp())


def _explicit_order_timestamp(front):
    for key in ("added-at", "published-at"):
        if key in front:
            return _iso_timestamp(front[key])
    return None


def _load_paper_order():
    text = _optional_text(PAPER_ORDER_REL)
    if text is None:
        return {}
    try:
        data = json.loads(text)
    except ValueError as exc:
        raise RuntimeError("%s is not valid JSON." % PAPER_ORDER_REL) from exc
    if data.get("version") != 1 or not isinstance(data.get("papers"), dict):
        raise RuntimeError("%s must contain version 1 and a papers object." % PAPER_ORDER_REL)
    result = {}
    for rel, entry in data["papers"].items():
        if not isinstance(rel, str) or not isinstance(entry, dict) or "added-at" not in entry:
            raise RuntimeError("Invalid paper-order entry for %r." % rel)
        result[rel] = _iso_timestamp(entry["added-at"])
    return result


def _plain_markdown(text):
    """Remove inline Markdown while leaving TeX math exactly intact."""
    protected = []

    def protect_math(match):
        token = "\ue000%d\ue001" % len(protected)
        protected.append((token, match.group(0)))
        return token

    math = re.compile(
        r"\\\(.*?\\\)|\\\[.*?\\\]|\$\$.*?\$\$|\$(?:\\.|[^$])+\$",
        re.DOTALL,
    )
    text = math.sub(protect_math, text)
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<(https?://[^>]+)>", r"\1", text)
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    text = re.sub(r"__(.*?)__", r"\1", text)
    text = re.sub(r"(?<!\w)([*_])([^*_]+)\1(?!\w)", r"\2", text)
    text = text.replace("`", "")
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"^(?:>\s*)+", "", text)
    for token, original in protected:
        text = text.replace(token, original)
    return text


def _first_paragraph(lines, start, stop_at_heading=False):
    parts = []
    for line in lines[start:]:
        stripped = line.strip()
        if not stripped:
            if parts:
                break
            continue
        if stripped in ("---", "***", "___"):
            break
        if stop_at_heading and re.match(r"^#{1,6}\s+", stripped):
            break
        if stop_at_heading and re.match(r"^\*\*(?:Keywords|Status):", stripped, re.I):
            break
        parts.append(re.sub(r"^(?:>\s*)+", "", stripped))
    return _plain_markdown(" ".join(parts))


def _abstract_body(lines, start, prefix=""):
    """Collect an abstract across blank lines and displayed equations."""
    parts = [prefix.strip()] if prefix and prefix.strip() else []
    for line in lines[start:]:
        stripped = line.strip()
        if not stripped:
            continue
        if stripped in ("---", "***", "___"):
            break
        if re.match(r"^#{1,6}\s+", stripped):
            break
        if re.match(r"^\*\*(?:Keywords|Status):", stripped, re.I):
            break
        if (parts and len(" ".join(parts)) >= 80
                and re.match(r"^\d+\.\s+\*\*", stripped)):
            # Stop before a numbered theorem list once real abstract prose exists.
            break
        parts.append(re.sub(r"^(?:>\s*)+", "", stripped))
        if len(" ".join(parts)) >= 700:
            break
    return _plain_markdown(" ".join(parts))


def _document_abstract(lines):
    """Prefer the paper's actual Abstract, not an author/status/header line."""
    for index, line in enumerate(lines):
        stripped = line.strip()
        heading = re.match(r"^#{1,6}\s+Abstract\s*[.:]?\s*(.*)$", stripped, re.I)
        inline = re.match(r"^\*\*Abstract(?:[.:])?\*\*\s*(.*)$", stripped, re.I)
        if not heading and not inline:
            continue
        inline_text = (heading.group(1) if heading else inline.group(1)) or ""
        abstract = _abstract_body(lines, index + 1, prefix=inline_text)
        if abstract:
            return abstract

    # Some engineering notes have no Abstract section. Use the first plausible
    # prose paragraph, excluding title, author, email, repository and status lines.
    start = 0
    for index, line in enumerate(lines):
        if line.startswith("# "):
            start = index + 1
            break
    skipped = (
        r"^(?:#|\*\*|>|Repository:|Independent researcher$|"
        r"Keywords:|Table of Contents\s*$|https?://|<https?://)"
    )
    index = start
    while index < len(lines):
        stripped = lines[index].strip()
        if re.match(r"^\*\*(?:Status|Date|Published|Author):", stripped, re.I):
            # Status/author blocks commonly wrap onto several unbolded lines.
            index += 1
            while (index < len(lines) and lines[index].strip()
                   and not re.match(r"^#{1,6}\s+", lines[index].strip())):
                index += 1
            continue
        if (not stripped or re.match(skipped, stripped, re.I)
                or re.match(r"^[\w.+-]+@[\w.-]+$", stripped)):
            index += 1
            continue
        paragraph = _first_paragraph(lines, index, stop_at_heading=True)
        if paragraph and re.search(r"[A-Za-z]{3}", paragraph):
            return paragraph
        index += 1
    return "Preprint (unreviewed) — see the document for the abstract and scope notice."


def _shorten(text, limit=320):
    if len(text) <= limit:
        return text
    # Never cut through a TeX expression. If one starts before the limit and
    # extends beyond it, omit the whole expression from this short summary.
    math_pattern = re.compile(
        r"\\\[[\s\S]*?\\\]|\\\([\s\S]*?\\\)|\$\$[\s\S]*?\$\$|(?<!\\)\$(?!\$)(?:\\.|[^$])+\$"
    )
    ranges = [match.span() for match in math_pattern.finditer(text)]

    def inside_math(position):
        return any(start < position < end for start, end in ranges)

    safe_positions = [
        position for position in range(1, len(text) + 1)
        if not inside_math(position) and text[position - 1].isspace()
    ]
    before_limit = [position for position in safe_positions if position <= limit - 1]
    if before_limit:
        cut = max(before_limit)
    else:
        spanning = next(
            ((start, end) for start, end in ranges if start < limit - 1 < end),
            None,
        )
        if spanning:
            cut = spanning[1]
            following = [
                position for position in safe_positions
                if cut < position <= min(len(text), cut + 80)
            ]
            if following:
                cut = max(following)
        else:
            cut = min(limit - 1, len(text))
            while cut > 0 and inside_math(cut):
                cut -= 1
    shortened = text[:cut].rstrip(" ,;:")
    # Drop any malformed/truncated opener rather than displaying broken TeX.
    shortened = re.sub(r"\\\[[^\]]*$", "", shortened)
    shortened = re.sub(r"\\\([^)]*$", "", shortened)
    return shortened.rstrip(" ,;:") + "…"


def _retracted_document(lines, front):
    """Detect an explicit document-level retraction, not a theorem-level caveat."""
    retraction_value = str(front.get("retracted", "")).strip().lower()
    if retraction_value in ("true", "yes", "1", "retracted", "withdrawn"):
        return True
    front_status = str(front.get("status", "")).lower()
    if re.search(r"\b(?:retracted|withdrawn)\b", front_status):
        return True
    for line in lines[:20]:
        stripped = line.strip()
        if re.match(r"^>?\s*\*\*(?:RETRACTED|WITHDRAWN)\b", stripped, re.I):
            return True
        if re.match(
                r"^\*\*Status:\*\*\s*(?:\*\*)?(?:RETRACTED|WITHDRAWN)\b",
                stripped,
                re.I,
        ):
            return True
        if re.match(r"^#{1,6}\s+(?:RETRACTED|WITHDRAWN)\b", stripped, re.I):
            return True
    return False


def _document_meta(rel, manifest_order=None):
    """Return (published, modified, added_at, title, abstract, retracted)."""
    manifest_order = manifest_order if manifest_order is not None else _load_paper_order()
    path = os.path.join(ROOT, rel.replace("/", os.sep))
    text = _read_text(path)
    lines = text.splitlines()
    front, body_start = _front_matter(lines)

    title = _plain_markdown(front.get("title", ""))
    if not title:
        title = next((line[2:].strip() for line in lines[body_start:]
                       if line.startswith("# ")), os.path.basename(rel))

    declared = _declared_date(lines, front)
    modified, added_date, added_timestamp = _git_history(rel)
    explicit_timestamp = _explicit_order_timestamp(front)
    if explicit_timestamp is not None:
        added_timestamp = explicit_timestamp
    elif rel in manifest_order:
        added_timestamp = manifest_order[rel]
    if explicit_timestamp is not None or rel in manifest_order:
        added_date = datetime.datetime.fromtimestamp(
            added_timestamp, datetime.timezone.utc
        ).date().isoformat()
    published = declared or added_date
    modified = max(modified, published)
    abstract = _shorten(_document_abstract(lines[body_start:]))
    retracted = _retracted_document(lines, front)
    return published, modified, added_timestamp, title, abstract, retracted


def paper_meta(rel):
    """Backward-compatible (rel, published date, title, description) helper."""
    published, _, _, title, description, _ = _document_meta(rel, _load_paper_order())
    return rel, published, title, description


def _attr(s):
    """Escape for use inside a double-quoted HTML attribute."""
    return sx.escape(s, {'"': "&quot;"})


def _yaml_quote(value):
    """Return a JSON-compatible double-quoted scalar, valid in YAML/CFF."""
    return json.dumps(value, ensure_ascii=False)


def _jsonld_text(value):
    # Prevent source text containing a script end tag from closing the element.
    return json.dumps(value, ensure_ascii=False, indent=2).replace("<", "\\u003c")


def _site_url(rel):
    """Canonical Pages URL, including percent-encoding for spaces/Unicode."""
    return BASE + quote(rel, safe="/:@-._~")


def _source_url(rel):
    return REPO + "/blob/main/" + quote(rel, safe="/:@-._~")


def _status(rel, retracted=False):
    # Explicit rule, no heuristic: the report is engineering prose, the rest preprints.
    if retracted:
        return "Retracted preprint (unreviewed; withdrawn)"
    if rel == REPORT_REL:
        return "Engineering report (unreviewed)"
    return "Preprint (unreviewed)"


def _protect_math_spans(text, protected):
    """Replace TeX spans with inert tokens so Markdown cannot corrupt them."""

    def store(match, display):
        value = match.group(0)
        if value.startswith("$$"):
            inner = value[2:-2]
        elif value.startswith("$"):
            inner = value[1:-1]
        elif value.startswith(r"\[") or value.startswith(r"\("):
            inner = value[2:-2]
        else:
            inner = value
        # TeX treats line breaks as whitespace. Normalising wrapped source lines
        # also repairs cases such as "\\text{\n prime}" in the original notes.
        inner = re.sub(r"\s*\n\s*", " ", inner).strip()
        token = "@@TWINSIEVE_MATH_%d@@" % len(protected)
        protected[token] = (display, inner)
        return "\n\n" + token + "\n\n" if display else token

    display_math = re.compile(r"\\\[[\s\S]*?\\\]|\$\$[\s\S]*?\$\$")
    inline_math = re.compile(r"\\\([\s\S]*?\\\)|(?<!\\)\$(?!\$)(?:\\.|[^$])+\$")
    text = display_math.sub(lambda match: store(match, True), text)
    text = inline_math.sub(lambda match: store(match, False), text)
    return text


def _protect_math_outside_code(text):
    """Protect TeX without changing fenced or inline code."""
    protected = {}
    output = []
    buffer = []
    lines = text.splitlines(True)
    fence = None

    def flush_buffer():
        if not buffer:
            return
        chunk = "".join(buffer)
        parts = re.split(r"(`[^`\n]*`)", chunk)
        for index, part in enumerate(parts):
            if index % 2:
                output.append(part)
            else:
                part = re.sub(r"([^\n])\n([ \t]*\d+\.\s+)", r"\1\n\n\2", part)
                output.append(_protect_math_spans(part, protected))
        buffer.clear()

    index = 0
    while index < len(lines):
        line = lines[index]
        match = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
        if match and fence is None:
            flush_buffer()
            fence = match.group(1)
            output.append(line)
            index += 1
            continue
        output.append(line) if fence is not None else buffer.append(line)
        if fence is not None:
            closing = r"^\s{0,3}" + re.escape(fence[0]) + "{" + str(len(fence)) + r",}\s*$"
            if re.match(closing, line):
                fence = None
        index += 1
    flush_buffer()
    return "".join(output), protected


def _restore_math(body_html, protected):
    """Restore protected TeX as escaped, MathJax-ready HTML."""
    for token, (display, tex) in protected.items():
        escaped = html.escape(tex, quote=False)
        if display:
            replacement = '<div class="math-display">\\[' + escaped + '\\]</div>'
            body_html = body_html.replace("<p>" + token + "</p>", replacement)
            body_html = body_html.replace(token, replacement)
        else:
            replacement = '<span class="math-inline">\\(' + escaped + '\\)</span>'
            body_html = body_html.replace(token, replacement)
    return body_html


def _render_inline_math_text(text):
    """Escape plain text and render all TeX spans as compact inline math."""
    protected = {}
    text = _protect_math_spans(text, protected)
    rendered = html.escape(text, quote=False)
    for token, (_, tex) in protected.items():
        escaped = html.escape(tex, quote=False)
        replacement = '<span class="math-inline">\\(' + escaped + '\\)</span>'
        rendered = rendered.replace(token, replacement)
    return "\n".join(line.rstrip() for line in rendered.splitlines())


def _plain_heading_text(content):
    plain = html.unescape(re.sub(r"<[^>]+>", "", content))
    plain = re.sub(r"\\\(|\\\)|\\\[|\\\]|\$", "", plain)
    return re.sub(r"\s+", " ", plain).strip()


def _heading_slug(content, seen):
    plain = _plain_heading_text(content).lower().strip()
    slug = re.sub(r"[^\w\s-]", "", plain, flags=re.UNICODE)
    slug = re.sub(r"[\s_]+", "-", slug).strip("-") or "section"
    count = seen.get(slug, 0)
    seen[slug] = count + 1
    return slug if count == 0 else "%s-%d" % (slug, count + 1)


def _add_heading_ids_and_toc(body_html):
    seen = {}
    headings = []

    def replace_heading(match):
        level = int(match.group(1))
        attributes = match.group(2) or ""
        content = match.group(3)
        slug = _heading_slug(content, seen)
        if level in (2, 3):
            headings.append((level, _plain_heading_text(content), slug))
        anchor = '<a class="heading-anchor" href="#%s" aria-label="Link to this section">#</a>' % slug
        return '<h%d%s id="%s">%s%s</h%d>' % (level, attributes, slug, content, anchor, level)

    body_html = re.sub(
        r"<h([1-6])([^>]*)>(.*?)</h\1>",
        replace_heading,
        body_html,
        flags=re.DOTALL,
    )
    if not headings:
        return body_html, ""

    items = []
    for level, title, slug in headings:
        items.append(
            '<li class="level-%d"><a href="#%s">%s</a></li>'
            % (level, slug, html.escape(title))
        )
    toc = (
        '<aside class="toc" aria-label="Table of contents">'
        '<p class="toc-title">On this page</p><ol>'
        + "".join(items)
        + "</ol></aside>"
    )
    return body_html, toc


def _decorate_paper_body(body_html):
    body_html = re.sub(r"<h1[^>]*>.*?</h1>", "", body_html, count=1, flags=re.DOTALL)
    body_html = body_html.replace(
        "<p><strong>Twinsieve Working Group</strong></p>",
        '<p class="source-author">Twinsieve Working Group</p>',
    )
    body_html = body_html.replace(
        "<p><strong>Status:</strong>",
        '<p class="source-status"><strong>Status:</strong>',
    )
    body_html = re.sub(
        r"<p><strong>((?:Lemma|Proposition|Theorem|Definition|Corollary|Example|Remark)\b[^<]*)</strong>",
        r'<p class="theorem"><strong>\1</strong>',
        body_html,
    )
    body_html = body_html.replace("<p><em>Proof.</em>", '<p class="proof"><em>Proof.</em>')
    body_html = body_html.replace("<table>", '<div class="table-scroll"><table>')
    body_html = body_html.replace("</table>", "</table></div>")
    body_html, toc = _add_heading_ids_and_toc(body_html)
    body_html = re.sub(
        r'(<h2[^>]*id="abstract"[^>]*>.*?</h2>)(.*?)(?=<h2\b|\Z)',
        r'<section class="abstract-box">\1\2</section>',
        body_html,
        count=1,
        flags=re.DOTALL,
    )
    if toc:
        return (
            '<div class="paper-layout">'
            + toc
            + '<article class="paper-body">'
            + body_html
            + "</article></div>"
        )
    return '<article class="paper-body paper-body-wide">' + body_html + "</article>"


def _render_paper_markdown(text):
    text, protected = _protect_math_outside_code(text)
    body_html = markdown.markdown(text, extensions=MD_EXTENSIONS)
    body_html = _restore_math(body_html, protected)
    return _decorate_paper_body(body_html)


def build_doc(rel, lang, manifest_order=None):
    """Build the one Doc record that drives every output for this document."""
    manifest_order = manifest_order if manifest_order is not None else _load_paper_order()
    text = _read_text(os.path.join(ROOT, rel.replace("/", os.sep)))
    lines = text.splitlines()
    _, body_start = _front_matter(lines)
    body_lines = lines[body_start:]
    while body_lines and not body_lines[0].strip():
        body_lines = body_lines[1:]
    if body_lines and body_lines[0].startswith("# "):
        body_lines = body_lines[1:]
    body_text = "\n".join(body_lines) + ("\n" if body_lines else "")
    date, modified, sort_order, title, abstract, retracted = _document_meta(rel, manifest_order)
    body_html = _render_paper_markdown(body_text)
    return Doc(
        rel,
        re.sub(r"\.md$", ".html", rel),
        title,
        date,
        abstract,
        lang,
        body_html,
        modified,
        sort_order,
        retracted,
    )


def render_doc_page(doc):
    self_url = _site_url(doc.out_rel)
    status = _status(doc.src_rel, doc.retracted)
    retraction_notice = (
        "      <strong>Retraction Notice:</strong> This document has been withdrawn. "
        "It is retained for provenance only and must not be cited as a current result.<br>"
        if doc.retracted else ""
    )
    ld = {
        "@context": "https://schema.org",
        "@type": "ScholarlyArticle",
        "headline": doc.title,
        "author": {"@type": "Person", "name": "Mao Chen"},
        "datePublished": doc.date,
        "dateModified": doc.modified,
        "url": self_url,
        "description": doc.abstract,
        "language": doc.lang,
        "creativeWorkStatus": status,
    }
    ctx = {
        "BASE": BASE, "REPO": REPO,
        "LANG": doc.lang,
        "PAGE_TITLE": sx.escape(doc.title) + " — Twinsieve",
        "H_TITLE": sx.escape(doc.title),
        "C_TITLE": _attr(doc.title),
        "DATE": doc.date,
        "C_ABSTRACT": _attr(doc.abstract),
        "SELF_URL": self_url,
        "STATUS": status,
        "RETRACTION_NOTICE": retraction_notice,
        "JSONLD": _jsonld_text(ld),
        "MATHJAX_SCRIPT": MATHJAX_SCRIPT,
        "BODY": doc.body_html,
        "SRC_REL": doc.src_rel,
        "SRC_URL": _source_url(doc.src_rel),
    }
    return DOC_TEMPLATE % ctx


def write_doc_page(doc):
    """Compatibility wrapper that renders one document page to disk."""
    out = os.path.join(ROOT, doc.out_rel.replace("/", os.sep))
    io.open(out, "w", encoding="utf-8", newline="\n").write(render_doc_page(doc))


def _optional_text(rel):
    path = os.path.join(ROOT, rel.replace("/", os.sep))
    if not os.path.exists(path):
        return None
    return _read_text(path)


def _citation_rel_from_url(url):
    if not url or not url.startswith(BASE):
        return None
    rel = unquote(url[len(BASE):])
    if rel.endswith(".html"):
        rel = rel[:-5] + ".md"
    return rel


def _flow_citation_url(line):
    match = re.match(r"^preferred-citation\s*:\s*\{(.*)\}\s*(?:#.*)?$", line)
    if not match:
        return None, False
    url_match = re.search(
        r"(?:^|,)\s*url\s*:\s*(\"(?:\\.|[^\"\\])*\"|'(?:[^']|'')*'|[^,}]+)",
        match.group(1),
    )
    if not url_match:
        return None, True
    return _yaml_scalar(url_match.group(1)), True


def _citation_source_rel(text):
    """Extract the preferred-citation source path from block or flow YAML."""
    if not text:
        return None
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if not re.match(r"^preferred-citation\s*:", line):
            continue
        url, is_flow = _flow_citation_url(line)
        if is_flow:
            return _citation_rel_from_url(url)
        match = re.match(r"^preferred-citation\s*:\s*(?:#.*)?$", line)
        if not match:
            continue
        for candidate in lines[index + 1:]:
            if re.match(r"^[A-Za-z_][A-Za-z0-9_-]*\s*:", candidate):
                break
            url_match = re.match(r"^\s+url\s*:\s*(.*?)\s*$", candidate)
            if url_match:
                return _citation_rel_from_url(_yaml_scalar(url_match.group(1)))
    return None


def _order_papers(papers, current_flagship=None):
    """Newest publication first; first-addition time breaks same-day ties.

    ``current_flagship`` is accepted for backward compatibility but deliberately
    ignored. paper-order.json preserves the first-seen time of every paper, so
    a fresh runner and a previous CITATION.cff cannot change the result.
    """
    active = [doc for doc in papers if not doc.retracted]

    def sort_key(doc):
        return doc.date, doc.sort_order, doc.src_rel

    ordered = sorted(papers, key=sort_key, reverse=True)
    # Keep withdrawn manuscripts visible, but never above a live latest paper.
    return sorted(ordered, key=lambda doc: doc.retracted)


def _root_lastmod(documents):
    dates = [doc.modified for doc in documents]
    if os.path.exists(os.path.join(ROOT, "tools", "update_site.py")):
        dates.append(_git_date("tools/update_site.py"))
    return max(dates)


def _render_index(papers, report, root_lastmod):
    cards, articles = [], []
    latest = next((doc for doc in papers if not doc.retracted), None)
    if latest is None:
        raise RuntimeError("No non-retracted paper is available for the latest citation.")
    report_link = (
        '<a href="' + _attr(_site_url("docs/REPORT.html")) + '">Engineering Report (中文总报告)</a>'
        if report is not None else ""
    )
    reproduce_link = (
        '<a href="' + _attr(_site_url("docs/REPRODUCE.md"))
        + '">Reproducibility Manifest (SHA-256 per artifact)</a>'
        if os.path.exists(os.path.join(ROOT, "docs", "REPRODUCE.md")) else ""
    )
    round_rel = "docs/ROUND45-bridge-audits.md"
    round_link = (
        '<a href="' + _attr(_site_url(round_rel)) + '">Round #45 Report (bridge audits, 中文)</a>'
        if os.path.exists(os.path.join(ROOT, round_rel.replace("/", os.sep))) else ""
    )
    for index, doc in enumerate(papers):
        url = _site_url(doc.out_rel)
        is_latest = doc.src_rel == latest.src_rel
        if doc.retracted:
            label = '      <div class="retracted-label">Retracted preprint — withdrawn</div>\n'
            card_class = "paper retracted-paper"
            work_status = "Retracted preprint (unreviewed; withdrawn)"
        else:
            label = '      <div class="latest-label">Latest preprint</div>\n' if is_latest else ""
            card_class = "paper latest-paper" if is_latest else "paper"
            work_status = "Preprint (unreviewed)"
        cards.append(
            '    <div class="' + card_class + '">\n'
            + label
            + '      <h3><a href="' + _attr(url) + '">' + _render_inline_math_text(doc.title) + '</a></h3>\n'
            + '      <div class="meta">Mao Chen &bull; ' + doc.date
            + ' &bull; ' + work_status.lower() + ' &bull; <a href="' + _attr(_source_url(doc.src_rel))
            + '">on GitHub</a></div>\n'
            + '      <p class="paper-summary">' + _render_inline_math_text(doc.abstract) + '</p>\n'
            + '    </div>\n'
        )
        articles.append({
            "@type": "ScholarlyArticle",
            "headline": doc.title,
            "author": {"@type": "Person", "name": "Mao Chen"},
            "datePublished": doc.date,
            "dateModified": doc.modified,
            "url": url,
            "description": doc.abstract,
            "creativeWorkStatus": work_status,
            "isPartOf": {
                "@type": "SoftwareSourceCode",
                "name": "twinsieve",
                "codeRepository": REPO,
            },
        })

    graph = [{
        "@type": "SoftwareSourceCode",
        "name": "twinsieve",
        "description": "Computational twin-prime sieve lab: exact counting, barrier quantification, certificate devices, and reproducible benchmarks.",
        "codeRepository": REPO,
        "programmingLanguage": "Python",
        "license": "https://opensource.org/licenses/MIT",
        "author": {"@type": "Person", "name": "Mao Chen"},
        "dateModified": root_lastmod,
        "creativeWorkStatus": "Public repository (unreviewed; no DOI)",
    }] + articles
    ctx = {
        "BASE": BASE,
        "REPO": REPO,
        "MATHJAX_SCRIPT": MATHJAX_SCRIPT,
        "REPORT_LINK": report_link,
        "REPRODUCE_LINK": reproduce_link,
        "ROUND_REPORT_LINK": round_link,
        "FLAG_TITLE": _attr(latest.title),
        "FLAG_DATE": latest.date,
        "FLAG_URL": _attr(_site_url(latest.out_rel)),
        "INTRO_ROWS": "\n".join(
            "      <tr><td>" + key + "</td><td>" + value + "</td></tr>"
            for key, value in INTRO_ROWS
        ),
        "PAPER_CARDS": "\n".join(cards).rstrip("\n"),
        "PAPER_COUNT": len(papers),
        "JSONLD": _jsonld_text({"@context": "https://schema.org", "@graph": graph}),
    }
    return TEMPLATE % ctx


def _sitemap_entries(papers, report, rounds, root_lastmod):
    entries = [(BASE, "1.0", root_lastmod)]
    for doc in papers:
        entries.append((_site_url(doc.out_rel), "0.9", doc.modified))

    fixed = [
        ("docs/REPORT.md", "docs/REPORT.html", "0.8"),
        ("docs/REPRODUCE.md", "docs/REPRODUCE.md", "0.7"),
        ("CITATION.cff", "CITATION.cff", "0.6"),
    ] + [(rel, rel, "0.8") for rel in rounds]
    for source, loc, priority in fixed:
        if source != "CITATION.cff" and not os.path.exists(
                os.path.join(ROOT, source.replace("/", os.sep))):
            continue
        if source == "docs/REPORT.md":
            lastmod = report.modified
        elif source == "CITATION.cff":
            # Use source inputs, not the generated CFF's own git date. Otherwise
            # the bot commit changes that date and makes the next --check stale.
            citation_dates = [doc.modified for doc in papers]
            if os.path.exists(os.path.join(ROOT, "tools", "update_site.py")):
                citation_dates.append(_git_date("tools/update_site.py"))
            lastmod = max(citation_dates)
        else:
            lastmod = _git_date(source)
        entries.append((_site_url(loc), priority, lastmod))
    return entries


def _render_sitemap(entries):
    body = "\n".join(
        "  <url>\n    <loc>" + sx.escape(url) + "</loc>\n    <lastmod>"
        + lastmod + "</lastmod>\n    <priority>" + priority + "</priority>\n  </url>"
        for url, priority, lastmod in entries
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + body
        + "\n</urlset>\n"
    )


def _default_citation_text():
    return (
        "cff-version: 1.2.0\n"
        'message: "If you use this software, benchmark, or any of the preprints, please cite it as below '
        '(or cite a specific preprint from docs/papers/)."\n'
        'title: "Twinsieve: Computational Number Theory, Sieve-Barrier Quantification, and Disjoint Bilinear Box Accounting"\n'
        'abstract: "An open-source computational number theory lab: exact twin-prime counting up to 10^12 (OEIS-verified), '
        'quantified sieve-parity barriers, certificate devices with exact blind-spot semantics, and adversarial audits of '
        'cross-domain proof strategies. Every artifact has an independent expected-value source. Unreviewed; no DOI; '
        'no claim toward proving or disproving the twin prime conjecture."\n'
        "authors:\n"
        '  - family-names: "Chen"\n'
        '    given-names: "Mao"\n'
        "version: 1.0.0\n"
        "date-released: 2026-12-24\n"
        'repository-code: "' + REPO + '"\n'
        'url: "' + BASE + '"\n'
        'license: "MIT"\n'
        "keywords:\n"
        "  - twin primes\n"
        "  - sieve theory\n"
        "  - parity barrier\n"
        "  - computational number theory\n"
        "  - reproducibility\n"
    )


def _preferred_citation_block(doc):
    return "\n".join([
        "preferred-citation:",
        "  type: article",
        "  title: " + _yaml_quote(doc.title),
        "  authors:",
        "    - family-names: " + _yaml_quote(AUTHOR_FAMILY),
        "      given-names: " + _yaml_quote(AUTHOR_GIVEN),
        "  year: " + str(int(doc.date[:4])),
        "  url: " + _yaml_quote(_site_url(doc.out_rel)),
        "  notes: " + _yaml_quote(
            "Preprint (unreviewed); automatically updated to the newest non-retracted preprint in docs/papers/."
        ),
    ])


def _validated_citation_text(text):
    """Strictly validate CFF when PyYAML is available (including duplicate keys)."""
    try:
        import yaml
    except ImportError:
        return text

    class UniqueKeyLoader(yaml.SafeLoader):
        pass

    def construct_mapping(loader, node, deep=False):
        keys = set()
        for key_node, _ in node.value:
            key = loader.construct_object(key_node, deep=deep)
            if key in keys:
                raise ValueError("duplicate YAML key: %r" % key)
            keys.add(key)
        return super(UniqueKeyLoader, loader).construct_mapping(node, deep=deep)

    UniqueKeyLoader.add_constructor(
        yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
        construct_mapping,
    )
    try:
        data = yaml.load(text, Loader=UniqueKeyLoader)
    except Exception as exc:
        raise ValueError("Invalid CITATION.cff YAML: %s" % exc) from exc
    if (not isinstance(data, dict) or data.get("cff-version") != "1.2.0"
            or not isinstance(data.get("preferred-citation"), dict)):
        raise ValueError("CITATION.cff is missing cff-version or preferred-citation.")
    return text


def _render_citation(existing, latest):
    """Replace only preferred-citation, preserving all other user CFF fields."""
    if latest.retracted:
        raise RuntimeError("A retracted paper must not become the preferred citation.")
    text = existing if existing is not None else _default_citation_text()
    block_lines = _preferred_citation_block(latest).splitlines()
    lines = text.splitlines()
    starts = [
        index for index, line in enumerate(lines)
        if re.match(r"^preferred-citation\s*:", line)
    ]
    if len(starts) > 1:
        raise ValueError("CITATION.cff contains duplicate preferred-citation keys.")
    if not starts:
        return _validated_citation_text(
            text.rstrip() + "\n\n" + "\n".join(block_lines) + "\n"
        )

    start = starts[0]
    line = lines[start]
    _, is_flow = _flow_citation_url(line)
    if is_flow:
        end = start + 1
    elif re.match(r"^preferred-citation\s*:\s*(?:#.*)?$", line):
        end = len(lines)
        for index in range(start + 1, len(lines)):
            if re.match(r"^[A-Za-z_][A-Za-z0-9_-]*\s*:", lines[index]):
                end = index
                break
    else:
        raise ValueError(
            "Unsupported preferred-citation YAML. Use a block mapping or a "
            "single-line flow mapping; no file was written."
        )
    output = lines[:start] + block_lines + lines[end:]
    return _validated_citation_text("\n".join(output).rstrip() + "\n")


def _render_site():
    paper_paths = sorted(glob.glob(os.path.join(ROOT, "docs", "papers", "*.md")))
    if not paper_paths:
        raise RuntimeError("No papers found in docs/papers/; refusing to overwrite the site.")

    existing_citation = _optional_text("CITATION.cff")
    manifest_order = _load_paper_order()
    papers = [
        build_doc(os.path.relpath(path, ROOT).replace(os.sep, "/"), "en", manifest_order)
        for path in paper_paths
    ]
    papers = _order_papers(papers)
    report = build_doc(REPORT_REL, "zh") if _optional_text(REPORT_REL) is not None else None
    rounds = [
        os.path.relpath(path, ROOT).replace(os.sep, "/")
        for path in sorted(glob.glob(os.path.join(ROOT, "docs", "ROUND*.md")))
    ]

    documents = papers + ([report] if report is not None else [])
    root_lastmod = _root_lastmod(documents)
    outputs = {doc.out_rel: render_doc_page(doc) for doc in documents}
    outputs["index.html"] = _render_index(papers, report, root_lastmod)
    sitemap_entries = _sitemap_entries(papers, report, rounds, root_lastmod)
    outputs["sitemap.xml"] = _render_sitemap(sitemap_entries)
    outputs["robots.txt"] = (
        "User-agent: *\nAllow: /\n\nSitemap: " + BASE + "sitemap.xml\n"
    )
    outputs["CITATION.cff"] = _render_citation(existing_citation, papers[0])
    outputs[PAPER_ORDER_REL] = _render_paper_order(papers)
    return outputs, papers, len(sitemap_entries)


def _render_paper_order(papers):
    entries = {}
    for doc in sorted(papers, key=lambda item: item.src_rel):
        added_at = datetime.datetime.fromtimestamp(
            doc.sort_order, datetime.timezone.utc
        ).strftime("%Y-%m-%dT%H:%M:%SZ")
        entries[doc.src_rel] = {"added-at": added_at}
    return json.dumps(
        {"version": 1, "papers": entries},
        ensure_ascii=False,
        indent=2,
    ) + "\n"


def _generated_orphans(outputs):
    """Find removed-source pages only when they carry our generated-file marker."""
    expected = set(outputs)
    candidates = glob.glob(os.path.join(ROOT, "docs", "papers", "*.html"))
    candidates.append(os.path.join(ROOT, "docs", "REPORT.html"))
    marker = "GENERATED FILE: regenerate with `python tools/update_site.py`"
    orphans = []
    for path in candidates:
        rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
        if rel in expected or not os.path.isfile(path):
            continue
        if marker in _read_text(path):
            orphans.append(rel)
    return sorted(orphans)


def _write_outputs(outputs, check=False):
    orphans = _generated_orphans(outputs)
    if check:
        stale = []
        for rel, expected in outputs.items():
            actual = _optional_text(rel)
            if actual != expected:
                stale.append(rel)
        stale.extend("orphan: " + rel for rel in orphans)
        if stale:
            print("Site files are missing or out of date: " + ", ".join(stale), file=sys.stderr)
            print("Run: python tools/update_site.py", file=sys.stderr)
            return 1
        print("Site files are up to date (%d generated files)." % len(outputs))
        return 0

    # All rendering has completed before the first write, so a metadata error
    # cannot leave only half of the three user-facing files updated.
    for rel, content in outputs.items():
        path = os.path.join(ROOT, rel.replace("/", os.sep))
        with io.open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
    root_real = os.path.realpath(ROOT)
    for rel in orphans:
        path = os.path.realpath(os.path.join(ROOT, rel.replace("/", os.sep)))
        if os.path.commonpath([root_real, path]) != root_real:
            raise RuntimeError("Refusing to remove a path outside the repository: " + path)
        os.remove(path)
    return 0


def main(argv=None):
    global ROOT
    previous_root = ROOT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail instead of writing when generated site files are stale",
    )
    parser.add_argument(
        "--root",
        default=ROOT,
        help="repository root (default: the parent of tools/)",
    )
    args = parser.parse_args(argv)
    ROOT = os.path.abspath(args.root)
    try:
        outputs, papers, sitemap_count = _render_site()
        result = _write_outputs(outputs, check=args.check)
        if not args.check and result == 0:
            doc_page_count = len(outputs) - 5
            print(
                "regenerated index.html (%d papers), %d doc pages, sitemap.xml (%d urls), "
                "robots.txt, CITATION.cff" % (len(papers), doc_page_count, sitemap_count)
            )
        return result
    finally:
        ROOT = previous_root


if __name__ == "__main__":
    sys.exit(main())
