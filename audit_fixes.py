from pathlib import Path
from html import escape,unescape
from urllib.parse import urlsplit
import re,json,hashlib
BASE='https://herstrengthguide.com'
DATE='2026-11-30'
DESCS={
'/guides/':'Browse beginner strength-training, protein and creatine guides for women over 40. Find preparation checklists, label comparisons and practical decision tools.',
'/comparisons/protein-types/':'Compare five protein sources — whey concentrate, whey isolate, casein, egg and plant — by label facts, not taste tests.',
'/our-approach/':'How Her Strength Guide researches supplements: exact-package checks, original sources, evidence limitations, affiliate links and updates for women over 40.',
'/authors/':'Understand who publishes Her Strength Guide, the limits of its desk research and how to inspect sources, editorial methods and documented content revisions.',
'/start-here/':'Find a reading path for strength training, protein and creatine after 40. Three questions about your goals and dietary preferences, with no account required.',
'/reviews/':'Explore published-information product assessments for women over 40. Check exact versions, ingredient sources and limitations before comparing supplements.',
'/contact/':'Prepare a correction or question for Her Strength Guide: identify the page, exact statement and original source. Public contact-channel availability is explained.',
'/disclosure/':'Read how affiliate links support Her Strength Guide, how commercial relationships are disclosed and why product suitability comes before commission comparisons.',
'/privacy/':'Learn about Google Analytics 4, Microsoft Clarity, cookies and external links on Her Strength Guide, including the current site features and privacy limitations.'}

