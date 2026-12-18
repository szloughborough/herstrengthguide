from pathlib import Path
import sys,tempfile,threading,http.server,json,argparse
ROOT=Path(__file__).parent
sys.path.insert(0,str(ROOT.parent/'.phase2-browser-tools'))
tempfile.tempdir=str(ROOT.parent/'.phase2-tmp')
from playwright.sync_api import sync_playwright
arg=argparse.ArgumentParser();arg.add_argument('stage',choices=['before','after']);args=arg.parse_args()
folder=ROOT/('.design-baseline' if args.stage=='before' else 'dist')
class Handler(http.server.SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw):super().__init__(*a,directory=str(folder),**kw)
 def log_message(self,*a):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',8878),Handler);threading.Thread(target=server.serve_forever,daemon=True).start()
routes=json.loads((ROOT/'screenshots/before/capture-manifest.json').read_text())['required_captures']
out=ROOT/'screenshots'/args.stage;out.mkdir(exist_ok=True);report=[]
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(headless=True,executable_path='C:/Program Files/Google/Chrome/Application/chrome.exe')
  context=browser.new_context()
  context.route('**/*',lambda route:route.continue_() if route.request.url.startswith('http://127.0.0.1:8878') or 'fonts.googleapis.com' in route.request.url or 'fonts.gstatic.com' in route.request.url else route.abort())
  page=context.new_page()
  for item in routes:
   page.set_viewport_size({'width':item['width'],'height':1000})
   url='http://127.0.0.1:8878'+item['url'].split('herstrengthguide.com')[1]
   page.goto(url,wait_until='domcontentloaded',timeout=20000)
   page.screenshot(path=str(out/item['filename']),full_page=True,timeout=20000)
   if item['filename'] in ['home-1440.png','library-390.png','product-offer-1440.png']:page.screenshot(path=str(out/('viewport-'+item['filename'])),full_page=False)
   overflow=page.evaluate('document.documentElement.scrollWidth>innerWidth')
   report.append({**item,'status':'captured','height':1000,'dpr':1,'full_page':True,'overflow':overflow,'local_url':url})
   print(item['filename'],flush=True)
  if args.stage=='after':
   page.set_viewport_size({'width':390,'height':844});page.goto('http://127.0.0.1:8878/products/')
   page.locator('.menu-toggle').click();assert page.locator('#primary-nav').is_visible();page.keyboard.press('Escape');assert not page.locator('#primary-nav').is_visible()
   page.select_option('#source-filter','plant');assert page.locator('#product-library .product-card:visible').count()==4
   page.select_option('#sweetener-filter','with-sweeteners');assert page.locator('#product-library .product-card:visible').count()==2
   page.locator('#reset-filters').click();assert page.locator('#product-library .product-card:visible').count()==11
   page.locator('[data-compare]').nth(0).check();page.locator('[data-compare]').nth(1).check();page.locator('#selected-comparison table').wait_for(state='visible')
   page.screenshot(path=str(out/'library-interaction-390.png'),full_page=True)
   page.goto('http://127.0.0.1:8878/guides/choosing-protein/');page.locator('#protein-cost button').click();assert '$2.50' in page.locator('#protein-cost-result').inner_text()
   page.goto('http://127.0.0.1:8878/guides/without-sweeteners/');page.locator('#ingredient-text').fill('pea protein, steviol glycosides');page.locator('#sweetener-check button').click();assert 'Stevia' in page.locator('#sweetener-result').inner_text()
   nojs=browser.new_context(java_script_enabled=False,viewport={'width':390,'height':844});np=nojs.new_page();np.goto('http://127.0.0.1:8878/');assert np.locator('#primary-nav').is_visible();nojs.close()
  browser.close()
finally:
 server.shutdown()
 (out/'capture-results.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
