"""Checks the Arabic course against real dictionaries and real Lebanese and Moroccan sentences, and writes app/ar.js and app/dict-ar.js.
The lessons are Lebanese (lebanese.py). Each word has its formal version beside it, and there are eight Moroccan lessons (course.py).
Needs node, and a folder of sources (default /home/claude/ar/src) with:
  the npm packages @langle/ar and @langle/ar-en unpacked as x_langle-ar and x_langle-ar-en   (Arabic words from English Wiktionary, CC BY-SA 4.0)
  pyaramorph-0.2 unpacked in pa/                                                            (Buckwalter's Arabic dictionary: every possible reading of a word)
  the Darija Open Dataset as doda/                                                          (48,000 Moroccan sentences with English, CC BY-NC 4.0; used only to check)
and the Lebanese sources listed in lbsrc.py (default /home/claude/lb/src, or set LBSRC).
Run: python3 source/ar/make.py"""
import sys,os,re,json,glob,subprocess,collections,csv,io,contextlib,datetime
H=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,H);SRC=(sys.argv[1] if len(sys.argv)>1 else '/home/claude/ar/src')+'/';APP=H+'../app/'
import course as C,lebanese as B,marks,lbsrc as Q
sys.path.insert(0,SRC+'pa/pyaramorph-0.2')
with contextlib.redirect_stdout(io.StringIO()):
    import pyaramorph;BW=pyaramorph.Analyzer()
bad=[];note=[]
MARK=re.compile('[\u064b-\u065f\u0670\u0640]');strip=lambda s:MARK.sub('',s);PUN=re.compile(r'[.,!?،؛؟…:]')
def norm(s): # consonants and vowels only: no silent marks, no last short vowel, one way to write each long vowel
    s=PUN.sub('',s).replace('اِ','ا');s=re.sub('([\u064b-\u0650\u064f])\u0651','\u0651\\1',s);s=s.replace('\u0652','').replace('آ','أا').replace('ٱ','ا')
    s=re.sub('ا\u064b','\u064bا',s);s=re.sub('\u064e(?=[اىة\u0670])','',s);s=re.sub('\u0650(?=ي(?![\u064b-\u0651]))','',s);s=re.sub('\u064f(?=و(?![\u064b-\u0651]))','',s)
    s=re.sub('^إ\u0650?','إ',s);s=re.sub('^(ال|وال|بال)?ا[\u0650\u064f]',lambda m:(m[1] or '')+'ا',s);s=re.sub('(?<=ال)([تثدذرزسشصضطظلن])\u0651','\\1',s);s=re.sub('^(ال)\u0650','\\1',s)
    s=re.sub('[\u064e\u064f\u0650](?=(ك|ني|نا)[\u064e\u0650]?$)','',s)   # the vowel before “your” and “me” depends on the sentence
    return re.sub('[\u064e\u064f\u0650]$','',s)
# ---------- dictionary one: English Wiktionary, as packed by Langle
V=json.load(open(SRC+'x_langle-ar/package/vocalized.json'));E1={}
for f in sorted(glob.glob(SRC+'x_langle-ar-en/package/dict-*.json')):E1.update(json.load(open(f)))
def wik(w):
    b=strip(w);o=[b]
    if b.startswith('ال'):o.append(b[2:])
    for p in('بال','وال','و','ب','ل','ف','أ'):
        if b.startswith(p):o.append(b[len(p):])
    return o
# ---------- dictionary two: Buckwalter
_bw={}
def bw(w):
    b=strip(PUN.sub('',w))
    if b not in _bw:
        o=[]
        for r in BW.analyze_text(b):
            for x in r[1:]:
                m=re.search(r'solution: \((\S+) ',x);g=re.search(r'gloss: (.*)',x);p=re.search(r'pos: (.*)',x)
                if m:o.append((m[1].replace('{','ا'),g[1].replace('___','').strip(' +') if g else '',p[1] if p else ''))
        _bw[b]=o
    return _bw[b]
CLOSED={'كَمِ','مِنَ','هَلِ','بِكَمِ'}   # a helping vowel before al-
def vowels(w,at):
    w0=w;w=PUN.sub('',w)
    if not w or w in('وَ',):return
    n=norm(w);S=bw(w)
    if any(norm(x[0])==n for x in S):return
    if any(norm(x)==norm(re.sub('^ال','',w)) for b in wik(w) for x in (V.get(b,'') or '').split('، ')):return
    if w in C.OK2:return
    bad.append(('vowels',at,w,sorted({x[0] for x in S})[:6],[V.get(b) for b in wik(w) if V.get(b)][:2]))
