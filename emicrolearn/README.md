# EMicroLearn - Prototype (Home EN/AR)
Open `en/index.html` or `ar/index.html` in a browser (Tailwind via CDN, no build step).

- `assets/js/app.js`: header, footer, services cards, mobile menu, shared EN/AR text
- `en/` = LTR, `ar/` = RTL. `<html lang dir>` decides the language; app.js reads it
- Brand colours: `tailwind.config` block in each page <head>

## Add a page
Copy `en/index.html` -> `en/about.html` (same in `ar/`), replace `<main>`, keep `#site-header`, `#site-footer` and the app.js script.

## TODO before approval
- Licensed images instead of emoji placeholders
- Verify contact data and partners with the supervisor
- Replace Tailwind CDN with a build for production

## Replica pages
`python3 replica.py` (run AFTER build_pages.py) regenerates all 14 page types (EN+AR) in the final design; build_pages.py only supplies the privacy/terms pages now.

## Latest additions
- `assets/js/icons.js` swaps placeholder emoji for SVG line icons (edit paths there).
- Header: services dropdown, language menu, login/sign-up, mobile bottom nav. Footer: Support column, sitemap link.
- Images are WebP. `sitemap.xml` + `robots.txt` included (replace domain if different).
