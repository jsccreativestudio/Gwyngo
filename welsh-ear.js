/* A small listener for Welsh, because phones haven't got one. It hears which sounds were said, and compares them with the line you were repeating.
   Everything happens on the phone. What you said is kept until you say the next thing, and never saved or sent.
   It was taught with computer voices by source/cy/ear, and it's deliberately forgiving. */
const CYE=(()=>{
const C='_pbtdkgfvTDsShxLmnNlrjwaeiou@',NEAR={L:'LlTShsxf',x:'xkhg',T:'TfDt',D:'DvTdnl',r:'rl',N:'Nng','@':'@aeiou',a:'a@eo',e:'e@ia',i:'i@ej',o:'o@ua',u:'u@ow',w:'wuo',j:'ji',h:'hx',v:'vfbD',f:'fvT',S:'Ssj',s:'sSTz',b:'bpmv',p:'pb',d:'dtD',t:'tdT',g:'gk',k:'kgx',m:'mnb',n:'nmN',l:'lLr'};
const SET=Object.fromEntries(Object.entries(NEAR).map(([k,v])=>[k,[...v].map(x=>C.indexOf(x)).filter(x=>x>0)]));
/* How far a word's sounds may be from a perfect match. Tested on 800 clips of voices it had never met, and on 40 recordings of real people: a line said right passes about 19 times in 20, and a different line hardly ever does.
   If the whole line is a poor match, it was probably something else, so each word has to be closer. */
const LIMIT=(line,n)=>line<1.7?n<2?5.7:n==2?4.5:3:1.2;   // n: how many sounds are in the word. Short ones are the hardest to hear
let M=null,ready=null,last=null,now=null,n=0;
/* ---------- the model ---------- */
const load=()=>ready??=fetch('cy-ear.bin').then(r=>{if(!r.ok)throw Error('ear');return r.arrayBuffer()}).then(b=>{const v=new DataView(b),l=v.getUint32(0,true),h=JSON.parse(new TextDecoder().decode(new Uint8Array(b,4,l))),at=4+l,m={};
 for(const [k,s,t,o] of h.t){const z=s.reduce((a,b)=>a*b,1),ch=s.at(-1)||1;if(t=='q'){const sc=new Float32Array(b.slice(at+o,at+o+ch*4)),q=new Int8Array(b,at+o+ch*4,z),f=new Float32Array(z);for(let i=0;i<z;i++)f[i]=q[i]*sc[i%ch];m[k]=f}else m[k]=new Float32Array(b.slice(at+o,at+o+z*4))}m.nb=h.nb;m.dil=h.dil;m.ch=m.c0b.length;M=m}).catch(e=>{ready=null;throw e});
/* out += x . w, for T rows */
const mul=(x,w,I,O,T,out)=>{for(let t=0;t<T;t++){const a=t*I,b=t*O;for(let i=0;i<I;i++){const v=x[a+i];if(!v)continue;const c=i*O;for(let o=0;o<O;o++)out[b+o]+=v*w[c+o]}}};
/* mel frames (T by 40, evened out) to how likely each sound is, every 20 ms */
function net(x,T){const H=M.ch,T2=(T+1)>>1,h=new Float32Array(T2*H);for(let k=0;k<5;k++){const s=new Float32Array(T2*40);for(let t=0;t<T2;t++){const q=2*t+k-2;if(q>=0&&q<T)s.set(x.subarray(q*40,q*40+40),t*40)}mul(s,M.c0.subarray(k*40*H,(k+1)*40*H),40,H,T2,h)}
 for(let i=0;i<h.length;i++){const v=h[i]+M.c0b[i%H];h[i]=v>0?v:0}
 for(let j=0;j<M.nb;j++){const d=M.dil[j],w=M['d'+j],r=new Float32Array(T2*H),o=new Float32Array(T2*H),b=M['pb'+j],s=M['s'+j][0];for(let t=0;t<T2;t++)for(let k=0;k<7;k++){const q=t+(k-3)*d;if(q<0||q>=T2)continue;const a=q*H,c=t*H,e=k*H;for(let i=0;i<H;i++)r[c+i]+=h[a+i]*w[e+i]}
  mul(r,M['p'+j],H,H,T2,o);for(let t=0;t<T2;t++)for(let i=0;i<H;i++){const v=o[t*H+i]+b[i];if(v>0)h[t*H+i]+=s*v}}
 const N=C.length,z=new Float32Array(T2*N);mul(h,M.o,H,N,T2,z);for(let t=0;t<T2;t++){let m=-1e9,q=0;for(let i=0;i<N;i++){z[t*N+i]+=M.ob[i];m=Math.max(m,z[t*N+i])}for(let i=0;i<N;i++)q+=Math.exp(z[t*N+i]-m);q=m+Math.log(q);for(let i=0;i<N;i++)z[t*N+i]-=q}return[z,T2]}
/* ---------- sound to mel frames ---------- */
const F=512,HOP=160,WIN=Float32Array.from({length:400},(_,i)=>.5-.5*Math.cos(2*Math.PI*i/400)),BANK=(()=>{const m=f=>1127*Math.log(1+f/700),a=m(80),b=m(7600),p=Array.from({length:42},(_,i)=>700*(Math.exp((a+(b-a)*i/41)/1127)-1)/16000*F);return Array.from({length:40},(_,i)=>{const o=[];for(let k=0;k<=F/2;k++){const v=Math.min((k-p[i])/(p[i+1]-p[i]),(p[i+2]-k)/(p[i+2]-p[i+1]));if(v>0)o.push([k,v])}return o})})();
const COS=Float32Array.from({length:F/2},(_,i)=>Math.cos(2*Math.PI*i/F)),SIN=Float32Array.from({length:F/2},(_,i)=>-Math.sin(2*Math.PI*i/F)),REV=Uint16Array.from({length:F},(_,i)=>{let r=0;for(let b=0;b<9;b++)r|=(i>>b&1)<<8-b;return r});
function fft(re,im){for(let i=0;i<F;i++){const j=REV[i];if(j>i){let t=re[i];re[i]=re[j];re[j]=t;t=im[i];im[i]=im[j];im[j]=t}}for(let s=2;s<=F;s*=2){const h=s/2,st=F/s;for(let i=0;i<F;i+=s)for(let k=0;k<h;k++){const c=COS[k*st],d=SIN[k*st],a=i+k,b=a+h,x=re[b]*c-im[b]*d,y=re[b]*d+im[b]*c;re[b]=re[a]-x;im[b]=im[a]-y;re[a]+=x;im[a]+=y}}}
function mel(x){const T=1+Math.floor((x.length-400)/HOP),o=new Float32Array(T*40),re=new Float32Array(F),im=new Float32Array(F);for(let t=0;t<T;t++){re.fill(0);im.fill(0);for(let i=0;i<400;i++)re[i]=x[t*HOP+i]*WIN[i];fft(re,im);for(let b=0;b<40;b++){let s=0;for(const [k,v] of BANK[b])s+=(re[k]*re[k]+im[k]*im[k])*v;o[t*40+b]=Math.max(-127,Math.min(127,Math.trunc(Math.log(s+1e-6)*8)))/8}}
 for(let b=0;b<40;b++){let s=0;for(let t=0;t<T;t++)s+=o[t*40+b];s/=T;for(let t=0;t<T;t++)o[t*40+b]=(o[t*40+b]-s)/3}return[o,T]}
/* ---------- how close each word was ---------- */
/* The best way to fit the line's sounds, in order, onto what was heard. Each word is then scored by how much worse its sounds are than the best guess at that moment. */
function fit(z,T,W){const N=C.length,ph=W.flatMap((w,i)=>[...w].map(c=>[c,i])),n=ph.length,S=2*n+1;if(!n||T<n)return null;const E=new Float32Array(S*T),V=new Float32Array(S),U=new Float32Array(S),B=new Uint8Array(S*T);
 for(let t=0;t<T;t++){let m=-1e9;for(let i=0;i<N;i++)m=Math.max(m,z[t*N+i]);for(let s=0;s<S;s++){if(s%2==0){E[s*T+t]=z[t*N]-m;continue}const c=ph[s>>1][0];let q=-1e9;for(const i of SET[c])q=Math.max(q,z[t*N+i]);E[s*T+t]=Math.max(z[t*N+C.indexOf(c)],q-.6)-m}}
 V.fill(-1e9);V[0]=E[0];V[1]=E[T];for(let t=1;t<T;t++){for(let s=0;s<S;s++){let b=V[s],j=0;if(s&&V[s-1]>b){b=V[s-1];j=1}if(s%2&&s>2&&ph[s>>1][0]!=ph[(s>>1)-1][0]&&V[s-2]>b){b=V[s-2];j=2}U[s]=b+E[s*T+t];B[s*T+t]=j}V.set(U)}
 const line=-Math.max(V[S-1],V[S-2])/n;let s=V[S-1]>V[S-2]?S-1:S-2;const L=W.map(()=>0);for(let t=T-1;t>=0;t--){if(s%2)L[ph[s>>1][1]]-=E[s*T+t];s-=B[s*T+t]}return[L.map((x,i)=>x/Math.max(1,W[i].length)),line]}
async function score(pcm,text){await load();await CYV.load();const W=CYV.sounds(text);if(!W)return null;const [x,T]=mel(pcm),[z,T2]=net(x,T),f=fit(z,T2,W);if(!f)return W.map(()=>0);CYE.last=f;return f[0].map((v,i)=>v<LIMIT(f[1],W[i].length)?1:0)}
/* ---------- the microphone ---------- */
const AC=window.AudioContext||window.webkitAudioContext,OC=window.OfflineAudioContext||window.webkitOfflineAudioContext;let off=false;
const ok=()=>!off&&!!(window.__solo&&AC&&OC&&navigator.mediaDevices?.getUserMedia&&window.isSecureContext);
async function to16(x,rate){if(rate==16000)return x;const o=new OC(1,Math.ceil(x.length*16000/rate),16000),b=o.createBuffer(1,x.length,rate);b.copyToChannel(x,0);const s=o.createBufferSource();s.buffer=b;s.connect(o.destination);s.start();return(await o.startRendering()).getChannelData(0)}
/* Listens until you've stopped talking for a moment, then hands over what you said. Hands over nothing if it was quiet. */
async function start(done){stop(1);let st;try{st=await navigator.mediaDevices.getUserMedia({audio:{channelCount:1,echoCancellation:false,noiseSuppression:true,autoGainControl:true}})}catch(e){if(/NotAllowed|NotFound|Security|NotSupported/.test(e?.name))off=true;throw e}
 const ctx=new AC(),src=ctx.createMediaStreamSource(st),p=ctx.createScriptProcessor(2048,1,1),all=[];if(ctx.state=='suspended')await ctx.resume().catch(()=>{});let base=.004,heard=0,quiet=0,len=0,t0=0;const rate=ctx.sampleRate;
 const me=now={end(skip){if(now!=me)return;now=null;p.onaudioprocess=null;try{src.disconnect();p.disconnect()}catch(e){}st.getTracks().forEach(t=>t.stop());const x=new Float32Array(len);let a=0;for(const b of all){x.set(b,a);a+=b.length}ctx.close().catch(()=>{});if(skip)return;if(heard<2)return done(null);to16(x,rate).then(y=>{const r=trim(y);last=r;n++;done(r)},()=>done(null))}};
 p.onaudioprocess=e=>{const x=e.inputBuffer.getChannelData(0).slice();all.push(x);len+=x.length;let s=0;for(const v of x)s+=v*v;s=Math.sqrt(s/x.length);const t=len/rate;if(t<.25){base=Math.max(.0015,Math.min(.02,s));return}const on=s>Math.max(.006,base*2.6);if(on){heard++;quiet=0;t0||=t}else{quiet+=x.length/rate;if(!heard)base=base*.9+s*.1}if(heard>1&&quiet>1.15||t>9||!heard&&t>6)me.end()};src.connect(p);p.connect(ctx.destination)}
/* Takes the silence off both ends, but leaves a little. */
function trim(x){const B=320,r=[];for(let i=0;i+B<=x.length;i+=B){let s=0;for(let j=0;j<B;j++)s+=x[i+j]**2;r.push(Math.sqrt(s/B))}const m=Math.max(...r,1e-6)*.06,a=r.findIndex(v=>v>m),b=r.length-[...r].reverse().findIndex(v=>v>m);return x.slice(Math.max(0,(a-10)*B),Math.min(x.length,(b+12)*B))}
function stop(skip){now?.end(skip===1)}
/* Plays you back to yourself. */
function wav(x){const b=new ArrayBuffer(44+x.length*2),v=new DataView(b),s=(o,t)=>[...t].forEach((c,i)=>v.setUint8(o+i,c.charCodeAt(0)));let m=1e-3;for(const q of x)m=Math.max(m,Math.abs(q));const k=Math.min(8,.9/m);s(0,'RIFF');v.setUint32(4,36+x.length*2,true);s(8,'WAVEfmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,16000,true);v.setUint32(28,32000,true);v.setUint16(32,2,true);v.setUint16(34,16,true);s(36,'data');v.setUint32(40,x.length*2,true);for(let i=0;i<x.length;i++)v.setInt16(44+i*2,Math.max(-1,Math.min(1,x[i]*k))*32767,true);return new Blob([b],{type:'audio/wav'})}
const play=()=>last&&CYV.blob(wav(last));
return{ok,load,start,stop,score,play,get id(){return n},_:{mel,net,fit,wav,get pcm(){return last}}}})();
window.CYE=CYE;
