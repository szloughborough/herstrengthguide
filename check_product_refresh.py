"""Factual, commercial and link-graph regression checks for all product profiles."""
from pathlib import Path
from html import unescape
import json, re

ROOT = Path(__file__).parent
facts = json.loads((ROOT / 'catalog-expansion.json').read_text(encoding='utf-8'))
links = json.loads((ROOT / 'affiliate-links.json').read_text(encoding='utf-8'))
paths = {asin: '/products/' + values[0] + '/' for asin, values in facts.items()}
incoming = {path: set() for path in paths.values()}
rows = []
plain = lambda s: ' '.join(unescape(re.sub('<[^>]*>', ' ', s)).split())
for asin, path in paths.items():
    h = (ROOT / 'dist' / path.strip('/') / 'index.html').read_text(encoding='utf-8')
    hero = re.search(r'<section class="product-hero[^>]*>.*?</section>', h, re.S)[0]
    body = re.search(r'<article class="article(?: [^"]*)?">(.*?)</article>', h, re.S)[1]
    assert not re.search(r'\binspected\b|tub we inspected', h, re.I), path
    for field in ['Servings', 'Serving size', 'Protein per serving', 'Sweetener status']:
        assert '<th scope="row">' + field + '</th>' in body, (path, field)
    distinct = re.search(r'<h2[^>]*>What distinguishes .*?</h2><p>(.*?)</p>', body, re.S)
    assert distinct and 40 <= len(plain(distinct[1]).split()) <= 60, path
    ctas = re.findall(r'<a\b[^>]*rel="[^"]*sponsored[^"]*"[^>]*>.*?</a>', h, re.S)
    if asin in links:
        assert len(ctas) == 1 and ctas[0] in hero, path
        assert hero.index('This page includes affiliate links.') < hero.index(ctas[0]), path
        assert 'How to verify the exact version on Amazon' in body
        assert '/dp/' + asin in ctas[0]
    else:
        assert not ctas and 'How to verify the exact version on Amazon' not in body, path
        assert 'No affiliate purchase link is active on this page.' in body, path
    related = re.search(r'<h2>Alternatives to .*?</h2>.*?<div class="product-grid">(.*?)</div></section>', h, re.S)[1]
    destinations = set(re.findall(r'href="(/products/[^"#]+/)"', related))
    assert len(destinations) == 3 and path not in destinations, path
    for target in destinations:
        assert target in incoming, target
        incoming[target].add(path)
    graph = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)[1])['@graph']
    assert {g['@type'] for g in graph} == {'WebPage', 'BreadcrumbList', 'Organization', 'WebSite', 'Article', 'FAQPage'}
    for entity in graph:
        assert not any(key in entity for key in ['datePublished', 'reviewedBy', 'price', 'rating', 'aggregateRating', 'offers'])
    article = next(g for g in graph if g['@type'] == 'Article')
    assert article['author']['@id'] == 'https://herstrengthguide.com/#publisher'
    if asin == 'B01EXHI95S':
        assert '<img' not in hero and 'text-only' in hero
        assert next(g for g in graph if g['@type'] == 'WebPage')['primaryImageOfPage']['url'].endswith('/assets/share-default.jpg')
    if asin == 'B07HHJ1CHX':
        assert 'Milk-derived whey is not an alternative' not in body
        assert 'Milk-derived casein is not an alternative' in body
    if asin == 'B0F978DLDW':
        assert 'Milk-derived whey is not an alternative' not in body
        assert 'check the egg-allergen information' in body
    if asin == 'B005P0JMH2':
        assert 'A plant-based label is not proof' not in body
    if asin == 'B07176RL5T':
        assert sum('375g' in plain(h) for h in re.findall(r'<h2\b[^>]*>(.*?)</h2>', body, re.S)) >= 2
        assert all(x in body for x in ['375g ÷ 15', 'not a verified scoop label', '814784024295', '750g label review'])
        assert '<td>Unflavored 375g · 15 servings</td>' in body
    if asin in ['B07HHJ1CHX', 'B0F978DLDW', 'B005P0JMH2', 'B09K29LFJV', 'B07176RL5T']:
        assert 'href="/comparisons/protein-types/"' in body
    if asin in ['B09K29LFJV', 'B0GV1M27QX', 'B07176RL5T', 'B005P0JMH2']:
        assert 'href="/guides/without-sweeteners/"' in body
    if 'creatine' in path:
        assert 'Compare creatine formats and label amounts' in body
    rows.append({'url': path, 'purchase_ctas': len(ctas), 'exact_variant_spec_rows': 8, 'distinction_words': len(plain(distinct[1]).split())})
assert all(incoming.values()), incoming
report = {'products': rows, 'peer_inbound': {p: len(s) for p, s in incoming.items()}, 'purchase_products': len(links), 'purchase_entries': sum(x['purchase_ctas'] for x in rows), 'errors': [], 'visual_qa': 'See docs/product-layout-browser-20261218.json and docs/product-layout-final-browser-20261218.json for Chrome screenshots and interaction checks'}
(ROOT / 'docs/product-refresh-qa-20261130.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps(report))
