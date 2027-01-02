/* Which language the app teaches. Everything that differs between languages sits here or in that language's own word files; every screen is shared.
   To add a language: make its word file (like ja.js), add an entry to LGS, and list it in LANGS. Progress is kept apart for each one. */
const LANGS=[['es','Spanish','ñ'],['ja','Japanese','あ'],['ar','Arabic','ع'],['cy','Welsh','ŵ']];   // a 1 on the end means not ready yet
const LKEY='es-lang',LNOW=(()=>{try{return localStorage.getItem(LKEY)}catch(e){return null}})();

/* ---------- Japanese letters ---------- */
const RO=(()=>{const o={},add=(k,r)=>k.split(' ').forEach((x,i)=>o[x]=r.split(' ')[i]);
add('あ い う え お か き く け こ さ し す せ そ た ち つ て と な に ぬ ね の は ひ ふ へ ほ ま み む め も や ゆ よ ら り る れ ろ わ を ん が ぎ ぐ げ ご ざ じ ず ぜ ぞ だ ぢ づ で ど ば び ぶ べ ぼ ぱ ぴ ぷ ぺ ぽ ゔ','a i u e o ka ki ku ke ko sa shi su se so ta chi tsu te to na ni nu ne no ha hi fu he ho ma mi mu me mo ya yu yo ra ri ru re ro wa o n ga gi gu ge go za ji zu ze zo da ji zu de do ba bi bu be bo pa pi pu pe po vu');
for(const [k,r] of Object.entries({き:'ky',し:'sh',ち:'ch',に:'ny',ひ:'hy',み:'my',り:'ry',ぎ:'gy',じ:'j',ぢ:'j',び:'by',ぴ:'py'}))for(const [s,v] of [['ゃ','a'],['ゅ','u'],['ょ','o']])o[k+s]=r+v;
add('しぇ じぇ ちぇ てぃ でぃ とぅ どぅ ふぁ ふぃ ふぇ ふぉ うぃ うぇ うぉ ゔぁ ゔぃ ゔぇ ゔぉ でゅ つぁ いぇ','she je che ti di tu du fa fi fe fo wi we wo va vi ve vo dyu tsa ye');return o})();
const hira=s=>s.replace(/[ァ-ヶ]/g,c=>String.fromCharCode(c.charCodeAt(0)-96));
/* Words whose last は is said “wa”, and verbs whose う is a beat of its own rather than a long o. */
const WA=/^(こんにちは|こんばんは|では|それでは|じつは|とは|には)$/,OU=/^(おもう|かよう|さそう|ひろう|まよう|おう|とう|あらそう|うたう|はらう)$/,LONG={a:'ā',i:'ī',u:'ū',e:'ē',o:'ō'};
function roma(w){const p=w.replace(/[。、？！…「」]/g,''),h=hira(p);if(h=='は')return'wa';if(h=='へ')return'e';if(h=='を')return'o';const wa=WA.test(h),ou=OU.test(h);let r='',d=0,pn=0;const n=h.length;
 for(let i=0;i<n;i++){const c=h[i];if(c=='っ'){d=1;continue}if(c=='ー'){const l=r.at(-1);if(LONG[l])r=r.slice(0,-1)+LONG[l];continue}let x=i+1<n&&RO[h.slice(i,i+2)];if(x)i++;else x=RO[c];if(!x){r+=c;d=pn=0;continue}if(wa&&i==n-1)x='wa';
  if(d){r+=x.startsWith('ch')?'t':/^[a-z]/.test(x)&&!/^[aiueo]/.test(x)?x[0]:'';d=0}
  if(pn&&/^[aiueoy]/.test(x))r+='\'';pn=c=='ん';
  const l=r.at(-1);if(x=='u'&&(l=='o'||l=='u')&&!(ou&&i==n-1)){r=r.slice(0,-1)+LONG[l]}else if(x=='o'&&l=='o')r=r.slice(0,-1)+'ō';else r+=x}
 return r}
/* How to say it, spelled the way English reads. Japanese has no strong beat, so nothing is in capitals. A last letter said again means hold it: ohh, eee.
   Small sounds that vanish in real speech are left out: desu is “dess”, suki is “skee”, mashita is “mahsh-tah”. */
const AI={k:'kye',s:'sigh',t:'tie',n:'nigh',h:'high',m:'my',r:'rye',w:'why',g:'guy',z:'zye',d:'dye',b:'bye',p:'pie',y:'yigh',sh:'shy',ch:'chy',j:'jye','':'eye'},EI={'':'ay'};
function sayJ(w){const p=w.replace(/[。、？！…「」]/g,''),h=hira(p);if(h=='は')return'wah';if(h=='へ')return'eh';if(h=='を')return'oh';const wa=WA.test(h),ou=OU.test(h),B=[];
 for(let i=0;i<h.length;i++){const c=h[i];if(c=='っ'){B.push({q:1});continue}if(c=='ー'){const l=B.at(-1);if(l)l.long=1;continue}if(c=='ん'){B.push({n:1});continue}let x=i+1<h.length&&RO[h.slice(i,i+2)];if(x)i++;else x=RO[c];if(!x)return'';if(wa&&i==h.length-1)x='wa';B.push({c:x.slice(0,-1).replace(/^g$/,/[ie]$/.test(x)?'gh':'g'),v:x.at(-1),s:c})}
 const o=[];for(let i=0;i<B.length;i++){const b=B[i],a=B[i+1],l=o.at(-1);if(b.q||b.n)continue;
  if(!b.c&&l&&!l.end&&!b.long){const last=i==B.length-1;if(b.v==l.v&&!l.long){l.long=1;continue}if(b.v=='u'&&l.v=='o'&&!l.long&&!(ou&&last)){l.long=1;continue}if(b.v=='i'&&l.v=='a'&&!l.long&&AI[l.c]){l.ai=1;if(a?.n)l.end='n';continue}if(b.v=='i'&&l.v=='e'&&!l.long){l.ei=1;continue}}
  const e={...b};if(a?.n){const z=B[i+2];e.end=z&&/^[pbm]/.test(z.c||'')?'m':'n'}else if(a?.q){const z=B[i+2];e.end=!z?'':z.c?.startsWith('ts')?'t':z.c?.startsWith('ch')?'t':z.c?.startsWith('sh')?'sh':z.c?.[0]||''}
  /* vowels that disappear between quiet consonants */
  if(b.v=='u'&&b.c=='s'&&!b.long){if(!a&&/[ですま]す$/.test(h)){if(l){l.end='ss';continue}}else if(a?.c&&/^[kt]/.test(a.c)&&!a.q){e.skip='s'}}
  if(b.v=='i'&&b.c=='sh'&&a&&/^[kt]/.test(a.c||'')&&l&&!l.end&&!l.long&&!l.ai){l.end='sh';continue}
  o.push(e)}
 const V={a:'ah',i:'ee',u:'oo',e:'eh',o:'oh'};let pre='';const r=[];for(const e of o){if(e.skip){pre='s';continue}let c=e.c,t;if(e.ai)t=c in AI?AI[c]:c+'igh';else if(e.ei)t=c+'ay';else if(e.end&&!e.long)t=c+({a:'ah',i:'ee',u:'oo',e:'e',o:'o'})[e.v];else t=c+V[e.v]+(e.long?V[e.v].at(-1):'');if(e.end&&e.end!='ss')t+=e.end;if(e.end=='ss')t=(c+({a:'a',e:'e'}[e.v]||V[e.v]))+'ss';r.push(pre+t);pre=''}
 return r.join('-')}
