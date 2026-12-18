#!/usr/bin/env python3
"""Static site compiler for goldvalleyltd.github.io (Plan B, Phase 2).

Reads Markdown guides from content/guides/, renders them through templates/,
and generates: index.html, tools/index.html, guides/<slug>/index.html,
sitemap.xml, llms.txt. Run from the repo root:

    ~/workspace/tools/ghpages-venv/bin/python scripts/build.py

Requires: markdown, pyyaml (installed in ~/workspace/tools/ghpages-venv).
Generated HTML is committed to main; GitHub Pages serves the repo root.

Quality gates (build fails on violation):
- every guide must carry frontmatter: title, slug, description, date,
  tool (lab URL), tool_name
- no unconfirmed claims in guide bodies (3000 sqm, 20+ years, Disney FAMA,
  ISO 9001, NBCUniversal) and no forbidden material wording (8.9 g/cm3 for
  brass, "pure brass", "eco-friendly zinc alloy")
- outbound links to the main site must use https://www.goldvalleyltd.com/

Never touches google*.html (GSC verification) or robots.txt.
"""
import io
import re
import sys
from datetime import date
from pathlib import Path

import markdown
import yaml

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "guides"
TEMPLATES = ROOT / "templates"
SITE = "https://goldvalleyltd.github.io"
MAIN_SITE = "https://www.goldvalleyltd.com"

GSC_META = ('<meta name="google-site-verification" '
            'content="7lYSJzwFEwVVvmBxMrC_s2HmvsHmRAUf4DjqhZ7b164" />')

# Strings that must never appear in published guide copy (unconfirmed claims
# or forbidden material wording). Checked against the rendered page text.
FORBIDDEN = [
    "3000", "Disney", "FAMA", "ISO 9001", "NBCUniversal",
    "20+ years", "20 years", "8.9 g/cm", "pure brass",
    "eco-friendly zinc", "eco-friendly brass",
]

TOOLS = [
    {
        "name": "Challenge Coin & Medal Weight Lab",
        "url": SITE + "/medal-coin-weight-lab/",
        "tag": "Weight · Volume · DFM",
        "blurb": ("Estimate net metal weight, volume and DFM rating for "
                  "challenge coins and finisher medals from diameter, "
                  "thickness, relief and alloy — with a live 3D preview."),
    },
    {
        "name": "Wine Stopper Physics Lab",
        "url": SITE + "/winestopper-physics-lab/",
        "tag": "Balance · Bore Fit · Safety",
        "blurb": ("Check bore fit, centre of gravity, tip-over safety and "
                  "mass for metal wine stoppers — with a live 3D preview."),
    },
]


def slugify(text):
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9 _-]+", "", text)
    return re.sub(r"\s+", "-", text)


def css_version():
    """Short content hash of the stylesheet, for cache-busting.

    GitHub Pages' CDN can serve a stale style.css for minutes after a
    push while the HTML is already new — the page then renders without
    the new layout rules (caught 2026-11-16: sidebar stacked at the
    bottom). A hash query string makes every CSS change a new URL.
    """
    import hashlib
    data = io.open(ROOT / "assets" / "style.css", "rb").read()
    return hashlib.md5(data).hexdigest()[:8]


def load_template(name):
    return io.open(TEMPLATES / name, encoding="utf-8").read()


def render_template(tpl, **kw):
    from string import Template
    return Template(tpl).substitute(**kw)


def parse_guide(path):
    text = io.open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        sys.exit(f"ERROR: {path.name} has no YAML frontmatter block")
    meta = yaml.safe_load(m.group(1))
    body = m.group(2)
    for key in ("title", "slug", "description", "date"):
        if not meta.get(key):
            sys.exit(f"ERROR: {path.name} frontmatter missing '{key}'")
    # tool / tool_name are optional: a guide with no paired lab (e.g.
    # GH-006 salt spray) renders without the sidebar tool card instead
    # of pointing at an unrelated calculator.
    # Drop a leading H1 if it duplicates the frontmatter title. The body
    # usually starts with a blank line after the frontmatter block, so
    # allow leading whitespace (without it the strip silently misses and
    # the page ships a duplicate H1 — caught 2026-11-16).
    body = re.sub(r"^\s*# .+\n+", "", body, count=1)
    # Strip HTML comments (FACT-CHECK audit notes stay in the .md source,
    # never in the published page).
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    return meta, body


def build_toc(body):
    items = []
    for line in body.splitlines():
        if line.startswith("## "):
            heading = line[3:].strip()
            items.append((slugify(heading), heading))
    if not items:
        return ""
    links = "".join(
        f'<li><a href="#{slug}">{heading}</a></li>' for slug, heading in items)
    return f'<nav class="toc"><p>Contents</p><ul>{links}</ul></nav>'


