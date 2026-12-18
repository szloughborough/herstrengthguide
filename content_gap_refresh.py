"""December 11 manual-SERP refresh. Sources/decisions live outside public dist."""
from pathlib import Path
from html import escape, unescape
import re

DATE = '2026-12-11'
ROOT = Path(__file__).parent
CREATINE = '/guides/creatine-basics/'
PROTEIN = '/guides/choosing-protein/'
SWEET = '/guides/without-sweeteners/'
TYPES = '/comparisons/protein-types/'
REVIEW = '/reviews/warrior-blend-unflavored/'
TRAINING = '/training/'
TARGETS = [CREATINE, PROTEIN, SWEET, TYPES, REVIEW, TRAINING]
REVISED = {p: DATE for p in TARGETS + ['/start-here/', '/products/legion-creatine-unflavored/', '/products/sunwarrior-creatine-unflavored/', '/protein/', '/creatine/', '/guides/']}
NIH = 'https://ods.od.nih.gov/factsheets/ExerciseAndAthleticPerformance-HealthProfessional/'
WOMEN = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7998865/'
CDC = 'https://www.cdc.gov/physical-activity-basics/adding-adults/what-counts.html'
FDA = 'https://www.fda.gov/food/food-additives-petitions/aspartame-and-other-sweeteners-food'
ALLERGY = 'https://www.fda.gov/consumers/consumer-updates/have-food-allergies-read-label'
SOURCES = {
    CREATINE: [NIH, WOMEN], PROTEIN: [NIH, ALLERGY], SWEET: [FDA, ALLERGY],
    TYPES: [NIH, ALLERGY, 'https://www.optimumnutrition.com/en-us/blogs/advice-us/types-of-protein-powder-whey-casein-how-to-choose'],
    REVIEW: ['https://sunwarrior.com/products/warrior-blend-organic-unflavored'], TRAINING: [CDC],
}
META = {
    CREATINE: ('Creatine for Women Over 50: Benefits, Dosage & How to Choose', 'Understand creatine after 50: exercise evidence, common daily amounts, loading, side effects and two exact-package comparisons. No hands-on testing claimed.'),
    PROTEIN: ('Protein Powder for Women Over 40: A Practical Buying Guide', 'Find your food-protein gap, compare whey and plant options, check sweeteners and testing, and work out equal-protein cost before buying your first powder.'),
    SWEET: ('Protein Powder Without Artificial Sweeteners: Label Guide', 'Compare no artificial sweeteners, stevia-free, unsweetened and unflavored protein powder. Check ingredient names, exact versions and dietary restrictions.'),
    TYPES: ('Types of Protein Powder: Sources, Processing & How to Choose', 'Understand whey, casein, egg, soy, pea, rice and hemp protein. Separate source from isolate, hydrolyzed and clear labels, then compare exact products.'),
    TRAINING: ('Beginner Strength Training for Women Over 40: Start Here', 'Plan two manageable weekly sessions with an illustrative exercise menu, equipment alternatives, progression checks and a free log for beginners over 40.'),
}


def section(slug, title, body):
    return f'<section aria-labelledby="{slug}"><h2 id="{slug}">{title}</h2>{body}</section>'


def table(caption, headings, rows):
    head = ''.join('<th scope="col">'+escape(x)+'</th>' for x in headings)
    body = ''.join('<tr><th scope="row">'+r[0]+'</th>'+''.join('<td>'+x+'</td>' for x in r[1:])+'</tr>' for r in rows)
    return '<div class="table-wrap"><table><caption>'+caption+'</caption><thead><tr>'+head+'</tr></thead><tbody>'+body+'</tbody></table></div>'


def before_heading(html, text, insertion):
    pattern = r'<h2\b[^>]*>'+re.escape(text)+r'</h2>'
    match = re.search(pattern, html)
    if not match:
        raise ValueError('Content insertion target missing: '+text)
    return html[:match.start()]+insertion+html[match.start():]


