# Project pages — conventions

A project page should feel like the project: a planting plan reads differently from a film or an
installation. The structure below is the house default, and the gallery stays consistent through
it. A project whose work calls for a different presentation (a scroll-driven map, a full-bleed
film, a drawing set to zoom) gets one, built on the shared tokens, compared against the default
and recommended per the root `AGENTS.md` § Ambition.

## Default page structure
1. `<a class="project-back" href="/projects/">← Projects</a>` — top of `<main>`, before hero
2. Hero: `<img class="project-hero" ...>` — 16:9, defined in site.css
3. `.project-header`: title, subtitle, `.project-year` (includes OSE pill if applicable)
4. `.project-meta-grid` with `style="grid-template-columns: 1fr;"` — collaborators + any extra sections (Presentation etc.) as separate `<div style="margin-top:20px">` blocks inside
5. `<div class="project-description">` — **text paragraphs only**; has max-width: 580px
6. Images, gallery rows, video — directly in `<main>`, outside `.project-description`
7. Local `<style>#site-main { max-width: 100%; }</style>` on every project page

Shared CSS (hero, meta grid, gallery-row, back link, etc.) is in site.css; a new component that
two pages could use goes there too.

## OSE projects
Flushing, Seed Bomb, Harlem Lane Activation, East Harlem Polder. Add `<span class="ose-tag">OSE</span>` to `.project-year` on the page and `.project-meta` on the index card.

## Collaborators
- Single-column meta grid; people only (not orgs); `<span class="role">` for role text
- Shurui Zhang: always link to https://www.design.upenn.edu/people/shurui-zhang, role = "OSE and McHarg Fellow"

## Media
- Gallery rows: `.gallery-row` flex + `style="flex: <aspect-ratio>"` per img
- Masonry: `columns: 2; gap: 8px` on `.gallery`; `width: 100%; margin-bottom: 8px` on imgs
- Lightbox: `<script src="/assets/js/lightbox.js"></script>` before `</body>` — auto-applies to all imgs in `#site-main`
- Video: `<video autoplay loop muted playsinline style="width:100%;display:block;">` — encode animations as MP4
- Images: follow the image standard in the root `AGENTS.md`. The encoder keeps alpha, so a cutout that overlaps the content above it (Seed Bomb's `flowercolalge_bottom.avif`) stays transparent.
- Zoom crop on thumbnails/heroes: wrap img in `<div style="overflow:hidden;aspect-ratio:...">` and apply `transform:scale()` + `transform-origin` + `object-position` on the img inside. Use when default crop shows wrong part of a portrait image.
