/* Phones have no Welsh voice, and their Arabic ones only speak formal Arabic, so this app brings its own. Every line in the lessons was spoken in advance and packed into a few sound files.
   A file is fetched once, when the language is first used, and then kept on the phone.
   file: the list of clips. name: what that list is called, and the store it's kept in. key: a line as the list has it. other: where to look when it isn't there. words: the line, word by word. */
const RECORDED=({file,name,store:NAME,key,other,words})=>{
let ready=null,I=null,au=null,turn=0,unlocked=false;const buf={},job={},QUIET='data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEARKwAAIhYAQACABAAZGF0YQAAAAA=';
const script=f=>new Promise((ok,no)=>{const s=document.createElement('script');s.src=f;s.onload=ok;s.onerror=()=>no(Error(f));document.head.append(s)});
const load=()=>ready??=script(file).then(()=>{I=window[name]}).catch(e=>{ready=null;throw e});
/* One pack: from the phone if it's there, otherwise from the net. An old version is thrown away. */
const pack=p=>job[p]??=(async()=>{await load();const [f,n,h]=I.p[p],u=f+'?h='+h;let c=null;try{c=await caches.open(NAME);const r=await c.match(u);if(r){const b=await r.arrayBuffer();if(b.byteLength==n)return buf[p]=b}}catch(e){}
 const r=await fetch(u);if(!r.ok)throw Error(f);const b=await r.arrayBuffer();if(b.byteLength!=n)throw Error('short '+f);buf[p]=b;if(c)try{for(const k of await c.keys())if(k.url.includes(f+'?'))await c.delete(k);await c.put(u,new Response(b.slice(0),{headers:{'content-type':'audio/mpeg'}}))}catch(e){}return b})().catch(e=>{delete job[p];throw e});
const where=k=>{for(const p in I.c){const e=I.c[p][k];if(e)return[p,e]}return null};
/* The clip for a line: as it is, without its question mark, or the next best thing. */
const find=t=>{const k=key(t),a=where(k)||where(k.endsWith('?')?k.slice(0,-1):k+'?'),o=a?'':other?.(t,k);return a||(o?find(o):null)};
const url=([p,e])=>URL.createObjectURL(new Blob([buf[p].slice(e[0],e[0]+e[1])],{type:'audio/mpeg'}));
/* If this language is in use, the first tap anywhere lets sound play later, even after a wait for the file. */
function unlock(){if(unlocked||!ready)return;unlocked=true;au=new Audio();au.preload='auto';au.playsInline=true;au.src=QUIET;au.play().catch(()=>{unlocked=false})}
addEventListener('pointerup',unlock,true);addEventListener('keydown',unlock,true);
const play1=(u,rate,me)=>new Promise(ok=>{au??=new Audio();const end=r=>{clearTimeout(z);au.onended=au.onerror=null;URL.revokeObjectURL(u);if(stop.ok==end)stop.ok=null;ok(r)},z=setTimeout(()=>end(true),14000);stop.ok?.(true);stop.ok=end;au.onended=()=>end(true);au.onerror=()=>end(false);au.src=u;au.preservesPitch=au.webkitPreservesPitch=au.mozPreservesPitch=true;au.defaultPlaybackRate=au.playbackRate=rate;au.play().then(()=>{au.playbackRate=rate},()=>{if(me==turn)end(false)})});
function stop(){turn++;try{au?.pause()}catch(e){}stop.ok?.(true)}
/* Says a line and answers true, or false if there was nothing to hear. A line nobody recorded is read one word at a time, unless only the whole line will do. */
async function say(t,slow,whole){stop();const me=turn;try{await load()}catch(e){return false}if(me!=turn)return true;const rate=slow?.72:1,a=find(t);
 if(a){try{await pack(a[0])}catch(e){return false}if(me!=turn)return true;return play1(url(a),rate,me)}
 if(whole)return false;const w=words(t).split(/\s+/).filter(x=>/\p{L}/u.test(x)).map(x=>[find(x.replace(/[?؟]/g,'')),/[.,!?;:،؟]$/.test(x)]);if(w.length<2||w.some(x=>!x[0]))return false;
 try{await Promise.all([...new Set(w.map(x=>x[0][0]))].map(pack))}catch(e){return false}
 for(const [x,gap] of w){if(me!=turn)return true;if(await play1(url(x),slow?.72:1.08,me)===false)return false;if(gap||slow)await new Promise(r=>setTimeout(r,gap?260:120))}return true}
/* What the line is made of, for the listener: the sounds of each word. */
const sounds=t=>{const a=find(t);return a?.[1][2]?a[1][2].split(' '):null};
/* Fetches what this course needs while nothing else is going on. */
const warm=L=>load().then(async()=>{for(const p of L)await pack(p).catch(()=>{})}).catch(()=>{});
const blob=b=>{stop();return play1(URL.createObjectURL(b),1,turn)};
return{load,say,stop,blob,has:t=>!!(I&&find(t)),sounds,warm,ok:()=>!!I,playing:()=>!!stop.ok}};
const CYV=RECORDED({file:'cy-voice.js',name:'CYI',store:'joelinho-cy',key:t=>CYS.key(t),other:(t,k)=>k[0]=='^'?CYS.show(t):null,words:t=>CYS.show(t)});
/* An Arabic line is known by how it sounds, with a letter in front for which Arabic it is, so a word Gwyngo makes up finds its clip however she spells it. */
const ARV=RECORDED({file:'ar-voice.js',name:'ARI',store:'joelinho-ar',key:t=>ARS.clip(t,SNDS),words:t=>t});
