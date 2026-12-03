# lineworkstudio.co.uk

The Linework website, hosted on Netlify (project `linework-site`, address linework-site.netlify.app), which publishes every push to `main` and provides the HTTPS certificate. DNS stays at names.co.uk: A record to 75.2.60.5, `www` CNAME to linework-site.netlify.app, plus the email forwarding (MX, SPF) and Google verification records. `CNAME` is left over from GitHub Pages and does nothing on Netlify.

Edit `build.py` (page text, titles, FAQ) or `src/home.html` (the home page body) and `styles.css`, then run `python3 build.py`. It writes every page, `404.html`, `sitemap.xml` and `robots.txt`. Pictures in `img/` are from the user guide (a made-up demo studio). Keep every claim true to what Linework does.

## Pages (3 Dec 2026)

- Audience pages: `/architects/`, `/interior-designers/`, `/landscape-architects/`, `/graphic-design-studios/`, `/no-subscription/`.
- Guides: `/guides/` (hub), `/resource-planning/`, `/guides/architecture-project-programme/`, `/guides/staff-capacity-planning/`, `/guides/fee-burn/`, `/guides/half-day-planning/`.
- Free template: `/free-programme-template/`, file `downloads/Linework-Programme-Template.xlsx` (built by `tools/make_template.py`, then recalculated in LibreOffice so its values show before Excel opens it; preview picture `img/programme-template.webp`).
- Comparisons: `/compare/` (hub), `/compare/spreadsheets/`, `/compare/resource-guru/`, `/compare/float/`, `/compare/monday/`, `/compare/monograph/`. Competitor facts come from each company's own website, checked December 2026 (`CHECKED` in `build.py`); recheck prices and plans every few months, and keep each page fair, including when the other tool is the better choice.
- `/about/` (no personal names).

## Launch registrations and template downloads

Netlify builds a public-only directory and deploys the functions in `netlify/functions`. Launch registrations are saved once per email in the site's private Netlify Blobs store `launch-list`, with the signup page and date. The template button records anonymous download requests in `template-downloads`, grouped by UTC date. The direct workbook URL remains available. The site collects the launch list; launch emails are sent separately.