def check_body(path, html):
    text = re.sub(r"<[^>]+>", " ", html)
    for bad in FORBIDDEN:
        if bad.lower() in text.lower():
            sys.exit(f"ERROR: forbidden string {bad!r} in {path.name}")
    for url in re.findall(r'href="(https?://[^"]+)"', html):
        if "goldvalleyltd.com" in url and not url.startswith(MAIN_SITE):
            sys.exit(f"ERROR: main-site link must use {MAIN_SITE}: {url}")


def json_ld_article(meta, url):
    return ('{"@context":"https://schema.org","@type":"TechArticle",'
            f'"headline":{json_str(meta["title"])},'
            f'"description":{json_str(meta["description"])},'
            f'"datePublished":"{meta["date"]}","author":{{"@type":'
            '"Organization","name":"GoldValley Ltd"},"publisher":{"@type":'
            '"Organization","name":"GoldValley Ltd"},'
            f'"mainEntityOfPage":"{url}"}}')


def json_str(s):
    import json
    return json.dumps(str(s))


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    io.open(path, "w", encoding="utf-8").write(content)
    print(f"wrote {path.relative_to(ROOT)}")


def read_time_minutes(body):
    words = len(re.sub(r"[#>*`_|\[\]()]", " ", body).split())
    return max(1, round(words / 200))


def guide_row(meta, url):
    topic = meta.get("topic", "Engineering")
    mins = meta["_read_mins"]
    return (
        f'<a class="guide-row" href="{url}">'
        f'<h2>{meta["title"]}</h2>'
        f'<p>{meta["description"]}</p>'
        f'<span class="guide-meta"><span class="topic">{topic}</span> '
        f'{meta["date"]} · {mins} min read</span></a>'
    )


def tool_card(t):
    return (
        f'<a class="tool-card" href="{t["url"]}">'
        f'<span class="tool-badge">Interactive tool · Live 3D</span>'
        f'<h2>{t["name"]}</h2>'
        f'<p class="tool-tag">{t["tag"]}</p>'
        f'<p>{t["blurb"]}</p>'
        f'<span class="tool-launch">Open the lab →</span></a>'
    )


def llms_txt(guides):
    """llms.txt (llmstxt.org): machine-readable index of the site's content
    for LLM crawlers. Regenerated on every build from the same TOOLS list
    and guide frontmatter as the rest of the site, so it never goes stale
    when a new guide lands. Keep the summary free of unconfirmed claims
    (same discipline as guide bodies)."""
    lines = [
        "# GoldValley Engineering Lab",
        "",
        "> Free interactive DFM tools and engineering whitepapers for custom "
        "metal products — challenge coins, finisher medals and wine stoppers "
        "— from GoldValley Ltd, a custom metal products manufacturer.",
        "> The tools compute weight, volume, balance and fit from real "
        "dimensions and alloy densities; the guides explain the engineering "
        "behind the numbers. Main site: https://www.goldvalleyltd.com/",
        "",
        "## Interactive Tools",
        "",
    ]
    for t in TOOLS:
        lines.append(f"- [{t['name']}]({t['url']}): {t['blurb']}")
    lines += ["", "## Engineering Guides", ""]
    for m, url in guides:
        lines.append(f"- [{m['title']}]({url}): {m['description']}")
    lines += [
        "",
        "## Optional",
        "",
        f"- [All guides]({SITE}/guides/): index of every engineering guide.",
        f"- [All tools]({SITE}/tools/): index of every interactive tool.",
        f"- [Sitemap]({SITE}/sitemap.xml): machine-readable list of all pages.",
    ]
    return "\n".join(lines) + "\n"


