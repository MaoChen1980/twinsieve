# -*- coding: utf-8 -*-
"""Regenerate the GitHub Pages landing page (index.html) and sitemap.xml
from the repository's actual contents.

Design goal (user instruction, round #45): every paper dropped into
``docs/papers/`` must become visible on the site without any hand editing.
Run ``python tools/update_site.py`` and commit the two regenerated files;
the GitHub Action ``.github/workflows/update-site.yml`` does this
automatically on every push to ``main`` that touches ``docs/``.

Honesty discipline: the generated page carries the same scope notice as the
report (unreviewed, no DOI, no claim toward proving or disproving the twin
prime conjecture). Paper titles come from each document's first ``# `` line;
publication dates come from the file's last commit date (fallback: mtime).
"""
import datetime
import glob
import io
import os
import re
import subprocess
import xml.sax.saxutils as sx

BASE = "https://maochen1980.github.io/twinsieve/"
REPO = "https://github.com/MaoChen1980/twinsieve"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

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
       (automated by .github/workflows/update-site.yml on every push to main).
       Edit the template inside tools/update_site.py, never this file. -->

  <!-- Google Scholar: flagship (latest) preprint; the full list is in JSON-LD below -->
  <meta name="citation_title" content="%(FLAG_TITLE)s">
  <meta name="citation_author" content="Chen, Mao">
  <meta name="citation_publication_date" content="%(FLAG_DATE)s">
  <meta name="citation_abstract_html_url" content="%(FLAG_URL)s">
  <meta name="citation_language" content="en">

  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@graph": [
      {
        "@type": "SoftwareSourceCode",
        "name": "twinsieve",
        "description": "Computational twin-prime sieve lab: exact counting, barrier quantification, certificate devices, and reproducible benchmarks.",
        "codeRepository": "%(REPO)s",
        "programmingLanguage": "Python",
        "license": "https://opensource.org/licenses/MIT",
        "author": { "@type": "Person", "name": "Mao Chen" },
        "dateModified": "%(TODAY)s",
        "creativeWorkStatus": "Public repository (unreviewed; no DOI)"
      },
      %(ARTICLES)s
    ]
  }
  </script>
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
    .meta { color: #57606a; font-size: 0.88rem; margin-bottom: 0.4rem; }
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
      <a href="%(BASE)sdocs/REPORT.md">Engineering Report (中文总报告)</a>
      <a href="%(BASE)sdocs/REPRODUCE.md">Reproducibility Manifest (SHA-256 per artifact)</a>
      <a href="%(BASE)sdocs/ROUND45-bridge-audits.md">Round #45 Report (bridge audits, 中文)</a>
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
    <div id="paper-list">
%(PAPER_CARDS)s
    </div>
    <p style="color:#57606a;font-size:0.88rem;">This list is regenerated on every push; the page also live-checks the repository at view time, so brand-new papers appear here even before the next regeneration.</p>

    <h2>Reproduce</h2>
    <pre><code>git clone %(REPO)s
cd twinsieve
python -m pytest tests/ -q          # 679 passed (snapshot 2026-12-24)
python run_multibox.py --out results/multibox.json
python run_leverage.py --out results/leverage.json
python run_widthgain.py --out results/widthgain.json</code></pre>
    <p>Per-artifact SHA-256 fingerprints and expected-value sources: <a href="%(BASE)sdocs/REPRODUCE.md">docs/REPRODUCE.md</a>.</p>
  </main>
  <script>
  (function () {
    fetch("https://api.github.com/repos/MaoChen1980/twinsieve/contents/docs/papers")
      .then(function (r) { return r.json(); })
      .then(function (files) {
        if (!Array.isArray(files)) return;
        var have = {};
        Array.prototype.forEach.call(document.querySelectorAll("#paper-list .paper h3 a"), function (a) { have[a.getAttribute("href")] = 1; });
        var box = document.getElementById("paper-list");
        files.filter(function (f) { return /[.]md$/.test(f.name); }).forEach(function (f) {
          var page = "%(BASE)s" + f.path;
          if (have[page]) return;
          var div = document.createElement("div");
          div.className = "paper";
          div.innerHTML = '<h3><a href="' + page + '">' + f.name.replace(/\\.md$/, "") + "</a></h3>"
            + '<div class="meta">auto-discovered from the repository (live view-time sync)</div>';
          box.appendChild(div);
        });
      })
      .catch(function () {});
  })();
  </script>
</body>
</html>
"""


def _git_date(path):
    try:
        out = subprocess.run(
            ["git", "log", "-1", "--format=%as", "--", path],
            cwd=ROOT, capture_output=True, text=True, timeout=20).stdout.strip()
        if out:
            return out[:10]
    except Exception:
        pass
    return datetime.date.fromtimestamp(os.path.getmtime(path)).isoformat()


def _read_head(path, limit=40):
    with io.open(path, encoding="utf-8", errors="replace") as f:
        return [next(f, "").rstrip("\r\n") for _ in range(limit)]


def paper_meta(rel):
    """(rel, date, title, description) from the document's own header."""
    lines = _read_head(os.path.join(ROOT, rel))
    title, desc = None, ""
    for ln in lines:
        if title is None and ln.startswith("# "):
            title = ln[2:].strip()
            continue
        if title is not None:
            s = ln.strip()
            if not s or s.startswith("**") or s.startswith("*") or s.startswith("#"):
                if desc:
                    break
                continue
            desc = s
            break
    if title is None:
        title = os.path.basename(rel)
    if not desc:
        desc = "Preprint (unreviewed) — see the document for the abstract and scope notice."
    return rel, _git_date(rel), title, sx.escape(desc[:300])


def main():
    docs = sorted(glob.glob(os.path.join(ROOT, "docs", "papers", "*.md")))
    metas = [paper_meta(os.path.relpath(p, ROOT).replace(os.sep, "/")) for p in docs]
    metas.sort(key=lambda m: m[1], reverse=True)  # newest first

    cards, arts, sitemap_urls = [], [], [
        (BASE, "1.0", datetime.date.today().isoformat())]
    for rel, date, title, desc in metas:
        url = BASE + rel
        cards.append(
            '    <div class="paper">\n'
            '      <h3><a href="' + url + '">' + sx.escape(title) + '</a></h3>\n'
            '      <div class="meta">Mao Chen &bull; ' + date +
            ' &bull; preprint (unreviewed) &bull; <a href="' + REPO + '/blob/main/' + rel + '">on GitHub</a></div>\n'
            '      <p>' + desc + '</p>\n'
            '    </div>\n')
        arts.append(
            '      {\n'
            '        "@type": "ScholarlyArticle",\n'
            '        "headline": ' + repr(title).replace("'", '"') + ',\n'
            '        "author": { "@type": "Person", "name": "Mao Chen" },\n'
            '        "datePublished": "' + date + '",\n'
            '        "url": "' + url + '",\n'
            '        "description": ' + repr(desc).replace("'", '"') + ',\n'
            '        "creativeWorkStatus": "Preprint (unreviewed)",\n'
            '        "isPartOf": { "@type": "SoftwareSourceCode", "name": "twinsieve", "codeRepository": "' + REPO + '" }\n'
            '      }')
        sitemap_urls.append((url, "0.9", date))

    for rel, prio in ([("docs/REPORT.md", "0.8"), ("docs/REPRODUCE.md", "0.7"),
                       ("CITATION.cff", "0.6")]
                      + [(p.replace(os.sep, "/"), "0.8") for p in sorted(glob.glob(os.path.join(ROOT, "docs", "ROUND*.md")))]):
        sitemap_urls.append((BASE + rel, prio, _git_date(rel)))

    ctx = {
        "BASE": BASE, "REPO": REPO, "TODAY": datetime.date.today().isoformat(),
        "FLAG_TITLE": sx.escape(metas[0][2]), "FLAG_DATE": metas[0][1],
        "FLAG_URL": BASE + metas[0][0],
        "INTRO_ROWS": "\n".join(
            "      <tr><td>" + k + "</td><td>" + v + "</td></tr>" for k, v in INTRO_ROWS),
        "PAPER_CARDS": "\n".join(cards).rstrip("\n"),
        "ARTICLES": ",\n".join(arts),
    }
    io.open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8", newline="\n").write(TEMPLATE % ctx)

    body = "\n".join(
        "  <url>\n    <loc>" + u + "</loc>\n    <lastmod>" + lm + "</lastmod>\n    <priority>" + p + "</priority>\n  </url>"
        for u, p, lm in sitemap_urls)
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "\n</urlset>\n")
    io.open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n").write(sm)

    robots = "User-agent: *\nAllow: /\n\nSitemap: " + BASE + "sitemap.xml\n"
    io.open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8", newline="\n").write(robots)

    cff = (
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
        "preferred-citation:\n"
        "  type: article\n"
        '  title: "' + metas[0][2] + '"\n'
        "  authors:\n"
        '    - family-names: "Chen"\n'
        '      given-names: "Mao"\n'
        "  year: 2026\n"
        '  url: "' + BASE + metas[0][0] + '"\n'
        '  notes: "Preprint (unreviewed); the preferred-citation entry follows the newest preprint in docs/papers/."\n'
    )
    io.open(os.path.join(ROOT, "CITATION.cff"), "w", encoding="utf-8", newline="\n").write(cff)
    print("regenerated index.html (%d papers), sitemap.xml (%d urls), robots.txt, CITATION.cff"
          % (len(metas), len(sitemap_urls)))


if __name__ == "__main__":
    main()
