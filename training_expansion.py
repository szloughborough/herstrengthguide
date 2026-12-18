"""Replace the short training entry with a sourced orientation and private-use log."""
from pathlib import Path
import re, csv, json

ROOT = Path(__file__).parent
SOURCES = [
 'https://www.cdc.gov/physical-activity-basics/guidelines/adults.html',
 'https://www.cdc.gov/physical-activity-basics/adding-adults/what-counts.html',
 'https://www.niddk.nih.gov/health-information/weight-management/tips-get-active/tips-starting-physical-activity',
 'https://www.niddk.nih.gov/health-information/weight-management/healthy-eating-physical-activity-for-life/health-tips-for-adults',
]


def apply(pages, out):
    body = (ROOT / 'training-guide.html').read_text(encoding='utf-8')
    h = pages['/training/']
    h = re.sub(r'<article class="article">.*?</article>', lambda _: '<article class="article">' + body + '</article>', h, count=1, flags=re.S)
    h = re.sub(r'<aside class="note"><p><strong>Choosing creatine after 50\?</strong>.*?</aside>', '', h, count=1, flags=re.S)
    h = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Start strength training after 40 with a first-session checklist, public-health guidance, trainer questions and a free downloadable workout log. No account needed.">', h)
    pages['/training/'] = h
    for route in ['/guides/', '/reviews/']:
        # Helpful reading route, without turning the training article into a product review.
        if route == '/reviews/':
            pages[route] = pages[route].replace('</article>', '<p>New to lifting? Start with the <a href="/training/">beginner strength-training orientation</a> before comparing supplement profiles.</p></article>', 1)
            continue
        card = '<article class="card"><a class="guide-thumb" href="/training/" aria-label="Beginner strength training after 40"><img src="/assets/strength-training.webp" width="1200" height="800" alt="A mature woman practicing with dumbbells alongside a trainer" loading="lazy"></a><h3><a href="/training/">Your first strength-training sessions</a></h3><p>Prepare, learn the language and keep a useful record. Includes a blank training-log download.</p><a class="text-link" href="/training/">Read the training guide</a></article>'
        pages[route] = pages[route].replace('<div class="grid">', '<div class="grid">' + card, 1)
        pages[route] = re.sub(r'<p class="intro">.*?</p>', '<p class="intro">Practical reading for your first training sessions and the nutrition choices around them.</p>', pages[route], count=1, flags=re.S)
    downloads = out / 'downloads'; downloads.mkdir(exist_ok=True)
    with (downloads / 'beginner-strength-log.csv').open('w', encoding='utf-8-sig', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Date', 'Exercise / version', 'Equipment / setup', 'Resistance and units', 'Sets completed', 'Repetitions completed', 'Questions / adjustments', 'Agreed next step'])
        writer.writerows([[''] * 8 for _ in range(8)])
    (ROOT / 'docs/training-evidence-20261130.json').write_text(json.dumps({
        'path': '/training/', 'sources': SOURCES,
        'claims': {'CDC_ADULT': 'General adult aerobic/strengthening framework; not a personal starting workout', 'CDC_COUNTS': 'Activity examples and repetition/set terms', 'NIDDK_START': 'Start gradually; consult about activity restrictions/disabilities', 'NIDDK_RECOVERY': 'At least a rest day before working the same muscle groups'},
        'original_material': ['Preparation checklist', 'Trainer questions', 'Training-record fields', 'Blank CSV'],
        'visuals': {'article_and_guide_index': '/assets/strength-training.webp', 'credit': 'Anna Shvets / Pexels 4587381, existing asset', 'diagram': 'Original semantic HTML preparation steps'},
        'limits': ['No personalized program, load or progression plan', 'No claimed coaching, clinical review or supplement requirement']
    }, indent=2), encoding='utf-8')
