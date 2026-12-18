"""Apply the supplied exact change set to the current, source-verified revision."""
import re
from html import escape, unescape
from protein_cluster_review import SWEET, TYPES, REVIEW, LABEL

TYPE_TITLE = 'Whey vs Plant, Casein & Egg: Compare Protein Types'
TYPE_DESCRIPTION = 'Compare five protein sources — whey concentrate, whey isolate, casein, egg and plant — by label facts, not taste tests.'
SMALL = '/products/sunwarrior-warrior-blend-unflavored/'


def swap(html, old, new):
    if old not in html:
        raise ValueError('Exact change source missing: ' + old[:100])
    return html.replace(old, new, 1)


def rebuild_toc(html, omit=()):
    body = re.search(r'<article class="article">(.*?)</article>', html, re.S)[1]
    headings = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body, re.S)
    links = ''.join('<li><a href="#' + slug + '">' + text + '</a></li>' for slug, text in headings if slug not in omit)
    return re.sub(r'<nav class="toc".*?</nav>', '<nav class="toc" aria-label="On this page"><strong>On this page</strong><ul>' + links + '</ul></nav>', html, count=1, flags=re.S)


def sweetener_faq(html):
    questions = []
    for slug in ['stevia-free-vs-unsweetened', 'unflavored-expectations']:
        match = re.search(r'<h2 id="' + slug + r'">(.*?)</h2>\s*<p>(.*?)</p>', html, re.S)
        if not match:
            raise ValueError('Missing visible question/answer: ' + slug)
        plain = lambda text: ' '.join(unescape(re.sub('<[^>]+>', ' ', text)).split())
        answer = plain(match[2])
        if not 40 <= len(answer.split()) <= 60:
            raise ValueError('Answer must contain 40–60 words: ' + slug)
        questions.append({'@type': 'Question', 'name': plain(match[1]), 'acceptedAnswer': {'@type': 'Answer', 'text': answer}})
    return {'@context': 'https://schema.org', '@type': 'FAQPage', '@id': 'https://herstrengthguide.com' + SWEET + '#faq', 'mainEntity': questions}


