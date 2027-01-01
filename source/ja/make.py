"""Checks the Japanese course against real dictionaries and writes app/ja.js, app/kana.js and app/dict-ja.js.
Needs: pip install jamdict jamdict-data fugashi unidic-lite sudachipy sudachidict-small, and a folder of sources (default /home/claude/ja/src) with
kanjivg, small_parallel_enja and the npm packages @langle/ja and @langle/ja-en unpacked as x_*.   Run: python3 source/ja/make.py"""
import sys,os,re,json,sqlite3,glob,subprocess,collections
H=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,H);SRC=(sys.argv[1] if len(sys.argv)>1 else '/home/claude/ja/src')+'/';APP=H+'../app/'
import course as C,jamdict_data,fugashi,unidic_lite
from sudachipy import Dictionary
db=sqlite3.connect(jamdict_data.JAMDICT_DB_PATH);tg=fugashi.Tagger();sd=Dictionary(dict='small').tokenizer()
bad=[];note=[]
hira=lambda s:''.join(chr(ord(c)-96) if 'ァ'<=c<='ヶ' else c for c in s)
strip=lambda s:re.sub(r'[\s。、？！…「」?!,.]','',s)
bare=lambda s:re.sub(r'[。、？！…?!]','',s).strip()
def sp(s):
    a,b=(s.split('/')+[None])[:2];return a,b
# ---------- dictionary one: JMdict (edition in jamdict). Dictionary two: JMdict of December 2026, as packed by Langle.
def jm(read,kan=None):
    q='select distinct k.idseq from Kana k '+('join Kanji j on j.idseq=k.idseq and j.text=? ' if kan else '')+'where k.text=?';ids=[r[0] for r in db.execute(q,((kan,) if kan else ())+(read,))]
    out=[]
    for i in ids:
        g=[[x[0] for x in db.execute("select text from SenseGloss where sid=? and lang='eng'",(s,))] for (s,) in db.execute('select ID from Sense where idseq=? order by ID',(i,))]
        pos=[x[0] for (s,) in db.execute('select ID from Sense where idseq=? order by ID',(i,)) for x in db.execute('select text from pos where sid=?',(s,))]
        pri=[x[0] for x in db.execute('select p.text from KNP p join Kana k on k.ID=p.kid where k.idseq=? and k.text=?',(i,read))]
        kj=[x[0] for x in db.execute('select text from Kanji where idseq=?',(i,))];out.append(dict(id=i,g=[x for x in g if x],pos=pos,pri=pri,kj=kj,kana=[x[0] for x in db.execute('select text from Kana where idseq=?',(i,))]))
    return out
L2={};
for f in sorted(glob.glob(SRC+'x_langle-ja-2026*/package/entries/dict-*.json')):L2.update(json.load(open(f)))
EN2={}
for f in sorted(glob.glob(SRC+'x_langle-ja-en*/package/dict-*.json')):EN2.update(json.load(open(f)))
RD=collections.defaultdict(set)
for k,v in L2.items():
    for x in v:
        if isinstance(x,list) and x and all(isinstance(y,str) for y in x) and any(re.match(r'^[ぁ-んァ-ヶー]+$',y) for y in x):
            for y in x:RD[y].add(k)
def two(read,kan):return (kan in L2 and any(read==r for x in L2[kan] if isinstance(x,list) for r in x)) or read in L2 or bool(RD.get(read))
COR=''.join(re.sub(r'\s','',l)+'\n' for l in open(SRC+'small_parallel_enja/train.ja'))
cnt=lambda s:COR.count(s)
STOP=set('a an the to of is be it i you my your not and or in on at for with by this that one person thing something who what are am was were me so as'.split())
def key(s):return [w for w in re.findall(r"[a-z]+",re.sub(r'\(.*?\)','',s.lower())) if w not in STOP]
# ---------- verb endings, worked out from the dictionary form
def forms(le,pos):
    p=' '.join(pos);i=None
    if le in('する','くる'):st={'する':'し','くる':'き'}[le]
    elif 'Ichidan' in p:st=le[:-1]
    elif 'Godan' in p:st=le[:-1]+dict(zip('うくぐすつぬぶむる','いきぎしちにびみり'))[le[-1]]
    else:return {}
    return {st+e:e for e in('ます','ません','ました','ませんでした','ましょう','たい')}
