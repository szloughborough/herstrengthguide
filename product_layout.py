"""Image-led product decision pages adapted from the selected reference."""
from pathlib import Path
from html import escape
import json,re,sys
sys.path.insert(0,str(Path(__file__).parent.parent/'.phase2-browser-tools'))
from bs4 import BeautifulSoup
from product_showcase import render

ROOT=Path(__file__).parent
AMAZON={
 'B0D64HBCQF':'Unflavored creatine monohydrate powder; 60 servings. The listing title describes 5g.',
 'B07HHJ1CHX':'Casein+ micellar casein protein, French Vanilla. The listing identifies a milk-derived protein.',
 'B005P0JMH2':'Unflavored Whey Factors, 2 lb. The listing describes 19g protein; match the current serving panel.',
 'B0F978DLDW':'Egg+ Vanilla egg-white protein; 20 servings. The listing title describes 22g protein.',
 'B09K29LFJV':'NATURELO Vanilla plant protein; 20 servings. The listing title describes 22g protein.',
 'B0GV1M27QX':'Clear plant pea-protein isolate, Lemon Ice; 15 servings, 489g. The title describes 19g protein.',
 'B0HNMPQ22V':'Classic Plus plant protein, Chocolate; 30 servings. The listing identifies peas and brown rice.',
 'B09MR5D5YS':'Unflavored micronized creatine monohydrate; 60 servings. This is a separate creatine product.',
 'B07176RL5T':'Warrior Blend organic plant protein, Unflavored; 15 servings. It is not the separate 750g review.',
}
MISMATCH={
 'B0F7J5CC4X':'The Amazon page for this ASIN currently identifies Salted Caramel, while this retained profile describes French Vanilla. This remains a reference-only profile, without a purchase link. Do not use that page to verify this flavor.',
 'B01EXHI95S':'The Amazon page for this ASIN currently identifies Strawberry Banana, while this retained profile describes Unflavored. This remains a reference-only profile, without a purchase link or a different-flavor product image.',
}
INGREDIENTS={
 'B0D64HBCQF':'The Amazon ingredient field names creatine monohydrate.',
 'B07HHJ1CHX':'The retailer ingredient field lists micellar casein, natural flavors, stevia leaf extract and salt. This identifies a sweetening ingredient; confirm it against the current French Vanilla panel.',
 'B005P0JMH2':'The Amazon ingredient field describes whey concentrate and isolate, enzymes, and soy lecithin, and states milk and soy. That differs from the simpler manufacturer-source description in this profile. Confirm the actual package rather than treating it as a verified single-source concentrate or soy-free powder.',
 'B09K29LFJV':'The retrieved Amazon ingredient field refers readers to the label rather than supplying a complete list. It cannot establish the full current formula. The manufacturer-source stevia information above remains a separate attribution.',
 'B0GV1M27QX':'The retailer ingredient field lists pea protein isolate, flavoring, citric and malic acids, stevia and monk fruit. It is therefore not a no-stevia or no-monk-fruit choice on that listing evidence.',
}
PREPARATION={
 'B0D64HBCQF':'The retailer directions describe mixing one labeled serving into 10–12 fl oz of a beverage.',
 'B07HHJ1CHX':'The retailer directions describe mixing one serving with 8–10 fl oz of water, milk or another beverage.',
 'B005P0JMH2':'The retailer directions describe mixing one scoop with at least 6 fl oz of water in a shaker.',
 'B09K29LFJV':'The retailer directions describe mixing one scoop with 8–12 fl oz of a beverage.',
 'B0GV1M27QX':'The retailer directions describe one scoop in 16 fl oz of cold water, stirred or shaken.',
 'B09MR5D5YS':'The retailer directions describe mixing one scoop with 8–12 fl oz of a beverage and storing the package away from heat and direct light.',
 'B07176RL5T':'The retailer directions describe one scoop in 10 fl oz of a beverage, with prepared product refrigerated and used the same day.',
}

