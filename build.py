#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
"""Puts the website together in dist. README.md says how to use it."""

import argparse
import html
import json
import re
import shutil
import tomllib
from collections import defaultdict
from pathlib import Path

import markdown
from fontTools import subset
from PIL import Image

HERE = Path(__file__).resolve().parent
SITE = "https://github.com/perfect-sdr/perfect-sdr"
CODE = f"{SITE}/blob/main/"

# Pictures of docs/screens in the app's repository and the widths the page offers of each.
PICTURES = {
    "desktop-receive": (720, 1600, 2400),
    "desktop-satellites": (720, 1800),
    "desktop-sstv": (720, 1800),
    "desktop-logbook": (720, 1800),
    "ipad-listen": (720, 1800),
    "ipad-propagation": (720, 1376),
    "iphone-listen": (400, 800),
    "iphone-setting": (400, 800),
    "iphone-satellites": (400, 800),
    "android-tablet": (720, 1800),
    "android-listen": (400, 800),
    "android-satellites": (400, 800),
    "android-logbook": (400, 800),
}
# Widths of the pictures in src/pictures, which are only for this site.
OWN_WIDTHS = (720, 1800)
RELEASES = 3
# The parts of the site with a list of pages, as folders of src/pages. The number in a file's name is only for the order.
PARTS = {"features": "Features", "guides": "Guides"}


def shrink(picture, width):
    return picture.resize((width, round(picture.height * width / picture.width)), Image.Resampling.LANCZOS)


def pictures(app, out):
    for name, widths in PICTURES.items():
        with Image.open(app / f"docs/screens/{name}.png") as file:
            picture = file.convert("RGB")
        for width in widths:
            shrink(picture, width).save(out / f"{name}-{width}.webp", quality=84, method=6)
        if name == "desktop-receive":
            # For previews of the link in chats.
            shrink(picture, 1200).crop((0, 0, 1200, 630)).save(out / "card.jpg", quality=88)
    sizes = {}
    for path in sorted((HERE / "src/pictures").glob("*.webp")):
        with Image.open(path) as file:
            picture = file.convert("RGB")
        for width in OWN_WIDTHS:
            shrink(picture, min(width, picture.width)).save(out / f"{path.stem}-{width}.webp", quality=84, method=6)
        sizes[path.stem] = picture.size
    return sizes


def strip(out):
    """The spectrum and the waterfall at the top. Not cut out of a picture of the app, whose parts move with each new design."""
    with Image.open(HERE / "src/strip.webp") as file:
        picture = file.convert("RGB")
    picture.save(out / "strip-2314.webp", quality=84, method=6)
    shrink(picture, 1500).save(out / "strip-1500.webp", quality=84, method=6)


def news(app):
    """The newest versions in CHANGELOG.md that brought something new."""
    log = (app / "CHANGELOG.md").read_text(encoding="utf-8")
    parts = re.split(r"^## \[([\d.]+)\]\S* \(([\d-]+)\)$", log, flags=re.M)[1:]
    rows = []
    for version, date, body in zip(*[iter(parts)] * 3):
        sections = dict(re.findall(r"^### (.+?)\n(.*?)(?=^### |\Z)", body, flags=re.M | re.S))
        if "Features" not in sections:
            continue
        features = sections["Features"].replace("* **android:** ", "* Android: ")
        lines = re.findall(r"^\* (?:\*\*[^*]+:\*\* )?(.+?)(?: \(\[.*)?$", features, flags=re.M)
        items = "".join(f"<li>{html.escape(line[0].upper() + line[1:])}</li>" for line in lines)
        rows.append(f'<h3><a href="{SITE}/releases/tag/v{version}">{version}</a> <time>{date}</time></h3>\n<ul>{items}</ul>')
    return "\n".join(rows[:RELEASES])


