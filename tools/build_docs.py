"""Build the GitHub Pages site in docs/ from the coursework READMEs.

    python tools/build_docs.py          # build docs/index.html and every Report.html
    python tools/build_docs.py --check  # build into memory only; exit 1 if anything would change

Source data: tools/coursework.json (course details and the list of lectures,
experiments, assignments and the PBL presentation) plus each item's README.md.

Why a build step:
* index.html gets the coursework rendered directly into the HTML, so the page
  works from GitHub Pages *and* when opened straight from disk (file://) -
  nothing is fetched at runtime.
* Links inside READMEs are relative to the repository, but GitHub Pages only
  publishes docs/. Every relative link is rewritten at build time:
    - another item's README.md  -> that item's Report.html (relative, works offline)
    - images                    -> raw.githubusercontent.com URL
    - any other repository file -> github.com blob/tree URL
  A link to a path that does not exist in the repository stops the build.
* The PBL presentation (SocketIO.pptx, kept in the repository root) cannot be shown by a browser,
  so tools/render_pbl.py turns it into slide images and a PDF under docs/pbl/. This script then
  writes the PBL entry on index.html and the slide viewer page (docs/pbl/socketio/Presentation.html)
  from the "pbl" block of coursework.json and the render manifest. If SocketIO.pptx changes and the
  slides were not re-rendered, the build stops instead of publishing stale slides.

Requires: Python 3.10+ and the "markdown" package (pip install -r tools/requirements.txt).
"""
from __future__ import annotations

import hashlib
import html
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import markdown

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
DATA = json.loads((ROOT / "tools" / "coursework.json").read_text(encoding="utf-8"))
GH = DATA["github"]
REPO_URL = f"https://github.com/{GH['owner']}/{GH['repo']}"
BLOB = f"{REPO_URL}/blob/{GH['branch']}/"
TREE = f"{REPO_URL}/tree/{GH['branch']}/"
RAW = f"https://raw.githubusercontent.com/{GH['owner']}/{GH['repo']}/{GH['branch']}/"
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp"}
YEAR = "2025–26"

errors: list[str] = []
outputs: dict[Path, str] = {}


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def url_path(rel: str) -> str:
    """Percent-encode a repository-relative path for use in a URL."""
    return quote(rel.replace(os.sep, "/"), safe="/-_.~")


# ---------------------------------------------------------------- items ----
SECTIONS = []  # (section_id, heading, items, back_anchor)
for unit in DATA["units"]:
    SECTIONS.append((f"unit-{unit['number']}", f"Unit {unit['number']} · {unit['name']}", unit["items"], "lectures"))
SECTIONS.append(("labs", "Laboratory Experiments", DATA["labs"], "labs"))
SECTIONS.append(("assignments", "Assignments", DATA["assignments"], "assignments"))

ITEMS = []
for section_id, heading, items, anchor in SECTIONS:
    for item in items:
        item = dict(item, section=section_id, section_heading=heading, anchor=anchor)
        item["report"] = f"{item['path']}/Report.html"  # relative to docs/
        ITEMS.append(item)
BY_README = {f"{i['path']}/README.md": i for i in ITEMS}
INDEX_TARGETS = {"README.md": "", "lab/README.md": "#labs", "theory/README.md": "#lectures",
                 "theory/Assignment/README.md": "#assignments"}

# ------------------------------------------------------------------ PBL ----
PBL = DATA["pbl"]
PBL_PAGE = f"{PBL['outDir']}/Presentation.html"                 # relative to docs/
PBL_PPTX_RAW = RAW + url_path(PBL["pptx"])                       # original deck: download link
PBL_PPTX_BLOB = BLOB + url_path(PBL["pptx"])                     # original deck: GitHub page


