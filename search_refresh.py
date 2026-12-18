from html import escape
from pathlib import Path
import re,json

def apply(pages):
    metadata={
      '/':('Her Strength Guide | Strength & Supplements for Women 40+','Strength training and supplement guides for women over 40. Compare protein and creatine, explore beginner resources and check exact product information.'),
      '/creatine/':('Creatine Product Guides | Her Strength Guide','Browse creatine product profiles and compare exact formulas and packages. Read our guide to choosing creatine for women over 50, including women starting after 40.'),
      '/protein/':('Protein Powder Types & Product Guides | Her Strength Guide','Explore protein powder sources and product guides for women over 40. Compare dietary preferences, sweeteners and packages before choosing a powder.'),
      '/training/':('Beginner Strength Training for Women Over 40 | Her Strength Guide','Explore beginner strength-training resources for women over 40, then use our nutrition guides to understand protein and creatine choices around your routine.')}
    for path,(title,desc) in metadata.items():
        h=pages[path]
        h=re.sub(r'<title>.*?</title>','<title>'+escape(title)+'</title>',h,flags=re.S)
        h=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="'+escape(desc,quote=True)+'">',h)
        pages[path]=h
    guide='/guides/creatine-basics/'
    for path in ['/','/creatine/','/training/']:
        note='<aside class="note"><p><strong>Choosing creatine after 50?</strong> <a href="'+guide+'">Compare creatine monohydrate powders, package details and research for women over 50</a>, with guidance for women starting strength training after 40.</p></aside>'
        pages[path]=pages[path].replace('</main>',note+'</main>')
    for path in list(metadata)+[guide]:
        h=pages[path];title=re.search(r'<title>(.*?)</title>',h,re.S)[1];desc=re.search(r'<meta name="description" content="([^"]*)"',h)[1]
        h=re.sub(r'<meta (?:property="og:(?:title|description)"|name="twitter:(?:title|description)")[^>]*>','',h)
        h=h.replace('</head>','<meta property="og:title" content="'+title+'"><meta property="og:description" content="'+desc+'"><meta name="twitter:title" content="'+title+'"><meta name="twitter:description" content="'+desc+'"></head>')
        pages[path]=h
    (Path(__file__).parent/'docs/gsc-refresh-20261125.json').write_text(json.dumps({'basis':'User screenshots; date range and average positions unavailable','observations':{'guide_impressions':14,'home_impressions':7,'training_impressions':2,'protein_impressions':1,'clicks':0},'changes':['Guide title and description sharpened','Exact-product comparison moved earlier','50+ choice FAQ and 40+ applicability answered','Category browsing separated from guide choice intent','Contextual inbound links and social metadata updated'],'assessment':'Small-sample optimization hypothesis, not a proven title/CTR diagnosis. No ranking guarantee. Preserve URLs and indexing; no new paid research.'},indent=2),encoding='utf-8')