STOP=set('a an the to of is be it i you my your not and or in on at for with by this that one person thing something who what are am was were me so as do does from he she we'.split())
key=lambda s:[w for w in re.findall(r"[a-z]+",re.sub(r'\(.*?\)','',s.lower())) if w not in STOP]
# ---------- Moroccan: every word must turn up in the Darija Open Dataset, or in the Peace Corps textbook or Omniglot list
SK=lambda s:re.sub('[ةه]$','ا',re.sub('[أإآ]','ا',strip(PUN.sub('',s))).replace('ى','ي').replace('ڭ','ك').replace('گ','ك'))
DS=collections.Counter();DL=collections.Counter();DR=[r for r in csv.DictReader(open(SRC+'doda/sentences/sentences.csv'))]
for r in DR:
    for w in re.findall('[\u0621-\u06ff]+',r['darija_ar'] or ''):DS[SK(w)]+=1
    for w in re.findall(r"[\w']+",(r['darija'] or '').lower()):DL[w]+=1
WL=set()
for f in glob.glob(SRC+'doda/s*ic categories/*.csv')+glob.glob(SRC+'doda/x-tra/*.csv'):
    for r in csv.DictReader(open(f)):
        for w in re.findall('[\u0621-\u06ff]+',r.get('darija_ar') or ''):WL.add(SK(w))
BOOK=set('''labas bikhir shnu smitek smiti men mnin mtsherrfin sbah msa bslama afak bla jmil smeh liya iyeh lla shwiya fhemt fhemtsh awed wash kat bezzaf bshhal shhal hada fin ma
ghali nqes taman akhir sbah wahed juj tlata rbaa khamsa setta sebaa tmenya tesud eshra hdash tnash teltash rbaatash khmestash settash sbaatash tmentash tsaatash eshrin makla atay qehwa hlib naanaa asir limun khobz lhem djaj hut ruz shlada bnin sehha lminu lhsab
qrib bid wqef hna taksi sghir kbir nemshi bghit bghina bghiti werqa kar tobis mahatta tran fuqash khlleq oxtil bit sbitar tbib frmasyan bulis mrid khassni deba dyal kuntur kheddem safi ghir wakha yum bareh'''.split())
lat=lambda s:re.sub(r'(.)\1+',r'\1',''.join(c for c in s.lower().replace('ʿ','').replace('ʾ','').replace('-','') if c.isalpha()).translate(str.maketrans('āīūḥṣḍṭẓ','aiuhsdtz')))
def moro(w):
    k=C.MO[w][0];s=SK(k);c=[s]
    for p in('ال','بال','لل','و','ب','كن','كت','كي'):
        if s.startswith(p) and p in('كن','كت','كي'):c+=['كا'+s[1:],'تا'+s[1:]]
        elif s.startswith(p):c+=[s[len(p):],SK('ل'+s[len(p):])]
    if s.endswith('ش'):c+=['ما'+s]
    c+=[s+'ا',re.sub('ا$','',s),s.replace('ة','ت')]
    n=max(DS[x] for x in c if x);
    return n,any(x in WL for x in c if len(x)>1),bool({lat(w),lat(w.split('-')[-1])}&{lat(x) for x in BOOK})
def mo(s,at): # Moroccan typed in our letters -> checks each word is on the list
    for w in s.replace('|',' ').split():
        k=re.sub(r'[،,.!?؟…]','',re.sub('^[cbmlyqnk]:','',w))
        if k and k not in C.MO:bad.append(('Moroccan word not on the list',at,k))
        elif k:USED[k]+=1
USED=collections.Counter()
# ---------- our spelling, worked out again by the app's own code
AO={'وَعَلَيْكُمُ':['wa-ʿalaykumu','wa-a-LAY-koo-moo'],'وَأَنْتَ':['wa-anta','wa-AN-tah'],'وَأَنْتِ':['wa-anti','wa-AN-tee'],'بِبُطْء':['bi-buṭʾ','bi-BOOT'],'بِجَانِبِ':['bi-jānibi','bi-JAA-ni-bee'],'جُويِل':['Joel','Joel'],'لَيْلَى':['Layla','LAY-lah'],'كَرِيم':['Karīm','ka-REEM'],
'كُرَة':['kurat','KOO-rat'],'فَاس':['Fās','faas'],'كَارْدِيف':['Kārdīf','KAAR-deef'],'لَوْ':['law','lao'],'مَرَّاكُش':['Marrākush','mar-RAA-koosh'],'بَرِيطَانِيَا':['Barīṭāniyā','ba-ree-TAA-ni-yah']}
def ars(list_):
    r=subprocess.run(['node','-e','const A=require(process.argv[1]);const q=JSON.parse(require("fs").readFileSync(0,"utf8"));console.log(JSON.stringify(q.l.map(t=>{const x=A.line(t,q.AO);return[A.join(x,"s"),A.join(x,"y")]})))',APP+'arabic.js'],input=json.dumps(dict(l=list_,AO=AO)),capture_output=True,text=True);assert r.returncode==0,r.stderr
    return json.loads(r.stdout)
