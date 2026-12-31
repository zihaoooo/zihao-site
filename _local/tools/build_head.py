"""Write each page's share block: description, canonical URL, link-preview card, font preload.

PAGES below is the one list of pages outside teaching/laar61400. For each it writes the block after
<title> (between the two "share" comments, so a rerun replaces it), builds the 1200x630 JPEG card in
assets/img/og/ from the named image, and lists the page in sitemap.xml. The title comes from the
page's own <title>; the font URL from tokens.css.

Run from the repo root:  py _local/tools/build_head.py [--apply] [--cards]
Without --apply it lists what would change. Existing cards are kept; --cards rebuilds them.
"""
import html, io, json, os, re, sys, urllib.parse

SITE = 'https://zihaozhang.cc'
OG = 'assets/img/og'
SIZE = (1200, 630)
P = 'assets/img/projects/'
ELUA = P + 'elua/Hero.avif'

# url path: (description, card image, vertical crop 0 top - 1 bottom)
PAGES = {
    '/': ('Associate professor of landscape architecture at the City College of New York. He studies landscape as a product of technology and labor, through writing, prototyping and design.', ELUA, .5),
    '/projects/': ('Projects by Zihao Zhang: robotic gardens, land art, urban research, climate data and procedural ink-wash landscapes.', P + 'Parallax/hero.avif', .5),
    '/projects/parallax/': ('A study of the Chinese landscape scroll, carried out by building one: ink-wash mountains, water and mist set at measured distances and moved past a train window.', P + 'Parallax/hero.avif', .5),
    '/projects/hole/': ('Can we dig a hole in a public park? A pit and a mound suspend mowing on a Harlem lawn and ask whose care decides what a park may become.', P + 'Hole/mound-flags.avif', .5),
    '/projects/lighthouse/': ('Research on extreme heat in New York City, block by block: a tool for placing the next street tree, a field guide to Harlem and drawings of climate data.', P + 'lighthouse/harlem-3pm.avif', .5),
    '/projects/hydroponics/': ('A hydroponic system built in a tiny New York City apartment for under $80: minimal footprint, minimal budget, maximum yield.', P + 'Hydroponics/hero.avif', .5),
    '/projects/thresholds/': ('More than a century of daily temperatures in Central Park, one row per year and one column per day, read as a dense field of repetition and disruption.', P + 'Thresholds/hero.avif', .5),
    '/projects/flushing/': ('Urban research on Flushing, Queens, from a meme that captures how Mandarin-speaking immigration remade the neighborhood.', P + 'flushing/Hero.avif', .6),
    '/projects/seedbomb/': ('Guerrilla gardening in Harlem: hand-rolled balls of compost, clay and native wildflower seeds thrown into neglected patches of public land.', P + 'Seed Bomb/making4.avif', .5),
    '/projects/harlemlane/': ('A corridor of art, culture and ecology along Harlem’s linear parks, on the Manhattan Schist ridge that was too steep to build on.', P + 'Harlem Lane Activation/Vibes_collage_wildflowers_v2.avif', .5),
    '/projects/eastharlem/': ('Re-imagining FDR Drive as climate infrastructure, where Harlem Creek once sustained a marsh estuary.', P + 'east harlem polder/Zine-demo.avif', .5),
    '/projects/elua/': ('Two gantry robots seed, water, weed and prune polyculture gardens as imperfect agents in a system that keeps changing.', ELUA, .5),
    '/projects/shroomdrone/': ('Autonomous mycelium inoculation for a new urban condition: a competition entry on designing beyond human exceptionalism.', P + 'Shroom drone/sheet 1.avif', .15),
    '/projects/othernatures/': ('A democratic repository of American natures in Central Park, set against second creation, the wilderness myth and recovery.', P + 'other natures/other-natures1.avif', .5),
    '/projects/cyborgbloom/': ('A cybernetic machine that challenges the boundary between ecology and technology: sensor data drives its rings of light.', P + 'CyborgBloom/hero.avif', .5),
    '/projects/sensing/': ('Physical computing, custom sensors and responsive prototypes that ask what a landscape does when it can register its own conditions.', P + 'Sensing/SeningDevices.avif', .5),
    '/tools/': ('Free tools by Zihao Zhang: Landform Brush for shaping ground in Rhino, and a map that finds where the next street tree would cool a New York block most.', 'assets/img/tools/landform-brush/hero.avif', .5),
    '/tools/landform-brush/': ('A free brush for shaping landform in Rhino 8: live contours, retaining walls and platforms, taught in seven short clips.', 'assets/img/tools/landform-brush/hero.avif', .5),
    '/publications/': ('Books, articles and chapters by Zihao Zhang, including Cybernetics and the Constructed Environment (Routledge, 2025).', 'talks/cybernetics/slides/slide_01.webp', .5),
    '/teaching/': ('Courses by Zihao Zhang in the Graduate Program in Landscape Architecture, City College of New York.', ELUA, .5),
    '/talks/': ('Research talks by Zihao Zhang, each a full slide deck to read in the browser.', 'talks/bedac/img/s04_1.avif', .6),
    '/talks/agents-in-practice/': ('Agents in Practice: a talk on working with AI agents in landscape architecture, with two exercises to try.', P + 'GHAgent/gh-agent-hero.svg', .5),
    '/talks/agents-in-practice/try-context/': ('A guided exercise: give an AI agent the context of a folder and make a website with it.', P + 'GHAgent/gh-agent-hero.svg', .5),
    '/talks/agents-in-practice/try-rhino/': ('A guided exercise: work with an AI agent inside Rhino.', P + 'GHAgent/gh-agent-hero.svg', .5),
    '/talks/bedac/': ('Go to Hard Places: a reflection on a joint BArch and MLA studio sited on Flushing Bay and downtown Flushing, Queens.', 'talks/bedac/img/s04_1.avif', .6),
    '/talks/elua/': ('A research lecture on the Ecological Laboratory for Urban Agriculture and its robotic gardens.', ELUA, .5),
    '/talks/cybernetics/': ('A research lecture on cybernetics and its legacy in environmental design.', 'talks/cybernetics/slides/slide_01.webp', .5),
}

