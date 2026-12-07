# Wildly Calm website

Static site for Wildly Calm (men's outdoor retreats, NSW not-for-profit). Hosted on GitHub Pages; every push to `main` goes live.

## Editing
- Main page source: `build/page.html` (a ScrollCraft scroll page since Dec 2026; it needs `scrollcraft.css`, `scrollcraft.js` and `assets/` at the site root, and the previous page is kept as `build/page-v4-grid.html`). Retreat pages: data + template in `build/retreats.py`.
- Blog: posts live in `POSTS` in `build/blog.py` (newest first), photos in `img/`. Authors' words go in verbatim.
- Ticket link: set `tickets_url` in `build/config.json` (Humanitix event link). Empty = buttons go to Instagram.
- Rebuild: `python3 build/build.py`, then commit and push. Never edit `index.html` or `retreats/*.html` by hand; they are generated.
- Brand notes: `docs/brand-notes.md`. No phone numbers on the site.
