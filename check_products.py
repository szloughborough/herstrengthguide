from pathlib import Path
import json,re
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.tags=[]
 def handle_starttag(self,t,a):self.tags.append((t,dict(a)))
out=Path('website/dist');errors=[];htmls=list(out.rglob('*.html'));affiliates={};inbound={}
for f in htmls:
 s=Parser();s.feed(f.read_text(encoding='utf-8'));path='/'+f.relative_to(out).as_posix().replace('index.html','')
 if sum(t=='h1' for t,a in s.tags)!=1:errors.append([path,'H1 count'])
 for t,a in s.tags:
  u=a.get('href') or a.get('src')
  if not u:continue
  p=urlsplit(u)
  if u.startswith('/'):
   dest=out/unquote(p.path).lstrip('/');dest=dest/'index.html' if p.path.endswith('/') else dest
   if not dest.exists():errors.append([path,'broken local',u])
   if '/products/' in p.path:inbound.setdefault(p.path,set()).add(path)
  if t=='a' and 'sponsored' in a.get('rel',''):
   m=re.search(r'/dp/([A-Z0-9]{10})',u)
   if not m:errors.append([path,'bad purchase destination'])
   else:affiliates.setdefault(m[1],[]).append(path)
report={'pages':len(htmls),'product_details':len(list((out/'products').glob('*/index.html'))),'affiliate_products':len(affiliates),'purchase_entries':sum(map(len,affiliates.values())),'errors':errors,'products_with_inbound':len([u for u in inbound if u!='/products/']),'browser':'Historical 390px check only; current product refresh has no new screenshot verification','affiliate_verification':'Previous redirect verification covered 8 Levanta products; current emitted ASINs/rel checked; order attribution not tested'}
Path('website/docs/expansion-qa.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2))