ZW,ZL='\u2063','\u2064'
# ---------- Lebanese: the letters and our spelling have to line up, and every word has to turn up in real Lebanese or Levantine
LA={}
for k,v in B.LB.items():
    try:LA[k]=marks.mark(k,v[0])
    except AssertionError as e:bad.append(('letters and spelling don\'t match',k,v[0],str(e)))
dup=collections.Counter(LA.values());[bad.append(('two words, same letters and marks',k)) for k,v in LA.items() if dup[v]>1]
_say=json.loads(subprocess.run(['node','-e','const A=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0,"utf8")).map(s=>A.say(s,1))))',APP+'arabic.js'],input=json.dumps(list(LA)),capture_output=True,text=True,check=True).stdout)
LBT={k:[LA[k],B.LB[k][2] if len(B.LB[k])>2 else y,B.LB[k][1]] for k,y in zip(LA,_say)}
USEL=collections.Counter();TOKL=re.compile(r'^([cbmlyqnk]:)?(.*?)([،,.!?؟…]*)$')
def lbz(t,at=''): # Lebanese typed in our letters -> what the app stores
    o=[]
    for w in t.split():
        p=TOKL.match(w);k=p[2]
        if k and k not in LBT:bad.append(('Lebanese word not on the list',at,k));continue
        if k:USEL[k]+=1
        o.append((p[1] or '')+(ZL+LBT[k][0] if k else '')+p[3].translate(str.maketrans(',?','،؟')))
    return ' '.join(o)
lbzt=lambda t,at='':'|'.join(p[:2]+lbz(p[2:],at) for p in t.split('|'))
PREL=('عال','بال','لل','ال','و','ب','ع','ل')
def found(k): # how often, and which of the dictionaries know it
    a=Q.sk(LA[k]);c=[a]+[a[len(p):] for p in PREL if a.startswith(p) and len(a)>len(p)+1]
    c+=[x[:-1]+'ه' for x in c if x.endswith('ا')]
    n,l=max((Q.LEB[x],Q.LEV[x]) for x in c);return n,max(Q.LEV[x] for x in c),any(x in Q.PR for x in c),any(x in Q.MK for x in c),any(x in Q.VB for x in c)
def soft(x): # a word's sound with the small differences ironed out: long a leaning to e, short i and e, short u and o
    x=x.lower().replace('-','');x=re.sub('[āē]','A',x);x=re.sub('[ūō]','U',x);x=x.replace('ī','I');x=re.sub('[ie]','i',x);x=re.sub('[uo]','u',x);x=re.sub(r'(.)\1',r'\1',x);x=re.sub('[iI]$','i',x);x=re.sub('[uU]$','u',x);x=re.sub('[aA]$','a',x);return x.lstrip('ʾ')
IPA=[('d͡ʒ','j'),('(dʒ)','j'),('dʒ','j'),('tʃ','ch'),('ʃ','sh'),('ʒ','j'),('x','kh'),('ɣ','gh'),('ʕ','ʿ'),('ħ','ḥ'),('(q)','ʾ'),('q','ʾ'),('ɡ','ʾ'),('ʔ','ʾ'),('(k)','k'),('(dˤ)','ḍ'),('(ð)','z'),('dˤ','ḍ'),('tˤ','ṭ'),('sˤ','ṣ'),('zˤ','ẓ'),('ˤ',''),('ɾ','r'),('j','y'),('ɛ','e'),('ɪ','i'),('ʊ','u'),('ə','i'),('æ','a'),('ɑ','a'),('ɔ','o'),('aː','ā'),('eː','ē'),('iː','ī'),('oː','ō'),('uː','ū'),('ː',''),('ˑ','')]
def ipa(p):
    for a,b in IPA:p=p.replace(a,b)
    return re.sub('ay(?=[^aeiouāēīōūy])','ē',re.sub('aw(?=[^aeiouāēīōūw])','ō',p))
