# Handoff

Last updated: 2026-12-26

## State

First version built: a one-page static site in `public/` with a pixel art castle banner and three link cards (Chess, Boggle Solver, Word Rattle). **Deployed** to Cloudflare Workers at https://fergusoncastle.com, built from `main`. On 2026-12-26 the live page, stylesheet and art matched the repository byte for byte.

Checked 2026-12-26 in the in-app browser at 1100px wide and emulated mobile (375x812). The last change (card text `max-width` 24ch to 28ch) was not re-checked in a browser. Not tried on a physical phone. There are no automated tests.

## Decisions

- Hosted as static assets on Cloudflare Workers, like the Boggle Solver.
- Plain HTML and CSS, no build step or dependencies. The art is generated SVG, committed to the repo.
- `tools/pixel-art.py` is the source of the art; do not hand-edit `public/art/`.
- Two banners: one line for wide screens, two lines at 560px and below.
- Font is Jersey 10 from fonts.bunny.net. Pixelify Sans was dropped because "Boggle" read as "Goggle".
- Card descriptions were written by Claude and have not been reviewed by the owner.

## Gotchas

- Right after the nameserver move and first deploy (2026-12-26), the owner's network still returned no address while public DNS-over-HTTPS resolved the site. Cached old DNS answers are the likely cause.
- The Worker name in the Cloudflare dashboard must match `name` in `wrangler.jsonc` (`ferguson-castle`).
- `wrangler.jsonc` claims `fergusoncastle.com` as a custom domain on deploy. `www` is not configured.
- DNS for the domain is on Cloudflare. On 2026-12-26 all three linked sites responded over HTTPS (an earlier check that day, during the nameserver change, failed for two of them).

## Next steps

1. Check the live site on desktop and a phone.
2. Decide whether `www.fergusoncastle.com` should redirect to the apex (needs a DNS record and a redirect rule).
3. Review the card descriptions.
