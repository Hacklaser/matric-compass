from pathlib import Path
import base64,hashlib,re
d=Path(__file__).resolve().parent
out=Path(__import__('sys').argv[1]).resolve()
out.mkdir(parents=True,exist_ok=True)
p=out/'index.html'
base=d.parent/'tests/pre-review-ui.html'
s=base.read_text()
def one(s,a,b):
 assert s.count(a)==1,(s.count(a),a[:70])
 return s.replace(a,b,1)
def block(s,t):return re.findall(r'<'+t+r'>([\s\S]*?)</'+t+r'>',s)[0]
def sha(s):return base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()
old_css=block(s,'style')
old_js=block(s,'script')
css=old_css+r'''
/* v0.42 private polish; preserve the catalogue and offline layout. */
:root{--mc-ink:#142243;--mc-blue:#2563eb;--mc-muted:#42536d;--mc-line:#dce5f0;--mc-space:clamp(16px,5vw,28px)}
#shell{min-height:100vh;min-height:100svh;min-width:0}
header{padding-inline:var(--mc-space)}
main{min-width:0;padding-inline:var(--mc-space);padding-bottom:clamp(112px,22svh,150px)}
h1,h2,h3{color:var(--mc-ink);overflow-wrap:anywhere;line-height:1.15}
p,.muted,.quiet{color:var(--mc-muted)}
.quiet,small{font-size:.875rem;line-height:1.42}
button,input,select,textarea{max-width:100%;min-width:0}
button,[role=button]{overflow-wrap:anywhere}
.primary,.wide,.hero-actions button{min-height:44px}
section,.panel,.tile,.grid,.guide-facts,.checklist-grid,.shortlist-compare-grid,.filters{min-width:0}
.tile small,.course small,.fee-details,.policy-part,.panel a,.notice{overflow-wrap:anywhere}
.panel .fee-details,.fee-details{border-inline-start:3px solid #8eb1fc}
button:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible,summary:focus-visible{outline:3px solid var(--mc-blue);outline-offset:3px}
.mc-skip{position:absolute;inset:6px auto auto 8px;z-index:8;background:#fff;color:#174dbf;padding:10px;border-radius:8px;clip-path:inset(50%)}
.mc-skip:focus-visible{clip-path:none}
#mc-footer{position:fixed;inset:auto 0 0;margin-inline:auto;width:min(100%,580px);z-index:4;background:#fff}
#mc-footer nav{position:static;width:100%;box-shadow:0 -4px 16px #14224312}
#mc-footer:has(nav[hidden]){display:none}
#mc-banner{border-block-start:1px solid var(--mc-line);padding:8px var(--mc-space);font-size:.8125rem;line-height:1.3;color:#42536d;background:#f5f8fe;text-align:center}
#mc-banner b{color:#243757}
#shell:has(#mc-banner:not([hidden])) main{padding-bottom:180px}
@media(max-width:350px){.grid,.application-window dl{grid-template-columns:minmax(0,1fr)}.tile{min-height:130px}}
@media(max-width:420px){.hero-actions{display:flex;flex-wrap:wrap}.hero-actions button{flex:1 1 130px}}
@media(prefers-reduced-motion:reduce){html:focus-within{scroll-behavior:auto}}
@media print{.mc-skip,#mc-footer{display:none!important}}
'''
js=old_js
js=one(js,"function universityFee(code){\n const fee=universityFeeEvidence[code];",'''let syncedUniversityFees=Object.create(null);
function validateUniversityFeeUpdates(rows){
 if(!rows||Object.getPrototypeOf(rows)!==Object.prototype)return null;
 const next=Object.create(null), list=Object.entries(rows);
 if(list.length>26)return null;
 for(const [code,row] of list){
  if(!Object.hasOwn(universityFeeEvidence,code)||!Array.isArray(row)||row.length!==4)return null;
  const [type,text,note,source]=row;
  if(!['free','paid','unknown'].includes(type)||![text,note,source].every(v=>typeof v==='string'))return null;
  if(!text.trim()||text.length>140||!note.trim()||note.length>300||source.length>750||!verifiedUrl(source))return null;
  const host=new URL(source).hostname;
  const allowed=[universityFeeEvidence[code][3],dat[code].source,dat[code].apply].map(v=>{try{return new URL(v).hostname}catch{return ''}});
  if(!allowed.includes(host)||[text,note].some(v=>/[<>\\u0000-\\u001f]/.test(v)))return null;
  if(type==='unknown'&&/\b(?:free|r\\s*\\d)/i.test(text))return null;
  next[code]=Object.freeze([...row]);
 }
 return next;
}
function universityFee(code){
 const fee=syncedUniversityFees[code]||universityFeeEvidence[code];''')
