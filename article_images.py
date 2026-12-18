"""Original, source-bounded article graphics, not product photos or test results."""
from html import escape
from pathlib import Path
import re,json,textwrap,shutil

PHOTOS={
 '/guides/choosing-protein/':('protein','A mature woman preparing a shaker and breakfast ingredients in a bright kitchen'),
 '/guides/creatine-basics/':('creatine','A mature woman resting with a water bottle after a strength-training session'),
 '/guides/without-sweeteners/':('sweeteners','A mature woman considering an unbranded container in a bright kitchen'),
 '/comparisons/protein-types/':('types','A mature woman considering ordinary protein-containing foods at a kitchen table'),
 '/reviews/warrior-blend-unflavored/':('warrior','A mature woman preparing a green smoothie with unbranded kitchen equipment'),
}

GRAPHICS={
 '/guides/choosing-protein/':('protein-buying-guide','Start with the meal, not the tub.', [('Your usual meals','Identify the practical protein gap.'),('Your requirements','Check source, allergens and sweeteners.'),('Your comparison','Match versions and equal-protein cost.')], 'Protein-powder decision diagram: food gap, dietary requirements and exact-version cost.', 'Original editorial decision diagram; not a dietary prescription.'),
 '/guides/creatine-basics/':('creatine-guide','One ingredient. Different questions.', [('Training evidence','Keep the studied outcome clear.'),('Daily amount','Separate research protocols from labels.'),('Exact package','Match formula, servings and evidence.')], 'Creatine guide diagram separating training evidence, daily-amount questions and product identity.', 'Original guide illustration. Research protocols and personal advice are different; see the cited evidence below.'),
 '/guides/without-sweeteners/':('sweetener-guide','No artificial sweeteners ≠ unsweetened', [('Artificial sweeteners','Check named ingredients such as sucralose.'),('Stevia or monk fruit','Still sweetening ingredients.'),('No sweetening ingredients','Read the complete current panel.')], 'Sweetener-label diagram distinguishing artificial sweeteners, stevia or monk fruit, and no sweetening ingredients.', 'Original label-reading diagram; ingredient preferences do not establish health superiority.'),
 '/comparisons/protein-types/':('protein-types-guide','Read three different label layers.', [('Source','Milk · egg · soy · pea · rice · hemp'),('Processing','Concentrate · isolate · hydrolysate'),('Product style','Clear · flavored · unflavored')], 'Protein label taxonomy: source, processing method and finished product style are independent dimensions.', 'Original taxonomy diagram. Source and processing names do not replace the exact allergen statement.'),
 '/reviews/warrior-blend-unflavored/':('warrior-version-guide','A familiar name is not a version match.', [('375g profile','A separately documented product page.'),('750g reference','The reference label reviewed here.'),('Other formulas','Check flavored and Supergreens separately.')], 'Warrior Blend version diagram distinguishing the 375g profile, 750g label reference and other formulas.', 'Original version map, not a product photograph. This review concerns the 750g reference only.'),
}

def graphic(title,items):
    # Geometry and typography explain real categories; no invented packs or people.
    s='<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="#FAF7F2"/><rect x="0" y="0" width="18" height="630" fill="#5B2D82"/>'
    s+='<text x="65" y="78" font-family="Arial,sans-serif" font-size="21" fill="#5B2D82">HER STRENGTH GUIDE</text>'
    s+='<text x="65" y="155" font-family="Arial,sans-serif" font-size="39" font-weight="700" fill="#2D2A32">'+escape(title)+'</text>'
    for i,(label,note) in enumerate(items):
        y=235+i*116
        s+=f'<circle cx="85" cy="{y}" r="9" fill="#5B2D82"/><path d="M110 {y+45} H1120" stroke="#D7C9E2"/>'
        s+=f'<text x="120" y="{y+8}" font-family="Arial,sans-serif" font-size="29" font-weight="700" fill="#5B2D82">{escape(label)}</text>'
        s+=f'<text x="120" y="{y+46}" font-family="Arial,sans-serif" font-size="24" fill="#2D2A32">{escape(note)}</text>'
    return s+'</svg>'

