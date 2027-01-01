"""Turns a line of Welsh into the sounds the voice should make. Its own guesses are right for most words. FIX holds the ones it gets wrong, each compared with how the word is said in the south."""
import re
FIX=dict(x.split('=') for x in '''tal=tˈɑːl dal=dˈɑːl hen=hˈeːn diolch=dˈiːɔlx dishgled=dˈɨʃɡlɛd ddishgled=ðˈɨʃɡlɛd shwd=ʃˈʊd shwmae=ʃʊmˈɑɨ dy=dʌ fy=vʌ ym=ʌm yng=ʌŋ glanhau=ɡlanhˈaɨ mwynhau=muɨnhˈaɨ mwynhau'r=muɨnhˈaɨr gwna=ɡwnˈɑː gwnaeth=ɡwnˈɑɨθ gwrdd=ɡˈʊrð gwrs=ɡˈʊrs sgwrs=sɡˈʊrs gwybod=ɡwˈɨbɔd gwych=ɡwˈɨːx wych=wˈɨːx gwyliau=ɡwˈɨljaɨ wyliau=wˈɨljaɨ gwylio=ɡwˈɨljɔ gwylio'r=ɡwˈɨljɔr gwyn=ɡwˈɨn gwyntog=ɡwˈɨntɔɡ wyntog=wˈɨntɔɡ gwyrdd=ɡwˈɨrð wyrdd=wˈɨrð wyrion=wˈɨrjɔn ie=ˈiːɛ joel=dʒˈoːɛl lifft=lˈɨft lofft=lˈɔft losin=lˈɔsɨn moyn=mˈɔɨn prynhawn=prʌnhˈaʊn rownd=rˈɔʊnd rysáit=rʌsˈaɪt sian=ʃˈɑːn siwgr=ʃˈʊɡʊr sy=sɨ trowch=trˈɔʊx wna=wnˈɑː wnes=wnˈeːs wnest=wnˈɛst wneud=wnˈəɨd bowlen=bˈɔʊlɛn powlen=pˈɔʊlɛn mrs=mˈɨsɨs i'w=ˈɨu gwybodaeth=ɡwɨbˈoːdɑɨθ iacháu=jaxˈaɨ parhau=parhˈaɨ byrhau=bʌrhˈaɨ'''.split())
TOK=re.compile(r"[^\s]+")
def sounds(v,t):
    """list of (word, sounds) with the punctuation left on the sounds"""
    t=t.replace('\u2063','').replace('…','').replace('’',"'");ph=' '.join(''.join(s) for s in v.phonemize(t)).split(' ');w=TOK.findall(t);ph=[p for p in ph if p]
    if len(ph)!=len(w):
        ph=[]
        for x in w:ph.append(''.join(''.join(s) for s in v.phonemize(x)).replace(' ',''))
    o=[]
    for x,p in zip(w,ph):
        k=re.sub(r"[.,!?;:“”]","",x).lower();e=re.search(r'[.,!?;:]*$',x)[0]
        if k in FIX:p=FIX[k]+e
        elif k.startswith('gwy') and p.startswith('ɡˈuɨ'):p='ɡwˈɨ'+p[4:]   # gwyllt is one glide, not “goo-illt”
        elif re.match('g?wn',k):p=re.sub('^(ɡ?)ˈ?(?:wə|ʊ)(ˈ?)n',r'\1wnˈ',p).replace('ˈˈ','ˈ')
        elif k.endswith('hau') and 'ˈ' in p[:-4]:p=re.sub('h?aɨ','hˈaɨ',p.replace('ˈ',''))   # the beat falls at the end
        o.append((k,p.replace('shˈ','ʃˈ')))
    return o
C=['_','p','b','t','d','k','g','f','v','T','D','s','S','h','x','L','m','n','N','l','r','j','w','a','e','i','o','u','@']
MP={'ɡ':'g','θ':'T','ð':'D','ʃ':'S','ʒ':'S','z':'s','ɬ':'L','ŋ':'N','ɑ':'a','ɛ':'e','ɪ':'i','ɨ':'i','ø':'i','ɔ':'o','ʊ':'u','ə':'@','ʌ':'@','ç':'x','c':'x'}
classes=lambda s:''.join(MP.get(p,p) for p in s if MP.get(p,p) in C)
def load(folder):
    import glob
    from piper_tts import PiperVoice
    return PiperVoice.load(glob.glob(folder+'/*.onnx')[0])