def main():
    base = load_template("base.html")
    guide_tpl = load_template("guide.html")
    home_tpl = load_template("home.html")
    tools_tpl = load_template("tools.html")
    guides_tpl = load_template("guides.html")

    guides = []
    for path in sorted(CONTENT.glob("*.md")):
        meta, body = parse_guide(path)
        meta["_read_mins"] = read_time_minutes(body)
        html = markdown.markdown(
            body, extensions=["extra", "toc", "sane_lists"],
            extension_configs={"toc": {"toc_depth": "2-3"}})
        check_body(path, html)
        url = f"{SITE}/guides/{meta['slug']}/"
        sidebar_tool = ""
        if meta.get("tool") and meta.get("tool_name"):
            sidebar_tool = (
                '<div class="sidebar-tool">\n'
                "      <p><strong>Try it live</strong></p>\n"
                f'      <p><a href="{meta["tool"]}">{meta["tool_name"]}</a></p>\n'
                "      <p>The interactive calculator behind this guide.</p>\n"
                "    </div>"
            )
        # Optional hero image (frontmatter image: assets/guides/<slug>.webp,
        # image_alt: ...). One image per guide since 2026-12-18; older
        # guides without the field render without one.
        hero_image = ""
        og_image = ""
        if meta.get("image"):
            img_path = ROOT / meta["image"]
            if not img_path.exists():
                sys.exit(f"ERROR: {path.name} image not found: {meta['image']}")
            alt = meta.get("image_alt") or meta["title"]
            hero_image = (f'<img class="hero-image" src="/{meta["image"]}" '
                          f'alt="{alt}" loading="eager">')
            og_image = (f'<meta property="og:image" '
                        f'content="{SITE}/{meta["image"]}">')
        page = render_template(
            guide_tpl,
            title=meta["title"],
            date=str(meta["date"]),
            read_mins=meta["_read_mins"],
            description=meta["description"],
            toc=build_toc(body),
            sidebar_tool=sidebar_tool,
            content=html,
            guide_url=url,
            hero_image=hero_image,
        )
        full = render_template(
            base, title=meta["title"], description=meta["description"],
            canonical=url, og_type="article", body=page, wrap_class="wide",
            json_ld=json_ld_article(meta, url), gsc_meta=GSC_META, css_version=css_version(),
            og_image=og_image,
        )
        write(ROOT / "guides" / meta["slug"] / "index.html", full)
        guides.append((meta, url))

    guides.sort(key=lambda g: str(g[0]["date"]), reverse=True)
    rows = "".join(guide_row(m, url) for m, url in guides)
    latest_rows = "".join(guide_row(m, url) for m, url in guides[:10])
    tool_cards = "".join(tool_card(t) for t in TOOLS)

    home_body = render_template(home_tpl, tool_cards=tool_cards,
                                guide_rows=latest_rows,
                                guide_count=len(guides))
    home = render_template(
        base, title="GoldValley Engineering Lab — Interactive DFM Tools "
                   "for Custom Metal Products",
        description=("Free interactive engineering tools and whitepapers "
                     "from GoldValley: challenge coin and medal weight "
                     "estimation, wine stopper physics, and DFM guides."),
        canonical=SITE + "/", og_type="website", body=home_body,
        wrap_class="wide",
        json_ld=('{"@context":"https://schema.org","@type":"WebSite",'
                 '"name":"GoldValley Engineering Lab",'
                 f'"url":"{SITE}/"}}'),
        gsc_meta=GSC_META, css_version=css_version(), og_image="")
    write(ROOT / "index.html", home)

    tools_body = render_template(tools_tpl, tool_cards=tool_cards)
    tools = render_template(
        base, title="Interactive Tools — GoldValley Engineering Lab",
        description=("Free interactive DFM tools: challenge coin and medal "
                     "weight lab, wine stopper physics lab."),
        canonical=SITE + "/tools/", og_type="website", body=tools_body,
        wrap_class="wide",
        json_ld=('{"@context":"https://schema.org","@type":"WebPage",'
                 '"name":"Interactive Tools — GoldValley Engineering Lab",'
                 f'"url":"{SITE}/tools/"}}'),
        gsc_meta=GSC_META, css_version=css_version(), og_image="")
    write(ROOT / "tools" / "index.html", tools)

    guides_body = render_template(guides_tpl, guide_rows=rows,
                                  guide_count=len(guides))
    guides_page = render_template(
        base, title="Engineering Guides — GoldValley Engineering Lab",
        description=("DFM whitepapers from GoldValley: alloy selection, "
                     "centre-of-gravity modelling, and manufacturing "
                     "guides for custom metal products."),
        canonical=SITE + "/guides/", og_type="website", body=guides_body,
        wrap_class="wide",
        json_ld=('{"@context":"https://schema.org","@type":"WebPage",'
                 '"name":"Engineering Guides — GoldValley Engineering Lab",'
                 f'"url":"{SITE}/guides/"}}'),
        gsc_meta=GSC_META, css_version=css_version(), og_image="")
    write(ROOT / "guides" / "index.html", guides_page)

    today = date.today().isoformat()
    urls = [(SITE + "/", today, "1.0"),
            (SITE + "/tools/", today, "0.8"),
            (SITE + "/guides/", today, "0.8")]
    for t in TOOLS:
        urls.append((t["url"], today, "0.8"))
    for m, url in guides:
        urls.append((url, str(m["date"]), "0.8"))
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, lastmod, prio in urls:
        sm.append(f"  <url><loc>{loc}</loc><lastmod>{lastmod}</lastmod>"
                  f"<priority>{prio}</priority></url>")
    sm.append("</urlset>")
    write(ROOT / "sitemap.xml", "\n".join(sm) + "\n")
    write(ROOT / "llms.txt", llms_txt(guides))
    print(f"OK: {len(guides)} guide(s), sitemap has {len(urls)} URLs")


if __name__ == "__main__":
    main()