def fonts(app, out):
    source = app / "apps/desktop/assets/fonts"
    for weight in ("Regular", "Bold"):
        subset.main([
            str(source / f"Roboto-{weight}.ttf"), "--unicodes=U+0020-007E,U+00A0-00FF,U+2013,U+2014,U+2018-201D,U+2022,U+2026",
            "--layout-features=kern,liga,tnum", "--flavor=woff2", f"--output-file={out / f'roboto-{weight.lower()}.woff2'}",
        ])
    shutil.copy(source / "LICENSE-Roboto.txt", out)


def text(app, path):
    """A Markdown file of the app as HTML. Links to other files of its repository lead to GitHub."""
    source = app / path
    page = markdown.markdown(source.read_text(encoding="utf-8"), extensions=["tables", "sane_lists"])

    def link(match):
        target = (source.parent / match[1]).resolve().relative_to(app).as_posix()
        return f'href="{CODE}{target}"'

    page = re.sub(r'href="(?![a-z]+:|#)([^"]+)"', link, page)
    return page.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")


def transceivers(app):
    """The transceivers the app knows, from the files it reads them from, so that a new one is here by itself."""
    folder = app / "crates/rig/src/radios"
    files = {path.stem: tomllib.loads(path.read_text(encoding="utf-8")) for path in folder.glob("*.toml")}

    def whole(stem):
        own = files[stem]
        base = whole(own["base"]) if "base" in own else {}
        both = base | {key: value for key, value in own.items() if key != "without"}
        both["family"] = own.get("family", False)
        for item in own.get("without", []):
            both.pop(item, None)
        return both

    makers = defaultdict(list)
    for stem in files:
        radio = whole(stem)
        # Families stand for models that are not in the list, and have a sentence of their own on the page.
        if radio["family"] or radio.get("protocol") == "nothing" or re.match("and other|.* and newer$", radio["name"]):
            continue
        marks = "".join(mark for key, mark in (("scope", "¹"), ("receiver", "²")) if radio.get(key))
        # "(tr)uSDX" and "and uSDX" are read one after the other in the app.
        makers[radio["maker"]].append((re.sub("^and ", f"{radio['maker']}, ", radio["name"]), marks))

    def order(radio):
        return [int(part) if part.isdigit() else part for part in re.split(r"(\d+)", radio[0])]

    rows = []
    for maker, radios in sorted(makers.items(), key=lambda entry: (-len(entry[1]), entry[0].lower())):
        names = ", ".join(f"<span>{html.escape(name)}{marks}</span>" for name, marks in sorted(radios, key=order))
        rows.append(f"<tr><th>{html.escape(maker)}</th><td>{names}</td></tr>")
    count = sum(name.count(",") + 1 for radios in makers.values() for name, _ in radios)
    return f"<table>\n<thead><tr><th>Maker</th><th>Models</th></tr></thead>\n<tbody>{''.join(rows)}</tbody>\n</table>", count


def tried(app):
    """What was used with the real thing and what is experimental, from the file the app shows it from."""
    return tomllib.loads((app / "apps/desktop/assets/tried.toml").read_text(encoding="utf-8"))["feature"]


def tried_table(features, proven):
    rows, group = [], ""
    for feature in features:
        if feature["proven"] != proven:
            continue
        if feature["group"] != group:
            group = feature["group"]
            rows.append(f'<tr><th colspan="2" class="group">{html.escape(group)}</th></tr>')
        name = html.escape(feature["name"])
        if "page" in feature:
            name = f'<a href="{feature["page"]}.html">{name}</a>'
        rows.append(f'<tr><th>{name}</th><td>{html.escape(feature["about"])}</td></tr>')
    return f'<div class="tried">\n<table>\n<tbody>{"".join(rows)}</tbody>\n</table>\n</div>'


def caution(features, address, root):
    """The tape on top of a page about something experimental."""
    lines = [f for f in features if not f["proven"] and f.get("page") == address.removesuffix(".html")]
    if not lines:
        return ""
    lines = "".join(f'<li>{html.escape(f["name"])}: {html.escape(f["about"])}</li>' for f in lines)
    return f'<div class="caution"><div class="tape"></div><p><a href="{root}tested.html#experimental">Experimental</a></p><ul>{lines}</ul></div>\n'


