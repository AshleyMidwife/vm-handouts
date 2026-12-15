#!/usr/bin/env python3
"""Build the Vernon Midwifery client education site.

Reads handouts/<lang>/*.md, strings/<lang>.json, data/site.yml and templates/,
and writes a static site to _site/ (never committed).

    python build.py            # build into _site/
    python -m http.server -d _site 8000   # preview at http://localhost:8000
"""

import hashlib
import html
import json
import re
import shutil
import sys
from pathlib import Path
from string import Template

import markdown
import yaml

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "_site"
LANG = "en"  # source language; translations come in v2

# Top-level paths the build uses. A handout slug can't take one of these.
RESERVED = {"visit", "topic", "search", "about", "static", "when-to-call"}

REQUIRED = ["title", "slug", "summary", "topics", "visits", "source_version"]
REQUIRED_LINK = REQUIRED + ["publisher", "url"]
FORBIDDEN_WORDS = re.compile(r"\b(assess\w*|diagnos\w*|decide\w*|decision\w*)\b", re.I)

errors = []
warnings = []


def esc(s):
    return html.escape(str(s), quote=True)


def read_front_matter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        errors.append(f"{path}: missing front matter")
        return None, ""
    meta = yaml.safe_load(m.group(1)) or {}
    return meta, m.group(2)


def new_markdown():
    return markdown.Markdown(
        extensions=["admonition", "nl2br", "sane_lists", "attr_list", "toc"],
        extension_configs={"toc": {"toc_depth": 2, "title": None}},
    )


def load_pages():
    """Plain pages such as About, from pages/<lang>/*.md."""
    md = new_markdown()
    pages = []
    for path in sorted((ROOT / "pages" / LANG).glob("*.md")):
        meta, body = read_front_matter(path)
        if meta is None:
            continue
        for key in ("title", "slug", "summary"):
            if not meta.get(key):
                errors.append(f"pages/{path.name}: missing '{key}'")
        if meta.get("slug") != path.stem:
            errors.append(f"pages/{path.name}: slug must match the file name")
        for word in sorted({w.lower() for w in FORBIDDEN_WORDS.findall(body + str(meta))}):
            errors.append(f"pages/{path.name}: uses the word '{word}' (see CLAUDE.md)")
        md.reset()
        meta["body_html"] = md.convert(body)
        pages.append(meta)
    return pages


def load_handouts(strings, site):
    md = new_markdown()
    handouts = []
    for path in sorted((ROOT / "handouts" / LANG).glob("*.md")):
        meta, body = read_front_matter(path)
        if meta is None:
            continue
        is_link = meta.get("type") == "link"
        for key in REQUIRED_LINK if is_link else REQUIRED:
            if meta.get(key) in (None, "", []):
                errors.append(f"{path.name}: missing '{key}'")
        slug = meta.get("slug", "")
        if slug != path.stem:
            errors.append(f"{path.name}: slug '{slug}' must match the file name")
        if slug in RESERVED:
            errors.append(f"{path.name}: slug '{slug}' is reserved")
        for t in meta.get("topics") or []:
            if t not in site["topics"]:
                errors.append(f"{path.name}: unknown topic '{t}'")
        for v in meta.get("visits") or []:
            if v not in site["visits"]:
                errors.append(f"{path.name}: unknown visit '{v}'")
        md.reset()
        body_html = md.convert(body) if not is_link else ""
        if not is_link and "When to call your midwife" not in body:
            errors.append(f"{path.name}: needs a 'When to call your midwife' section")
        for word in sorted({w.lower() for w in FORBIDDEN_WORDS.findall(body + str(meta))}):
            errors.append(f"{path.name}: uses the word '{word}' (see CLAUDE.md)")
        # Other publishers' pages, shown as link cards before "When to call your midwife"
        links = meta.get("links") or []
        for i, link in enumerate(links):
            for key in ("title", "publisher", "url", "note"):
                if not link.get(key):
                    errors.append(f"{path.name}: link {i + 1} is missing '{key}'")
        if links and not is_link:
            cards = [dict(link, is_link=True, summary=link.get("note", "")) for link in links]
            block = f'<section class="learn-more"><h2>{esc(strings["learn_more"])}</h2>{card_list(cards, strings)}</section>'
            body_html, n = re.subn(r"(?=<h2[^>]*>When to call your midwife</h2>)", lambda m: block, body_html, count=1)
            if not n:
                body_html += block
        if not meta.get("last_reviewed"):
            warnings.append(f"{path.name}: not yet reviewed")
        meta["is_link"] = is_link
        meta["body_html"] = body_html
        meta["text"] = re.sub(r"<[^>]+>", " ", body_html)
        handouts.append(meta)
    return handouts


