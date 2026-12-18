"""Editorial navigation and decision components; applied after protected SEO output."""
from pathlib import Path
from html import escape
import re,json
ROOT=Path(__file__).parent
SOURCE={'B0F7J5CC4X':'dairy','B01EXHI95S':'dairy','B07HHJ1CHX':'dairy','B005P0JMH2':'dairy','B0F978DLDW':'egg','B09K29LFJV':'plant','B0HNMPQ22V':'plant','B0GV1M27QX':'plant','B07176RL5T':'plant','B0D64HBCQF':'creatine','B09MR5D5YS':'creatine'}
SWEET={'B09K29LFJV':'with-sweeteners','B0GV1M27QX':'with-sweeteners','B07176RL5T':'label-unsweetened'}
def apply(pages,out):
 from product_refresh import SPECS
 facts=json.loads((ROOT/'catalog-expansion.json').read_text(encoding='utf-8'));offers=json.loads((ROOT/'affiliate-links.json').read_text(encoding='utf-8'))
 slugs={'/products/'+v[0]+'/':(a,v) for a,v in facts.items()}
 cards={}
 library=pages['/products/']
 for m in re.finditer(r'<article class="product-card".*?</article>',library,re.S):
  card=m[0];url=re.search('href="([^"]+)"',card)[1]
  if url in slugs:cards[url]=card
 for path,h in pages.items():
  h=h.replace('<header>','<header class="site-header"><div class="header-main">',1).replace('</header>','</div></header>',1)
  library_state=' aria-current="page"' if path.startswith('/products/') else ''
  h=h.replace('<nav id="primary-nav" aria-label="Main navigation">',f'<nav id="primary-nav" aria-label="Main navigation"><a href="/guides/">Guides</a><a href="/products/"{library_state}>Product library</a>',1)
  h=h.replace('</head>','<link rel="stylesheet" href="/design-phase2.css?v=1"><script src="/design-phase2.js?v=1" defer></script></head>')
  if path=='/':
   hero=re.search(r'<section class="hero">(.*?)</section>',h,re.S)
   paths=re.search(r'<section class="pathways".*?</section>',h,re.S)
   if hero and paths:
    content=hero[1];photo=re.search(r'<figure.*?</figure>',content,re.S)[0];copy=content.replace(photo,'')
    choices=paths[0].replace('<section class="pathways"','<nav class="hero-reading-paths"').replace('</section>','</nav>')
    replacement='<section class="editorial-hero"><div class="hero-copy">'+copy+'</div><div class="hero-context">'+photo+'<p>For women beginning strength training after 40.</p></div><div class="hero-navigation"><h2>Choose your next read.</h2>'+choices+'</div></section>'
    h=h.replace(hero[0],replacement,1).replace(paths[0],'',1)
  if path in slugs:
   asin,v=slugs[path]
   hero=re.search(r'<section class="product-hero[^"]*">(.*?)</section>',h,re.S)
   if hero:
    state='Purchase link available' if asin in offers else 'Reference profile · no purchase link'
    items=''.join('<div><dt>'+label+'</dt><dd>'+escape(value)+'</dd></div>' for label,value in [('Selected version',v[2]),('Source / format',v[3]),('Servings',SPECS[asin][0])])
    panel='<aside class="version-brief" aria-label="Exact version summary"><strong>'+state+'</strong><dl>'+items+'</dl><p>Read the label limitations below before choosing. Missing fields are not positive evidence.</p><a href="#version-notes">Check version notes</a></aside>'
    h=h.replace(hero[0],'<div class="product-decision-layout">'+hero[0]+panel+'</div>',1)
    h=re.sub(r'(<h2>[^<]*label and version limitations</h2>)',r'<span id="version-notes"></span>\1',h,count=1)
   h=h.replace('<article class="article">','<article class="article product-reading">',1)
  if path=='/products/':
   h=h.replace('<div class="product-filters"', '<div class="decision-workspace"><aside class="decision-filters"><h2>Narrow your comparison</h2><p>Filter by label facts, then open the exact profile. An unknown ingredient status stays unknown.</p><label for="source-filter">Protein source or ingredient</label><select id="source-filter"><option value="all">All sources</option><option value="dairy">Milk-derived</option><option value="egg">Egg-derived</option><option value="plant">Plant-based</option><option value="creatine">Creatine</option></select><label for="sweetener-filter">Sweetener information</label><select id="sweetener-filter"><option value="all">All label statuses</option><option value="with-sweeteners">Stevia / monk fruit listed</option><option value="label-unsweetened">Label says unsweetened</option><option value="unknown">Full status not established</option></select><button id="reset-filters" type="button">Reset choices</button><p>No selection is a personal suitability assessment.</p></aside><div class="decision-results"><div class="product-filters"',1)
   def decorate(m):
    card=m[0];url=re.search('href="([^"]+)"',card)[1]
    if url not in slugs:return card
    asin,v=slugs[url];sweet=SWEET.get(asin,'unknown')
    state='Purchase link in profile' if asin in offers else 'Reference only'
    card=card.replace('<article ',f'<article data-source="{SOURCE[asin]}" data-sweetener="{sweet}" ',1)
    card=card.replace('<div>','<div><p class="profile-status">'+state+'</p>',1)
    card=card.replace('</article>','<label class="compare-choice"><input type="checkbox" data-compare="'+asin+'"> Compare this version</label></article>')
    return card
   h=re.sub(r'<article class="product-card".*?</article>',decorate,h,flags=re.S)
   h=h.replace('</div></section>','</div></div></div></section>',1)
   h=h.replace('</main>','<section id="selected-comparison" class="selected-comparison" aria-label="Selected product comparison"><h2>Your comparison desk</h2><p id="compare-status" role="status">Choose up to three profiles to compare their published label facts.</p><div class="table-wrap" id="comparison-output"></div></section></main>',1)
  if path in ['/','/guides/','/protein/','/creatine/','/reviews/']:
   def editorial_card(m):
    c=m[0];image=re.search(r'<a class="guide-thumb".*?</a>',c,re.S)
    if not image:return c
    rest=c.replace(image[0],'')
    return '<article class="card editorial-card">'+image[0]+'<div class="editorial-card-copy">'+rest.removeprefix('<article class="card">').removesuffix('</article>')+'</div></article>'
   h=re.sub(r'<article class="card">.*?</article>',editorial_card,h,flags=re.S)
  if not path.startswith('/products/'):
   article=re.search(r'<article class="article">(.*?)</article>',h,re.S)
   if article:
    toc=re.search(r'<nav class="toc".*?</nav>',article[1],re.S)
    if toc:
     body=article[1].replace(toc[0],'')
     h=h.replace(article[0],'<div class="reading-layout"><aside class="reading-rail">'+toc[0]+'</aside><article class="article">'+body+'</article></div>',1)
  if path=='/comparisons/protein-types/':
   h=h.replace('<article class="article">','<article class="article source-comparison">',1)
   h=re.sub(r'(<label for="type-filter">.*?</select>)',r'<div class="comparison-controls">\1</div>',h,count=1,flags=re.S)
  pages[path]=h
 (out/'design-phase2.css').write_text((ROOT/'design-phase2.css').read_text(encoding='utf-8'),encoding='utf-8')
 (out/'design-phase2.js').write_text((ROOT/'design-phase2.js').read_text(encoding='utf-8'),encoding='utf-8')
 public={a:{'name':v[1],'version':v[2],'source':v[3],'sweeteners':SPECS[a][3],'servings':SPECS[a][0],'url':'/products/'+v[0]+'/'} for a,v in facts.items()}
 (out/'design-products.json').write_text(json.dumps(public),encoding='utf-8')
