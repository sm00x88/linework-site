# lineworkstudio.co.uk

The Linework website, hosted on Netlify (project `linework-site`, address linework-site.netlify.app), which publishes every push to `main` and provides the HTTPS certificate. DNS stays at names.co.uk: A record to 75.2.60.5, `www` CNAME to linework-site.netlify.app, plus the email forwarding (MX, SPF) and Google verification records. `CNAME` is left over from GitHub Pages and does nothing on Netlify.

Edit `build.py` (page text, titles, FAQ) or `src/home.html` (the home page body) and `styles.css`, then run `python3 build.py`. It writes every page, `404.html`, `sitemap.xml` and `robots.txt`. Pictures in `img/` are from the user guide (a made-up demo studio). Keep every claim true to what Linework does.

## Pages (3 Dec 2026)

- Audience pages: `/architects/`, `/interior-designers/`, `/landscape-architects/`, `/graphic-design-studios/`, `/no-subscription/`.
- Guides: `/guides/` (hub), `/guides/pricing-a-design-job/`, `/resource-planning/`, `/guides/architecture-project-programme/`, `/guides/staff-capacity-planning/`, `/guides/fee-burn/`, `/guides/half-day-planning/`.
- Free template: `/free-programme-template/`, file `downloads/Linework-Programme-Template.xlsx` (built by `tools/make_template.py`, then recalculated in LibreOffice so its values show before Excel opens it; preview picture `img/programme-template.webp`).
- Comparisons: `/compare/` (hub), `/compare/spreadsheets/`, `/compare/resource-guru/`, `/compare/float/`, `/compare/monday/`, `/compare/monograph/`. Competitor facts come from each company's own website, checked December 2026 (`CHECKED` in `build.py`); recheck prices and plans every few months, and keep each page fair, including when the other tool is the better choice.
- `/about/` (no personal names).
- `/guides/feast-or-famine/` and the home-page cash-flow box (`#cash-flow`, 8 Dec): Linework steadies the workload that cash flow follows; it never claims to do cash flow or accounts.
- `/guides/architecture-project-management-software/`: UK buyer’s guide aimed at searches for “architectural project software” / “architecture project management software” (8 Dec), with FAQ structured data; `/architects/` and the home page titles now say “project software for architects”.
- `/privacy/`: privacy notice for the launch list, enquiries and analytics. Update it if the site starts using cookies, analytics or a new service that handles visitors' details.
- Quoting is a headline feature (Sam, 3 Dec): home hero, two Quote blocks (`#quoting`, pictures `img/quote.webp` and `img/include-quotes.webp`, taken from the demo studio), an FAQ, and the "Quotes and fees" row in comparisons.

## Launch registrations and template downloads

The launch sign-up form (`cta()` in `build.py`) is a Netlify Form named `launch`, with a honeypot field `website`. Sign-ups appear in the Netlify dashboard under Forms, which can export them as CSV, and a form notification emails each one to hello@lineworkstudio.co.uk. Form detection must stay switched on in the project's Forms settings. `site.js` submits the form without leaving the page; without JavaScript it goes to `/launch-thanks/`.

Netlify builds a public-only directory (`tools/stage_site.py`) and deploys the function in `netlify/functions`. The template button records anonymous download requests in the Netlify Blobs store `template-downloads`, grouped by UTC date. The direct workbook URL remains available. Launch emails are sent separately.

## Analytics

Cloudflare Web Analytics (cookieless, no banner needed). The beacon script is added before `</body>` in `page()` in `build.py`, so every built page has it. Visits show in the Cloudflare dashboard under Web Analytics for lineworkstudio.co.uk.
