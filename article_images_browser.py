"""Render refreshed articles and verify retained tools, navigation and tables."""
from pathlib import Path
import sys, tempfile, threading, http.server, json

ROOT=Path(__file__).parent
sys.path.insert(0,str(ROOT.parent/'.phase2-browser-tools'))
tempfile.tempdir=str(ROOT.parent/'.phase2-tmp')
from playwright.sync_api import sync_playwright
from content_gap_refresh import TARGETS

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**kw): super().__init__(*a,directory=str(ROOT/'dist'),**kw)
    def log_message(self,*a): pass

server=http.server.ThreadingHTTPServer(('127.0.0.1',8879),Handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
out=ROOT/'screenshots/article-images-20261211';out.mkdir(exist_ok=True)
report={'captures':[],'interactions':[],'errors':[]}
try:
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True,executable_path='C:/Program Files/Google/Chrome/Application/chrome.exe')
        ctx=browser.new_context()
        ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:8879') or 'fonts.googleapis.com' in r.request.url or 'fonts.gstatic.com' in r.request.url else r.abort())
        page=ctx.new_page()
        for path in TARGETS:
            for width in [1440,768,390]:
                page.set_viewport_size({'width':width,'height':1000})
                page.goto('http://127.0.0.1:8879'+path,wait_until='domcontentloaded')
                filename=path.strip('/').replace('/','-')+'-'+str(width)+'.png'
                page.screenshot(path=str(out/filename),full_page=True)
                if page.locator('.article-cover').count() and width in [1440,390]:
                    page.locator('.article-cover').screenshot(path=str(out/('cover-'+filename)))
                overflow=page.evaluate('document.documentElement.scrollWidth>innerWidth')
                assert not overflow,(path,width,'overflow')
                assert page.locator('.toc a').count()>0
                report['captures'].append({'path':path,'width':width,'file':filename,'overflow':overflow})
                print(filename,flush=True)
        page.set_viewport_size({'width':390,'height':844})
        page.goto('http://127.0.0.1:8879/guides/creatine-basics/')
        page.locator('.toc a[href="#creatine-dosage"]').click()
        assert page.evaluate('location.hash')=='#creatine-dosage'
        page.locator('section[aria-labelledby="creatine-dosage"]').screenshot(path=str(out/'detail-dosage-390.png'))
        report['interactions'].append('Dosage navigation fragment works')
        page.goto('http://127.0.0.1:8879/guides/choosing-protein/')
        page.locator('#protein-cost button').click()
        assert '$2.50' in page.locator('#protein-cost-result').inner_text()
        report['interactions'].append('Equal-protein cost calculator retained')
        page.goto('http://127.0.0.1:8879/guides/without-sweeteners/')
        page.locator('#ingredient-text').fill('pea protein, steviol glycosides')
        page.locator('#sweetener-check button').click()
        assert 'Stevia' in page.locator('#sweetener-result').inner_text()
        report['interactions'].append('Ingredient checker retained')
        page.goto('http://127.0.0.1:8879/comparisons/protein-types/')
        select=page.locator('select').first
        select.select_option('plant')
        assert page.locator('#comparison tbody tr:visible').count()==1
        select.select_option('all')
        assert page.locator('#comparison tbody tr:visible').count()==5
        report['interactions'].append('Five-profile comparison filter retained')
        page.goto('http://127.0.0.1:8879/training/')
        page.locator('section[aria-labelledby="two-day-strength-example"]').screenshot(path=str(out/'detail-training-390.png'))
        page.locator('.menu-toggle').click()
        assert page.locator('#primary-nav').is_visible()
        page.keyboard.press('Escape')
        assert not page.locator('#primary-nav').is_visible()
        report['interactions'].append('Mobile menu opens and closes with Escape')
        response=ctx.request.get('http://127.0.0.1:8879/downloads/beginner-strength-log.csv')
        assert response.ok and b'Exercise / version' in response.body()
        report['interactions'].append('Training log remains downloadable')
        browser.close()
except Exception as e:
    report['errors'].append(str(e))
    raise
finally:
    server.shutdown()
    (ROOT/'docs/article-images-browser-20261211.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
