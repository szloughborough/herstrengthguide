from pathlib import Path
from html import escape
import re,json

VISUALS={
'/guides/choosing-protein/':('protein-choice','A simpler way to choose protein','Three checks before choosing a tub.', [('01','Find the gap','Start with your usual meals and a specific use occasion.'),('02','Set your boundaries','Choose around dairy, egg, plant and sweetener preferences.'),('03','Match the package','Check the exact flavor, label and cost before buying.')]),
'/guides/creatine-basics/':('creatine-evidence','Keep three questions separate','A useful creatine decision starts with the right comparison.', [('01','The ingredient','What was studied, in whom, and for which outcome?'),('02','The package','Which form, serving amount and extra ingredients?'),('03','Your decision','How does it fit your existing products and circumstances?')]),
'/guides/without-sweeteners/':('sweetener-labels','Three labels. Three different checks.','Read the ingredient panel for your exact version.', [('01','Stevia-free','Are stevia-related ingredients listed under another name?'),('02','Unsweetened','Are any other sweetening ingredients listed?'),('03','Unflavored','What does the full ingredient list actually contain?')])}

def apply(pages,out):
    assets=out/'assets'
    for path,(slug,title,subtitle,steps) in VISUALS.items():
        cards=''.join('<li><span class="visual-number">'+n+'</span><h3>'+escape(t)+'</h3><p>'+escape(d)+'</p></li>' for n,t,d in steps)
        figure='<figure class="guide-visual" aria-label="'+escape(title)+'"><figcaption><span class="eyebrow">YOUR DECISION MAP</span><strong>'+escape(title)+'</strong><p>'+escape(subtitle)+'</p></figcaption><ol class="visual-steps">'+cards+'</ol></figure>'
        h=pages[path]
        h=h.replace('<nav class="toc"',figure+'<nav class="toc"',1)
        # Responsive table rows retain their complete HTML and desktop columns.
        def table(m):
            content=m[0];rows=re.findall(r'<tr[^>]*>(.*?)</tr>',content,re.S)
            if not rows:return content
            labels=[re.sub('<[^>]+>','',s) for s in re.findall(r'<th[^>]*>(.*?)</th>',rows[0],re.S)]
            if not labels:return content
            def rowmatch(rm):
                row=rm[0]
                if '<td' not in row:return row.replace('<tr','<tr class="visual-table-head"',1)
                idx=[0]
                def cell(cm):
                    i=idx[0];idx[0]+=1
                    return '<td data-label="'+escape(labels[min(i,len(labels)-1)],quote=True)+'">'+cm[1]+'</td>'
                return re.sub(r'<td>(.*?)</td>',cell,row,flags=re.S)
            content=re.sub(r'<tr[^>]*>.*?</tr>',rowmatch,content,flags=re.S)
            return content.replace('<table','<table class="visual-table"',1)
        h=re.sub(r'<table[^>]*>.*?</table>',table,h,flags=re.S)
        if 'creatine-basics' in path:
            study='<aside class="study-snapshot" aria-label="Study context"><span class="eyebrow">ONE TRIAL · NOT A PERSONAL PRESCRIPTION</span><div class="study-metrics"><div><strong>237</strong><span>postmenopausal participants</span></div><div><strong>2 years</strong><span>study duration</span></div><div><strong>59</strong><span>average age in years</span></div></div><p>Bone density, bone geometry and cognitive symptoms are different outcomes. Read the result and its limits below.</p><a href="https://pubmed.ncbi.nlm.nih.gov/37144634/">Trial abstract: Chilibeck et al., 2023 ↗</a></aside>'
            h=re.sub(r'(<h2[^>]*>Menopause research: separate the outcome from the headline</h2>)',r'\1'+study,h)
        pages[path]=h
        # Matching editorial index illustration, with no fabricated product/photo evidence.
        labels=[x[1] for x in steps]
        svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 320"><rect width="720" height="320" rx="24" fill="#f1e9f8"/><path d="M120 150H600" stroke="#bfa4d5" stroke-width="5"/>'
        for i,label in enumerate(labels):
            x=120+i*240
            svg+=f'<circle cx="{x}" cy="150" r="46" fill="#5B2D82"/><text x="{x}" y="162" text-anchor="middle" font-family="Arial,sans-serif" font-size="32" font-weight="bold" fill="#FAF7F2">{i+1}</text><text x="{x}" y="244" text-anchor="middle" font-family="Arial,sans-serif" font-size="20" fill="#5B2D82">{escape(label)}</text>'
        svg+='<path d="M62 51H160" stroke="#F97B8B" stroke-width="9" stroke-linecap="round"/></svg>'
        (assets/(slug+'.svg')).write_text(svg,encoding='utf-8')
        for index in ['/','/guides/','/protein/','/creatine/']:
            page=pages[index]
            def decorate(m):
                article=m[0]
                if 'href="'+path+'"' not in article or 'guide-thumb' in article:return article
                image='<a class="guide-thumb" href="'+path+'" aria-label="'+escape(title)+'"><img src="/assets/'+slug+'.svg" width="720" height="320" alt="'+escape('Decision map: '+', '.join(labels))+'" loading="lazy"></a>'
                return article.replace('<article class="card">','<article class="card">'+image,1)
            pages[index]=re.sub(r'<article class="card">.*?</article>',decorate,page,flags=re.S)
    css=(Path(__file__).parent/'content_visuals.css').read_text(encoding='utf-8')
    f=out/'style.css';f.write_text(f.read_text(encoding='utf-8')+'\n'+css,encoding='utf-8')
    for path in pages:pages[path]=re.sub(r'/style.css\?v=[^"]+', '/style.css?v=visuals-20261116',pages[path])
    (Path(__file__).parent/'docs/content-visual-map.json').write_text(json.dumps({p:{'index_asset':'/assets/'+v[0]+'.svg','article_visual':'semantic HTML decision map','source':'original editorial diagram from existing guide; not a product test'} for p,v in VISUALS.items()},indent=2),encoding='utf-8')
