"""Checks the second half of the Spanish course and writes app/more.js. It writes nothing if a check fails.
The lessons are in course.txt and the grammar, conversations and hints in extras.js. The first half is in app/data.js, words.js, slang.js and grammar.js.
Sources (sh source/es/get-sources.sh): English Wiktionary's Spanish entries and every verb form, and real sentences from Tatoeba, all from github.com/doozan/spanish_data.
Run: python3 source/es/make.py [sources folder] [--table]"""
import sys,os,re,json,csv,collections,subprocess,unicodedata,pickle
import silabeador
H=os.path.dirname(os.path.abspath(__file__))+'/';APP=H+'../app/';A=[a for a in sys.argv[1:] if a[0]!='-'];SRC=(A[0] if A else '/home/claude/es')+'/'
CKON='2 January 2027';bad=[];note=[]
# ---------- sources
P=SRC+'parsed.pickle'
if os.path.exists(P):D,F,S,T=pickle.load(open(P,'rb'))
else:
    D={};cur=None
    for ln in open(SRC+'es-en.data',encoding='utf8'):
        ln=ln.rstrip('\n')
        if ln=='_____':cur=None;continue
        if cur is None:cur=ln;D.setdefault(cur,[]);continue
        s=ln.strip()
        if s.startswith('pos:'):D[cur].append({'pos':s[4:].strip(),'g':'','gl':[]})
        elif D[cur]:
            if s.startswith('g:'):D[cur][-1]['g']=s[2:].strip()
            elif s.startswith('gloss:'):D[cur][-1]['gl'].append(s[6:].strip())
    F={}
    for r in csv.reader(open(SRC+'es_allforms.csv',encoding='utf8')):
        if len(r)>=3:F.setdefault(r[0],[]).append((r[1],r[2]))
    S=[];T=[]
    for ln in open(SRC+'sentences.tsv',encoding='utf8'):
        p=ln.rstrip('\n').split('\t')
        if len(p)>4:S.append((p[1],p[0]));T.append(' '+' '.join(re.findall(r'[a-záéíóúüñ]+',p[1].lower()))+' ')
    pickle.dump((D,F,S,T),open(P,'wb'))
tok=lambda s:re.findall(r'[a-záéíóúüñ]+',s.lower());key=lambda s:' '.join(tok(s))
bare=lambda s:re.sub(r'\s+',' ',re.sub(r'[¿?¡!.,…]','',s)).strip().lower();core=lambda s:re.sub(r'^(el|la|los|las|un|una) ','',bare(s))
NAMES={'a','joel','pedro','ana','madrid','barcelona','españa','londres','gwyngo'}
uni=collections.Counter();bi=collections.Counter()
for t in T:
    w=t.split();uni.update(w);bi.update(zip(w,w[1:]))
ALL='\n'.join(T);count=lambda k:ALL.count(' '+k+' ')
KD=collections.defaultdict(list)
for h in D:
    if h:KD[key(h)].append(h)
VERB=re.compile(r'^(.+?(?:[aeiíáé]r|ndo|[aeiáéí]))(me|te|se|nos|l[aeo]s?|(?:me|te|se|nos)l[aeo]s?)$')
flat=lambda s:unicodedata.normalize('NFC',re.sub('[\u0300\u0301]','',unicodedata.normalize('NFD',s)))
def roots(w):
    r={w} if w in D else set();r|={l for l,p in [(l,p) for p,l in F.get(w,[])]}
    for v in list(r):
        for e in D.get(v,[]):
            for g in e['gl']:
                m=re.match(r'(?:inflection|[a-z/ -]*?form|plural|feminine[a-z ]*|first[^"]*|second[^"]*|third[^"]*) of "([^"]+)"',g)
                if m:r.add(m[1])
    if not r:
        m=VERB.match(w)
        if m:
            for b in (flat(m[1]),m[1]):
                if b in D:r.add(b)
                r|={l for p,l in F.get(b,[])}
    return r
