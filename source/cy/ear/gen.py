"""Makes practice speech for the listener: Welsh voices, and British English voices reading Welsh the way a learner would. Saves mel frames and the sounds that were said."""
import sys,json,random,numpy as np,os,time
from ph import CY,R
from piper_tts import PiperVoice,SynthesisConfig
import onnxruntime as ort
seed=int(sys.argv[1]);N=int(sys.argv[2]);held=len(sys.argv)>3
random.seed(seed);np.random.seed(seed)
import piper_tts.voice as pv
so=ort.SessionOptions();so.intra_op_num_threads=1;so.inter_op_num_threads=1
def one(v,p):v.session=ort.InferenceSession(p,sess_options=so,providers=['CPUExecutionProvider']);return v
p1=R+'vits-piper-cy_GB-bu_tts-medium/cy_GB-bu_tts-medium.onnx';p2=R+'vits-piper-cy_GB-gwryw_gogleddol-medium/cy_GB-gwryw_gogleddol-medium.onnx';p3=R+'vits-piper-en_GB-vctk-medium/en_GB-vctk-medium.onnx'
CYv=one(CY,p1);NO=one(PiperVoice.load(p2),p2);VC=one(PiperVoice.load(p3),p3)
C=['_','p','b','t','d','k','g','f','v','T','D','s','S','h','x','L','m','n','N','l','r','j','w','a','e','i','o','u','@']
MP={'ɡ':'g','θ':'T','ð':'D','ʃ':'S','ʒ':'S','z':'s','ɬ':'L','ŋ':'N','ɑ':'a','ɛ':'e','ɪ':'i','ɨ':'i','ø':'i','ɔ':'o','ʊ':'u','ə':'@','ʌ':'@','c':'x'}
def lab(ph):
    o=[]
    for s in ph:
        for p in s:
            q=MP.get(p,p)
            if q in C:o.append(C.index(q))
    return o
# what a British learner's mouth does with each Welsh sound: (sounds to speak, sounds to write down)
def learn(ph):
    out=[];la=[]
    for s in ph:
        o=[];i=0
        while i<len(s):
            p=s[i];lng=i+1<len(s) and s[i+1]=='ː'
            def put(a,b):
                o.extend(a);la.extend(C.index(x) for x in b)
            if p=='ɬ':
                k=random.choice([('hl','hl'),('θl','Tl'),('ʃl','Sl'),('l','l'),('ɬ','L'),('sl','sl')]);put(*k)
            elif p in'xc':
                k=random.choice([('k','k'),('x','x'),('x','x'),('h','h')]);put(*k)
                if p=='c' and i+1<len(s) and s[i+1]=='̧':i+=1
            elif p=='r':put('ɹ','r') if random.random()<.8 else put('ɾ','r')
            elif p=='ɨ' or p=='ø':put('iː' if lng else 'ɪ','i')
            elif p=='ʌ':put('ə','@')
            elif p=='ɔ':put('ɒ','o')
            elif p=='o' :put('ɔː' if random.random()<.5 else 'əʊ','o')
            elif p=='e' :put('ɛ' if not lng else random.choice(['ɛː','eɪ']),'e')
            elif p=='a':put('a','a')
            elif p=='ɑ':put('ɑː' if lng else 'a','a')
            elif p=='ː':pass
            else:
                q=MP.get(p,p);put(p,q if q in C else '')
            i+=1
        out.append(o)
    return out,la
