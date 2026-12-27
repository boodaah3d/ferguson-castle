# Ferguson Castle

One-page static site for https://fergusoncastle.com. The site is everything in `public/`.

```sh
python3 -m http.server 8123 -d public   # preview at http://localhost:8123
python3 tools/pixel-art.py              # redraw the banner and icons
```

To add a site: draw an icon in `tools/pixel-art.py`, then copy a card `<li>` in `public/index.html`.

Hosting is Cloudflare Workers static assets, configured in `wrangler.jsonc`.
