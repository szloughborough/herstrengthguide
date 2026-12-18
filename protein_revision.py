"""Implement the November 30 protein-guide audit without changing its URL."""
from pathlib import Path
import re

PATH = '/guides/choosing-protein/'
TITLE = 'Protein Powder for Women Over 40: Choose Without Guesswork'
DESCRIPTION = 'Choosing protein powder for women over 40? Use our 3-step decision map to find your protein gap, match dietary needs and compare true cost per 25g. Start here.'
SOURCES = [
    'https://ods.od.nih.gov/factsheets/ExerciseAndAthleticPerformance-HealthProfessional/',
    'https://pubmed.ncbi.nlm.nih.gov/28642676/',
    'https://link.springer.com/article/10.1186/s12970-017-0177-8',
    'https://choice.wetestyoutrust.com/',
    'https://www.nsfsport.com/certified-products/',
]


def apply(pages):
    html = pages[PATH]
    old = re.search(r'<article class="article">(.*?)</article>', html, re.S)[1]
    figure = re.search(r'<figure class="guide-visual".*?</figure>', old, re.S)[0]
    calculator = re.search(r'<form id="protein-cost".*?</form>', old, re.S)[0]
    body = (Path(__file__).parent / 'protein-guide-revised.html').read_text(encoding='utf-8')
    body = body.replace('<!-- DECISION_MAP -->', figure).replace('<!-- CALCULATOR -->', calculator)
    html = re.sub(r'<article class="article">.*?</article>', lambda _: '<article class="article">' + body + '</article>', html, count=1, flags=re.S)
    html = re.sub(r'<title>.*?</title>', '<title>' + TITLE + '</title>', html, flags=re.S)
    html = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + DESCRIPTION + '">', html)
    pages[PATH] = html