NF=40;F=512;H=160;SR=16000
def bank():
    m=lambda f:1127*np.log(1+f/700);a=np.linspace(m(80),m(7600),NF+2);hz=700*(np.exp(a/1127)-1);b=hz/SR*F;k=np.arange(F//2+1);return np.maximum(0,np.minimum((k-b[:-2,None])/(b[1:-1]-b[:-2])[:,None],(b[2:,None]-k)/(b[2:]-b[1:-1])[:,None])).astype(np.float32)
B=bank();W=np.hanning(401)[:400].astype(np.float32)
def mel(x):
    n=1+(len(x)-400)//H;i=np.arange(400)[None]+H*np.arange(n)[:,None];p=np.abs(np.fft.rfft(x[i]*W,F))**2;return np.log(p@B.T+1e-6)
def res(x,r):return np.interp(np.arange(0,len(x)-1,r),np.arange(len(x)),x).astype(np.float32)
def aug(x):
    r=22050/SR*random.uniform(.88,1.12);x=res(x,r);x=x/(np.abs(x).max()+1e-6)
    pad=lambda:np.zeros(int(SR*random.uniform(.05,.5)),np.float32);x=np.concatenate([pad(),x,pad()])
    if random.random()<.45: # a small room
        n=int(SR*random.uniform(.05,.25));ir=np.random.randn(n)*np.exp(-np.arange(n)/(n/5));ir[0]=random.uniform(4,15);x=np.convolve(x,ir/np.abs(ir).max())[:len(x)].astype(np.float32);x/=np.abs(x).max()+1e-6
    X=np.fft.rfft(x);f=np.linspace(0,1,len(X)) # different microphones
    if random.random()<.7:
        pts=np.interp(f,np.linspace(0,1,7),np.random.uniform(-8,8,7));X=X*10**(pts/20)
    if random.random()<.4:X=X*(f>random.uniform(.005,.02))
    x=np.fft.irfft(X,len(x))
    n=np.random.randn(len(x));NX=np.fft.rfft(n);k=np.arange(len(NX))+5.;n=np.fft.irfft(NX/k**random.uniform(0,1),len(x));n/=n.std()
    s=x.std();x=x+n*s*10**(-random.uniform(5,45)/20);x=x*random.uniform(.05,.9)/(np.abs(x).max()+1e-6)
    return x.astype(np.float32)
L=[l for l in json.load(open('lines.json')) if len(l.split())<=6];random.shuffle(L)
vs=list(range(109));random.Random(0).shuffle(vs);HV=vs[:10];TV=vs[10:]
FE=[];LA=[];SP=[];t=time.time()
def synth(v,ph,sid,ls):
    a=[]
    for s in ph:
        ids=v.phonemes_to_ids(s);z=v.phoneme_ids_to_audio(ids,SynthesisConfig(speaker_id=sid,length_scale=ls,noise_scale=random.uniform(.4,.8)))
        a.append(z[0] if isinstance(z,tuple) else z);a.append(np.zeros(random.randint(0,4000),np.float32))
    return np.concatenate(a)
for k in range(N):
    ln=L[k%len(L)];ph=CYv.phonemize(ln);u=random.random();ls=random.uniform(.85,1.45)
    try:
        if held:
            if k%2:sid=random.choice(HV);p,la=learn(ph);x=synth(VC,p,sid,ls);sp=100+sid
            else:la=lab(ph);x=synth(CYv,ph,4,ls);sp=4
        elif u<.45:
            la=lab(ph);s=random.choice([0,1,2,3,5,6,'n'])
            x=synth(NO,ph,None,ls) if s=='n' else synth(CYv,ph,s,ls);sp=7 if s=='n' else s
        else:sid=random.choice(TV);p,la=learn(ph);x=synth(VC,p,sid,ls);sp=100+sid
        m=mel(aug(x));
        if 20<len(m)<900 and la:FE.append(np.clip(m*8,-127,127).astype(np.int8));LA.append(la);SP.append((sp,ln))
    except Exception as e:
        if k<5:raise
    if k%500==499:print(k+1,round(time.time()-t),flush=True)
np.savez(f'd{seed}{"h" if held else ""}.npz',f=np.concatenate(FE),n=[len(x) for x in FE],l=np.concatenate([np.array(x,np.int8) for x in LA]),m=[len(x) for x in LA]);json.dump(SP,open(f'd{seed}{"h" if held else ""}.json','w'),ensure_ascii=False)
