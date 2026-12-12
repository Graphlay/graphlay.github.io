# Graphlay — website

Creative studio from Deoli, Rajasthan · https://graphlay.github.io

Static site (HTML/CSS/JS) with an interactive Three.js hero. No backend, no forms, no cookies, no trackers, and no third-party requests — fonts and Three.js are self-hosted and a strict Content-Security-Policy only allows files from this site.

Contact: graphlay@gmail.com · +91 63788 84929

## SEO pages
City pages (`/areas/*`), service pages (`/services/*`), `/work/`, the homepage's areas/FAQ/footer blocks and `sitemap.xml` are generated:

    python3 _build/build.py

Edit text in `_build/pages_data.py`, then re-run. Folders starting with `_` are not published.

## How the site is built
Every page is generated. Edit the data, then run one command:

    python3 _build/site.py

- Homepage: `_build/portfolio_template.html` + case studies / reels / archive lists in `_build/portfolio.py`
- Service & city pages: text in `_build/pages_data.py`, layout in `_build/site.py`
- Shared head, nav, footer and SEO "popular searches": `_build/chrome.py`
- Design: `assets/portfolio.css`; animation (cursors building the page), sounds, lightbox, reels: `assets/portfolio.js`
- Images: `assets/g/` (`<slug>.webp` + `<slug>-t.webp`), reels: `assets/reels/`, photos: `assets/govind-*.webp`
- Client names are kept private on generated pages (business type only).
