from pathlib import Path
from html import unescape
import re,json,xml.etree.ElementTree as ET
root=Path('website');errors=[];descs=[];files=list((root/'dist').rglob('index.html'));faq=0;articles=0
for f in files:
 h=f.read_text(encoding='utf-8');path='/'+f.relative_to(root/'dist').as_posix().replace('index.html','');url='https://herstrengthguide.com'+path
 d=re.findall('<meta name="description" content="([^\"]*)"',h);assert len(d)==1;descs+=d
 assert len(re.findall('<h1[ >]',h))==1
 assert re.findall('<link rel="canonical" href="([^\"]+)"',h)==[url]
 assert 'Development preview' not in h
 for field in ['og:title','og:description','og:url','og:image','twitter:card']:assert h.count('"'+field+'"')==1
 blocks=re.findall(r'<script type="application/ld\+json">(.*?)</script>',h,re.S);assert len(blocks)==(2 if path=='/guides/without-sweeteners/' else 1)
 graph=[]
 for block in blocks:
  entity=json.loads(block);graph.extend(entity.get('@graph',[entity]))
 types={x['@type'] for x in graph};assert {'WebPage','WebSite','Organization'}<=types
 assert len([g['@id'] for g in graph])==len(set(g['@id'] for g in graph))
 assert not {'Product','Offer','Review','AggregateRating'}&types
 for g in graph:
  if g['@type']=='Article':articles+=1;assert 'datePublished' not in g
  if g['@type']=='FAQPage':
   faq+=1
   text=lambda x:' '.join(unescape(re.sub('<[^>]+>',' ',x)).split())
   if path=='/guides/without-sweeteners/':
    visible=[(text(q),text(a)) for q,a in re.findall(r'<h2 id="(?:stevia-free-vs-unsweetened|unflavored-expectations)">(.*?)</h2>\s*<p>(.*?)</p>',h,re.S)]
   else:visible=[(text(q),text(a)) for q,a in re.findall(r'<details[^>]*>\s*<summary>(.*?)</summary>(.*?)</details>',h,re.S)]
   assert [(x['name'],x['acceptedAnswer']['text']) for x in g['mainEntity']]==visible
assert len(set(descs))==len(files)
sm=ET.parse(root/'dist/sitemap.xml').getroot();assert len(sm)==len(files)
assert all(any(x.tag.endswith('lastmod') for x in e) for e in sm)
report={'pages':len(files),'unique_descriptions':len(set(descs)),'schema_pages':len(files),'article_pages':articles,'matching_faq_pages':faq,'sitemap_lastmod':len(sm),'errors':errors,'limitations':['No verified individual author or clinical reviewer supplied','Original publication dates unknown, omitted','Product rich-result markup omitted without eligible offers/reviews','Google Rich Results Test and social debuggers not run']}
(root/'docs/audit-fix-qa.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report))
