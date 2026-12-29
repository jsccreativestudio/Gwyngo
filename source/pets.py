import math
C=dict(cream='#f6e7d2',cream2='#e9d2b6',dk='#4b3532',dk2='#33221f',ear='#8a6059',blue='#7cc4ff',nose='#c98f86',or1='#ffb45c',or2='#f08a3c',or3='#c9622a',belly='#ffd9a0',amb='#ffd23f',ink='#1a1310')
def mir(s):return f'<g>{s}</g><g transform="scale(-1 1)">{s}</g>'
def cat(half=0,k=1):
    # one side, x>0, mirrored
    ear=f'<path d="M96 -196C140 -300 196 -384 262 -424Q284 -434 288 -408C304 -300 306 -190 282 -78L196 -96Z" fill="#614642"/><path d="M150 -196C176 -266 210 -322 250 -356C260 -282 260 -210 246 -140Z" fill="#a0736b"/>'
    head=f'<path d="M-9 -232C60 -236 124 -222 176 -186C250 -134 292 -60 288 20C284 112 226 196 146 244C96 274 50 288 -9 288Z" fill="url(#cr)"/>'
    mask=f'<path d="M-9 -110C34 -112 60 -96 84 -78C140 -76 196 -48 214 -4C226 40 196 112 150 168C112 214 60 244 -9 244Z" fill="url(#mk)"/>'
    eye=f'<path d="M46 22C58 -30 112 -58 160 -46C184 -40 190 -30 186 -14C178 32 136 62 90 56C62 52 46 40 46 22Z" fill="url(#ey)"/><ellipse cx="116" cy="2" rx="27" ry="41" fill="{C["ink"]}"/><circle cx="129" cy="-17" r="13" fill="#fff"/><circle cx="105" cy="24" r="6" fill="#fff" opacity=".7"/>'
    nose=f'<path d="M-9 128H26Q42 128 34 142L12 162Q6 167 -9 167Z" fill="{C["nose"]}"/><path d="M0 164V182C6 204 44 208 62 190" fill="none" stroke="{C["dk2"]}" stroke-width="11" stroke-linecap="round"/>'
    return ear+head+mask+eye+nose if half else mir(ear)+mir(head)+mir(mask)+'<g class="ce">'+mir(eye)+'</g>'+mir(nose)
def drag(half=0):
    sp=[(262,-6,322,-14,262,46),(258,34,322,48,240,92),(240,80,300,114,212,132),(212,120,262,170,176,170),(178,158,214,216,134,200),(134,190,156,252,84,220),(84,212,94,268,30,232)]
    spikes=''.join(f'<path d="M{a} {b}L{c} {d}L{e} {f}Z" fill="{C["or2"]}" stroke="{C["or2"]}" stroke-width="10" stroke-linejoin="round"/>' for a,b,c,d,e,f in sp)
    crown=''.join(f'<path d="M{x} {y}l{dx} {dy}l{ex} {ey}Z" fill="{C["or2"]}" stroke="{C["or2"]}" stroke-width="8" stroke-linejoin="round"/>' for x,y,dx,dy,ex,ey in[(196,-120,46,-34,-6,58),(232,-78,52,-18,-20,56)])
    head=f'<path d="M-9 -176C50 -178 96 -168 130 -150C186 -146 230 -110 246 -56C262 -14 266 26 254 62C236 122 190 174 130 206C88 228 44 238 -9 238Z" fill="url(#dg)"/>'
    beard=f'<path d="M-9 122C80 124 160 100 246 40C246 118 196 172 130 206C88 228 44 238 -9 238Z" fill="{C["belly"]}"/>'
    smile=f'<path d="M-9 122C84 124 168 98 240 42" fill="none" stroke="{C["or3"]}" stroke-width="13" stroke-linecap="round"/>'
    eye=f'<path d="M100 -36C116 -84 172 -104 218 -72C222 -26 190 6 146 2C122 0 106 -14 100 -36Z" fill="{C["amb"]}"/><circle cx="162" cy="-42" r="27" fill="{C["ink"]}"/><circle cx="173" cy="-54" r="9" fill="#fff"/><path d="M92 -50C112 -104 176 -124 230 -86" fill="none" stroke="{C["or3"]}" stroke-width="15" stroke-linecap="round"/>'
    nos=f'<ellipse cx="38" cy="52" rx="9" ry="13" transform="rotate(24 38 52)" fill="{C["or3"]}"/>'
    sc=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{C["or3"]}" opacity=".45"/>' for x,y,r in[(26,-116,9),(66,-124,8),(44,-84,8),(0,-70,9),(24,-30,7)])
    ey,br=eye.rsplit('<path',1);br='<path'+br
    return spikes+crown+head+beard+smile+sc+eye+nos if half else mir(spikes+crown)+mir(head)+mir(beard)+mir(smile+sc+nos)+'<g class="de">'+mir(ey)+'</g>'+mir(br)
