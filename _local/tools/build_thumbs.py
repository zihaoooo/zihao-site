"""Build the thumbnails for the projects and talks galleries.

Point a card's <img> at the full image, then run this: it writes one AVIF per card
into assets/img/thumbs/ and repoints the gallery page at it. Cards already on a
thumbnail are left alone.

Sizing: the card box is capped at 277px by #site-wrap's 1200px max-width, so
550px covers a 2x display. Two cards magnify their image with a CSS transform
(scale(2), scale(1.3)), so the cap is per-card: 550 * scale, rounded up.

Downscale only -- the crop/framing stays in CSS (object-fit, object-position,
transform), so thumbnails keep the source aspect and never pre-crop. SVG cards
are left alone.

Run from the repo root:  py _local/tools/build_thumbs.py [--apply]
Without --apply it reports what it would write and changes nothing.
"""
import io, os, re, sys, urllib.parse
from PIL import Image

BOX_W   = 275          # rendered card width, px
DPR     = 2            # target pixel density
QUALITY = 65           # site standard, matches encode_images.py
OUT     = 'assets/img/thumbs'
# gallery page: (card class, thumbnail name prefix)
PAGES   = {'projects': ('project-card', ''), 'talks': ('talk-card', 'talk-')}

apply_ = '--apply' in sys.argv
os.makedirs(OUT, exist_ok=True)


def build(section, card_class, prefix):
    page = section + '/index.html'
    # The image is usually the anchor's first child, but a few cards wrap it in a cropping
    # <div> -- so take the first <img> that follows the anchor.
    card_re = re.compile(r'<a class="%s" href="/%s/([^/"]+)/">.*?(<img\b[^>]*>)' % (card_class, section), re.S)
    out = io.open(page, encoding='utf-8', newline='').read()
    for slug, tag in card_re.findall(out):
        ref = re.search(r'src="([^"]+)"', tag).group(1)
        path = urllib.parse.unquote(ref).lstrip('/')
        if path.startswith(OUT):
            print('%-20s up to date' % slug); continue
        if path.lower().endswith('.svg'):
            print('%-20s skip (svg)' % slug); continue
        if not os.path.isfile(path):
            print('%-20s MISSING %s' % (slug, path)); continue
        sm = re.search(r'transform:\s*scale\(([\d.]+)\)', tag)
        target = int(BOX_W * DPR * (float(sm.group(1)) if sm else 1) + 0.5)
        with Image.open(path) as im:
            im = im.convert('RGB')
            w, h = im.size
            if w > target:
                im = im.resize((target, round(h * target / w)), Image.LANCZOS)
        dst = '%s/%s%s.avif' % (OUT, prefix, slug)
        buf = io.BytesIO()
        im.save(buf, 'AVIF', quality=QUALITY)
        print('%-20s %5dKB -> %4dKB   %dx%d -> %dx%d'
              % (slug, os.path.getsize(path) // 1024, buf.tell() // 1024, w, h, *im.size))
        if apply_:
            io.open(dst, 'wb').write(buf.getvalue())
        new = tag.replace(ref, '/' + dst)
        new = re.sub(r'\bwidth="\d+"', 'width="%d"' % im.width, new)
        new = re.sub(r'\bheight="\d+"', 'height="%d"' % im.height, new)
        out = out.replace(tag, new, 1)
    if apply_:
        io.open(page, 'w', encoding='utf-8', newline='').write(out)


for section, (card_class, prefix) in PAGES.items():
    build(section, card_class, prefix)
if not apply_:
    print('dry run -- pass --apply to write')
