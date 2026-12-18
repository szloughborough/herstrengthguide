"""Regression checks for audited articles, navigation, evidence and versions."""
from pathlib import Path
from html import unescape
import re, json
from protein_revision import PATH, TITLE, DESCRIPTION, SOURCES
from protein_cluster_review import SWEET, TYPES, REVIEW
from content_gap_refresh import META, DATE

root = Path(__file__).parent
reports = []
plain = lambda text: ' '.join(unescape(re.sub('<[^>]+>', ' ', text)).split())
for route in [PATH, SWEET, TYPES, REVIEW]:
    html = (root / 'dist' / route.strip('/') / 'index.html').read_text(encoding='utf-8')
    body = re.search(r'<article class="article(?: [^"]*)?">(.*?)</article>', html, re.S)[1]
    ids = re.findall(r'\bid="([^"]+)"', html)
    assert len(ids) == len(set(ids)), (route, 'duplicate anchors')
    for fragment in re.findall('href="#([^"]+)"', html):
        assert fragment in ids, (route, fragment)
    for target in re.findall('href="(/[^"#?]*)(?:#[^"]*)?"', body):
        assert (root / 'dist' / target.strip('/') / 'index.html').is_file(), (route, target)
    assert all(term in html for term in ['G-D07NWMQE7W', 'zdr3xzsnwm', 'datetime="'+DATE+'"'])
    assert 'rel="canonical" href="https://herstrengthguide.com' + route + '"' in html
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    assert len(blocks) == (2 if route == SWEET else 1)
    graph = []
    for block in blocks:
        entity = json.loads(block)
        graph.extend(entity.get('@graph', [entity]))
    assert not any(g['@type'] in ['Product', 'Offer', 'Review', 'AggregateRating', 'Dataset'] for g in graph)
    articles = [g for g in graph if g['@type'] == 'Article']
    for article in articles:
        assert 'datePublished' not in article
        assert article['author']['@id'] == 'https://herstrengthguide.com/#publisher'
        assert all(source in html for source in article['citation'])
    if route == PATH:
        assert unescape(re.search('<title>(.*?)</title>',html)[1]) == META[route][0]
        assert unescape(re.search('<meta name="description" content="([^"]*)"',html)[1]) == META[route][1]
        assert all(fragment in ids for fragment in ['protein-powder-scenarios','first-protein-purchase'])
        assert all('section-' + str(i) in ids for i in range(1, 10))
        assert body.count('<table ') == 1 and body.count('id="protein-cost"') == 1
        assert all(source in html for source in SOURCES)
        assert 'protein powder for women over 40' in plain(body).lower()[:1000]
        assert '/gap-tools.js?v=1' in html and 'class="guide-visual"' in body
    if route == SWEET:
        assert all('section-' + str(i) in ids for i in range(1, 8))
        assert 'id="sweetener-check" data-clarity-mask="true"' in body
        assert 'id="ingredient-text"' in body and '/gap-tools.js?v=1' in html
        assert 'The short answer' not in body and 'YOUR DECISION MAP' not in body
        assert 'Explore individual product profiles' not in html
        faq = next(g for g in graph if g['@type'] == 'FAQPage')
        assert len(faq['mainEntity']) == 2
        assert all(40 <= len(q['acceptedAnswer']['text'].split()) <= 60 for q in faq['mainEntity'])
    if route == TYPES:
        table = re.search(r'<table id="comparison">(.*?)</table>', body, re.S)[1]
        assert len(re.findall('data-type=', table)) == 5
        assert len(re.findall('data-type="dairy"', table)) == 3
        assert 'data-type="egg"' in table and '>Showing 5 protein types</p>' in body
        assert 'comparison of three options' not in body
        assert unescape(re.search('<title>(.*?)</title>', html)[1]) == META[route][0]
        assert unescape(re.search('<h1>(.*?)</h1>', body)[1]) == META[route][0]
        assert body.count('<table') == 4
        assert body.count('href="/guides/choosing-protein/"') == 1
        assert len(articles) == 1
    if route == REVIEW:
        assert all(x in body for x in ['814784024295', '750g', '375g', '19g', '25g'])
        assert 'sponsored' not in body and 'levanta' not in body
        assert not re.search(r'<img[^>]+B07176RL5T', body), '375g image must not represent 750g'
        assert len(next(g for g in graph if g['@type'] == 'FAQPage')['mainEntity']) == 3
    if route != PATH:
        from cluster_exact_changes import SMALL
        for target, label in re.findall(r'<a href="([^"]+)">(.*?)</a>', html, re.S):
            if target in [SMALL, REVIEW]:
                assert ('375g' if target == SMALL else '750g') in plain(label), (route, label)
    reports.append({'url': route, 'article_words': len(plain(body).split()), 'toc_links': len(re.findall('href="#', html)), 'schema': [g['@type'] for g in graph]})
browser_path=root/'docs/content-gap-browser-20261211.json'
browser=json.loads(browser_path.read_text(encoding='utf-8')) if browser_path.exists() else {}
report = {'pages': reports, 'errors': [], 'browser_visual_qa': {'report': str(browser_path), 'completed': len(browser.get('captures',[]))==18 and browser.get('errors')==[]}, 'faq': 'Two visible sweetener Q&As marked in a separate FAQPage block per explicit change set; no Google rich-result claim'}
(root / 'docs/protein-cluster-qa-20261211.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps(report))