DEF=f'''<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4a72"/><stop offset="1" stop-color="#161e33"/></linearGradient>
<linearGradient id="cr" gradientUnits="userSpaceOnUse" x1="0" y1="-230" x2="0" y2="290"><stop offset="0" stop-color="#fbf0e0"/><stop offset="1" stop-color="#e6cdb0"/></linearGradient>
<linearGradient id="mk" gradientUnits="userSpaceOnUse" x1="0" y1="-110" x2="0" y2="244"><stop offset="0" stop-color="#6b4d47"/><stop offset=".6" stop-color="#4b3532"/><stop offset="1" stop-color="#453029"/></linearGradient>
<linearGradient id="ey" gradientUnits="userSpaceOnUse" x1="0" y1="-50" x2="0" y2="58"><stop offset="0" stop-color="#5aaef5"/><stop offset="1" stop-color="#a9dcff"/></linearGradient><linearGradient id="dg" gradientUnits="userSpaceOnUse" x1="0" y1="-176" x2="0" y2="238"><stop offset="0" stop-color="#ffbe68"/><stop offset="1" stop-color="#ef8636"/></linearGradient></defs>'''
def ic(b,extra=''):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">{DEF}{extra}<rect width="1024" height="1024" fill="url(#bg)"/>{b}</svg>'
def halo(s,w=44,col='#232e4b'):  # a gap around the front one
    import re
    t=re.sub(r'fill="(?!none)[^"]*"',f'fill="{col}"',s);t=re.sub(r'stroke="[^"]*"','',t);t=re.sub(r'stroke-width="[^"]*"','',t);t=re.sub(r'fill="none"','fill="none" stroke="none"',t)
    return f'<g stroke="{col}" stroke-width="{w}" stroke-linejoin="round">{t}</g>'
def hand():return mir(f'<g transform="translate(212 196) rotate(-8)"><path d="M-46 -40C-20 -58 26 -44 30 -4L34 34H-42Z" fill="{C["or2"]}"/>'+''.join(f'<rect x="{x}" y="{y}" width="24" height="{h}" rx="12" fill="{C["or1"]}" transform="rotate({a} {x+12} {y})"/>' for x,y,h,a in[(-46,12,58,14),(-18,16,68,2),(10,12,60,-12)])+'</g>')
def pair(k=.9,y=30):return f'<g transform="translate({512-512*k:.1f} {y}) scale({k})"><g transform="translate(512 640) scale(1.2)">{cat()}</g><g class="lz"><g transform="translate(512 324) scale(.8)"><g transform="translate(0 22)">{hand()}</g>{drag()}</g></g></g>'
BG={'n':('#41548a','#171f38'),'b':('#5b78d6','#26357a'),'t':('#2f7f86','#123a45'),'y':('#ffd95e','#ffb43a')}
A=ic(pair())
B=ic(f'<g transform="translate(400 470) scale(1.12) rotate(-5)">{cat()}</g><g transform="translate(684 700) scale(.92) rotate(5)">{halo(drag())}{drag()}</g>')
S=ic(f'<g transform="translate(512 548) scale(1.42)"><g clip-path="url(#L)"><g transform="scale(-1 1)">{cat(1)}</g></g><g clip-path="url(#R)"><g transform="translate(0 28) scale(1.12)">{drag(1)}</g></g></g>','<clipPath id="L"><rect x="-500" y="-500" width="494" height="1000"/></clipPath><clipPath id="R"><rect x="6" y="-500" width="494" height="1000"/></clipPath>')
# J: the dragon is the letter, the cat is its dot
leg=lambda x,y,a,m=1:f'<g transform="translate({x} {y}) rotate({a}) scale({m} 1)"><path d="M0 0Q60 -6 84 44" fill="none" stroke="#f29444" stroke-width="40" stroke-linecap="round"/><path d="M84 44l34 14M84 44l12 36M84 44l-18 32" stroke="#f29444" stroke-width="17" stroke-linecap="round"/></g>'
J=ic(f'<path d="M600 520C606 640 604 700 588 768C566 860 470 900 380 868C318 846 292 792 318 750" fill="none" stroke="url(#jt)" stroke-width="86" stroke-linecap="round"/><path d="M600 470C660 530 664 660 616 742L540 720C530 640 536 540 600 470Z" fill="#f59a48" stroke="#f59a48" stroke-width="40" stroke-linejoin="round"/>{leg(644,560,-6)}{leg(556,560,6,-1)}{leg(640,700,10)}{leg(552,690,10,-1)}<g transform="translate(600 470) scale(.4) rotate(180)">{drag()}</g><g transform="translate(600 236) scale(.44)">{cat()}</g>','<linearGradient id="jt" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f59a48"/><stop offset="1" stop-color="#ffd08a"/></linearGradient>')

import re,os
GLOW='<radialGradient id="B" cx=".5" cy=".34" r=".78"><stop offset="0" stop-color="#4a62a8"/><stop offset=".45" stop-color="#26335a"/><stop offset="1" stop-color="#0a0e19"/></radialGradient>'  # dark, with a soft glow behind them
DARK='radial-gradient(circle at 50% 34%,#4a62a8,#26335a 45%,#0a0e19)'
MIN=lambda t:re.sub(r'\s+',' ',t).replace('> <','><')
FONT='/home/claude/gwyngo-repo/source/font/figtree-latin.woff2'
if __name__=='__main__':
    R='/home/claude/gwyngo-repo/source/'
    a,b=BG['b'];icon=MIN(ic(pair(),'<defs>'+GLOW+'</defs>').replace('fill="url(#bg)"','fill="url(#B)"'));open(R+'icon.svg','w').write(icon);open('icon.svg','w').write(icon)
    defs=re.search(r'<defs>.*?</defs>',DEF,re.S)[0].replace('id="','id="pt').replace('<linearGradient id="ptbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4a72"/><stop offset="1" stop-color="#161e33"/></linearGradient>','')
    body=pair(.86,56).replace('url(#','url(#pt')
    open(R+'app/pets.js','w').write("/* Joel's cat and his bearded dragon: the picture in the app's icon. Drawn by source/pets.py. The colours' gradients sit once in index.html. */\nconst PETS='<svg class=\"pets\" viewBox=\"0 0 1024 1024\" aria-hidden=\"true\">"+MIN(body)+"</svg>';\n")
    open('defs.html','w').write('<svg width="0" height="0" style="position:absolute" aria-hidden="true">'+MIN(defs)+'</svg>')
    open(R+'logo-mark.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">'+MIN(defs+body)+'</svg>')
    from playwright.sync_api import sync_playwright
    ff=f'@font-face{{font-family:F;font-weight:300 900;src:url(file://{FONT})}}body{{margin:0;font-family:F}}'
    cov=f'<style>{ff}</style><div style="width:1200px;height:630px;background:radial-gradient(circle at 27% 40%,#4a62a8,#26335a 38%,#0a0e19 92%);display:flex;align-items:center;color:#fff"><img src="file://{R}logo-mark.svg" style="width:560px;margin:46px 10px 0 34px"><div><div style="font-size:106px;font-weight:700;letter-spacing:-.035em;line-height:1">Joelinho</div><div style="font-size:35px;font-weight:500;line-height:1.35;margin-top:24px;color:#dbe4ff">Short lessons for the Spanish<br>people speak in Spain</div></div></div>'
    H='<body style="margin:0;background:#dfe3ea"><div style="display:flex;gap:26px;padding:26px">'+f'<img src="icon.svg" style="width:512px;border-radius:114px"><div style="display:grid;gap:20px"><img src="icon.svg" style="width:120px;border-radius:27px"><img src="icon.svg" style="width:60px;border-radius:14px"><img src="icon.svg" style="width:30px;border-radius:7px"></div><div style="width:300px;height:300px;border-radius:50%;background:{DARK};overflow:hidden"><img src="file://{R}logo-mark.svg" style="width:300px"></div></div>'
    open('c.html','w').write(H);open('cov.html','w').write(cov)
    with sync_playwright() as p:
        br=p.chromium.launch();g=br.new_page(viewport={'width':1080,'height':564});g.goto('file:///home/claude/logo2/c.html');g.wait_for_timeout(300);g.screenshot(path='c.png')
        g.set_viewport_size({'width':1200,'height':630});g.goto('file:///home/claude/logo2/cov.html');g.wait_for_timeout(500);g.screenshot(path=R+'cover.jpg',type='jpeg',quality=88)
