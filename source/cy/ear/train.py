"""Trains the small listener on the practice speech. Log-mel in, sounds out (CTC)."""
import sys,time,json,numpy as np,jax,jax.numpy as jnp,optax,pickle,os
CH=int(os.environ.get('CH',160));NB=int(os.environ.get('NB',7));EP=int(sys.argv[1]);OUT=sys.argv[2];FILES=sys.argv[3].split(',')
def load(f):
    z=np.load(f);F=z['f'];n=z['n'];L=z['l'];m=z['m'];a=np.r_[0,np.cumsum(n)];b=np.r_[0,np.cumsum(m)]
    return [(F[a[i]:a[i+1]],L[b[i]:b[i+1]]) for i in range(len(n))]
D=[x for f in FILES for x in load(f)];H=load('d50h.npz')
D=[x for x in D if len(x[0])<560 and len(x[1])<56 and len(x[0])//2>len(x[1])+6];print(len(D),len(H),flush=True)
NC=29;DIL=[1,2,4,1,2,4,8,1,2,4][:NB]
def init(k):
    ks=jax.random.split(k,64);i=0;P={}
    def w(s,f):
        nonlocal i;i+=1;return jax.random.normal(ks[i],s)*np.sqrt(1/f)
    P['c0']=w((5,40,CH),200);P['b0']=jnp.zeros(CH);S={'n0':(jnp.zeros(CH),jnp.ones(CH))};P['g0']=jnp.ones(CH)
    for j in range(NB):
        P[f'd{j}']=w((7,1,CH),7)*1.;P[f'p{j}']=w((1,CH,CH),CH);P[f'g{j+1}']=jnp.ones(CH);P[f'b{j+1}']=jnp.zeros(CH);P[f's{j}']=jnp.array(.5);S[f'n{j+1}']=(jnp.zeros(CH),jnp.ones(CH))
    P['o']=w((1,CH,NC),CH)*.1;P['ob']=jnp.zeros(NC).at[0].set(1.);return P,S
DN=('NWC','WIO','NWC')
def bn(x,g,b,st,mask,tr):
    if tr:
        c=mask.sum();m=(x*mask).sum((0,1))/c;v=(((x-m)**2)*mask).sum((0,1))/c;ns=(st[0]*.97+m*.03,st[1]*.97+v*.03)
    else:m,v=st;ns=st
    return (x-m)/jnp.sqrt(v+1e-4)*g+b,ns
def dwc(h,w,d):
    T=h.shape[1];q=jnp.pad(h,((0,0),(3*d,3*d),(0,0)));return sum(q[:,k*d:k*d+T]*w[k,0] for k in range(7))
def net(P,S,x,mask,tr):
    N={};cv=lambda x,w,s=1,d=1,g=1:jax.lax.conv_general_dilated(x,w,(s,),[((w.shape[0]-1)*d//2,)*2],rhs_dilation=(d,),dimension_numbers=DN,feature_group_count=g)
    m2=mask[:,::2];h=cv(x,P['c0'],2)*m2;h,N['n0']=bn(h,P['g0'],P['b0'],S['n0'],m2,tr);h=jax.nn.relu(h)*m2
    for j in range(NB):
        r=dwc(h,P[f'd{j}'],DIL[j]);r=cv(r,P[f'p{j}'])*m2;r,N[f'n{j+1}']=bn(r,P[f'g{j+1}'],P[f'b{j+1}'],S[f'n{j+1}'],m2,tr);h=(h+P[f's{j}']*jax.nn.relu(r))*m2
    return cv(h,P['o'])+P['ob'],m2,N
BN=[(200,64),(300,40),(400,32),(560,20)]
def norm(f):
    f=f.astype(np.float32)/8;return (f-f.mean(0))/3.
def batch(ix,T,data,tr,rng):
    B=len(ix);x=np.zeros((B,T,40),np.float32);m=np.zeros((B,T,1),np.float32);L=np.zeros((B,56),np.int32);lp=np.ones((B,56),np.float32)
    for b,i in enumerate(ix):
        f,l=data[i];f=norm(f)
        if tr:
            f=f.copy()
            for _ in range(2):
                a=rng.integers(0,38);f[:,a:a+rng.integers(0,7)]=0
            for _ in range(2):
                a=rng.integers(0,len(f));f[a:a+rng.integers(0,12)]=0
            f+=rng.normal(0,.05,f.shape).astype(np.float32)
        x[b,:len(f)]=f;m[b,:len(f)]=1;L[b,:len(l)]=l;lp[b,:len(l)]=0
    return x,m,L,lp
def loss(P,S,x,m,L,lp):
    o,m2,N=net(P,S,x,m,True);l=optax.ctc_loss(o,1-m2[...,0],L,lp);return (l/jnp.maximum(1,(1-lp).sum(1))).mean(),N
rng=np.random.default_rng(0);P,S=init(jax.random.PRNGKey(0));print('params',sum(x.size for x in jax.tree.leaves(P)),flush=True)
def batches():
    by={T:[] for T,_ in BN}
    for i,(f,_) in enumerate(D):by[next(T for T,_ in BN if len(f)<=T)].append(i)
    o=[]
    for T,B in BN:
        a=np.array(by[T]);rng.shuffle(a);o+=[(T,a[i:i+B]) for i in range(0,len(a)-B+1,B)]
    rng.shuffle(o);return o
n=len(batches());sched=optax.warmup_cosine_decay_schedule(1e-4,3e-3,min(n//2,400),n*EP,1e-5);opt=optax.chain(optax.clip_by_global_norm(5.),optax.adamw(sched,weight_decay=1e-3));O=opt.init(P)
@jax.jit
def step(P,S,O,x,m,L,lp):
    (l,N),g=jax.value_and_grad(loss,has_aux=True)(P,S,x,m,L,lp);u,O=opt.update(g,O,P);return optax.apply_updates(P,u),N,O,l
ev=jax.jit(lambda P,S,x,m:net(P,S,x,m,False)[:2])
def ed(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p=d[:];d[0]=i
        for j,y in enumerate(b,1):d[j]=min(p[j]+1,d[j-1]+1,p[j-1]+(x!=y))
    return d[-1]
def per():
    e=t=0;ix=[i for i in range(len(H)) if len(H[i][0])<=560]
    for a in range(0,len(ix)-19,20):
        q=ix[a:a+20];x,m,L,_=batch(q,560,H,False,None);o,m2=ev(P,S,x,m);o=np.array(o).argmax(-1)
        for b,i in enumerate(q):
            s=o[b][:(len(H[i][0])+1)//2];r=[c for k,c in enumerate(s) if c and(k==0 or s[k-1]!=c)];e+=ed(r,list(H[i][1]));t+=len(H[i][1])
    return e/t
t=time.time()
for ep in range(EP):
    ls=[]
    for k,(T,ix) in enumerate(batches()):
        P,S,O,l=step(P,S,O,*batch(ix,T,D,True,rng));ls.append(l)
        if k%50==49:print(ep,k,n,round(float(np.mean(ls[-100:])),3),round(time.time()-t),flush=True)
    pickle.dump(jax.tree.map(np.asarray,(P,S)),open(OUT,'wb'));print('epoch',ep,'loss',round(float(np.mean(ls)),3),'sound error on unseen voices',round(per(),3),round(time.time()-t),flush=True)
