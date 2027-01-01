"""Checks the Welsh course and writes app/cy.js and app/dict-cy.js. Nothing is written if anything is wrong.
Needs node, and a folder of sources (default /home/claude/cy/src), which get-sources.sh fetches:
  CyTag               Cardiff University's word list, made from Eurfa, with what each word means and its gender (GPL 3)
  apertium-cym-eng    a second Welsh and English dictionary (GPL 2)
  cv                  118,000 Welsh sentences people wrote for Common Voice (CC0), to count how often a word is really used
Run: python3 source/cy/make.py [sources folder] [--table]"""
import sys,os,re,json,subprocess,collections,datetime
H=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,H);A=[a for a in sys.argv[1:] if a[0]!='-'];SRC=(A[0] if A else '/home/claude/cy/src')+'/';APP=H+'../app/'
import course as C,check as K
low=K.low;X=K.Lex(SRC);bad=[];note=[]
def node(js,inp=''):
    r=subprocess.run(['node','-e',js,APP+'welsh.js',H+'extras.js'],input=inp,capture_output=True,text=True);assert r.returncode==0,r.stderr;return json.loads(r.stdout)
# ---------- every line of Welsh in the app
LV=[C.S,C.T,C.U];WORDS=[(l,w,v) for v in(0,1,2) for l in LV[v] for w in l[3]];HEAD={}
for l,w,v in WORDS:
    i=w[2]+'~'+w[0]
    if i in HEAD:bad.append(('twice',i))
    HEAD[i]=(l,w,v)
LOW={}
for _,w,v in WORDS:LOW.setdefault(low(w[0]),w)
J=node('''const C=require(process.argv[1]),s=['extras.js','extras3.js'].map(f=>require('fs').readFileSync(process.argv[2].replace('extras.js',f),'utf8')).join(';'),X=new Function('CYS',s+';return CYX')(C),o=[],T=(t,e,a,v)=>o.push({t:/^[cbmlyqn]:/.test(t)?1:0,s:t,e,a,v});
X.G.forEach(g=>T(g[3],g[4],'colours',0));X.SND.forEach(r=>T(r[0],'','sounds',0));X.RL.forEach(r=>r[2].forEach(x=>T(x[1],x[0],'shortcuts',0)));X.RANK.forEach(r=>T(r[0],r[1],'rank',0));
X.NS.forEach(g=>g[2].forEach(x=>{T(x[1],x[0],'south',0);T(x[2],x[0],'north',0)}));for(let n=0;n<101;n++)T(X.nw(n).join(' '),String(n),'numbers',0);
T(X.say.hi,X.say.hie,'say',0);T(X.say.yay,'','say',0);T(X.say.hey,'','say',0);T(X.say.dflt[0],X.say.dflt[1],'say',0);
X.lv.forEach((L,v)=>{L.GR.forEach(g=>g[1].forEach(s=>T(s[0],s[1],'growing',v)));L.TKS.forEach(k=>k.t.forEach(t=>{if(Array.isArray(t))T(t[0],t[1],'chat',v);else{T(t.a,t.e,'chat',v);t.x.forEach(x=>T(x[0],x[1],'chatwrong',v))}}));
L.GMR.forEach(g=>{g.tb.forEach(x=>T(x[1],x[0],'grammar table',v));g.q.forEach(q=>T(q[0].replace('___',q[2]).replace(/ '/g,"'"),q[1],'grammar',v))});
L.SCN.forEach(s=>{if(s[3])T(s[3],s[4],'scene',v);s[5].forEach(x=>T(x[0],x[1],'scene',v))});
L.P.forEach(p=>{const go=(x,k)=>{const sl=p.s(x);if(k==sl.length){const r=p.f(sl.map((s,j)=>s[2][x[j]].slice(0,2)),x),t=r.t.filter(a=>a[0]).map(a=>a[0]).join(' ');T(t+(r.q?'?':'.'),(z=>z[0].toUpperCase()+z.slice(1))(r.en.filter(Boolean).join(' '))+(r.q?'?':'.'),'builder '+p.n,v);return}sl[k][2].forEach((_,j)=>{const y=[...x];y[k]=j;go(y,k+1)})};go([...p.d],0)})});
X.TEN.V.forEach((_,i)=>X.TEN.T.forEach((_,j)=>{for(let p=0;p<X.TEN.P;p++){const r=X.TEN.make(i,j,p);T(r.x,r.en,'tense',2);if(r.x.split('|').map(a=>a.slice(2)).join(' ')!=r.es)throw Error('pieces '+r.es)}}));
const N=[];X.G.forEach(g=>N.push(g[2]));X.RL.forEach(r=>N.push(r[0],r[1]));X.SND.forEach(r=>N.push(r[2]));X.NS.forEach(g=>{N.push(g[1]);g[2].forEach(x=>N.push(x[3]))});X.lv.forEach(L=>{L.GMR.forEach(g=>{N.push(g.t,g.d,...g.r);g.q.forEach(q=>N.push(q[4]))});L.TKS.forEach(k=>k.t.forEach(t=>t.x&&t.x.forEach(x=>N.push(x[2]))));L.P.forEach(p=>{const src=p.f.toString();for(const m of src.matchAll(/'((?:[^'\\\\]|\\\\.)*)'/g))if(/ /.test(m[1])&&/\\./.test(m[1]))N.push(m[1].replace(/\\\\'/g,"'"))})});
console.log(JSON.stringify({o,X:X.X,SAME:X.SAME,CLUE:X.CLUE,N,num:X.num}))''')
XK={low(k):v for k,v in J['X'].items()}
# ---------- spelling and first-letter changes, in every line
def why(p,w):return (p,w) in C.WHY or ('*',w) in C.WHY
def look(t,at):
    for b in K.check(X,t,C.NAMES,C.OK):
        w=b[1];p=b[2][7:-1] if len(b)>2 else ''
        if not why(p,w):bad.append((at,t,*b))
