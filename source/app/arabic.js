/* Arabic sounds. Turns Arabic written with its vowel marks into our letters (shukran), then into how you'd say it in English (SHOOK-ran).
   Moroccan words, and a few general ones that don't follow the rules, come from a list that source/ar/make.py writes (AR.MO and AR.AO). */
const ARS=(()=>{
const C={ب:'b',ت:'t',ث:'th',ج:'j',ح:'ḥ',خ:'kh',د:'d',ذ:'dh',ر:'r',ز:'z',س:'s',ش:'sh',ص:'ṣ',ض:'ḍ',ط:'ṭ',ظ:'ẓ',ع:'ʿ',غ:'gh',ف:'f',ق:'q',ك:'k',ل:'l',م:'m',ن:'n',ه:'h',و:'w',ي:'y',پ:'p',ڤ:'v',گ:'g',ڭ:'g',چ:'ch',ء:'ʾ',ؤ:'ʾ',ئ:'ʾ',أ:'ʾ',إ:'ʾ'};
const MK=/[\u064b-\u065f\u0670\u0640]/g,SUN='تثدذرزسشصضطظلن',V={'\u064e':'a','\u0650':'i','\u064f':'u'},TN={'\u064b':'an','\u064d':'in','\u064c':'un'};
const ZW='\u2063',isM=t=>t.includes(ZW),strip=s=>s.replace(MK,'').replaceAll(ZW,''),pun=s=>s.replace(/[.,!?،؛؟…“”"():]/g,'');
/* one written word. prev: does the word before it end in a vowel? */
function word(w,prev){w=pun(w).replaceAll(ZW,'');if(!w)return'';const a=[...w.normalize('NFC')];let r='',i=0,last='';
 const marks=j=>{let m='';while(j<a.length&&/[\u064b-\u065f\u0670]/.test(a[j]))m+=a[j++];return[m,j]};
 const bareW=strip(w),K={'الله':prev?'llāh':'allāh','لله':'lillāh','والله':'wallāh'}[bareW];if(K)return K;
 let pre='';const pm=w.match(/^([وفبلك])[\u064e\u0650](?=ا(ل|س[\u0652]))/u);
 if(pm||/^ال/.test(bareW)||/^لل/.test(bareW)&&0){ /* the */
  if(pm){pre=C[pm[1]]+(w[1]=='\u0650'?'i':'a');i=2}
  if(a[i]=='ا'&&a[i+1]=='ل'){i+=2;let [,j]=marks(i);i=j;const c=a[i],n=a[i+1]=='\u0651'||a[i+2]=='\u0651',l=SUN.includes(c)&&n?C[c]:'l';r=(pm||prev?'':'a')+l+'-';if(SUN.includes(c)&&n){const [m,k]=marks(i+1);r+=l+vow(m);i=k;last=V[m.replace('\u0651','')]||''}}
 }
 function vow(m){for(const c of m){if(V[c])return V[c];if(TN[c])return TN[c];if(c=='\u0670')return'ā'}return''}
 const long=(c,l)=>{const x=r.at(-1);if(x==l){r=r.slice(0,-1)+c;return 1}return 0};
 for(;i<a.length;){const c=a[i],[m,j]=marks(i+1);const sh=m.includes('\u0651'),v=vow(m),st=!r||r.endsWith('-');
  if(c=='آ'){r+=(st?'':'ʾ')+'ā'}
  else if(c=='ا'){if(st){r+=prev&&!r?'':(v||'i')}else if(m.includes('\u064b'))r+=r.endsWith('an')?'':'an';else if(!long('ā','a')&&!/an$/.test(r)&&!r.endsWith('ā'))r+='ā'}
  else if(c=='ى'){if(m.includes('\u064b'))r+='an';else if(!long('ā','a')&&!r.endsWith('ā')&&!r.endsWith('an'))r+='ā'}
  else if(c=='ة'){const at=r.endsWith('a');if(v)r+=(at?'':'a')+'t'+v;else r+=at||r.endsWith('ā')?'':'a'}
  else if((c=='و'||c=='ي')&&!v&&!sh&&!m.includes('\u0652')&&!st&&(c=='و'?long('ū','u'):long('ī','i'))){}
  else if((c=='و'||c=='ي')&&!v&&!sh&&!m.includes('\u0652')&&!st&&!/[aāuiūī]$/.test(r)){r+=c=='و'?'ū':'ī'}
  else{let x=C[c];if(x===undefined){if(!/[\u064b-\u065f\u0670\u0640]/.test(c))r+=c;i=j;continue}if(st&&x=='ʾ')x='';r+=(sh?x:'')+x+v}
  i=j}
 return pre+r}
const split=t=>t.split(/\s+/).filter(Boolean),endV=s=>/[aiuāīū]$/.test(s);
const key=w=>pun(w).replace(/\u0640/g,'');
/* Everything said in order, left to right: words in, [sound, say] out. */
function line(t,L){const W=split(t),out=[];let prev=0;for(let i=0;i<W.length;i++){let w=W[i];if(/^وَ[،.؟!]?$/.test(w)&&W[i+1]){out.push({w,s:'wa',y:'wa'});prev=1;continue}
  let k=key(w),h=L?.[k];if(!h&&!/[\u064b-\u065f\u0670]/.test(w)){const v=L?.$v?.(strip(k));if(v){w=w.replace(pun(w),v);k=key(w);h=L?.[k]}}let s,y;if(h){s=h[0];y=h[1];if(h[2]&&prev){s=h[2];y=h[3]||say(s)}}else{s=/[\u064b-\u065f\u0670]/.test(w)||/^[وفي]+$/.test(w)?word(w,prev):'';
   y=s?say(s):''}
  const last=w!=k?w.replace(/^[^،.؟!؛…]*/,'').replace('،',',').replace('؟','?').replace('؛',';'):'';const em=s.match(/^(sh|th|dh|[dlnrstzṣḍṭẓ])-/),pv=out.at(-1);
  if(em&&pv?.y&&prev){const c=ON[em[1]]||em[1];pv.y=pv.y.replace(/(ah|aa)$|(ee)$|(oo)$|(AH|AA)$|(EE)$/,(m,a,e,o,A,E)=>(a?'a':e?'i':o?'oo':A?'A':'I')+(A||E?c.toUpperCase():c));y=y.slice(y.indexOf('-')+1)}
  out.push({w,s,y,p:last});prev=s&&endV(s)&&!last?1:0}
 return out}
const join=(a,f)=>{let o='';a.forEach((x,i)=>{if(!x[f])return;o+=(o?' ':'')+x[f]+(x.p||'')});return o};
/* How to say it. Stress falls on the last heavy part of the word, which goes in capitals. */
const ON={ḥ:'h',ṣ:'s',ḍ:'d',ṭ:'t',ẓ:'z',q:'k',dh:'th',ʿ:'',ʾ:''},NU={a:'a',ā:'aa',i:'i',ī:'ee',u:'oo',ū:'oo'};
function say(s){return s.split(' ').map(w=>{const P=w.split('-'),b=P.pop();let pre=P.join('-');const u=b.match(/sh|kh|gh|th|dh|ch|./gu)||[];const S=[];let c=[];const isV=x=>/^[aiuāīū]$/.test(x);
  for(let i=0;i<u.length;i++){const x=u[i];if(isV(x)){S.push({o:c.at(-1)??'',v:x,c:[]});if(c.length>1)(S.at(-2)?S.at(-2).c:S[0].pre=c.slice(0,-1)).push?.(...(S.at(-2)?c.slice(0,-1):[]));c=[]}else c.push(x)}
  if(!S.length)return w;S.at(-1).c.push(...c);
  const n=S.length,hv=x=>/[āīū]/.test(x.v)||x.c.length>0,sup=x=>/[āīū]/.test(x.v)&&x.c.length>0||x.c.length>1;let k=n==1?0:sup(S[n-1])?n-1:hv(S[n-2])?n-2:Math.max(0,n-3);
  const o=S.map((x,i)=>{const on=x.o in ON?ON[x.o]:x.o,fin=i==n-1;let v=NU[x.v],cd=x.c.slice();if(fin&&cd.length>1&&cd.at(-1)==cd.at(-2))cd.pop();if(x.v=='a'&&cd[0]=='y'){v='ay';cd.shift()}else if(x.v=='a'&&cd[0]=='w'){v='ow';cd.shift()}else if(x.v=='i'&&cd[0]=='y'){v='ee';cd.shift()}else if(x.v=='u'&&cd[0]=='w'){v='oo';cd.shift()}
    if(fin&&!cd.length){if(x.v=='a'||x.v=='ā')v=n==1&&x.v=='ā'?'aa':'ah';if(x.v=='i')v='ee'}
    const q=cd.map((z,j)=>z=='ʿ'||z=='ʾ'?(fin&&j==cd.length-1?'':'’'):z in ON?ON[z]:z).join('');let t=(x.pre||[]).map(z=>z in ON?ON[z]:z).join('')+on+v+q;if(t=='laa'&&n==1)t='laa';return(n>1||pre)&&i==k?t.toUpperCase():t});
  const r=o.join('-');return(pre?pre.split('-').map(z=>[...z].map(y=>y in ON?ON[y]||'':({ā:'aa',ī:'ee',ū:'oo'})[y]||y).join('')).join('-')+'-':'')+r}).join(' ')}
/* Comparing what was said: no vowel marks, one way of writing each letter that gets mixed up. */
const flat=s=>strip(s.normalize('NFC')).replace(/[أإآٱ]/g,'ا').replace(/ى/g,'ي').replace(/ة/g,'ه').replace(/ؤ/g,'و').replace(/ئ/g,'ي').replace(/ء/g,'').replace(/[ڭگ]/g,'ك').replace(/[^\u0621-\u064a\d\sa-z]/gi,'').trim();
const lat=s=>s.toLowerCase().replace(/3/g,'').replace(/7/g,'h').replace(/9/g,'q').replace(/[ʿʾ’'‘`-]/g,'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/([a-z])\1+/g,'$1').replace(/ou|oo/g,'u').replace(/ee/g,'i').replace(/ch/g,'sh').replace(/o/g,'u').replace(/e/g,'a');
/* Moroccan words carry an invisible mark, so they get their own sound. mk puts it on. */
const mk=t=>t.split(/(\s+)/).map(w=>/[\u0621-\u064a]/.test(w)&&!isM(w)?ZW+w:w).join('');
/* How it looks on screen. “And”, and Moroccan “to” and “in”, join on to the next word. Moroccan is shown with no vowel marks, as people write it. */
const show=t=>{if(isM(t))t=t.replace(/\u2063[^\s]+/g,w=>w.replace(/[\u064b-\u0652\u0640]/g,'')).replace(/(^|\s)\u2063ل \u2063ال/g,'$1لل').replace(/(^|\s)\u2063([ولف]) \u2063(?=\S)/g,'$1$2').replaceAll(ZW,'');return t.replace(/(^|\s)(وَ) (?=\S)/g,'$1$2')};
/* What the voice reads: vowel marks stay in, so it says the word this way and no other. */
const voice=t=>t.replaceAll(ZW,'').replace(/(^|\s)(ل)\u0652? ال/g,'$1لل').replace(/(^|\s)([ولف][\u064e\u064f\u0652]?) (?=\S)/g,'$1$2');
/* A word in beats: shuk, ran. */
const syl=s=>s.split(/[\s-]+/).filter(Boolean).flatMap(b=>{const u=b.match(/sh|kh|gh|th|dh|ch|./gu)||[],V=/^[aiuāīūeo]$/,o=[];let c=[];for(const x of u){if(V.test(x)){const on=c.pop()||'';if(o.length)o[o.length-1]+=c.join('');else if(c.length)o.push(c.join('')+on),0;if(!o.length||o.length&&!(o.length==1&&!/[aiuāīūeo]/.test(o[0])))o.push(on+x);else o[0]+=x;c=[]}else c.push(x)}if(c.length)o.length?o[o.length-1]+=c.join(''):o.push(c.join(''));return o});
/* “the” on the front of a word, with its letter doubled where the l disappears. */
const the=w=>{if(/^ال/.test(strip(w))||/\s/.test(w))return w;const c=w[0];return SUN.includes(c)?'ال'+c+'\u0651'+w.slice(1).replace(/^\u0651/,''):'الْ'+w};
/* ---------- was it said? Letters that sound close, or that phones swap, count as the same. */
const near=(a,b)=>{if(a==b)return 1;const n=a.length,m=b.length;if(Math.abs(n-m)>2||Math.min(n,m)<3)return 0;const d=Array.from({length:n+1},(_,i)=>[i]);for(let j=0;j<=m;j++)d[0][j]=j;for(let i=1;i<=n;i++)for(let j=1;j<=m;j++)d[i][j]=Math.min(d[i-1][j]+1,d[i][j-1]+1,d[i-1][j-1]+(a[i-1]==b[j-1]?0:1));return d[n][m]<=(Math.max(n,m)>5?2:1)?1:0};
const loose=s=>flat(s).replace(/[طت]/g,'ت').replace(/[ضدظذ]/g,'د').replace(/[صسث]/g,'س').replace(/[قك]/g,'ك').replace(/[حه]/g,'ه').replace(/[عا]/g,'ا').replace(/ا+/g,'ا').replace(/^ال(?=..)/,'');
function match(want,got,L){const A=split(want),G=split(got.normalize('NFC')),ar=/[\u0621-\u064a]/.test(got),S=line(want,L);let at=0;return A.map((w,i)=>{const c=pun(w);if(/^[ولف][\u064b-\u0652]?$/.test(strip(c))&&A[i+1])return[c,1];const f=ar?loose(c):lat(S[i]?.s||''),f2=ar?'':lat(S[i]?.y||'');if(!f)return[c,1];
 for(let j=at;j<Math.min(G.length,at+4);j++){const g=ar?loose(G[j]):lat(G[j]);for(const x of[g,ar?g.replace(/^[وفبل](?=..)/,''):g.replace(/^(al|wa|l)(?=..)/,''),(ar?g+loose(G[j+1]||''):g+lat(G[j+1]||''))])if(x&&(near(f,x)||f2&&near(f2,x))){at=j+(x.length>g.length?2:1);return[c,1]}}
 return[c,0,'']})}
return{word,line,join,say,strip,pun,key,flat,lat,split,ZW,isM,mk,show,voice,syl,the,match}})();
if(typeof module!='undefined')module.exports=ARS;
