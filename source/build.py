"""Builds Joelinho, the Home Screen app, from source/app (the same files the Claude version uses) into the top folder of this repository.
Run: python3 source/build.py"""
import re,os,shutil,hashlib,json,subprocess
from datetime import datetime
from zoneinfo import ZoneInfo
H=os.path.dirname(os.path.abspath(__file__))+'/';S=H+'app/';O=os.path.dirname(H[:-1])+'/'
OWN=lambda f:os.path.isfile(O+f) and f not in('README.md','CNAME') and not f.startswith('.')
for f in filter(OWN,os.listdir(O)):os.remove(O+f)
JS=['data.js','words.js','slang.js','checked.js','vet.js','patterns.js','motion.js','pets.js','gringo.js','grammar.js','more.js','badges.js','time.js','ja.js','kana.js','arabic.js','ar.js','welsh.js','cy.js','recorded.js','welsh-ear.js','lang.js','app.js','dict.js','dict-ja.js','dict-ar.js','dict-cy.js','cy-voice.js','cy-ear.bin','ar-voice.js']
VOICE=['cy-a.mp3','cy-b.mp3','cy-ba.mp3','cy-bb.mp3','cy-c.mp3','cy-bc.mp3','cy-t.mp3','ar-l.mp3','ar-f.mp3','ar-m.mp3','ar-b.mp3']  # Welsh speech, about 23 MB, and Arabic, about 7 MB. Only fetched by people learning that language, so it isn't part of what every phone downloads
for f in JS+VOICE:shutil.copy(S+f,O+f)
for a in('latin','latin-ext'):shutil.copy(H+f'font/figtree-{a}.woff2',O+f'figtree-{a}.woff2')
shutil.copy(H+'cover.jpg',O+'cover.jpg')  # the picture shown when the link is shared
SP=sorted(os.listdir(H+'splash'))  # the picture iPhones show while the app opens, one for each screen size
for f in SP:shutil.copy(H+'splash/'+f,O+f)
shutil.copy(H+'font/LICENSE.txt',O+'figtree-LICENSE.txt')
for n in(180,192,512):subprocess.run(['rsvg-convert','-w',str(n),'-h',str(n),H+'icon.svg','-o',O+f'joelinho-{n}.png'],check=True)
h=open(S+'index.html').read()
h=re.sub(r'<link rel="icon" type="image/svg[^>]*>\n?','',h)
h=re.sub(r'<meta name="claude:search"[^>]*>\n?','',h)
a='<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">';assert a in h
h=h.replace(a,'''<meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="#26314a"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="Joelinho">
<meta name="description" content="Short lessons for real conversations in Spanish, Japanese, Arabic and Welsh."><meta property="og:type" content="website"><meta property="og:title" content="Joelinho"><meta property="og:description" content="Short lessons for real conversations in Spanish, Japanese, Arabic and Welsh."><meta property="og:url" content="https://jsccreativestudio.github.io/Gwyngo/"><meta property="og:image" content="https://jsccreativestudio.github.io/Gwyngo/cover.jpg?v=4"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="figtree-latin.woff2" as="font" type="font/woff2" crossorigin><link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="joelinho-180.png?v=2"><link rel="icon" href="joelinho-192.png?v=2">SPLASH
<style>@font-face{font-family:Figtree;font-weight:300 900;font-display:swap;src:url(figtree-latin.woff2) format("woff2")}
@font-face{font-family:Figtree;font-weight:300 900;font-display:swap;src:url(figtree-latin-ext.woff2) format("woff2");unicode-range:U+0100-02FF,U+1E00-1EFF,U+20A0-20CF}</style>
<script>window.__solo=1;window.__built='BUILT'</script>'''.replace('SPLASH',''.join('<link rel="apple-touch-startup-image" media="(device-width:%spx) and (device-height:%spx) and (-webkit-device-pixel-ratio:%s) and (orientation:portrait)" href="%s">'%(*f[7:-4].replace('@','x').split('x'),f) for f in SP)).replace('BUILT',datetime.now(ZoneInfo('Europe/London')).strftime('%-d %B %Y at %H:%M')))
v='content="width=device-width,initial-scale=1"';assert v in h;h=h.replace(v,'content="width=device-width,initial-scale=1,viewport-fit=cover"')
# full screen: keep clear of the clock and the camera
i=h.index('<section id="play"');T='env(safe-area-inset-top,0px)'
h=h[:i]+f'''<style>#bar{{padding-top:calc(10px + {T})}}#ptop{{padding-top:calc(10px + {T})}}#menu #mbody{{padding-top:calc(10px + {T})}}body,#play{{padding-left:env(safe-area-inset-left,0px);padding-right:env(safe-area-inset-right,0px)}}#sheet{{padding-bottom:env(safe-area-inset-bottom,0px)}}#toast{{top:calc(14px + {T});transform:translate(-50%,-160px)}}#new{{position:fixed;left:50%;bottom:calc(86px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);z-index:30;padding:12px 20px;border-radius:22px;background:#fff;color:#1a2233;font-weight:600;box-shadow:0 12px 34px #0009;white-space:nowrap}}</style>
'''+h[i:]
h=h.replace('<script src="app.js"></script>','''<script src="app.js"></script>
<script>
navigator.storage?.persist?.().catch(()=>{});
if('serviceWorker'in navigator&&location.protocol!='file:'){const had=!!navigator.serviceWorker.controller;/* Looks for a newer version when the app opens, and when it comes back to the front. */
navigator.serviceWorker.register('sw.js',{updateViaCache:'none'}).then(r=>{let at=Date.now();document.addEventListener('visibilitychange',()=>{if(!document.hidden&&navigator.onLine&&Date.now()-at>6e4){at=Date.now();r.update().catch(()=>{})}})}).catch(()=>{});
navigator.serviceWorker.addEventListener('controllerchange',()=>{if(!had||document.getElementById('new'))return;const b=document.createElement('button');b.id='new';b.textContent='Updated. Tap to refresh';b.onclick=()=>location.reload();document.body.append(b)})}
</script>''');assert "register('sw.js'" in h and 'window.__solo=1' in h
open(O+'index.html','w').write(h)
json.dump({"name":"Joelinho","short_name":"Joelinho","id":"./","start_url":"./","scope":"./","display":"standalone","orientation":"portrait","background_color":"#10141e","theme_color":"#26314a","icons":[{"src":"joelinho-192.png","sizes":"192x192","type":"image/png"},{"src":"joelinho-512.png","sizes":"512x512","type":"image/png","purpose":"any"},{"src":"joelinho-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open(O+'manifest.webmanifest','w'))
open(O+'robots.txt','w').write('User-agent: *\nDisallow: /\n')
F=sorted(f for f in os.listdir(O) if OWN(f) and f not in SP and f not in VOICE and f not in('robots.txt','figtree-LICENSE.txt','cover.jpg'))
ver=hashlib.sha256(b''.join(open(O+f,'rb').read() for f in F)).hexdigest()[:12]
sh=lambda f:hashlib.sha256(open(O+f,'rb').read()).hexdigest()
L={('./' if f=='index.html' else f):sh(f) for f in F}
open(O+'sw.js','w').write(f'''/* Keeps a full copy of the app on the phone, so it opens with no signal.
   A new version is only used once every file has arrived and matches, so a half-finished update can't break it. */
const V='gwyngo-{ver}',F={json.dumps(L)};
const get=async(c,u)=>{{const r=await fetch(u+'?v='+V,{{cache:'no-store'}});if(!r.ok)throw Error(u);const b=await r.clone().arrayBuffer(),h=[...new Uint8Array(await crypto.subtle.digest('SHA-256',b))].map(x=>x.toString(16).padStart(2,'0')).join('');if(h!=F[u])throw Error('old copy of '+u);await c.put(u,new Response(b,{{headers:{{'content-type':r.headers.get('content-type')||''}}}}))}};
addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>Promise.all(Object.keys(F).map(u=>get(c,u)))).then(()=>skipWaiting())));
addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('gwyngo-')&&n!=V).map(n=>caches.delete(n)))).then(()=>clients.claim())));
addEventListener('fetch',e=>{{const r=e.request,u=new URL(r.url);if(r.method!='GET'||u.origin!=location.origin||!u.href.startsWith(registration.scope))return;e.respondWith(caches.open(V).then(async c=>(r.mode=='navigate'?await c.match('./'):await c.match(r,{{ignoreSearch:true}}))||fetch(r)))}});
''')
shutil.copy(O+'joelinho-180.png',O+'icon-180.png')  # for anyone still on the old page
open(O+'.nojekyll','w').close()
print(ver,len(F))