plain=lambda s:' '.join(p[2:] for p in s.split('|'))
SENT=[];HARD=[]
for v in(0,1,2):
    for s in C.MORE[v]:look(plain(s[0]),'more');SENT.append((v,None,s))
    for l in LV[v]:
        for w in l[3]:
            look(w[0],'word')
            n=w[4].get('no')
            if n:look(n if isinstance(n,str) else n[0],'north')
            for p in (w[4].get('br') or '').split('|'):
                if p and low(p.split('=')[0]) not in low(w[0]):bad.append(('breakdown',w[0],p))
        for s in l[4]:
            assert all(p[1]==':' and p[0] in 'cbmlyqn' for p in s[0].split('|')),s
            look(plain(s[0]),'sentence');SENT.append((v,l,s))
            if len(s)>2:look(s[2],'north')
        for q,e,a,h,wr,y in (l[5] if len(l)>5 else []):
            assert q.count('___')==1 and len(wr)==2 and len({a,*wr})==3,q
            f=lambda z:q.replace('___',z);look(f(a),'things to get right');HARD.append((f(a),e,a))
            for z in wr:
                if not any(not why(b[2][7:-1] if len(b)>2 else '',b[1]) for b in K.check(X,f(z),C.NAMES,C.OK)):HARD.append((f(z),'',z))
OUT=collections.Counter()
for o in J['o']:
    OUT[o['a'].split(' ')[0]]+=1
    for part in re.split(r'[,/] ',o['s']) if o['a']=='grammar table' else [o['s']]:look(plain(part) if o['t'] else part,o['a'])
# ---------- which lesson word a tile is, when its first letter has changed or a little word has joined on
def undo(w):return [w]+[b for b,k in [(b+w[len(a):],k) for k,T in(('s',K.SOFT),('n',K.NASAL),('a',K.BREATH)) for a,b in T if w.startswith(a) and not(len(a)==1 and w[:2] in K.DI)]]+['g'+w]+([w[1:]] if w[:1]=='h' else [])
def base(t,S):
    t=low(t);c=[t]
    for e in(' di',' hi',' i'):
        if t.endswith(e) and t.startswith(('dy ','ei ','fy ')):c.append(t[:-len(e)])
    for p in('yn ','y ','yr ','fy ','ei ','dy ','wedi '):
        c+=[x[len(p):] for x in list(c) if x.startswith(p)]
    for e in("'n","'r","'ch"):
        c+=[x[:-len(e)] for x in list(c) if x.endswith(e)]
    for x in c:
        for u in undo(x):
            if u in S and len(u)>1:return u
    return None
