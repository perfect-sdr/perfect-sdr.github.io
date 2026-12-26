// SPDX-License-Identifier: MPL-2.0
// Shows a new version as soon as it is on GitHub: leads the download links straight to its files and lists what is new.
// Without an answer from GitHub the links lead to the page of the newest version, and the news are those of the last build.
const element = (name, text, more) => Object.assign(document.createElement(name), { textContent: text }, more);

const version = (release) => release.tag_name.replace(/^v/, "");

// Reads the same text as news() in build.py, which GitHub has in the notes of each version.
function features(release) {
  const section = (release.body || "").replaceAll("\r", "").split(/^### /m).find((part) => part.startsWith("Features\n")) || "";
  const lines = section.replaceAll("* **android:** ", "* Android: ");
  return Array.from(lines.matchAll(/^\* (?:\*\*[^*]+:\*\* )?(.+?)(?: \(\[.*)?$/gm), ([, line]) => line[0].toUpperCase() + line.slice(1));
}

function showNews(releases) {
  const news = document.querySelector("#news");
  const parts = releases.filter((release) => features(release).length).slice(0, Number(news.dataset.versions)).flatMap((release) => {
    const title = element("h3", "");
    title.append(element("a", version(release), { href: release.html_url }), " ", element("time", release.published_at.slice(0, 10)));
    const list = element("ul", "");
    list.append(...features(release).map((line) => element("li", line)));
    return [title, list];
  });
  if (parts.length) news.replaceChildren(...parts);
}

fetch("https://api.github.com/repos/perfect-sdr/perfect-sdr/releases?per_page=20")
  .then((answer) => (answer.ok ? answer.json() : Promise.reject(answer.status)))
  .then((all) => {
    const releases = all.filter((release) => !release.draft && !release.prerelease);
    const [newest] = releases;
    if (!newest) return;
    for (const link of document.querySelectorAll("[data-file]")) {
      // Each system gets a new version as soon as its files are ready. Until then its links lead to the one before, and say so.
      const find = (release) => release.assets.find((asset) => asset.name.endsWith(link.dataset.file));
      const release = releases.find(find);
      if (!release) continue;
      link.href = find(release).browser_download_url;
      if (release !== newest) link.append(` (${version(release)})`);
    }
    document.querySelector("#version a").textContent = `${version(newest)}, ${newest.published_at.slice(0, 10)}`;
    showNews(releases);
  })
  .catch(() => {});