def rebuild_contents(html):
    """Retain legacy fragments while making added answers findable."""
    article = re.search(r'<article class="article">(.*?)</article>', html, re.S)
    if not article:
        raise ValueError('Missing article for content navigation')
    body = re.sub(r'<nav class="toc".*?</nav>', '', article[1], flags=re.S)
    items=[]
    used=set(re.findall(r'\bid="([^"]+)"', html))
    def heading(m):
        attrs, text = m[1], m[2]
        existing = re.search(r'\bid="([^"]+)"', attrs)
        if existing:
            slug=existing[1]
        else:
            slug='read-'+re.sub('[^a-z0-9]+','-',unescape(re.sub('<[^>]*>','',text)).lower()).strip('-')
            while slug in used: slug+='-more'
            used.add(slug)
            attrs+=' id="'+slug+'"'
        items.append((slug, re.sub('<[^>]*>','',text)))
        return '<h2'+attrs+'>'+text+'</h2>'
    body = re.sub(r'<h2([^>]*)>(.*?)</h2>', heading, body, flags=re.S)
    toc='<nav class="toc" aria-label="On this page"><strong>On this page</strong><ul>'+''.join('<li><a href="#'+slug+'">'+text+'</a></li>' for slug,text in items)+'</ul></nav>'
    first=re.search(r'<(?:section\b|h2\b|figure class="guide-visual")',body)
    if first: body=body[:first.start()]+toc+body[first.start():]
    else: body+=toc
    return html[:article.start(1)]+body+html[article.end(1):]