WORDS=[];TN={};KF=collections.defaultdict(set);CK={};SEN=[]
def tn(k,n):
    if n and bare(k)!=bare(n) and len(bare(k))>1:   # に the number must never turn に the little word into 二
        k,n=bare(k),bare(n)
        if TN.get(k,n)!=n:bad.append(('two spellings',k,TN[k],n))
        TN[k]=n
EV={'あれ':'that','か':'is it?','が':'indicates sentence subject (occasionally object)','います':'to be (of animate objects)','だいすき':'like very much','ね':'right?','いちばん':''}
BASE={'ate':'eat','drank':'drink','came':'come','went':'go','saw':'see'}
def check_word(w,l):
    es,nat=sp(w[0]);en=w[1];g=w[2];o=w[4] if len(w)>4 else {};nat=o.get('nat') or nat;n=nat or es.replace(' ','')
    if ' ' in es or '？' in es:
        r=reading(n)
        if r!=hira(strip(es)):bad.append(('phrase reading',es,n,r))
        CK[g+'~'+es]=['p','','',cnt(strip(n))];return
    if es=='でした':CK[g+'~'+es]=['d','です','be; is',cnt(n)];return   # the past of です, taught in Irodori A1 lesson 17
    le=o.get('le');e=[];lem=le or es
    if le and g=='b':
        c=[x for x in jm(le) if es in forms(le,x['pos'])];kan=nat and re.sub(r'[ぁ-ん]+$','',nat)
        e=[x for x in c if not kan or any(k.startswith(kan) for k in x['kj'])]
        if not e:bad.append(('verb form',es,le));return
    else:
        e=jm(lem,nat if nat and not le else None) or jm(lem)
        if not e:bad.append(('not in JMdict',es,nat));return
        if nat and not le and not any(nat in x['kj'] for x in e):bad.append(('spelling not in JMdict',es,nat))
    if not two(lem,nat or lem) and not (le and two(le,le)):note.append(('not in dictionary two',es))
    want=[BASE.get(x,x) for x in key(en)];best=None;plainm=[re.sub(r'\s*\(.*?\)','',x).strip() for x in en.split(',')]
    for x in sorted(e,key=lambda x:-len(x['pri'])):
        for s in x['g']:
            for gl in s:
                k=key(gl);hit=(2 if re.sub(r'\s*\(.*?\)','',gl).strip() in plainm or any(BASE.get(m,m)==gl.replace('to ','') for m in plainm) else 0)+sum(1 for a in want if any(a==b or len(a)>3 and (b.startswith(a[:4]) or a.startswith(b[:4]) and len(b)>3) for b in k))
                if hit and (best is None or hit-len(k)*.05>best[0]):best=(hit-len(k)*.05,gl,x)
    if g=='y' or es in('です','でした','いただきます','ごちそうさまでした','よろしく'):best=best or (0,e[0]['g'][0][0],e[0])
    if not best:bad.append(('meaning',es,en,[s[0] for x in e for s in x['g']][:8]));best=(0,e[0]['g'][0][0],e[0])
    if es in EV:
        h=[x for x in e if EV[es] in [y for z in x['g'] for y in z]];assert h,es;best=(1,EV[es],h[0])
    CK[g+'~'+es]=['d',(nat if not le and nat else '') or lem,best[1],cnt(n)]
    KF[es]|={k for k in best[2]['kj'] if not le} if len(es)>1 else set()
# A tagger picks one reading when a spelling has several. Each pair here is (its pick, ours, the spelling), and ours must be in the dictionary.
VAR=[('わたくし','わたし','私'),('にっぽん','にほん','日本'),('ようひ','ようび','曜日'),('あす','あした','明日'),('よんつ','よっつ','四つ'),('なんどき','なんじ','何時'),('こんえき','いまえき','今'),('なんがたべたい','なにがたべたい','何'),('なんをしました','なにをしました','何'),('こんにちかぞく','きょうかぞく','今日')]
for a,b,k in VAR:
    b0={'いまえき':'いま','なにがたべたい':'なに','なにをしました':'なに','きょうかぞく':'きょう'}.get(b,b)
    assert jm(b0,k),(b,k)
