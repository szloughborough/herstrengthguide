"""Evidence-bounded repairs to the eleven product guide templates."""
from pathlib import Path
from html import escape
import json, re

ROOT = Path(__file__).parent
REVIEW = '/reviews/warrior-blend-unflavored/'
COMPARISON = '/comparisons/protein-types/'
SWEET = '/guides/without-sweeteners/'

# Distinct introductions and version questions use existing product evidence only.
COPY = {
'B0F7J5CC4X': (
 'French Vanilla and 30 servings identify this whey concentrate listing. Compare it with isolate or an unflavored powder around your meals; the available descriptive copy mixes flavors, so the current French Vanilla ingredient panel remains essential.',
 'How can I compare flavored concentrate with plain isolate?',
 'If you want to know what changing the whey type costs, compare the same flavor in both forms. Moving from French Vanilla concentrate to unflavored isolate changes the recipe as well as the whey type.',
 'An earlier listing image showed French Vanilla concentrate in a 30-serving package. The December check found Salted Caramel at the same listing. A flavor change can also change the sweeteners and nutrition, so the old photo can identify the product you wanted but cannot confirm what will arrive.'),
'B01EXHI95S': (
 'Whey+ is the unflavored isolate profile in this comparison. The available retailer fields disagree on protein grams, and the available product image shows a different flavor. We leave those details unresolved and provide no purchase link for this version.',
 'Which Whey+ Unflavored fields still need checking?',
 'Check the protein grams, the weight of a serving and the number of servings on the unflavored tub. Use all three figures from one label. The Strawberry Banana product photo cannot confirm the unflavored recipe.',
 'This profile identifies milk-derived whey isolate in an unflavored, 30-serving listing. The category differs from whey concentrate, but that distinction does not resolve conflicting retailer nutrition fields. We do not publish a protein figure or use a different-flavor image as evidence for the package described here.'),
'B07HHJ1CHX': (
 'Casein+ French Vanilla uses milk-derived micellar casein. If you already use whey, compare the protein source and the current flavor panel before adding a second tub. This page does not infer a benefit from the source name or make an absorption-speed claim.',
 'Casein+ vs whey: which protein source are you comparing?',
 'Casein and whey are different milk-derived protein categories. French Vanilla identifies the flavor considered here, but manufacturer sections do not consistently establish its protein amount. Use the current panel to compare grams and ingredients instead of borrowing another flavor’s figures.',
 'The manufacturer identifies micellar casein as the protein source and French Vanilla as the selected flavor. Those are the useful distinctions from whey and egg-white powders here. Protein figures differ across manufacturer sections, so the exact package panel takes priority over a single product-family claim.'),
'B0F978DLDW': (
 'Egg+ French Vanilla gives you an egg-white protein source to compare with whey, casein and plant blends. The selected listing is 20 servings. Read this flavor’s ingredients and egg-allergen information before treating a change of protein source as a suitable choice.',
 'Egg+ vs milk-derived protein: what changes on the label?',
 'The source changes from milk to egg white. The French Vanilla label still needs its own ingredient, serving and allergen checks; source choice and flavor choice are separate decisions. Do not carry another Egg+ flavor’s nutrition into this 20-serving listing.',
 'The manufacturer identifies egg-white protein, and this selected French Vanilla listing specifies 20 servings. That makes the source distinct from whey, casein and plant blends. The manufacturer covers multiple flavors, so this profile leaves exact protein grams unresolved until the matching flavor panel can establish them.'),
'B0D64HBCQF': (
 'This Legion listing is the unflavored, 60-serving creatine powder. The manufacturer describes a single-ingredient formula with 5g creatine monohydrate per serving. Match that package rather than the separate 100-serving version, and keep creatine separate from your protein-powder decision.',
 'Legion creatine 60 vs 100 servings: which package is listed?',
 'The linked offer is the 60-serving version. The manufacturer also sells 100 servings, so compare the package count before using its label or price. An unflavored single-ingredient powder is a different purchase from a formula combining creatine with other ingredients.',
 'The manufacturer describes the unflavored formula as a single ingredient and lists 5g creatine monohydrate per serving. The selected offer is 60 servings, while another manufacturer version has 100. Match the count at checkout; these package facts are not a personal dose recommendation or a brand-effectiveness comparison.'),
'B005P0JMH2': (
 'Whey Factors is the unflavored, milk-derived concentrate in this 2 lb listing. The manufacturer lists 19g protein per 26g serving. That distinction between protein and powder is useful when comparing a flavored whey product or calculating the cost of equivalent protein.',
 'Whey Factors 2 lb: which serving panel are you using?',
 'Match the selected 2 lb package, then read the labeled serving count. The manufacturer’s 19g protein and 26g powder figures describe different measurements. An online mineral-table unit inconsistency is a reason not to reproduce the entire nutrition panel here.',
 'The manufacturer lists 19g protein per 26g serving and identifies whey concentrate from milk with an enzyme blend. This selected listing is unflavored and 2 lb. The enzyme blend does not resolve individual tolerance, and an inconsistent mineral-table unit is excluded rather than reproduced as a verified value.'),
'B09K29LFJV': (
 'NATURELO Vanilla combines pea and brown rice protein and uses organic stevia, according to the manufacturer. It is a plant-based option to compare if you want a flavored powder; it is not the unsweetened path. The selected listing has 20 servings.',
 'NATURELO Vanilla: plant-based or unsweetened?',
 'Plant source and sweetener status answer different questions. This manufacturer page identifies organic stevia but mixes vanilla imagery with chocolate-specific copy. We use the source and sweetener descriptions without importing chocolate calories or protein figures into the vanilla profile.',
 'The manufacturer identifies pea and brown rice proteins and organic stevia; the selected vanilla listing has 20 servings. Plant-based describes the protein source, while the stevia description makes this a different choice from an unsweetened powder. Chocolate-specific nutrition copy is not used to fill the vanilla fields.'),
'B0HNMPQ22V': (
 'The retailer listing label identifies Classic Plus Chocolate with 30 servings and 17g protein per serving. Compare that chocolate plant blend with a separately labeled unflavored option rather than treating the Sunwarrior name as one shared formula.',
 'Classic Plus Chocolate vs unflavored blends: which label matches?',
 'Chocolate, 30 servings and 17g protein are the identifying details in this retailer label image. A different Classic Plus size or an unflavored Warrior Blend package needs its own panel. Flavor and serving count are part of the version, not interchangeable brand-level facts.',
 'The label image in the retailer listing identifies Chocolate Classic Plus with 30 servings and 17g protein per serving. The package describes a plant blend with five protein sources. Those details distinguish the selected version; they do not establish the ingredients or nutrition of unflavored Warrior Blend or other sizes.'),
'B0GV1M27QX': (
 'Clear Protein Lemon Ice is a pea-protein-isolate drink powder, with 19g protein per serving listed by the manufacturer. It uses steviol glycosides and monk fruit. A clear-style drink is therefore a different format, not evidence of an unsweetened ingredient list.',
 'Clear Protein Lemon Ice: clear-style or unsweetened?',
 'The manufacturer’s ingredients identify pea protein isolate, malic and citric acids, steviol glycosides and monk fruit. Directions specify cold water. Compare that combination with your preferred format and sweetener requirements, rather than inferring hydration or electrolyte properties from the drink’s appearance.',
 'The manufacturer lists 19g protein per serving for Lemon Ice and identifies pea protein isolate with steviol glycosides and monk fruit. This is not an unsweetened choice. Cold-water directions describe how the product is prepared; they do not turn a protein powder into an electrolyte or hydration product.'),
'B09MR5D5YS': (
 'The retailer listing label shows a 300g tub with 5g creatine per serving and 60 servings. This is the unflavored Sunwarrior creatine profile, separate from protein powders. Match those package details when comparing it with Legion’s 60-serving creatine listing.',
 'Sunwarrior creatine 300g: how do 5g and 60 servings relate?',
 'The 300g, 5g and 60-serving figures belong to the label image in this retailer listing. They distinguish total tub weight from creatine per serving. Compare the exact version and current ingredients, and keep the absence of a named current-batch report visible in the decision.',
 'The label image in the retailer listing states 5g creatine per serving in a 300g tub with 60 servings. These are package identifiers for the selected unflavored version, not evidence of a personal requirement. A named laboratory report for the current batch has not been verified in this guide.'),
'B07176RL5T': (
 'Warrior Blend Unflavored here means the 375g, 15-serving package. The retailer front-label image lists 19g protein per serving and describes it as unflavored / unsweetened. The 750g reference is a separate package, so keep the version clear before comparing its label or price.',
 'Warrior Blend 375g vs 750g: size, servings and protein compared',
 'The 375g retailer front-label image lists 15 servings and 19g protein per serving. The separate 750g retailer panel lists 30 servings, 25g powder and 19g protein per serving. The table below separates labeled facts from arithmetic; it does not transfer full ingredients or facility statements between sizes.',
 'The retailer front-label image identifies Unflavored / Unsweetened Warrior Blend in a 375g package with 15 servings and 19g protein per serving. Manufacturer support also identifies unflavored options. The full 750g panel is assessed separately; it is not evidence for every ingredient or allergen statement on this smaller package.'),
}

