import sys,re,random,collections,json
sys.path.insert(0,'/home/claude/cy/tts')
from piper_tts import PiperVoice,SynthesisConfig
R='/home/claude/cy/tts/'
CY=PiperVoice.load(R+'vits-piper-cy_GB-bu_tts-medium/cy_GB-bu_tts-medium.onnx')
if __name__=='__main__':
    L=[]
    for f in('ymadroddion','sentence-collector','covost','cwestiynau_amrywiol','macsen','paldaruo','brawddegauindeg'):
        for x in open(f'/home/claude/cy/src/cv/server/data/cy/{f}.txt'):
            x=x.strip()
            if 1<=len(x.split())<=8 and re.fullmatch(r"[A-Za-zâêîôûŵŷäëïöüÂÊÎÔÛŴŶáéíóú' ,.?!’-]+",x):L.append(x)
    L=sorted(set(L));random.seed(1);random.shuffle(L);print(len(L));json.dump(L,open('lines.json','w'),ensure_ascii=False)
    c=collections.Counter();ex={}
    for x in L[:4000]:
        for s in CY.phonemize(x):
            for p in s:c[p]+=1;ex.setdefault(p,x)
    for p,n in c.most_common():print(repr(p),hex(ord(p[0])),n,ex[p][:50])
    for w in 'llan rhosyn chwech dyn byw tŷ du haul mae llaeth cae cwm canu siop jam trên blwyddyn gwyn wy wyth hwyl bwyd oer coed cei sinema nghath mhen nhad ngardd'.split():print(w,''.join(CY.phonemize(w)[0]))