def reading(n):
    r=raw(n)
    for a,b,_ in VAR:r=r.replace(a,b)
    return r
def raw(n):
    r=''
    for m in tg(strip(n)):
        k=m.feature.kana;r+=hira(k) if k and k!='*' else hira(m.surface)
    return r
# the tagger's own slips, each looked at by hand: the reading in the dictionary is the one used here
FIX={}
def check_sent(tiles,en,at):
    k='';n=''
    for p in tiles.split('|'):
        assert p[1]==':' and p[0] in 'cbmlyqn',p
        a,b=sp(p[2:]);k+=a;n+=b or a.replace(' ','');tn(a,b)
    r=reading(n);h=hira(strip(k))
    if r!=h and FIX.get(strip(n))!=h:
        r2=hira(''.join(m.reading_form() for m in sd.tokenize(strip(n))))
        if r2!=h:bad.append(('reading',at,k,n,r,r2))
    SEN.append((clean(tiles),en,n,cnt(strip(n))))
clean=lambda t:'|'.join(p.split('/')[0] for p in t.split('|'))
LS=[];seen={}
for i,l in enumerate(C.S):
    t,d,u,ws,o=l[:5];ex=l[5] if len(l)>5 else []
    for s,e in o+ex:check_sent(s,e,t)
    W=[]
    for w in ws:
        es,nat=sp(w[0]);op=w[4] if len(w)>4 else {};nat=op.get('nat') or nat or op.get('sp');es=es.strip()
        if w[2]+'~'+es in seen:bad.append(('twice',es));
        seen[w[2]+'~'+es]=1;tn(es,nat);check_word((es+('/'+nat if nat else ''),)+tuple(w[1:]),l);W.append([es,w[1],w[2],w[3],op.get('br',''),op.get('lv',0),(nat if nat and nat!=es.replace(' ','') else '')])
    LS.append(dict(k=i,t=t,d=d,u=u,w=W,o=[[clean(s),e] for s,e in o],ex=[[clean(s),e] for s,e in ex]))
# ---------- letters
have='';KL=[]
for i,(kind,ls,ws) in enumerate(C.KA):
    ls=list(ls)
    for c in ls:
        if c not in C.KN:bad.append(('no note for letter',c))
    have+=''.join(ls)+('っゃゅょ' if i>=12 else '')+('ガギグゲゴザジズゼゾダデドバビブベボパピプペポッャュョァィェォ' if i>=18 else '')
    W=[[c,C.KN[c][0],'k',C.KN[c][1],'',0,''] for c in ls]
    for w in ws:
        es,nat=sp(w[0]);miss=[c for c in es if c not in have]
        if miss:bad.append(('letter not taught yet',es,miss))
        if w[2]+'~'+es in seen:bad.append(('twice',es))
        seen[w[2]+'~'+es]=1;h=C.WH[es];tn(es,nat);check_word((w[0],w[1],w[2],h),None);W.append([es,w[1],w[2],h,'',0,nat or ''])
    first=''.join(x for x in ls)
    LS.append(dict(k=300+i,t='Letters: '+(' '.join(ls) if len(ls)<7 else ' '.join(ls[:4])+'…'),d=(f'{kind}: '+', '.join(C.KN[c][0] for c in ls if c!='ー')) if i not in(9,10,11,12,22) else {9:'Two small marks: k becomes g',10:'Two small marks: s becomes z, t becomes d',11:'Marks and a circle: h becomes b or p',12:'Small letters that join on',22:'Small letters for foreign words'}[i],kn=1 if kind==C.H else 2,w=W,o=[],ex=[]))
# one speaking lesson, one set of letters, until the letters run out
sp_=LS[:len(C.S)];ka=LS[len(C.S):];order=[]
for i,l in enumerate(sp_):
    order.append(l)
    if i<len(ka):ka[i]['u']=len(C.UN);order.append(ka[i])