def apply(pages,out):
    report={}
    def reading_card(path,title,description,level=2):
        return '<article class="card"><h'+str(level)+'><a href="'+path+'">'+title+'</a></h'+str(level)+'><p>'+description+'</p><a class="text-link" href="'+path+'">Read the guide</a></article>'
    additional=[
        ('/comparisons/protein-types/','Compare protein types','Separate protein sources, processing labels and product styles.'),
        ('/reviews/warrior-blend-unflavored/','Warrior Blend Unflavored 750g','Read the reference label and version limitations, without a claimed taste test.'),
    ]
    # The two existing articles were previously plain links, so give them matching cards.
    for path,title,description in additional:
        card=reading_card(path,title,description)
        grid=re.search(r'<div class="grid">.*?</div>',pages['/guides/'],re.S)
        if not grid:raise ValueError('Guide card list missing')
        pages['/guides/']=pages['/guides/'][:grid.end()-6]+card+pages['/guides/'][grid.end()-6:]
    review_cards='<section class="section"><h2>Read before you choose.</h2><div class="grid">'+''.join(reading_card(p,t,d,3) for p,t,d in additional)+'</div></section>'
    pages['/reviews/']=re.sub(r'<section class="section"><h2>Read before you choose\.</h2>.*?</section>',lambda _:review_cards,pages['/reviews/'],count=1,flags=re.S)
    for name,_ in PHOTOS.values():
        shutil.copy2(Path(__file__).parent/'editorial-assets/generated-blog'/(name+'.webp'),out/'assets'/('blog-'+name+'.webp'))
    for path,(slug,title,items,alt,caption) in GRAPHICS.items():
        asset='/assets/'+slug+'.svg'
        (out/'assets'/(slug+'.svg')).write_text(graphic(title,items),encoding='utf-8')
        narrow='<svg xmlns="http://www.w3.org/2000/svg" width="480" height="700" viewBox="0 0 480 700"><rect width="480" height="700" fill="#FAF7F2"/>'
        y=42
        for line in textwrap.wrap(title,28):
            narrow+=f'<text x="26" y="{y}" font-family="Arial,sans-serif" font-size="26" font-weight="700" fill="#5B2D82">{escape(line)}</text>';y+=34
        y+=44
        for label,note in items:
            narrow+=f'<circle cx="32" cy="{y-7}" r="6" fill="#5B2D82"/>'
            for line in textwrap.wrap(label,29):
                narrow+=f'<text x="53" y="{y}" font-family="Arial,sans-serif" font-size="23" font-weight="700" fill="#5B2D82">{escape(line)}</text>';y+=29
            y+=10
            for line in textwrap.wrap(note,37):
                narrow+=f'<text x="53" y="{y}" font-family="Arial,sans-serif" font-size="20" fill="#2D2A32">{escape(line)}</text>';y+=29
            y+=46
        narrow+='</svg>'
        narrow=narrow.replace('height="700"','height="'+str(y)+'"').replace('0 0 480 700','0 0 480 '+str(y))
        (out/'assets'/(slug+'-mobile.svg')).write_text(narrow,encoding='utf-8')
        # Raster sharing image: same original diagram, not a fabricated product/photo.
        from PIL import Image,ImageDraw,ImageFont
        im=Image.new('RGB',(1200,630),'#FAF7F2');draw=ImageDraw.Draw(im)
        font=lambda n:ImageFont.truetype('C:/Windows/Fonts/arial.ttf',n)
        bold=lambda n:ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',n)
        draw.rectangle((0,0,18,630),fill='#5B2D82');draw.text((65,52),'HER STRENGTH GUIDE',font=font(21),fill='#5B2D82');draw.text((65,118),title,font=bold(39),fill='#2D2A32')
        for i,(label,note) in enumerate(items):
            yy=235+i*116;draw.ellipse((76,yy-9,94,yy+9),fill='#5B2D82');draw.text((120,yy-24),label,font=bold(29),fill='#5B2D82');draw.text((120,yy+23),note,font=font(24),fill='#2D2A32');draw.line((110,yy+57,1120,yy+57),fill='#D7C9E2')
        im.save(out/'assets'/(slug+'.png'),optimize=True)
        figure='<figure class="article-cover" data-editorial-cover="true"><picture><source media="(max-width:600px)" srcset="/assets/'+slug+'-mobile.svg"><img src="'+asset+'" width="1200" height="630" alt="'+escape(alt,quote=True)+'" fetchpriority="high"></picture><figcaption>'+escape(caption)+'</figcaption></figure>'
        h=pages[path]
        target=re.search(r'<nav class="toc"',h)
        if not target:raise ValueError('Missing article contents: '+path)
        h=h[:target.start()]+figure+h[target.start():]
        pages[path]=h
        for route in ['/','/guides/','/protein/','/creatine/','/reviews/']:
            def update(m):
                card=m[0]
                if 'href="'+path+'"' not in card:return card
                photo,photo_alt=PHOTOS[path]
                thumb='<a class="guide-thumb" href="'+path+'"><img src="/assets/blog-'+photo+'.webp" width="1536" height="1024" alt="'+escape('AI-generated editorial illustration: '+photo_alt,quote=True)+'" data-ai-generated="true" loading="lazy"></a>'
                if re.search(r'<a class="guide-thumb".*?</a>',card,re.S):
                    return re.sub(r'<a class="guide-thumb".*?</a>',lambda _:thumb,card,count=1,flags=re.S)
                return card.replace('<article class="card">','<article class="card">'+thumb,1)
            pages[route]=re.sub(r'<article class="card">.*?</article>',update,pages[route],flags=re.S)
        report[path]={'asset':asset,'alt':alt,'caption':caption,'rights':'Original project-authored diagram','dimensions':[1200,630],'photograph':False,'card_image':'/assets/blog-'+PHOTOS[path][0]+'.webp','card_provenance':'AI-generated fictional editorial scene; not a real customer, reviewer or product test'}
    for route in ['/','/guides/','/protein/','/creatine/','/reviews/']:
        if 'data-ai-generated="true"' in pages[route]:
            pages[route]=pages[route].replace('</main>','<p class="byline">Some editorial card images are AI-generated illustrations. People shown are not customers, reviewers or product endorsers.</p></main>',1)
            from content_gap_refresh import REVISED, DATE
            REVISED[route]=DATE
    css='\n.article-cover{margin:28px 0 36px}.article-cover img{display:block;width:100%;height:auto;border-radius:12px}.article-cover figcaption{font-size:13px;line-height:1.6;margin-top:12px;color:#64566e}\n'
    f=out/'style.css';f.write_text(f.read_text(encoding='utf-8')+css,encoding='utf-8')
    (Path(__file__).parent/'docs/article-image-map-20261211.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    license_file=Path(__file__).parent/'ASSET-LICENSES.md'
    note='\nArticle diagrams (2026-12-11): original project-authored SVG diagrams and PNG sharing images. Blog card images: five AI-generated fictional lifestyle scenes produced with the built-in image generator using the existing training photograph as a style reference, not an identity reference. Not product photographs, clinical results, actual reviewers or endorsements. See docs/article-image-map-20261211.json and docs/blog-photo-sources-20261211.json.\n'
    if note not in license_file.read_text(encoding='utf-8'):license_file.write_text(license_file.read_text(encoding='utf-8')+note,encoding='utf-8')