def load_pbl_manifest() -> dict:
    """Read the slide manifest written by tools/render_pbl.py and make sure it matches SocketIO.pptx."""
    out_dir = DOCS / PBL["outDir"]
    pptx = ROOT / PBL["pptx"]
    hint = "run: python tools/render_pbl.py"
    try:
        manifest = json.loads((out_dir / "manifest.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        errors.append(f"PBL slides are missing ({out_dir.relative_to(ROOT)}/manifest.json) - {hint}")
        return {"slides": [], "pdf": ""}
    if not pptx.exists():
        errors.append(f"{PBL['pptx']} not found in the repository root")
    elif hashlib.sha256(pptx.read_bytes()).hexdigest() != manifest.get("sha256"):
        errors.append(f"{PBL['pptx']} changed since its slides were rendered - {hint}")
    for name in [manifest.get("pdf", "")] + [f for s in manifest["slides"] for f in (s["image"], s["thumb"])]:
        if not name or not (out_dir / name).is_file():
            errors.append(f"PBL file missing: {(out_dir / name).relative_to(ROOT)} - {hint}")
    return manifest


MANIFEST = load_pbl_manifest()


def rel_from_docs_page(page_rel: str, target_rel: str) -> str:
    """Relative URL from one docs page to another docs path."""
    start = os.path.dirname(page_rel) or "."
    return url_path(os.path.relpath(target_rel, start).replace(os.sep, "/"))


def rewrite_url(url: str, readme_dir: str, page_rel: str, source: str) -> str:
    raw = html.unescape(url).strip()
    if not raw or raw.startswith(("#", "mailto:", "tel:", "data:", "javascript:")):
        return url
    parts = urlsplit(raw)
    if parts.scheme or raw.startswith("//"):
        return url
    target = os.path.normpath(os.path.join(readme_dir, unquote(parts.path))).replace(os.sep, "/")
    frag = f"#{parts.fragment}" if parts.fragment else ""
    if target.startswith("..") or not (ROOT / target).exists():
        errors.append(f"{source}: link to missing path '{raw}' (resolved to {target})")
        return url
    if target in BY_README:
        return rel_from_docs_page(page_rel, BY_README[target]["report"]) + frag
    if target in INDEX_TARGETS:
        return rel_from_docs_page(page_rel, "index.html") + (frag or INDEX_TARGETS[target])
    if (ROOT / target).is_dir():
        return TREE + url_path(target)
    if Path(target).suffix.lower() in IMAGE_EXT:
        return RAW + url_path(target)
    return BLOB + url_path(target) + frag


ATTR_RE = re.compile(r'(\s(?:href|src))="([^"]*)"')


def convert_readme(item: dict) -> str:
    readme = ROOT / item["path"] / "README.md"
    if not readme.exists():
        errors.append(f"missing README: {item['path']}/README.md")
        return ""
    text = readme.read_text(encoding="utf-8")
    # The report has its own title and navigation, so drop the README's H1 and footer nav block.
    text = re.sub(r"\A\s*# [^\n]*\n", "", text, count=1)
    text = re.sub(r"\n-{3,}\s*\n+<div align=\"center\">.*?</div>\s*\Z", "\n", text, flags=re.S)
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists", "md_in_html"],
                             output_format="html")
    page_rel = item["report"]
    source = f"{item['path']}/README.md"

    def repl(m):
        return f'{m.group(1)}="{esc(rewrite_url(m.group(2), item["path"], page_rel, source))}"'

    body = ATTR_RE.sub(repl, body)
    body = re.sub(r"<img ", '<img loading="lazy" ', body)
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    return body


# ------------------------------------------------------------ templates ----
def head(title: str, css: str, description: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="icon" href="{css.rsplit('assets/', 1)[0]}assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{css}">
</head>
"""


def tags_html(tags) -> str:
    return "".join(f'<li>{esc(t)}</li>' for t in tags)


def build_report(idx: int) -> None:
    item = ITEMS[idx]
    page_rel = item["report"]
    up = "../" * page_rel.count("/")
    home = f"{up}index.html"
    body = convert_readme(item)
    prev_item = ITEMS[idx - 1] if idx > 0 and ITEMS[idx - 1]["anchor"] == item["anchor"] else None
    next_item = ITEMS[idx + 1] if idx + 1 < len(ITEMS) and ITEMS[idx + 1]["anchor"] == item["anchor"] else None

    def pager(other, label, cls):
        if not other:
            return '<span class="pager-empty"></span>'
        return (f'<a class="{cls}" href="{rel_from_docs_page(page_rel, other["report"])}">'
                f'<span class="pager-label">{label}</span>'
                f'<span class="pager-title"><span class="code">{esc(other["code"])}</span> {esc(other["title"])}</span></a>')

    source_url = TREE + url_path(item["path"])
    course = DATA["course"]
    page = head(f"{item['code']} · {item['title']} — {course['title']} ({course['code']})",
                f"{up}assets/css/site.css", item["desc"]) + f"""<body class="report">
<a class="skip-link" href="#content">Skip to content</a>
<header class="masthead masthead--slim">
  <div class="wrap masthead-row">
    <a class="wordmark" href="{home}"><span class="wordmark-course">{esc(course['title'])}</span><span class="wordmark-code">{esc(course['code'])}</span></a>
    <nav aria-label="Site">
      <ul class="nav-links">
        <li><a href="{home}#lectures">Lectures</a></li>
        <li><a href="{home}#labs">Laboratory</a></li>
        <li><a href="{home}#assignments">Assignments</a></li>
        <li><a href="{source_url}">Source</a></li>
      </ul>
    </nav>
  </div>
</header>
<main id="content" class="wrap report-main">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{home}">Home</a><span aria-hidden="true">/</span><a href="{home}#{item['section']}">{esc(item['section_heading'])}</a></nav>
  <header class="report-head">
    <p class="report-code">{esc(item['code'])}</p>
    <h1>{esc(item['title'])}</h1>
    <p class="report-desc">{esc(item['desc'])}</p>
    <ul class="tags">{tags_html(item['tags'])}</ul>
    <p class="report-links"><a class="btn" href="{source_url}">View source on GitHub</a></p>
  </header>
  <article class="prose">
{body}
  </article>
  <nav class="pager" aria-label="Previous and next">
    {pager(prev_item, "Previous", "pager-prev")}
    {pager(next_item, "Next", "pager-next")}
  </nav>
</main>
<footer class="site-footer">
  <div class="wrap">
    <p>{esc(course['student'])} · SAP ID {esc(course['sapId'])} · {esc(course['title'])} ({esc(course['code'])}) · {esc(course['university'])}</p>
    <p>Generated from <a href="{BLOB}{url_path(item['path'])}/README.md">README.md</a> by <code>tools/build_docs.py</code>.</p>
  </div>
</footer>
</body>
</html>
"""
    outputs[DOCS / page_rel] = page


def entry(item: dict) -> str:
    words = " ".join([item["code"], item["title"], item["desc"], *item["tags"]]).lower()
    return f"""      <li class="entry" data-tags="{esc('|'.join(item['tags']))}" data-text="{esc(words)}">
        <a class="entry-link" href="{url_path(item['report'])}">
          <span class="entry-code">{esc(item['code'])}</span>
          <span class="entry-body">
            <span class="entry-title">{esc(item['title'])}</span>
            <span class="entry-desc">{esc(item['desc'])}</span>
          </span>
        </a>
        <div class="entry-meta">
          <ul class="tags">{tags_html(item['tags'])}</ul>
          <a class="entry-source" href="{TREE}{url_path(item['path'])}" aria-label="Source for {esc(item['code'])} on GitHub">Source</a>
        </div>
      </li>
"""


def pbl_section() -> str:
    """The PBL part of index.html: one featured entry that opens the slide viewer."""
    slides = MANIFEST["slides"]
    first = slides[0] if slides else {"thumb": "", "title": PBL["title"]}
    thumb = url_path(f"{PBL['outDir']}/{first['thumb']}")
    page = url_path(PBL_PAGE)
    words = " ".join([PBL["code"], PBL["title"], PBL["desc"], "presentation slides", *PBL["tags"]]).lower()
    return f"""  <section class="part wrap" id="pbl" aria-labelledby="pbl-h">
    <h2 class="part-head" id="pbl-h"><span class="part-num">IV</span> PBL Assignment</h2>
    <section class="group" aria-label="PBL assignment">
      <ol class="entries">
      <li class="entry entry--feature" data-tags="{esc('|'.join(PBL['tags']))}" data-text="{esc(words)}">
        <a class="feature-thumb" href="{page}" tabindex="-1" aria-hidden="true">
          <img src="{thumb}" width="360" height="{round(360 * MANIFEST.get('slideHeight', 900) / MANIFEST.get('slideWidth', 1600))}" loading="lazy" alt="">
          <span class="feature-count">{len(slides)} slides</span>
        </a>
        <div class="feature-main">
          <p class="feature-kicker"><span class="entry-code">{esc(PBL['code'])}</span> Slide presentation</p>
          <h3 class="feature-title"><a href="{page}">{esc(PBL['title'])}</a></h3>
          <p class="entry-desc">{esc(PBL['desc'])}</p>
          <ul class="tags tags--left">{tags_html(PBL['tags'])}</ul>
          <p class="feature-actions">
            <a class="btn" href="{page}">View presentation</a>
            <a class="btn btn--quiet" href="{PBL_PPTX_RAW}">Download .pptx</a>
            <a class="btn btn--quiet" href="{url_path(PBL['outDir'] + '/' + MANIFEST['pdf'])}">Open PDF</a>
          </p>
        </div>
      </li>
      </ol>
    </section>
  </section>
"""


def build_pbl_page() -> None:
    """docs/pbl/socketio/Presentation.html - the slide viewer (works without JavaScript too)."""
    course = DATA["course"]
    slides = MANIFEST["slides"]
    total = len(slides)
    up = "../" * PBL_PAGE.count("/")
    home = f"{up}index.html"
    width, height = MANIFEST.get("slideWidth", 1600), MANIFEST.get("slideHeight", 900)
    pdf = url_path(MANIFEST["pdf"])

    figures = "".join(f"""        <li class="deck-slide" id="slide-{s['n']}" data-title="{esc(s['title'])}">
          <figure>
            <img src="{url_path(s['image'])}" width="{width}" height="{height}" alt="Slide {s['n']} of {total}: {esc(s['title'])}"{' fetchpriority="high"' if s['n'] == 1 else ' loading="lazy"'}>
            <figcaption>Slide {s['n']} of {total} · {esc(s['title'])}</figcaption>
          </figure>
        </li>
""" for s in slides)
    thumbs = "".join(f"""        <li><button type="button" class="deck-thumb" data-go="{s['n']}" aria-label="Go to slide {s['n']}: {esc(s['title'])}">
          <img src="{url_path(s['thumb'])}" width="360" height="{round(360 * height / width)}" loading="lazy" alt="">
          <span class="deck-thumb-n">{s['n']}</span></button></li>
""" for s in slides)
    outline = "".join(f'        <li><a href="#slide-{s["n"]}" data-go="{s["n"]}">{esc(s["title"])}</a></li>\n' for s in slides)

    page = head(f"{PBL['code']} · {PBL['title']} — {course['title']} ({course['code']})",
                f"{up}assets/css/site.css", PBL["desc"]) + f"""<body class="report deck-page">
<a class="skip-link" href="#content">Skip to content</a>
<header class="masthead masthead--slim">
  <div class="wrap masthead-row">
    <a class="wordmark" href="{home}"><span class="wordmark-course">{esc(course['title'])}</span><span class="wordmark-code">{esc(course['code'])}</span></a>
    <nav aria-label="Site">
      <ul class="nav-links">
        <li><a href="{home}#lectures">Lectures</a></li>
        <li><a href="{home}#labs">Laboratory</a></li>
        <li><a href="{home}#assignments">Assignments</a></li>
        <li><a href="{home}#pbl" aria-current="page">PBL</a></li>
        <li><a href="{REPO_URL}">Repository</a></li>
      </ul>
    </nav>
  </div>
</header>
<main id="content" class="wrap report-main">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{home}">Home</a><span aria-hidden="true">/</span><a href="{home}#pbl">PBL Assignment</a></nav>
  <header class="report-head">
    <p class="report-code">{esc(PBL['code'])}</p>
    <h1>{esc(PBL['title'])}</h1>
    <p class="report-desc">{esc(PBL['desc'])}</p>
    <ul class="tags">{tags_html(PBL['tags'])}</ul>
    <p class="report-links">
      <a class="btn" href="{PBL_PPTX_RAW}">Download original .pptx</a>
      <a class="btn btn--quiet" href="{pdf}">Open as PDF</a>
      <a class="btn btn--quiet" href="{PBL_PPTX_BLOB}">View on GitHub</a>
    </p>
  </header>

  <section class="deck" id="deck" aria-label="Presentation viewer: {esc(PBL['title'])}" data-count="{total}">
    <div class="deck-stage" id="deck-stage">
      <ol class="deck-slides">
{figures}      </ol>
    </div>
    <div class="deck-bar" hidden>
      <button type="button" class="deck-btn" data-prev aria-label="Previous slide"><span aria-hidden="true">←</span> Previous</button>
      <p class="deck-count" role="status" aria-live="polite"><span class="deck-n"><span data-current>1</span> / {total}</span> <span class="deck-title" data-slide-title></span></p>
      <button type="button" class="deck-btn" data-next aria-label="Next slide">Next <span aria-hidden="true">→</span></button>
      <button type="button" class="deck-btn deck-btn--quiet" data-fullscreen hidden>Full screen</button>
    </div>
    <p class="deck-hint" hidden>Tip: use the ← and → keys, or swipe on a touch screen.</p>
    <ol class="deck-thumbs" aria-label="All slides" hidden>
{thumbs}    </ol>
  </section>

  <section class="deck-outline" aria-labelledby="outline-h">
    <h2 id="outline-h">In this presentation</h2>
    <ol>
{outline}    </ol>
  </section>

  <nav class="pager" aria-label="Back">
    <a class="pager-prev" href="{home}#pbl"><span class="pager-label">Back to</span><span class="pager-title">Coursework index · PBL Assignment</span></a>
  </nav>
</main>
<footer class="site-footer">
  <div class="wrap">
    <p>{esc(course['student'])} · SAP ID {esc(course['sapId'])} · {esc(course['title'])} ({esc(course['code'])}) · {esc(course['university'])}</p>
    <p>Slides are images of <a href="{PBL_PPTX_BLOB}">{esc(PBL['pptx'])}</a>, rendered by <code>tools/render_pbl.py</code>; this page is generated by <code>tools/build_docs.py</code>. The original file is unchanged.</p>
  </div>
</footer>
<script src="{up}assets/js/viewer.js"></script>
</body>
</html>
"""
    outputs[DOCS / PBL_PAGE] = page


def build_index() -> None:
    course = DATA["course"]
    all_tags = sorted({t for i in ITEMS for t in i["tags"]}, key=str.lower)
    counts = {t: sum(t in i["tags"] for i in ITEMS) for t in all_tags}
    common = [t for t in sorted(all_tags, key=lambda t: (-counts[t], t.lower())) if counts[t] > 1][:14]
    n_lect = sum(len(u["items"]) for u in DATA["units"])

    units_html = ""
    for unit in DATA["units"]:
        units_html += f"""    <section class="group" id="unit-{unit['number']}" aria-labelledby="unit-{unit['number']}-h">
      <h3 class="group-head" id="unit-{unit['number']}-h"><span class="group-num">Unit {unit['number']}</span> {esc(unit['name'])}</h3>
      <ol class="entries">
{''.join(entry(dict(i, report=f"{i['path']}/Report.html")) for i in unit['items'])}      </ol>
    </section>
"""

    def flat(items):
        return "".join(entry(dict(i, report=f"{i['path']}/Report.html")) for i in items)

    chips = "".join(f'<li><button type="button" class="chip" data-tag="{esc(t)}" aria-pressed="false">{esc(t)}</button></li>' for t in common)
    page = head(f"{course['student']} — {course['title']} ({course['code']})", "assets/css/site.css",
                f"Coursework for {course['title']} ({course['code']}) by {course['student']}, SAP ID {course['sapId']}.") + f"""<body class="home">
<a class="skip-link" href="#content">Skip to content</a>
<header class="masthead">
  <div class="wrap masthead-row">
    <a class="wordmark" href="index.html"><span class="wordmark-course">{esc(course['title'])}</span><span class="wordmark-code">{esc(course['code'])}</span></a>
    <nav aria-label="Site">
      <ul class="nav-links">
        <li><a href="#lectures">Lectures</a></li>
        <li><a href="#labs">Laboratory</a></li>
        <li><a href="#assignments">Assignments</a></li>
        <li><a href="#pbl">PBL</a></li>
        <li><a href="{REPO_URL}">Repository</a></li>
      </ul>
    </nav>
  </div>
</header>

<main id="content">
  <section class="intro wrap" aria-labelledby="intro-h">
    <p class="eyebrow">{esc(course['program'])} · {esc(course['university'])}</p>
    <h1 id="intro-h">{esc(course['title'])}</h1>
    <p class="lede">Lecture exercises, laboratory experiments and assignments for {esc(course['code'])}: HTTP and REST, relational and document databases, Express and Django, and containerised deployment.</p>
    <dl class="identity">
      <div><dt>Student</dt><dd>{esc(course['student'])}</dd></div>
      <div><dt>SAP ID</dt><dd>{esc(course['sapId'])}</dd></div>
      <div><dt>Faculty</dt><dd>{esc(course['faculty'])}</dd></div>
      <div><dt>Contents</dt><dd>{n_lect} lecture folders · {len(DATA['labs'])} experiments · {len(DATA['assignments'])} assignments · 1 PBL presentation</dd></div>
    </dl>
    <p class="intro-links"><a class="btn" href="{REPO_URL}">Browse the repository</a><a class="btn btn--quiet" href="{esc(course['courseMaterial'])}">Course material</a></p>
  </section>

  <section class="finder wrap" aria-label="Find coursework">
    <div class="finder-row">
      <label class="search" for="q"><span class="visually-hidden">Search coursework</span>
        <input id="q" type="search" placeholder="Search by topic, code or technology" autocomplete="off">
      </label>
      <p class="finder-status" id="status" role="status" aria-live="polite"></p>
    </div>
    <ul class="chips" aria-label="Filter by technology">{chips}<li><button type="button" class="chip chip--clear" data-clear hidden>Clear filters</button></li></ul>
  </section>

  <section class="part wrap" id="lectures" aria-labelledby="lectures-h">
    <h2 class="part-head" id="lectures-h"><span class="part-num">I</span> Theory &amp; Lectures</h2>
{units_html}  </section>

  <section class="part wrap" id="labs" aria-labelledby="labs-h">
    <h2 class="part-head" id="labs-h"><span class="part-num">II</span> Laboratory Experiments</h2>
    <section class="group" aria-label="Laboratory experiments">
      <ol class="entries">
{flat(DATA['labs'])}      </ol>
    </section>
  </section>

  <section class="part wrap" id="assignments" aria-labelledby="assignments-h">
    <h2 class="part-head" id="assignments-h"><span class="part-num">III</span> Assignments</h2>
    <section class="group" aria-label="Assignments">
      <ol class="entries">
{flat(DATA['assignments'])}      </ol>
    </section>
  </section>

{pbl_section()}
  <p class="empty wrap" id="empty" hidden>Nothing matches that search. <button type="button" class="linklike" data-clear>Clear filters</button></p>
</main>

<footer class="site-footer">
  <div class="wrap">
    <p>{esc(course['student'])} · SAP ID {esc(course['sapId'])} · {esc(course['title'])} ({esc(course['code'])}) · {esc(course['university'])} · {YEAR}</p>
    <p>Each report is generated from the folder's README by <code>tools/build_docs.py</code>. Source: <a href="{REPO_URL}">{GH['owner']}/{GH['repo']}</a>.</p>
  </div>
</footer>
<script src="assets/js/site.js"></script>
</body>
</html>
"""
    outputs[DOCS / "index.html"] = page


def main() -> int:
    check = "--check" in sys.argv
    for i in range(len(ITEMS)):
        build_report(i)
    build_index()
    build_pbl_page()
    if errors:
        print("Build failed:\n  " + "\n  ".join(errors))
        return 1
    stale = [p for p, s in outputs.items() if not p.exists() or p.read_text(encoding="utf-8") != s]
    if check:
        for p in stale:
            print(f"out of date: {p.relative_to(ROOT)}")
        print("docs are up to date" if not stale else f"{len(stale)} file(s) out of date - run python tools/build_docs.py")
        return 1 if stale else 0
    for p, s in outputs.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(s, encoding="utf-8", newline="\n")
    expected = {p.resolve() for p in outputs}
    for old in DOCS.rglob("Report.html"):
        if old.resolve() not in expected:
            print(f"warning: {old.relative_to(ROOT)} is not produced by the build (no matching item)")
    print(f"built {len(outputs)} pages ({len(stale)} changed)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
