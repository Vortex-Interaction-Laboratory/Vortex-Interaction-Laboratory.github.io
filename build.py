#!/usr/bin/env python3
"""Build the VOILAb website.

Reads the Markdown pages in content/, wraps them in templates/base.html and
writes the finished site to docs/ (the folder GitHub Pages publishes).
Needs only Python 3, which every Mac already has:

    python3 build.py            # build the site into docs/
    python3 build.py --serve    # build, then preview at http://localhost:8000

See README.md for how to write pages.
"""
import html
import json
import os
import re
import shutil
import sys
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(ROOT, "content")
OUT = os.path.join(ROOT, "docs")
SITE = json.load(open(os.path.join(ROOT, "site.json"), encoding="utf-8"))
BASE = SITE.get("base_url", "/").rstrip("/") + "/"


# --------------------------------------------------------------------------
# Reading pages
# --------------------------------------------------------------------------

def read_page(path):
    """Return (front matter dict, Markdown body) for one content file."""
    text = open(path, encoding="utf-8").read()
    meta = {}
    if text.startswith("---"):
        _, head, text = text.split("---", 2)
        for line in head.strip().splitlines():
            if ":" in line and not line.lstrip().startswith("#"):
                key, value = line.split(":", 1)
                meta[key.strip()] = value.strip().strip('"')
    return meta, text.strip("\n")


def url_for(rel_path):
    """content/research/aerodynamics.md -> /research/aerodynamics/"""
    rel = rel_path[:-3].replace(os.sep, "/")
    if rel == "index":
        return "/"
    if rel.endswith("/index"):
        rel = rel[: -len("/index")]
    return "/" + rel + "/"


def link(url):
    """Prefix site-internal links with the base URL."""
    if url.startswith("/") and not url.startswith("//"):
        return BASE + url.lstrip("/")
    return url


# --------------------------------------------------------------------------
# Markdown (a small, predictable subset; see README.md)
# --------------------------------------------------------------------------

def inline(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(
        r"!\[([^\]]*)\]\(([^)\s]+)\)",
        lambda m: f'<img src="{link(m.group(2))}" alt="{m.group(1)}" loading="lazy">',
        text,
    )

    def a(m):
        label, url = m.group(1), m.group(2)
        ext = url.startswith("http") and "eng.ed.ac.uk/voilab" not in url
        attrs = ' rel="noopener"' if ext else ""
        return f'<a href="{link(url)}"{attrs}>{label}</a>'

    # The address may contain one level of brackets, e.g. old Pure links "...(uuid).html".
    text = re.sub(r"\[([^\]]+)\]\(((?:[^()\s]|\([^()\s]*\))+)\)", a, text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", text)
    return text


def slugify(text):
    text = re.sub(r"<[^>]+>", "", text).lower()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def markdown(md, ctx):
    lines = md.splitlines()
    out, para, i = [], [], 0

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s:
            flush()
        elif s.startswith("{{") and s.endswith("}}"):
            flush()
            out.append(component(s[2:-2].strip(), ctx))
        elif s.startswith("<"):
            flush()
            block = []
            while i < len(lines) and lines[i].strip():
                block.append(lines[i])
                i += 1
            raw = "\n".join(block)
            raw = re.sub(r'(href|src)="(/[^"/][^"]*|/)"', lambda m: f'{m.group(1)}="{link(m.group(2))}"', raw)
            raw = re.sub(r"url\('(/[^']*)'\)", lambda m: f"url('{link(m.group(1))}')", raw)
            out.append(raw)
            continue
        elif re.match(r"#{1,4} ", s):
            flush()
            level = len(s.split(" ")[0])
            title = inline(s[level + 1:])
            out.append(f'<h{level} id="{slugify(title)}">{title}</h{level}>')
        elif s.startswith("> "):
            flush()
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip()[1:].strip())
                i += 1
            out.append("<blockquote><p>" + inline(" ".join(quote)) + "</p></blockquote>")
            continue
        elif re.match(r"(- |\d+\. )", s):
            flush()
            tag = "ul" if s.startswith("- ") else "ol"
            items = []
            while i < len(lines) and re.match(r"\s*(- |\d+\. )", lines[i]):
                items.append(re.sub(r"^\s*(- |\d+\. )", "", lines[i]))
                i += 1
                while i < len(lines) and lines[i].startswith("  ") and lines[i].strip():
                    items[-1] += " " + lines[i].strip()
                    i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(t)}</li>" for t in items) + f"</{tag}>")
            continue
        elif s == "---":
            flush()
            out.append("<hr>")
        else:
            para.append(s)
        i += 1
    flush()
    return "\n".join(out)