MU={};KIND={}
def tile(p,at):
    t=low(p[2:])
    if t in LOW or t in MU:return
    b=base(t,LOW) or (None if t not in XK else t) or base(t,XK)
    if b==t:return
    if b is None:bad.append(('tile with no meaning',at,p));return
    MU[t]=b
for v,l,s in SENT:
    for p in s[0].split('|'):tile(p,plain(s[0]))
for o in J['o']:
    if o['t']:
        for p in o['s'].split('|'):tile(p,o['s'])
# ---------- the meaning of each single word, in two dictionaries
import xml.etree.ElementTree as ET
AP=collections.defaultdict(set)
for m in re.finditer(r'<e[^>]*>.*?<l>(.*?)</l>\s*<r>(.*?)</r>',open(SRC+'apertium-cym-eng/apertium-cym-eng.cym-eng.dix',encoding='utf8').read(),re.S):
    f=lambda z:re.sub('<[^>]+>','',z.replace('<b/>',' ')).strip();AP[f(m[1]).lower()].add(f(m[2]))
STOP=set('a an the to of be is am are i it you my your in on at for with and or do one s that this'.split())
stem=lambda w:re.sub(r'(ing|ed|es|s|ly|ty)$','',w)
ws=lambda s:{stem(w) for w in re.findall('[a-z]+',s.lower()) if w not in STOP} or {stem(w) for w in re.findall('[a-z]+',s.lower())}
REAL=[low(x) for f in sorted(os.listdir(SRC+'cv/server/data/cy')) for x in open(SRC+'cv/server/data/cy/'+f,encoding='utf8')]
CNT=collections.Counter(w for x in REAL for w in set(re.findall(r"[a-zâêîôûŵŷäëïöáéíóú'-]+",x)));BLOB='\n'+'\n'.join(' '+x+' ' for x in REAL)+'\n'
def forms(w):return {w,*[K_ for K_ in mutall(w)]}
def mutall(w):
    o=set()
    for T in(K.SOFT,K.NASAL,K.BREATH):
        for a,b in T:
            if w.startswith(b) and not(len(b)==1 and w[:2] in K.DI):o.add(a+w[len(b):])
    if w.startswith('g') and not w.startswith('ng'):o.add(w[1:])
    return o
def count(t):
    t=low(t)
    return sum(CNT[f] for f in forms(t)) if ' ' not in t else sum(BLOB.count(' '+f+' ') for f in forms(t))
CK={};one=lambda w:not re.search(r"[ …?]",w[0])
for l,w,v in WORDS:
    es,en,g=w[:3];i=g+'~'+es;n=count(es);t=low(es)
    if not one(w) or es in C.BITS:CK[i]=['p','','',n];continue
    c=[(lm,gl) for lm,gl,_,_ in X.L.get(t,[]) if gl]+[(t,x) for x in AP.get(t,())]
    for lm,_,_,_ in X.L.get(t,[]):c+=[(lm,x) for x in AP.get(lm.lower(),())]
    want=ws(re.sub(r'\(.*?\)','',en));hit=[(len(want&ws(gl)),-len(gl),lm,gl) for lm,gl in c if want&ws(gl)]
    two=bool(AP.get(t) or any(AP.get(x[0].lower()) for x in X.L.get(t,[])))
    if hit:b=max(hit);CK[i]=['d',b[2],b[3],n]
    elif es in C.MEAN:CK[i]=['d',es,C.MEAN[es],n]
    else:
        bad.append(('meaning',es,en,sorted({x for _,x in c})[:8]))
    if not two and es not in C.WIKT:note.append(('only in one dictionary',es,en,n))
    if n<3:note.append(('rare in real sentences',es,en,n))
    # masculine or feminine
    if g in 'mc' and X.L.get(t):
        gd=X.gender(t);f=w[4].get('f')
        if es in C.GENDER:gd={C.GENDER[es]}
        if gd=={'f'} and not f and not any(x[3].endswith('ll') for x in X.L[t] if x[2]=='E'):bad.append(('feminine, but not marked',es))
        if f and 'f' not in gd:bad.append(('marked feminine, but the dictionary says masculine',es,gd))
