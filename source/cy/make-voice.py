"""Speaks every line of Welsh in the app and packs the clips, so phones with no Welsh voice can still say it. Run after make.py, whenever the course changes.
Needs node, ffmpeg with libmp3lame, `pip install piper-tts`, and Bangor University's Welsh voice, which get-sources.sh fetches.
Writes app/cy-a.mp3, -b and -c (the three courses), -ba, -bb and -bc (their sentence builders), -t (the tense trainer), -w (common words, for live chats), and app/cy-voice.js, which says where each line is and which sounds are in it.
Run: python3 source/cy/make-voice.py [sources folder] [packs, like a,ba]"""
import sys,os,re,glob,json,subprocess,hashlib,collections,concurrent.futures as cf,numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/';APP=H+'../app/';sys.path.insert(0,H)
SRC=sys.argv[1] if len(sys.argv)>1 else '/home/claude/cy/src';ONLY=sys.argv[2].split(',') if len(sys.argv)>2 else None;V=SRC+'/vits-piper-cy_GB-bu_tts-medium'
sys.path.insert(0,H+'ear')
import sounds as Z,score as E
from scipy.signal import resample_poly
from piper_tts import SynthesisConfig
v=Z.load(V);EAR=E.load();SOUTH,NORTH=0,1   # the two professional women's voices
O=json.loads(subprocess.run(['node',H+'lines.js'],capture_output=True,text=True,check=True).stdout)
have={k for p in O.values() for k,_ in p}
CNT=collections.Counter(w for f in sorted(glob.glob(SRC+'/cv/server/data/cy/*.txt')) for l in open(f,encoding='utf8') for w in re.findall(r"[a-zâêîôûŵŷ'’-]+",l.lower().replace('’',"'")))
O['w']=[[w,w] for w,n in CNT.most_common(2600) if n>20 and re.fullmatch(r"[a-zâêîôûŵŷ][a-zâêîôûŵŷ']*",w) and w not in have and not w.endswith("'")][:1500]
def clip(t,north,ls):
    ph=' '.join(p for _,p in Z.sounds(v,t));ids=v.phonemes_to_ids(list(ph));x=v.phoneme_ids_to_audio(ids,SynthesisConfig(speaker_id=NORTH if north else SOUTH,length_scale=ls,noise_scale=.5,noise_w_scale=.6));x=np.asarray(x[0] if isinstance(x,tuple) else x,np.float32)
    e=np.convolve(np.abs(x),np.ones(441)/441,'same');on=np.where(e>.012*max(1e-3,np.abs(x).max()))[0]
    if len(on):x=x[max(0,on[0]-900):on[-1]+2600]
    n=min(300,len(x)//4);x[:n]*=np.linspace(0,1,n);x[-1200:]*=np.linspace(1,0,len(x[-1200:]));r=np.sqrt((x[np.abs(x)>.05*np.abs(x).max()]**2).mean());x=x*min(.105/r,.95/np.abs(x).max());return np.r_[x,np.zeros(1100,np.float32)]
def fits(x,t):
    """how far the clip is from the sounds it should have, by the app's own listener"""
    y=np.r_[np.zeros(3300),x,np.zeros(3300)]+np.random.randn(len(x)+6600)*.0005;w=[c for c in(Z.classes(s) for _,s in Z.sounds(v,t)) if c];return E.words(E.run(EAR,E.features(resample_poly(y,320,441).astype(np.float32))),w)[1]
def best(t,north,ls):
    """says it again, a little differently, if the listener didn't follow it, and keeps the clearest"""
    x=clip(t,north,ls);q=fits(x,t)
    for k in range(27):
        if q<.9 or k>6 and q<1.15:break
        y=clip(t,north,ls*(1.3 if k>6 else(1,1.08,.95,1.15)[k%4]));z=fits(y,t)
        if z<q:x,q=y,z
    Q.append((q,t));return x
Q=[]
def mp3(x):return subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','22050','-ac','1','-i','-','-c:a','libmp3lame','-b:a','32k','-reservoir','0','-write_xing','0','-id3v2_version','0','-f','mp3','-'],input=x.astype('<f4').tobytes(),capture_output=True,check=True).stdout
IDX={};P={};sec=0
if ONLY:
    old=json.loads(open(APP+'cy-voice.js',encoding='utf8').read().split('window.CYI=')[1].rstrip().rstrip(';'));IDX=old['c'];P=old['p']
for p,L in O.items():
    if ONLY and p not in ONLY:continue
    IDX[p]={}
    buf=bytearray();ls={'a':1.14,'ba':1.12,'b':1.03,'bb':1.03,'c':1,'bc':1,'t':1.04,'w':1.05}[p]
    with cf.ThreadPoolExecutor(2) as ex:
        xs=[best(t,k[0]=='^',ls) for k,t in L];sec+=sum(map(len,xs))/22050
        for (k,t),b in zip(L,ex.map(mp3,xs)):
            e=[len(buf),len(b)]
            if p!='w' and k[0]!='^':e.append(' '.join(Z.classes(s) for _,s in Z.sounds(v,t)))
            IDX.setdefault(p,{})[k]=e;buf+=b
    f=f'cy-{p}.mp3';open(APP+f,'wb').write(buf);P[p]=[f,len(buf),hashlib.sha256(buf).hexdigest()[:10]];print(p,len(L),'lines',round(len(buf)/1e6,2),'MB',flush=True)
open(APP+'cy-voice.js','w',encoding='utf8').write('/* Where each spoken line is: pack, then line: [start, length, sounds]. Written by source/cy/make-voice.py. Voice: Bangor University, CC BY 4.0. */\nwindow.CYI='+json.dumps({'p':P,'c':IDX},ensure_ascii=False,separators=(',',':'))+';\n')
print(round(sec/60,1),'minutes of speech',round(os.path.getsize(APP+'cy-voice.js')/1e3),'KB index')
print('least clear:',', '.join(f'{t} {q:.1f}' for q,t in sorted(Q,reverse=True)[:25]))
