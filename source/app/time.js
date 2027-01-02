/* Your time: one bar for each day, week or month. The same picture shows minutes, XP, new words or rounds. Tap or slide along the bars to read one. */
const TIME=({$,S,esc,M,I,D,LG,LC,nd,kd,dnum,secs,mtxt,fmt,OT,stored})=>{
const RG=[['w','Week','Week','7 days'],['m','Month','Month','30 days'],['q','3M','3 months','3 months'],['h','6M','6 months','6 months'],['y','12M','12 months','12 months']],
 MT=[['t','Time','b'],['x','XP','y'],['w','New words','m'],['r','Rounds','q']],
 dt=(n,o)=>new Date(n*864e5).toLocaleDateString('en-GB',{timeZone:'UTC',...o}),mon=n=>n-(n+3)%7,ym=n=>{const d=new Date(n*864e5);return d.getUTCFullYear()*12+d.getUTCMonth()},m1=m=>Math.round(Date.UTC(Math.floor(m/12),m%12,1)/864e5),
 st=()=>S.tm??={r:'w',o:0,m:'t',s:-1};
const day=k=>{const q=D().q[k]||{};return{t:secs(k)/60,x:D().days[k]||0,w:q.w||0,r:q.r||0,g:q.e?1:0}},days=()=>[...new Set([...Object.keys(D().days),...Object.keys(D().q)])].filter(k=>{const d=day(k);return d.t>0||d.x>0}).sort();
const add=(o,d)=>{for(const k of['t','x','w','r'])o[k]+=d[k];o.g|=d.g;if(d.t>=.5||d.x>=10)o.n++;return o},nil=()=>({t:0,x:0,w:0,r:0,g:0,n:0});
/* The bars in a view: where each one starts and ends, and what it adds up to. o is how many screens back. */
function bars(r,o){const n=dnum(),b=[];if(r=='w'||r=='m'){const k=r=='w'?7:30,e=n-k*o;for(let i=k-1;i>=0;i--)b.push([e-i,e-i])}else if(r=='y'){const e=ym(n)-12*o;for(let i=11;i>=0;i--)b.push([m1(e-i),m1(e-i+1)-1])}else{const k=r=='q'?13:26,e=mon(n)-7*k*o;for(let i=k-1;i>=0;i--)b.push([e-7*i,e-7*i+6])}
 return b.map(([a,z])=>{const s=nil();for(let d=a;d<=Math.min(z,n);d++)add(s,day(kd(d)));return{a,z,...s}})}
const sum=b=>b.reduce((a,x)=>{for(const k of['t','x','w','r','n'])a[k]+=x[k];a.g|=x.g;return a},nil());
/* Whole minutes once it's worth counting, so a few seconds never reads as nothing. */
const mn=t=>t>0?Math.max(1,Math.round(t)):0,val=(m,v)=>m=='t'?mtxt(mn(v)):fmt(v),
 big=(m,v)=>m!='t'?fmt(v):(t=>t<60?`${t}<small>min</small>`:`${Math.floor(t/60)}<small>h</small>${t%60?` ${t%60}<small>min</small>`:''}`)(mn(v)),
 words=(m,v)=>m=='t'?mtxt(mn(v)):`${fmt(v)} ${m=='x'?'XP':m=='w'?v==1?'new word':'new words':v==1?'round':'rounds'}`;
const lean=(m,v)=>m=='x'?words(m,v):val(m,v);
const yr=n=>new Date(n*864e5).getUTCFullYear(),now=()=>yr(dnum()),
 span=(a,z)=>{const y=yr(z)!=now(),s=yr(a)!=yr(z);return`${dt(a,{day:'numeric',month:'short',...(s&&y?{year:'numeric'}:{})})} to ${dt(z,{day:'numeric',month:'short',...(y?{year:'numeric'}:{})})}`},
 name=(r,b)=>r=='w'||r=='m'?dt(b.a,{weekday:'long',day:'numeric',month:'long'}):r=='y'?dt(b.a,{month:'long',year:'numeric'}):span(b.a,b.z);
/* A top line that divides into two easy halves. */
function top(m,v){if(m=='t')return[10,20,30,60,120,240,360,480,600,720,960,1200,1800,2400,3600,4800,6000,9000,12000].find(x=>x>=v)||Math.ceil(v/12000)*12000;if(v<=4)return 4;for(let e=10;;e*=10)for(const k of[1,2,4,6])if(e*k>=v)return e*k}
const tick=(m,v)=>m=='t'?v<60?v+'m':v/60+'h':v>=1000?v/1000+'k':v;
const label=(r,b,i,B)=>{if(r=='w')return dt(b.a,{weekday:'short'});if(r=='m')return i%7==1?dt(b.a,{day:'numeric',month:'short'}):'';if(r=='y')return i%2?dt(b.a,{month:'short'}):'';const p=B[i-1];return p&&ym(b.z)!=ym(p.z)?dt(b.z,{month:'short'}):''};
const range=(r,B)=>r=='y'?`${dt(B[0].a,{month:'short',year:'numeric'})} to ${dt(B.at(-1).a,{month:'short',year:'numeric'})}`:span(B[0].a,Math.min(B.at(-1).z,dnum()));
const word=(r,o)=>o?'':r=='w'?'Last 7 days':r=='m'?'Last 30 days':'Last '+RG.find(a=>a[0]==r)[3];

function head(t,B){const r=t.r,T=sum(B),b=B[t.s];if(b){const d=b.a>dnum(),o=MT.filter(m=>m[0]!=t.m&&(b[m[0]]||m[0]!='w'));return{h:name(r,b),s:r=='w'||r=='m'?'':r=='y'?`${b.n} ${b.n==1?'day':'days'} played`:`A week, ${b.n} ${b.n==1?'day':'days'} played`,v:(b.g&&t.m=='t'?'~':'')+big(t.m,b[t.m]),p:d?'Still to come':b.x||b.t?o.map(m=>words(m[0],b[m[0]])).join(', '):'Nothing this '+(r=='y'?'month':r=='w'||r=='m'?'day':'week')}}
 const P=sum(bars(r,t.o+1)),c=T[t.m]-P[t.m],wh=RG.find(a=>a[0]==r)[3];
 return{h:word(r,t.o)||range(r,B),s:t.o?wh:range(r,B),v:(T.g&&t.m=='t'?'~':'')+big(t.m,T[t.m]),p:!T.n?'Nothing here yet':`${lean(t.m,Math.round(T[t.m]/T.n))} a day on the ${T.n==1?'1 day':T.n+' days'} you played${P.n>1&&T[t.m]&&Math.abs(c)>=1?`. ${lean(t.m,Math.abs(c))} ${c>0?'more':t.m=='w'||t.m=='r'?'fewer':'less'} than the ${wh} before.`:''}`}}
const say=(t,B)=>{const b=B[t.s];return b?`${name(t.r,b)}: ${words(t.m,b[t.m])}`:`${B.length} bars. Use the arrow keys to read them`};

function html(){const t=st(),B=bars(t.r,t.o),T=sum(B),d0=days()[0],m=MT.find(a=>a[0]==t.m),hi=top(t.m,Math.max(0,...B.map(b=>b[t.m]))),h=head(t,B),old=!!d0&&nd(d0)<B[0].a;
 return`<div class="seg" data-seg="tmr">${RG.map(a=>`<button data-tmr="${a[0]}" aria-pressed="${a[0]==t.r}" aria-label="${a[2]}"><i></i><span>${a[1]}</span></button>`).join('')}</div>
 <div class="tmh"><button data-tmo="1" aria-label="Earlier" ${old?'':'disabled'}>${I.go}</button><div><b id="tmn">${h.h}</b><span id="tmd">${h.s}</span></div><button data-tmo="-1" aria-label="Later" ${t.o?'':'disabled'}>${I.go}</button></div>
 <div class="tmv"><b id="tmv">${h.v}</b><p id="tmp">${h.p}</p></div>
 <div class="tch ${m[2]} ${B[t.s]?'on':''}" id="tch" style="--n:${B.length}" tabindex="0" role="slider" aria-label="${m[1]} by ${t.r=='y'?'month':t.r=='w'||t.r=='m'?'day':'week'}" aria-valuemin="1" aria-valuemax="${B.length}" aria-valuenow="${t.s+1||B.length}" aria-valuetext="${esc(say(t,B))}"><i style="bottom:100%"><b>${tick(t.m,hi)}</b></i><i style="bottom:50%"><b>${tick(t.m,hi/2)}</b></i>${B.map((b,i)=>`<span class="${i==t.s?'at':''}"><u style="height:${b[t.m]?Math.max(2,b[t.m]/hi*100):0}%"></u>${(l=>l?`<em class="${t.r=='w'?'wd':''}">${l}</em>`:'')(label(t.r,b,i,B))}</span>`).join('')}</div>
 <div class="tms">${MT.map(a=>`<button class="${a[2]}" data-tmm="${a[0]}" aria-pressed="${a[0]==t.m}"><span><i></i>${a[1]}</span><b>${T.g&&a[0]=='t'?'~':''}${val(a[0],T[a[0]])}</b></button>`).join('')}</div>
 ${facts()}
 <details class="acc"><summary><span>See it as a list</span></summary><div>${T.n?`<table class="tmt"><thead><tr><th>${t.r=='y'?'Month':t.r=='w'||t.r=='m'?'Day':'Week from'}</th><th>Time</th><th>XP</th><th>Words</th><th>Rounds</th></tr></thead><tbody>${B.filter(b=>b.n).reverse().map(b=>`<tr><td>${t.r=='y'?dt(b.a,{month:'short',year:'numeric'}):dt(b.a,{...(t.r=='w'||t.r=='m'?{weekday:'short'}:{}),day:'numeric',month:'short'})}</td><td>${b.g?'~':''}${mtxt(mn(b.t))}</td><td>${fmt(b.x)}</td><td>${b.w}</td><td>${b.r}</td></tr>`).join('')}</tbody></table>`:'<p class="soft">Nothing here yet.</p>'}</div></details>
 <p class="small soft">The clock runs while the app is open and stops a minute after your last tap.${Object.values(D().q).some(q=>q.e)?' A time with a ~ is worked out from your XP, for days before the clock started.':''}</p>`}

/* Everything so far, whichever view is open. */
function facts(){const K=days();if(!K.length)return'';const A=K.map(k=>({k,n:nd(k),...day(k)})),T=A.reduce((a,d)=>a+d.t,0),best=A.reduce((a,d)=>d.t>a.t?d:a),pick=f=>{const o={};for(const d of A){const g=f(d.n);o[g]=(o[g]||0)+d.t}return Object.entries(o).reduce((a,b)=>b[1]>a[1]?b:a)},bw=pick(mon),bm=pick(ym),x=A.reduce((a,d)=>d.x>a.x?d:a),L={};
 for(const l of[LG,...OT]){const o=l==LG?D():stored(l.sk);if(!o)continue;let t=0;for(const k in o.q||{})for(const i in o.q[k])if(i[0]=='z'||i=='e')t+=o.q[k][i]/60;if(t>=1)L[l.n]=(L[l.n]||0)+t}
 const N=Object.entries(L).sort((a,b)=>b[1]-a[1]),W=Array(7).fill(0);A.forEach(d=>W[(d.n+3)%7]+=d.t);const wm=Math.max(...W),sh=(n)=>dt(n,{weekday:'short',day:'numeric',month:'short',...(yr(n)!=now()?{year:'numeric'}:{})}),li=(a,b,c)=>`<li><span>${a}</span><b>${b}${c?` <span class="soft small" style="display:block;font-weight:400">${c}</span>`:''}</b></li>`;
 return`<section><h3>All your ${LG.n}</h3><ul class="kv" style="margin-top:8px">${li('Time in total',mtxt(mn(T)))}${li('Days played',fmt(K.length),K.length>1?'since '+sh(A[0].n):'')}${best.t?li('Longest day',mtxt(mn(best.t)),sh(best.n)):''}${K.length>7?li('Best week',mtxt(mn(bw[1])),'from '+sh(+bw[0])):''}${K.length>20&&new Set(A.map(d=>ym(d.n))).size>1?li('Best month',mtxt(mn(bm[1])),dt(m1(+bm[0]),{month:'long',year:'numeric'})):''}${li('Most XP in a day',fmt(x.x)+' XP',sh(x.n))}</ul></section>
 ${K.length>6&&wm?`<section><h3>You learn most on ${['Mondays','Tuesdays','Wednesdays','Thursdays','Fridays','Saturdays','Sundays'][W.indexOf(wm)]}</h3><div class="tmw">${W.map((v,i)=>`<div class="${v==wm?'top':''}"><span>${['Mon','Tue','Wed','Thu','Fri','Sat','Sun'][i]}</span><i style="width:${v/wm*100}%"></i><b>${mtxt(mn(v))}</b></div>`).join('')}</div></section>`:''}
 ${N.length>1?`<section><h3>Every language</h3><ul class="kv" style="margin-top:8px">${N.map(a=>li(a[0],mtxt(mn(a[1])))).join('')}${li('Together',mtxt(mn(N.reduce((a,b)=>a+b[1],0))))}</ul></section>`:''}`}

const hs=()=>[...document.querySelectorAll('#tch u')].map(e=>parseFloat(e.style.height)||0);
/* Redraws in place. The same bars grow or shrink to their new height; a new set rises from the line. */
function draw(keep){const v=$('view'),y=$('main').scrollTop,a=hs(),open=v.querySelector('details.acc')?.open;v.innerHTML=html();if(open)v.querySelector('details.acc').open=true;$('main').scrollTop=y;const U=[...v.querySelectorAll('#tch u')],b=hs();
 U.forEach((e,i)=>{const from=keep&&a.length==b.length?a[i]:0;if(b[i]&&from!=b[i])M.an(e,[{height:from+'%'},{height:b[i]+'%'}],{duration:340})});live()}
function pickBar(i){const t=st(),B=bars(t.r,t.o);if(i===t.s)return;t.s=i;const h=head(t,B),c=$('tch');$('tmn').textContent=h.h;$('tmd').textContent=h.s;$('tmv').innerHTML=h.v;$('tmp').textContent=h.p;c.classList.toggle('on',i>=0);[...c.querySelectorAll('span')].forEach((e,j)=>e.classList.toggle('at',j==i));c.setAttribute('aria-valuenow',i+1||B.length);c.setAttribute('aria-valuetext',say(t,B))}
/* A finger can slide along the bars. Tapping the same one again goes back to the total. */
function live(){const c=$('tch');if(!c||c.live)return;c.live=1;let was=null;const at=e=>{const r=c.getBoundingClientRect(),n=c.querySelectorAll('span').length;return Math.max(0,Math.min(n-1,Math.floor((e.clientX-r.left)/r.width*n)))};
 c.addEventListener('pointerdown',e=>{was=st().s;pickBar(at(e));c.moved=0;c.down=at(e)});
 c.addEventListener('pointermove',e=>{if(was===null||e.pointerType=='mouse'&&!e.buttons)return;const i=at(e);if(i!=c.down)c.moved=1;pickBar(i)});
 const up=e=>{if(was===null)return;if(e.type=='pointerup'&&!c.moved&&was==c.down)pickBar(-1);was=null};c.addEventListener('pointerup',up);c.addEventListener('pointercancel',up);
 c.addEventListener('keydown',e=>{const n=c.querySelectorAll('span').length,s=st().s,k={ArrowLeft:s<0?n-1:Math.max(0,s-1),ArrowRight:s<0?0:Math.min(n-1,s+1),Home:0,End:n-1,Escape:-1}[e.key];if(k===undefined)return;e.preventDefault();pickBar(k)})}
function click(d){const t=st();if(d.tmr){if(d.tmr==t.r)return;t.r=d.tmr;t.o=0;t.s=-1;draw();M.slide('tmr',document.querySelector('[data-seg=tmr] [aria-pressed=true]>i'))}else if(d.tmo){t.o=Math.max(0,t.o+ +d.tmo);t.s=-1;draw()}else if(d.tmm&&d.tmm!=t.m){t.m=d.tmm;draw(1)}}
return{html,click,live}};