def marked(index, features):
    """The start page with a mark behind each link to a page that is experimental as a whole."""
    def mark(match):
        states = [f["proven"] for f in features if f.get("page") == match[1]]
        whole = states and not any(states)
        return match[0] + (' <a class="mark" href="tested.html#experimental">Experimental</a>' if whole else "")

    return re.sub(r'(?<=<li>)<a href="(features/[^"]+)\.html">.*?</a>', mark, index)


def read_pages():
    """The texts in src/pages: a few lines "name: value" at the top, then Markdown."""
    pages = []
    for path in sorted((HERE / "src/pages").rglob("*.md")):
        head, body = path.read_text(encoding="utf-8").split("\n\n", 1)
        page = dict(line.split(": ", 1) for line in head.splitlines())
        part = path.parent.name if path.parent.name in PARTS else ""
        name = re.sub(r"^\d+-", "", path.stem)
        pages.append(page | {"part": part, "body": body, "address": f"{part}/{name}.html" if part else f"{name}.html"})
    return pages


def figure(sizes, root):
    def draw(match):
        caption, name = match.groups()
        width, height = sizes[name]
        shown = html.escape(caption)
        large = min(OWN_WIDTHS[-1], width)
        small = min(OWN_WIDTHS[0], width)
        # Taken at twice the size: a small dialog is not blown up to the width of the page.
        limit = f' style="max-width: {width // 2}px"' if width < 2 * 780 else ""
        return (
            f'<figure class="wide"{limit}><a href="{root}assets/{name}-1800.webp"><img loading="lazy" src="{root}assets/{name}-720.webp" '
            f'srcset="{root}assets/{name}-720.webp {small}w, {root}assets/{name}-1800.webp {large}w" '
            f'sizes="(max-width: 860px) 100vw, {min(780, width // 2)}px" '
            f'width="{small}" height="{round(height * small / width)}" alt="{shown}"></a><figcaption>{shown}</figcaption></figure>'
        )

    return draw


