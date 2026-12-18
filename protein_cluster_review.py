"""Focused editorial/SEO repairs for three supporting protein pages."""
import re
from html import escape

SWEET = '/guides/without-sweeteners/'
TYPES = '/comparisons/protein-types/'
REVIEW = '/reviews/warrior-blend-unflavored/'
FDA_SWEET = 'https://www.fda.gov/food/food-additives-petitions/high-intensity-sweeteners'
FDA_ALLERGY = 'https://www.fda.gov/consumers/consumer-updates/have-food-allergies-read-label'
SUPPORT = 'https://sunwarriorsupport.zendesk.com/hc/en-us/articles/36685649171476-Sweeteners-Unflavored-Products'
LABEL = 'https://www.vitacost.com/products/sunwarrior-warrior-blend-protein-unflavored-1-65-lbs-750-g-76184'
SOURCES = {SWEET: [FDA_SWEET, SUPPORT], TYPES: [FDA_ALLERGY], REVIEW: [LABEL, SUPPORT]}


def metadata(html, title, description):
    html = re.sub(r'<title>.*?</title>', '<title>' + escape(title) + '</title>', html, flags=re.S)
    return re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + escape(description, quote=True) + '">', html)


def contents(html, slugs):
    """Use meaningful fragments and preserve all previous heading IDs."""
    body = re.search(r'<article class="article">(.*?)</article>', html, re.S)[1]
    headings = re.findall(r'<h2(?: id="([^"]+)")?>(.*?)</h2>', body, re.S)
    links = []
    for i, (old, title) in enumerate(headings):
        slug = slugs[i]
        tag = '<h2' + (' id="' + old + '"' if old else '') + '>' + title + '</h2>'
        replacement = ('<span id="' + old + '"></span>' if old else '') + '<h2 id="' + slug + '">' + title + '</h2>'
        body = body.replace(tag, replacement, 1)
        links.append('<li><a href="#' + slug + '">' + title + '</a></li>')
    toc = '<nav class="toc" aria-label="On this page"><strong>On this page</strong><ul>' + ''.join(links) + '</ul></nav>'
    body = re.sub(r'<nav class="toc".*?</nav>', '', body, flags=re.S)
    first = body.index('<h2')
    # Place the navigation before any preserved legacy anchor.
    first = body.rfind('<span id=', 0, first) if '<span id=' in body[:first] else first
    body = body[:first] + toc + body[first:]
    return re.sub(r'<article class="article">.*?</article>', lambda _: '<article class="article">' + body + '</article>', html, count=1, flags=re.S)


