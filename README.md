# Saul Theory

Static replacement for saultheory.com, designed for GitHub Pages.

## Deploy

1. Under **Settings → Pages**, choose **GitHub Actions** as the publishing source.
2. Run **Build and publish Saul Theory** from the Actions tab (or push to main).
3. After the site is working at lukassaul.github.io/saultheory/, configure **saultheory.com** in Pages settings and update your DNS following GitHub's custom-domain instructions. The domain is intentionally not changed by this repository.

The workflow runs on pushes to main, on demand, and every two hours. It fetches:
- Phys.org: first story in the site's own Rank / Last day physics list.
- Anton Petrov, Sabine Hossenfelder, Alexander Unzicker: latest public YouTube Atom upload.
- John Carlos Baez: first entry in his WordPress RSS feed.

Each source appears as exactly one title hyperlink. The Recent work section lists every public repository pushed within the previous two years per configured GitHub owner (ten visible by default; expand to see the rest), excluding archived repositories and the Saul Theory site itself. Projects link to the repository homepage, then GitHub Pages when available, otherwise the repository README. On fetch failures, it retains the previous successful link rather than showing a guessed or broken URL. GitHub's scheduled runs may be delayed; scheduled workflows in inactive public repositories may be disabled.

## Edit content

- `data/recent-work.json`: add objects with title, URL, date and optional description. Manually supplied updates appear above automatically refreshed GitHub projects.
- `data/project-sources.json`: configure GitHub owners, headings, time windows, visible limits and exclusions.
- `data/projects.json`: automatic project snapshot.
- `data/metrics.json`: yearly citations and h-index computed from deduplicated OpenAlex works across four identified author records; public push events from the GitHub user and organization feeds in a rolling four-week window. OpenAlex is not Google Scholar, and public push events are not commits. Both are refreshed automatically and retain their most recent snapshot on fetch failure. An optional OPENALEX_API_KEY repository secret can be supplied if OpenAlex rate limits anonymous requests.
- `data/archive.json`: 54 articles recovered from the original public WordPress API, with date, title, original permalink, introduction, and HTML body. Add new entries in this format.
- `data/images-*.json`: encoded copies of 79 original images and equations used by archived writing.
- `data/trending.json`: auto-updated; no manual edits needed.
- `scripts/build.mjs`: static template and build script.
- `scripts/refresh_trending.py`: feed updater.

## Local preview

Requires Node.js 22+ and Python 3.12+; no package installation.

    python scripts/refresh_trending.py
    python scripts/refresh_projects.py
    python scripts/refresh_metrics.py
    node scripts/build.mjs
    python -m http.server 8000 --directory _site

Then browse http://localhost:8000.

## Migration note

The text and original article permalink paths are preserved. Before pointing the domain, make a complete WordPress database/export and uploads backup, including media not embedded in this repository, PDFs, videos, external embeds, comments, pages and drafts. Some old media URLs still reference the existing server; the remaining media must be migrated to keep those working after the domain cutover.