TRV=str.maketrans({'2':'ʾ','7':'ḥ','3':'ʿ','S':'ṣ','T':'ṭ','D':'ḍ','Z':'ẓ','á':'a','é':'e','í':'i','ó':'o','ú':'u','ã':'a','õ':'o'})
VS=collections.defaultdict(set)
for v in Q.VB.values():
    for a,t,_ in v:
        x,y=a.split(),t.split()
        if len(x)==len(y):[VS[Q.sk(p)].add(re.sub(r'[^\w]','',q.translate(TRV))) for p,q in zip(x,y)]
def sounds(k): # does any source say it the way we spell it?
    a=Q.sk(LA[k]);c=[(a,k)]+[(a[len(p):],re.sub('^(ʿ|b|l)?[ai]?(l|sh|.)-','',k)) for p in PREL if a.startswith(p) and '-' in k]
    S=[(ipa(q),l) for x,l in c for _,_,p in Q.PR.get(x,[]) for q in p.split(',')]+[(ipa(q.strip()),l) for x,l in c for _,p,_,_ in Q.MK.get(x,[]) for q in p.split(',')]+[(q,l) for x,l in c for q in VS.get(x,[])]
    return None if not S else any(soft(q)==soft(l) or soft(re.sub('^i?l','',q))==soft(re.sub('^.h?-','',l)) for q,l in S)
# ---------- the lessons
FO=lambda w:(w[4] if len(w)>4 else {}).get('fo','')
WORDS=[(l[0],(FO(w),'',w[1],w[2])) for l in B.L for w in l[3] if FO(w) and FO(w)!='=']+[('letters',w) for k in C.KA for w in k[2]]
LAT=ars([w[0] for _,w in WORDS]);show=lambda s:re.sub(r'[؟?!.]','',s).lower()
CK={};seen={}
GL={'م':''}
def meaning(es,en,g):
    toks=[PUN.sub('',t) for t in es.split()];want=set(key(en));best=None
    if len(toks)>1:
        gs=[];
        for t in toks:
            S=[x for x in bw(t) if norm(x[0])==norm(t)] or bw(t);gs.append(re.sub(r'\s*\+\s*',' + ',re.sub(r'\[.*?\]|<.*?>','',S[0][1])).strip(' +') if S else '')
        return ['p','','',0]
    t=toks[0];cand=[]
    for b in wik(t):
        for gl in [x[1] for x in E1.get(b,[])]:
            for a in re.split(r'[;,]',gl):cand.append((b,a.strip(),gl))
    for x in bw(t):
        if norm(x[0])==norm(t):
            for a in re.split(r'[;/+]',re.sub(r'\[.*?\]|<.*?>','',x[1])):cand.append((strip(t),a.strip(),a.strip()))
    plain=[re.sub(r'\s*\(.*?\)','',x).strip().lower() for x in en.split(',')]
    for b,a,gl in cand:
        k=set(key(a));hit=(3 if a.lower() in plain or re.sub('^(to|a|the) ','',a.lower()) in [re.sub('^(the|a|i) ','',p) for p in plain] else 0)+sum(1 for w in want if any(w==z or len(w)>3 and len(z)>3 and (w.startswith(z[:4]) or z.startswith(w[:4])) for z in k))
        if hit and (best is None or hit-len(a)*.01>best[0]):best=(hit-len(a)*.01,b,a)
    if not best:
        if (es in C.MEAN):return ['d',strip(t),C.MEAN[es],0]
        bad.append(('meaning',es,en,sorted({a for _,a,_ in cand})[:12]));return ['d',strip(t),'',0]
    return ['d',strip(best[1]),best[2][:80],0]
TOK=set()
for (at,w),(snd,say) in zip(WORDS,LAT):
    es,la,en,g=w[:4]
    if la and show(snd)!=show(la):bad.append(('our spelling',es,la,snd))
    mean=meaning(es,en,g)          # the formal version has to mean the same as the English on the card
    if at=='letters':seen[g+'~'+es]=1;CK[g+'~'+es]=mean
    for t in es.split():vowels(t,at)
for l in B.L:
    for w in l[3]:
        z=lbz(w[0],l[0]);k=w[2]+'~'+z
        if k in seen:bad.append(('twice',w[0]))
        seen[k]=1;t=[x.strip('?!.,،') for x in w[0].split()];e=[found(x) for x in t if x in LA];CK[k]=['l',min((x[0] for x in e),default=0),min((x[1] for x in e),default=0),int(all(any(x[2:]) for x in e))]
        o=w[4] if len(w)>4 else {}
        for p in (o.get('br') or '').split('|'):
            if p and not all(x in w[0].split() or x in [y.strip('?') for y in w[0].split()] for x in p.split('=')[0].split()):bad.append(('breakdown',w[0],p))