for k in C.MEAN:
    if not any(low(w[0])==low(k) or k in w[0] for _,w,_ in WORDS):note.append(('MEAN not used',k))
SAME=[]
for s in J['SAME']:
    k=[low(x) for x in s.split(',')];h=[x for x in k if x in LOW]
    if len(h)>1:SAME.append(h)
for k in C.UNSURE:
    if low(k) not in LOW:bad.append(('UNSURE',k))
# two words with the same English must never be offered together
en=collections.defaultdict(list)
for _,w,v in WORDS:
    for e in re.split(', ',w[1].lower()):en[re.sub(r'\(.*?\)','',e).strip()].append(w[0])
# ---------- Welsh inside the English notes: which bits to show as Welsh
NOTES=[w[3] for _,w,_ in WORDS]+[(w[4]['no'][1]) for _,w,_ in WORDS if isinstance(w[4].get('no'),tuple)]+list(C.UNSURE.values())+[x[5] for L in LV for l in L if len(l)>5 for x in l[5]]+J['N']
VOC={t for _,w,_ in WORDS for t in low(w[0]).split()}|{t for k in XK for t in k.split()}|{t for k in MU for t in k.split()}|{t for o in J['o'] for t in low(plain(o['s']) if o['t'] else o['s']).split()}|{t for s in J['X'] for t in low(s).split()}
ENG=set('a i am at as do to pan car help mam tad bore bar hen mor call tell fan dim pen mas gem rugby hi e o no on of in it is be by he me we us she the and or but for not you your his her with from that this an are was has had can will one two four six ten nine five three ar y te fe ben man cell mail haul sail gain main pain rain faint saint ham hat hand hard had talk tall ball gall fall far war dog cat mor nos bach ti fi ni di na a\'r er os nes'.split())
SURE=set("yn yr y ar i'r o'r dw mae ydy yw nos fi ti fe na er os nes bach te mor bore haul pen dim fan tad mam i o e dau deg naw un yw'ch cofia".split());NOT=set("i'm problem go dad pan does well hen cwm".split())
runs=collections.Counter()
W_=re.compile(r"[A-Za-zâêîôûŵŷäëïöáéíóúÂÊÎÔÛŴŶ][\wâêîôûŵŷáéíóú’'-]*[\wâêîôûŵŷáéíóú]|[A-Za-zâôŷ]|'(?:da|ma|na)\b|…|[.,!?:;“”()]|\d+")
def strong(t):l=t.lower().replace('’',"'");return l in VOC and l not in ENG or l in SURE
NEWW=set()
def spans(s):
    s=s.replace('*','');T=[(m[0],m.start(),m.end()) for m in W_.finditer(s)];o=[];i=0
    while i<len(T):
        t=T[i][0]
        if strong(t) or (t.lower().replace('’',"'") not in ENG and re.search('[âêîôûŵŷ]',t)):
            j=i
            while True:
                k=j+1
                if k<len(T) and s[T[j][2]:T[k][1]]==' ' and (strong(T[k][0]) or T[k][0].lower() in VOC and T[k][0].lower() not in('a','i','to','is','am','at','as','do','no','on','of','or','he','the','and','that','for','call','you','her','his','with')):j=k;continue
                if k+1<len(T) and s[T[j][2]:T[k][1]]==' ' and T[k][0].lower() in VOC and T[k][0]!='.' and s[T[k][2]:T[k+1][1]]==' ' and strong(T[k+1][0]) and T[k][0].lower() in('a','i','am','at','ti','fi','di','e','o','pan','car','help'):j=k+1;continue
                if k<len(T) and s[T[j][2]:T[k][1]]==' ' and T[k][0] in('i','ti','fi','di','ni','e','o','a') and T[k][0] in VOC and T[k][0]!='a':j=k;continue
                break
            b=i-1 if i and T[i-1][0]=='pan' and s[T[i-1][2]:T[i][1]]==' ' else i
            o.append((T[b][1],T[j][2]));i=j+1
        else:i+=1
    return o