known=lambda w:w in NAMES or bool(roots(w))
# ---------- how to say it, in rough English, loud part in capitals
V='aeiouáéíóúü'
def sayw(w):
    if w in('y',):return'ee'
    s=silabeador.Syllabification(w);sy=list(s.syllables);st=s.stress if s.stress<0 else s.stress-len(sy);o=[]
    for i,x in enumerate(sy):
        n=sy[i+1] if i+1<len(sy) else '';x=flat(x) if 'ñ' not in x else unicodedata.normalize('NFC',re.sub('\u0301','',unicodedata.normalize('NFD',x)))
        m=re.match(r'^(ch|ll|rr|qu|gu(?=[ei])|[^aeiouü]*?)([aeiouüy]+)([^aeiouü]*)$',x) if x!='y' else None
        if not m:o.append(x);continue
        c,v,e=m.groups()
        if x[0]=='y' and len(x)>1 and x[1] in 'aeiou':c='y';v=v[1:]
        if c.endswith('q') and v[0]=='u':c=c[:-1]+'k';v=v[1:]
        if c.endswith('g') and v[:2] in('ue','ui'):v=v[1:]
        elif c.endswith('g') and v[0] in'ei':c=c[:-1]+'H'
        if c=='qu':c='k'
        if c=='gu':c='g'
        if c.endswith('c') and v[0] in'ei':c=c[:-1]+'th'
        elif c[:1]=='c' and c!='ch':c='k'+c[1:]
        c={'ll':'y','ñ':'ny','j':'h','h':'','z':'th','v':'b','rr':'r'}.get(c,c)
        c=c.lower()
        v=v.replace('ü','u');W={'ia':'ya','ie':'ye','io':'yo','iu':'yoo','ua':'wa','ue':'we','uo':'wo','ui':'wee','ai':'eye','ei':'ay','oi':'oy','au':'ow','eu':'eh-oo','ay':'eye','ey':'ay','oy':'oy','uy':'wee','y':'ee','a':'a','e':'e','i':'ee','o':'o','u':'oo'}.get(v,v)
        if W[-1]=='e' and W!='ee' and W!='eye' and W!='wee':W=W[:-1]+('air' if e.startswith('r') else 'eh' if not e else 'e')
        if W.endswith('air') and e.startswith('r'):e=e[1:]
        e=e.replace('z','th').replace('c','k').replace('j','h')
        t=c+W+e
        if t=='a' and i-len(sy)==st and len(sy)>1:t='ah'
        if W=='oy' and c=='':t='oy'
        o.append(t.upper() if i-len(sy)==st and len(sy)>1 else t)
    return'-'.join(o)
def say(es):return' '.join(sayw(w) for w in tok(re.sub('^(el|la|los|las) (?!que )','',es)))   # the guide leaves out “the”
# ---------- the lessons
UN=[];LS=[]
for ln in open(H+'course.txt',encoding='utf8'):
    ln=ln.rstrip('\n')
    if not ln or ln[0]=='#':continue
    if ln.startswith('U '):UN.append(ln[2:]);continue
    if ln.startswith('L '):t,d=ln[2:].split(' | ');LS.append(dict(k=300+len(LS),t=t,d=d,u=len(UN)-1,w=[],o=[],x=[]));continue
    if ln[:2] in('> ','+ '):
        a,b=ln[2:].split(' = ');LS[-1]['o' if ln[0]=='>' else 'x'].append([a,b]);continue
    p=ln.split(' | ');p=[x.strip() for x in p]+['']*4
    if p[3]=='|':p[3]=''
    LS[-1]['w'].append(dict(es=p[0],en=p[1],g=p[2].strip(' |'),how=re.sub(r'^\||\|$','',p[3]).strip(),br=p[4]))