PERSON = {
    '@context': 'https://schema.org', '@type': 'Person', 'name': 'Zihao Zhang',
    'alternateName': '张子豪', 'url': SITE + '/', 'jobTitle': 'Associate Professor of Landscape Architecture',
    'affiliation': {'@type': 'CollegeOrUniversity', 'name': 'City College of New York, Spitzer School of Architecture'},
    'alumniOf': ['University of Virginia', 'Beijing Forestry University'],
}

apply_ = '--apply' in sys.argv
BLOCK = re.compile(r'[ \t]*<!-- share: .*?<!-- /share -->\n', re.S)


def card(src, crop):
    """Card path for an image; built when missing. SVG cards are rendered by hand (see below)."""
    stem = re.sub(r'[^a-z0-9]+', '-', os.path.splitext(src.replace(P, '').replace('/slides', ''))[0].lower())
    dst = '%s/%s.jpg' % (OG, stem)
    if apply_ and (not os.path.isfile(dst) or '--cards' in sys.argv):
        if src.endswith('.svg'):
            # Pillow has no SVG reader: screenshot the SVG at 1200x630 in a browser
            if not os.path.isfile(dst):
                sys.exit('render %s to %s (1200x630) in a browser first' % (src, dst))
            return dst
        from PIL import Image, ImageOps
        os.makedirs(OG, exist_ok=True)
        with Image.open(src) as im:
            ImageOps.fit(im.convert('RGB'), SIZE, Image.LANCZOS, centering=(.5, crop)).save(
                dst, quality=82, optimize=True, progressive=True)
    return dst


def main():
    fonts = re.search(r"@import url\('(https://fonts[^']+)'\)", io.open('assets/css/tokens.css', encoding='utf-8').read()).group(1)
    changed = 0
    for path, (desc, src, crop) in PAGES.items():
        page = path.lstrip('/') + 'index.html'
        raw = io.open(page, encoding='utf-8', newline='').read()
        crlf = '\r\n' in raw
        s = BLOCK.sub('', raw.replace('\r\n', '\n'), count=1)
        title = html.unescape(re.search(r'<title>(.*?)</title>', s, re.S).group(1)).strip()
        e = lambda t: html.escape(t, quote=True)
        img = SITE + '/' + urllib.parse.quote(card(src, crop))
        lines = ['<!-- share: written by _local/tools/build_head.py -->',
                 '<meta name="description" content="%s">' % e(desc),
                 '<link rel="canonical" href="%s">' % (SITE + path),
                 '<meta property="og:type" content="website">',
                 '<meta property="og:site_name" content="Zihao Zhang">',
                 '<meta property="og:title" content="%s">' % e(title),
                 '<meta property="og:description" content="%s">' % e(desc),
                 '<meta property="og:url" content="%s">' % (SITE + path),
                 '<meta property="og:image" content="%s">' % img,
                 '<meta property="og:image:width" content="%d">' % SIZE[0],
                 '<meta property="og:image:height" content="%d">' % SIZE[1],
                 '<meta name="twitter:card" content="summary_large_image">',
                 '<link rel="preload" href="%s" as="style">' % e(fonts)]
        if path == '/':
            lines.append('<script type="application/ld+json">%s</script>' % json.dumps(PERSON, ensure_ascii=False))
        lines.append('<!-- /share -->')
        s = re.sub(r'(</title>\n)', lambda m: m.group(1) + ''.join('  %s\n' % l for l in lines), s, count=1)
        out = s.replace('\n', '\r\n') if crlf else s
        if out != raw:
            changed += 1
            print('update', page)
            if apply_:
                io.open(page, 'w', encoding='utf-8', newline='').write(out)
    if apply_:
        urls = ''.join('  <url><loc>%s</loc></url>\n' % (SITE + p) for p in PAGES)
        io.open('sitemap.xml', 'w', encoding='utf-8', newline='\n').write(
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % urls)
    print('%d page(s) %s' % (changed, 'updated' if apply_ else 'would change; pass --apply to write'))


if __name__ == '__main__':
    main()