KNOW={strip(PUN.sub('',w[0])) for _,w in WORDS};SEN=[]
def sent(t,en,at):
    for p in t.split('|'):
        assert p[1]==':' and p[0] in 'cbmlyqn',p
        for w in p[2:].split():vowels(w,at)
    SEN.append((t,en))
for l in B.L:
    for x in l[4]:
        lbzt(x[0],l[0]);SEN.append((x[0],x[1]))
        for w in (x[2] if len(x)>2 else '').split():vowels(w,'formal: '+x[1])
for l in C.MA:
    for w in l[4]:mo(w[0],l[1])
    for t,e in l[5]:mo(t,l[1])
# ---------- the other screens
J=open(H+'extras.js').read()
r=subprocess.run(['node','-e','''const s=require('fs').readFileSync(process.argv[1],'utf8');const LB=JSON.parse(process.argv[2]),miss=[],L=t=>t.replace(/[^\\s|]+/g,w=>{const m=w.match(/^([cbmlyqnk]:)?(.*?)([\u060c,.!?\u061f\u2026]*)$/);if(!m[2]||/^_+$/.test(m[2]))return w;const k=LB[m[2]];if(!k){miss.push(m[2]);return w}return(m[1]||'')+'\u2064'+k[0]+m[3].replace(',','\u060c').replace('?','\u061f')});const J=new Function('L',s+';return ARX')(L);const o=[];
const T=(t,e,a)=>o.push([t[1]==':'&&t[0]!='M'?'t':'p',t,e,a]);
J.G.forEach(g=>T(g[3],g[4],'colours'));J.GR.forEach(g=>g[1].forEach(s=>T(s[0],s[1],'growing')));J.TK.forEach(t=>{if(Array.isArray(t))T(t[0],t[1],'chat');else{T(t.a,t.e,'chat');t.x.forEach(x=>T(x[0],x[1],'chat wrong'))}});
J.RL.forEach(r=>r[2].forEach(x=>T(x[1],x[0],'shortcuts')));J.RANK.forEach(r=>T(r[0],r[1],'rank'));J.SND.forEach(r=>/[ء-ي]/.test(r[0])&&T(r[0],r[1],'sounds'));
J.GMR.forEach(g=>{g.tb.forEach(x=>T(x[1],x[0],'grammar '+g.k));g.q.forEach(q=>{T(q[0].replace('___',q[2]),q[1],'grammar '+g.k);q[3].forEach(w=>T(w,'','wrong '+g.k))})});
J.SCN.forEach(s=>{if(s[3])T(s[3],s[4],'scene');s[5].forEach(x=>T(x[0],x[1],'scene'))});T(J.say.hi,'','say');T(J.say.yay,'','say');T(J.say.hey,'','say');T(J.say.dflt[0],'','say');
J.SG.forEach(x=>T(x[1],x[0],'signs'));J.FD.forEach(x=>(x[1].match(/[\u0621-\u065f\u0670]+(?: [\u0621-\u065f\u0670]+)*/g)||[]).filter((_,i,a)=>!0).forEach(t=>{if(!x[1].includes('\u2064'+t))T(t,'','changes')}));J.MR.forEach(g=>g[2].forEach(x=>{if(x[1])T(x[1],x[0],'phrases');if(x[2]&&x[2]!='=')T('M:'+x[2],x[0],'phrases')}));
for(let n=0;n<101;n++){o.push(['n',J.nw(n).join(' '),n,'numbers']);o.push(['n',J.nf(n).join(' '),n,'numbers']);T('M:'+J.nm(n),n,'numbers')}
J.P.forEach(p=>{const sl=p.s(),go=(k,x)=>{if(k==sl.length){const ops=sl.map((s,j)=>s[2][x[j]].slice(0,2)),r=p.f(ops,x);T(r.t.filter(a=>a[0]).map(a=>a[0]).join(' '),r.en.filter(Boolean).join(' '),'builder '+p.n);return}sl[k][2].forEach((_,j)=>go(k+1,[...x,j]))};go(0,[])});
J.SAMEM.forEach(s=>s.split(',').forEach(x=>T('M:'+x,'','same')));
J.SAME.forEach(s=>s.split(',').forEach(x=>T(x,'','same')));console.log(JSON.stringify({o,X:J.X,S:[],miss}))''',H+'extras.js',json.dumps(LBT)],capture_output=True,text=True);assert r.returncode==0,r.stderr
E=json.loads(r.stdout);[bad.append(('Lebanese word not on the list','extras.js',x)) for x in E['miss']];LAR={v[0]:k for k,v in LBT.items()};XK={strip(PUN.sub('',k)) for k in E['X']}
def explained(w):
    b=strip(PUN.sub('',w));return b in KNOW or b in XK or b.startswith('ال') and (b[2:] in KNOW or b[2:] in XK) or 'ال'+b in KNOW or any(b in k.split() for k in KNOW|XK)
