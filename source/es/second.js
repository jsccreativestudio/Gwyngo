/* Looks every new Spanish string up in a second dictionary, and prints the sentences the builder can make. First: npm i nspell dictionary-es@3 in some folder. Run: node source/es/second.js that-folder */
const fs=require('fs'),A=__dirname+'/../app/';const nspell=require((process.argv[2]||'.')+'/node_modules/nspell');const d=(process.argv[2]||'.')+'/node_modules/dictionary-es/';
const sp=nspell(fs.readFileSync(d+'index.aff'),fs.readFileSync(d+'index.dic'));
const o=new Function(['more.js','patterns.js'].map(f=>fs.readFileSync(A+f,'utf8')).join('\n')+';return{MORE,P,make}')();const M=o.MORE,T=[];
M.LS.forEach(l=>{l[4].forEach(w=>{T.push(w[0]);w[5].split('|').forEach(p=>T.push(p.split('=')[0]))});l[5].forEach(s=>T.push(s[0].replace(/(^|\|)\w:/g,' ')))});
Object.values(M.CX).flat().forEach(s=>T.push(s[0].replace(/(^|\|)\w:/g,' ')));Object.keys(M.X).forEach(x=>T.push(x));M.GMR.forEach(t=>t.q.forEach(q=>{T.push(q[0].replace('___',q[2]));T.push(...q[3])}));M.GMR.forEach(t=>t.tb.forEach(x=>T.push(x[1].replace(/<.*?>/g,''))));M.SCN.forEach(s=>{T.push(s[3]);s[5].forEach(x=>T.push(x[0]))});M.RANK.forEach(r=>T.push(r[1]));
const B=[];for(let p=5;p<o.P.length;p++){const P=o.P[p],go=(x,i)=>{const s=P.s(x.concat(P.d.slice(x.length)));if(i==s.length){const r=o.make(p,x);B.push([p,r.es,r.en,r.tip]);return}for(let j=0;j<s[i][2].length;j++)go([...x,j],i+1)};go([],0)}
B.forEach(b=>T.push(b[1]));const bad={};T.forEach(t=>(t.match(/[a-záéíóúüñ]+/gi)||[]).forEach(w=>{if(!sp.correct(w)&&!sp.correct(w.toLowerCase()))bad[w]=t}));console.log('strings',T.length,'not in the second dictionary:',bad);
console.log('builder sentences',B.length);const by={};B.forEach(b=>(by[b[0]]??=[]).push(b));for(const k in by){for(let i=0;i<14;i++){const b=by[k][Math.floor(i*by[k].length/14)];console.log(k,b[1],'=',b[2])}}
fs.writeFileSync('/tmp/build.json',JSON.stringify(B.map(b=>b[1])));
