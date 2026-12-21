# zihao-site

Zihao Zhang's portfolio at zihaozhang.cc, for academic peers and committees, students,
practice and public clients, and conference audiences. A visitor should see one research line —
landscape as a product of technology and labor — across a wide range of work: design, art,
computation, writing, teaching. Course materials live in their course repos, drafts and admin in
sibling folders under `../`, and one-time talk demos in the `zihao-demo` org.

## Ambition
Make zihaozhang.cc the site a search committee forwards to one another at midnight with one line:
"look at this." A first-year student opens it in week one and opens it again as a licensed
designer ten years later. A mayor's office finds a drawing of its own river and calls the next
morning. A conference audience pulls it up mid-talk and is still reading when the lights come on.
Whatever page they land on, one scroll shows them the same line running through a planting plan,
a painting, a script and a syllabus: landscape is made by technology and labor. The site itself
proves it, a landscape built by hand and by machine.

Aim ten times higher than the professional benchmark. For the decision in hand, choose a leading
reference: a design monograph, a top studio's site, a scholar's portfolio, an interactive essay.
Name what it does exceptionally well and where this site could go further. Compare on the screen
the visitor actually uses (phone, laptop, projector). Show the difference in a page, a spread, a
transition or a measured load time. Treat tenfold as ambition and report actual gains honestly.

**How to read the site files.** A finished page records one solution. A convention (this file,
`projects/AGENTS.md`, `deck-spec.md`) records what the site does today. A memory records a past
decision and its reasons. Use each as evidence. When a stronger idea calls for a different layout,
component or method, build the smallest convincing comparison and bring a recommendation.

## Way of working
General rules are in `~/.claude/CLAUDE.md`. Here:
- Own the result: page structure, layout, new components in site.css, copy, images rebuilt from
  the originals, gallery order. Fix the cause wherever it lives, across pages if needed.
- Explore freely: try bold variants on a local branch or in the working tree, preview them, show
  the strongest two or three side by side and recommend one. `main` carries only what is chosen.
- Bring a running preview and a recommendation for changes every page shows at once: the nav, a
  new section, or a new direction in `tokens.css`. A refinement within the settled identity
  proceeds. Deleting files waits for a yes.
- Ask through multiple-choice options when a choice is mine.
- Preview with `py _local/dev-server.py`. Show a screenshot for a new page, a new layout or a
  look change; routine edits to existing pages and decks report in a line.
- Commit each finished change and push it; pushing deploys to the live site, and this file is
  served publicly with it.
- Git history starts at the 2026-11-11 stable baseline; earlier history is in
  `\\OSE\ose\ZIHAO\archive\zihao-site\git-history-2026-11-11.bundle`. Commit only published
  files, in their final format (AVIF): originals, drafts and trial encodes stay out of the repo.

## Repo layout
- _local/ — committed backup, unlinked from the site but public: GitHub shows it and the live site serves it by URL. Keep it to files fine to share.
- assets/css/tokens.css — every font and UI color as a variable; imported by site.css and the
  course main.css. Pages write var(--…) for every font and UI color (deck-spec.md § Fonts and colors).
- assets/icons/ + root favicon.ico — 朱砂 seal images, built by `_local/tools/build_favicon.py`
  from the wallpaper-maker seal glyphs: tab icon = 篆书 子 on a plain block; seal.png = the
  張子豪 seal closing the nav, after the links (site.css). Every page's head links both icons.
- assets/css/site.css — shared styles. assets/js/site.js — nav active-state by URL.
- assets/deck/ — deck.{css,js} = slide-deck layout system + carousel controller; deck-spec.md = the
  spec for both (source of truth, edit it here). Shared by talks/<topic>/ and the laar61400
  lectures.
- projects/, publications/, index.html (About) — hand-authored.
- assets/cv/Zihao_Zhang_CV.pdf — public CV download (`/cv` skill).
- teaching/index.html — course cards linking to each course's repo in the `landscape-courses`
  GitHub org (Pages at landscape-courses.github.io/<course>/). teaching/laar61400/ is the last
  course hosted here, until Fall 2026 ends; its rules are in its own AGENTS.md.
- talks/ — research talk deck modules + gallery, authored here directly; source PPTX/PDF live in Dropbox `/Zihao Zhang/03_Lectures`.
- tasks/ — one markdown ticket per piece of open work, any size, with Status and Done when.
  Move a finished ticket to tasks/done/.
- .claude/skills/ — workspace shortcuts: `/cv`, `/teach`, `/projects`, `/deck-edit`. Each points to its folder's docs.
- A new kind of page gets its own top-level `/<section>/index.html` with site chrome and a nav
  link on every page.

teaching/laar61400/ and talks/<topic>/ are authored here directly; this repo is the source of truth. laar61400's sources (lecture originals, video sources, YouTube text) live in `../landscape-courses/laar61400/`; shared course tools in `../landscape-courses/_tools/`.

talks/ modules: each a deck page in its own subfolder, index.html + slides/ (bedac is the
outlier — it uses img/ with descriptive names, so the encoder's slides mode skips it; normalize
it to slides/slide_NN on its next rebuild). Modules use the shared deck system and carry site
chrome — spec in assets/deck/deck-spec.md.

Architecture: hand-authored static HTML, served as-is from main/root via .nojekyll. Shared chrome (head, nav, wrappers) is duplicated per page; propagate nav edits across pages with sed. A full Jekyll build was tried and set aside in 2026-06 (Pages' forced front-matter plugin broke `.md` notes); a build step returns when the site's growth makes sed the bottleneck.

Tooling (all in `_local/` — committed and public; check here before writing a new script):
- `tools/encode_images.py` — the one encoder, for the site and the course tools (they call it
  across `../`). `dir` mode = page images, AVIF q65, long edge ≤1920. `slides` mode = talks slides
  only (a module's `slides/` folder), AVIF q80, width ≤1920, and repoints each slide ref in the
  module's index.html. Lecture images are page images and use `dir` mode. `encode_one()` is
  importable for curated names/panoramas.
- `tools/build_favicon.py` — rebuild the seal images (see assets/icons above).
- `tools/build_thumbs.py` — rebuild the projects-gallery thumbnails into `assets/img/thumbs/`
  and repoint `projects/index.html`. Run after changing a card image. Dry-runs by default;
  `--apply` writes.
- `dev-server.py` — local preview with `Cache-Control: no-store`; use it for every preview
  (`py -m http.server` caches CSS and makes a correct page look broken).
- `tools/notes-crypto.py` — encrypt/decrypt the `data-notes-full` presenter notes in decks.
- `cv/build_external_pdf.py` — build the public CV PDF.

Image standard: AVIF everywhere, UI screenshots included — q65 for page images, q80 for talks
slides — long edge ≤1920, encoded by `_local/tools/encode_images.py`. Talks slides published
before the merge are still WebP; they convert on their next rebuild. Web copies live in
this repo; keep the high-quality originals outside it. Project originals live on the NAS at
`\\OSE\ose\ZIHAO\archive\project-originals\`, one folder per project; its README holds the folder rules. A new project's
originals: encode the AVIFs here, then file the originals there. Encode from the originals (the web copies are
already lossy). Declare `width`/`height` on every `<img>` (the `img{height:auto}` guard in
site.css keeps the attributes from fighting a CSS width) and `loading="lazy"` on anything below
the fold.

Workflow:
- Find-and-replace across HTML: sed via Bash (PowerShell double-encodes UTF-8).
- ffmpeg available for image work.
