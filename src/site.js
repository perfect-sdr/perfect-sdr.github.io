// SPDX-License-Identifier: MPL-2.0
// Without this script, or without an answer from GitHub, every link leads to the page of the newest version.
{
  const agent = navigator.userAgent;
  const phone = /Android|iPhone|iPad/.test(agent) || (/Mac/.test(agent) && navigator.maxTouchPoints > 1);
  const system = phone ? null : /Windows/.test(agent) ? "Windows" : /Mac/.test(agent) ? "Mac" : /Linux/.test(agent) ? "Linux" : null;
  const button = document.getElementById("get");
  if (system) {
    button.textContent = `Download for ${system}`;
    // Linux has many formats and a browser on a Mac does not tell its chip, so the person chooses there.
    button.href = `#${system.toLowerCase()}`;
  }

  fetch("https://api.github.com/repos/datcal/perfect-sdr/releases/latest")
    .then((answer) => (answer.ok ? answer.json() : Promise.reject(answer.status)))
    .then((release) => {
      for (const link of document.querySelectorAll("[data-file]")) {
        const file = release.assets.find((asset) => asset.name.endsWith(link.dataset.file));
        if (file) link.href = file.browser_download_url;
      }
      const version = release.tag_name.replace(/^v/, "");
      document.getElementById("version").textContent = `Version ${version} for Linux, Mac and Windows`;
    })
    .catch(() => {});
}
