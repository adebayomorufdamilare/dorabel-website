# Dorabel International: rebrand files

Live preview: https://dorabel-international.netlify.app (Netlify project `dorabel-international`).
To publish a change: run `python3 -I _build/build.py`, commit, push, then `npx netlify-cli deploy --prod --dir site`.

- `site/`: the new website. Upload the contents of this folder to the web root of dorabel.co.uk (it replaces the old build). Pages live in folders, so /services, /about and /quote work without rewrite rules. `.htaccess` sends the old /booking, /contact and .html addresses to the new pages and turns off the file listings.
- `_build/build.py`: rebuilds every page from one file. Edit copy there, then run `python3 -I _build/build.py`.
- `carousel/carousel.html`: 7-slide launch carousel. Open it in Chrome and press "Export all slides as PNG".
- `flyer/`: launch flyer. `./render.sh` writes a 2160 x 2700 PNG to `flyer/png/`.
- `flow-prompts.md`: the six pictures to make in Flow, with the logo reference in `logo/`.

## Before and after launch

Filled in 17 Dec 2026: company number 16947409 (Companies House), founder Robert Christian. Goods in transit cover amount and opening hours were not on the old site, so the pages say "insured" without an amount and give no hours. Add them in `_build/build.py` if the client wants them shown.

Carried over from the old site on 17 Dec 2026: Tawk.to live chat (same account), Google Analytics G-34FNNN5H9Y (runs only after the visitor accepts cookies), the Leave a review page (now /review/, with the Google review link), support@dorabel.co.uk, and the safety/compliance and tailored-service values.

Two switches in `_build/build.py`:
- `WEB3FORMS_KEY`: paste the Web3Forms access key the old site used (from the Web3Forms account, or the old site's code). Then the quote and review forms send straight to the inbox. While it is empty they open a ready-written email instead.
- `SHOW_TESTIMONIALS`: on. The client confirmed on 17 Dec 2026 that the three quotes (James Miller, Sarah Thompson, Michael Chen) are real customers who agreed to be quoted.

Left out on purpose: the 99.8% / 99% on-time and 24/7 claims (they contradicted each other and can't be backed up), and the pallet, e-commerce and supply chain services the client dropped.

5. Privacy notice: have the client read it and confirm.
6. Quote form: it currently opens a ready-written email to info@dorabel.co.uk. For proper form submissions, connect a form service (for example Formspree) and change `data-mode="email"` in `_build/build.py`.
7. Optional: self-host the two Google fonts (Barlow Condensed, Atkinson Hyperlegible) instead of loading them from Google.