LS=order
# ---------- the other screens
J=open(H+'extras.js').read()
r=subprocess.run(['node','-e','''const s=require('fs').readFileSync(process.argv[1],'utf8');const J=new Function(s+';return JAX')();const o=[];
const T=(t,e,a)=>o.push(['t',t,e,a]),P=(t,e,a)=>o.push(['p',t,e,a]);
J.G.forEach(g=>T(g[3],g[4],'colours'));J.GR.forEach(g=>g[1].forEach(s=>T(s[0],s[1],'growing')));J.TK.forEach(t=>{if(Array.isArray(t))T(t[0],t[1],'chat');else{T(t.a,t.e,'chat');t.x.forEach(x=>P(x[0],x[1],'chat wrong'))}});
J.RL.forEach(r=>r[2].forEach(x=>P(x[1],x[0],'shortcuts: '+r[0])));J.SW.forEach(s=>{T(s[1],s[0],'polite');T(s[2],s[0],'casual')});J.RANK.forEach(r=>P(r[0],r[1],'rank'));
J.GMR.forEach(g=>{g.tb.forEach(x=>P(x[1],x[0],'grammar '+g.k));g.q.forEach(q=>P(q[0].replace('___',q[2]),q[1],'grammar '+g.k));});
J.SCN.forEach(s=>{if(s[3])P(s[3],s[4],'scene');s[5].forEach(x=>P(x[0],x[1],'scene'))});P(J.say.hi,'','say');P(J.say.yay,'','say');P(J.say.dflt[0],'','say');
for(let n=0;n<101;n++)o.push(['n',J.nw(n).join(''),n,'numbers']);
J.P.forEach((p,i)=>{const sl=p.s(),go=(k,x)=>{if(k==sl.length){const ops=sl.map((s,j)=>s[2][x[j]].slice(0,2)),r=p.f(ops,x);const t=r.t.filter(a=>a[0]);o.push(['b',t.map(a=>a[0]).join(' ')+(r.q?'':'。'),r.en.filter(Boolean).join(' '),'builder '+p.n]);return}sl[k][2].forEach((_,j)=>go(k+1,[...x,j]))};go(0,[])});
console.log(JSON.stringify({o,X:J.X,TN:J.TN}))''',H+'extras.js'],capture_output=True,text=True);assert r.returncode==0,r.stderr
E=json.loads(r.stdout)
for k,v in E['TN'].items():tn(k,v)
KNOW={bare(w[0]) for l in LS for w in l['w']};PART=set('は を か に が から の と で も ね です でした'.split())
def natural(t):
    out=''
    toks=t.split(' ');i=0
    while i<len(toks):
        for j in range(len(toks),i,-1):
            k=bare(' '.join(toks[i:j]))
            if k in TN:out+=TN[k]+re.sub(r'^[^。、？！…]*','',toks[j-1]);i=j;break
        else:out+=toks[i];i+=1
    return out
OUT=collections.Counter()
for kind,t,en,at in E['o']:
    OUT[at.split(':')[0].split(' ')[0]]+=1
    if kind=='n':
        a=reading(str(en)) ;continue
    s=' '.join(bare(p[2:]) and p[2:] for p in t.split('|')) if kind=='t' else t
    n=natural(s);h=hira(strip(s));r=reading(n)
    if r!=h:
        r2=hira(''.join(m.reading_form() for m in sd.tokenize(strip(n))))
        if r2!=h:bad.append(('reading',at,s,n,r,r2))
    for tok in re.split(r'[\s]+',s):
        k=bare(tok)
        if not k or k in KNOW or k in PART or k in E['X']:continue
        if not any(x in KNOW for x in(k,)) and not jm(k):
            le=sd.tokenize(natural(k));l0=''.join(m.dictionary_form() for m in le)
            if not (len(le)<6 and all(jm(hira(m.dictionary_form())) or m.part_of_speech()[0] in('助動詞','助詞','接尾辞','記号','補助記号','接頭辞') or db.execute('select 1 from Kanji where text=?',(m.dictionary_form(),)).fetchone() for m in le)):bad.append(('unknown piece',at,tok,l0))
# ---------- every sentence tile must be explained somewhere
for s,e,n,c in SEN:
    for p in s.split('|'):
        k=bare(p[2:])
        if k not in KNOW and k not in E['X']:bad.append(('tile without a meaning',k,s))
