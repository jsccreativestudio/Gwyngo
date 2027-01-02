"""Speaks every line of Arabic in the app and packs the clips. Phones only have voices for formal Arabic, and those say the Lebanese words wrong. Run after make.py, whenever the course changes.
Needs node, ffmpeg with libmp3lame, `pip install sherpa-onnx scipy`, and two models that get-sources.sh fetches: Supertonic 3 (the voice) and Omnilingual ASR (the listener).
Each line is spoken, the listener writes down what it heard, and if that isn't what was meant the line is said again, up to seven times. The clearest take is kept.
Writes app/ar-l.mp3 (Lebanese), -f (formal), -m (Moroccan) and -b (the sentence builder and the numbers), and app/ar-voice.js, which says where each line is.
Run: python3 source/ar/make-voice.py [sources folder]. Clips that haven't changed are taken from the cache folder next to the sources."""
import sys,os,re,json,subprocess,hashlib,numpy as np
from multiprocessing import Pool
from scipy.signal import resample_poly
H=os.path.dirname(os.path.abspath(__file__))+'/';APP=H+'../app/';SRC=sys.argv[1] if len(sys.argv)>1 else '/home/claude/lb/src';CACHE=SRC+'/../clips/';os.makedirs(CACHE,exist_ok=True)
VOICE=1;V='1'   # the woman the listener followed best, out of the five. Change V to make every clip again
def start():
    global T,R
    import sherpa_onnx as S
    d=SRC+'/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/';a=SRC+'/../asr/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12/'
    T=S.OfflineTts(S.OfflineTtsConfig(model=S.OfflineTtsModelConfig(supertonic=S.OfflineTtsSupertonicModelConfig(duration_predictor=d+'duration_predictor.int8.onnx',text_encoder=d+'text_encoder.int8.onnx',vector_estimator=d+'vector_estimator.int8.onnx',vocoder=d+'vocoder.int8.onnx',tts_json=d+'tts.json',unicode_indexer=d+'unicode_indexer.bin',voice_style=d+'voice.bin'),num_threads=1)));R=S.OfflineRecognizer.from_omnilingual_asr_ctc(model=a+'model.int8.onnx',tokens=a+'tokens.txt',num_threads=1)
def say(t,speed,steps):
    import sherpa_onnx as S
    g=S.GenerationConfig();g.sid=VOICE;g.speed=speed;g.num_steps=steps;g.extra={'lang':'ar'};a=T.generate(t,g);x=np.array(a.samples,np.float32);x=resample_poly(x,1,2).astype(np.float32)   # 44.1 to 22.05 kHz
    e=np.convolve(np.abs(x),np.ones(441)/441,'same');on=np.where(e>.014*max(1e-3,np.abs(x).max()))[0]
    if len(on):x=x[max(0,on[0]-900):on[-1]+2600]
    n=min(300,len(x)//4);x[:n]*=np.linspace(0,1,n);x[-1200:]*=np.linspace(1,0,len(x[-1200:]));r=np.sqrt((x[np.abs(x)>.05*np.abs(x).max()]**2).mean());x=x*min(.105/r,.95/np.abs(x).max());return np.r_[x,np.zeros(1100,np.float32)].astype(np.float32)
def hear(x):
    s=R.create_stream();s.accept_waveform(22050,np.r_[np.zeros(5500,np.float32),x,np.zeros(5500,np.float32)]);R.decode_stream(s);return s.result.text
AL=[('طت'),('ضد'),('ظد'),('ذد'),('زد'),('صس'),('ثت')]
def letters(s):
    s=re.sub('[\u064b-\u0652ـ]','',s);s=re.sub('[أإآ]','ا',s).replace('ى','ي').replace('ة','ه');s=re.sub('[قءؤئ]','ا',s);s=re.sub('[^\u0621-\u064a]','',s)
    for a,b in AL:s=s.replace(a,b)
    return re.sub('ا+','ا',s)
def latin(s):
    import unicodedata as U
    s=U.normalize('NFD',s.lower().replace('æ','a').replace('ə','e'));s=re.sub('[^a-z]','',s)
    for a,b in(('kh','h'),('gh','r'),('sh','s'),('ch','s'),('dh','d'),('th','t'),('q','k'),('c','k'),('w','u'),('y','i'),('j','i'),('e','i'),('o','u'),('v','f'),('z','s'),('p','b')):s=s.replace(a,b)
    return re.sub(r'(.)\1+',r'\1',s)
def far(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a):
        q=[i+1]
        for k,y in enumerate(b):q.append(min(p[k]+(x!=y),p[k+1]+1,q[-1]+1))
        p=q
    return p[-1]/max(1,len(a))
def score(k,want,got): # the listener sometimes writes in our letters, which shows the vowels too
    return far(latin(k[2:]),latin(got)) if len(re.findall('[a-zæə]',got,re.I))>len(re.findall('[\u0621-\u064a]',got)) else far(letters(want),letters(got))
def take(a):
    k,t,want,base=a;f=CACHE+hashlib.sha256(f'{V}|{t}|{base}'.encode()).hexdigest()[:20]
    if os.path.exists(f+'.npy'):return np.load(f+'.npy'),json.load(open(f+'.json'))
    b=None;alt=t.replace('\u0650ة','\u0650ه')   # after some words the voice says “-iya” for the Lebanese -e, and this spelling stops it
    for n in range(7):
        x=say(alt if n in(2,3,6) else t,base*(1,1.03,.92,1,.85,1,.9)[n],(6,8,8,10,8,12,10)[n]);g=hear(x);q=score(k,want,g)
        if b is None or q<b[1][0]:b=(x,[round(q,2),g])
        if b[1][0]<.01 or n>1 and b[1][0]<.15 or n>3 and b[1][0]<.26:break
    np.save(f+'.npy',b[0]);json.dump(b[1],open(f+'.json','w'));return b
def mp3(x):return subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','22050','-ac','1','-i','-','-c:a','libmp3lame','-b:a','32k','-reservoir','0','-write_xing','0','-id3v2_version','0','-f','mp3','-'],input=x.astype('<f4').tobytes(),capture_output=True,check=True).stdout
if __name__=='__main__':
    O=json.loads(subprocess.run(['node',H+'lines.js'],capture_output=True,text=True,check=True).stdout);IDX={};P={};sec=0;Q=[]
    with Pool(2,start) as pool:
        for p,L in O.items():
            IDX[p]={};buf=bytearray()
            for (k,t,w),(x,(q,g)) in zip(L,pool.imap(take,[(k,t,w,.9) for k,t,w in L],4)):
                b=mp3(x);IDX[p][k]=[len(buf),len(b)];buf+=b;sec+=len(x)/22050;Q.append((q,k,g))
            f=f'ar-{p}.mp3';open(APP+f,'wb').write(buf);P[p]=[f,len(buf),hashlib.sha256(buf).hexdigest()[:10]];print(p,len(L),'lines',round(len(buf)/1e6,2),'MB',flush=True)
    open(APP+'ar-voice.js','w',encoding='utf8').write('/* Where each spoken line is: pack, then line: [start, length]. Written by source/ar/make-voice.py. Voice: Supertonic 3 by Supertone. */\nwindow.ARI='+json.dumps({'p':P,'c':IDX},ensure_ascii=False,separators=(',',':'))+';\n')
    print(round(sec/60,1),'minutes of speech',round(os.path.getsize(APP+'ar-voice.js')/1e3),'KB index; heard right first or last:',sum(q<.01 for q,_,_ in Q),'of',len(Q))
    print('least clear:');[print(' ',q,k,'|',g) for q,k,g in sorted(Q,reverse=True)[:70]]
