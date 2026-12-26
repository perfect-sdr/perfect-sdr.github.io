#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
"""Puts the website together in dist. README.md says how to use it."""

import argparse
import html
import re
import shutil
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
RELEASES = 3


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
    pictures(options.app, out / "assets")
    strip(out / "assets")
    fonts(options.app, out / "assets")
    shutil.copy(options.app / "apps/desktop/assets/icon/perfect-sdr-small.svg", out / "assets/icon.svg")
    for name in ("style.css", "site.js"):
        shutil.copy(HERE / "src" / name, out / "assets")

    index = (HERE / "src/index.html").read_text(encoding="utf-8")
    index = index.replace("{address}", options.address).replace("{versions}", str(RELEASES)).replace("{news}", news(options.app))
    (out / "index.html").write_text(index, encoding="utf-8")
    page = (HERE / "src/page.html").read_text(encoding="utf-8")
    page = page.replace("{title}", "Privacy policy").replace("{text}", text(options.app, "docs/privacy.md"))
    (out / "privacy.html").write_text(page, encoding="utf-8")
    print(f"{out}: {sum(f.stat().st_size for f in out.rglob('*') if f.is_file()) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
