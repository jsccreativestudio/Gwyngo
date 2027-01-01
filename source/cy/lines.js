/* Lists every line of Welsh the app can ask for, in packs: a and b for the two courses, ba and bb for their sentence builders. Run by make-voice.py. */
const fs=require('fs'),vm=require('vm'),c={window:{}};vm.createContext(c);const d=__dirname+'/../app/';
for(const f of['welsh.js','cy.js'])vm.runInContext(fs.readFileSync(d+f,'utf8'),c);
vm.runInContext(`
const pl=s=>s.split('|').map(p=>p.slice(2)).join(' '),mk=CYS.mk;globalThis.OUT={a:[],b:[],ba:[],bb:[]};const seen=new Set();
const add=(k,t)=>{if(!t)return;t=String(t).replace('…','').trim();const q=CYS.key(t);if(!q||seen.has(q))return;seen.add(q);OUT[k].push([q,CYS.show(t)])};
CY.LSS.forEach((L,i)=>{const k='ab'[i];L.forEach(l=>{l[5].forEach(w=>{add(k,w[0]);if(w[6])add(k,mk(w[6][0]))});l[6].forEach(s=>{add(k,pl(s[0]));if(s[2])add(k,mk(s[2]))})});
 Object.values(CY.CXS[i]).forEach(v=>v.forEach(x=>{add(k,pl(x[0]));if(x[2])add(k,mk(x[2]))}));CY.MORE[i].forEach(x=>add(k,pl(x[0])))});
CY.G.forEach(g=>add('a',pl(g[3])));CY.RL.forEach(r=>r[2].forEach(x=>add('a',x[1])));CY.NS.forEach(g=>g[2].forEach(x=>{add('a',x[1]);add('a',mk(x[2]))}));
for(let i=0;i<=100;i++)add('a',CY.nw(i).join(' '));for(const t of[CY.say.hi,CY.say.yay,CY.say.hey,CY.say.dflt[0]])add('a',t);for(let h=0;h<24;h++)add('a',CY.hello(h)[0]);
CY.lv.forEach((L,i)=>{const k='ab'[i];L.GR.forEach(g=>g[1].forEach(s=>add(k,pl(s[0]))));L.TKS.forEach(t=>t.t.forEach(x=>add(k,pl(Array.isArray(x)?x[0]:x.a))));
 L.GMR.forEach(g=>{g.tb.forEach(x=>add(k,x[1]));g.q.forEach(q=>add(k,q[0].replace('___',q[2]).replace(/ '/g,"'")))});L.SCN.forEach(s=>{add(k,s[3]);s[5].forEach(x=>add(k,x[0]))});
 L.P.forEach(p=>{const go=(x,n)=>{const sl=p.s(x);if(n==sl.length){const r=p.f(sl.map((s,j)=>s[2][x[j]].slice(0,2)),x),t=r.t.filter(a=>a[0]).map(a=>a[0]).join(' ')+(r.q?'?':'.');add(i?'bb':'ba',t[0].toUpperCase()+t.slice(1));return}sl[n][2].forEach((_,j)=>{const y=[...x];y[n]=j;go(y,n+1)})};go([...p.d],0)})});
`,c);process.stdout.write(JSON.stringify(c.OUT));