def apply(pages, out):
    h = pages[SWEET]
    h = re.sub(r'<p class="intro">.*?</p>', '<p class="intro">Three label words, three different questions. How a front-label promise differs from the ingredient list — and what to read instead.</p>', h, count=1, flags=re.S)
    h = re.sub(r'<div class="answer">.*?</div>', '', h, count=1, flags=re.S)
    h = re.sub(r'<span class="product-brand">YOUR DECISION MAP</span>', '', h)
    h = re.sub(r'(<h2 id="stevia-free-vs-unsweetened">.*?</h2>)<p>.*?</p>', r'\1<p>“Stevia-free,” “unsweetened” and “unflavored” answer three different questions — and a “yes” to one says nothing about the other two. A powder can be stevia-free yet still sweetened with something else, and “unflavored” is no substitute for reading the panel.</p>', h, count=1, flags=re.S)
    h = swap(h, 'For someone beginning strength training after 40, this is a practical preference rather than a women-specific nutritional requirement.', "If you're starting strength training after 40, treat this as a label-reading preference — not a women-specific nutrition rule.")
    h = re.sub(r'(<h2 id="unflavored-expectations">.*?</h2>)<p>.*?</p>', r"\1<p>We haven't taste-tested these powders, so this section describes what the label says, not how the powder tastes. An unflavored label doesn't promise a neutral taste or texture. Check the mixing directions and choose a suitable package size before making a larger commitment.</p>", h, count=1, flags=re.S)
    h = swap(h, 'Neither an unflavored label nor a plant-based description is evidence that a product is safe for every food allergy.', "An 'unflavored' or 'plant-based' label doesn't tell you whether a product is safe for your allergy — check the allergen statement and facility notice directly.")
    h = swap(h, 'This is a local text-matching aid, not a product certification, allergy check or medical assessment. It checks a limited dictionary, cannot verify whether the list is complete, and cannot interpret every trade name. “No match” means only that no dictionary term was found.', "This tool matches text against a limited word list. It isn't a product certification, an allergy check or a medical assessment, and it can't confirm that an ingredient list is complete or recognize every trade name. A 'no match' result only means no listed term was found.")
    h = swap(h, 'A preference to avoid a sweetener is not evidence that every alternative is safer.', "Wanting to avoid one sweetener doesn't make every alternative safer — that's a separate question to research on its own.")
    h = swap(h, 'Does not match a preference to avoid stevia; plant-based is a separate property.', "Doesn't fit a no-stevia preference; 'plant-based' is a separate claim.")
    h = swap(h, 'Do not replace the source of a symptom with a label guess. This guide helps you implement an ingredient preference; it does not diagnose why a powder disagrees with you or certify an alternative as symptom-free.', "Don't use a label guess to explain a symptom. This guide helps you apply an ingredient preference — it can't diagnose why a powder disagrees with you or certify that another one won't.")
    h = swap(h, 'Inspected front label says unflavored and unsweetened; manufacturer support identifies unflavored options.', 'The inspected 375g front label states “unflavored / unsweetened”; the separate 750g reference ingredient list names no sweetening ingredient. See the <a href="' + REVIEW + '">750g label review and version differences</a>, and confirm the current 375g panel before buying.')
    h = swap(h, 'protein source and budget comparison</a>', 'compare protein sources and cost per serving</a>')
    h = swap(h, '<h2 id="exact-package-examples">Exact-version evidence beats a brand-wide list</h2>', '<h2 id="exact-package-examples">Exact-version evidence beats a brand-wide list</h2><p>First <a href="' + TYPES + '">compare protein types and sweetener status</a>, then read the exact panel for your chosen version.</p>')
    h = swap(h, 'How we evaluate information</a>.</p>', 'How we evaluate information</a> · <a href="/authors/">About authorship</a>.</p>')
    h = re.sub(r'<aside class="related">.*?</aside>', '<aside class="related"><p><a href="/products/">Browse the product library</a></p></aside>', h, count=1, flags=re.S)
    h = re.sub(r'<section class="section"><h2>Explore individual product profiles</h2>.*?</section>', '', h, count=1, flags=re.S)
    h = h.replace('full current ingredient panel and allergen notice', 'current ingredients and allergen notice')
    pages[SWEET] = rebuild_toc(h, omit=('keep-exploring',))

    h = pages[TYPES]
    h = re.sub(r'<h1>.*?</h1>', '<h1>' + escape(TYPE_TITLE) + '</h1>', h, count=1, flags=re.S)
    h = re.sub(r'<title>.*?</title>', '<title>' + escape(TYPE_TITLE) + '</title>', h, count=1, flags=re.S)
    h = re.sub(r'<p class="intro">.*?</p>', '<p class="intro">Compare five protein sources by their label facts: whey concentrate, whey isolate, casein, egg and plant protein.</p>', h, count=1, flags=re.S)
    h = swap(h, '<div class="note">No affiliate purchase links appear in this comparison. We have not personally tested these products.</div>', '')
    h = swap(h, 'Show a protein type</label>', 'Filter by protein type</label>')
    h = swap(h, '>5 types shown</p>', '>Showing 5 protein types</p>')
    h = re.sub(r'(<h2 id="which-source-fits">.*?</h2>)<p>.*?</p>', r'\1<p>No single type is automatically right for every woman over 40. Start with sources that fit your dietary needs. Compare grams of protein per serving, not scoop size — then read the sweeteners and allergen details. Use the current label for the package you plan to buy.</p>', h, count=1, flags=re.S)
    h = swap(h, 'This comparison serves women over 40 who are starting strength training and want to narrow a protein-powder purchase.', 'This comparison is for women over 40 starting strength training who want to narrow down a protein powder.')
    h = swap(h, 'It compares product information, not taste-test scores or clinical outcomes. ', '')
    h = swap(h, 'A broad label such as plant-based, whey or unflavored cannot replace that check.', "A broad label like 'plant-based,' 'whey' or 'unflavored' is no substitute for reading the exact package.")
    h = swap(h, 'Compare testing statements separately from nutrition. A brand claim does not identify the lot in your package.', "Treat testing claims as a separate question from nutrition — check whether the evidence identifies the specific lot in your package.")
    h = swap(h, 'Each linked product guide identifies its manufacturer source, selected package and unresolved fields. This comparison does not transfer a laboratory result or ingredient panel from one flavor or size to another.', "Each linked product guide names its manufacturer source, the package it examined and any fields left unresolved. We don't carry a lab result or ingredient panel across flavors or sizes.")
    h = swap(h, ' No price or taste ranking is claimed.', '')
    h = swap(h, 'The 750g reference label is assessed separately.</td>', 'The <a href="' + REVIEW + '">750g label review</a> is separate from the 375g guide.</td>')
    h = swap(h, 'Read the protein buying guide →</a>', 'protein buying guide</a>')
    h = re.sub(r'<a href="/guides/choosing-protein/">protein buying guide includes an equal-protein cost calculator</a>', 'protein buying guide includes an equal-protein cost calculator', h, count=1)
    h = swap(h, '>sweetener guide</a>', '>how to check labels for stevia and sweeteners</a>')
    h = swap(h, 'Unflavored, unsweetened and stevia-free are different label questions.</p></details>', 'Unflavored, unsweetened and stevia-free are different label questions. Read <a href="' + SWEET + '">how to check labels for stevia and sweeteners</a>.</p></details>')
    h = swap(h, '<h2 id="sources">Sources for the examples</h2>', '<h2 id="sources">Sources for the examples</h2><p><strong>Editorial scope:</strong> This comparison has no affiliate links, and we haven’t taste-tested the products — it compares label information, not performance. Read <a href="/our-approach/">how we evaluate information</a>.</p>')
    pages[TYPES] = h

    h = pages[REVIEW]
    h = re.sub(r'<h1>.*?</h1>', '<h1>Sunwarrior Warrior Blend Unflavored 750g: Label Review</h1>', h, count=1, flags=re.S)
    h = re.sub(r'<p class="intro">.*?</p>', '<p class="intro">750g · UPC 814784024295 · 30 servings · 19g protein per serving. A published-information profile of the 750g version — not a hands-on taste test.</p>', h, count=1, flags=re.S)
    h = swap(h, 'No purchase recommendation or affiliate link. This profile describes the 750g version and does not establish the formula of every package.', "No purchase recommendation, no affiliate link. This profile describes the 750g version only — it doesn't establish the formula of every Warrior Blend package.")
    h = swap(h, 'Who might investigate this option?</h2>', 'Who might consider this option?</h2>')
    h = swap(h, 'Taste and texture have not been tested by us.', "We haven't tested taste or texture.")
    h = swap(h, 'No current batch result is established by this profile.', "This profile doesn't include a current batch test result.")
    h = swap(h, 'Inspected front label: 15 servings and 19g protein', 'Inspected front label: 15 servings, 19g protein per serving')
    h = re.sub(r'(<h2 id="reference-label">.*?</h2>)<p>.*?</p>', r'\1<p>The 750g reference lists 30 servings, 25g powder and 19g protein per serving, with UPC 814784024295. Check the <a href="' + LABEL + '">matching Vitacost label</a> against the package you receive.</p>', h, count=1, flags=re.S)
    # Fold the duplicate fit section into the first audience answer; keep its fragment usable.
    h = re.sub(r'<section><h2 id="fit">Potential fit</h2><ul>.*?</ul></section>', '<span id="fit"></span>', h, count=1, flags=re.S)
    h = h.replace('<div class="pros-cons">', '<div>', 1)
    h = re.sub(r'(<h2 id="compare-options">.*?</h2>)<p>.*?</p>', lambda m: m[1] + "<p>It may help if you're comparing an unflavored plant protein with a sweetened one. The referenced ingredient list shows a protein blend and MCT oil, with no sweetening ingredient listed. That describes the reference panel — it isn't a promise about taste, texture or how you'll tolerate it.</p><p><a href=\"" + TYPES + '\">Compare Warrior Blend with other protein types</a> before choosing a source.</p>', h, count=1, flags=re.S)
    h = swap(h, '<h2 id="references">References</h2>', '<h2 id="references">References</h2><p>Read <a href="/our-approach/">how we evaluate information</a>.</p>')
    pages[REVIEW] = rebuild_toc(h)

    # Add contextual routes, without altering the shared protein hub or author page.
    note = '<p>Checking a larger package? Read the <a href="' + REVIEW + '">750g label review (30 servings, UPC 814784024295)</a>. The 375g guide and 750g reference use separately checked labels.</p>'
    if '750g label review (30 servings, UPC 814784024295)' not in pages[SMALL]:
        pages[SMALL] = pages[SMALL].replace('</main>', note + '</main>', 1)
    pages['/products/'] = pages['/products/'].replace('</h1>', '</h1><p>Comparing Warrior Blend sizes? The <a href="' + REVIEW + '">Warrior Blend Unflavored 750g label review</a> covers a separate reference from the 375g product guide.</p>', 1)
    for route in [SWEET, TYPES, REVIEW, SMALL, '/products/']:
        def sized_link(match):
            text, size = match[2], ('375g' if match[1] == SMALL else '750g')
            if size not in text:
                text += ' (' + size + ')'
            return '<a href="' + match[1] + '">' + text + '</a>'
        pages[route] = re.sub(r'<a href="(' + re.escape(SMALL) + '|' + re.escape(REVIEW) + r')">(.*?)</a>', sized_link, pages[route], flags=re.S)
    js = out / 'ux.js'
    text = js.read_text(encoding='utf-8')
    text = text.replace("n+' types shown'", "'Showing '+n+' protein '+(n===1?'type':'types')")
    js.write_text(text, encoding='utf-8')