# --------------------------------------------------------------------------
# Components: {{name arguments}} on a line of its own
# --------------------------------------------------------------------------

def args_of(text):
    """Split 'abc "two words" x' into ['abc', 'two words', 'x']."""
    return [a or b for a, b in re.findall(r'"([^"]*)"|(\S+)', text)]


def video(vid, caption=""):
    cap = f"<figcaption>{inline(caption)}</figcaption>" if caption else ""
    title = re.search(r"\*\*(.+?)\*\*", caption)
    label = html.escape((title.group(1) if title else caption.replace("*", "")) or "video", quote=True)
    # A local copy (assets/images/video/<id>.jpg) is used when present, so the
    # thumbnail also shows where YouTube is blocked (e.g. mainland China).
    local = f"/assets/images/video/{vid}.jpg"
    thumb = link(local) if os.path.exists(os.path.join(ROOT, local.lstrip("/"))) else f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"
    return (
        f'<figure class="video"><button class="yt" data-id="{vid}" '
        f'aria-label="Play video: {label}" '
        f"style=\"background-image:url('{thumb}')\">"
        f'<span class="yt-play" aria-hidden="true"></span></button>{cap}</figure>'
    )


def figure(src, caption=""):
    cap = f"<figcaption>{inline(caption)}</figcaption>" if caption else ""
    alt = html.escape(re.sub(r"[\[\]*]|\(.*?\)", "", caption), quote=True)
    return f'<figure class="figure"><img src="{link(src)}" alt="{alt}" loading="lazy">{cap}</figure>'


def audio(src, caption=""):
    cap = f"<figcaption>{inline(caption)}</figcaption>" if caption else ""
    return f'<figure class="audio"><audio controls preload="none" src="{link(src)}"></audio>{cap}</figure>'


def card(page, cls="card"):
    m = page["meta"]
    img = m.get("image", "")
    pic = f'<div class="card-media"><img src="{link(img)}" alt="" loading="lazy"></div>' if img else ""
    eyebrow = f'<p class="eyebrow">{html.escape(m["eyebrow"])}</p>' if m.get("eyebrow") else ""
    return (
        f'<a class="{cls}" href="{link(page["url"])}">{pic}<div class="card-body">{eyebrow}'
        f'<h3>{html.escape(m["title"])}</h3><p>{inline(m.get("summary", ""))}</p>'
        f'<span class="more">Read more <span aria-hidden="true">→</span></span></div></a>'
    )


def person_card(page):
    m = page["meta"]
    photo = m.get("photo", "")
    pic = f'<img src="{link(photo)}" alt="Portrait of {html.escape(m["title"])}" loading="lazy">' if photo else ""
    return (
        f'<a class="person" href="{link(page["url"])}"><div class="person-photo">{pic}</div>'
        f'<h3>{html.escape(m["title"])}</h3><p>{html.escape(m.get("role", ""))}</p>'
        + (f'<p class="affiliation">{"<br>".join(html.escape(a.strip()) for a in m["affiliation"].split(";"))}</p>' if m.get("affiliation") else "")
        + "</a>"
    )