def write_pages(options, sizes):
    """Everything in src/pages, each page with the list of its part at the side."""
    pages = read_pages()
    frame = (HERE / "src/page.html").read_text(encoding="utf-8")
    table, count = transceivers(options.app)
    features = tried(options.app)
    for page in pages:
        root = "../" if page["part"] else ""

        def listed(part):
            return [other for other in pages if other["part"] == part]

        def index(match):
            rows = (f'<li><a href="{root}{o["address"]}">{html.escape(o["title"])}</a><br>{html.escape(o["about"])}</li>' for o in listed(match[1]))
            return f'<ul class="index">{"".join(rows)}</ul>'

        body = page["body"].replace("{transceivers}", table).replace("{count}", str(count // 10 * 10))
        body = body.replace("{tested}", tried_table(features, True)).replace("{experimental}", tried_table(features, False))
        body = re.sub(r"^!\[(.+?)\]\((.+?)\)$", figure(sizes, root), body, flags=re.M)
        body = re.sub(r"^\{pages (\w+)\}$", index, body, flags=re.M)
        reader = markdown.Markdown(extensions=["tables", "sane_lists", "toc", "attr_list", "fenced_code"])
        body = f"<h1>{html.escape(page['title'])}</h1>\n{caution(features, page['address'], root)}{reader.convert(body)}"
        body = body.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")

        # The list at the side: the pages of the same part, or what is on this page.
        part = page["part"] or (page["address"].removesuffix(".html") if page["address"].removesuffix(".html") in PARTS else "")
        if part:
            here = page["address"]
            rows = "".join(
                f'<li><a href="{root}{o["address"]}"{" aria-current=page" if o["address"] == here else ""}>{html.escape(o.get("short", o["title"]))}</a></li>'
                for o in listed(part)
            )
            side = f'<h2><a href="{root}{part}.html">{PARTS[part]}</a></h2><ul>{rows}</ul>'
        else:
            rows = "".join(f'<li><a href="#{token["id"]}">{token["name"]}</a></li>' for token in reader.toc_tokens)
            side = f"<h2>On this page</h2><ul>{rows}</ul>"

        values = {
            "title": html.escape(page["title"]), "about": html.escape(page["about"], quote=True), "root": root, "side": side,
            "data": questions(body) if page["address"] == "questions.html" else "", "text": body,
        }
        out = options.out / page["address"]
        out.parent.mkdir(exist_ok=True)
        out.write_text(re.sub(r"\{(title|about|root|side|data|text)\}", lambda match: values[match[1]], frame), encoding="utf-8")
    return [page["address"] for page in pages]


def questions(body):
    """The questions and answers once more, in the form search engines read."""
    pairs = re.findall(r"<h3[^>]*>(.*?)</h3>\n(.*?)(?=<h[23]|\Z)", body, flags=re.S)
    plain = [(html.unescape(re.sub(r"<[^>]+>", "", q)), html.unescape(re.sub(r"<[^>]+>", "", a)).strip()) for q, a in pairs]
    data = {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in plain],
    }
    return f'<script type="application/ld+json">{json.dumps(data).replace("</", "<\\/")}</script>'


def check(out):
    """Stops the build if a link or a picture leads nowhere."""
    wrong = []
    for path in out.rglob("*.html"):
        for target in re.findall(r'(?:href|src)="([^"]+)"', path.read_text(encoding="utf-8")):
            if re.match(r"[a-z]+:", target):
                continue
            name, _, place = target.partition("#")
            file = (path.parent / name) if name else path
            file = file / "index.html" if file.is_dir() else file
            if not file.is_file() or place and f'id="{place}"' not in file.read_text(encoding="utf-8"):
                wrong.append(f"{path.relative_to(out)}: {target}")
    if wrong:
        raise SystemExit("These lead nowhere:\n" + "\n".join(wrong))


def main():
    options = argparse.ArgumentParser(description=__doc__)
    options.add_argument("--app", type=Path, default=HERE / "../perfect-sdr", help="folder with the repository of the app")
    options.add_argument("--address", default="", help="where the site will be, ending in /")
    options.add_argument("--out", type=Path, default=HERE / "dist")
    options = options.parse_args()
    options.app = options.app.resolve()
    if options.address and not options.address.endswith("/"):
        options.address += "/"

    out = options.out
    shutil.rmtree(out, ignore_errors=True)
    (out / "assets").mkdir(parents=True)
    sizes = pictures(options.app, out / "assets")
    strip(out / "assets")
    fonts(options.app, out / "assets")
    shutil.copy(options.app / "apps/desktop/assets/icon/perfect-sdr-small.svg", out / "assets/icon.svg")
    for name in ("style.css", "site.js"):
        shutil.copy(HERE / "src" / name, out / "assets")

    index = (HERE / "src/index.html").read_text(encoding="utf-8")
    index = index.replace("{address}", options.address).replace("{versions}", str(RELEASES)).replace("{news}", news(options.app))
    index = index.replace("{transceivers}", str(transceivers(options.app)[1] // 10 * 10))
    index = marked(index, tried(options.app))
    (out / "index.html").write_text(index, encoding="utf-8")
    written = write_pages(options, sizes)
    page = (HERE / "src/page.html").read_text(encoding="utf-8")
    values = {"title": "Privacy policy", "about": "What Perfect SDR stores and what it loads.", "root": "", "side": "", "data": "", "text": text(options.app, "docs/privacy.md")}
    (out / "privacy.html").write_text(re.sub(r"\{(\w+)\}", lambda match: values.get(match[1], match[0]), page), encoding="utf-8")
    if options.address:
        entries = "".join(f"<url><loc>{options.address}{name}</loc></url>" for name in ["", *written, "privacy.html"])
        (out / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{entries}</urlset>\n', encoding="utf-8")
    check(out)
    print(f"{out}: {sum(f.stat().st_size for f in out.rglob('*') if f.is_file()) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