def apply(pages):
    # Hubs route readers to the article that owns the answer, rather than duplicating it.
    hub_reading = {
        '/creatine/': 'Not ready to compare products? Read <a href="/guides/creatine-basics/#creatine-benefits-after-50">what creatine can do after 50</a> and the <a href="/guides/creatine-basics/#creatine-dosage">daily amount and loading explanation</a> first.',
        '/protein/': 'Start with <a href="/guides/choosing-protein/#protein-powder-scenarios">your food gap and dietary preferences</a>. Then distinguish <a href="/comparisons/protein-types/#protein-source-vs-processing">protein sources from processing labels</a> and <a href="/guides/without-sweeteners/#no-artificial-sweeteners">sweetener preferences</a>.',
        '/guides/': 'For practical next steps, explore the <a href="/training/#two-day-strength-example">two-day beginner training example</a>, <a href="/guides/choosing-protein/#first-protein-purchase">first protein-powder purchase checklist</a> or <a href="/guides/creatine-basics/#creatine-dosage">creatine dosage questions</a>.',
    }
    for path, text in hub_reading.items():
        h, count = re.subn(r'(<p class="intro">)(.*?)(</p>)', lambda m: m[1]+m[2]+' '+text+m[3], pages[path], count=1, flags=re.S)
        if count != 1: raise ValueError('Missing hub introduction: '+path)
        pages[path]=h
    h=pages[CREATINE]
    benefit=section('creatine-benefits-after-50','What does creatine do for women over 50?',
        '<p>Creatine helps replenish the energy used in repeated, short, hard efforts, such as lifting a weight for several repetitions. Its strongest practical role here is as an optional addition to resistance training, not a replacement for training or a requirement for starting.</p>'
        '<p>The <a href="'+NIH+'">NIH exercise-supplement overview</a> supports its use in repeated high-intensity activity. A <a href="'+WOMEN+'">2021 review of creatine across women’s lives</a> discusses strength and lean-tissue findings in postmenopausal women, especially alongside resistance training. Those findings do not guarantee the same response for every beginner.</p>'+
        table('Keep the outcome separate from the product claim',['Your question','Useful interpretation'],[
            ['Strength and training','Ingredient-level evidence can inform the decision; it does not rank the two brands below.'],
            ['Bone density','The two-year trial discussed later did not establish a bone-density advantage at its measured sites.'],
            ['Brain fog or menopause symptoms','An exercise benefit is not proof that a tub treats these symptoms. Check the population and outcome of the specific study.'],
        ])+'<p>If your immediate obstacle is learning a routine, begin with the <a href="/training/">beginner strength-training guide</a>. If you are deciding whether to buy creatine, read the dosage and package sections together.</p>')
    dose=section('creatine-dosage','How much creatine do women take per day?',
        '<p><strong>A commonly used adult maintenance amount is 3–5g of creatine monohydrate daily.</strong> The NIH overview describes that range after loading, as well as lower daily-dose protocols without loading. The women’s-health review describes a 5g daily, no-loading approach. These are educational research ranges, not a prescription based on being 40 or 50.</p>'+
        table('Daily use and loading answer different questions',['Question','Evidence-based answer'],[
            ['Do I need a loading phase?','No. The women’s-health review describes building muscle stores with 5g daily over roughly 3–4 weeks. Loading is a faster route, not a requirement.'],
            ['What does loading mean?','NIH describes research protocols using 20g a day in four divided portions for 5–7 days, then 3–5g daily. That is not a reason to take a large single scoop.'],
            ['What about rest days?','The protocols describe daily intake, rather than a dose only when a workout happens. Avoid assuming more is needed after a hard session.'],
            ['Before or after a workout?','The basic decision is whether a consistent daily routine fits you. The sources here do not establish one mandatory clock time for every woman over 50.'],
            ['When should I expect a difference?','Building muscle creatine stores is not the same as visibly building muscle. Training responses take time and vary; do not promise a result by a particular date.'],
        ])+'<p>See the <a href="'+NIH+'">NIH protocol summary</a> and <a href="'+WOMEN+'">women’s-health review, dosing section</a>. Check creatine grams in the complete labeled serving, not total powder weight. Include any creatine already present in a protein blend. The 5g labels in our product table describe those packages; they do not personalize a dose.</p>'
        '<p>Get individual advice before starting if you have kidney disease, are pregnant or breastfeeding, or have a medical condition or medication that affects supplement use. Bring your current supplement labels to that discussion.</p>')
    effects=section('creatine-weight-and-tolerance','Will creatine cause weight gain or stomach discomfort?',
        '<p>NIH notes that creatine can increase body weight through water retention. A scale change alone therefore does not tell you how much muscle or body fat changed. Water-related weight gain is different from a promise of muscle growth.</p>'
        '<p>Gastrointestinal discomfort can occur. If a product disagrees with you, stop and discuss it with a qualified professional rather than adding more products or copying an online loading regimen. General safety findings in healthy adults do not clear an individual with kidney disease to use it.</p>'
        '<p>For choosing a form, creatine monohydrate is the most extensively studied option described by NIH. A higher price, a women-specific label or an alternative form does not by itself demonstrate better results. Match the formula and serving before comparing testing claims.</p>')
    # Supersede the earlier labels-only draft, if that draft was rendered.
    h=re.sub(r'<section id="creatine-dosage">.*?</section>','',h,flags=re.S)
    h=before_heading(h,'Choosing creatine after 50: the quick comparison',benefit+dose+effects)
    h=h.replace('Compare two unflavored creatine monohydrate powders by exact package, labeled amount and evidence. Age or a women-specific label alone does not identify the best product.','Creatine is an optional training supplement. Understand the exercise evidence and common daily amounts first, then compare exact monohydrate packages. Age or a women-specific label alone does not identify the best product.')
    pages[CREATINE]=h

    scenario=section('protein-powder-scenarios','Which protein powder is worth investigating for your situation?',
        '<p>Use the food gap you identified above to narrow the shortlist. A powder is useful when it makes that gap easier to cover. It is not automatically better than an ordinary meal or snack that supplies the same needed protein.</p>'+
        table('Choose a reading path, not a universal winner',['Your situation','Start here','Keep this distinction'],[
            ['Dairy fits your diet; you want a plain base','Compare <a href="/products/natural-factors-whey-unflavored/">unflavored whey concentrate</a> with <a href="/products/legion-whey-isolate-unflavored/">the whey-isolate reference profile</a>.','Isolate is still milk-derived. It does not make a product suitable for milk allergy.'],
            ['You want plant sources and no sweetening ingredients','Read the <a href="/reviews/warrior-blend-unflavored/">Warrior Blend 750g label assessment</a> and the separate <a href="/products/sunwarrior-warrior-blend-unflavored/">375g profile</a>.','Current ingredients must match your package. Neither profile is a taste test.'],
            ['You want a flavored plant option','Investigate the <a href="/products/naturelo-plant-protein-vanilla/">NATURELO Vanilla profile</a>.','The manufacturer identifies stevia; a plant source does not establish sweetener suitability.'],
            ['You are still unsure you need a powder','Try adding a food protein source to the meal that is falling short, then reassess convenience and cost.','The decision can be to buy nothing. A supplement is not an entry fee for strength training.'],
        ])+'<p>This is a route through our published-information profiles, not an effectiveness ranking. Some profiles are reference-only and have no purchase link.</p>')
    purchase=section('first-protein-purchase','Before buying your first tub',
        '<ol><li><strong>Name the occasion.</strong> A rushed breakfast, a snack or a meal after training is more specific than “healthy aging.”</li><li><strong>Separate source from extras.</strong> Check the protein source, allergens, sweetening ingredients and any added creatine or other supplements.</li><li><strong>Match the exact label.</strong> Save the flavor, size and serving information. Compare cost per equal protein amount using the calculator below.</li><li><strong>Reduce the cost of finding out.</strong> If an appropriate smaller pack is available, compare its total cost and return conditions before committing to a large subscription. Availability is not verified here.</li><li><strong>Review the fit.</strong> Was it practical to prepare and use? Did it fill the meal gap? A familiar brand is not a reason to keep buying a powder that does not fit.</li></ol>'
        '<p><strong>A protein shake is not automatically a complete meal.</strong> Plain protein powder alone does not establish that you have covered the energy, fiber, fats, vitamins and minerals you need. If you want a meal replacement, assess that separate formulation and the rest of your diet rather than treating a scoop of protein as a whole breakfast.</p>')
    h=before_heading(pages[PROTEIN],'What should you check before buying protein powder?',scenario+purchase)
    pages[PROTEIN]=h

    definitions=section('no-artificial-sweeteners','What does protein powder without artificial sweeteners mean?',
        '<p><strong>No artificial sweeteners does not mean no sweetener.</strong> A powder can avoid ingredients such as sucralose or acesulfame potassium and still contain stevia-derived ingredients, monk fruit, sugar or another sweetening ingredient. If your goal is no added sweetness, that is a narrower ingredient-list check.</p>'+
        table('Match the label check to the ingredient you want to avoid',['Your preference','Names or information to inspect','What it does not establish'],[
            ['No artificial high-intensity sweeteners','For example: sucralose, acesulfame potassium (ace-K), aspartame and saccharin.','That the powder has no stevia, monk fruit or sugar.'],
            ['No stevia or monk fruit','Stevia leaf extract, steviol glycosides, rebaudioside names, monk fruit or luo han guo extract.','That the powder is unsweetened; another sweetener may be present.'],
            ['No sugar alcohols','For example: erythritol, xylitol, sorbitol or maltitol.','That every other sweetening ingredient is absent.'],
            ['No sweetening ingredients at all','Read the complete current ingredient list, including sugars and syrups, rather than only a front-label claim.','That the powder has no naturally occurring sugar or no flavor of its own.'],
        ])+'<p>The <a href="'+FDA+'">FDA overview of sweeteners</a> distinguishes several sweetening ingredients and their regulatory treatment. Choosing to avoid one is a preference, not evidence that every alternative is healthier or that a powder without it cannot cause symptoms.</p>'
        '<p><strong>Zero sugar is another question.</strong> Nutrition-panel sugar information does not list every ingredient used for sweetness. Likewise, “natural” or “organic” is not a substitute for identifying the sweetener.</p>')
    h=before_heading(pages[SWEET],'Does stevia-free mean unsweetened?',definitions)
    h=h.replace('Three label words, three different questions. How a front-label promise differs from the ingredient list — and what to read instead.','Find the ingredient rule you actually want: no artificial sweeteners, no stevia, or no sweetening ingredients at all. Then check the exact flavor and package.')
    pages[SWEET]=h

    taxonomy=section('protein-source-vs-processing','Protein source, processing and product style are different labels',
        '<p>A long list of “types” often mixes three things: the food a protein comes from, how it is processed and how the finished drink is marketed. Use these distinctions to make comparisons on the same basis.</p>'+
        table('Three independent questions on the same bag',['Label dimension','Examples','What to do with it'],[
            ['Source','Whey, casein, egg, soy, pea, rice or hemp','Use this first for dietary preferences and allergen checks.'],
            ['Processing','Concentrate, isolate or hydrolysate','Compare the finished nutrition panel. These terms do not replace the source or allergen statement.'],
            ['Style or marketing','Clear, organic, unflavored or “for women”','Read the ingredients. Clear does not by itself mean plant-based, and unflavored does not prove unsweetened.'],
        ])+'<p>Whey concentrate and whey isolate are both milk-derived. Hydrolyzed protein has been broken into smaller protein fragments; the word can accompany a source such as whey. It does not automatically establish allergy suitability. The <a href="https://www.optimumnutrition.com/en-us/blogs/advice-us/types-of-protein-powder-whey-casein-how-to-choose">manufacturer’s dairy-processing explanation</a> describes these categories; its product marketing is not evidence that one is best for every beginner.</p>')
    plants=section('plant-protein-types','Soy, pea, rice and hemp: do not treat plant protein as one formula',
        table('Plant labels to distinguish before checking a specific product',['Label','Source question','Next check'],[
            ['Soy protein','Soybean-derived rather than dairy-derived','Soy is a major food allergen; vegan is not the same as suitable for every allergy.'],
            ['Pea protein','A pea source, sometimes combined with other plants','Read the actual blend and labeled protein amount; do not infer its formula from another pea product.'],
            ['Rice protein','A rice source, sometimes blended with pea','A rice-and-pea blend differs from a single-source powder. Check each listed ingredient.'],
            ['Hemp protein','A hemp-seed source, alone or in a blend','Compare protein grams and other nutrition values in the complete serving, not the size of a scoop.'],
        ])+'<p>The <a href="'+ALLERGY+'">FDA allergen-label guide</a> explains why source and allergy checks matter separately. This source glossary is not a claim that the site has verified a purchase option in every category.</p>'
        '<p><strong>Where does collagen fit?</strong> It is a different animal-derived ingredient, not a synonym for whey, casein or plant protein. Do not treat matching scoop weights as proof of equivalent amino-acid composition or muscle-training effects. Our selected-product table below compares the versions we have actually documented; it is not a complete catalog of collagen, soy or every plant powder.</p>')
    h=before_heading(pages[TYPES],'Is whey, plant, casein or egg protein better for you?',taxonomy+plants)
    h=h.replace('Compare five protein sources by their label facts: whey concentrate, whey isolate, casein, egg and plant protein.','Understand source and processing labels first, then use the five-option comparison to investigate documented product versions.')
    pages[TYPES]=h

    verdict=section('warrior-blend-verdict','Is Warrior Blend Unflavored worth considering?',
        '<p><strong>It is a version to investigate if you want a plant-source powder without listed sweetening ingredients.</strong> The 750g reference panel supports that ingredient comparison. It does not establish that the powder is the best value, tastes neutral or agrees with your digestion.</p>'+
        table('A conditional verdict for the referenced 750g panel',['May be worth investigating','Look elsewhere or verify first'],[
            ['You want a plant blend and control over what you mix it into.','You need a verified current batch report or allergen clearance; neither is established here.'],
            ['The reference panel’s protein amount fits the food gap you are trying to fill.','You are comparing another flavor, Greens/Supergreens or a different package without its own panel.'],
            ['You accept a label-based assessment before deciding whether to try a smaller package.','You want our taste, texture or mixing score. We have not performed those tests.'],
        ])+'<p><strong>Verification update, December 11, 2026:</strong> the retailer text retrieved in this refresh did not expose a complete nutrition panel sufficient to independently reconfirm all of the older 750g figures below. Treat them as the documented reference panel, not a newly verified current offer. The current <a href="https://sunwarrior.com/products/warrior-blend-organic-unflavored">manufacturer’s unflavored page</a> is useful for checking ingredient names, but a family page does not settle every package size.</p>')
    reviews=section('warrior-blend-other-reviews','Why another Warrior Blend review may not describe this tub',
        '<p>The supplied comparison pages included a chocolate-flavor test, vanilla nutrition values, mixed-flavor customer comments and a separate Supergreens product. Those are useful warnings about product identity, not measurements we can apply to the unflavored 750g reference.</p>'
        '<p>Before using a review, match the full product name, flavor, size and panel. A chocolate taste score cannot tell you how an unsweetened powder tastes; comments grouped under several flavors do not establish a reliable unflavored-only rating. We do not reproduce their rating as our own.</p>'
        '<p>The useful unanswered questions are practical: does the current label still match, what is the total checkout cost, can you obtain the relevant testing information, and would you use this format consistently? None is answered by a generic star average.</p>')
    cost=section('warrior-blend-cost','Compare cost per equal protein amount, not just per scoop',
        '<p>Using the older reference values of 30 servings and 19g protein per serving, the package would contain 570g of protein in total. Equal-protein cost would be <strong>package price ÷ 570 × 25</strong> for each 25g of protein.</p>'
        '<p>For arithmetic only, a hypothetical $30 package would be $1 per listed serving and about $1.32 per 25g protein. <strong>$30 is not a current price or offer.</strong> This is a comparison unit, not a recommendation to change serving directions. Recalculate using the current matching panel before buying.</p>'
        '<p>Use the <a href="/guides/choosing-protein/#protein-cost">protein-cost calculator</a> with current inputs, or <a href="/comparisons/protein-types/">compare protein sources</a> if dietary fit is still unresolved.</p>')
    h=before_heading(pages[REVIEW],'Who might consider this option?',verdict)
    h=before_heading(h,'Questions about this label review',reviews+cost)
    pages[REVIEW]=h

    plan=section('two-day-strength-example','What could a first two-day strength week look like?',
        '<p>For example, reserve Monday and Thursday for learning a manageable full-body session, leaving recovery time between them. This illustrates a schedule; it is not a mandatory split. Walking and other aerobic activity can remain part of the week.</p>'
        '<p>The <a href="'+CDC+'">CDC describes at least two weekly muscle-strengthening days</a>, working major muscle groups. It describes 8–12 repetitions as a set, with at least one set and additional benefits from two or three. A first practice session can be easier or shorter while you learn the movements.</p>'+
        table('An illustrative movement menu to discuss with your trainer',['Pattern','One beginner example','Alternative or setup question'],[
            ['Squat / legs','Stand up from and sit down to a stable chair.','Ask about chair height, support and a comfortable range. A trainer may instead teach a suitably set-up leg machine.'],
            ['Hinge / hips','Practice moving the hips back without a weight.','Learn the pattern before trying a loaded deadlift; use a supported alternative if needed.'],
            ['Push / chest, shoulders and arms','A wall push-up.','Changing the surface height changes the challenge. Use a stable surface and get help with setup.'],
            ['Pull / back and arms','A light supported row or a secured resistance-band row.','Check body position or the band anchor with someone qualified to teach it.'],
            ['Trunk control / abdomen','An appropriate standing or floor-based bracing exercise taught to you.','Ask for a version that fits your balance, mobility and ability to get up from the floor.'],
        ])+'<p><strong>Use the menu as a learning checklist, not an exercise demonstration.</strong> Choose versions you can control; do not force a repetition to reach a number. Warm up with comfortable movement and easier practice repetitions, allow enough rest to repeat with control, and record what you actually completed. A coach can check whether your chosen exercises cover the intended muscle groups.</p>')
    progress=section('beginner-strength-progression','How do you choose a weight and know when to progress?',
        '<p>There is no single starting dumbbell weight for women over 40. Your exercise version and current ability matter. Start with resistance you can control through the movement you have been taught, then review the record rather than copying someone else’s weight.</p>'+
        table('Decide the next step from the session, not the calendar',['What happened','Useful next step'],[
            ['Setup or technique still feels uncertain','Repeat the learning step and ask for feedback before increasing resistance.'],
            ['You completed the agreed repetitions with control and it is becoming easier','Discuss a small increase in repetitions or resistance. Change one variable at a time and record it.'],
            ['You missed a session or had a poor-recovery week','Resume at an appropriate manageable level; do not add a punishment workout to catch up.'],
            ['An exercise causes pain or symptoms you do not understand','Stop the activity and get appropriate advice. Do not treat pain as a target or proof of progress.'],
        ])+'<p>Stop exercising and seek urgent medical help for chest pain, fainting or severe unusual breathlessness. Existing medical restrictions take priority over this example. For ordinary questions about setup and load, the <a href="/downloads/beginner-strength-log.csv">blank session log</a> gives you a clear record to discuss.</p>'
        '<p>This routine is an original educational example built around the cited public-health framework. It has not been individually coached or clinically validated by Her Strength Guide, and it is not an injury-rehabilitation program.</p>')
    h=before_heading(pages[TRAINING],'What should you write in a beginner training log?',plan+progress)
    pages[TRAINING]=h

    for path in TARGETS:
        h=pages[path]
        if path in META:
            title,desc=META[path]
            h=re.sub(r'<title>.*?</title>','<title>'+escape(title)+'</title>',h,count=1,flags=re.S)
            h=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="'+escape(desc,quote=True)+'">',h,count=1)
            # The broad sweetener and taxonomy intents should be visible, not only metadata.
            if path in [CREATINE,SWEET,TYPES]:
                h=re.sub(r'<h1>.*?</h1>','<h1>'+escape(title)+'</h1>',h,count=1,flags=re.S)
        # Refresh only dates belonging to the changed editorial content.
        h=h.replace('November 30, 2026','December 11, 2026').replace('Updated 2026-11-30','Updated 2026-12-11').replace('datetime="2026-11-30"','datetime="2026-12-11"')
        pages[path]=rebuild_contents(h)