def component(text, ctx):
    name, *args = args_of(text)
    pages = ctx["pages"]
    if name == "video":
        return video(*args)
    if name == "figure":
        return figure(*args)
    if name == "audio":  # {{audio /assets/audio/file.mp3 "caption"}}
        return audio(*args)
    if name == "videos":  # a grid of videos: {{videos ID "caption" ID "caption" ...}}
        pairs = zip(args[0::2], args[1::2])
        return '<div class="video-grid">' + "".join(video(v, c) for v, c in pairs) + "</div>"
    if name == "cards":  # {{cards theme}} or {{cards project wide}}
        kind = args[0]
        chosen = sorted(
            (p for p in pages if p["meta"].get("kind") == kind),
            key=lambda p: int(p["meta"].get("order", 99)),
        )
        cls = "card card-wide" if "wide" in args else "card"
        grid = "card-grid card-grid-wide" if "wide" in args else "card-grid"
        return f'<div class="{grid}">' + "".join(card(p, cls) for p in chosen) + "</div>"
    if name == "people":  # {{people "PhD students"}}
        group = args[0]
        chosen = sorted(
            (p for p in pages if p["meta"].get("layout") == "person" and p["meta"].get("group") == group),
            key=lambda p: int(p["meta"].get("order", 99)),
        )
        return '<div class="people-grid">' + "".join(person_card(p) for p in chosen) + "</div>"
    if name == "news":  # {{news}} or {{news 3}}
        limit = int(args[0]) if args else None
        items = sorted(
            (p for p in pages if p["url"].startswith("/news/") and p["url"] != "/news/"),
            key=lambda p: p["meta"].get("date", ""),
            reverse=True,
        )[:limit]
        if not items:
            return '<p class="empty">News will appear here soon.</p>'
        rows = "".join(
            f'<li><time>{fmt_date(p["meta"].get("date", ""))}</time>'
            f'<a href="{link(p["url"])}">{html.escape(p["meta"]["title"])}</a>'
            f'<p>{inline(p["meta"].get("summary", ""))}</p></li>'
            for p in items
        )
        return f'<ul class="news-list">{rows}</ul>'
    if name == "toc":  # {{toc}}: links to every section (## heading) of the page
        return "<!--TOC-->"
    if name == "pubsearch":
        return (
            '<div class="pubsearch"><label for="pubq">Search publications</label>'
            '<input id="pubq" type="search" placeholder="Author, title, journal or year">'
            '<p class="pubcount" aria-live="polite"></p></div>'
        )
    raise SystemExit(f"Unknown component {{{{{name}}}}} in {ctx['page']['src']}")


def fmt_date(iso):
    try:
        return date.fromisoformat(iso).strftime("%-d %B %Y")
    except ValueError:
        return iso


# --------------------------------------------------------------------------
# Page assembly
# --------------------------------------------------------------------------

def nav_html(current_url):
    items = []
    for item in SITE["nav"]:
        active = current_url.startswith(item["url"]) and item["url"] != "/"
        cur = ' aria-current="page"' if active else ""
        items.append(f'<li><a href="{link(item["url"])}"{cur}>{html.escape(item["title"])}</a></li>')
    return "\n".join(items)


def header_block(page):
    m = page["meta"]
    if m.get("layout") == "home":
        return ""
    if m.get("layout") == "person":
        photo = m.get("photo", "")
        pic = f'<img src="{link(photo)}" alt="Portrait of {html.escape(m["title"])}">' if photo else ""
        email = m.get("email", "")
        mails = [e.strip() for e in email.split(";") if e.strip()]
        mail = ('<p class="emails">' + "".join(f'<a class="button" href="mailto:{e}">{e}</a>' for e in mails) + "</p>") if mails else ""
        return (
            f'<header class="page-head person-head"><div class="wrap person-head-grid">'
            f'<div class="person-head-photo">{pic}</div><div>'
            f'<p class="eyebrow"><a href="{link("/people/")}">People</a> · {html.escape(m.get("group", ""))}</p>'
            f'<h1>{html.escape(m["title"])}</h1><p class="lead">{html.escape(m.get("role", ""))}</p>'
            + (('<p class="affiliations">' + "".join(f'<span class="affiliation">{html.escape(a.strip())}</span>' for a in m["affiliation"].split(";")) + "</p>") if m.get("affiliation") else "")
            + f'{mail}'
            f"</div></div></header>"
        )
    eyebrow = ""
    if m.get("eyebrow"):
        parent = m.get("parent", "")
        label = html.escape(m["eyebrow"])
        eyebrow = f'<p class="eyebrow">' + (f'<a href="{link(parent)}">{label}</a>' if parent else label) + "</p>"
    lead = f'<p class="lead">{inline(m["lead"])}</p>' if m.get("lead") else ""
    banner = m.get("banner", "")
    if banner:
        return (
            f'<header class="page-head has-banner" style="--banner:url(\'{link(banner)}\')">'
            f'<div class="wrap">{eyebrow}<h1>{html.escape(m["title"])}</h1>{lead}</div></header>'
        )
    return f'<header class="page-head"><div class="wrap">{eyebrow}<h1>{html.escape(m["title"])}</h1>{lead}</div></header>'


