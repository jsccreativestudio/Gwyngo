"""Everything make.py needs to know about Welsh: the dictionary, which word a changed one came from, and which change should follow which word."""
import re,collections,os
SOFT=[('b','p'),('d','t'),('g','c'),('f','b'),('f','m'),('dd','d'),('l','ll'),('r','rh')]
NASAL=[('ngh','c'),('mh','p'),('nh','t'),('ng','g'),('m','b'),('n','d')]
BREATH=[('ch','c'),('ph','p'),('th','t')]
PUN=re.compile(r'[.,!?…:;“”"()]');DI=('ch','dd','ff','ng','ll','ph','rh','th')
low=lambda s:PUN.sub('',s).replace('’',"'").replace('\u2063','').strip().lower()
class Lex:
    def __init__(s,src):
        s.L=collections.defaultdict(list)
        for l in open(src+'CyTag/lexicon/corcencc_lexicon_2020',encoding='utf8'):
            p=l.rstrip('\n').split('\t')
            if l[0]!='#' and len(p)>4:s.L[p[0].lower()].append((p[1],p[2].replace('_',' '),p[3],p[4]))
    def bases(s,w):
        """Every dictionary word this could be, and how its first letter changed: '' not at all, s soft, n nasal, a breathy, h an h in front."""
        o=[]
        if w in s.L:o.append((w,''))
        for k,T in(('s',SOFT),('n',NASAL),('a',BREATH)):
            for a,b in T:
                if w.startswith(a) and not(len(a)==1 and w[:2] in DI and w[:2]!=a):
                    c=b+w[len(a):]
                    if c in s.L and not c.startswith(DI if len(b)==1 else ()):o.append((c,k))
        if re.match('[aeiouwyâêîôûŵŷ]',w) and 'g'+w in s.L:o.append(('g'+w,'s'))
        if re.match('[lr]',w) and 'g'+w in s.L:o.append(('g'+w,'s'))
        if w.startswith('h') and w[1:] in s.L and re.match('[aeiouwy]',w[1:]):o.append((w[1:],'h'))
        return o
    def gender(s,w):return {('f' if r[1:2]=='b' else 'm') for _,_,b,r in s.L.get(w,[]) if b=='E' and r.endswith('u')}
    def is_(s,w,pos):return any(r.startswith(pos) for _,_,_,r in s.L.get(w,[]))
# mae'r -> mae 'r ; i'n -> i 'n
def toks(t):
    o=[]
    for w in low(t).split():
        m=re.match(r"^(.+?)'(r|n|ch|i|u|w|m)$",w)
        if m and m[1]!='r':
            o.append(m[1].rstrip());o.append("'"+m[2])
        else:o.append(w)
    return o
FIX=set("fy dy ei eu ein eich y yr yn yng ym a ac â ag o i ar am at dan dros drwy heb gan gyda wrth mewn hyd nes pan mor rhy ddim di fe fi nhw hi e ni chi ti mae maen dw wyt dyn dych oes ydy yw ydw oedd roedd os neu ond pwy beth ble pryd sut pam faint pa taw mai na nac sy sydd er erbyn ers cyn ar hefyd eto wedyn nawr heddiw heno ddoe neithiwr yfory wedi newydd iawn hwn hon hynny hwnna 'ma 'na 'da yma yna fan dramor bant mas lan gormod ormod byth gartref dyw plîs helo sori falle".split())
TRIG={'s':set("i o ar at am dros drwy heb wrth gan dan hyd neu dy pa dyma dyna dau dwy pan rhy mor ga gawn tan ail".split()),'a':set("a â gyda tri chwe na".split()),'n':{'fy'}}
PRON=set('i ti di e hi ni chi nhw fe'.split())
MUTABLE=re.compile(r"^(p|t|c|b|d|g|m|ll|rh)");ASP=re.compile('^(p|t|c)')
def mutable(w):return bool(MUTABLE.match(w)) and not w.startswith(('ch','ph','th','dd'))
TURN=set("dw dyn dych dyw dwyt do'n doedd dim does do dewch dewch-chi dere da diolch diolch-yn dyma dyna druan pwy pryd pam paid peidiwch plîs cer prynhawn croeso ble beth bore gyda gweddol cofia coffi cig cawl blwyddyn gwell golcha torra rho rhowch gawn tu ti te mae maen byth trueni taswn taset tasai tasen tasech".split())
def turn(t):
    """Questions and “not”. Gives {which word it is: the change it should have}. In a question the verb at the front goes soft. In front of ddim or neb, c, p and t go breathy and the rest go soft."""
    o={};n=0
    for part in re.findall(r'[^.?!,]+[.?!,]*',t):
        w=toks(part);q=part.rstrip().endswith('?')
        if w and not(n and not t[:1]):
            i=0
            if w[0] in('beth','pwy','pryd','faint') and len(w)>1:i=1
            neg=bool(re.match(r"^(i|ti|di|e|fe|hi|ni|chi|nhw) ddim\b",' '.join(w[i+1:i+3]))) or w[i+1:i+2]==['neb']
            pr=w[i+1:i+2] and w[i+1] in PRON
            if neg:o[n+i]='not'
            elif i==1 or q and pr:o[n+i]='ask'
        n+=len(w)
    return o