OLD=json.loads(subprocess.run(['node','-e',r'''const fs=require('fs'),d=process.argv[1];const o=new Function(['data.js','words.js','slang.js','patterns.js','grammar.js'].map(f=>fs.readFileSync(d+f,'utf8')).join('\n')+';return{B,NEW,ATOMS,SL,X,UN,CLUE,GMR,GR}')();const W=[];
for(const g in o.B)for(const c in o.B[g])for(const w of o.B[g][c])W.push([w[0],w[1],g]);o.NEW.forEach(n=>n.w.forEach(a=>W.push([a[0],a[1],a[2],a[3]])));o.SL.forEach(n=>n.w.forEach(a=>W.push([a[0],a[1],a[2],a[3]])));o.ATOMS.forEach(a=>W.push([a[0],a[1],a[2],a[3]]));o.UN.forEach(u=>u[1].forEach(l=>l.w.forEach(w=>{const k=W.find(x=>x[0]==w[0]);if(k)k[3]=w[1]})));
console.log(JSON.stringify({W,X:o.X,k:o.GMR.map(g=>g.k),CLUE:o.CLUE}))''',APP],capture_output=True,text=True,check=True).stdout)
X=json.loads(subprocess.run(['node','-e',"const s=require('fs').readFileSync(process.argv[1],'utf8');console.log(JSON.stringify(new Function(s+';return ESX')()))",H+'extras.js'],capture_output=True,text=True,check=True).stdout)
OLDES={w[0] for w in OLD['W']};NEW=[w for l in LS for w in l['w'] if not w.update(l=l)]
ids=collections.Counter([w[2]+'~'+w[0] for w in OLD['W']]+[w['g']+'~'+w['es'] for w in NEW]);[bad.append(('the same entry twice',k)) for k,n in ids.items() if n>1]
cores=collections.defaultdict(list)
for w in OLD['W']:cores[core(w[0])].append('old '+w[2]+'~'+w[0]+' = '+w[1])
for w in NEW:cores[core(w['es'])].append(w['g']+'~'+w['es']+' = '+w['en'])
for k,v in cores.items():
    if len(v)>1 and any(not x.startswith('old') for x in v):note.append(('same Spanish twice',k,*v))
ENT={bare(w[0]) for w in OLD['W']}|{core(w[0]) for w in OLD['W']}|{bare(w['es']) for w in NEW}|{core(w['es']) for w in NEW};XX={**OLD['X'],**X['X']}
BY={**{core(w[0]):w[1] for w in OLD['W']},**{core(w['es']):w['en'] for w in NEW}}
def piece(p,at):
    b=bare(p)
    if b in ENT or b in XX:return
    m=re.match(r'(un|una) (.+)$',b);w=m and BY.get(m[2])
    if w and w.startswith('the '):w=w.split(', ')[0][4:];X['X'][b]=XX[b]=('an ' if w[0] in 'aeiou' else 'a ')+w
    else:bad.append(('a tile with no meaning',at,p))
def words(t,at):
    for w in tok(t):
        if not known(w):bad.append(('not in the dictionary',at,w))
STOP=set('the a an to of not it is i you he she and or be that in for can with on as one what they we do has have so by at me my s m ll ve re t'.split())
nm=lambda s:{re.sub(r'(ing|ed|es|s|ly|e)$','',x) for x in re.findall(r'[a-z]+',re.sub(r'\(.*?\)|\[.*?\]','',s.lower())) if x not in STOP}
ART={'el':'m','un':'m','los':'m','la':'f','una':'f','las':'f'};BADG=re.compile(r'obsolete|vulgar|archaic|letter:|dated')
# Looked at by hand: the English is right even though the dictionary puts it another way.
SEEN={}
exec(open(H+'seen.py',encoding='utf8').read())
CK={};used=set()
HEAD={'hay':'haber','fui':'ir','fue':'ser','era':'ser','vi':'ver','había':'haber','abuelos':'abuelo','podría':'poder','podrías':'poder','zapatos':'zapato'}
def dic(es,en,g0='x'):
    k=key(es);c=core(es);best=None;kind='p'
    hs=KD.get(k,[])+([] if k==c else KD.get(key(c),[]))
    for h in [HEAD[c]] if c in HEAD else hs+([r for r in roots(c) if r in D] if ' ' not in c else []):
        for e in D[h]:
            if g0=='b' and ' ' not in c and e['pos'][:1]!='v' or g0 in'mc' and ' ' not in c and e['pos'][:1]=='v':continue
            for i,g in enumerate(e['gl'][:16]):
                if BADG.search(g):continue
                c2=re.sub(r'\s+',' ',re.sub(r'\s*\[.*?\]|\((?:[^()]{30,})\)','',g)).strip(' .;');s=len(nm(c2)&nm(en))*10-i-len(c2)/40
                if re.match(r'(inflection|plural|feminine|first|second|third|alternative|verb form)',c2):s-=8
                if best is None or s>best[0]:best=(s,h,c2)
    if hs:kind='d'
    elif ' ' not in c and best:kind='f'
    return kind,best
