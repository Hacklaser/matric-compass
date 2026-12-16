from pathlib import Path
import base64,hashlib,json,re,tempfile,subprocess,os
from playwright.sync_api import sync_playwright
d=Path(__file__).resolve().parent
source=(d.parent/'web/index.html').read_text()
for tag in ('style','script'):
 chunk=re.findall(fr'<{tag}>(.*?)</{tag}>',source,re.S)[0]
 assert base64.b64encode(hashlib.sha256(chunk.encode()).digest()).decode() in source
assert not re.search(r'<script[^>]+src=',source)
assert 'og:image' in source
base=(d/'signed-catalogue-fixture.json').read_bytes()
pinned=re.search(r"importKey\('spki',decode\('([^']+)'\)",source)[1]
assert pinned
p0=json.loads(base); template=json.loads(base64.b64decode(p0['payload']))
failing=[]
with tempfile.TemporaryDirectory() as tmp:
 key=Path(tmp)/'key.pem'
 subprocess.run(['openssl','genpkey','-algorithm','RSA','-pkeyopt','rsa_keygen_bits:2048','-out',str(key)],check=True,capture_output=True)
 pub=subprocess.check_output(['openssl','pkey','-in',str(key),'-pubout','-outform','DER'])
 key_b64=base64.b64encode(pub).decode()
 oldjs=re.findall(r'<script>(.*?)</script>',source,re.S)[0]
 newjs=oldjs.replace(pinned,key_b64)
 testsrc=source.replace(oldjs,newjs).replace(base64.b64encode(hashlib.sha256(oldjs.encode()).digest()).decode(),base64.b64encode(hashlib.sha256(newjs.encode()).digest()).decode())
 def packet(c):
  raw=json.dumps(c,separators=(',',':')).encode()
  sig=subprocess.check_output(['openssl','dgst','-sha256','-sign',str(key)],input=raw)
  return json.dumps(dict(payload=base64.b64encode(raw).decode(),signature=base64.b64encode(sig).decode()))
 with sync_playwright() as p:
  chromepath=os.getenv('MC_TEST_BROWSER') or ''
  b=p.chromium.launch(executable_path=chromepath if chromepath and Path(chromepath).is_file() else None,args=['--no-sandbox'])
  def prep(url,html,feed,width=390,welcome=True):
   c=b.new_context(viewport={'width':width,'height':820},locale='en-ZA',timezone_id='Africa/Johannesburg',reduced_motion='reduce')
   page=c.new_page();page.set_default_timeout(6500)
   if welcome:page.add_init_script("if(!localStorage.getItem('mc-offline-v2'))localStorage.setItem('mc-offline-v2',JSON.stringify({welcome:true,termsAccepted:'2026-12-11.1',tutorialComplete:true}))")
   page.on('pageerror',lambda e:failing.append(str(e)))
   def route(r):
    if r.request.url==url:r.fulfill(body=html,content_type='text/html; charset=utf-8')
    elif r.request.url==url+'updates.json':
     assert r.request.method=='GET' and not r.request.post_data
     r.fulfill(body=feed[0],content_type='application/json')
    else:r.abort()
   page.route('**/*',route);page.goto(url)
   page.wait_for_function("typeof universityFee==='function'")
   return c,page
  tab=lambda page,s:page.locator(f'#nav [data-a="tab:{s}"]').click()
  for width in (320,390,768,1024):
   c,x=prep('http://127.0.0.1:8899/',source,[base],width)
   assert x.locator('#mc-banner').is_hidden()
   x.keyboard.press('Tab')
   assert x.evaluate("document.activeElement.className==='mc-skip'")
   assert x.evaluate("getComputedStyle(document.activeElement).outlineStyle!=='none'")
   def fit():return x.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert fit(),('Dashboard',width)
   tab(x,'Results');assert fit(),('Results',width)
   x.get_by_role('button',name='Try example marks').click()
   x.locator('#save-marks').click()
   assert x.evaluate("data.marks.rows.length===7&&tab==='Dashboard'")
   assert x.locator('#listing .tile').count()==26
   x.wait_for_function('()=>performance.now()>ignorePostSavePointerBefore'); tab(x,'APS');assert x.locator('.aps-basic').is_visible() and fit(),(width,x.evaluate('tab'),x.evaluate('document.documentElement.scrollWidth'),x.evaluate("[...document.querySelectorAll('*')].filter(n=>n.getBoundingClientRect().right>innerWidth+1).slice(0,8).map(n=>[n.tagName,n.className,n.getBoundingClientRect().right])"))
   tab(x,'Funding');assert 'NSFAS' in x.locator('#out').inner_text() and fit(),width
   tab(x,'Settings');assert fit()
   x.get_by_role('button',name='Read terms and privacy').click()
   assert '2026-12-13.1' in x.locator('#out').inner_text()
   x.get_by_role('button',name='Back to Settings',exact=False).click()
   x.get_by_role('button',name='Show test banner').click()
   tab(x,'Dashboard');assert x.locator('#mc-banner').is_visible()
   box=x.locator('#mc-banner').bounding_box();nav=x.locator('#nav').bounding_box()
   assert box['y']+box['height']<=nav['y']+1
   if width==390:
    x.screenshot(path=str(d/'Matric-Compass-v0.42-Dashboard-Preview.png'),animations='disabled')
   c.set_offline(True)
   x.evaluate("window.dispatchEvent(new Event('offline'))")
   assert x.locator('#mc-banner').is_hidden()
   c.set_offline(False)
   x.evaluate("window.dispatchEvent(new Event('online'))")
   assert x.locator('#mc-banner').is_visible()
   tab(x,'Results');assert x.locator('#mc-banner').is_hidden()
   x.reload();assert x.evaluate('data.marks.rows.length')==7
   c.close()
  c,x=prep('https://matric-compass.invalid/', source, [base])
  tab(x,'Settings');assert x.get_by_role('button',name='Show test banner').count()==0
  c.close()
  good={**template,'version':max(template['version'],11)+1,'universityApplicationFees':{'TUT':['paid','R321 QA sample','Test only','https://www.tut.ac.za/']}}
  feed=[packet(good)]
  c,x=prep('https://localhost:8898/',testsrc,feed)
  x.wait_for_function("()=>universityFee('TUT').text==='R321 QA sample'")
  x.locator('[data-a="uni:TUT"]').click()
  assert 'R321 QA sample' in x.locator('.fee-details').inner_text()
  def refresh(): x.evaluate("window.dispatchEvent(new Event('online'))");x.wait_for_timeout(250)
  bad={**good,'version':good['version']+1,'universityApplicationFees':{'TUT':['paid','R999 QA sample','Bad host','https://www.wits.ac.za/']}}
  feed[0]=packet(bad);refresh()
  assert x.evaluate("universityFee('TUT').text")=='R321 QA sample'
  valid={**good,'version':good['version']+2,'universityApplicationFees':{'TUT':['paid','R322 QA sample','Test only','https://www.tut.ac.za/']}}
  packetv=json.loads(packet(valid)); tampered=dict(packetv,payload=base64.b64encode(json.dumps({**valid,'version':valid['version']+1}).encode()).decode())
  feed[0]=json.dumps(tampered);refresh()
  assert x.evaluate("universityFee('TUT').text")=='R321 QA sample'
  feed[0]=packet({**valid,'version':good['version']-1});refresh()
  assert x.evaluate("universityFee('TUT').text")=='R321 QA sample'
  feed[0]=packet(valid);refresh()
  x.wait_for_function("()=>universityFee('TUT').text==='R322 QA sample'")
  x.reload()
  x.wait_for_function("()=>universityFee('TUT').text==='R322 QA sample'")
  assert not failing,failing
  c.close(); b.close()
print('PASS: four viewport sizes, keyboard focus, marks/APS/search/funding, saved marks, privacy, Dashboard-only test banner, offline hiding, valid signed university fee sync, rejection of tampered/older/wrong-source updates, and retained cached fees.')
