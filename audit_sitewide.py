"""Whole-site emitted-HTML audit: graph reachability, assets, metadata and semantics."""
from pathlib import Path
from html.parser import HTMLParser
from html import unescape
from urllib.parse import urlsplit, unquote
from collections import deque
import json, re, xml.etree.ElementTree as ET, csv

ROOT = Path(__file__).parent
OUT = ROOT / 'dist'
BASE = 'https://herstrengthguide.com'


class Tags(HTMLParser):
    def __init__(self, text):
        super().__init__(); self.tags = []; self.feed(text)
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


htmls = {'/' + p.relative_to(OUT).as_posix().removesuffix('index.html'): p.read_text(encoding='utf-8') for p in OUT.rglob('index.html')}
ids = {p: set(re.findall(r'\bid="([^"]+)"', h)) for p, h in htmls.items()}
errors, warnings, rows = [], [], []
graph = {p: set() for p in htmls}
titles, descriptions = [], []
for path, h in htmls.items():
    tags = Tags(h).tags
    title = re.findall(r'<title>(.*?)</title>', h, re.S)
    meta = [a.get('content') for t, a in tags if t == 'meta' and a.get('name') == 'description']
    canon = [a.get('href') for t, a in tags if t == 'link' and a.get('rel') == 'canonical']
    issues = []
    if len(title) != 1 or not title[0].strip(): issues.append('title_count')
    if len(meta) != 1 or not meta[0]: issues.append('description_count')
    if canon != [BASE + path]: issues.append('canonical')
    if '<html lang="en"' not in h: issues.append('language')
    if len(re.findall('<h1[ >]', h)) != 1: issues.append('h1_count')
    if len(re.findall(r'\bid="([^"]+)"', h)) != len(ids[path]): issues.append('duplicate_ids')
    main = re.search(r'<main[^>]*>(.*?)</main>', h, re.S)[1]
    previous = 0
    for level, text in re.findall(r'<h([1-6])[^>]*>(.*?)</h\1>', main, re.S):
        level = int(level)
        if previous and level > previous + 1: issues.append('heading_jump:' + re.sub('<[^>]+>', '', text))
        previous = level
    image_count = 0
    for tag, attrs in tags:
        target = attrs.get('href') if tag in ['a', 'link'] else attrs.get('src') if tag in ['img', 'script'] else None
        if tag == 'img':
            image_count += 1
            if not attrs.get('alt', '').strip(): issues.append('missing_image_alt')
            if not attrs.get('width') or not attrs.get('height'): warnings.append({'path': path, 'issue': 'image_dimensions', 'src': attrs.get('src')})
        if not target: continue
        parsed = urlsplit(unescape(target))
        if parsed.scheme and parsed.netloc != 'herstrengthguide.com':
            if tag == 'a' and 'amazon.com/dp/' in target:
                if attrs.get('data-source') != 'amazon-listing' and not {'sponsored', 'nofollow'} <= set(attrs.get('rel', '').split()): issues.append('affiliate_rel')
            continue
        if parsed.scheme not in ['', 'https']: continue
        destination = unquote(parsed.path) or path
        if not destination.startswith('/'): continue
        resource = OUT / destination.lstrip('/')
        if destination.endswith('/'): resource = resource / 'index.html'
        if not resource.is_file(): issues.append('broken_resource:' + target)
        if parsed.fragment and destination in ids and unquote(parsed.fragment) not in ids[destination]: issues.append('broken_fragment:' + target)
        if tag == 'a' and destination in graph: graph[path].add(destination)
    for term in ['G-D07NWMQE7W', 'zdr3xzsnwm']:
        if h.count(term) != (2 if term.startswith('G-') else 1): issues.append('tracking_load_count:' + term)
    if not any(t == 'meta' and a.get('name') == 'viewport' for t, a in tags): issues.append('viewport')
    if not any(t == 'link' and a.get('rel') == 'icon' for t, a in tags): issues.append('favicon')
    blocks = [json.loads(b) for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)]
    entities = []
    for block in blocks: entities.extend(block.get('@graph', [block]))
    entity_ids = [g.get('@id') for g in entities]
    if len(entity_ids) != len(set(entity_ids)): issues.append('duplicate_schema_ids')
    if any(g.get('@type') in ['Product', 'Offer', 'Review', 'AggregateRating', 'Dataset', 'Person'] for g in entities): issues.append('unsupported_schema')
    if re.search(r'noindex', ' '.join(a.get('content', '') for t, a in tags if t == 'meta' and a.get('name') == 'robots'), re.I): issues.append('unexpected_noindex')
    title_text = unescape(title[0]); titles.append(title_text); descriptions.extend(meta)
    if len(title_text) > 65: warnings.append({'path': path, 'issue': 'long_title_review', 'characters': len(title_text)})
    if len(meta[0]) < 120 or len(meta[0]) > 170: warnings.append({'path': path, 'issue': 'description_length_review', 'characters': len(meta[0])})
    article = re.search(r'<article class="article">(.*?)</article>', main, re.S)
    text = ' '.join(unescape(re.sub('<[^>]*>', ' ', article[1] if article else main)).split())
    rows.append({'path': path, 'title': title_text, 'h1': unescape(re.search('<h1>(.*?)</h1>', h, re.S)[1]), 'title_characters': len(title_text), 'description_characters': len(meta[0]), 'main_or_article_words': len(text.split()), 'images': image_count, 'internal_destinations': len(graph[path]), 'schema': ', '.join(g['@type'] for g in entities), 'issues': '; '.join(issues)})
    errors.extend({'path': path, 'issue': issue} for issue in issues)
if len(titles) != len(set(titles)): errors.append({'issue': 'duplicate_titles'})
if len(descriptions) != len(set(descriptions)): errors.append({'issue': 'duplicate_descriptions'})
sitemap = {node.text.removeprefix(BASE) for node in ET.parse(OUT / 'sitemap.xml').getroot().iter() if node.tag.endswith('}loc')}
if sitemap != set(htmls): errors.append({'issue': 'sitemap_inventory_mismatch'})
visited, queue = {'/'}, deque(['/'])
while queue:
    for target in graph[queue.popleft()]:
        if target not in visited: visited.add(target); queue.append(target)
if visited != set(htmls): errors.append({'issue': 'unreachable_pages', 'pages': sorted(set(htmls) - visited)})
report = {'date': '2026-11-30', 'pages': len(htmls), 'reachable_from_home': len(visited), 'local_assets': len([p for p in OUT.rglob('*') if p.is_file() and p.suffix != '.html']), 'errors': errors, 'review_notes': warnings, 'page_inventory': rows, 'limits': ['Static HTML checks do not validate browser layout/Core Web Vitals', 'No new GSC/GA reports or paid keyword data were obtained', 'No search-ranking or CTR benefit is inferred from checks']}
(ROOT / 'docs/sitewide-seo-audit-20261130.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
with (ROOT / 'docs/sitewide-page-inventory-20261130.csv').open('w', encoding='utf-8-sig', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys()); writer.writeheader(); writer.writerows(rows)
print(json.dumps({k: v for k, v in report.items() if k not in ['page_inventory', 'limits']}))
raise SystemExit(bool(errors))