OUT=collections.Counter()
for kind,t,en,at in E['o']:
    OUT[at.split(' ')[0]]+=1
    if t.startswith('M:'):mo(t[2:],at);continue
    body=' '.join(p[2:] for p in t.split('|')) if kind=='t' else t
    for w in body.split():
        if re.search('[\u0621-\u064a]',w):
            if ZL in w:
                k=LAR.get(re.sub(r'[،,.!?؟…]','',w.replace(ZL,'')));USEL[k]+=1
                if not k:bad.append(('Lebanese',at,w))
                continue
            vowels(w,at)
            if at.split(' ')[0] not in('numbers','rank','say','signs','phrases') and not explained(w):bad.append(('word without a meaning',at,w,t))
for s in E['S']:
    for w in s.split(','):
        if strip(PUN.sub('',w)) not in KNOW:bad.append(('SAME',w))
EV={k:moro(k) for k in C.MO}
weak=[(k,C.MO[k][0]) for k,(n,w,b) in EV.items() if USED[k] and not(n>=3 or w or b)]
for k,s in weak:(note if k in C.SEEN else bad).append(('Moroccan word not found in the sources',k,s,C.SEEN.get(k,'')))
idle=[k for k in LBT if not USEL[k]]
if idle:note.append(('on the Lebanese list but not used',*idle))
for k in LBT:
    n,v,p,mk,vb=found(k)
    if n+v<3 and not(p or mk or vb) and k not in B.OK:bad.append(('Lebanese word not found in the sources',k,B.LB[k][0]))
    elif sounds(k) is False and k not in B.SOUND:bad.append(('no source says it this way',k,B.LB[k][0],sorted({ipa(x[2]) for x in Q.PR.get(Q.sk(LA[k]),[])}|{ipa(x[1]) for x in Q.MK.get(Q.sk(LA[k]),[])}|VS.get(Q.sk(LA[k]),set()))[:6]))
for k in (*B.OK,*B.SOUND):
    if k not in LBT:bad.append(('explained but not on the list',k))
print('lessons',len(B.L),'Lebanese +',len(C.MA),'Moroccan; words',sum(len(l[3]) for l in B.L),'+',sum(len(l[4]) for l in C.MA),'; sentences',len(SEN),'; other lines',dict(OUT))
print('\n'.join('BAD  '+' | '.join(map(str,b)) for b in bad) or 'nothing wrong');print('\n'.join('note '+' | '.join(map(str,b)) for b in note))
if bad:sys.exit('nothing written')
if '--table' in sys.argv:
    for l in B.L:
        for w in l[3]:print(' | '.join([w[0],' '.join(LBT[x.strip('?')][1] for x in w[0].split()),w[1],FO(w)]))
    sys.exit()

# ---------- Moroccan text as the app stores it: an invisible mark on each word says it's Moroccan, so it gets its own sound and voice
def moz(t):
    o=[]
    for w in t.split():
        m=re.match('^([cbmlyqnk]:)?(.*?)([،,.!?؟…]*)$',w);o.append((m[1] or '')+ZW+C.MO[m[2]][0]+m[3].translate(str.maketrans(',?','،؟')))
    return ' '.join(o)
mozt=lambda t:'|'.join(p[:2]+moz(p[2:]) for p in t.split('|'))
b_=lambda s:strip(PUN.sub('',s)).replace(ZW,'').replace(ZL,'').strip()
# ---------- lessons in order: each Moroccan one follows the lesson it builds on, and the optional letters are spread between them
LS=[];UN=['First words','Café and food','Numbers and money','Finding your way','Getting by','About you','Everyday','Reading the letters','For Morocco']
for i,l in enumerate(B.L):
    W=[]
    for w in l[3]:
        o=w[4] if len(w)>4 else {};fo=o.get('fo');W.append([lbz(w[0]),w[1],w[2],w[3],'|'.join(lbz(p.split('=')[0])+'='+p.split('=')[1] for p in o['br'].split('|')) if o.get('br') else '',0,0 if not fo else 1 if fo=='=' else [fo,o.get('fon','')]])
    LS.append([400+i,l[0],l[1],l[2],0,W,[[lbzt(x[0]),*x[1:]] for x in l[4]],0])
    if i<len(C.KA):
        ls,d,ws=C.KA[i];cs=ls.split();LS.append([300+i,'Letters: '+' '.join(cs),d,7,1,[[c,C.KN[c][0],'k',C.KN[c][1],'',0,0] for c in cs]+[[w[0],w[2],w[3],w[4],'',0,0] for w in ws],[],0])
