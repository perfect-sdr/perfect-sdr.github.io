// SPDX-License-Identifier: MPL-2.0
// Leads the download links straight to the files. Without an answer from GitHub they lead to the page of the newest version.
fetch("https://api.github.com/repos/perfect-sdr/perfect-sdr/releases/latest")
  .then((answer) => (answer.ok ? answer.json() : Promise.reject(answer.status)))
  .then((release) => {
    for (const link of document.querySelectorAll("[data-file]")) {
      const file = release.assets.find((asset) => asset.name.endsWith(link.dataset.file));
      if (file) link.href = file.browser_download_url;
    }
    document.querySelector("#version a").textContent = `${release.tag_name.replace(/^v/, "")}, ${release.published_at.slice(0, 10)}`;
  })
  .catch(() => {});
