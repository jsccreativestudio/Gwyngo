"""Checks the app the way a person would use it. Needs: pip install playwright, then playwright install chromium.
  python3 source/tests/test.py                all languages: every question, a few lessons played to the end, every screen on 12 phone sizes
  python3 source/tests/test.py ar             one language
  python3 source/tests/test.py ar quick       two phone sizes instead of 12
It serves source/app itself. Saved progress in here is made up."""
import sys,os,json,subprocess,time,socket
from playwright.sync_api import sync_playwright
APP=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../app');A=sys.argv[1:];LG=[a for a in A if a in('es','ja','ar','cy','cy2')] or ['es','ja','ar','cy','cy2']
SIZES=[(320,454),(402,681)] if 'quick' in A else [(320,454),(320,568),(375,553),(375,629),(390,664),(393,659),(402,681),(420,719),(430,739),(440,763),(744,1026),(750,331)]
s=socket.socket();s.bind(('',0));PORT=s.getsockname()[1];s.close()
srv=subprocess.Popen([sys.executable,'-m','http.server',str(PORT),'--directory',APP],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
ST=json.dumps({'w':{},'days':{'2027-01-01':300},'done':{},'q':{},'ev':{},'my':{},'fl':{},'set':{'name':'Joel','t':1,'goal':150,'first':'en','snd':True}})
VIEWS='home learn words practise gringo build real numbers grammar chat sentences rules shield progress badges settings add'.split();bad=0
def say(*a):
    global bad;bad+=1;print('PROBLEM',*a)
# anything off the side of the screen, cut off, or spilling out of its button
CK="""(sel)=>{const o=[],W=innerWidth;if(document.documentElement.scrollWidth>W)o.push('page wide');for(const e of document.querySelectorAll(sel)){const r=e.getBoundingClientRect();if(!r.width||getComputedStyle(e).visibility=='hidden'||e.closest('.rowx,[hidden]'))continue;if(r.right>W+1||r.left<-1)o.push('off '+e.className+' '+e.textContent.slice(0,20));if(e.scrollWidth>e.clientWidth+2&&e.clientWidth&&getComputedStyle(e).overflow!='visible')o.push('cut '+e.className+' '+e.textContent.slice(0,20))}
for(const e of document.querySelectorAll('button j-t')){const b=e.closest('button').getBoundingClientRect(),r=e.getBoundingClientRect();if(r.width&&(r.right>b.right+1||r.left<b.left-1||r.bottom>b.bottom+2||r.top<b.top-2))o.push('spill '+e.textContent.slice(0,24))}return[...new Set(o)].slice(0,6)}"""
def page(b,lg,w=402,h=790):
    c=b.new_context(viewport={'width':w,'height':h},has_touch=True,timezone_id='Europe/London',reduced_motion='reduce');g=c.new_page();g.on('pageerror',lambda e:say(lg,'error',str(e)[:300]))
    g.add_init_script("if(!sessionStorage.z){sessionStorage.z=1;localStorage.setItem('es-lang','%s');localStorage.setItem('%s-state',%s)}"%(lg,lg,json.dumps(ST)));g.goto(f'http://localhost:{PORT}/index.html');g.wait_for_timeout(1100);return c,g
tap="([k,v])=>{const b=document.createElement('button');b.dataset[k]=v;document.body.append(b);b.click();b.remove()}"
def play(g,L): # right answers all the way, by tapping what a person would tap
    g.evaluate(tap,['les',str(L)]);g.wait_for_timeout(300)
    for _ in range(90):
        s=g.evaluate("(()=>{const R=__t.S.R;if(!R)return null;const s=R.steps[R.i];return s?{k:s.k,a:s.a,l:s.l,n:(s.L||s.a||'').length,p:s.p}:{k:'end'}})()")
        if not s:return False
        k=s['k']
        if k=='end':g.click('[data-r=leave]');return True
        if k=='flip':g.click('[data-r=flip]');g.click('[data-r=good]');g.wait_for_timeout(40);continue
        if k in('gap','en','es','hear'):g.evaluate("a=>[...document.querySelectorAll('.pick')].find(b=>b.dataset.c==a).click()",s['a'])
        elif k=='match':
            for i in s['l']:
                for m in '01':g.evaluate("([m,i])=>[...document.querySelectorAll(`[data-m='${m}']`)].find(b=>b.dataset.id==i).click()",[m,i])
        elif k=='write':
            for _ in range(s['n']+2):g.evaluate("document.querySelector('[data-r=hint]')?.click()");g.wait_for_timeout(20)
        elif k=='order':
            for j in range(len(s['p'])):g.evaluate("j=>document.querySelector(`[data-put='${j}']`).click()",j);g.wait_for_timeout(20)
            g.click('[data-r=check]')
        g.wait_for_timeout(60);g.click('[data-r=next]');g.wait_for_timeout(40)
    return False
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for lg in LG:
        c,g=page(b,lg)
        for _ in range(6): # questions are made at random, so make them all a few times: two right answers, or none, is a problem
            r=g.evaluate("(()=>{const a=__t.check();return a.gaps.bad.map(b=>b.join(' | '))})()")
            if r:say(lg,'questions',r[:5])
        ks=g.evaluate("__t.LS.map(l=>l.k)")
        for L in ks[::6]:
            if not play(g,L):say(lg,'lesson',L,'did not finish')
        print(lg,len(ks),'lessons,',g.evaluate("__t.W().length"),'words: questions and lessons done');c.close()
        for w,h in SIZES:
            c,g=page(b,lg,w,h);g.evaluate("()=>{const d=__t.D(),n=Date.now();__t.LS.slice(0,30).forEach(l=>{d.done[l.k]=3;l.w.forEach((i,j)=>d.w[i]=[1+j%3,Math.floor(n/864e5)+(j%4?3:0),n,2])})}")
            if lg=='es': # the question about how much Welsh you have
                g.evaluate("location.hash='settings'");g.wait_for_timeout(260);g.click('.lgs [data-lang=cy]');g.wait_for_timeout(300);r=g.evaluate(CK,'#sheet *')
                if r:say(lg,w,h,'Welsh level',r)
                if g.evaluate("[...document.querySelectorAll('#sheet svg')].some(e=>e.getBoundingClientRect().width>40)"):say(lg,w,h,'Welsh level: an icon is too big')
                g.evaluate("document.querySelector('#sheet').close()")
            for v in VIEWS:
                g.evaluate(f"location.hash='{v}'");g.wait_for_timeout(260);g.evaluate("document.querySelectorAll('#view details').forEach(d=>d.open=true)");r=g.evaluate(CK,'#view *, #bar *')
                if r:say(lg,w,h,v,r)
            for L in ks[1::9]:
                g.evaluate(tap,['les',str(L)]);g.wait_for_timeout(250)
                for i in range(g.evaluate("__t.S.R.steps.length")):
                    for done in(0,1):
                        g.evaluate("([i,d])=>{const R=__t.S.R,s=R.steps[i];R.i=i;R.seen=s.r;R.st=d?{done:1,put:s.k=='order'?[...s.p.keys()]:s.k=='write'?(s.L||[...s.a]).map(x=>s.p.indexOf(x)):[],ok:s.l||[],n:0,p:5,on:1,open:1,c:s.a}:null;__t.redraw();if(d)document.querySelectorAll('#play .mox').forEach(e=>e.hidden=false)}",[i,done]);r=g.evaluate(CK,'#play *')
                        if r:say(lg,w,h,'lesson',L,'step',i,'answered' if done else '',r)
                g.evaluate("document.querySelector('#quit').click()");g.wait_for_timeout(200)
            c.close()
        print(lg,'screens done on',len(SIZES),'sizes')
finally:srv.kill()
print('all good' if not bad else f'{bad} problems');sys.exit(1 if bad else 0)
