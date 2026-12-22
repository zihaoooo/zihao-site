# Project pages — conventions

A project page should feel like the project: a planting plan reads differently from a film or an
installation. The structure below is the house default, and the gallery stays consistent through
it. A project whose work calls for a different presentation (a scroll-driven map, a full-bleed
film, a drawing set to zoom) gets one, built on the shared tokens. Build it, compare it with the
default and show the stronger one, per the root `AGENTS.md` § Ambition.

## Default page structure
1. `<a class="project-back" href="/projects/">← Projects</a>` — top of `<main>`, before hero
2. Hero: `<img class="project-hero" ...>` — 16:9, defined in site.css
3. `<h1 class="project-title">`, optional `.project-subtitle`, `.project-year` (with the OSE pill if applicable)
4. `.project-meta-grid` — collaborators + any extra sections (Presentation etc.), one `<div>` each
5. `<div class="project-description">` — text paragraphs, held to a 580px reading width
6. Images, gallery rows, video — directly in `<main>`, so they run the full column

New page: also add it to the nav sub-list wherever that list appears, the gallery (`projects/index.html`) and the
page list in `_local/tools/build_head.py`.

Shared CSS (hero, meta grid, gallery-row, back link, etc.) is in site.css; a new component that
two pages could use goes there too.

## OSE projects
The gallery cards carrying the pill are the list. Add `<span class="ose-tag">OSE</span>` to `.project-year` on the page and `.project-meta` on the index card.

## Collaborators
- Single-column meta grid; people only (not orgs); `<span class="role">` for role text
- Shurui Zhang: always link to https://www.design.upenn.edu/people/shurui-zhang, role = "OSE and McHarg Fellow"

## Media
- Gallery rows: `.gallery-row` flex + `style="flex: <aspect-ratio>"` per img
- Grids: `.media-full`, `.media-2up`, `.media-3up`, `.media-4up`
- Lightbox: `<script src="/assets/js/lightbox.js"></script>` before `</body>` — auto-applies to all imgs in `#site-main`; an image inside a link keeps the link
- Video: `<video data-autoplay loop muted playsinline preload="metadata" width height style="width:100%;display:block;">` — encode animations as MP4. site.js plays it while it is on screen and leaves it still, with controls, for visitors who ask for reduced motion
- Images: follow the image standard in the root `AGENTS.md`. The encoder keeps alpha, so a cutout that overlaps the content above it (Seed Bomb's `flowercolalge_bottom.avif`) stays transparent.
- Zoom crop on thumbnails/heroes: wrap img in `<div style="overflow:hidden;aspect-ratio:...">` and apply `transform:scale()` + `transform-origin` + `object-position` on the img inside. Use when default crop shows wrong part of a portrait image.
