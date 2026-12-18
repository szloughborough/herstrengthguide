"""Shared, content-preserving Impeccable refinement pass."""
from pathlib import Path
import re


def apply(pages, out):
    fonts = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
             '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
             '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Montserrat:wght@500;600;700;800&amp;display=swap" rel="stylesheet">')
    for path, html in pages.items():
        html = html.replace('</head>', fonts + '</head>')
        html = html.replace('/style.css?v=visuals-20261116', '/style.css?v=refine-20261130')
        # Remove ornamental kickers, retaining product brand information.
        html = re.sub(r'<p class="eyebrow">.*?</p>', '', html, flags=re.S)
        html = re.sub(r'<span class="number">.*?</span>', '', html, flags=re.S)
        html = html.replace('class="eyebrow"', 'class="product-brand"')
        current = path if path in ['/start-here/', '/protein/', '/creatine/', '/training/', '/reviews/', '/our-approach/'] else None
        if path.startswith('/products/') or path.startswith('/reviews/'):
            current = '/reviews/'
        if current:
            html = html.replace(f'<a href="{current}">', f'<a href="{current}" aria-current="page">', 1)
        if path == '/products/':
            html = html.replace('<div class="product-grid" id="product-library">', '<p id="product-count" role="status" aria-live="polite">11 products shown</p><div class="product-grid" id="product-library">')
        pages[path] = html
    css = out / 'style.css'
    text = css.read_text(encoding='utf-8')
    # Older import removal stopped at semicolons inside font URLs.
    text = text[text.index(':root'):]
    css.write_text(text + '\n' + (Path(__file__).parent / 'refinement.css').read_text(encoding='utf-8'), encoding='utf-8')
    js = out / 'ux.js'
    js.write_text(js.read_text(encoding='utf-8') + '''
const productCount = document.querySelector('#product-count');
document.querySelectorAll('[data-filter]').forEach(button => button.addEventListener('click', () => {
  const count = [...document.querySelectorAll('#product-library [data-product-type]')].filter(card => !card.hidden).length;
  if (productCount) productCount.textContent = count + (count === 1 ? ' product shown' : ' products shown');
}));
''', encoding='utf-8')
