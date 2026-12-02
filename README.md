# Runegate website

The website for **Runegate: The Last Portal**. Plain HTML and CSS, no build step.

Website files live in `public/`:

- `index.html` - the page
- `style.css` - the look
- `ar.js` - stars, typing, AR windows powering up
- `img/` - real game art (rune cards, card back, portal swirl)
- `tools/build_site.py` - generates the page (run it, then push)
- `404.html` - page shown for wrong links
- `favicon.svg` - tab icon

Hosted on Cloudflare (Workers static assets, set up in `wrangler.jsonc`).
Live at https://runegate.us (also www.runegate.us). Every push to `main` goes live automatically.
Cloudflare settings: build command **empty**, deploy command `npx wrangler deploy`, root directory `/`.
