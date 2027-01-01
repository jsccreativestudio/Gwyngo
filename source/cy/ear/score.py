"""The listener in Python: the same sums as source/app/welsh-ear.js. make-voice.py uses it to check every clip it makes."""
import json,struct,numpy as np,os
NB=7;DIL=[1,2,4,1,2,4,8]
def fold(P,S):
    o={}
    def bn(j,w,ax):
        m,v=S[f'n{j}'];k=P[f'g{j}']/np.sqrt(v+1e-4);return w*k,P[f'b{j}']-m*k
    o['c0'],o['c0b']=bn(0,P['c0'],2)
    for j in range(NB):o[f'd{j}']=P[f'd{j}'][:,0];w,b=bn(j+1,P[f'p{j}'][0],1);o[f'p{j}'],o[f'pb{j}'],o[f's{j}']=w,b,P[f's{j}']
    o['o'],o['ob']=P['o'][0],P['ob'];return o
def load(f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../app/cy-ear.bin')):
    b=open(f,'rb').read();n=struct.unpack('<I',b[:4])[0];h=json.loads(b[4:4+n]);b=b[4+n:];o={}
    for k,s,t,a in h['t']:
        z=int(np.prod(s)) if s else 1;c=s[-1] if s else 1
        o[k]=np.frombuffer(b,np.int8,z,a+c*4).reshape(s)*np.frombuffer(b,'<f4',c,a) if t=='q' else np.frombuffer(b,'<f4',z,a).reshape(s)
    return o
def run(o,x): # x T,40 normalised
    T=len(x);q=np.pad(x,((2,2),(0,0)));T2=(T+1)//2;h=np.zeros((T2,o['c0'].shape[2]),np.float32)
    for k in range(5):h+=q[k:k+T][::2][:T2]@o['c0'][k]
    h=np.maximum(0,h+o['c0b'])
    for j in range(NB):
        d=DIL[j];q=np.pad(h,((3*d,3*d),(0,0)));r=sum(q[k*d:k*d+T2]*o[f'd{j}'][k] for k in range(7));h=h+o[f's{j}']*np.maximum(0,r@o[f'p{j}']+o[f'pb{j}'])
    z=h@o['o']+o['ob'];z-=z.max(1,keepdims=True);return z-np.log(np.exp(z).sum(1,keepdims=True))
C='_pbtdkgfvTDsShxLmnNlrjwaeiou@'
# sounds that a learner may fairly use for each other, and what the listener itself mixes up
NEAR={'L':'LlTShsxf','x':'xkhg','T':'TfDt','D':'DvTdnl','r':'rl','N':'Nng','@':'@aeiou','a':'a@eo','e':'e@ia','i':'i@ej','o':'o@ua','u':'u@ow','w':'wuo','j':'ji','h':'hx_','v':'vfbD','f':'fvT','S':'Ssj','s':'sSTz','b':'bpmv','p':'pb','d':'dtD','t':'tdT','g':'gk','k':'kgx','m':'mnb','n':'nmN','l':'lLr'}
SET={c:[C.index(x) for x in NEAR[c] if x in C and x!='_'] for c in NEAR}
def words(lp,W,pen=1.2):
    """W: sounds of each word. Gives each word a score: how much worse than the best guess its sounds are, per sound."""
    ph=[(c,i) for i,w in enumerate(W) for c in w];n=len(ph);T=len(lp);best=lp.max(1)
    E=np.zeros((2*n+1,T))
    for k,(c,i) in enumerate(ph):
        own=lp[:,C.index(c)];near=lp[:,SET[c]].max(1)-pen*.5;E[2*k+1]=np.maximum(own,near)
    E[0::2]=lp[:,0]
    E=E-best # 0 is as good as it gets
    INF=-1e9;V=np.full((2*n+1,T),INF);B=np.zeros((2*n+1,T),np.int8);V[0,0]=E[0,0];V[1,0]=E[1,0]
    for t in range(1,T):
        a=V[:,t-1];b=np.r_[INF,a[:-1]];c=np.r_[INF,INF,a[:-2]];c[0::2]=INF
        # two of the same sound in a row need a gap
        for k in range(1,n):
            if ph[k][0]==ph[k-1][0]:c[2*k+1]=INF
        M=np.stack([a,b,c]);j=M.argmax(0);V[:,t]=M[j,np.arange(2*n+1)]+E[:,t];B[:,t]=j
    s=2*n if V[2*n,T-1]>V[2*n-1,T-1] else 2*n-1;L=np.zeros(len(W));
    for t in range(T-1,-1,-1):
        k=(s-1)//2 if s%2 else min(n-1,max(0,s//2-(1 if s else 0)))
        if s%2:L[ph[k][1]]+=E[s,t]
        s-=int(B[s,t])
    return -L/np.array([max(1,len(w)) for w in W]),-V[:,T-1].max()/n
def norm(f):f=f.astype(np.float32)/8;return (f-f.mean(0))/3

NF=40;F=512;H=160;SR=16000
def bank():
    m=lambda f:1127*np.log(1+f/700);a=np.linspace(m(80),m(7600),NF+2);hz=700*(np.exp(a/1127)-1);b=hz/SR*F;k=np.arange(F//2+1);return np.maximum(0,np.minimum((k-b[:-2,None])/(b[1:-1]-b[:-2])[:,None],(b[2:,None]-k)/(b[2:]-b[1:-1])[:,None])).astype(np.float32)
B=bank();W=np.hanning(401)[:400].astype(np.float32)
def mel(x):
    n=1+(len(x)-400)//H;i=np.arange(400)[None]+H*np.arange(n)[:,None];p=np.abs(np.fft.rfft(x[i]*W,F))**2;return np.log(p@B.T+1e-6)
features=lambda x:norm(np.clip(mel(x)*8,-127,127).astype(np.int8))