def page(tpl, strings, version, title, description, content):
    js_strings = {k: strings[k] for k in ("search_no_results",)}
    return tpl.substitute(
        lang=strings["lang"],
        dir=strings["dir"],
        page_title=esc(title),
        description=esc(description),
        site_name=esc(strings["site_name"]),
        site_tagline=esc(strings["site_tagline"]),
        nav_search=esc(strings["nav_search"]),
        nav_about=esc(strings["nav_about"]),
        skip_link=esc(strings["skip_link"]),
        disclaimer_html=strings["disclaimer_html"],
        js_strings=json.dumps(js_strings).replace("</", "<\\/"),
        version=version,
        content=content,
    )


def card(h, strings):
    if h["is_link"]:
        return (
            f'<li class="card card-link"><a href="{esc(h["url"])}" rel="noopener">'
            f'<span class="card-title">{esc(h["title"])}</span>'
            f'<span class="card-meta">{esc(strings["link_from"])} {esc(h["publisher"])}'
            f' <span class="visually-hidden">({esc(strings["link_external"])})</span>'
            f'<span aria-hidden="true"> ↗</span></span>'
            f'<span class="card-summary">{esc(h["summary"])}</span></a></li>'
        )
    return (
        f'<li class="card"><a href="/{esc(h["slug"])}/">'
        f'<span class="card-title">{esc(h["title"])}</span>'
        f'<span class="card-summary">{esc(h["summary"])}</span></a></li>'
    )


def card_list(items, strings):
    return '<ul class="cards">' + "".join(card(h, strings) for h in items) + "</ul>"


