# perfect-sdr.github.io

The website of [Perfect SDR](https://github.com/perfect-sdr/perfect-sdr): one page about the app and its privacy policy. No framework
and no trackers. The only thing the page loads from elsewhere is the list of versions of the app, which it asks GitHub for.

| File | Contents |
|---|---|
| `src/index.html`, `src/style.css`, `src/site.js` | The page |
| `src/strip.webp` | The spectrum and the waterfall at the top, cut out of a picture of the app |
| `src/page.html` | The frame around texts that come from the app's repository |
| `build.py` | Puts the site together in `dist` |

What the app's repository already has is not copied into this one. The build takes the pictures from its `docs/screens`, the privacy
policy from `docs/privacy.md`, the news from `CHANGELOG.md`, and the font and the icon from `apps/desktop/assets`.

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