def plain(text):
    """Markdown to plain text, for descriptions."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return re.sub(r"[*_`#>]|\{\{.*?\}\}|<[^>]+>", "", text).strip()


def person_description(page):
    m = page["meta"]
    first = next((plain(par) for par in page["body"].split("\n\n") if plain(par)), "")
    first = re.split(r"(?<!Prof)(?<!Dr)(?<!Mr)(?<!Ms)(?<!St)(?<=[a-z0-9)])\. (?=[A-Z])", first)[0].rstrip(".") + "." if first else ""
    affil = ", ".join(a.strip() for a in m.get("affiliation", "").split(";") if a.strip())
    if m.get("group", "").lower() == "group lead":
        text = f'{m["title"]} leads VOILAb, the Vortex Interaction Laboratory'
    else:
        text = f'{m["title"]}, {m.get("role", "researcher")} in VOILAb, the Vortex Interaction Laboratory'
    text += f" ({affil}). " if affil else ". "
    return (text + first).strip()


def absolute(path):
    if path.startswith("http"):
        return path
    return SITE.get("site_url", "").rstrip("/") + link(path)


def head_extra(page, title, description):
    """Open Graph tags, site verification codes and schema.org data for search engines."""
    m = page["meta"]
    url = SITE.get("site_url", "").rstrip("/") + page["url"]
    first_img = re.search(r"\{\{figure (\S+)|!\[[^\]]*\]\(([^)\s]+)", page["body"])
    image = (m.get("photo") or m.get("image") or m.get("banner")
             or (first_img and (first_img.group(1) or first_img.group(2)))
             or SITE.get("share_image", ""))
    esc = lambda v: html.escape(v, quote=True)
    tags = [
        f'<meta property="og:type" content="{"profile" if m.get("layout") == "person" else "website"}">',
        f'<meta property="og:url" content="{esc(url)}">',
        f'<meta property="og:site_name" content="{esc(SITE["title"])}">',
        '<meta property="og:locale" content="en_GB">',
        f'<meta name="twitter:card" content="{"summary" if m.get("photo") else "summary_large_image"}">',
    ]
    if image:
        tags.append(f'<meta property="og:image" content="{esc(absolute(image))}">')
    if page["url"] == "/404/":
        tags.append('<meta name="robots" content="noindex">')
    for name, code in SITE.get("verification", {}).items():
        if code:
            tags.append(f'<meta name="{esc(name)}" content="{esc(code)}">')

    org = {"@type": "ResearchOrganization", "@id": SITE.get("site_url", "").rstrip("/") + "/#org",
           "name": SITE["title"], "alternateName": "Vortex Interaction Laboratory",
           "url": SITE.get("site_url", "").rstrip("/") + "/"}
    data = None
    if page["url"] == "/":
        data = dict(org, description=SITE["description"],
                    keywords=SITE.get("keywords", ""), sameAs=SITE.get("same_as", []),
                    founder={"@type": "Person", "name": "Ignazio Maria Viola",
                             "url": absolute("/people/ignazio-maria-viola/")})
    elif m.get("layout") == "person":
        name = re.sub(r"^(Professor|Prof\.|Dr) ", "", m["title"])
        data = {"@type": "Person", "name": name, "url": url, "jobTitle": m.get("role", ""),
                "memberOf": {"@type": "ResearchOrganization", "@id": org["@id"], "name": SITE["title"]},
                "affiliation": [{"@type": "CollegeOrUniversity", "name": a.strip()}
                                for a in m.get("affiliation", "").split(";") if a.strip()]}
        if m.get("photo"):
            data["image"] = absolute(m["photo"])
        if m.get("same_as"):
            data["sameAs"] = [u.strip() for u in m["same_as"].split(";") if u.strip()]
    elif m.get("kind") in ("theme", "project") or page["url"] == "/research/":
        data = {"@type": "WebPage", "name": m["title"], "url": url, "description": description,
                "publisher": {"@id": org["@id"], "@type": "ResearchOrganization", "name": SITE["title"]}}
    if data:
        data = {"@context": "https://schema.org", **data}
        tags.append('<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>")
    return "\n".join(tags)


def render(page, pages, template):
    m = page["meta"]
    body = markdown(page["body"], {"pages": pages, "page": page})
    if "<!--TOC-->" in body:
        links = []
        for h in re.finditer(r'<h2 id="([^"]+)">(.*?)</h2>\s*(<ul>.*?</ul>)?', body, re.S):
            n = h.group(3).count("<li>") if h.group(3) else 0
            count = f" <span>{n}</span>" if n else ""
            links.append(f'<li><a href="#{h.group(1)}">{h.group(2)}{count}</a></li>')
        body = body.replace("<!--TOC-->", '<nav aria-label="Sections"><ul class="toc">' + "".join(links) + "</ul></nav>")
    if m.get("layout") == "home":
        main = body
    else:
        main = f'<div class="wrap"><article class="prose">{body}</article></div>'
    title = m["title"] if page["url"] == "/" else f'{m["title"]} | {SITE["title"]}'
    description = m.get("summary") or m.get("lead")
    if not description and m.get("layout") == "person":
        description = person_description(page)
    description = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", description or SITE["description"])
    values = {
        "title": html.escape(title),
        "description": html.escape(description, quote=True),
        "base": BASE,
        "nav": nav_html(page["url"]),
        "header": header_block(page),
        "main": main,
        "body_class": "page-" + (m.get("layout") or "page") + " " + m.get("class", ""),
        "year": str(date.today().year),
        "canonical": SITE.get("site_url", "").rstrip("/") + page["url"],
        "head_extra": head_extra(page, title, description),
    }
    out = template
    for key, value in values.items():
        out = out.replace("{{" + key + "}}", value)
    return out


def build():
    template = open(os.path.join(ROOT, "templates", "base.html"), encoding="utf-8").read()
    pages = []
    for folder, _, files in os.walk(CONTENT):
        for f in sorted(files):
            if f.endswith(".md"):
                src = os.path.join(folder, f)
                rel = os.path.relpath(src, CONTENT)
                meta, body = read_page(src)
                if meta.get("draft", "").lower() in ("yes", "true"):
                    continue
                pages.append({"src": rel, "url": url_for(rel), "meta": meta, "body": body})

    # Files are overwritten in place and folders are never deleted and
    # recreated: OneDrive treats that as a conflict and renames the folder
    # ("people 2"), which git would then publish as deleted pages.
    renamed = [d for d, subs, _ in os.walk(OUT) for x in subs if re.search(r" \d+$", x)]
    if renamed:
        sys.exit("OneDrive has renamed folders in docs/ (names ending in ' 2'). Rename them back, then rebuild.")
    os.makedirs(OUT, exist_ok=True)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"), dirs_exist_ok=True)
    static = os.path.join(ROOT, "static")
    if os.path.isdir(static):
        shutil.copytree(static, OUT, dirs_exist_ok=True)
    open(os.path.join(OUT, ".nojekyll"), "w").close()

    for page in pages:
        dest = os.path.join(OUT, page["url"].strip("/"), "index.html")
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, "w", encoding="utf-8").write(render(page, pages, template))

    not_found = {"src": "404", "url": "/404/", "meta": {"title": "Page not found", "lead": "Sorry, this page does not exist. It may have moved when the site was redesigned."},
                 "body": "Try the [home page](/), [research](/research/) or [people](/people/)."}
    open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(render(not_found, pages, template))

    site_url = SITE.get("site_url", "").rstrip("/")
    urls = "".join(
        f"<url><loc>{site_url}{p['url']}</loc><lastmod>"
        f"{date.fromtimestamp(os.path.getmtime(os.path.join(CONTENT, p['src']))).isoformat()}</lastmod></url>"
        for p in pages)
    open(os.path.join(OUT, "sitemap.xml"), "w").write(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>'
    )
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {site_url}/sitemap.xml\n")

    # Remove files left over from pages or images that no longer exist.
    keep = {os.path.join(OUT, ".nojekyll"), os.path.join(OUT, "404.html"),
            os.path.join(OUT, "sitemap.xml"), os.path.join(OUT, "robots.txt")}
    keep |= {os.path.join(OUT, p["url"].strip("/"), "index.html") for p in pages}
    for src_root in [os.path.join(ROOT, "assets")] + ([static] if os.path.isdir(static) else []):
        for d, _, files in os.walk(src_root):
            rel = os.path.relpath(d, ROOT if src_root.endswith("assets") else src_root)
            keep |= {os.path.normpath(os.path.join(OUT, rel, f)) for f in files}
    for d, _, files in os.walk(OUT):
        for f in files:
            path = os.path.normpath(os.path.join(d, f))
            if path not in keep and f != ".DS_Store":
                os.remove(path)
    print(f"Built {len(pages)} pages into docs/")


if __name__ == "__main__":
    build()
    if "--serve" in sys.argv:
        import functools
        import http.server

        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=OUT)
        print("Preview at http://localhost:8000  (press Ctrl+C to stop)")
        http.server.ThreadingHTTPServer(("127.0.0.1", 8000), handler).serve_forever()