# Missing exact-flavor values are explicitly unresolved, never copied from peers.
SPECS = {
'B0F7J5CC4X': ['30 (selected listing)', 'Not established for French Vanilla', 'Not established for French Vanilla', 'Check current French Vanilla ingredients'],
'B01EXHI95S': ['30 (selected listing)', 'Not established for this version', 'Conflicting retailer values; omitted', 'Unflavored; confirm current full ingredients'],
'B07HHJ1CHX': ['Not established for this flavor', 'Use current French Vanilla panel', 'Manufacturer sections differ; omitted', 'Check current French Vanilla ingredients'],
'B0F978DLDW': ['20 (selected listing)', 'Not established for French Vanilla', 'Not established for French Vanilla', 'Check current French Vanilla ingredients'],
'B0D64HBCQF': ['60 (selected offer)', '5g creatine monohydrate (manufacturer)', 'Not applicable: creatine, not protein powder', 'Manufacturer describes a single-ingredient formula'],
'B005P0JMH2': ['Confirm selected 2 lb package', '26g powder (manufacturer)', '19g (manufacturer)', 'Unflavored; confirm current full ingredients'],
'B09K29LFJV': ['20 (selected listing)', 'Not established for Vanilla', 'Not established for Vanilla', 'Organic stevia (manufacturer); not unsweetened'],
'B0HNMPQ22V': ['30 (retailer listing label)', 'Not established from the reference label', '17g (retailer listing label)', 'Chocolate flavor; check current sweeteners'],
'B0GV1M27QX': ['15 (selected listing)', 'Use current Lemon Ice panel', '19g (manufacturer)', 'Steviol glycosides and monk fruit; not unsweetened'],
'B09MR5D5YS': ['60 (300g retailer listing label)', '5g creatine (retailer listing label)', 'Not applicable: creatine, not protein powder', 'Unflavored; confirm current full ingredients'],
'B07176RL5T': ['15 (375g retailer front label)', '25g calculated as 375g ÷ 15; scoop label not verified', '19g (375g retailer front label)', 'Front label says unflavored / unsweetened; confirm full ingredients'],
}