FR={}
for s in NOTES:
    assert '*' not in s,s
    quo=[m.span() for m in re.finditer('“[^”]*”',s)]   # curly quotes only ever hold English
    FR[s]=[(a,b) for a,b in spans(s) if not(s[a:b]=='I' or s[a:b]=='un' and s[b:b+1]=='-' or any(x<=a<y for x,y in quo) or s[a:b].lower() in NOT or s[a:b] in('bod does','does braf','enw chi','i does'))]
    for a,b in FR[s]:runs[s[a:b]]+=1
# A bit that could also be an English word is marked with stars in the note itself. The rest are found by the app from this list.
AMB={k for k in runs if len(k)<5 or k.lower() in ENG or k.lower() in('problem','help','radio','menu','problem?','cofia')}
while True:
    NW=sorted(set(runs)-AMB,key=lambda x:(-len(x),x));RX=re.compile(r"(^|[^\w’'])("+'|'.join(map(re.escape,NW))+r")(?!\w)");n=len(AMB);STAR={}
    for s,fr in FR.items():
        o='';at_=0
        for a,b in fr:
            o+=s[at_:a]+('*'+s[a:b]+'*' if s[a:b] in AMB else s[a:b]);at_=b
        o+=s[at_:];STAR[s]=o
        got=[]
        for i,x in enumerate(o.split('*')):
            got+=[x] if i%2 else [m[2] for m in RX.finditer(x)]
        if got!=[s[a:b] for a,b in fr]:AMB|={x for x in got if x not in [s[a:b] for a,b in fr]}|{s[a:b] for a,b in fr if s[a:b] not in got}|({s[a:b] for a,b in fr} if sorted(got)==sorted(s[a:b] for a,b in fr) else set())
    if len(AMB)==n:break
star=lambda t:STAR.get(t,t)
# ---------- what goes in the app
def rows(v):
    o=[]
    for k,l in enumerate(LV[v]):
        hx=[[q,e,a,h,wr,star(y)] for q,e,a,h,wr,y in (l[5] if len(l)>5 else [])]
        ws_=[[w[0],w[1],w[2],star(w[3]),w[4].get('br',''),0,([w[4]['no'],''] if isinstance(w[4].get('no'),str) else [w[4]['no'][0],star(w[4]['no'][1])]) if w[4].get('no') else 0,1 if w[4].get('f') else 0] for w in l[3]]
        o.append([k+100*v,l[0],l[1],l[2],0,ws_,[list(s) for s in l[4]],0]+([0,hx] if hx else []))
    return o
LS=[rows(0),rows(1),rows(2)]
# where else each word turns up, closest lessons first
def key(t):
    t=low(t);return t if t in LOW else MU.get(t,t)
CX=[{},{},{}]
for v in(0,1,2):
    pool=[(pos,x) for pos,l in enumerate(LV[v]) for x in l[4]]+[(150,x) for x in C.MORE[v]]
    for V in range(v+1):
        pool2=pool if V==v else [(pos,x) for pos,l in enumerate(LV[V]) for x in l[4]]+[(150,x) for x in C.MORE[V]]+[(199,x) for _,x in pool]
        for pos,l in enumerate(LV[V]):
            for w in l[3]:
                if not one(w):continue
                a=[(0 if p==pos else 1+pos-p if p<pos else 100+p-pos,x) for p,x in pool2 if any(key(t[2:])==low(w[0]) for t in x[0].split('|'))]
                if a:CX[v][w[2]+'~'+w[0]]=[list(x) for _,x in sorted(a,key=lambda q:q[0])[:3]]
                elif v==V:note.append(('never used in a sentence',w[0]))