/* Our letters into theirs, for anyone without a Japanese keyboard: mizu o kudasai. */
const KB=Object.entries(RO).filter(([k,v])=>!/[ぢづ]/.test(k)).map(([k,v])=>[v,k]).concat([['si','し'],['ti','ち'],['tu','つ'],['hu','ふ'],['zi','じ'],['sya','しゃ'],['syu','しゅ'],['syo','しょ'],['tya','ちゃ'],['tyu','ちゅ'],['tyo','ちょ'],['zya','じゃ'],['wo','を']]).sort((a,b)=>b[0].length-a[0].length);
function kana(t){if(!/[a-z]/i.test(t))return t;return t.toLowerCase().replace(/ā/g,'aa').replace(/ī/g,'ii').replace(/ū/g,'uu').replace(/ē/g,'ee').replace(/ō/g,'ou').split(/(\s+|[.,?!。、？！]+)/).map(w=>{if(!/[a-z]/.test(w))return w.replace(/\./g,'。').replace(/,/g,'、').replace(/\?/g,'？').replace(/!/g,'！');if(w=='wa')return'は';if(w=='o')return'を';if(w=='e')return'へ';let o='',s=w.replace(/'/g,'’');while(s){if(s[0]=='’'){s=s.slice(1);continue}const d=s.match(/^(k|s|t|p|c|g|d|b)(?=\1)|^t(?=ch)/);if(d){o+='っ';s=s.slice(1);continue}const m=KB.find(([r])=>s.startsWith(r)&&!(r=='o'&&0)&&!(r=='wo'&&s!='wo'));if(m){o+=m[1]=='を'&&s!='wo'?'お':m[1];s=s.slice(m[0].length)}else{o+=s[0];s=s.slice(1)}}return WA.test(o.replace(/わ$/,'は'))?o.replace(/わ$/,'は'):o}).join('')}

/* ---------- checking Japanese: the dictionary on the phone, then a second reader ---------- */
const VETJ=(()=>{let ready=null,L=null;const K=new Map();
const load=()=>ready??=new Promise((ok,no)=>{if(window.DICJ)return ok();const s=document.createElement('script');s.src='dict-ja.js';s.onload=ok;s.onerror=()=>{ready=null;no(Error('dictionary'))};document.head.append(s)}).then(async()=>{if(L)return;const m=new Map();let t=performance.now(),a=window.DICJ.split('\n');for(let i=0;i<a.length;i++){const [k,j,p,g]=a[i].split('|'),e={w:j||k,k,p,m:g},h=hira(k);(m.get(h)||m.set(h,[]).get(h)).push(e);if(j)(K.get(j)||K.set(j,[]).get(j)).push(e);if(i%60==59&&performance.now()-t>7){await new Promise(k=>setTimeout(k));t=performance.now()}}L=m;window.DICJ=1});
const ROW={い:'う',き:'く',ぎ:'ぐ',し:'す',ち:'つ',に:'ぬ',び:'ぶ',み:'む',り:'る',わ:'う',か:'く',が:'ぐ',さ:'す',た:'つ',な:'ぬ',ば:'ぶ',ま:'む',ら:'る',え:'う',け:'く',げ:'ぐ',せ:'す',て:'つ',ね:'ぬ',べ:'ぶ',め:'む',れ:'る'};
const PART=/^(は|が|を|に|で|と|も|の|へ|か|ね|よ|な|から|まで|より|だけ|ごろ|くらい|ぐらい|など|や|し|けど|って|です|だ|でした|だった|じゃない|じゃなかった|でしょう|ですか|ですね|ですよ|かな|じゃ|ん|さん|ちゃん|くん|さま|ます|ません)$/;
const TAIL=/(ですか|ですね|ですよ|でした|です|じゃないです|じゃない|だった|だ|でしょう|から|まで|より|だけ|ごろ|さん|ちゃん|くん|さま|は|が|を|に|で|と|も|の|へ|か|ね|よ|な)$/;
/* The dictionary words behind a written form: たべました gives たべる, おおきくない gives おおきい. */
function roots(t,deep=0){t=hira(t);const r=new Set(),has=(w,p)=>(L.get(w)||[]).some(e=>!p||p.includes(e.p));if(has(t))r.add(t);if(r.size||deep>2)return[...r];const add=(w,p)=>{if(w&&has(w,p))r.add(w)},m=(re,f)=>{const x=t.match(re);if(x)f(x[1],x[2])};
 const stem=s=>{if(!s)return;add(s+'る','1');if(s=='し')add('する');if(s=='き')add('くる');const l=s.at(-1);if(ROW[l])add(s.slice(0,-1)+ROW[l],'5');if(s.endsWith('し'))add(s.slice(0,-1),'sn');add(s,'n')};
 m(/^(.+?)(ます|ません|ました|ませんでした|ましょう|ませんか|ますか|ましたか|たい|たいです|たくない|たくないです|たかった|なさい|ながら|すぎます|すぎる|やすい|にくい|そうです|かた|に)$/,stem);
 m(/^(.+?)(ない|ないです|なかった|なかったです|なくて|ないで|なければ|なくても)$/,s=>{add(s+'る','1');if(s=='し')add('する');if(s=='こ')add('くる');const l=s.at(-1);if(ROW[l])add(s.slice(0,-1)+ROW[l],'5')});
 m(/^(.*?)(って|った|んで|んだ|いて|いた|いで|いだ|して|した|て|た)(います|いる|いました|いません|いますか|ください|くださいね|みます|みて|みたい|みましょう|も|から|いい|いいです|いいですか|しまいました|おきます|くれます|くれますか|もらえますか|ね|よ|る|ます|ない|ません)?$/,(s,e)=>{const g=a=>a.forEach(x=>add(s+x,x=='る'?'15':'5'));if(/^っ/.test(e)){g(['う','つ','る']);if(s=='い')add('いく')}else if(/^ん/.test(e))g(['む','ぶ','ぬ']);else if(e=='いて'||e=='いた')g(['く']);else if(e=='いで'||e=='いだ')g(['ぐ']);else if(e=='して'||e=='した'){g(['す']);if(!s)add('する');add(s,'sn')}else{add(s+'る','1');if(s=='き')add('くる')}if(/^[いし]/.test(e))add(s+e[0]+'る','1')});
 m(/^(.+?)(くない|くないです|かった|かったです|くなかった|くなかったです|くて|く|さ|ければ|くなりました|くなる)$/,s=>add(s+'い','i'));if(t=='よくない'||t=='よかった'||t=='よかったです'||t=='よくないです')add('いい');
 m(/^(.+[えけげせてねべめれ])(る|ます|ません|ますか)$/,s=>add(s.slice(0,-1)+ROW[s.at(-1)],'5'));m(/^(.+[おこごそとのぼもろ])う$/,s=>add(s.slice(0,-1)+{お:'う',こ:'く',ご:'ぐ',そ:'す',と:'つ',の:'ぬ',ぼ:'ぶ',も:'む',ろ:'る'}[s.at(-1)],'5'));m(/^(.+)よう$/,s=>add(s+'る','1'));
 if(!r.size){const x=t.match(TAIL);if(x&&t.length>x[0].length)roots(t.slice(0,-x[0].length),deep+1).forEach(w=>r.add(w))}if(!r.size&&/^[おご]/.test(t)&&t.length>2)roots(t.slice(1),deep+1).forEach(w=>r.add(w));
 if(!r.size&&t.length>3&&!deep)for(let i=t.length-2;i>1;i--)if(has(t.slice(0,i))&&has(t.slice(i))){r.add(t.slice(0,i));r.add(t.slice(i));break}
 return[...r]}
const toks=s=>s.split(/[\s。、？！…「」?!,.]+/).filter(Boolean),KAN=/[\u4e00-\u9fff]/;
const known=t=>!/[ぁ-ヶ\u4e00-\u9fff]/.test(t)?/^\d+$/.test(t):KAN.test(t)?1:PART.test(t)||PK.KW.has(t)||/^[ァ-ヶー・]{2,}$/.test(t)||PK.TN[t]||PK.X[t]||roots(t).length>0;
const STOP=new Set('the a an to of not it is i you he she and or be that in for can something someone somebody with on as one do does am are was very we they e g esp etc'.split(' ')),stem=w=>w.replace(/(ing|ed|es|s|ly)$/,''),en=s=>(s.toLowerCase().replace(/\(.*?\)/g,'').match(/[a-z]+/g)||[]).filter(w=>!STOP.has(w)).map(stem),alike=(a,b)=>a.some(x=>b.some(y=>x==y||x.length>4&&y.length>4&&(x.startsWith(y.slice(0,5))||y.startsWith(x.slice(0,5)))));
function look(t){const s=t.replace(/[。、？！…\s]/g,'');if(KAN.test(s)&&K.has(s))return[{w:s,e:K.get(s)}];const d=L.get(hira(s));if(d)return[{w:s,e:d}];return roots(s).map(w=>({w,e:L.get(w)})).filter(x=>x.e)}
function test(x){const bad=[],un=[];for(const s of[x.es,(x.x||'').replace(/(^|\|)[cbmlyqnk]:/g,' ')])for(const t of toks(s))if(!known(t)&&!un.includes(t))un.push(t);const one=toks(x.es).length<2,k=one?look(x.es):[],want=en(x.en||''),g=k.flatMap(k=>k.e.map(e=>e.m)).join('; ');
 if(one&&g&&want.length&&en(g).length&&!alike(want,en(g)))bad.push(`the dictionary says “${k[0].e[0].m.split(/;| \//)[0]}”`);if(x.kj&&one&&KAN.test(x.kj)&&!/す$|る$/.test(x.es)&&K.has(x.kj)&&!K.get(x.kj).some(e=>hira(e.k)==hira(x.es)))bad.push(`${x.kj} isn't read “${roma(x.es)}”`);
 const best=k.flatMap(k=>k.e.flatMap(e=>e.m.split(/; | \/ /).map(m=>[alike(want,en(m))?1:0,e.w,m]))).sort((a,b)=>b[0]-a[0])[0];return{bad,un,ev:best?[best[1],best[2]]:null,all:k.map(k=>k.e.map(e=>`${e.k} ${e.w}: ${e.m}`).join(' / ').slice(0,300)).join(' || ')}}
async function second(sample,list){const r=await sample.json(`You are a strict proofreader of Japanese for complete beginners (standard Tokyo Japanese, British English). Another writer made the entries below. Assume each one may contain a mistake and try to find it.
Reject an entry if any of these fail: the kana; the usual spelling and that it is read that way; the meaning; the letter for its job; the politeness label; the usage note; the grammar and naturalness of the example; the English of the example. Reject anything a native speaker would find odd, and anything crude. If you are not sure, reject it. Kana is written with a space between words on purpose, and little words (は, を, に) stand alone.
"dictionary" is what a dictionary gives for the word. It may be empty for phrases.
Job letters: c person, b verb, m thing, place or time, l describing word, y little word, q question, n ready-made phrase.
Return a JSON array with one object per entry, in order: {"i": index, "ok": true or false, "why": if false, the mistake in under 14 plain words}.
${JSON.stringify(list.map((e,i)=>({i,kana:e.es,usualSpelling:e.kj||undefined,en:e.en,job:e.g,how:e.how||undefined,saidTo:e.r==null?undefined:['formal situations','anyone','casual speech','slang, close friends only'][e.r],example:e.x?e.x.split('|').map(p=>p.slice(2)).join(' '):undefined,exampleEnglish:e.xe||undefined,dictionary:e.all||''})))}`,{modelTier:'default',cache:false});return list.map((_,i)=>{const o=Array.isArray(r)?r.find(z=>z?.i===i):null;return{ok:o?.ok===true,why:typeof o?.why=='string'?o.why.slice(0,120):'no answer from the second check'}})}
/* If the phone was listening in English, it writes English letters. */
const alien=t=>(t.match(/[a-z]{2,}/gi)||[]).filter(w=>!/^(ok|tv|joel|yuki)$/i.test(w));
/* A phone picks one spelling for a sound. If it wrote a different word that's said the same way, you said it right. Gives where that word ends. */
const same=(w,t,from)=>{if(!L)return 0;const h=hira(w);for(let i=from;i<Math.min(t.length,from+8);i++)for(let j=Math.min(t.length,i+5);j>i;j--){const x=t.slice(i,j);if(KAN.test(x)&&K.get(x)?.some(e=>hira(e.k)==h))return j}return 0};
return{load,test,second,look,alien,same}})();

/* ---------- Arabic ---------- */
/* Every Lebanese and Moroccan word by its Arabic letters, with the invisible mark, and the formal ones that don't follow the rules. $l and $v find a word that arrives without its vowel marks. */
const SNDS=(()=>{const o={...AR.AO},v={},l={},vw=s=>s.replace(/[^\u064e\u064f\u0650]/g,'');for(const k in AR.MO)o[ARS.ZW+AR.MO[k][0]]=[k,AR.MO[k][1]];
for(const k in AR.LB){const w=ARS.ZL+AR.LB[k][0];o[w]=[k,AR.LB[k][1]];(l[ARS.strip(w)]??=[]).push(w)}
const see=t=>{for(const x of t.split(' '))if(ARS.kind(x)=='f')v[ARS.strip(ARS.pun(x))]??=ARS.pun(x)};
for(const u of AR.LS){for(const w of u[5]){see(w[0]);if(w[6]?.[0])see(w[6][0])}for(const x of u[6])if(x[2])see(x[2])}for(const g of AR.MR)for(const x of g[2])see(x[1]);for(const x of AR.SG)see(x[1]);
o.$v=k=>v[k]||VETA.voc(k);
/* Two words can share their letters, like “how are you” to a man and to a woman. The vowel marks it came with settle it. */
o.$l=(k,w='')=>{const a=l[k];if(!a||a.length<2)return a?.[0];const q=vw(w),far=x=>{const y=vw(x);let n=Math.abs(y.length-q.length);for(let i=0;i<Math.min(y.length,q.length);i++)if(y[y.length-1-i]!=q[q.length-1-i])n++;return n};return a.slice().sort((x,y)=>far(x)-far(y))[0]};return o})();
/* Moroccan typed in our letters, as it is in the word files: bshḥāl hāda? */
const MAR=t=>t.split(' ').map(w=>{const m=w.match(/^(.*?)([,.!?؟،…]*)$/),k=AR.MO[m[1]];return(k?ARS.ZW+k[0]:m[1])+m[2].replace(',','،').replace('?','؟')}).join(' '),MAT=t=>t.startsWith('M:')?MAR(t.slice(2)):t;
/* Checking Arabic: the dictionary on the phone, then a second reader. */
const VETA=(()=>{let ready=null,L=null,F=null,V2=null,V3=null;const fl=ARS.flat;
const load=()=>ready??=new Promise((ok,no)=>{if(window.DICA)return ok();const s=document.createElement('script');s.src='dict-ar.js';s.onload=ok;s.onerror=()=>{ready=null;no(Error('dictionary'))};document.head.append(s)}).then(async()=>{if(L)return;const m=new Map(),f=new Map();let t=performance.now();const rest=async i=>{if(i%60==59&&performance.now()-t>7){await new Promise(k=>setTimeout(k));t=performance.now()}};const a=window.DICA.split('\n');for(let i=0;i<a.length;i++){const [w,v,g]=a[i].split('|'),k=fl(w);(m.get(k)||m.set(k,[]).get(k)).push({w:v||w,m:g});await rest(i)}const b=window.DICF.split('\n');for(let i=0;i<b.length;i++){const [l,x]=b[i].split(':');for(const y of(x||'').split(' ')){const z=y[0]=='+'?l+y.slice(1):y;if(z&&!f.has(z))f.set(z,l)}await rest(i)}const q=new Map(),c=window.DICL.split('\n');for(let i=0;i<c.length;i++){const [w,g]=c[i].split('|'),k=fl(w);(q.get(k)||q.set(k,[]).get(k)).push({w,m:g});await rest(i)}V3=new Set(window.DICW.split(' ').map(fl));V2=q;F=f;L=m;window.DICA=window.DICF=window.DICL=window.DICW=1});
/* Lebanese and its neighbours: in the Levantine dictionary, or common in what people write. The bits that join on at the front are tried without them. */
const LPR=['عال','وال','بال','ال','و','ب','ع','ل','ه'],lev=t=>{const k=fl(t),on=x=>x.length>1&&(V2?.has(x)||V3?.has(x)||PK.LBS.has(x));return on(k)||LPR.some(p=>k.startsWith(p)&&on(k.slice(p.length)))};
const PRE=['وال','فال','بال','كال','لل','ال','و','ف','ب','ل','ك','س'],SUF=['هما','كما','هم','كم','نا','ني','ها','ات','ون','ين','ان','تي','تك','ته','ه','ك','ي','ا'];
const one=k=>L.has(k)?k:F.get(k)&&L.has(F.get(k))?F.get(k):0;
function roots(t){const k=fl(t),o=[];if(!k)return o;const go=x=>{const y=x.length>1&&one(x);if(y&&!o.includes(y))o.push(y)};go(k);if(o.length)return o;const B=[k,...PRE.filter(p=>k.startsWith(p)&&k.length>p.length+1).map(p=>k.slice(p.length))];B.forEach(go);if(o.length)return o;for(const b of B)for(const s of SUF)if(b.endsWith(s)&&b.length>s.length+1){const c=b.slice(0,-s.length);go(c);go(c+'ه');if(s=='تي'||s=='تك'||s=='ته')go(c+'ه')}if(!o.length)for(const b of B){const m=b.match(/^[اتين](.{3,5}?)(ون|ين|ان|وا|ي|ا|ن)?$/);if(m){go(m[1]);if(!o.length&&m[2])go(b.slice(1))}}return o}
const toks=s=>s.split(/[\s.,!?،؛؟…“”"()]+/).filter(Boolean);
const known=t=>!/[\u0621-\u064a]/.test(t)?/^\d+$/.test(t):ARS.isM(t)||PK.KW.has(ARS.strip(t))||PK.X[ARS.strip(t)]||/^[ولفبكع]?$/.test(fl(t))||lev(t)||roots(t).length>0;
const STOP=new Set('the a an to of not it is i you he she and or be that in for can something someone somebody with on as one do does am are was very we they e g esp etc'.split(' ')),stem=w=>w.replace(/(ing|ed|es|s|ly)$/,''),en=s=>(s.toLowerCase().replace(/\(.*?\)/g,'').match(/[a-z]+/g)||[]).filter(w=>!STOP.has(w)).map(stem),alike=(a,b)=>a.some(x=>b.some(y=>x==y||x.length>4&&y.length>4&&(x.startsWith(y.slice(0,5))||y.startsWith(x.slice(0,5)))));
function look(t){if(ARS.isM(t))return[];const a=ARS.isL(t)?V2?.get(fl(t)):0;return[...(a?[{w:ARS.pun(t),e:a}]:[]),...roots(t).map(w=>({w:ARS.pun(t),e:L.get(w)}))]}
function voc(k){if(!L)return'';const e=L.get(fl(k));return e&&ARS.strip(e[0].w)==k?e[0].w:''}
function test(x){const bad=[],un=[];for(const s of[x.es,(x.x||'').replace(/(^|\|)[cbmlyqnk]:/g,' ')])for(const t of toks(s))if(!known(t)&&!un.includes(ARS.strip(t)))un.push(ARS.strip(t));const single=toks(x.es).length<2,k=single?look(x.es):[],want=en(x.en||''),g=k.flatMap(k=>k.e.map(e=>e.m)).join('; ');
 if(single&&g&&want.length&&en(g).length&&!alike(want,en(g)))bad.push(`the dictionary says “${k[0].e[0].m.split(/[;,]| \//)[0]}”`);
 const best=k.flatMap(k=>k.e.flatMap(e=>e.m.split(/; | \/ |, /).map(m=>[alike(want,en(m))?1:0,e.w,m]))).sort((a,b)=>b[0]-a[0])[0];return{bad,un,ev:best?[best[1],best[2]]:null,all:k.map(k=>k.e.map(e=>`${e.w}: ${e.m}`).join(' / ').slice(0,300)).join(' || ')}}
async function second(sample,list){const r=await sample.json(`You are a strict proofreader of everyday Lebanese Arabic for complete beginners (British English). The entries should be what people in Lebanon really say, not formal Arabic. Another writer made the entries below. Assume each one may contain a mistake and try to find it.
Reject an entry if any of these fail: the spelling; the vowel marks; the meaning; the letter for its job; the politeness label; the usage note; the grammar, agreement and naturalness of the example; the English of the example. Reject anything a native speaker would find odd, and anything crude. Reject a formal word that Lebanese people don't say. If you are not sure, reject it. Lebanese has no official spelling, so an ordinary spelling choice is not a mistake.
"dictionary" is what Levantine and formal dictionaries give for the word. It may be empty for phrases.
Job letters: c person, b verb, m thing, place or time, l describing word, y little word, q question, n ready-made phrase.
Return a JSON array with one object per entry, in order: {"i": index, "ok": true or false, "why": if false, the mistake in under 14 plain words}.
${JSON.stringify(list.map((e,i)=>({i,arabic:ARS.bareZ(e.es),en:e.en,job:e.g,how:e.how||undefined,saidTo:e.r==null?undefined:['formal situations','anyone','casual speech','slang, close friends only'][e.r],example:e.x?ARS.bareZ(e.x.split('|').map(p=>p.slice(2)).join(' ')):undefined,exampleEnglish:e.xe||undefined,dictionary:e.all||''})))}`,{modelTier:'default',cache:false});return list.map((_,i)=>{const o=Array.isArray(r)?r.find(z=>z?.i===i):null;return{ok:o?.ok===true,why:typeof o?.why=='string'?o.why.slice(0,120):'no answer from the second check'}})}
const alien=t=>(t.match(/[a-z]{2,}/gi)||[]).filter(w=>!/^(ok|tv|joel|layla|karim)$/i.test(w));
return{load,test,second,look,alien,voc}})();

/* ---------- Welsh ---------- */
/* Three courses share one language: cy starts from nothing, cy2 is for someone who can already hold a conversation, and cy3 is for someone who wants a challenge. Each keeps its own progress. */
/* Checking Welsh: the dictionary on the phone, then a second reader. A word that isn't listed is tried again with its first letter put back. */
const VETC=(()=>{let ready=null,L=null,F=null;
const load=()=>ready??=new Promise((ok,no)=>{if(window.DICY)return ok();const s=document.createElement('script');s.src='dict-cy.js';s.onload=ok;s.onerror=()=>{ready=null;no(Error('dictionary'))};document.head.append(s)}).then(async()=>{if(L)return;const m=new Map(),f=new Map();let t=performance.now();const rest=async i=>{if(i%60==59&&performance.now()-t>7){await new Promise(k=>setTimeout(k));t=performance.now()}};const a=window.DICY.split('\n');for(let i=0;i<a.length;i++){const [w,g]=a[i].split('|');if(w&&g)m.set(w,g);await rest(i)}const b=window.DIFY.split('\n');for(let i=0;i<b.length;i++){const [l,x]=b[i].split(':');for(const y of(x||'').split(' '))if(y&&!f.has(y))f.set(y,l);await rest(i)}F=f;L=m;window.DICY=window.DIFY=1});
const own=t=>CYS.undo(t).filter(u=>PK.KW.has(u)||PK.X[u]);
function roots(t){const w=CYS.low(t),o=[];if(!w)return o;const go=x=>{for(const u of CYS.undo(x)){const y=L.has(u)?u:F.get(u);if(y&&L.has(y)&&!o.includes(y))o.push(y)}};go(w);if(!o.length)go(w.replace(/'(n|r|ch|w|u|i|th)$/,''));return o}
const toks=s=>CYS.show(s).replace(/[’‘]/g,"'").split(/[\s.,!?…“”"():;]+/).filter(Boolean),NAME=/^(joel|gwyngo|joelinho)$/i;
const known=t=>{const w=CYS.low(t);return!/[a-zâêîôûŵŷ]/.test(w)||NAME.test(w)||PK.KW.has(w)||PK.MU[w]||PK.X[w]||PK.CAPS.has(t)||own(w).length>0||own(w.replace(/'(n|r|ch|w|u|i|th)$/,'')).length>0||roots(w).length>0};
const STOP=new Set('the a an to of not it is i you he she and or be that in for can something someone somebody with on as one do does am are was very we they e g esp etc m f'.split(' ')),stem=w=>w.replace(/(ing|ed|es|s|ly)$/,''),en=s=>(s.toLowerCase().replace(/\(.*?\)/g,'').match(/[a-z]+/g)||[]).filter(w=>!STOP.has(w)).map(stem),alike=(a,b)=>a.some(x=>b.some(y=>x==y||x.length>4&&y.length>4&&(x.startsWith(y.slice(0,5))||y.startsWith(x.slice(0,5)))));
const look=t=>roots(t).map(w=>({w,e:[{w,m:L.get(w)}]}));
function test(x){const bad=[],un=[];for(const s of[x.es,(x.x||'').replace(/(^|\|)[cbmlyqnk]:/g,' ')])for(const t of toks(s))if(!known(t)&&!un.includes(CYS.low(t)))un.push(CYS.low(t));const single=toks(x.es).length<2,k=single?look(x.es):[],want=en(x.en||''),g=k.map(k=>k.e[0].m).join(' / ');
 if(single&&g&&want.length&&en(g).length&&!alike(want,en(g)))bad.push(`the dictionary says “${k[0].e[0].m.split(' / ')[0].replace(/ \([mf]\)/,'')}”`);
 const best=k.flatMap(k=>k.e[0].m.split(' / ').map(m=>[alike(want,en(m))?1:0,k.w,m])).sort((a,b)=>b[0]-a[0])[0];return{bad,un,ev:best?[best[1],best[2].replace(/ \([mf]\)/,'')]:null,all:k.map(k=>`${k.w}: ${k.e[0].m}`).join(' || ').slice(0,400)}}
async function second(sample,list){const r=await sample.json(`You are a strict proofreader of Welsh for learners (everyday spoken Welsh of south Wales, British English). Another writer made the entries below. Assume each one may contain a mistake and try to find it.
Reject an entry if any of these fail: the spelling; the meaning; the letter for its job; the politeness label; the usage note; the mutations, grammar and naturalness of the example; the English of the example. Reject a word that is only used in the north, anything a Welsh speaker would find odd, and anything crude. If you are not sure, reject it. Spoken forms such as dw i'n, dyw e ddim, gyda fi, gweles i and mae'r are right here.
"dictionary" is what a dictionary gives for the word. It may be empty for phrases.
Job letters: c person, b verb, m thing, place or time, l describing word, y little word, q question, n ready-made phrase.
Return a JSON array with one object per entry, in order: {"i": index, "ok": true or false, "why": if false, the mistake in under 14 plain words}.
${JSON.stringify(list.map((e,i)=>({i,welsh:e.es,en:e.en,job:e.g,how:e.how||undefined,saidTo:e.r==null?undefined:['formal situations','anyone','casual speech','slang, close friends only'][e.r],example:e.x?e.x.split('|').map(p=>p.slice(2)).join(' '):undefined,exampleEnglish:e.xe||undefined,dictionary:e.all||''})))}`,{modelTier:'default',cache:false});return list.map((_,i)=>{const o=Array.isArray(r)?r.find(z=>z?.i===i):null;return{ok:o?.ok===true,why:typeof o?.why=='string'?o.why.slice(0,120):'no answer from the second check'}})}
/* A phone can't write Welsh down, so anything that isn't a Welsh word was heard as English. */
const alien=t=>L?toks(t).filter(w=>!known(w)):[];
return{load,test,second,look,alien}})();

/* ---------- the languages ---------- */
const LGS={
es:{id:'es',n:'Spanish',sk:'es-state',doc:'progress',gk:'es-gringo',tts:'es-ES',rec:'es-ES',dic:'es',re:/^es/i,talkLab:'Real talk',tag:'Short lessons for the Spanish people speak in Spain.',
 vs(v){const n=v.n,l=v.l;return(l=='es-es'?40:l.startsWith('es-419')||/^es-(mx|us)$/.test(l)?6:0)+(/monica|marisol|elvira|helena|laura|google|paulina|ximena|dalia/.test(n)?30:0)+(/jorge|diego|juan|pablo|alvaro|carlos/.test(n)?-15:0)},
 spk:t=>t,say:{hi:'¿Hablamos?',yay:'¡Muy bien!',hey:'Hola, Joel. ¿Hablamos un poco?',dflt:['Hola, ¿qué tal?','Hi, how are you?']}},
ja:{id:'ja',n:'Japanese',sk:'ja-state',doc:'progress-ja',gk:'ja-gringo',tts:'ja-JP',rec:'ja-JP',dic:'ja',re:/^ja/i,talkLab:'Polite or casual',tag:'Short lessons in everyday Japanese, from your very first word.',
 vs(v){const n=v.n;return(/kyoko|o-?ren|nanami|haruka|ayumi|sayaka|google/.test(n)?30:0)+(/hattori|otoya|ichiro|keita/.test(n)?-15:0)},
 /* The voice reads the usual spelling, which it knows how to say, rather than spaced-out letters. */
 spk(t){const A=t.trim().split(/\s+/),b=s=>s.replace(/[。、？！…]/g,'');if(A.length==1){const k=b(t);if(k=='は')return'わ';if(k=='へ')return'え';if(k=='を')return'お';const n=PK.TN[k];return n&&n.length>1&&!/^(明日|昨日|今日|日本)$/.test(n)?t.replace(k,n):t}
  let o='',i=0;while(i<A.length){let j=Math.min(A.length,i+4);for(;j>i;j--){const k=b(A.slice(i,j).join(' ')),n=PK.TN[k];if(n){o+=(/^(明日|昨日|今日|日本)$/.test(n)?k:n)+A[j-1].replace(/^[^。、？！…]*/,'');break}}if(j==i){o+=A[i];j=i+1}i=j}return o},
 say:JA.say},
ar:{id:'ar',n:'Arabic',sk:'ar-state',doc:'progress-ar',gk:'ar-gringo',tts:'ar-SA',rec:'ar-SA',dic:'ar',re:/^ar/i,talkLab:'Formal and Morocco',tag:'Short lessons in the Arabic people speak in Lebanon, with the formal version one tap away.',
 vs(v,ma){const n=v.n,l=v.l;return(ma=='m'&&l=='ar-ma'?60:ma=='l'&&l=='ar-lb'?60:ma=='l'&&/^ar-(sy|jo|ps)$/.test(l)?40:/^ar-(sa|001|xa)$/.test(l)?30:/^ar-(eg|ma|ae|jo)$/.test(l)?10:0)+(/zariyah|laila|mouna|salma|hoda|google|maged|majed|tarik/.test(n)?10:0)},
 spk:t=>ARS.voice(t,SNDS),say:AR.say},
cy:{id:'cy',lc:'cy',n:'Welsh',sk:'cy-state',doc:'progress-cy',gk:'cy-gringo',tts:'cy',rec:'cy-GB',dic:'cy',re:/^cy/i,talkLab:'South and north',tag:'Short lessons in the Welsh people speak in south Wales.',vs:()=>0,spk:t=>t,say:CY.say},
cy2:{id:'cy2',lc:'cy',n:'Welsh',sk:'cy2-state',doc:'progress-cy2',gk:'cy2-gringo',tts:'cy',rec:'cy-GB',dic:'cy',re:/^cy/i,talkLab:'South and north',tag:'Short lessons in the Welsh people speak in south Wales.',vs:()=>0,spk:t=>t,say:CY.say},
cy3:{id:'cy3',lc:'cy',n:'Welsh',sk:'cy3-state',doc:'progress-cy3',gk:'cy3-gringo',tts:'cy',rec:'cy-GB',dic:'cy',re:/^cy/i,talkLab:'South and north',tag:'Short lessons in the Welsh people speak in south Wales.',vs:()=>0,spk:t=>t,say:CY.say}
};
const LG=LGS[LNOW]||LGS.es,LC=LG.lc||LG.id;   // LC: what the browser calls it
/* Every word file the screens read from, for the language in use. Japanese and Arabic share one shape, Spanish has its own. */
const PK=LC=='cy'?((J,V)=>{const L=J.lv[V],set=s=>new Set((Array.isArray(s)?s:s.split(',')).map(x=>CYS.low(x))),words=J.LSS.flatMap(a=>a.flatMap(l=>l[5])),K=new Set(words.flatMap(w=>CYS.low(w[0]).split(' ')));
 /* Each course has the easier ones after its own, folded away, as words you're taken to know. */
 const UN=[...J.UNS[V],...(V>1?['Everyday conversation']:[]),...(V?['The basics']:[])],old=(k,u)=>J.LSS[k].map(l=>{const o=[...l];o[3]=u;o[8]=1;return o}),LS=[...J.LSS[V],...(V>1?old(1,UN.length-2):[]),...(V?old(0,UN.length-1):[])];
return{...J,...L,UN,LS,CX:Object.assign({},...J.CXS.slice(0,V+1)),MORE:J.MORE[V],MR:J.NS.map(g=>[g[0],g[1],g[2].map(x=>[x[0],x[1],CYS.mk(x[2]),x[3]])]),SCN:L.SCN,B:{},NEW:[],SL:[],ATOMS:[],ONE:{},LV:Object.fromEntries(words.filter(w=>w[5]).map(w=>[w[0],[w[5]]])),SAME:J.SAME.map(set),TK:L.TKS[0].t,TK2:null,FX:[],PV:[],PL:[],RG:[],RGN:{},PR:[],SLIP:[],SW:[],TN:{},KF:{},
 GSRC:['National Centre for Learning Welsh outline for the south','https://learnwelsh.cymru/media/16120/manyleb-mynediad.pdf'],VET:VETC,KW:K,CAPS:new Set(J.CAP),
 make(p,x){const sl=L.P[p].s(x),o=sl.map((s,i)=>s[2][x[i]].slice(0,2)),r=L.P[p].f(o,x),t=r.t.filter(a=>a[0]).map(a=>[...a]);t[0][0]=t[0][0][0].toUpperCase()+t[0][0].slice(1);t[t.length-1][0]+=r.q?'?':'.';return{sl,t,es:t.map(a=>a[0]).join(' '),en:(s=>s[0].toUpperCase()+s.slice(1))(r.en.filter(Boolean).join(' '))+(r.q?'?':'.'),tip:r.tip}},
 roll(p,not){let x;const d=L.P[p].d.map(()=>0);do for(let i=0;i<d.length;i++){x??=[...d];x[i]=Math.floor(Math.random()*L.P[p].s(x)[i][2].length)}while(PK.make(p,x).es==not);return x}}})(CY,{cy2:1,cy3:2}[LG.id]||0)
:LG.id=='ja'||LG.id=='ar'?(J=>{const ar=LG.id=='ar',k=ar?ARS.strip:x=>x,cp=s=>s.split(',').map(ar?x=>ARS.strip(ARS.pun(x)).trim():x=>x),map=o=>Object.fromEntries(Object.entries(o).map(([a,b])=>[k(a),b])),words=J.LS.flatMap(l=>l[5]);
return{...J,B:{},NEW:[],SL:[],ATOMS:[],ONE:{},LV:Object.fromEntries(words.filter(w=>w[5]).map(w=>[w[0],[w[5]]])),SAME:[...J.SAME,...(J.SAMEM||[]).map(s=>s.split(',').map(MAR).join(','))].map(s=>new Set(cp(s))),TK2:null,FX:[],PV:[],PL:[],RG:[],RGN:{},PR:[],SLIP:[],X:map(ar?{...Object.fromEntries(Object.values(J.LB).map(w=>[w[0],w[2]])),...J.X}:J.X),CLUE:map(J.CLUE),
 GSRC:ar?['grammar of everyday Lebanese Arabic','https://en.wikipedia.org/wiki/Lebanese_Arabic']:['Irodori A1, by the Japan Foundation','https://www.irodori.jpf.go.jp/assets/data/Grammar_all.pdf'],VET:ar?VETA:VETJ,KW:new Set([...words.flatMap(w=>k(ar?ARS.pun(w[0]):w[0]).split(' ')),...(ar?Object.values(J.LB).map(w=>k(w[0])):[])]),
 ...(ar?{LBS:new Set(Object.values(J.LB).map(w=>ARS.flat(w[0]))),TN:{},KF:{},SW:[],RL:J.RL.map(r=>[r[0],r[1],r[2].map(x=>[x[0],MAT(x[1])])]),SCN:J.SCN.map(s=>[s[0],s[1],s[2],MAT(s[3]),s[4],s[5].map(x=>[MAT(x[0]),x[1]]),s[6],s[3].startsWith('M:')?1:0]),MR:J.MR.map(g=>[g[0],g[1],g[2].map(x=>[x[0],x[1],x[2]&&x[2]!='='?MAR(x[2]):x[1],x[2]?x[3]:'No source settled the Moroccan for this, so here it is in formal Arabic.'])])}:{}),
 make(p,x){const sl=J.P[p].s(x),o=sl.map((s,i)=>s[2][x[i]].slice(0,2)),r=J.P[p].f(o,x),t=r.t.filter(a=>a[0]).map(a=>[...a]);if(ar)t[t.length-1][0]+=r.q?'؟':'.';else if(!r.q)t[t.length-1][0]+='。';return{sl,t,es:t.map(a=>a[0]).join(' '),en:(s=>s[0].toUpperCase()+s.slice(1))(r.en.filter(Boolean).join(' '))+(r.q?'?':'.'),tip:r.tip}},
 roll(p,not){let x;const d=J.P[p].d.map(()=>0);do J.P[p].s(x=[...d]).forEach((s,i)=>x[i]=Math.floor(Math.random()*s[2].length));while(PK.make(p,x).es==not);return x}}})(LG.id=='ja'?JA:AR)
:{G,B,X:{...MORE.X,...X},UN,NEW,SL,ATOMS,ONE,CX:{...CX,...MORE.CX},NR,CLUE:{...MORE.CLUE,...CLUE},SAME:[...SAME,...MORE.SAME.map(a=>new Set(a))],ALT:{...MORE.ALT,...ALT},LV,GR:[...GR,...MORE.GR],TK,TK2,RL,FX,PV,SW,PL,RG,RGN,SND,PR,CK:{...MORE.CK,...CK},CKON:MORE.CKON,SRC,UNSURE,P,GMR:[...GMR,...MORE.GMR],GSRC,SLIP,SCN:[...SCN.filter(s=>s[0]!='echo'),...MORE.SCN,...SCN.filter(s=>s[0]=='echo')],VET,make,roll,TN:{},KF:{},
 RANK:[['Turista','Tourist'],['Principiante','Beginner'],['Viajero','Traveller'],['Estudiante','Student'],['Curioso','Curious one'],['Conversador','Conversationalist'],['Aventurero','Adventurer'],['Casi local','Almost local'],['Maestro','Master']],
 hello:h=>h<5||h>=20?['Buenas noches','Good evening']:h<13?['Buenos días','Good morning']:['Buenas tardes','Good afternoon']};
document.documentElement.dataset.lg=LC;