# Python interprets the word-boundary escape inside the replacement string.
js=js.replace('\x08(?:free',r'\b(?:free')
js=one(js,"  fundingRecords=c.funding;",'''  const universityFeePatch=Object.hasOwn(c,'universityApplicationFees')?validateUniversityFeeUpdates(c.universityApplicationFees):Object.create(null);
  if(universityFeePatch===null)return false;
  const universityFeesChanged=JSON.stringify(universityFeePatch)!==JSON.stringify(syncedUniversityFees);
  syncedUniversityFees=universityFeePatch;
  fundingRecords=c.funding;''')
js=one(js,"  if(tab==='Dashboard'&&((uni&&!guide&&!status)||collegeId&&!collegeSection))render();",
       "  if(tab==='Dashboard'&&((uni&&!guide&&!status)||collegeId&&!collegeSection||(universityFeesChanged&&uni&&guide&&!status)))render();\n  else if(tab==='Dashboard'&&universityFeesChanged&&document.querySelector('#listing'))listing();")
js=one(js,"function render(){\n const gate=introGate();",'''const bannerTestContext=location.protocol==='file:'||['127.0.0.1','localhost'].includes(location.hostname);
let bannerTestEnabled=false;
function updateBannerPreview(){
 const el=document.querySelector('#mc-banner');
 if(el)el.hidden=!(bannerTestContext&&bannerTestEnabled&&navigator.onLine&&tab==='Dashboard'&&!introGate()&&!uni&&!collegeId&&!guide&&!status);
}
window.addEventListener('online',updateBannerPreview);
window.addEventListener('offline',updateBannerPreview);
function render(){
 const gate=introGate();
 updateBannerPreview();''')
js=one(js," if(a==='save-marks'){",''' if(a==='mc-banner-preview'&&bannerTestContext){bannerTestEnabled=!bannerTestEnabled;render();return;}
 if(a==='save-marks'){''')
js=one(js,"<h2>Data on this device</h2>", "<h2>Data on this device</h2>") if False else js
needle="  out.innerHTML='<h1>Settings</h1><section"
js=one(js,needle,"  out.innerHTML='<h1>Settings</h1>'+(bannerTestContext?'<section class=\"panel\"><h2>Dashboard banner preview</h2><p>Local demo only. No ad network, tracking or earnings. Go back to Dashboard to view it.</p>'+btn(bannerTestEnabled?'Hide test banner':'Show test banner','mc-banner-preview')+'</section>':'')+'<section")
s=one(s,'<div id="shell"><header>','<div id="shell"><a class="mc-skip" href="#out">Skip to main content</a><header>')
s=one(s,'<main id="out"></main><nav id="nav" aria-label="App tabs"></nav>','<main id="out" tabindex="-1"></main><div id="mc-footer"><aside id="mc-banner" aria-label="Demo banner" hidden><b>Test banner</b> · Layout preview only. No real ads.</aside><nav id="nav" aria-label="App tabs"></nav></div>')
s=one(s,old_css,css);s=one(s,old_js,js)
s=one(s,sha(old_css),sha(css));s=one(s,sha(old_js),sha(js))
p.write_text(s)
webmeta='''<meta name="description" content="Explore South African university and TVET options, calculate APS, and find official application links and funding.">
<meta property="og:type" content="website">
<meta property="og:title" content="Matric Compass | Plan your next step">
<meta property="og:description" content="See where your marks could take you. Explore university and TVET options with Matric Compass.">
<meta property="og:image" content="https://matric-compass.hacklaser-matric-compass.workers.dev/share/matric-compass.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Matric Compass by Hacklaser: See where your marks can take you.">
<meta name="twitter:card" content="summary_large_image">'''
(out/'Matric-Compass-v0.42-Private-Preview.html').write_text(one(s,'<title>Matric Compass</title>','<title>Matric Compass</title>\n'+webmeta))
(out/'check-inline.js').write_text(js)