for w in NEW:
    es,en,at=w['es'],w['en'],w['l']['t'];words(es,at);words(re.sub(r'=.*?(\||$)',' ',w['br']),at)
    w['say']=say(es if w['g'] in'mc' else ' '+es);kind,b=dic(es,en,w['g']);hit=b and nm(b[2])&nm(en)
    if kind!='p' and not hit and es not in SEEN:bad.append(('the dictionary says something else',es,en,b and b[1:]))
    if kind=='p' and es not in SEEN:
        n=count(key(es))
        if not n:bad.append(('a phrase nobody was found saying',es))
    if es in SEEN:used.add(es)
    CK[w['g']+'~'+es if es in OLDES else es]=[kind,b[1] if b else '',b[2][:120] if b else '',count(key(es))]
    m=re.match(r'(el|la|los|las|un|una) (\S+)$',es)
    if m and m[2]!='azúcar' and w['g'] in'mc':
        gs=[e['g'] for r in {m[2]}|roots(m[2]) for e in D.get(r,[]) if e['pos'].startswith('n') and e['g']]
        if not any(ART[m[1]] in g for g in gs):bad.append(('el or la',es,gs))
    for p in filter(None,w['br'].split('|')):
        if '=' not in p or not all(t in tok(es) for t in tok(p.split('=')[0])):bad.append(('breakdown',es,p))
    if w['br'] and [t for p in w['br'].split('|') for t in tok(p.split('=')[0])]!=tok(es):note.append(('the breakdown leaves something out',es,w['br']))
    if len(w['how'].split())>24:note.append(('long note',es,len(w['how'].split())))
# ---------- sentences
parts=lambda t:[(p[0],p[2:]) for p in t.split('|')];plain=lambda t:' '.join(p[2:] for p in t.split('|'))
SEN=[(l,a,e) for l in LS for a,e in l['o']+l['x']]+[(None,a,e) for g in X['GR'] for a,e in g[1]];rare=[]
for l,a,e in SEN:
    at=plain(a)
    for g,p in parts(a):
        if g not in'cbmlyqn':bad.append(('tile letter',at,g))
        piece(p,at)
    words(at,at)
    w=tok(at)
    for x,y in zip(w,w[1:]):
        if not bi[x,y] and not {x,y}&NAMES:rare.append((x+' '+y,at))
    if at.count('¿')!=at.count('?') or not re.search(r'[.?!]$',at):bad.append(('punctuation',at))
CX={}
def art(a): # the article gets a tile of its own, so the gap is only the word
    return'|'.join(re.sub(r'^(\w):([¿¡]?(?:el|la|los|las|un|una)) (.+)$',r'\1:\2|\1:\3',p,flags=re.I) for p in a.split('|'))
for w in NEW:
    c=core(w['es']);o=[]
    for l,a,e in SEN:
        t=art(a) if re.match(r'(el|la|los|las|un|una) ',w['es']) else a
        if any(bare(p)==c for _,p in parts(t)) and [t,e] not in o:o.append([t,e])
    if not o:bad.append(('never used in a sentence',w['es']))
    for t,e in o:[piece(p,e) for _,p in parts(t)]
    CX[w['g']+'~'+w['es']]=o[:6]
# ---------- other right orders: a time or a “how often” at the front can go to the end, and the other way round
MOVE=re.compile(r'^(hoy|ayer|anoche|mañana|el (lunes|martes|miércoles|jueves|viernes|sábado|domingo)|los (martes|jueves|domingos)|la semana pasada|la semana que viene|el año pasado|todos los días|normalmente|a las? .+|mañana por la tarde|de pequeño|al principio|al final|hasta ahora|de repente)$')
ALT={k:list(v) for k,v in X['ALT'].items()};have={bare(plain(a)) for l in LS for a,e in l['o']}
for k in ALT:
    if k not in have:bad.append(('ALT for a sentence that isn\'t there',k))
    for v in ALT[k]:
        if sorted(tok(v))!=sorted(tok(k)):bad.append(('ALT with other words',k,v)) if k!='ya he visto la peli' else 0
ALT['ya he visto la peli']=['he visto ya la peli']
for l in LS:
    for a,e in l['o']:
        p=[bare(x) for _,x in parts(a)];k=' '.join(p)
        if '?' in a:continue
        v=[]
        if MOVE.match(p[0]) and len(p)>2:v.append(p[1:]+p[:1])
        if MOVE.match(p[-1]) and len(p)>2:v.append(p[-1:]+p[:-1])
        for x in v:
            x=' '.join(x)
            if x not in ALT.setdefault(k,[]):ALT[k].append(x)