def apply(pages):
    h = pages[SWEET]
    h = metadata(h, 'Protein Powder Without Stevia: How to Check Labels', 'Want protein powder without stevia? Check ingredient names, compare unsweetened and unflavored labels, and use our ingredient checker on the exact package.')
    h = h.replace('How to separate a front-label promise from the ingredient list.', 'Looking for protein powder without stevia? Check the complete ingredients for your exact flavor and size. A powder can be stevia-free and still contain another sweetener.')
    h = h.replace('Protein powder without stevia: three different label questions</h2>', 'Does stevia-free mean unsweetened?</h2>')
    h = h.replace('Use preference tests, not imagined taste reviews</h2>', 'What can you expect from an unflavored powder?</h2>')
    old = re.search(r'<p class="byline">.*?</p>', h, re.S)
    if old:
        h = h.replace(old[0], byline(), 1)
    h = h.replace('The FDA discusses steviol glycosides and monk fruit among high-intensity sweeteners.', 'The FDA discusses highly purified steviol glycosides among sweetening ingredients. Searching for “stevia” alone can therefore miss a relevant label term.')
    h = h.replace('<h2 id="section-4">', '<h2 id="section-4">', 1)
    h = h.replace('Return to the <a href="/guides/choosing-protein/">', '<a href="' + FDA_ALLERGY + '">FDA guidance on reading allergen labels</a> explains why the ingredient list and allergen information need a separate check.</p><p>Return to the <a href="/guides/choosing-protein/">', 1)
    h = h.replace('<aside class="related">', '<p>Choose the <a href="/reviews/warrior-blend-unflavored/">750g Warrior Blend label review</a> only when that is the package you are checking. The <a href="/products/sunwarrior-warrior-blend-unflavored/">375g product profile</a> is assessed separately. For more context, return to the <a href="/protein/">protein guide hub</a>.</p><aside class="related">', 1)
    h = contents(h, ['stevia-free-vs-unsweetened', 'ingredient-check', 'unflavored-expectations', 'allergen-check', 'ingredient-checker', 'exact-package-examples', 'sources', 'keep-exploring'])
    pages[SWEET] = h

    h = pages[TYPES]
    h = metadata(h, 'Whey vs Plant, Casein & Egg Protein: Compare Types', 'Compare whey concentrate, isolate, casein, egg and plant protein powders. Check sources, allergens, exact packages and dietary preferences before buying.')
    h = h.replace('<h1>Compare protein types.</h1>', '<h1>Whey, Plant, Casein or Egg: Compare Protein Types</h1>')
    h = h.replace('A research-based comparison of three options—not a tested product ranking.', 'Compare five protein powder types by source and dietary fit. Start with the ingredients you need to include or avoid, then inspect the exact product label.')
    h = h.replace('<div class="note">', byline() + '<div class="note">', 1)
    h = h.replace('<option value="plant">Plant-based</option>', '<option value="plant">Plant-based</option><option value="egg">Egg-derived</option>')
    h = h.replace('</tbody></table></div><p id="filter-count"', '<tr data-type="dairy"><th scope="row">Micellar casein</th><td>A milk-derived protein category</td><td>Check milk allergens and the exact flavor ingredients; a source name does not establish personal suitability.</td></tr><tr data-type="egg"><th scope="row">Egg-white protein</th><td>An egg-derived alternative to milk or plant sources</td><td>Contains an egg source, is not vegan, and needs its own allergen check.</td></tr></tbody></table></div><p id="filter-count"', 1)
    h = h.replace('>3 types shown</p>', '>5 types shown</p>', 1)
    h = h.replace('<h2>Compare the actual serving next.</h2>', '<h2>Is whey, plant, casein or egg protein better for you?</h2>')
    h = h.replace('<p>Use grams of protein rather than scoop weight,', '<p>No source is established here as the best choice for every woman over 40. First exclude sources that conflict with your dietary needs. Then use grams of protein rather than scoop weight,', 1)
    h = h.replace('<h2>Sources for the examples</h2>', '<h2>Sources for the examples</h2><p>The <a href="' + FDA_ALLERGY + '">FDA allergen-label guide</a> explains how milk and egg sources appear in ingredient and allergen statements. Plant-based describes the source; it does not establish that a product is safe for every allergy.</p><p>Return to the <a href="/protein/">protein guide hub</a> for the full reading path.</p>', 1)
    h = contents(h, ['which-source-fits', 'source-and-package-examples', 'make-a-decision', 'comparison-questions', 'sources'])
    pages[TYPES] = h

    h = pages[REVIEW]
    h = h.replace('Published-information profile of the 750g version, not a hands-on review.', 'This Sunwarrior Warrior Blend Unflavored review examines a 750g reference label: 30 servings, 25g powder and 19g protein per serving. Match UPC 814784024295 before using the figures.')
    h = h.replace('<div class="note">', byline() + '<div class="note">', 1)
    h = h.replace('Someone looking for a plant protein with no sweetening ingredient listed in the referenced ingredient panel.', 'If you want an unflavored plant powder, this reference label gives you a specific package to inspect. Its listed ingredients contain no sweetening ingredient. That observation applies to the referenced panel; it does not predict taste, texture or your tolerance.')
    h = h.replace('<h2>What the available label says</h2>', '<h2>What does the 750g reference label show?</h2><p>The <a href="' + LABEL + '">Vitacost listing for UPC 814784024295</a> identifies the following package. Retailer information can change, so compare the label on the product you receive.</p>', 1)
    h = h.replace('<h2>Before buying</h2>', '<h2>What should you verify before buying?</h2>', 1)
    h = h.replace('<h2>Who could use this label comparison?</h2>', '<h2>How do you compare it with other protein options?</h2>', 1)
    h = h.replace('It may help someone comparing an unflavored plant protein with a sweetened alternative. The referenced ingredient list contains a protein blend and MCT oil, and does not list a sweetening ingredient. That is a statement about the reference panel, not a promise about taste, texture or personal tolerance.', 'Use the <a href="/comparisons/protein-types/">protein-source comparison</a> to decide whether a plant blend is the category you want. Then compare the exact version with your sweetener preference and your usual meals. This label review does not establish that the blend is more effective than another protein source.')
    h = h.replace('</article>', '<p>For the wider decision, return to the <a href="/protein/">protein guide hub</a>. Keep the package match first; a familiar product-family name is not enough.</p></article>', 1)
    h = contents(h, ['potential-fit', 'reference-label', 'fit', 'limitations', 'buying-checks', 'references', 'package-differences', 'compare-options', 'label-review-questions'])
    pages[REVIEW] = h


def byline():
    return '<p class="byline">By <a href="/authors/">Her Strength Guide</a> · Updated <time datetime="2026-11-30">November 30, 2026</time> · <a href="/our-approach/">Editorial method</a></p>'