for j,mm in enumerate(C.MA):
    WM=[]
    for a,en,g,how in mm[4]:
        es=moz(a);assert g+'~'+es not in seen,es;seen[g+'~'+es]=1;WM.append([es,en,g,how,'',0,0]);n=[EV[x] for x in a.split()];CK[g+'~'+es]=['m',min(x[0] for x in n),int(all(x[2] for x in n)),0]
    LS.append([200+j,mm[1],mm[2],8,0,WM,[[mozt(t),e] for t,e in mm[5]],1])
# ---------- where else each word turns up, with Morocco's version where there is one
pos={l[0]:i for i,l in enumerate(LS)};POOL=[(pos[l[0]],x) for l in LS if not l[7] for x in l[6]];CX={}
kb=lambda s:re.sub('^ال(?=..)','',b_(s))
for l in LS:
    if l[7]:continue
    for w in l[5]:
        es,g=w[0],w[2]
        if g=='k' or ' ' in es:continue
        at=pos[l[0]];a=[(0 if p==at else 1+at-p if p<at else 100+p-at,x) for p,x in POOL if any(kb(t[2:])==kb(es) for t in x[0].split('|'))]
        if a:CX[g+'~'+es]=[x for _,x in sorted(a,key=lambda x:x[0])[:3]]
for l in LS:
    if not l[7]:continue
    for w in l[5]:
        a=[x for m in LS if m[7] and m[0]>=l[0]-99 for x in m[6] if any(b_(t[2:])==b_(w[0]) for t in x[0].split('|'))]
        if a:CX[w[2]+'~'+w[0]]=sorted(a,key=lambda x:x not in l[6])[:3]
# wrong answers for the little words: each is really wrong for the English shown
NR={'min':'ʿa maʿ bala','w':'min ʿa bala','bala':'maʿ ʿa min','maʿ':'bala min ʿa','ʿa':'min maʿ bala','b':'min ʿa bala','ḥadd':'min bala ʿa'}
ME={w[0]:w[1].split(', ')[0] for l in LS for w in l[5] if w[2]=='y'}
NR={'y~'+lbz(k):dict(es=[lbz(x) for x in v.split()],en=[ME[lbz(x)] for x in v.split()]) for k,v in NR.items()}
# ---------- what each Moroccan word means, for tapping on it
MX=dict(C.GLO)
for w in [w for l in C.S for w in l[3]]:
    o=w[5] if len(w)>5 else {};m=o.get('ma')
    if m and m!='=' and ' ' not in m:MX.setdefault(m,w[2])
for m in C.MA:
    for a,en,g,how in m[4]:
        if ' ' not in a:MX[a]=en
