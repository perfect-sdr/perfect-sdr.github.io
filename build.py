#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
"""Puts the website together in dist. README.md says how to use it."""

import argparse
import re
import shutil
from pathlib import Path

import markdown
from fontTools import subset
from PIL import Image

HERE = Path(__file__).resolve().parent
CODE = "https://github.com/datcal/perfect-sdr/blob/main/"

# Pictures of docs/screens in the app's repository and the widths the page offers of each.
PICTURES = {
    "desktop-receive": (1000, 1600, 2400),
    "desktop-satellites": (900, 1800),
    "desktop-sstv": (900, 1800),
    "desktop-logbook": (900, 1800),
    "ipad-listen": (900, 1800),
    "iphone-listen": (400, 800),
    "iphone-setting": (400, 800),
    "iphone-satellites": (400, 800),
}


def pictures(app, out):
    for name, widths in PICTURES.items():
        with Image.open(app / f"docs/screens/{name}.png") as file:
            picture = file.convert("RGB")
        for width in widths:
            height = round(picture.height * width / picture.width)
            picture.resize((width, height), Image.Resampling.LANCZOS).save(out / f"{name}-{width}.webp", quality=84, method=6)
        if name == "desktop-receive":
            # For previews of the link in chats: 1200 x 630 from the top.
            card = picture.resize((1200, round(picture.height * 1200 / picture.width)), Image.Resampling.LANCZOS)
            card.crop((0, 0, 1200, 630)).save(out / "card.jpg", quality=88)


def fonts(app, out):
    source = app / "apps/desktop/assets/fonts"
    for weight in ("Regular", "Medium", "Bold"):
        subset.main([
            str(source / f"Roboto-{weight}.ttf"), "--unicodes=U+0020-007E,U+00A0-00FF,U+2013,U+2014,U+2018-201D,U+2022,U+2026",
            "--layout-features=kern,liga,tnum", "--flavor=woff2", f"--output-file={out / f'roboto-{weight.lower()}.woff2'}",
        ])
    shutil.copy(source / "LICENSE-Roboto.txt", out)


def text(app, path):
    """A Markdown file of the app as HTML. Links to other files of its repository lead to GitHub."""
    source = app / path
    html = markdown.markdown(source.read_text(encoding="utf-8"), extensions=["tables", "sane_lists"])

    def link(match):
        target = (source.parent / match[1]).resolve().relative_to(app).as_posix()
        return f'href="{CODE}{target}"'

    html = re.sub(r'href="(?![a-z]+:|#)([^"]+)"', link, html)
    return html.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")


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
    fonts(options.app, out / "assets")
    shutil.copy(options.app / "apps/desktop/assets/icon/perfect-sdr-small.svg", out / "assets/icon.svg")
    for name in ("style.css", "site.js"):
        shutil.copy(HERE / "src" / name, out / "assets")

    index = (HERE / "src/index.html").read_text(encoding="utf-8").replace("{address}", options.address)
    (out / "index.html").write_text(index, encoding="utf-8")
    page = (HERE / "src/page.html").read_text(encoding="utf-8")
    page = page.replace("{title}", "Privacy policy").replace("{text}", text(options.app, "docs/privacy.md"))
    (out / "privacy.html").write_text(page, encoding="utf-8")
    print(f"{out}: {sum(f.stat().st_size for f in out.rglob('*') if f.is_file()) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
