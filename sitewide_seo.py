"""Final shared SEO refinements before social/schema generation."""
import re
from html import escape
from PIL import Image

META = {
 '/guides/': ('Strength Training & Supplement Guides for Women 40+', 'Strength & Supplement Guides | Her Strength Guide'),
 '/protein/': ('Protein Powder Guides for Women Over 40', 'Protein Powder Guides for Women Over 40 | Her Strength Guide'),
 '/creatine/': ('Creatine Product Guides for Women Over 40', 'Creatine Product Guides for Women 40+ | Her Strength Guide'),
 '/reviews/': ('Supplement Label Reviews & Product Profiles', 'Supplement Label Reviews | Her Strength Guide'),
 '/products/': ('Protein & Creatine Product Library', 'Protein & Creatine Product Library | Her Strength Guide'),
 '/training/': ('Beginner Strength Training for Women Over 40', 'Beginner Strength Training for Women Over 40 | Her Strength Guide'),
 '/start-here/': ('Find Your Strength & Nutrition Reading Path', 'Find Your Reading Path | Her Strength Guide'),
 '/contact/': ('Editorial Questions & Corrections', 'Editorial Questions & Corrections | Her Strength Guide'),
 '/authors/': ('Authorship & Publishing Responsibility', 'Authorship & Publishing Responsibility | Her Strength Guide'),
}


def apply(pages, out):
    from training_expansion import apply as expand_training
    expand_training(pages,out)
    dimensions = {}
    for asset in (out / 'assets').iterdir():
        if asset.suffix.lower() in ['.webp', '.jpg', '.png']:
            with Image.open(asset) as image:
                dimensions['/assets/' + asset.name] = image.size
    for path, (heading, title) in META.items():
        h = pages[path]
        h = re.sub(r'<h1>.*?</h1>', '<h1>' + escape(heading) + '</h1>', h, count=1, flags=re.S)
        h = re.sub(r'<title>.*?</title>', '<title>' + escape(title) + '</title>', h, count=1, flags=re.S)
        pages[path] = h
    for path, h in pages.items():
        def natural_dimensions(match):
            tag = match[0]
            source = re.search(r'src="([^"]+)"', tag)
            if source and source[1] in dimensions:
                width, height = dimensions[source[1]]
                tag = re.sub(r'\s+(?:width|height)="[^"]*"', '', tag)
                tag = tag[:-1] + f' width="{width}" height="{height}">'
            return tag
        h = re.sub(r'<img\b[^>]*>', natural_dimensions, h)
        # Step labels are diagram captions, not subsections before the first H2.
        h = re.sub(r'(<figure class="guide-visual".*?</figure>)', lambda m: re.sub(r'<h3>(.*?)</h3>', r'<strong class="visual-step-title">\1</strong>', m[1], flags=re.S), h, flags=re.S)
        if path in ['/guides/', '/protein/', '/creatine/']:
            h = re.sub(r'<article class="card">.*?</article>', lambda m: m[0].replace('<h3>', '<h2>').replace('</h3>', '</h2>'), h, flags=re.S)
        if path.startswith('/guides/') and path != '/guides/' or path.startswith('/reviews/') and path != '/reviews/':
            heading = re.search(r'<h1>(.*?)</h1>', h, re.S)[1]
            parent, label = ('/guides/', 'Guides') if path.startswith('/guides/') else ('/reviews/', 'Reviews')
            crumb = '<nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="' + parent + '">' + label + '</a> / <span aria-current="page">' + heading + '</span></nav>'
            if re.search(r'<(?:div|nav) class="breadcrumb"', h):
                h = re.sub(r'<(div|nav) class="breadcrumb"[^>]*>.*?</\1>', lambda _: crumb, h, count=1, flags=re.S)
            else:
                h = h.replace('<article class="article">', '<article class="article">' + crumb, 1)
        h = h.replace('/style.css?v=refine-20261130', '/style.css?v=seo-sitewide-20261130')
        pages[path] = h
    css = out / 'style.css'
    css.write_text(css.read_text(encoding='utf-8') + '''
.visual-steps .visual-step-title{display:block;font-family:Montserrat,Arial,sans-serif;font-size:18px;line-height:1.4;margin:14px 0 8px;color:#5B2D82;letter-spacing:-.025em}
.card h2{font-size:23px;line-height:1.3;letter-spacing:-.025em;margin:14px 0}
@media(max-width:760px){.visual-steps .visual-step-title{margin-top:0}.card h2{font-size:23px}}
''', encoding='utf-8')