def write(rel, content):
    path = OUT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main():
    strings = json.loads((ROOT / "strings" / f"{LANG}.json").read_text(encoding="utf-8"))
    site = yaml.safe_load((ROOT / "data" / "site.yml").read_text(encoding="utf-8"))
    tpl = Template((ROOT / "templates" / "base.html").read_text(encoding="utf-8"))
    handouts = load_handouts(strings, site)
    plain_pages = load_pages()

    slugs = [h["slug"] for h in handouts]
    for s in {s for s in slugs if slugs.count(s) > 1}:
        errors.append(f"slug '{s}' is used twice")
    if errors:
        print("Build failed:", *errors, sep="\n  ", file=sys.stderr)
        sys.exit(1)

    # The version changes whenever any source file changes, so the service
    # worker drops its old cache on every content change.
    h = hashlib.sha256()
    for p in sorted(ROOT.glob("**/*")):
        if p.is_file() and not any(part in {".git", "_site", ".venv", "__pycache__"} for part in p.parts):
            h.update(str(p.relative_to(ROOT)).encode())
            h.update(p.read_bytes())
    version = h.hexdigest()[:12]

    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "static", OUT / "static")
    pages = ["/"]

    def by(kind, key):
        # Practice handouts first, then other publishers' link cards
        matches = [h for h in handouts if key in (h.get(kind) or [])]
        return sorted(matches, key=lambda h: (h["is_link"], h["title"].lower()))

    # Handout pages
    for h in handouts:
        if h["is_link"]:
            continue
        reviewed = (
            f'{esc(strings["last_reviewed"])}: <time datetime="{esc(h["last_reviewed"])}">{esc(h["last_reviewed"])}</time>'
            if h.get("last_reviewed")
            else f'<span class="draft">{esc(strings["not_reviewed"])}</span>'
        )
        content = (
            f'<article class="handout"><h1>{esc(h["title"])}</h1>'
            f'<p class="reviewed">{reviewed}</p>{h["body_html"]}</article>'
        )
        write(f'{h["slug"]}/index.html', page(tpl, strings, version, h["title"], h["summary"], content))
        pages.append(f'/{h["slug"]}/')

    # Plain pages (About)
    for p in plain_pages:
        content = f'<article class="handout"><h1>{esc(p["title"])}</h1>{p["body_html"]}</article>'
        write(f'{p["slug"]}/index.html', page(tpl, strings, version, p["title"], p["summary"], content))
        pages.append(f'/{p["slug"]}/')

    # Visit and topic pages (only those with handouts), and the home lists
    home_lists = {}
    for kind, heading_key in (("visits", "visit_heading"), ("topics", "topic_heading")):
        label_key = kind[:-1]
        items = []
        for key in site[kind]:
            matches = by(kind, key)
            if not matches:
                continue
            label = strings[label_key][key]
            content = (
                f'<h1>{esc(label)}</h1><h2 class="subhead">{esc(strings[heading_key])}</h2>'
                + card_list(matches, strings)
            )
            write(f"{label_key}/{key}/index.html", page(tpl, strings, version, label, label, content))
            pages.append(f"/{label_key}/{key}/")
            items.append(f'<li><a class="nav-row" href="/{label_key}/{key}/">{esc(label)}</a></li>')
        home_lists[label_key] = '<ul class="nav-list">' + "".join(items) + "</ul>"

    # When to call: every handout's "When to call your midwife" section, by stage
    stage_of = {v: stage for stage, visits in site["stages"].items() for v in visits}
    visit_order = {v: i for i, v in enumerate(site["visits"])}
    groups = {stage: [] for stage in list(site["stages"]) + ["anytime"]}
    for h in handouts:
        if h["is_link"]:
            continue
        m = re.search(r"<h2[^>]*>When to call your midwife</h2>(.*?)(?=<h2|\Z)", h["body_html"], re.S)
        if not m:
            errors.append(f'{h["slug"]}: "When to call your midwife" must be a level 2 heading (##)')
            continue
        visits = sorted(h.get("visits") or [], key=visit_order.get)
        stage = stage_of[visits[0]] if visits else "anytime"
        section = re.sub(r"<(/?)h3([^>]*)>", r"<\1h4\2>", m.group(1))  # sit under the handout's h3
        groups[stage].append((visit_order.get(visits[0], 999) if visits else 999, h, section))
    if errors:
        print("Build failed:", *errors, sep="\n  ", file=sys.stderr)
        sys.exit(1)
    content = (
        f'<h1>{esc(strings["when_title"])}</h1>'
        f'<p class="emergency-banner">{esc(strings["when_emergency"])}</p>'
        f'<p>{esc(strings["when_intro"])} <a href="/about/">{esc(strings["when_how_to_page"])}</a></p>'
    )
    for stage, items in groups.items():
        if not items:
            continue
        content += f'<section class="stage"><h2>{esc(strings["stage"][stage])}</h2>'
        for _, h, section in sorted(items, key=lambda x: (x[0], x[1]["title"].lower())):
            content += f'<h3><a href="/{esc(h["slug"])}/">{esc(h["title"])}</a></h3>{section}'
        content += "</section>"
    write("when-to-call/index.html", page(tpl, strings, version, strings["when_title"], strings["when_link_hint"], content))
    pages.append("/when-to-call/")

    # Home
    content = (
        f'<h1>{esc(strings["home_title"])}</h1>'
        f'<a class="when-link" href="/when-to-call/"><span class="card-title">{esc(strings["when_link"])}</span>'
        f'<span class="card-summary">{esc(strings["when_link_hint"])}</span></a>'
        f'<div class="view-toggle" role="group" aria-label="{esc(strings["view_label"])}" hidden>'
        f'<button type="button" data-view="visit" aria-pressed="true">{esc(strings["view_visit"])}</button>'
        f'<button type="button" data-view="topic" aria-pressed="false">{esc(strings["view_topic"])}</button></div>'
        f'<section data-panel="visit"><h2>{esc(strings["view_visit"])}</h2>{home_lists["visit"]}</section>'
        f'<section data-panel="topic"><h2>{esc(strings["view_topic"])}</h2>{home_lists["topic"]}</section>'
    )
    write("index.html", page(tpl, strings, version, strings["manifest_name"], strings["manifest_description"], content))

    # Search page and index
    content = (
        f'<h1>{esc(strings["search_title"])}</h1>'
        f'<form class="search" role="search" onsubmit="return false">'
        f'<label for="q">{esc(strings["search_label"])}</label>'
        f'<input id="q" type="search" autocomplete="off" placeholder="{esc(strings["search_placeholder"])}"></form>'
        f'<p id="search-status" role="status"></p><ul class="cards" id="results"></ul>'
        f'<noscript><p>{esc(strings["search_needs_js"])}</p></noscript>'
    )
    write("search/index.html", page(tpl, strings, version, strings["search_title"], strings["search_label"], content))
    pages.append("/search/")
    index = [
        {
            "title": h["title"],
            "summary": h["summary"],
            "url": h["url"] if h["is_link"] else f'/{h["slug"]}/',
            "publisher": h.get("publisher", ""),
            "text": " ".join(h["text"].split()),
        }
        for h in handouts
    ]
    write("search-index.json", json.dumps(index, ensure_ascii=False))

    # Manifest
    manifest = {
        "name": strings["manifest_name"],
        "short_name": strings["site_name"],
        "description": strings["manifest_description"],
        "lang": strings["lang"],
        "dir": strings["dir"],
        "start_url": "/",
        "scope": "/",
        "display": "standalone",
        "background_color": "#FFFFFF",
        "theme_color": "#006D77",
        "icons": [{"src": "/static/icon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any"}],
    }
    write("manifest.webmanifest", json.dumps(manifest, ensure_ascii=False, indent=2))

    # Service worker: precache every page and asset
    assets = [
        "/search-index.json",
        "/manifest.webmanifest",
        f"/static/css/site.css?v={version}",
        f"/static/js/app.js?v={version}",
        "/static/icon.svg",
    ] + sorted("/" + p.relative_to(OUT).as_posix() for p in (OUT / "static" / "fonts").glob("*.woff2"))
    sw = (ROOT / "templates" / "sw.js").read_text(encoding="utf-8")
    sw = sw.replace("__VERSION__", version).replace("__URLS__", json.dumps(pages + assets, indent=2))
    write("sw.js", sw)

    for w in warnings:
        print("note:", w)
    print(f"Built {len(pages)} pages into _site/ (version {version})")


if __name__ == "__main__":
    main()
