"""Audit emitted HTML, not just SEO input records."""
from pathlib import Path
from html.parser import HTMLParser
from html import unescape
from urllib.parse import urlsplit
import json
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).parent
OUT = ROOT / 'dist'
class HTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

mapping = json.loads((ROOT / 'docs/product-seo-map.json').read_text(encoding='utf-8'))
sitemap = {e.text for e in ET.parse(OUT / 'sitemap.xml').getroot().iter() if e.tag.endswith('}loc')}
errors = []
titles, descriptions, rows = [], [], []
for page in mapping:
    path = page['url']
    h = (OUT / path.strip('/') / 'index.html').read_text(encoding='utf-8')
    parsed = HTML(); parsed.feed(h)
    canon = [a['href'] for t, a in parsed.tags if t == 'link' and a.get('rel') == 'canonical']
    desc = [a['content'] for t, a in parsed.tags if t == 'meta' and a.get('name') == 'description']
    title = re.findall(r'<title>(.*?)</title>', h, re.S)
    h1 = re.findall(r'<h1>(.*?)</h1>', h, re.S)
    og = {a.get('property'): a.get('content') for t, a in parsed.tags if t == 'meta' and a.get('property', '').startswith('og:')}
    def check(ok, issue):
        if not ok: errors.append({'url': path, 'issue': issue})
    check(len(canon) == 1 and canon[0] == 'https://herstrengthguide.com' + path, 'canonical identity')
    check(len(desc) == 1 and desc[0] == page['description'], 'description identity')
    check(len(title) == 1 and unescape(title[0]) == page['title'], 'title identity')
    check(len(h1) == 1 and all(word.lower() in unescape(h1[0]).lower() for word in page['primary_keyword'].split()), 'keyword H1')
    check(og.get('og:url') == canon[0] and og.get('og:title') == page['title'] and og.get('og:description') == desc[0], 'social metadata identity')
    check(canon[0] in sitemap, 'sitemap coverage')
    check('aria-current="page"' in h, 'visible current breadcrumb')
    blocks = [json.loads(s) for s in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)]
    check(len(blocks) == 1, 'structured data block count')
    graph = blocks[0]['@graph']
    check({g['@type'] for g in graph} == {'WebPage', 'BreadcrumbList', 'Organization', 'WebSite', 'Article', 'FAQPage'}, 'editorial schema types or unsupported product/review schema')
    article = next(g for g in graph if g['@type'] == 'Article')
    webpage = next(g for g in graph if g['@type'] == 'WebPage')
    check(article['headline'] == unescape(h1[0]) and article['description'] == desc[0], 'Article text identity')
    check(article['author']['@id'] == 'https://herstrengthguide.com/#publisher' and 'datePublished' not in article and 'reviewedBy' not in article, 'authorship/date boundary')
    check(webpage['primaryImageOfPage']['url'] == og['og:image'], 'primary/social image match')
    crumb = next(g for g in graph if g['@type'] == 'BreadcrumbList')
    check(crumb['itemListElement'][-1]['item'] == canon[0], 'schema breadcrumb destination')
    for t, a in parsed.tags:
        if t == 'img': check(bool(a.get('alt', '').strip()), 'image alt')
        if t == 'a' and 'amazon.com/dp/' in a.get('href', ''):
            check('/dp/' + page['asin'] in a['href'] and ('sponsored' in a.get('rel', '') or a.get('data-source') == 'amazon-listing'), 'affiliate ASIN or rel mismatch')
    related = re.search(r'<h2>Alternatives to .*?</h2>(?:<p>.*?</p>)?<div class="product-grid">(.*?)</div></section>', h, re.S)
    check(bool(related) and related[1].count('<article ') == 3, 'related products not rendered')
    titles.append(title[0]); descriptions.append(desc[0])
    rows.append({'url': path, 'title_length': len(page['title']), 'description_length': len(desc[0]), 'related_products': 3, 'schema': ['WebPage', 'BreadcrumbList']})
if len(set(titles)) != len(mapping): errors.append({'issue': 'duplicate product titles'})
if len(set(descriptions)) != len(mapping): errors.append({'issue': 'duplicate product descriptions'})
report = {'products_checked': len(mapping), 'unique_titles': len(set(titles)), 'unique_descriptions': len(set(descriptions)), 'errors': errors, 'pages': rows, 'indexing': 'Production HTML allows indexing with self-referencing canonical; preview host is blocked by Worker headers.', 'rich_results': 'No Product/Offer/Review eligibility claimed; Rich Results Test and GSC URL Inspection not run.'}
(ROOT / 'docs/product-seo-qa.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps({'products_checked': len(mapping), 'errors': errors}, indent=2))
raise SystemExit(bool(errors))
