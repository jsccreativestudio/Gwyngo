"""What the Lebanese words are checked against. get-sources.sh fetches it. Used only to check, except Maknuune, which also feeds the dictionary in the app.
  the Shami corpus: 10,830 Lebanese lines and 55,000 Syrian, Palestinian and Jordanian ones (GU-CLASP)   annotated Lebanese tweets (christios/annotated-shami-corpus)
  North Levantine conversations with English (UFAL, Charles University)   Wiktionary's pronunciations for North and South Levantine (WikiPron)
  Maknuune, a Levantine dictionary of 36,000 entries (CAMeL Lab, NYU Abu Dhabi)   a learner's file of 1,300 Lebanese verbs with example sentences"""
import re,json,collections,glob,sys,os
S=os.environ.get('LBSRC','/home/claude/lb/src')+'/'
MARK=re.compile('[\u064b-\u065f\u0670\u0640\u2060-\u2064]')
def sk(w):
    w=MARK.sub('',w);w=re.sub('[أإآٱ]','ا',w).replace('ى','ي').replace('ؤ','و').replace('ئ','ي')
    w=re.sub('ة$','ه',w);return re.sub(r'[^\u0621-\u064a]','',w)
W=re.compile('[\u0621-\u0652]+')
LEB=collections.Counter();LEV=collections.Counter();LINES=[]
for l in open(S+'GU-CLASP_shami-corpus/Data/Lebanees.txt',encoding='utf8',errors='replace'):
    LINES.append(l.strip())
    for w in W.findall(l):LEB[sk(w)]+=1
LEM=set()
for x in json.load(open(S+'christios_annotated-shami-corpus/annotations.json')):
    LINES.append(x['original'])
    for w in x['raw']+x['coda']:LEB[sk(w)]+=1
    for s in x['segments']:
        for t in s:LEM.add(sk(t['lemma']));LEB[sk(t['text'])]+=1
for f in('syrian','Palestinian','jordinian'):
    for l in open(S+f'GU-CLASP_shami-corpus/Data/{f}.txt',encoding='utf8',errors='replace'):
        for w in W.findall(l):LEV[sk(w)]+=1
PAIRS=[]
U=S+'ufal_IWSLT2024_Levantine_Arabic_data/data/valid/txt/valid.'
for a,e in zip(open(U+'apc',encoding='utf8'),open(U+'eng',encoding='utf8')):
    PAIRS.append((a.strip(),e.strip()))
    for w in W.findall(a):LEV[sk(w)]+=1
PR=collections.defaultdict(list)
for c in('apc','ajp'):
    for k in('broad','narrow'):
        for l in open(S+f'wikipron/data/scrape/tsv/{c}_arab_{k}.tsv',encoding='utf8'):
            a,p=l.rstrip('\n').split('\t')[:2];PR[sk(a)].append((c,a,p.replace(' ','')))
MK=collections.defaultdict(list)
T=''.join(open(f,encoding='utf8').read() for f in glob.glob(S+'CAMeL-Lab_maknuune_lexicon/maknuune_dict/letter_sections/*.tex'))
T=re.sub(r'\\textunderscore ?','_',T)
for m in re.finditer(r'\\textbf\{\\foreignlanguage\{arabic\}\{([^{}]*)\}\}\\ \{\\color\{gray\}\\texttt\{/\\sffamily \{\{\\sffamily ([^{}]*)\}\}/\}\\color\{black\}\}\\? ?(.{0,900}?)(?=\\textbf\{\\foreignlanguage\{arabic\}\{[^{}]*\}\}\\ \{\\color\{gray\}\\texttt|\\end\{flushright\}|\n)',T,re.S):
    a,p,r=m.groups();g=re.findall(r'\\textbf\{\d+\.\}~([^\\{}]*)',r);pos=re.search(r'\\textsc\{([^}]*)\}',r);MK[sk(a)].append((a,p,pos[1] if pos else '',[x.strip() for x in g]))
VB=collections.defaultdict(list)
for v in json.load(open(S+'stephengibbons0303-droid_levantine_verbs/data/verbs.json')):
    def walk(o):
        if isinstance(o,dict):
            if 'arabic' in o and 'translit' in o:
                for w in o['arabic'].split():VB[sk(w)].append((o['arabic'],o['translit'],o.get('english','')))
            for x in o.values():walk(x)
        elif isinstance(o,list):
            for x in o:walk(x)
    walk(v)
if __name__=='__main__':
    print(len(LEB),sum(LEB.values()),len(LEV),sum(LEV.values()),'pron',len(PR),'maknuune',len(MK),'verbs',len(VB))
    for w in sys.argv[1:]:
        k=sk(w);print(w,'LEB',LEB[k],'LEV',LEV[k],'lemma' if k in LEM else '','|',PR.get(k,[])[:4],'|',[(a,p,pos,g[:3]) for a,p,pos,g in MK.get(k,[])[:3]],'|',VB.get(k,[])[:2])
