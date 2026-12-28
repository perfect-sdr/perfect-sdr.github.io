# perfect-sdr.github.io

The website of [Perfect SDR](https://github.com/perfect-sdr/perfect-sdr): what the app can do, which radios it supports, guides, questions, and its privacy policy.
No framework and no trackers. The only thing the pages load from elsewhere is the list of versions of the app, which the first page asks GitHub for.

| File | Contents |
|---|---|
| `src/index.html`, `src/style.css`, `src/site.js` | The first page |
| `src/pages` | All other pages, in Markdown. The number in front of a name gives the order, the lines at the top the title and the description |
| `src/pictures` | Pictures of the app for these pages |
| `src/strip.webp` | The spectrum and the waterfall at the top, cut out of a picture of the app |
| `src/page.html` | The frame around all pages except the first |
| `build.py` | Puts the site together in `dist` |

What the app's repository already has is not copied into this one. The build takes the pictures from its `docs/screens`, the privacy
policy from `docs/privacy.md`, the news from `CHANGELOG.md`, and the font and the icon from `apps/desktop/assets`.

The list of transceivers on the page Radios is made from `crates/rig/src/radios` of the app, so a new model there is on the site with
the next build. The build stops when a link or a picture leads nowhere.

## Pages

A new page in `src/pages/features` or `src/pages/guides` is in the lists by itself. Names of buttons and settings are bold and have to be
the words the app shows. When a screen of the app changes, its page and its picture change with it.

Pictures show the app with sample signals, the callsign N0CALL, the locator IO91 and made-up callsigns that begin with Q. A picture is a
WebP file, taken at twice the size, and goes into a page as `![What it shows](name-of-the-file)`.

## Try it

With the repository of the app in the folder beside this one:

```bash
pip install -r requirements.txt
python3 build.py
python3 -m http.server -d dist
```

`--app` names another folder for it.

## Publish

Every push to `main` builds and publishes the site. New versions of the app are there at once, with their downloads and
news, because the page asks GitHub for them. Everything else from the app's repository, such as pictures and the privacy policy,
arrives by itself with a build every few hours: it is set to every hour, but GitHub skips most of them. To have them at once: Actions, Website, Run workflow. The source under Settings, Pages has to be GitHub Actions.

What is tested and what is experimental comes from `apps/desktop/assets/tried.toml` of the app: the page `tested.html`, the tape on the
pages of the features and the marks on the start page. Change it there, and both the app and the site follow.
