# Handoff

Last updated: 2026-12-26

## State

First version built: a one-page static site in `public/` with a pixel art castle banner and three link cards (Chess, Boggle Solver, Word Rattle). **Not deployed.** Hosting is not chosen or set up.

Checked 2026-12-26 in the in-app browser at 1100px wide and emulated mobile (375x812). The last change (card text `max-width` 24ch to 28ch) was not re-checked in a browser. Not tried on a physical phone. There are no automated tests.

## Decisions

- Plain HTML and CSS, no build step or dependencies. The art is generated SVG, committed to the repo.
- `tools/pixel-art.py` is the source of the art; do not hand-edit `public/art/`.
- Two banners: one line for wide screens, two lines at 560px and below.
- Font is Jersey 10 from fonts.bunny.net. Pixelify Sans was dropped because "Boggle" read as "Goggle".
- Card descriptions were written by Claude and have not been reviewed by the owner.

## Gotchas

- On 2026-12-26 `boggle-solver.fergusoncastle.com` and `wordrattle.fergusoncastle.com` did not resolve (checked against 1.1.1.1), so those two cards lead nowhere for now. `chess.fergusoncastle.com` loaded.
- The domain's nameservers are `dns1/dns2.registrar-servers.com` (Namecheap), not Cloudflare. Likely why the Cloudflare custom domains for those two sites are not resolving; not confirmed.

## Next steps

1. Choose hosting for fergusoncastle.com and deploy `public/`.
2. Fix DNS for the Boggle Solver and Word Rattle subdomains.
3. Review the card descriptions.
