"""Product guide components shared by all exact-version profiles."""
from html import escape
from bs4 import BeautifulSoup
from pathlib import Path
from PIL import Image

# Display facts are scoped to the listed flavor. See catalog-expansion.json,
# product_refresh.py and the dated Amazon snapshot in product_layout.py.
# Short name, key figure, unit context, source, preparation/identity, comparison.
DATA = {
 'B0D64HBCQF': ('Legion Creatine','5 g','creatine per serving','Single-ingredient monohydrate','Mix with 10–12 fl oz of your drink','B09MR5D5YS'),
 'B09MR5D5YS': ('Sunwarrior Creatine','5 g','creatine per serving','Micronized monohydrate','Mix one scoop with 8–12 fl oz','B0D64HBCQF'),
 'B07HHJ1CHX': ('Legion Casein+','8–10 oz','liquid per serving','Micellar casein from milk','Sweetened with stevia leaf extract','B0F978DLDW'),
 'B005P0JMH2': ('Whey Factors','19 g','protein per serving','26 g of powder per serving','Check the milk and soy statement','B07176RL5T'),
 'B0F978DLDW': ('Legion Egg+','20','servings per pack','Egg-white protein','Contains egg • unsuitable for vegans','B09K29LFJV'),
 'B09K29LFJV': ('NATURELO Plant Protein','20','servings per pack','Pea and brown rice proteins','Sweetened with organic stevia','B0F978DLDW'),
 'B0GV1M27QX': ('Clear Protein','19 g','protein per serving','Pea protein isolate','Mix with 16 fl oz of cold water','B0HNMPQ22V'),
 'B0HNMPQ22V': ('Classic Plus','17 g','protein per serving','Five plant protein sources','Chocolate with pea and brown rice','B0GV1M27QX'),
 'B07176RL5T': ('Warrior Blend','19 g','protein per serving','Unsweetened plant blend','375 g pack • 15 servings','B0HNMPQ22V'),
 'B0F7J5CC4X': ('Legion Whey','30','servings per pack','Milk-derived whey concentrate','Amazon currently shows Salted Caramel','B01EXHI95S'),
 'B01EXHI95S': ('Legion Whey+','30','servings per pack','Milk-derived whey isolate','Amazon currently shows Strawberry Banana','B0F7J5CC4X'),
}
GUIDES = {
 'creatine': ('Creatine after 50','/guides/creatine-basics/','How does creatine fit into strength training?', 'A woman with a water bottle at the gym'),
 'training': ('Beginner training','/training/','Plan your first two strength sessions.', 'Women practicing a strength exercise'),
 'protein': ('Choosing protein','/guides/choosing-protein/','Do your meals already cover your protein needs?', 'Illustration for the protein buying guide'),
 'types': ('Protein sources','/comparisons/protein-types/','Compare whey, egg, casein and plant powders.', 'Illustration for the protein source comparison'),
 'sweeteners': ('Sweeteners','/guides/without-sweeteners/','Spot stevia, monk fruit and other sweeteners.', 'Illustration for the ingredient guide'),
 'warrior': ('Warrior Blend','/reviews/warrior-blend-unflavored/','Read the separate 750 g package review.', 'Illustration for the Warrior Blend review'),
}

def fragment(html):
    return BeautifulSoup(html,'html.parser')

def photo(key):
    src='strength-training' if key=='training' else 'blog-'+key
    return f'<img src="/assets/{src}.webp" loading="lazy" alt="{GUIDES[key][3]}"/>'

def pack(asin, facts):
    if asin=='B01EXHI95S':
        return '<span class="no-pack">Whey+</span>'
    return f'<img src="/assets/{asin}.webp" alt="{escape(facts[asin][1])}" loading="lazy"/>'