def apply(pages,out,only=None):
    facts=json.loads((ROOT/'catalog-expansion.json').read_text(encoding='utf-8'))
    report=[]
    for asin,v in facts.items():
        path='/products/'+v[0]+'/'
        if only and path not in only:continue
        h=pages[path]
        match=re.search(r'<main\b[^>]*>.*?</main>',h,re.S)
        soup=BeautifulSoup(match[0],'html.parser');main=soup.main
        hero=main.select_one('section.product-hero');article=main.select_one('article.product-reading')
        if not hero or not article:raise ValueError('Missing product structure: '+path)
        main['class']=list(main.get('class',[]))+['pdp-page']
        picture=hero.select_one('.product-picture')
        if picture:
            copy=picture.find_next_sibling('div')
        else:
            copy=hero.find('div',recursive=False)
            picture=soup.new_tag('div',attrs={'class':'product-picture'})
            hero.insert(0,picture)
        brief=main.select_one('.version-brief')
        if not copy or not brief:raise ValueError('Missing decision summary: '+path)
        hero['class']=['product-hero','pdp-hero']
        picture['class']=['product-picture','pdp-media']
        copy['class']=['pdp-decision']
        overview=[]
        for paragraph in list(copy.find_all('p',recursive=False)):
            if len(paragraph.get_text(' ',strip=True))>160 and 'affiliate-notice' not in paragraph.get('class',[]):overview.append(paragraph.extract())
        summary=soup.new_tag('p',attrs={'class':'pdp-short-answer'});summary.string=v[6];copy.insert(3,summary)
        img=picture.find('img')
        if img:
            zoom=soup.new_tag('a',href=img['src'],target='_blank',rel='noopener',attrs={'class':'pdp-image-link','aria-label':'Open selected product image at full size'})
            img.wrap(zoom)
            caption=soup.new_tag('p',attrs={'class':'pdp-image-caption'});caption.string='Selected product image · open to inspect'
            picture.append(caption)
        else:
            hero['class'].append('text-only')
            fallback=soup.new_tag('div',attrs={'class':'pdp-image-unavailable'})
            fallback.append(soup.new_tag('strong'));fallback.strong.string='Product image not verified'
            p=soup.new_tag('p');p.string='Use the text and version notes for this reference profile.';fallback.append(p);picture.append(fallback)
        # Fold the old third-column panel into the decision area.
        brief['class']=['pdp-version-summary'];brief.extract()
        actions=[]
        notice=copy.select_one('.affiliate-notice');buy=copy.select_one('a[rel~=sponsored]')
        if notice:actions.append(notice.extract())
        if buy:actions.append(buy.extract())
        copy.append(brief)
        purchase=soup.new_tag('div',id='purchase-decision',attrs={'class':'pdp-purchase'})
        for node in actions:purchase.append(node)
        if not buy:
            p=soup.new_tag('p');p.string='Reference profile · purchase link unavailable';purchase.append(p)
            link=soup.new_tag('a',href='#product-alternatives',attrs={'class':'button light'});link.string='Compare alternatives';purchase.append(link)
        brief.insert_before(purchase)
        wrapper=hero.parent
        if 'product-decision-layout' in wrapper.get('class',[]):wrapper.replace_with(hero.extract())
        intro=article.select_one('.note')
        if intro:intro['class']=['pdp-method']
        # Preserve all existing sections and factual copy, reorganizing their containers.
        sections=[]
        for idx,heading in enumerate(list(article.find_all('h2',recursive=False))):
            block=soup.new_tag('section',attrs={'class':'pdp-detail-block'})
            label=heading.get_text(' ',strip=True)
            slug='product-section-'+str(idx+1);heading['id']=slug
            nodes=[heading];node=heading.next_sibling
            while node and getattr(node,'name',None)!='h2':
                nxt=node.next_sibling;nodes.append(node);node=nxt
            for node in nodes:block.append(node.extract())
            sections.append((label,block))
        article['class']=['article','product-reading','pdp-reading']
        if overview:
            detail=soup.new_tag('section',attrs={'class':'pdp-detail-block'})
            heading=soup.new_tag('h2');heading.string='Product overview';detail.append(heading)
            for paragraph in overview:detail.append(paragraph)
            article.append(detail)
        fit=soup.new_tag('div',id='product-fit',attrs={'class':'pdp-fit-grid'})
        specs=soup.new_tag('div',id='product-label',attrs={'class':'pdp-label-layout'})
        usage=soup.new_tag('div',id='product-routine',attrs={'class':'pdp-routine-layout'})
        rest=[];faq=[];sources=[]
        for label,block in sections:
            if label.startswith('Who might') or label.startswith('What distinguishes') or 'may not fit' in label:fit.append(block)
            elif 'specifications' in label.lower():specs.append(block)
            elif label.startswith('Using '):usage.append(block)
            elif 'questions' in label.lower():faq.append(block)
            elif 'sources and buying guides' in label.lower():sources.append(block)
            else:rest.append(block)
        nav=soup.new_tag('nav',attrs={'class':'pdp-section-nav','aria-label':'Product guide sections'})
        for slug,label in [('product-fit','Fit & features'),('product-label','Label facts'),('product-routine','Your routine'),('product-alternatives','Alternatives')]:
            a=soup.new_tag('a',href='#'+slug);a.string=label;nav.append(a)
        hero.insert_after(nav)
        article.append(fit)
        snapshot=soup.new_tag('section',attrs={'class':'pdp-amazon-check','aria-label':'Amazon version check'})
        title=soup.new_tag('h2');title.string='Amazon listing check';snapshot.append(title)
        stamp=soup.new_tag('p',attrs={'class':'pdp-check-date'});stamp.string='Checked December 18, 2026 · exact ASIN '+asin;snapshot.append(stamp)
        p=soup.new_tag('p');p.string=MISMATCH.get(asin,AMAZON.get(asin,''));snapshot.append(p)
        note=soup.new_tag('p');note.string='Listing text is retailer information, not a current batch test. Price, seller, ingredients and availability can change; the exact package panel remains the deciding reference.';snapshot.append(note)
        if asin in INGREDIENTS:
            p=soup.new_tag('p');p.string=INGREDIENTS[asin];snapshot.append(p)
        if asin not in MISMATCH:
            p=soup.new_tag('p');p.string='Package contents: the Amazon listing reports one item. Additional gifts, accessories or multi-pack bundles have not been established for this selected listing.';snapshot.append(p)
        if asin not in MISMATCH:
            link=soup.new_tag('a',href='https://www.amazon.com/dp/'+asin,target='_blank',rel='noopener',attrs={'data-source':'amazon-listing'});link.string='Read the source listing';snapshot.append(link)
        specs.append(snapshot);article.append(specs)
        if asin in PREPARATION:
            p=soup.new_tag('p');p.string=PREPARATION[asin]+' This is preparation information from the listing, not a personal intake recommendation. Follow the current package if its instructions differ.';usage.append(p)
        article.append(usage)
        for block in rest:article.append(block)
        reviews=soup.new_tag('section',attrs={'class':'pdp-review-context'});heading=soup.new_tag('h2');heading.string='How to interpret customer reviews';reviews.append(heading)
        p=soup.new_tag('p');p.string='Check whether comments describe this exact flavor, formula and package. Marketplace reviews may combine variants; taste and tolerance reports are individual experiences. A current variant-specific rating has not been established here, so we do not display a borrowed star score.';reviews.append(p);article.append(reviews)
        for block in faq+sources:article.append(block)
        alternatives=main.select_one('section.section')
        if alternatives:alternatives['id']='product-alternatives'
        final=soup.new_tag('section',attrs={'class':'pdp-final'})
        heading=soup.new_tag('h2');heading.string='Make the version match first';final.append(heading)
        p=soup.new_tag('p');p.string='Use the exact label and the limitations above to decide whether this profile fits your shortlist.';final.append(p)
        a=soup.new_tag('a',href='#purchase-decision',attrs={'class':'button'});a.string='Check purchase options' if buy else 'Return to version summary';final.append(a);main.append(final)
        render(main,asin,facts,PREPARATION,MISMATCH)
        h=h[:match.start()]+str(main)+h[match.end():]
        h=h.replace('</head>','<link rel="stylesheet" href="/product-layout.css?v=showcase2"><script defer src="/product-gallery.js?v=2"></script></head>')
        h=h.replace('</header>','</header><div class="guide-strip">Strength &amp; supplement guides for women 40+</div>',1)
        pages[path]=h
        report.append({'asin':asin,'path':path,'matched_image':bool(img),'amazon_version_match':asin not in MISMATCH,'purchase_link':bool(buy),'gallery_images':1 if img else 0})
    for asset in ['product-layout.css','product-gallery.js']:
        (out/asset).write_text((ROOT/asset).read_text(encoding='utf-8'),encoding='utf-8')
    (ROOT/'docs/product-layout-20261218.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
