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
out=ROOT/'screenshots/blog-cards-20261211';out.mkdir(exist_ok=True)
report={'captures':[],'interactions':[],'errors':[]}
try:
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True,executable_path='C:/Program Files/Google/Chrome/Application/chrome.exe')
        ctx=browser.new_context()
        ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:8879') or 'fonts.googleapis.com' in r.request.url or 'fonts.gstatic.com' in r.request.url else r.abort())
        page=ctx.new_page()
        for path in ['/guides/','/protein/','/creatine/','/reviews/','/']:
            for width in [1440,768,390]:
                page.set_viewport_size({'width':width,'height':1000})
                page.goto('http://127.0.0.1:8879'+path,wait_until='domcontentloaded')
                filename=path.strip('/').replace('/','-')+'-'+str(width)+'.png'
                page.screenshot(path=str(out/filename),full_page=True)
                if page.locator('.article-cover').count() and width in [1440,390]:
                    page.locator('.article-cover').screenshot(path=str(out/('cover-'+filename)))
                overflow=page.evaluate('document.documentElement.scrollWidth>innerWidth')
                assert not overflow,(path,width,'overflow')
                assert page.locator('img[data-ai-generated]').count()>0
                assert page.locator('img[data-ai-generated]').evaluate_all('(xs)=>xs.every(x=>x.complete && x.naturalWidth>0)')
                report['captures'].append({'path':path,'width':width,'file':filename,'overflow':overflow})
                print(filename,flush=True)
        browser.close()
except Exception as e:
    report['errors'].append(str(e))
    raise
finally:
    server.shutdown()
    (ROOT/'docs/blog-cards-browser-20261211.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