def render(main, asin, facts, prep, mismatch):
    v=facts[asin]
    short,number,unit,source,feature,peer=DATA[asin]
    other,qty,context,other_source,other_feature,_=DATA[peer]
    other_url='/products/'+facts[peer][0]+'/'
    creative='creatine' in v[0]
    keys=['creatine','training','protein','types'] if creative else ['protein','types','sweeteners','training']
    if asin=='B07176RL5T': keys[-1]='warrior'
    hero=main.select_one('.pdp-hero')
    buy=hero.select_one('.pdp-purchase').extract()
    active=bool(buy.select_one('[rel~=sponsored]'))
    h1=hero.h1.extract()
    guide=hero.select_one('a[href^="/guides/"]').extract()
    guide.attrs.pop('class',None)
    guide.string='Read the buying guide →'
    picture=hero.select_one('.pdp-image-link')
    first=picture.extract() if picture else '<span class="unverified">Whey+<small>Unflavored isolate<br>Matching photo unavailable</small></span>'
    hero.clear()
    current=pack(asin,facts)
    alt=pack(peer,facts)
    if not picture:
        alt='<span class="no-pack">Whey</span>'
    articles=main.select_one('.pdp-reading')
    method=articles.select_one('.pdp-method').extract()
    overview=articles.select_one(':scope > .pdp-detail-block')
    if overview and overview.h2.text=='Product overview':
        note=overview.p.extract()
        overview.decompose()
    else:
        note=fragment(f'<p>{escape(v[6])}</p>')
    flavor=v[2].split(' · ')[0]
    # The five gallery views use the original packshot, editorial graphics and a guide photo.
    cover=f'<span class="cover">{first}</span>'
    metric=f'<span class="metric"><b>{number}</b><small>{unit}</small>{current}</span>'
    versus=f'<span class="versus"><span>{current}{short}</span><b>vs</b><span>{alt}{other}</span></span>'
    label=f'<span class="sheet"><b>Label guide</b><span>{v[2]}</span><span>{number} {unit}</span><span>{source}</span><span>{feature}</span></span>'
    lifestyle=f'<span class="scene">{photo(keys[0])}<strong>{GUIDES[keys[0]][0]}</strong></span>'
    views=[('Product',cover),('Per serving' if 'per serving' in unit else 'Package facts',metric),('Compare',versus),('Label guide',label),('Guide',lifestyle)]
    if not picture:
        views=[('Version',cover),('Pack size',metric),('Label guide',label)]
    slides=buttons=''
    for i,(title,art) in enumerate(views):
        slides+=f'<div class="frame" id="view-{i}" {"" if not i else "hidden"}>{art}</div>'
        thumb=f'<span class="cover">{current}</span>' if i==0 else art
        buttons+=f'<button type="button" aria-controls="view-{i}" aria-pressed="{str(i==0).lower()}" aria-label="{title}"><span aria-hidden="true">{thumb}</span></button>'
    identity='Amazon listing matches this version' if asin not in mismatch else 'Different flavor on Amazon'
    if not active:
        buy.p.string='This version is for reference only. '+('The linked review covers the 750 g pack.' if asin not in mismatch else 'The Amazon flavor differs.')
    side=f"""<div class="gallery"><div class="stage">{slides}</div>
    <div class="film" role="group" aria-label="Product gallery">{buttons}</div>
    <aside class="take"><b>Our take</b>{note}{guide}</aside></div>"""
    check='Flavor mismatch' if asin in mismatch else 'Amazon listing checked'
    badge=number+' servings' if unit=='servings per pack' else number
    flag='!' if asin in mismatch else '✓'
    state='warning' if asin in mismatch else 'matched'
    cta='Compare versions' if not active else 'Compare products'
    summary=f"""<div class="pdp-decision">
    <div class="verified {state}"><span aria-hidden="true">{flag}</span> {check} <small>December 18, 2026</small></div>
    <div class="heading">{h1}<strong>{badge}</strong></div>
    <a class="shortcut" href="#purchase-decision">{'See buying options' if active else 'See alternatives'} ↓</a>
    <p class="lead">{'Milk-derived whey powder' if asin=='B005P0JMH2' else escape(v[3])}</p>
    <ul class="features"><li>{number} {unit}</li><li>{source}</li><li>{feature}</li></ul>
    <h2>{cta}</h2>
    <div class="choices">
    <div class="choice chosen"><span class="variant">{current}<span><b>{v[1]}</b>{v[2]}</span><em>This guide</em></span>
    <span class="stripe">{'Check milk and soy on the current label' if asin=='B005P0JMH2' else identity}<b>{'✓' if asin not in mismatch and asin!='B005P0JMH2' else '!'}</b></span></div>
    <a class="choice" href="{other_url}"><span class="variant">{alt}<span><b>{facts[peer][1]}</b>{facts[peer][2]}</span><em>View guide ↗</em></span>
    <span class="stripe">{other_source}<b>{qty} {context}</b></span></a>
    </div>{buy}</div>"""
    hero.append(fragment(side+summary))
    nav=main.select_one('.pdp-section-nav')
    nav.select_one('[href="#product-fit"]').string='Product features'
    cards=''.join(f'<a href="{GUIDES[k][1]}">{photo(k)}<b>{GUIDES[k][0]} ↗</b><span>{GUIDES[k][2]}</span></a>' for k in keys)
    nav.insert_after(fragment(f'<section class="stories"><h2>Strength guides for women over 40</h2><div>{cards}</div></section>'))
    if unit==context:
        maximum=max(int(number.split()[0]),int(qty.split()[0]))
        bars=''.join(f'<div><div class="bar" style="height:{int(n.split()[0])*160//maximum}px"><b>{n}</b></div><strong>{name}</strong></div>' for n,name in [(number,short),(qty,other)])
        chart=f'<div class="chart">{bars}</div>'
        detail={'protein per serving':'Grams of protein per labeled serving. Scoop sizes can vary.', 'creatine per serving':'Both tubs list 60 servings. Compare their mixing directions and the price for the whole tub.', 'servings per pack':'Servings per package. Compare the protein grams on the flavor you choose.'}[unit]
    else:
        chart=f'<div class="chart pair"><div>{current}<strong>{source}</strong></div><div>{alt}<strong>{other_source}</strong></div></div>'
        detail='Compare the protein source first. Both options are French Vanilla, with different allergen considerations.'
    compare=f"""<section class="duel"><div><div><h2>{short} vs. {other}</h2><p>{detail}</p><a class="button" href="{other_url}">Explore {other} →</a></div>{chart}</div></section>"""
    fit=articles.select_one('#product-fit').extract()
    blocks=fit.select('section')
    fit.insert(0,fragment(f'<h2>Is {short} a fit for you?</h2>'))
    for block,art in zip(blocks,[photo('training' if creative else 'protein'),metric,photo('types' if creative else 'sweeteners')]):
        block.insert(0,fragment(f'<div class="feature-art">{art}</div>'))
    specs=articles.select_one('#product-label').extract()
    routine=articles.select_one('#product-routine').extract()
    version=routine.select_one('#version-notes')
    if version: specs.insert(0,version.extract())
    steps=[('Match the package',v[2]+' · '+v[3]+'.'),('Measure the serving','Use the serving size printed on this package. Scoops can differ between formulas.'),('Mix your drink',prep.get(asin,'Follow the liquid amount and mixing instructions on the current '+flavor+' label.').replace('The retailer directions describe ','Amazon lists '))]
    if asin in mismatch:
        steps=[('Check the flavor',feature+'. This guide covers '+flavor+'.'),('Read the ingredient list',source+' contains milk.'),('Check the panel','Confirm the grams of protein per serving on this flavor before comparing prices.')]
    steps_html=''.join(f'<div><b>Step {i}</b><strong>{a}</strong><p>{b}</p></div>' for i,(a,b) in enumerate(steps,1))
    routine.insert(0,fragment(f"""<div class="steps"><h2>{'How to check' if asin in mismatch else 'How to use'} {short}</h2>{steps_html}<a class="button" href="#purchase-decision">{'Check purchase options' if active else 'Compare alternatives'} ↑</a></div>"""))
    if asin in prep: routine.find_all('p',recursive=False)[-1].decompose()
    if picture:
        routine.append(fragment(f'<div aria-hidden="true" class="side-art">{current}{current}</div>'))
    # Group secondary reading into accessible disclosures, keeping native FAQs separate.
    notes=fragment('<div class="notes"><h2>Before you choose</h2></div>').div
    for block in list(articles.select(':scope > section')):
        if block.select_one('details') or 'sources and buying guides' in block.h2.text.lower():continue
        heading=block.h2
        toggle=fragment(f'<button type="button" aria-expanded="true" aria-controls="note-{len(notes.select("button"))}">{escape(heading.text)}</button>').button
        heading.clear()
        heading.append(toggle)
        content=fragment(f'<div id="{toggle["aria-controls"]}"></div>').div
        for node in list(heading.next_siblings):content.append(node.extract())
        block.append(content)
        notes.append(block.extract())
    for item in reversed([fragment(compare),fit,specs,routine,notes]):
        articles.insert(0,item)
    method.name='p'
    notes.append(method)
    final=main.select_one('.pdp-final')
    final.h2.string=v[1]
    final.p.string=v[2]+' · '+source
    if picture: final.insert(0,fragment(current))
    for image in main.select('img:not([width])'):
        with Image.open(Path(__file__).parent/'dist'/image['src'].lstrip('/')) as asset:
            image['width'],image['height']=map(str,asset.size)