def apply(pages, out):
    facts = json.loads((ROOT / 'catalog-expansion.json').read_text(encoding='utf-8'))
    links = json.loads((ROOT / 'affiliate-links.json').read_text(encoding='utf-8'))
    audit = []
    for asin, values in facts.items():
        slug, name, variant = values[:3]
        path = '/products/' + slug + '/'
        h = pages[path]
        short = name.replace('Legion ', '').replace('Sunwarrior ', '').replace('Natural Factors ', '').replace('NATURELO ', '')
        intro, comparison_h, comparison, distinction = COPY[asin]
        h = h.replace('<p>Compare the exact version with your preferences before deciding what belongs in your routine.</p>', '<p>' + escape(intro) + '</p>', 1)
        old = '<h2>Comparing this ' + escape(short) + ' version</h2>'
        h = re.sub(re.escape(old) + r'<p>.*?</p>', lambda _: '<h2>' + escape(comparison_h) + '</h2><p>' + escape(comparison) + '</p>', h, count=1, flags=re.S)
        old = '<h2>What distinguishes ' + escape(short) + '?</h2>'
        h = re.sub(re.escape(old) + r'<p>.*?</p>', lambda _: old + '<p>' + escape(distinction) + '</p>', h, count=1, flags=re.S)
        if asin == 'B07HHJ1CHX':
            h = h.replace('Milk-derived whey is not an alternative for milk-protein allergy.', 'Milk-derived casein is not an alternative for a milk-protein allergy.')
        if asin == 'B0F978DLDW':
            h = h.replace('Milk-derived whey is not an alternative for milk-protein allergy.', 'This product uses egg-white protein; check the egg-allergen information on the current tub.')
        if asin == 'B005P0JMH2':
            h = h.replace('A plant-based label is not proof that a product is free from every allergen. ', '')
            h = h.replace('<td>Milk-derived whey concentrate</td>', '<td>Milk-derived whey (see the ingredient discrepancy below)</td>')
        if asin == 'B0F7J5CC4X':
            h = h.replace(escape(values[4]), 'Earlier French Vanilla imagery and chocolate copy conflict with the current Salted Caramel listing. Confirm the selected flavor before relying on any nutrition figures.')
        replacements = {
            'the title and inspected image identify vanilla': 'the retailer title and listing image identify French Vanilla',
            'The inspected package identifies whey concentrate and French Vanilla.': 'The label image in the retailer listing identifies whey concentrate and French Vanilla.',
            'The inspected front label shows chocolate, 30 servings and 17g protein.': 'The label image in the retailer listing shows chocolate, 30 servings and 17g protein.',
            'The inspected package identifies Classic Plus': 'The label image in the retailer listing identifies Classic Plus',
            'The inspected 300g front label lists 5g creatine and 60 servings.': 'The 300g label image in the retailer listing lists 5g creatine and 60 servings.',
            'The inspected label states 5g creatine per serving in a 300g tub.': 'The label image in the retailer listing states 5g creatine per serving in a 300g tub.',
            'The inspected 375g front label lists 19g protein.': 'The 375g front-label image in the retailer listing lists 19g protein.',
            'The inspected front label identifies unflavored, unsweetened Warrior Blend': 'The front-label image in the retailer listing identifies unflavored, unsweetened Warrior Blend',
            'The separately reviewed 750g package is a different size, so its full nutrition panel is not reproduced here.': 'The separately assessed 750g retailer panel belongs to a different package, so its full nutrition panel is not reproduced as 375g data. <a href="' + REVIEW + '">See how the 750g package compares on our label review</a>.',
        }
        for old, new in replacements.items():
            h = h.replace(old, new)
        rows = ''.join('<tr><th scope="row">' + label + '</th><td>' + escape(value) + '</td></tr>' for label, value in zip(['Servings', 'Serving size', 'Protein per serving', 'Sweetener status'], SPECS[asin]))
        h = re.sub(r'(<caption>Package and format</caption>.*?)(</table>)', lambda m: m[1] + rows + m[2], h, count=1, flags=re.S)
        if asin == 'B07176RL5T':
            h = h.replace('<td>Unflavored · 15 servings</td>', '<td>Unflavored 375g · 15 servings</td>', 1)
            h = h.replace('<h2>Warrior Blend specifications</h2>', '<h2>Warrior Blend 375g specifications</h2>')
            matrix = '<div class="table-wrap" role="region" aria-label="Warrior Blend package comparison" tabindex="0"><table><caption>375g and 750g reference packages: do not transfer complete panels</caption><thead><tr><th scope="col">Package</th><th scope="col">Servings</th><th scope="col">Powder per serving</th><th scope="col">Protein per serving</th><th scope="col">UPC</th></tr></thead><tbody><tr><th scope="row">375g front-label reference</th><td>15</td><td>25g calculated (375g ÷ 15), not a verified scoop label</td><td>19g</td><td>Not established here</td></tr><tr><th scope="row"><a href="' + REVIEW + '">750g label review</a></th><td>30</td><td>25g listed on retailer panel</td><td>19g</td><td>814784024295</td></tr></tbody></table></div>'
            h = h.replace('<p>' + escape(comparison) + '</p>', '<p>' + escape(comparison) + '</p>' + matrix, 1)
        if asin in ['B09K29LFJV', 'B0GV1M27QX', 'B07176RL5T', 'B005P0JMH2']:
            heading = '<h2>When ' + escape(short) + ' may not fit</h2>'
            h = re.sub(re.escape(heading) + r'(<p>.*?</p>)', lambda m: heading + m[1] + '<p><a href="' + SWEET + '">Unflavored does not mean unsweetened — what to check</a>.</p>', h, count=1, flags=re.S)
        if asin in ['B07HHJ1CHX', 'B0F978DLDW', 'B005P0JMH2', 'B09K29LFJV', 'B07176RL5T']:
            h = h.replace('<h2>' + escape(short) + ' sources and buying guides</h2>', '<h2>' + escape(short) + ' sources and buying guides</h2><p><a href="' + COMPARISON + '">Compare whey, casein, egg and plant protein</a>.</p>', 1)
        if asin in links:
            # Keep the exact hero purchase destination, with disclosure before it.
            commission = 'We may earn a commission from eligible purchases through the links on this page, at no additional cost to you.'
            h = h.replace(' ' + commission, '')
            notice = '<p class="affiliate-notice">This page includes affiliate links. ' + commission + ' <a href="/disclosure/">Affiliate disclosure</a>.</p>'
            h = re.sub(r'(<a class="button"[^>]*rel="[^"]*sponsored[^"]*"[^>]*>)', lambda m: notice + m[1], h, count=1)
            h = re.sub(r'<h2>Check the .*? offer</h2>.*?(?=<h2>)', '<h2>How to verify the exact version on Amazon</h2><p>Before purchasing, match the flavor, package count, seller and delivery details. Read the current ingredient panel and confirm that the offer matches the version described above.</p>', h, count=1, flags=re.S)
        # A card's serving count belongs to its named alternative, not this product.
        h = h.replace('<div class="product-grid">', '<p>These are separately labeled alternatives. Each card’s flavor and serving count belong to the product named on that card.</p><div class="product-grid">', 1)
        if 'creatine' in slug:
            h = h.replace('<p>These are separately labeled alternatives.', '<p>Protein powders and creatine serve different purposes and are not interchangeable. These are separately labeled alternatives.', 1)
        pages[path] = h
        audit.append({'asin': asin, 'url': path, 'specifications': dict(zip(['servings', 'serving_size', 'protein', 'sweeteners'], SPECS[asin])), 'purchase_ctas': 1 if asin in links else 0, 'sources': [values[5]], 'image_policy': 'Exact existing hero image, or branded fallback if no matched product image'})
    pages['/protein/'] = pages['/protein/'].replace('</main>', '<aside class="note"><p>Comparing a separate supplement? <a href="/creatine/">Explore the creatine product guides</a>. Protein powders and creatine serve different purposes; choosing one does not mean you need the other.</p></aside></main>', 1)
    pages['/disclosure/'] = pages['/disclosure/'].replace('</article>', '<h2>Amazon purchase links</h2><p>Our current affiliate purchase links lead to Amazon. We may earn a commission from eligible purchases. Commission rates do not determine product inclusion, comparisons or rankings; dietary fit and available evidence come first.</p></article>', 1)
    (ROOT / 'docs/product-refresh-evidence-20261130.json').write_text(json.dumps(audit, indent=2), encoding='utf-8')