def check(lex,t,names=(),okk=()):
    """Goes through a sentence word by word. Gives the problems: a word nobody knows, a change that's missing, or one with nothing to cause it."""
    T=toks(t);bad=[];TN=turn(t)
    for i,w in enumerate(T):
        if not re.search('[a-zâêîôûŵŷ]',w) or w.startswith("'") and w not in("'da","'ma","'na"):continue
        p=T[i-1] if i else '';pp=T[i-2] if i>1 else '';B=lex.bases(w)
        nb=[(b,k) for b in names for k in'snah ' if w==b.lower() or any(w==a+b.lower()[len(c):] for a,c in {'s':SOFT,'n':NASAL,'a':BREATH}.get(k,[]) if b.lower().startswith(c)) or k=='s' and b.lower().startswith('g') and w==b.lower()[1:]]
        if nb:B=[(b.lower(),'' if w==b.lower() else next(k for bb,k in nb if bb==b and w!=b.lower())) for b in {x for x,_ in nb}]+[x for x in B if 0]
        if not B:
            if w not in okk:bad.append(('not in the dictionary',w))
            continue
        if w in FIX or w in okk:continue
        ks={k for _,k in B};plain={b for b,k in B if k==''};why=None
        if i in TN and w not in TURN:
            verb=any(lex.is_(b,'B') for b,_ in B)
            if verb:
                asp=TN[i]=='not' and (bool(re.match('^(p|t|c)(?!h)',w)) or bool({'a'}&ks))
                if plain and not({'s','a'}&ks) and mutable(w) and not(asp and not ASP.match(w)):bad.append((f'should change: {"a question" if TN[i]=="ask" else "not"}',w,f'after “{p}”'));continue
                if not plain and ('s' in ks if TN[i]=='ask' or not asp else 'a' in ks):continue
        if p=='na' and not plain and ({'a','s'}&ks):continue
        if p in TRIG['s'] and not(p=='i' and pp in('dw',"ro","o",'bydda','wi') ):
            if plain and mutable(w) and not({'s'}&ks) and not(p in('mor','rhy') and w.startswith(('ll','rh'))):why=f'should be soft after {p}'
        elif p=='fy':
            if plain and re.match('^(p|t|c|b|d|g)',w) and mutable(w):why='should be nasal after fy'
        elif p in TRIG['a']:
            if plain and ASP.match(w) and mutable(w):why=f'should be breathy after {p}'
            if not plain and not({'a','h'}&ks):why=f'no reason for {ks} after {p}'
        elif p in('y','yr',"'r"):
            g=set().union(*[lex.gender(b) for b,k in B if k in('','s')]) if B else set()
            if plain and mutable(w) and g=={'f'} and not w.startswith(('ll','rh')) and not any(lex.is_(w,x) for x in('B','Ans')) :why='feminine: should be soft after the'
            if not plain and 's' in ks and 'f' not in g:why='soft after the, but not feminine'
        elif p in('yn',"'n",'yng','ym'):
            vb=any(lex.is_(b,'Be') for b in plain)
            if p in('yng','ym'):
                if plain and p=='yng':why='should be nasal'
            elif plain and mutable(w) and not vb and not w.startswith(('ll','rh')) and w not in('braf',) and any(lex.is_(w,x) for x in('Ans','E')):why='should be soft after yn'
        elif not plain:
            if p in PRON or p in('ei',):pass
            else:why=f'nothing here makes it change: {sorted(ks)}'
        if why:bad.append((why,w,f'after “{p}”'))
    return bad