NRW={'yn':'i gyda heb','a':'heb i ar','heb':'gyda a i','gyda':'heb i ar','i':'yn ar heb','ar':'i heb gyda'}
ME={low(w[0]):w[1].split(', ')[0] for _,w,_ in WORDS}
NR={'y~'+k:dict(es=x.split(),en=[ME[y] for y in x.split()]) for k,x in NRW.items()}
for k in NR:assert k in HEAD,k
WK=[('Wiktionary','https://en.wiktionary.org/wiki/')]
SRCS={w[0]:[['Wiktionary','https://en.wiktionary.org/wiki/'+{'shwmae':"shw'mae","dw i'n moyn":'moyn',"sa i'n":'sa'}.get(w[0],w[0]).replace(' ','_')+'#Welsh','Marked as southern Welsh in']] for _,w,_ in WORDS if w[0] in C.SOUTH.split(' ') or w[0] in("dw i'n moyn","mae'n ddrwg gyda fi",'pen tost',"sa i'n")}
for k,v in C.C3.GPC.items():SRCS[k]=[['Geiriadur Prifysgol Cymru','https://geiriadur.ac.uk/gpc/gpc.html?'+v,'Given as spoken in the south in']]
print('lessons',len(C.S),'+',len(C.T),'+',len(C.U),'; words and phrases',len(WORDS),'; sentences',len(SENT),'; other lines',dict(OUT),'; changed tiles',len(MU))
print('\n'.join('BAD  '+' | '.join(map(str,b)) for b in bad) or 'nothing wrong')
if '--notes' in sys.argv:print('\n'.join('note '+' | '.join(map(str,b)) for b in note));print('WELSH IN NOTES:\n'+'\n'.join(re.sub(RX,r'\1*\2*',x) if '*' not in x else '*'.join(y if i%2 else re.sub(RX,r'\1*\2*',y) for i,y in enumerate(x.split('*'))) for x in STAR.values()))
if '--hard' in sys.argv:print('\n'.join('hard '+' | '.join(x) for x in HARD))
if '--mu' in sys.argv:print(' ¦ '.join(f'{a} > {b}' for a,b in MU.items()))
if '--table' in sys.argv:
    for l,w,v in WORDS:print(l[0],'|',*w[:3],'|',CK.get(w[2]+'~'+w[0]))
if bad and '--force' not in sys.argv:sys.exit(1)
DAY=datetime.date.today();D_=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
body=open(H+'extras.js',encoding='utf8').read();body=body[body.index('const CYX='):].rstrip()+'\n'+open(H+'extras3.js',encoding='utf8').read().rstrip();jsq=lambda t:t.replace('\\','\\\\').replace("'","\\'")
for a,b in sorted(STAR.items(),key=lambda x:-len(x[0])):
    if a!=b and a in J['N']:
        if "'"+jsq(a)+"'" not in body:bad.append(('note not found in extras.js',a));continue
        body=body.replace("'"+jsq(a)+"'","'"+jsq(b)+"'")
def caps(t): # words that keep their capital in the middle of a sentence
    t=re.sub(r'\|[a-z]:|^[a-z]:',' ',t).strip()
    return{m[1] for m in re.finditer(r"([^\W\d_][^\s.,!?'’]*)",t) if m[1][0].isupper() and m.start() and not re.search(r'[.!?…]["”]?\s*$',t[:m.start()])}
