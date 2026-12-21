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
- Stephen Wolfram: latest post from the official Stephen Wolfram Writings RSS feed.

Each source appears as exactly one title hyperlink. The Recent work section lists every public repository pushed within the previous two years per configured GitHub owner (ten visible by default; expand to see the rest), excluding archived repositories and the Saul Theory site itself. Projects link to the repository homepage, then GitHub Pages when available, otherwise the repository README. On fetch failures, it retains the previous successful link rather than showing a guessed or broken URL. GitHub's scheduled runs may be delayed; scheduled workflows in inactive public repositories may be disabled.

## Live dashboard

The homepage includes the next estimated orbital launch window (The Space Devs), bitcoin in CNY (CoinGecko), silver spot in CNY per gram (Gold API USD/troy ounce converted with Frankfurter USD/CNY), satoshis per US dollar (100 million divided by BTC/USD), and gold priced in silver (XAU/XAG spot ratio). GitHub Actions refreshes the shared public snapshots every two hours; the last successful data is retained on an API failure. Quote times and exchange-rate date are shown in the panel details.

The weather panel uses Open-Meteo only when a visitor chooses a city or grants browser geolocation permission. Browser coordinates are rounded to two decimal places. The OS is inferred client-side and may be inaccurate. Public IP lookup uses ipify only after clicking Show IP. Visitor coordinates, IP and OS are not stored by the dashboard or included in the repository snapshots.

## Publish a new article

1. Copy [`templates/new-article.md`](templates/new-article.md) to `posts/YYYY-MM-DD-your-slug.md`, for example `posts/2026-12-20-solar-wind.md`.
2. Fill in the YAML header: `title`, `date` (YYYY-MM-DD), and `description`. Optional: `slug` (to retain a specific permanent URL) and `image` (feature image).
3. Write the article in Markdown. Use `$...$` or `\(...\)` for inline LaTeX, and `$$...$$` or `\[...\]` on separate lines for display equations. Multi-line environments such as `aligned` are supported by KaTeX. A literal dollar sign is written `\$`. The template includes working examples. KaTeX is rendered at build time with its styles and fonts hosted locally; not every TeX package or macro is supported.
4. Save figures and other downloads under `assets/posts/your-slug/`; link to them using `/assets/posts/your-slug/filename.png`. Use the same path for the optional feature image. Markdown tables, code blocks and trusted HTML (such as iframe video embeds) are supported.
5. Set `draft: false` (or remove the draft field) and commit to main. GitHub Actions rebuilds and publishes the site. The article appears on the homepage and in the searchable archive, sorted by date. The permanent URL is `/YYYY/MM/DD/your-slug/`. Avoid changing the date or slug after publication to keep links working.

A file with `draft: true` is excluded from the generated website. **The repository is public, so committing a draft still exposes its source.** Keep confidential drafts on your own computer until publication. The template is not itself published.

## Edit content

- `data/recent-work.json`: add objects with title, URL, date and optional description. Manually supplied updates appear above automatically refreshed GitHub projects.
- `data/project-sources.json`: configure GitHub owners, headings, time windows, visible limits and exclusions.
- `data/projects.json`: automatic project snapshot.
- `data/metrics.json`: yearly citations and h-index computed from deduplicated OpenAlex works across four identified author records; public push events from the GitHub user and organization feeds in a rolling four-week window. OpenAlex is not Google Scholar, and public push events are not commits. Both are refreshed automatically and retain their most recent snapshot on fetch failure. An optional OPENALEX_API_KEY repository secret can be supplied if OpenAlex rate limits anonymous requests.
- `data/archive.json`: 54 articles recovered from the original public WordPress API, with date, title, original permalink, introduction, and HTML body. Preserved legacy archive; use Markdown files for all new articles.
- `data/images-*.json`: encoded copies of 79 original images and equations used by archived writing.
- `data/trending.json`: auto-updated; no manual edits needed.
- `scripts/build.mjs`: static template and build script.
- `scripts/refresh_trending.py`: feed updater.

## Local preview

Requires Node.js 22+ and Python 3.12+. Install the pinned Node dependencies once:

    npm ci --ignore-scripts
    npm test
    python scripts/refresh_trending.py
    python scripts/refresh_projects.py
    python scripts/refresh_metrics.py
    python scripts/refresh_dashboard.py
    node scripts/build.mjs
    python -m http.server 8000 --directory _site

Then browse http://localhost:8000.

## Migration note

The text and original article permalink paths are preserved. Before pointing the domain, make a complete WordPress database/export and uploads backup, including media not embedded in this repository, PDFs, videos, external embeds, comments, pages and drafts. Some old media URLs still reference the existing server; the remaining media must be migrated to keep those working after the domain cutover.
