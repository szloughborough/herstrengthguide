from product_layout import ROOT
from pathlib import Path
import threading,http.server,tempfile,shutil
from playwright.sync_api import sync_playwright
from functools import partial
if (ROOT.parent/'.phase2-tmp').exists():
 tempfile.tempdir=str(ROOT.parent/'.phase2-tmp')
class Quiet(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8893),partial(Quiet,directory=str(ROOT/'dist')))
threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
 chrome=Path('C:/Program Files/Google/Chrome/Application/chrome.exe')
 b=p.chromium.launch(executable_path=str(chrome) if chrome.exists() else shutil.which('google-chrome'))
 t=b.new_page()
 t.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1') else r.abort())
 import json,subprocess
 baseline='b5a837d' if subprocess.run(['git','cat-file','-e','b5a837d^{commit}'],cwd=ROOT,stderr=subprocess.DEVNULL).returncode==0 else 'b408c1d4146844b7db1c69753bf2029b3074598a'
 out=ROOT/'screenshots/showcase'
 out.mkdir(exist_ok=True)
 report=[]
 t.set_default_timeout(3500)
 # Compare actual responsive header geometry, controls and typography with the shared site.
 styles="""() => Object.fromEntries(['body','.site-header','.header-main','.logo','.brand-icon','.logo small','.menu-toggle','#primary-nav','#primary-nav a','footer'].map(selector=>{
   const el=document.querySelector(selector), style=getComputedStyle(el), rect=el.getBoundingClientRect();
   return [selector,[style.display,style.fontFamily,style.fontSize,style.fontWeight,style.color,style.backgroundColor,
     ...(['body','footer'].includes(selector)?[]:[rect.x,rect.y,rect.width,rect.height])]];
 }))"""
 shared={}
 for w in (1440,768,390):
  t.set_viewport_size({'width':w,'height':1000})
  t.goto('http://127.0.0.1:8893/products/')
  shared[w]=t.evaluate(styles)
  assert t.locator('#primary-nav [aria-current]').get_attribute('href')=='/products/'
  t.screenshot(path=out/f'library-{w}.png')
 for f in sorted((ROOT/'dist/products').glob('*/index.html')):
  slug=f.parent.name
  base='http://127.0.0.1:8893/products/'+slug+'/'
  from bs4 import BeautifulSoup
  old=BeautifulSoup(subprocess.check_output(['git','show',baseline+':dist/products/'+slug+'/index.html'],cwd=ROOT).decode(),'html.parser')
  new=BeautifulSoup(f.read_text(encoding='utf8'),'html.parser')
  for selector in ['title','link[rel=canonical]','meta[name=description]','script[type="application/ld+json"]','a[rel~=sponsored]','h1']:
   assert old.select(selector)==new.select(selector),(slug,selector)
  for w in (1440,768,390):
   t.set_viewport_size({'width':w,'height':1000})
   t.goto(base)
   computed=t.evaluate(styles)
   assert computed==shared[w],(slug,w,[k for k in computed if computed[k]!=shared[w][k]])
   assert t.locator('#primary-nav [aria-current]').get_attribute('href')=='/products/'
   assert t.locator('.guide-strip').count()==0
   t.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')")
   t.wait_for_function('Array.from(document.images).every(i=>i.complete&&i.naturalWidth)')
   assert not t.evaluate('document.documentElement.scrollWidth>innerWidth'),(slug,w)
   bad=t.evaluate("""Array.from(document.querySelectorAll('.choice,.pdp-decision,.pdp-hero h1,.pdp-label-layout,.features,.stories,.gallery,.notes,.film')).filter(e=>e.scrollWidth>e.clientWidth+3 && e.clientWidth).map(e=>e.className)""")
   assert not bad,(slug,w,bad)
   if slug in ['legion-creatine-unflavored','sunwarrior-clear-protein-lemon','legion-whey-isolate-unflavored','legion-casein-french-vanilla']:
    t.screenshot(path=out/f'{slug}-{w}.png',full_page=True)
    t.screenshot(path=out/f'first-{slug}-{w}.png')
   n=t.locator('.film button').count()
   for i in range(n):
    t.locator('.film button').nth(i).click()
    assert t.locator('#view-'+str(i)).is_visible()
   t.keyboard.press('ArrowRight')
   assert t.locator('#view-0').is_visible()
   if w>900:
    assert t.locator('#primary-nav').is_visible() and not t.locator('.menu-toggle').is_visible()
   else:
    t.locator('.menu-toggle').click()
    assert t.locator('#primary-nav').is_visible()
    t.keyboard.press('Escape')
    assert not t.locator('#primary-nav').is_visible()
   if w==390:
    t.locator('.shortcut').click()
    assert t.url.endswith('#purchase-decision')
   t.locator('.notes button').first.click()
   assert t.locator('#note-0').is_visible()
   t.locator('.pdp-section-nav a[href="#product-label"]').click()
   assert t.url.endswith('#product-label')
   report.append([slug,w,n])
  target=t.locator('a.choice').get_attribute('href')
  t.locator('a.choice').click()
  assert t.url.endswith(target)
  print(slug,flush=True)
 b.close()
 (ROOT/'docs/showcase-qa.json').write_text(json.dumps(dict(checked=report,checks=['shared header geometry, typography and colors','active Product library navigation','desktop navigation and responsive menu','image loading','width','gallery selection','arrow keys','menu and Escape','mobile purchase shortcut','notes','label navigation','comparison link','unchanged H1, affiliate links, title, description, canonical and JSON-LD']),indent=2))
srv.shutdown()
