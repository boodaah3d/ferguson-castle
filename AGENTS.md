# Agent guide

One-page static site for fergusoncastle.com. Read these first:

- [README.md](README.md): layout, preview and art commands, adding a site
- [HANDOFF.md](HANDOFF.md): current state, decisions, gotchas, next steps

## Handoff workflow

1. Start of work: read HANDOFF.md, and check anything it says that your task depends on.
2. Before each commit: if the change affects state, decisions, gotchas or next steps, update HANDOFF.md in the same commit.
3. Keep it current, not a log: rewrite stale lines, delete finished next steps, and refresh "Last updated".
4. Say what was verified, how and when, and what was not.

## Rules

- No build step or dependencies without asking.
- Change art in `tools/pixel-art.py`, then run it; do not edit `public/art/` by hand.
- Check visual changes in a browser at desktop and mobile widths.