miss=[k for k in C.MO if k not in MX and USED[k]]
if miss:sys.exit('no meaning for: '+' '.join(miss))
SR={};UNSURE={lbz(k):v for k,v in B.UNSURE.items()}
for k in UNSURE:assert any(w[0]==k for l in LS for w in l[5]),k
import datetime
DAY=datetime.date.today();D_=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
body=J[J.index('const ARX='):].rstrip()
open(APP+'ar.js','w').write(f"""/* Arabic for Joelinho. Written by source/ar/make.py from course.py and extras.js, so change those, not this.
   Each Lebanese word was checked against real Lebanese, each formal one against two dictionaries, and each Moroccan one against real Moroccan sentences. */
const AR=(()=>{{
/* Lebanese words: in our letters -> [Arabic letters, how to say it, meaning]. L('…') turns a line typed in our letters into what the app stores. */
const LB={D_({k:v for k,v in LBT.items()})};
const L=t=>t.replace(/[^\\s|]+/g,w=>{{const m=w.match(/^([cbmlyqnk]:)?(.*?)([،,.!?؟…]*)$/),k=LB[m[2]];return k?(m[1]||'')+'\\u2064'+k[0]+m[3].replace(',','،').replace('?','؟'):w}});
{body}
return Object.assign(ARX,{{LB,L,
CKON:'{DAY.day} {DAY:%B %Y}',
UN:{D_(UN)},
/* lessons: key, title, line under it, unit, letters or not, words [arabic, english, job, how, how a phrase breaks down, level, formal Arabic: 1 the same, or [its word, a note]], sentences [tiles, english, in formal Arabic], 1 = all Moroccan */
LS:{D_(LS)},
CX:{D_(CX)},
NR:{D_(NR)},
/* l = Lebanese: how often it turns up in Lebanese and in wider Levantine text, and whether a dictionary has it. d = formal, in a dictionary. m = Moroccan: how many real sentences it's in, and whether it's in the Peace Corps textbook too */
CK:{D_(CK)},
SRC:{D_(SR)},
UNSURE:{D_(UNSURE)},
/* Moroccan words: in our letters -> [Arabic letters, how to say it, meaning] */
MO:{D_({k:[v[0],v[1],MX.get(k,'')] for k,v in C.MO.items() if USED[k]})},
/* general words that don't follow the sound rules */
AO:{D_(AO)}
}})}})();
""")
# ---------- the dictionary on the phone: everyday words from Wiktionary, and the forms they turn up in
FR={w:i for i,w in enumerate(json.load(open(SRC+'x_langle-ar/package/freq.json')))}
FL=lambda s:re.sub('[أإآٱ]','ا',s).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي').replace('ء','')
FR={FL(k):v for k,v in sorted(FR.items(),key=lambda x:-x[1])}
CRUDE=re.compile(r'genital|penis|vagina|sexual|whore|slut|fuck|shit|\bsex\b|bastard|bitch|ejacul|masturb|orgasm|erection|brothel|prostitut|rape|porn|breasts|damn|copulat|semen|sperm|buttock|testic|coitus|\bass\b|arse|pimp|anus|faggot|sodom',re.I)
rows=[]
for k,v in E1.items():
    r=FR.get(FL(k),9e9)
    if r>12000 or len(k)<2:continue
    gl=[x[1] for x in v if len(x)<3 and not CRUDE.search(x[1]) and not x[1].startswith('verbal noun')][:3]
    if gl:rows.append((r,k,(V.get(k) or k).split('، ')[0],' / '.join(re.sub(r'\s*\([^)]{25,}\)','',g).replace('|','/')[:90] for g in gl)))
rows.sort();LM={}
for f in sorted(glob.glob(SRC+'x_langle-ar/package/lemmas/dict-*.json')):LM.update(json.load(open(f)))
FORM=collections.defaultdict(list)
for f,l in LM.items():
    l=l[0] if isinstance(l,list) else l;f=FL(f)
    if FR.get(FL(l),9e9)<2600 and len(f)>1 and not f.startswith(('ال','وال')):FORM[FL(l)].append(f)
def pack(l,fs): # forms that begin with the word itself are kept as endings only
    return l+':'+' '.join(sorted({'+'+f[len(l):] if f.startswith(l) and f!=l else f for f in fs if f!=l}))
# Lebanese and Levantine: Maknuune's entries for words people really use, then other common words with no meaning beside them
LR=[];got=set()
for k,v in Q.MK.items():
    if Q.LEB[k]+Q.LEV[k]<3 or len(k)<2:continue
    for a,p,pos,g in v:
        g=[x for x in g if x and not CRUDE.search(x)][:3]
        if g:LR.append((-(Q.LEB[k]*4+Q.LEV[k]),a,' / '.join(x.replace('|','/')[:60] for x in g)));got.add(k)
LR.sort();MORE=sorted(k for k in (set(Q.LEB)|set(Q.LEV)) if k not in got and len(k)>1 and Q.LEB[k]*3+Q.LEV[k]>=9 and not re.match('^(.)\\1+$',k))
open(APP+'dict-ar.js','w').write('/* Formal Arabic words and their forms, from English Wiktionary (CC BY-SA 4.0), through the npm packages @langle/ar and @langle/ar-en. Levantine words with meanings are from Maknuune, by the CAMeL Lab at New York University Abu Dhabi (CC BY-SA 4.0). */\nwindow.DICL='+json.dumps('\n'.join('|'.join(x[1:]) for x in LR),ensure_ascii=False)+';\nwindow.DICW='+json.dumps(' '.join(MORE),ensure_ascii=False)+';\nwindow.DICA='+json.dumps('\n'.join('|'.join(r[1:]) for r in rows),ensure_ascii=False)+';\nwindow.DICF='+json.dumps('\n'.join(pack(l,f) for l,f in FORM.items()),ensure_ascii=False)+';\n')
print('written: ar.js',os.path.getsize(APP+'ar.js'),'dict-ar.js',os.path.getsize(APP+'dict-ar.js'),'with',len(rows),'words and',sum(map(len,FORM.values())),'forms')