def apply(pages,out):
 root=Path(__file__).parent
 extra=json.loads((root/'audit-content.json').read_text(encoding='utf-8'))
 for path,body in extra.items():
  pages[path]=pages[path].replace('</article>',body+'</article>',1)
  if body not in pages[path]:pages[path]=pages[path].replace('</main>', '<article class="article">'+body+'</article></main>',1)
 from protein_cluster_review import apply as review_protein_cluster
 review_protein_cluster(pages)
 from cluster_exact_changes import apply as apply_cluster_exact
 apply_cluster_exact(pages,out)
 from sitewide_seo import apply as apply_sitewide_seo
 apply_sitewide_seo(pages,out)
 from content_gap_refresh import apply as apply_content_gap, META as GAP_META, REVISED as GAP_REVISED, SOURCES as GAP_SOURCES
 apply_content_gap(pages)
 from article_images import apply as apply_article_images
 apply_article_images(pages,out)
 DESCS.update({p: meta[1] for p, meta in GAP_META.items()})
 # Original share artwork, not a product photograph or an endorsement.
 from PIL import Image,ImageDraw,ImageFont
 image=Image.new('RGB',(1200,630),'#FAF7F2');draw=ImageDraw.Draw(image)
 draw.rounded_rectangle((60,65,160,165),radius=20,fill='#5B2D82')
 font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',64);small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',32)
 draw.text((84,76),'H',font=font,fill='white');draw.text((60,235),'Her Strength Guide',font=font,fill='#5B2D82');draw.text((60,340),'Strength & supplement guides for women 40+',font=small,fill='#2D2A32');draw.line((60,440,400,440),fill='#F97B8B',width=10)
 image.save(out/'assets/share-default.jpg',quality=88)
 statefile=root/'docs/page-revisions.json';state=json.loads(statefile.read_text(encoding='utf-8')) if statefile.exists() else {}
 descriptions=[];report=[]
 for path,h in list(pages.items()):
  h=h.replace(' · Development preview','').replace('for this development preview','on this site').replace('This development preview','This site')
  h=h.replace('Privacy in this preview.','Privacy and analytics.').replace('A production privacy notice and operator contact details must be finalized before public launch.','Operator contact details are not currently published. This notice describes the analytics and site features currently in use.').replace('We do not invent professional qualifications, portraits or testimonials. Named author and reviewer biographies will be added only when their roles and credentials can be verified.','Research methods, source links and limitations are documented so readers can inspect how each guide was prepared.')
  if path in DESCS:h=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="'+escape(DESCS[path],quote=True)+'">',h)
  title=unescape(re.search('<title>(.*?)</title>',h,re.S)[1]);desc=unescape(re.search('<meta name="description" content="([^"]*)"',h)[1]);descriptions.append(desc)
  # Original source links are not paid endorsements. Existing sponsored rel is preserved.
  def external(m):
   tag=m[0];url=unescape(re.search(r'href="([^"]+)"',tag)[1]);host=urlsplit(url).hostname
   if host and host not in ['herstrengthguide.com','www.herstrengthguide.com']:
    old=re.search(r'rel="([^"]*)"',tag);rel=set(old[1].split() if old else []);rel.add('noopener')
    if 'amazon.com/dp/' in url:rel.update(['sponsored','nofollow'])
    tag=re.sub(r' rel="[^"]*"','',tag);tag=tag[:-1]+' rel="'+' '.join(sorted(rel))+'">'
   return tag
  h=re.sub(r'<a\b[^>]*href="https?://[^"]+"[^>]*>',external,h)
  oldblocks=re.findall(r'<script type="application/ld\+json">(.*?)</script>',h,re.S)
  graph=[]
  for block in oldblocks:graph.extend(json.loads(block).get('@graph',[]))
  h=re.sub(r'<script type="application/ld\+json">.*?</script>','',h,flags=re.S)
  h=re.sub(r'<meta (?:property="og:[^"]+"|name="twitter:[^"]+")[^>]*>','',h)
  digest=hashlib.sha256(h.encode()).hexdigest();old=state.get(path,{})
  modified=old.get('modified',DATE) if old.get('hash')==digest else GAP_REVISED.get(path,DATE)
  if path in GAP_REVISED:modified=GAP_REVISED[path]
  if path.startswith('/products/') and path!='/products/':modified='2026-12-18'
  state[path]={'hash':digest,'modified':modified,'publication_date':'unknown; not invented'}
  url=BASE+path
  if not graph:
   crumbs=[('Home','/')]+([] if path=='/' else [(title.split(' | ')[0],path)])
   graph=[{'@type':'WebPage','@id':url+'#webpage','url':url,'name':title,'description':desc,'inLanguage':'en-US','dateModified':modified,'isPartOf':{'@id':BASE+'/#website'},'breadcrumb':{'@id':url+'#breadcrumb'}},{'@type':'BreadcrumbList','@id':url+'#breadcrumb','itemListElement':[{'@type':'ListItem','position':i,'name':n,'item':BASE+p} for i,(n,p) in enumerate(crumbs,1)]}]
  graph.extend([{'@type':'Organization','@id':BASE+'/#publisher','name':'Her Strength Guide','url':BASE+'/'},{'@type':'WebSite','@id':BASE+'/#website','name':'Her Strength Guide','url':BASE+'/','publisher':{'@id':BASE+'/#publisher'}}])
  if path.startswith('/guides/') and path!='/guides/' or path.startswith('/reviews/') and path!='/reviews/':
   parent,label=('/guides/','Guides') if path.startswith('/guides/') else ('/reviews/','Reviews')
   heading=unescape(re.search('<h1>(.*?)</h1>',h,re.S)[1])
   for entity in graph:
    if entity['@type']=='BreadcrumbList':entity['itemListElement']=[{'@type':'ListItem','position':i,'name':n,'item':BASE+p} for i,(n,p) in enumerate([('Home','/'),(label,parent),(heading,path)],1)]
  is_product=path.startswith('/products/') and path!='/products/'
  if path.startswith('/guides/') and path!='/guides/' or path.startswith('/reviews/') and path!='/reviews/' or path in ['/comparisons/protein-types/','/training/'] or is_product:
   graph.append({'@type':'Article','@id':url+'#article','headline':unescape(re.search('<h1>(.*?)</h1>',h,re.S)[1]),'mainEntityOfPage':{'@id':url+'#webpage'},'author':{'@id':BASE+'/#publisher'},'publisher':{'@id':BASE+'/#publisher'},'dateModified':modified,'inLanguage':'en-US'})
  for entity in graph:
   if entity['@type']=='WebPage':entity['dateModified']=modified
   if path=='/guides/choosing-protein/' and entity['@type']=='Article':
    from protein_revision import SOURCES
    entity.update(citation=SOURCES,about={'@type':'Thing','name':'protein powder'},description=desc)
   if entity['@type']=='Article' and path in ['/guides/without-sweeteners/','/reviews/warrior-blend-unflavored/','/comparisons/protein-types/']:
    from protein_cluster_review import SOURCES as CLUSTER_SOURCES
    entity.update(citation=CLUSTER_SOURCES[path],description=desc)
   if entity['@type']=='Article' and is_product:
    entity.update(description=desc,isPartOf={'@id':url+'#webpage'})
   if entity['@type']=='Article' and path=='/training/':
    from training_expansion import SOURCES as TRAINING_SOURCES
    entity.update(citation=TRAINING_SOURCES,description=desc)
  if path=='/':
   graph=[g for g in graph if g['@type']!='BreadcrumbList']
   for g in graph:
    if g['@type']=='WebPage':g.pop('breadcrumb',None)
  for entity in graph:
   if entity['@type']=='Article' and path in GAP_SOURCES:
    entity['citation']=list(dict.fromkeys(entity.get('citation',[])+GAP_SOURCES[path]))
   if entity['@type']=='WebPage' and path in GAP_REVISED:
    entity.update(name=title,description=desc)
  if path in ['/comparisons/protein-types/','/reviews/warrior-blend-unflavored/','/training/'] or is_product:
   qa=[]
   for q,a in re.findall(r'<details[^>]*>\s*<summary>(.*?)</summary>(.*?)</details>',h,re.S):
    plain=lambda t:' '.join(unescape(re.sub('<[^>]+>',' ',t)).split())
    qa.append({'@type':'Question','name':plain(q),'acceptedAnswer':{'@type':'Answer','text':plain(a)}})
   if qa:graph.append({'@type':'FAQPage','@id':url+'#faq','mainEntity':qa})
  image_url=BASE+'/assets/share-default.jpg'
  match=re.search(r'<img[^>]*src="(/assets/[^"]+\.(?:webp|jpg|png))"',h)
  if path.startswith('/products/') and path!='/products/':
   hero=re.search(r'<section class="product-hero[^"]*">(.*?)</section>',h,re.S)
   match=re.search(r'<img[^>]*src="(/assets/[^"]+\.(?:webp|jpg|png))"',hero[1]) if hero else None
  if path.startswith('/guides/'):
   cover=re.search(r'<figure class="article-cover".*?</figure>',h,re.S)
   match=re.search(r'<img[^>]*src="(/assets/[^"]+)"',cover[0]) if cover else None
  elif 'class="article-cover"' in h:
   cover=re.search(r'<figure class="article-cover".*?</figure>',h,re.S)
   match=re.search(r'<img[^>]*src="(/assets/[^"]+)"',cover[0])
  if match:
   image_url=BASE+match[1]
   if 'article-cover' in h and match[1].endswith('.svg') and (out/match[1].lstrip('/')).with_suffix('.png').is_file():image_url=image_url[:-4]+'.png'
  if is_product:
   for entity in graph:
    if entity['@type']=='WebPage':entity['primaryImageOfPage']={'@type':'ImageObject','url':image_url}
  for k,v in {'og:type':'article' if any(g['@type']=='Article' for g in graph) else 'website','og:title':title,'og:description':desc,'og:url':url,'og:site_name':'Her Strength Guide','og:image':image_url,'twitter:card':'summary_large_image','twitter:title':title,'twitter:description':desc,'twitter:image':image_url}.items():
   h=h.replace('</head>','<meta '+('property' if k.startswith('og:') else 'name')+'="'+k+'" content="'+escape(v,quote=True)+'"></head>')
  h=h.replace('</head>','<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False).replace('<','\\u003c')+'</script></head>')
  if path=='/guides/without-sweeteners/':
   from cluster_exact_changes import sweetener_faq
   h=h.replace('</head>','<script type="application/ld+json">'+json.dumps(sweetener_faq(h),ensure_ascii=False).replace('<','\\u003c')+'</script></head>')
  # Real modification date; no guessed original publication date or expert review.
  h=h.replace('</main>','<p class="byline">Page revised '+modified+' · <a href="/our-approach/">Editorial method</a> · <a href="/authors/">Publishing responsibility</a></p></main>')
  h=re.sub(r'Updated November \d+, 2026\.', 'Updated '+modified+'.',h)
  pages[path]=h;report.append({'url':path,'description':desc,'schema':[g['@type'] for g in graph],'lastmod':modified})
 if len(set(descriptions))!=len(descriptions):raise ValueError('Duplicate meta descriptions: build stopped')
 statefile.write_text(json.dumps(state,indent=2),encoding='utf-8')
 (root/'docs/audit-fixes-20261127.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
 (out/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+BASE+p+'</loc><lastmod>'+state[p]['modified']+'</lastmod></url>' for p in pages)+'</urlset>',encoding='utf-8')