ALT={k:v for k,v in ALT.items() if v}
# ---------- everything else
for k in {**X['CLUE']}:
    if k not in ENT:bad.append(('a hint for nothing',k))
for g in X['SAME']:
    for k in g.split(','):
        if re.sub(r'[¿?]','',k) not in ENT and k not in XX:bad.append(('SAME for nothing',k))
WRONG=set('hablido comado veído hacido'.split())
for t in X['GMR']:
    if t['k'] in OLD['k']:bad.append(('grammar key used already',t['k']))
    for q,e,a,w,y in t['q']:
        if q.count('___')!=1:bad.append(('gap',q))
        words(q.replace('___',a),q);[bad.append(('wrong answer isn\'t a word',q,x)) for x in w for z in tok(x) if not known(z) and z not in WRONG]
        if a in w or len(set(w))!=2:bad.append(('answers',q))
        s=tok(q.replace('___',a))
        for x,z in zip(s,s[1:]):
            if not bi[x,z] and not {x,z}&NAMES:rare.append((x+' '+z,q))
    for e,x in t['tb']:words(re.sub('<.*?>','',x),t['t'])
for s in X['SCN']:
    words(s[3],s[1]);[words(x[0],s[1]) for x in s[5]]
    for z in [s[3]]+[x[0] for x in s[5]]:
        u=tok(z)
        for x,y in zip(u,u[1:]):
            if not bi[x,y] and not {x,y}&NAMES:rare.append((x+' '+y,z))
for r in X['RANK']:words(r[1],'titles')
for k in SEEN:
    if k not in used:bad.append(('explained but not used',k))
if '--table' in sys.argv:
    for l in LS:
        print('##',l['k'],l['t'])
        for w in l['w']:print('  ',w['g'],w['es'],'|',w['en'],'|',w['say'],'|',*(CK.get(w['g']+'~'+w['es']) or CK[w['es']]))
# our guides against the ones written by hand for the first half
mine=[(w[0],w[3],say(w[0])) for w in OLD['W'] if len(w)>3 and w[3]];ok=sum(a.lower()==b.lower() for _,a,b in mine);loud=[(e,a,b) for e,a,b in mine if [x.isupper() for x in re.split('[- ]',a)]!=[x.isupper() for x in re.split('[- ]',b)]]
print('say-it guides that match the hand-written ones:',ok,'of',len(mine),'| loud part differs:',len(loud))
if '--say' in sys.argv:[print('  ',x) for x in mine if x[1].lower()!=x[2].lower()][:80]
print('lessons',len(LS),'words',len(NEW),'sentences',len(SEN),'grammar questions',sum(len(t['q']) for t in X['GMR']))
seenr=set()
for r,s in rare:
    if r not in seenr:seenr.add(r);note.append(('words never seen side by side',r,'in: '+s))
for x in note:print('note',*x,sep=' | ')
for x in bad:print('BAD',*x,sep=' | ')
if bad:sys.exit('nothing written')
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
W_=lambda w:[w['es'],w['en'],w['g'],w['say'],w['how'],w['br']]
out="/* The second half of the Spanish course. Written by source/es/make.py: change source/es/course.txt and extras.js, not this.\n   LS: [key, title, line, unit, words [Spanish, English, job, how to say it, how to use it, breakdown], sentences]. CK: what each was checked against, as in checked.js. */\nconst MORE={CKON:"+J(CKON)+",UN:"+J(UN)+",\nLS:[\n"+',\n'.join(J([l['k'],l['t'],l['d'],l['u'],[W_(w) for w in l['w']],l['o']]) for l in LS)+"],\nCX:{\n"+',\n'.join(J(k)+':'+J(v) for k,v in CX.items())+"},\nCK:"+J(CK)+",\nX:"+J(X['X'])+",\nCLUE:"+J(X['CLUE'])+",\nSAME:"+J([[re.sub(r'[¿?]','',y) for y in s.split(',')] for s in X['SAME']])+",\nALT:"+J(ALT)+",\nGMR:"+J(X['GMR'])+",\nGR:"+J(X['GR'])+",\nSCN:"+J(X['SCN'])+",\nRANK:"+J(X['RANK'])+"};\n"
open(APP+'more.js','w',encoding='utf8').write(out);print('written more.js',len(out.encode()))
