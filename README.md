# lineworkstudio.co.uk

The Linework website, hosted on Netlify (project `linework-site`, address linework-site.netlify.app), which publishes every push to `main` and provides the HTTPS certificate. DNS stays at names.co.uk: A record to 75.2.60.5, `www` CNAME to linework-site.netlify.app, plus the email forwarding (MX, SPF) and Google verification records. `CNAME` is left over from GitHub Pages and does nothing on Netlify.

Edit `build.py` (page text, titles, FAQ) or `src/home.html` (the home page body) and `styles.css`, then run `python3 build.py`. It writes every page, `404.html`, `sitemap.xml` and `robots.txt`. Pictures in `img/` are from the user guide (a made-up demo studio). Keep every claim true to what Linework does.
