from pathlib import Path
import re,json

def apply(pages,out):
    root=Path(__file__).parent
    data=json.loads((root/'guide-expansion.json').read_text(encoding='utf-8'))
    extra=json.loads((root/'serp-gap-content.json').read_text(encoding='utf-8'))
    titles={'/guides/choosing-protein/':('Protein Powder for Women Over 40: A Buying Guide','Choose protein powder around your meals, dietary restrictions and budget. Compare whey, plant and egg sources, exact labels and conditional product options.'),'/guides/creatine-basics/':('Creatine for Women Over 50: Evidence & Product Comparison','Choosing creatine after 50? Compare two unflavored monohydrate powders, labeled amounts, package differences and menopause research, with guidance for women 40+.'),'/guides/without-sweeteners/':('Protein Powder Without Stevia: How to Check Labels','Find out how stevia-free, unsweetened and unflavored protein powders differ. Check exact ingredients, product examples, allergens and buying preferences.')}
    audit=[]
    for path,body in data.items():
        body += extra.get(path,'')
        title,desc=titles[path]
        h=pages[path]
        source='<h2>Sources and editorial scope</h2><p>Updated November 16, 2026. Published-information guide; no hands-on product testing. <a href="/our-approach/">How we evaluate information</a>.</p>'
        if 'without-sweeteners' in path:
            source+='<p><a href="https://naturelo.com/products/organic-plant-protein-powder">NATURELO protein and sweetener information</a> · <a href="https://sunwarrior.com/products/clear-protein-lemon-ice">Sunwarrior Clear Protein ingredients</a> · <a href="https://sunwarriorsupport.zendesk.com/hc/en-us/articles/36685649171476-Sweeteners-Unflavored-Products">Sunwarrior unflavored sweetener information</a>.</p>'
        else:
            source+='<p><a href="https://ods.od.nih.gov/factsheets/ExerciseandAthleticPerformance-HealthProfessional/">NIH Office of Dietary Supplements: Exercise and Athletic Performance</a>. This overview concerns ingredients and exercise contexts; it is not a clinical test of the products linked here. Exact-product sources and package limitations are listed on each product guide.</p>'
        h=re.sub(r'(<p class="intro">.*?</p>).*?</article>',lambda m:m[1]+body+source+'</article>',h,count=1,flags=re.S)
        h=re.sub(r'<title>.*?</title>','<title>'+title+' | Her Strength Guide</title>',h,flags=re.S)
        h=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="'+desc+'">',h)
        h=re.sub(r'<h1>.*?</h1>','<h1>'+title+'</h1>',h,count=1,flags=re.S)
        h=h.replace('</head>','<script src="/gap-tools.js?v=1" defer></script></head>')
        if path=='/guides/creatine-basics/':
            h=h.replace('Evidence & Product Comparison | Her Strength Guide</title>','Evidence &amp; Product Comparison</title>')
            h=h.replace('Updated November 16, 2026.','Updated November 25, 2026.')
            h=re.sub(r'(<p class="intro">).*?</p>',r'\1How to compare creatine monohydrate powders, label amounts and evidence after 50—with guidance for women starting strength training after 40.</p>',h,count=1,flags=re.S)
        pages[path]=h
        words=len(re.sub('<[^>]+>',' ',body).split())
        audit.append({'url':path,'added_decision_body_words':words,'updated':'2026-11-16','keyword_basis':'existing keyword-map-reviewed.csv; no new volume claims','clinical_scope':'SCI01 ingredient-level evidence only; no personalized intake or efficacy guarantee'})
    (root/'docs/guide-content-expansion.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')

    (out/'gap-tools.js').write_text((root/'gap-tools.js').read_text(encoding='utf-8'),encoding='utf-8')