print('lessons',len(LS),'words',sum(len(l['w']) for l in LS),'sentences',len(SEN),'other lines',dict(OUT))
print('\n'.join('BAD  '+' | '.join(map(str,b)) for b in bad) or 'nothing wrong');print('\n'.join('note '+' | '.join(map(str,b)) for b in note))

if bad:sys.exit('nothing written')
# ---------- where else each word turns up: up to three sentences, its own lesson first, then earlier ones, then later ones
pos={l['k']:i for i,l in enumerate(LS)};POOL=[(pos[l['k']],s,e) for l in LS for s,e in l['o']+l['ex']];CX={}
for l in LS:
    for w in l['w']:
        es,g=w[0],w[2]
        if ' ' in es or g=='k':continue
        at=pos[l['k']];a=[(0 if p==at else 1+at-p if p<at else 100+p-at,s,e) for p,s,e in POOL if any(x[0]==g and bare(x[2:])==es for x in s.split('|'))]
        if a:CX[g+'~'+es]=[[s,e] for _,s,e in sorted(a,key=lambda x:x[0])[:3]]
# wrong answers for the little words: each one is really wrong in every sentence above, for the English shown
NR={'は':'に か を','を':'に か と','か':'を に は','に':'を か が','が':'に で と','から':'を で が','の':'を に で','と':'を に で','で':'を が か','も':'を に で','ね':'を に が'}
ME={w[0]:w[1].split(', ')[0] for l in LS for w in l['w'] if w[2]=='y'}
NR={'y~'+k:dict(es=v.split(),en=[ME[x] for x in {'は':'から と か','を':'から と か','か':'から と に','に':'から と か','が':'から と か','から':'に と か','の':'から と か','と':'から に か','で':'から と か','も':'から に か','ね':'から に と'}[k].split()]) for k,v in NR.items()}
IRO='https://www.irodori.jpf.go.jp/assets/data/wordlist_X.pdf'
A1='おはよう こんにちは こんばんは これ ありがとう すみません どうぞ いいえ もう ゆっくり ここ わかりません わかります いち に さん よん ご ろく なな はち きゅう じゅう にほんご えいご はい なん わたし はじめまして ともだち ちち はは あに あね おとうと いもうと おやすみなさい おちゃ コーヒー ビール メニュー ひとつ ふたつ みっつ いくら えん ひゃく せん おかいけい トイレ えき でんしゃ くうこう いただきます すき だいすき すし えいが おんがく かぞく おおきい ちいさい たかい やすい げんき たのしい だいじょうぶ きのう きょう あした なんじ はん ごぜん ごご げつようび いつ いっしょに でも それから すごい ほんとう もちろん てんき ほしい'.split()
GRM='https://www.irodori.jpf.go.jp/assets/data/Grammar_all.pdf'
A2='です は か も の と が を に で から じゃない ください おねがいします でした います いきます たべます たべたい いきたい いきましょう'.split()
SR={k:[['Irodori, by the Japan Foundation',IRO,'In the word list of its beginner book.']] for k in A1};SR.update({k:[['Irodori, by the Japan Foundation',GRM,'Taught in the grammar notes of its beginner book.']] for k in A2})
SR['どういたしまして']=[['Irodori, by the Japan Foundation',IRO,'Its beginner book teaches いいえ as the everyday “you\'re welcome”.']]
UNSURE={'さようなら':'How final it sounds depends on the person and the place. No dictionary settles it.','おげんき です か':'That it isn\'t an everyday hello comes from learner guides, not a dictionary.','なるほど':'Whether it\'s rude to a boss is a matter of opinion. Some people never notice.','いいえ':'How blunt it feels depends on your voice and who you\'re with.'}
# ---------- letters, drawn stroke by stroke (KanjiVG)
K={}
for c in sorted({c for k in C.KN for c in k if c!='ー'}):
    K[c]=re.findall(r' d="([^"]+)"',open(SRC+f'kanjivg/kanji/{ord(c):05x}.svg').read());assert K[c],c
