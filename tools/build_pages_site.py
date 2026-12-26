# -*- coding: utf-8 -*-
"""Build and verify a static GitHub Pages artifact without Jekyll.

The generated artifact contains every paper and its source Markdown, while
excluding internal research logs and the temporary ``tmp/`` directory whose
math-heavy Markdown must never be interpreted as Liquid/Jekyll templates.
"""
import argparse
import glob
import os
import shutil
import sys
from urllib.parse import quote


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXCLUDED_DIRECTORIES = {
    ".git",
    ".github",
    ".benchmarks",
    ".pytest_cache",
    "__pycache__",
    "logs",
    "tmp",
    "_site",
}


def build_site(root, output):
    root = os.path.abspath(root)
    output = os.path.abspath(output)
    if os.path.commonpath([root, output]) != root or output == root:
        raise ValueError("The Pages output directory must be inside the repository.")
    if os.path.exists(output):
        shutil.rmtree(output)
    os.makedirs(output)

    for entry in os.listdir(root):
        if entry in EXCLUDED_DIRECTORIES:
            continue
        source = os.path.join(root, entry)
        target = os.path.join(output, entry)
        if os.path.isdir(source):
            shutil.copytree(
                source,
                target,
                ignore=shutil.ignore_patterns(
                    "__pycache__", "*.pyc", ".pytest_cache", "_site", "tmp"
                ),
            )
        else:
            shutil.copy2(source, target)

    with open(os.path.join(output, ".nojekyll"), "w", encoding="utf-8") as handle:
        handle.write("")

    paper_sources = sorted(glob.glob(os.path.join(root, "docs", "papers", "*.md")))
    if not paper_sources:
        raise RuntimeError("No papers found; refusing to publish an empty site.")
    index_path = os.path.join(output, "index.html")
    sitemap_path = os.path.join(output, "sitemap.xml")
    if not os.path.isfile(index_path) or not os.path.isfile(sitemap_path):
        raise RuntimeError("index.html and sitemap.xml are required before Pages deployment.")

    with open(index_path, encoding="utf-8") as handle:
        index = handle.read()
    with open(sitemap_path, encoding="utf-8") as handle:
        sitemap = handle.read()
    if "tex-chtml.js" not in index or "window.MathJax" not in index:
        raise RuntimeError("The homepage must include MathJax for paper summaries.")

    missing = []
    for source in paper_sources:
        rel = os.path.relpath(source, root).replace(os.sep, "/")
        page_rel = rel[:-3] + ".html"
        page_path = os.path.join(output, page_rel.replace("/", os.sep))
        source_path = os.path.join(output, rel.replace("/", os.sep))
        if not os.path.isfile(page_path) or not os.path.isfile(source_path):
            missing.append(rel)
            continue
        with open(page_path, encoding="utf-8") as handle:
            page = handle.read()
        if 'class="paper-layout"' not in page or "tex-chtml.js" not in page:
            missing.append(rel + " (readability layout/MathJax missing)")
            continue
        url = "https://maochen1980.github.io/twinsieve/" + quote(
            page_rel, safe="/:@-._~"
        )
        if url not in index or url not in sitemap:
            missing.append(rel)
    if missing:
        raise RuntimeError(
            "Papers missing from the Pages artifact or index/sitemap: " + ", ".join(missing)
        )

    if os.path.exists(os.path.join(output, "tmp")):
        raise RuntimeError("The internal tmp/ directory must not be deployed.")
    print(
        "Pages artifact ready: %d/%d papers, index.html, sitemap.xml, CITATION.cff; "
        "Jekyll disabled and tmp/ excluded." % (len(paper_sources), len(paper_sources))
    )
    return len(paper_sources)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=ROOT, help="repository root")
    parser.add_argument("--output", default="_site", help="static artifact directory")
    args = parser.parse_args(argv)
    output = args.output
    if not os.path.isabs(output):
        output = os.path.join(args.root, output)
    build_site(args.root, output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
