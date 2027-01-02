"""Puts the vowel marks on Lebanese words, by lining up our spelling with the Arabic letters. If the two don't match, it says so, which catches typing mistakes in either."""
import re
C={'ب':'b','ت':'t','ج':'j','ح':'ḥ','خ':'kh','د':'dḍ','ذ':'zd','ر':'r','ز':'z','س':'s','ش':'sh','ص':'ṣ','ض':'ḍ','ط':'ṭ','ظ':'ẓ','ع':'ʿ','غ':'gh','ف':'f','ق':'ʾ','ك':'k','ل':'l','م':'m','ن':'n','ه':'h','ء':'ʾ','ئ':'ʾ','ؤ':'ʾ'}
SH={'a':'\u064e','e':'\u0650','i':'\u0650','o':'\u064f','u':'\u064f'};LO='āēīōū';VO='aeiou'+LO
def units(s):return re.findall('sh|kh|gh|.',s)
def mark(lat,ar):
    lat=lat.lower()
    if re.search('[\u064b-\u0650\u064f]',ar):return ar   # typed with its marks, because the letters don't follow the sound
    u=units(lat.replace(' ',''));a=list(ar.replace('\u0651',''));o='';i=0;j=0
    def cur(k=0):return u[i+k] if i+k<len(u) else ''
    while j<len(a):
        c=a[j];nx=a[j+1] if j+1<len(a) else ''
        if c=='ا' and nx=='ل' and (re.match(r'[aie]?(sh|.)-',''.join(u[i:i+3])) and '-' in u[i:i+3]): # the article
            if cur() in 'aie' and cur():i+=1
            k=u[i];i+=1;assert cur()=='-',(lat,ar,'article');i+=1;o+='ال';j+=2
            if k!='l':
                assert cur()==k,(lat,ar,'sun letter');o+=a[j]+'\u0651';j+=1;i+=1
                if cur() in SH and cur() and not(j<len(a) and a[j] in 'اويى' and cur() in LO):o+=SH[cur()];i+=1
            else:o+='\u0652'
            continue
        if c in 'أإآا':
            x=cur()
            if c=='ا' and x=='ā':o+='\u064e' if o and o[-1] not in '\u064e\u0650\u064f' else '';o+='ا';i+=1
            elif c=='ا' and o and x not in SH:o+='ا'            # a silent alif
            elif c=='ا' and o and x=='a':o+='\u064eا';i+=1
            elif c=='آ':assert x in 'āʾ',(lat,ar,c);i+=1+(x=='ʾ');o+='آ'
            elif x=='ʾ' and not cur(1):o+=c;i+=1
            elif x in LO and x and nx in 'وي' and nx:o+=c
            elif x=='ʾ' and cur(1) in SH:o+=c+SH[cur(1)];i+=2
            elif x in SH:o+=c+SH[x];i+=1
            elif x in LO and x:o+=c+{'ā':'\u064e','ē':'\u0650','ī':'\u0650','ō':'\u064f','ū':'\u064f'}[x];i+=0 if nx in 'ويا' else 1
            elif c=='ا' and not o:o+='ا'                         # shtarēt, written with one in front
            else:raise AssertionError((lat,ar,c,x))
            j+=1;continue
        if c in 'ويى' and cur() in LO+'aeiou' and cur():
            x=cur();pre={'ū':'\u064f','ō':'\u064e','ī':'\u0650','ē':'\u064e'}.get(x,'')
            if c=='و' and x in 'ūōouā' or c in 'يى' and x in 'īēieāa':
                if c=='ى':pre='\u064e' if x in 'aā' else '\u0650'
                elif x in 'ou':pre='\u064f'
                elif x in 'ie':pre='\u0650'
                o+=pre+c+('\u0652' if x in 'ōē' else '');i+=1;j+=1;continue
        if c=='ة':
            x=cur();assert x in('a','e'),(lat,ar,c,x);o+=SH['a' if x=='a' else 'e']+'ة';i+=1;j+=1;continue
        w={'و':'w','ي':'y'}.get(c) or C.get(c);assert w,(lat,ar,c)
        x=cur();assert x and (x==w or x in w and w in('dḍ','zd')),(lat,ar,c,x)
        i+=1;o+=c
        if cur()==x and not (nx==c):o+='\u0651';i+=1
        if cur()=='-':i+=1
        y=cur()
        if y in SH and y:
            if nx in 'اويىة' and nx and ((nx=='ة') or (i==len(u)-1 and j+1==len(a)-1) or (nx=='ا' and y=='a') or (nx=='ي' and y in 'ie' and cur(1)!='y')):pass
            else:o+=SH[y];i+=1
        elif not y or y not in VO:o+='\u0652' if j<len(a)-1 else ''
        j+=1
    assert i==len(u),(lat,ar,'left over',''.join(u[i:]),o);return o
if __name__=='__main__':
    import lebanese as L,json,subprocess
    bad=0;R={}
    for k,v in L.LB.items():
        try:R[k]=mark(k,v[0])
        except AssertionError as e:print('BAD',e);bad+=1
    dup={}
    for k,m in R.items():dup.setdefault(m,[]).append(k)
    print('same letters, different sound:',[v for v in dup.values() if len(v)>1])
    r=subprocess.run(['node','-e','const A=require("/home/claude/gwyngo-repo/source/app/arabic.js");console.log(JSON.stringify(JSON.parse(require("fs").readFileSync(0,"utf8")).map(s=>A.say(s,1))))'],input=json.dumps(list(R)),capture_output=True,text=True);S=json.loads(r.stdout) if r.returncode==0 else print(r.stderr)
    print(' | '.join(f'{k} {R[k]} {L.LB[k][2] if len(L.LB[k])>2 else s}' for k,s in zip(R,S)))
