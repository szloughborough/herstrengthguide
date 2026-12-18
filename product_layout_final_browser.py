"""Real Chrome verification for the three product states, then all profiles."""
from pathlib import Path
import sys,tempfile,threading,http.server,json
ROOT=Path(__file__).parent
sys.path.insert(0,str(ROOT.parent/'.phase2-browser-tools'))
tempfile.tempdir=str(ROOT.parent/'.phase2-tmp')
from playwright.sync_api import sync_playwright
class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**kw):super().__init__(*a,directory=str(ROOT/'dist'),**kw)
    def log_message(self,*a):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',8881),Handler);threading.Thread(target=server.serve_forever,daemon=True).start()
out=ROOT/'screenshots/product-layout-20261218';out.mkdir(exist_ok=True)
facts=json.loads((ROOT/'catalog-expansion.json').read_text(encoding='utf-8'))
first=['legion-creatine-unflavored','sunwarrior-warrior-blend-unflavored','legion-whey-isolate-unflavored']
slugs=first+['natural-factors-whey-unflavored','sunwarrior-clear-protein-lemon']
report={'captures':[],'interactions':[],'errors':[]}
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(headless=True,executable_path='C:/Program Files/Google/Chrome/Application/chrome.exe')
  ctx=browser.new_context();ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:8881') or 'fonts.googleapis.com' in r.request.url or 'fonts.gstatic.com' in r.request.url else r.abort())
  page=ctx.new_page()
  for slug in slugs:
   for width in [1440,768,390]:
    page.set_viewport_size({'width':width,'height':1000});page.goto('http://127.0.0.1:8881/products/'+slug+'/',wait_until='domcontentloaded')
    assert page.locator('.pdp-hero h1').count()==1
    assert not page.evaluate('document.documentElement.scrollWidth>innerWidth'),(slug,width)
    assert page.locator('#product-fit').is_visible()
    assert page.locator('#product-label').is_visible()
    file=slug+'-'+str(width)+'.png';page.screenshot(path=str(out/file),full_page=True)
    if slug in first and width in [1440,390]:page.screenshot(path=str(out/('viewport-'+file)),full_page=False)
    report['captures'].append({'slug':slug,'width':width,'file':file,'overflow':False});print(file,flush=True)
   page.locator('.pdp-section-nav a[href="#product-label"]').click();assert page.evaluate('location.hash')=='#product-label'
   assert page.locator('.pdp-purchase a[rel~=sponsored]').count()==(1 if slug not in ['legion-whey-concentrate-vanilla','legion-whey-isolate-unflavored','sunwarrior-warrior-blend-unflavored'] else 0) if slug!='legion-whey-concentrate-vanilla' else page.locator('.pdp-purchase a[rel~=sponsored]').count()==0
  page.goto('http://127.0.0.1:8881/products/legion-creatine-unflavored/')
  with page.expect_popup() as popup:page.locator('.pdp-image-link').click()
  popup.value.wait_for_load_state('domcontentloaded');assert '/assets/B0D64HBCQF.webp' in popup.value.url;popup.value.close()
  page.locator('.menu-toggle').click();assert page.locator('#primary-nav').is_visible();page.keyboard.press('Escape');assert not page.locator('#primary-nav').is_visible()
  report['interactions']=['All profile jump links work','Purchase/reference branching checked','Full-size product image opens','Mobile menu and Escape work']
  browser.close()
except Exception as e:
 report['errors'].append(str(e));raise
finally:
 server.shutdown();(ROOT/'docs/product-layout-final-browser-20261218.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
