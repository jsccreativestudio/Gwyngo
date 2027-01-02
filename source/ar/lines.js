/* Lists every line of Arabic the app can ask for, in packs: l for the Lebanese, f for the formal, m for the Moroccan, and b for the sentence builder and the numbers. Run by make-voice.py.
   Each line: [what the app calls it, what the voice should read, the letters a listener should write down]. */
const fs=require('fs'),vm=require('vm'),c={window:{}};vm.createContext(c);const d=__dirname+'/../app/',lang=fs.readFileSync(d+'lang.js','utf8');
for(const f of['arabic.js','ar.js'])vm.runInContext(fs.readFileSync(d+f,'utf8'),c);
vm.runInContext('const VETA={voc:()=>""};'+lang.slice(lang.indexOf('const SNDS='),lang.indexOf('const VETA=')),c);   // the same lists the app uses
vm.runInContext(`
const pl=s=>s.split('|').map(p=>p.replace(/^[cbmlyqnk]:/,'')).join(' ');globalThis.OUT={l:[],f:[],m:[],b:[]};const seen=new Set();
const add=(t,p)=>{if(!t)return;t=String(t).replace('…','').trim();if(!/[\\u0621-\\u064a]/.test(t))return;const q=ARS.clip(t,SNDS);if(!q||seen.has(q))return;seen.add(q);OUT[p||q[0]].push([q,ARS.voice(t,SNDS),ARS.flat(ARS.show(t))])};
for(const k in AR.LB)add(ARS.ZL+AR.LB[k][0]);
AR.LS.forEach(l=>{l[5].forEach(w=>{if(w[2]!='k')add(w[0]);if(w[6]?.[0])add(w[6][0]);if(!l[7]&&w[2]!='k')w[0].split(' ').forEach(x=>add(x))});l[6].forEach(s=>{add(pl(s[0]));if(s[2])add(s[2]);s[0].split('|').forEach(p=>add(pl(p)))})});for(const k in ARS.LET)add(ARS.LET[k]);
for(const k in AR.CX)for(const x of AR.CX[k]){add(pl(x[0]));if(x[2])add(x[2])}
AR.G.forEach(g=>add(pl(g[3])));AR.GR.forEach(g=>g[1].forEach(s=>add(pl(s[0]))));AR.TK.forEach(x=>{add(pl(Array.isArray(x)?x[0]:x.a));(x.x||[]).forEach(y=>add(pl(y[0])))});AR.RL.forEach(r=>r[2].forEach(x=>add(MAT(x[1]))));AR.SND.forEach(x=>add(x[0]));AR.SG.forEach(x=>add(x[1]));AR.RANK.forEach(x=>add(x[0]));
AR.MR.forEach(g=>g[2].forEach(x=>add(x[2]&&x[2]!='='?MAR(x[2]):x[1])));AR.SCN.forEach(s=>{add(MAT(s[3]));s[5].forEach(x=>add(MAT(x[0])))});
AR.GMR.forEach(g=>{g.tb.forEach(x=>add(x[1]));g.q.forEach(q=>{add(q[0].replace('___',q[2]));[q[2],...q[3]].forEach(x=>add(x))})});
for(const t of[AR.say.hi,AR.say.yay,AR.say.hey,AR.say.dflt[0]])add(t);for(let h=0;h<24;h++)add(AR.hello(h)[0]);for(const k in AR.MO)add(ARS.ZW+AR.MO[k][0]);
for(let i=0;i<=100;i++){add(AR.nw(i).join(' '),'b');add(AR.nf(i).join(' '),'b');add(MAR(AR.nm(i)),'b')}
for(const s of[AR.X,AR.AO])for(const k in s)if(ARS.kind(k)=='f')add(k);
AR.P.forEach(p=>{const go=(x,n)=>{const sl=p.s(x);if(n==sl.length){const r=p.f(sl.map((s,j)=>s[2][x[j]].slice(0,2)),x);add(r.t.filter(a=>a[0]).map(a=>a[0]).join(' ')+(r.q?'؟':'.'),'b');return}sl[n][2].forEach((_,j)=>{const y=[...x];y[n]=j;go(y,n+1)})};go([...p.d],0)});
`,c);process.stdout.write(JSON.stringify(c.OUT));
