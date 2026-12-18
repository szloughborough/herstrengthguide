"""Product-page SEO built from the same exact-variant facts as the HTML."""
from pathlib import Path
from html import escape
import json
import re

BASE = 'https://herstrengthguide.com'
ROOT = Path(__file__).parent

def apply(pages, out):
    facts = json.loads((ROOT / 'catalog-expansion.json').read_text(encoding='utf-8'))
    products = {p['asin']: p for p in json.loads((ROOT / 'products.json').read_text(encoding='utf-8'))}
    mapping = []
    for asin, x in facts.items():
        slug, name, variant, kind = x[:4]
        path = '/products/' + slug + '/'
        h = pages[path]
        short = name.replace('Legion ', '').replace('Sunwarrior ', '').replace('Natural Factors ', '').replace('NATURELO ', '')
        # Specific model/variant queries belong here; broad needs belong to guides.
        keyword = name + ' ' + variant.split(' · ')[0]
        title_name = {'B0F7J5CC4X': 'Legion Whey Concentrate', 'B01EXHI95S': 'Legion Whey+', 'B0D64HBCQF': 'Legion Creatine', 'B09MR5D5YS': 'Sunwarrior Creatine'}.get(asin, name)
        title = title_name + ': ' + variant.split(' · ')[0] + ' Guide | Her Strength Guide'
        desc = f'Explore {name} in {variant.lower()}. Compare its format, who it may suit, label limitations and alternatives before buying.'
        if len(desc) > 165:
            desc = f'{name}, {variant.lower()}: compare the format, dietary fit, label limitations and alternatives before deciding whether to buy.'
        if len(desc) < 140:
            desc += ' Read the version notes.'
        h1_text = name + ' — ' + variant.split(' · ')[0]
        if asin == 'B07176RL5T':
            keyword = name + ' Unflavored 375g'
            title = name + ': Unflavored 375g Guide | Her Strength Guide'
            h1_text = name + ' — Unflavored 375g (15 Servings)'
            desc = 'Explore Sunwarrior Warrior Blend Unflavored 375g (15 servings): compare the label, dietary fit and limitations, and distinguish it from the 750g package.'
        url = BASE + path
        h = re.sub(r'<title>.*?</title>', '<title>' + escape(title) + '</title>', h, flags=re.S)
        h = re.sub(r'<meta name="description" content="[^"]*">', '', h)
        h = re.sub(r'<link rel="canonical"[^>]*>', '', h)
        h = re.sub(r'<meta (?:property="og:[^"]+"|name="twitter:[^"]+")[^>]*>', '', h)
        h = re.sub(r'<h1>.*?</h1>', '<h1>' + escape(h1_text) + '</h1>', h, count=1, flags=re.S)
        # Replace the old generic label and add the exact product as the current crumb.
        crumb = '<nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/products/">Product library</a> / <span aria-current="page">' + escape(name) + '</span></nav>'
        h = re.sub(r'<div class="breadcrumb">.*?</div>', crumb, h, count=1, flags=re.S)
        headings = {
            'Who might consider it?': f'Who might consider {name}?',
            'What distinguishes it?': f'What distinguishes {short}?',
            'When to choose something else': f'When {short} may not fit',
            'How to compare it': f'Comparing this {short} version',
            'Key specifications': f'{short} specifications',
            'Features and practical use': f'Using {short} in your routine',
            'Important limitations': f'{short}: label and version limitations',
            'Price and product availability': f'{short} price and availability',
            'Check the current offer': f'Check the {short} offer',
            'Before you buy': f'Before buying {short}',
            'Questions about this version': f'{short} questions',
            'References and related reading': f'{short} sources and buying guides',
            'Related product profiles': f'Alternatives to {short}',
        }
        for old, new in headings.items():
            h = h.replace('<h2>' + old + '</h2>', '<h2>' + escape(new) + '</h2>')
        # Rendered source information is the boundary for this markup. No Product
        # rich-result block until exact offers or eligible reviews are established.
        crumbs = [('Home', '/'), ('Product library', '/products/'), (name, path)]
        graph = [
            {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': title,
             'description': desc, 'inLanguage': 'en-US', 'breadcrumb': {'@id': url + '#breadcrumb'},
             'isPartOf': {'@type': 'WebSite', '@id': BASE + '/#website', 'url': BASE + '/', 'name': 'Her Strength Guide'}},
            {'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [
                {'@type': 'ListItem', 'position': i, 'name': label, 'item': BASE + p}
                for i, (label, p) in enumerate(crumbs, 1)]},
        ]
        meta = '<link rel="canonical" href="' + url + '"><meta name="description" content="' + escape(desc, quote=True) + '">'
        values = {'og:type': 'website', 'og:site_name': 'Her Strength Guide', 'og:locale': 'en_US', 'og:title': title, 'og:description': desc, 'og:url': url}
        image = products[asin].get('image')
        if image:
            values.update({'og:image': BASE + '/assets/' + image, 'og:image:alt': name + ' — ' + variant})
            graph[0]['primaryImageOfPage'] = {'@type': 'ImageObject', 'url': BASE + '/assets/' + image}
        for key, value in values.items():
            meta += '<meta property="' + key + '" content="' + escape(value, quote=True) + '">'
        for key, value in {'twitter:card': 'summary', 'twitter:title': title, 'twitter:description': desc, **({'twitter:image': BASE + '/assets/' + image} if image else {})}.items():
            meta += '<meta name="' + key + '" content="' + escape(value, quote=True) + '">'
        meta += '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('<', '\\u003c') + '</script>'
        h = h.replace('</head>', meta + '</head>')
        # A product-specific contextual route back to its need-based guide.
        guide = '/guides/creatine-basics/' if 'creatine' in slug else '/guides/choosing-protein/'
        h = h.replace('<h2>' + escape(headings['Key specifications']) + '</h2>', '<p>Still choosing a format? <a href="' + guide + '">' + ('Compare creatine formats and label amounts' if 'creatine' in slug else 'Compare protein sources and dietary preferences') + '</a> before choosing ' + escape(short) + '.</p><h2>' + escape(headings['Key specifications']) + '</h2>')
        pages[path] = h
        mapping.append({'asin': asin, 'url': path, 'primary_keyword': keyword, 'intent': 'Exact product and variant buying information', 'broad_intent_owner': guide, 'title': title, 'description': desc, 'keyword_source': 'Verified product identity; no new search-volume claim', 'indexing': 'production_index_follow', 'schema': ['WebPage', 'BreadcrumbList', 'Organization', 'WebSite', 'Article', 'FAQPage'], 'Product_schema_omitted': 'No verified current priced offer or eligible visible review'})
    # An existing 750g label review has a different exact-package intent.
    review_path = '/reviews/warrior-blend-unflavored/'
    r = pages[review_path]
    r = re.sub(r'<title>.*?</title>', '<title>Sunwarrior Warrior Blend Unflavored 750g Label Review</title>', r, flags=re.S)
    r = re.sub(r'<h1>.*?</h1>', '<h1>Sunwarrior Warrior Blend Unflavored — 750g Label Review</h1>', r, count=1, flags=re.S)
    r = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="A published-label review of Sunwarrior Warrior Blend Unflavored 750g. Examine the reference package, nutrition limitations and differences from the 375g version.">', r)
    r = r.replace('</main>', '<p class="note">Comparing the smaller tub? See the <a href="/products/sunwarrior-warrior-blend-unflavored/">Warrior Blend Unflavored 375g product guide</a>. The packages are assessed separately.</p></main>')
    pages[review_path] = r
    # The library must not inherit the editorial-policy page description.
    h = pages['/products/']
    h = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Compare protein and creatine product guides for women starting strength training after 40. Explore sources, flavors, dietary fit and label limitations.">', h)
    pages['/products/'] = h
    (ROOT / 'docs/product-seo-map.json').write_text(json.dumps(mapping, indent=2, ensure_ascii=False), encoding='utf-8')

    css = out / 'style.css'
    css.write_text(css.read_text(encoding='utf-8') + '\nnav.breadcrumb{display:block;line-height:1.8;margin-top:16px;overflow-wrap:anywhere}nav.breadcrumb a{font-size:inherit}nav.breadcrumb span{color:#5B2D82}', encoding='utf-8')