CAP=sorted(set(C.NAMES)|{p for _,w,_ in WORDS for p in caps(w[0])}|{p for o in J['o'] if o['t'] for p in caps(o['s'])}|{p for _,_,s in SENT for p in caps(s[0])})
SAY={}
open(APP+'cy.js','w',encoding='utf8').write(f"""/* Welsh for Joelinho. Written by source/cy/make.py from course.py and extras.js, so change those, not this.
   Every word was looked up in two dictionaries, and every first-letter change was checked against the word before it. */
const CY=(()=>{{
{body}
return Object.assign(CYX,{{
CKON:'{DAY.day} {DAY:%B %Y}',
UNS:{D_([C.UN,C.UT,C.UU])},
/* lessons, from zero, for someone who can chat, and for someone who wants a challenge: key, title, line under it, unit, -, words [welsh, english, job, how, how a phrase breaks down, -, what the north says and a note, 1 = feminine], sentences [tiles, english, in the north], -, -, things to get right [line, english, the gap, the word it comes from, two wrong ones, why] */
LSS:{D_(LS)},
CXS:{D_(CX)},
NR:{D_(NR)},
/* d = found in a dictionary (the word, what it says, how many real sentences it's in), p = phrase */
CK:{D_(CK)},
SRC:{D_(SRCS)},
UNSURE:{D_({k:star(v) for k,v in C.UNSURE.items()})},
/* words that always keep their capital */
CAP:{D_(CAP)},
SAME:{D_(SAME)},
MORE:{D_([[list(x) for x in m] for m in C.MORE])},
/* tiles whose first letter has changed, or with a little word joined on, and the lesson word behind them */
MU:{D_(MU)},
/* the Welsh that turns up inside English notes */
NW:{D_(NW)}
}})}})();
""")
# ---------- the dictionary on the phone
CRUDE=re.compile(r'genital|penis|vagina|sexual|whore|slut|fuck|shit|\\bsex\\b|bastard|bitch|ejacul|masturb|orgasm|erection|brothel|prostitut|\\brape|porn|breasts|copulat|semen|sperm|buttock|testic|\\barse|anus|sodom',re.I)
D=collections.OrderedDict();F=collections.defaultdict(set)
for w,a in X.L.items():
    if not re.fullmatch(r"[a-zâêîôûŵŷäëïöüáéíóúẃ'-]{2,}",w):continue
    for lm,gl,b,r in a:
        L=lm.lower()
        if not gl or CRUDE.search(gl) or b in('Atd','Gw'):continue
        if L==w:D.setdefault(w,[]).append(gl+(' (f)' if r=='Ebu' else ' (m)' if r=='Egu' else ''))
        elif re.fullmatch(r"[a-zâêîôûŵŷäëïöüáéíóúẃ'-]{2,}",L):F[w].add(L)
for w,a in AP.items():
    if w in D:D[w]+=[x for x in sorted(a) if x not in [y.split(' (')[0] for y in D[w]] and not CRUDE.search(x)][:2]
for w in C.MEAN:
    if ' ' not in w:D.setdefault(w,[C.MEAN[w]])
keep={w for w in D if count(w)>0 or w in LOW}|{w for w in D if len(w)>3 and CNT[w]>0}
rows_=[f'{w}|{" / ".join(list(dict.fromkeys(D[w]))[:4])}' for w in D if w in keep or AP.get(w)]
inD={r.split('|')[0] for r in rows_}
LM=collections.defaultdict(list)
for w,ls in F.items():
    if w in inD:continue
    for L in ls:
        if L in inD and CNT[w]+sum(CNT[m] for m in mutall(w))>0 or L in LOW and L in inD:LM[L].append(w);break
open(APP+'dict-cy.js','w',encoding='utf8').write('/* Everyday Welsh words, what they mean, and the other forms they turn up in. From the CorCenCC lexicon (Cardiff University, made from Kevin Donnelly\'s Eurfa) and Apertium. Free software under the GNU General Public License, version 3: https://www.gnu.org/licenses/gpl-3.0.html. Made by source/cy/make.py. */\nwindow.DICY='+json.dumps('\n'.join(rows_),ensure_ascii=False)+';\nwindow.DIFY='+json.dumps('\n'.join(l+':'+' '.join(sorted(f)) for l,f in LM.items()),ensure_ascii=False)+';\n')
print('written: cy.js',os.path.getsize(APP+'cy.js'),'dict-cy.js',os.path.getsize(APP+'dict-cy.js'),'with',len(rows_),'words and',sum(map(len,LM.values())),'forms')