K['ー']=re.findall(r' d="([^"]+)"',open(SRC+'kanjivg/kanji/030fc.svg').read())
open(APP+'kana.js','w').write('/* How each letter is written, one line at a time. Drawings from KanjiVG by Ulrich Apel, CC BY-SA 3.0, kanjivg.tagaini.net */\nconst STK='+json.dumps(K,ensure_ascii=False,separators=(',',':'))+';\n')
import datetime
DAY=datetime.date.today();D_=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
body=J[J.index('const JAX='):].rstrip()
open(APP+'ja.js','w').write(f"""/* Japanese for Joelinho. Written by source/ja/make.py from course.py and extras.js, so change those, not this.
   Each word was looked up in JMdict, and each reading was worked out again by two separate Japanese readers (UniDic and Sudachi). */
const JA=(()=>{{
{body}
return Object.assign(JAX,{{
CKON:'{DAY.day} {DAY:%B %Y}',
UN:{D_(C.UN+['Reading the letters'])},
/* lessons: key, title, line under it, unit, letters or not, words [japanese, english, job, how, how a phrase breaks down, level, usual spelling], sentences */
LS:{D_([[l['k'],l['t'],l['d'],l['u'],l.get('kn',0),l['w'],l['o']] for l in LS])},
CX:{D_(CX)},
NR:{D_(NR)},
CK:{D_(CK)},
SRC:{D_(SR)},
UNSURE:{D_(UNSURE)},
/* the usual spelling of each word, for the voice, the microphone and “you'll see it as” */
TN:{D_(TN)},
KF:{D_({k:sorted(v)[:6] for k,v in KF.items() if v})}
}})}})();
""")
# ---------- the dictionary in the app: everyday words from JMdict, no crude ones
FR={w:i for i,w in enumerate(json.load(open(glob.glob(SRC+'x_langle-ja-2026*/package/freq.json')[0])))}
ids={}
for k,v in L2.items():
    n=[x for x in v if isinstance(x,int) and x>1000000]
    if n and FR.get(k,9e9)<15000:ids[n[0]]=min(ids.get(n[0],9e9),FR[k])
for (i,) in db.execute("select distinct k.idseq from KNP p join Kana k on k.ID=p.kid where p.text in('ichi1','spec1')"):ids.setdefault(i,20000)
ids.update({v:0 for v in(1000580,2028970,2028930,2028920,2028990,2028980,2028940,1008490,2029080,1002980,2270030)})
CRUDE=re.compile(r'genital|penis|vagina|sexual|whore|slut|fuck|shit|\bsex\b|bastard|bitch|ejacul|masturb|orgasm|erection|brothel|prostitut|rape|porn|breasts|damn',re.I)
PO=lambda p:'1' if 'Ichidan' in p else '5' if 'Godan' in p else 'i' if p.startswith('adjective (keiyoushi)') else 's' if 'suru' in p else 'n'
rows=[]
for i in ids:
    kana=[x[0] for x in db.execute('select text from Kana where idseq=? order by ID',(i,))];kj=[x[0] for x in db.execute('select text from Kanji where idseq=? order by ID',(i,))]
    gl=[];po='n'
    for (s,) in db.execute('select ID from Sense where idseq=? order by ID',(i,)).fetchall()[:4]:
        g=[x[0] for x in db.execute("select text from SenseGloss where sid=? and lang='eng'",(s,))][:3];m=' '.join(x[0] for x in db.execute('select text from misc where sid=?',(s,)))
        pp=[PO(x[0]) for x in db.execute('select text from pos where sid=?',(s,))]
        if not gl and pp:po=next((x for x in pp if x!='n'),'n')
        if g and not re.search('vulgar|rude|derog|archa|obsolete',m) and not CRUDE.search(' '.join(g)):gl.append('; '.join(g))
    if kana and gl:rows.append((ids[i],kana[0],kj[0] if kj else '',po,' / '.join(gl[:3]).replace('|','/').replace('\n',' ')))
rows.sort();T='\n'.join('|'.join(r[1:]) for r in rows)
open(APP+'dict-ja.js','w').write('/* Everyday words from JMdict, by the Electronic Dictionary Research and Development Group, CC BY-SA 4.0, edrdg.org */\nwindow.DICJ='+json.dumps(T,ensure_ascii=False)+';\n')
print('written: ja.js',os.path.getsize(APP+'ja.js'),'kana.js',os.path.getsize(APP+'kana.js'),'dict-ja.js',os.path.getsize(APP+'dict-ja.js'),'with',len(rows),'words')
