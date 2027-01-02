/* Sentence builder patterns. */
const cap=s=>s.replace(/^([¿¡]*)(.)/u,(_,a,b)=>a+b.toUpperCase());
/* ---------- sentence patterns. Tile: [Spanish, English, colour, slot it comes from] ---------- */
const no=['',''];
const who=[['yo','I','soy','estoy','am',0],['tú','you (a man)','eres','estás','are',0],['tú','you (a woman)','eres','estás','are',1],['él','he','es','está','is',0],['ella','she','es','está','is',1]];
const adj=[['guapo','guapa','good-looking',0],['hermoso','hermosa','beautiful',0],['feliz','feliz','happy',1],['emocionado','emocionada','excited',1],['loco','loca','crazy',1],['bien','bien','well',1]];
const vb=[['yo','I','hablo','-o'],['tú','you','hablas','-as'],['él','he','habla','-a'],['ella','she','habla','-a'],['nosotros','we','hablamos','-amos'],['ellos','they','hablan','-an']];
const P=[
{n:'Describe someone',d:[0,4,1,0],
 s:x=>[['Opener','y',[no,['la verdad es que','the truth is'],['obviamente,','obviously,'],['sin duda,','without a doubt,']]],['Who','c',who],['How much','l',[no,['muy','very']]],['Like what','l',adj.map(a=>[a[who[x[1]][5]],a[2]])]],
 f:(o,x)=>{const w=who[x[1]],a=adj[x[3]],v=w[a[3]?3:2],y=w[1].split(' ')[0];return{t:[[...o[0],'y',0],[w[0],y,'c',1],[v,w[4],'b',-1],[...o[2],'l',2],[...o[3],'l',3]],en:[o[0][1],y,w[4],o[2][1],a[2]],hint:x[1]==1||x[1]==2?a[0]===a[1]?'':w[5]?'to a woman':'to a man':'',
 tip:(a[3]?`“${v}” because it's how someone is right now.`:`“${v}” because it's what someone is like in general.`)+(a[0]!==a[1]?(w[5]?' The -a ending is for a woman.':' The -o ending is for a man.'):'')}}},
{n:'Say what you want',d:[0,4,0,1],
 s:()=>[['Opener','y',[no,['bueno,','well,'],['primero,','first,'],['mira,','look,']]],['Doing','b',[['quiero','I want'],['no quiero','I don\'t want'],['necesito','I need'],['no necesito','I don\'t need'],['me gustaría','I would like']]],['Thing','m',[['la cuenta','the bill'],['el menú','the menu'],['agua','water'],['una foto','a photo'],['eso','that'],['este','this one']]],['Ending','n',[no,['por favor','please'],['de verdad','really']]]],
 f:(o,x)=>({t:[[...o[0],'y',0],[...o[1],'b',1],[o[2][0]+(x[3]?',':''),o[2][1],'m',2],[...o[3],'n',3]],en:[o[0][1],o[1][1],o[2][1]+(x[3]?',':''),o[3][1]],
 tip:x[1]>3?'“Me gustaría” is correct and polite. Always me, never mi. At a bar in Spain, ¿me pones…? is more usual.':'Put “no” in front to flip it: quiero, no quiero. Nothing else changes.'})},
{n:'Say where it is',d:[0,2,0,1],
 s:x=>[['Opener','y',[no,['mira,','look,'],['a ver,','let\'s see,'],['por cierto,','by the way,']]],['Thing','m',[['el menú','the menu'],['la cuenta','the bill'],['el baño','the toilet'],['la comida','the food']]],['Tell or ask','q',[['decir','say it'],['preguntar','ask it']]]].concat(x[2]?[]:[['Where','m',[['aquí','here'],['cerca','nearby'],['en España','in Spain'],['en la foto','in the photo']]]]),
 f:(o,x)=>x[2]?{q:1,t:[[...o[0],'y',0],['¿dónde','where','q',2],['está','is','b',-1],[o[1][0]+'?',o[1][1],'m',1]],en:[o[0][1],'where is',o[1][1]+'?'],tip:'In a question, está jumps in front of the thing. For more than one, use están: ¿dónde están los baños?'}
 :{t:[[...o[0],'y',0],[...o[1],'m',1],['está','is','b',-1],[...o[3],'m',3]],en:[o[0][1],o[1][1],'is',o[3][1]],tip:'Where something is always takes está, with the accent. Without it, esta means “this”.'}},
{n:'Talk about languages',d:[0,0,1,0],
 s:()=>[['Who','c',vb],['Yes or no','b',[['','yes'],['no','not']]],['Language','m',[['inglés','English'],['español','Spanish']]],['Ending','y',[no,['obviamente','obviously'],['de verdad','really']]]],
 f:(o,x)=>{const w=vb[x[0]],h=x[0]==2||x[0]==3;return{t:[[w[0],w[1],'c',0],...(x[1]?[['no','not','b',1]]:[]),[w[2],h&&!x[1]?'speaks':'speak','b',-1],[o[2][0]+(x[3]?',':''),o[2][1],'m',2],[...o[3],'y',3]],en:[w[1],x[1]?(h?'doesn\'t speak':'don\'t speak'):(h?'speaks':'speak'),o[2][1]+(x[3]?',':''),o[3][1]],tip:`The ending ${w[3]} already says who, so you can drop “${w[0]}” and it still works.`}}},
{n:'Ask for help',d:[1,0,1],
 s:()=>[['Opener','y',[['oye,','hey (casual)'],['disculpa,','excuse me (casual)'],['disculpe,','excuse me (polite)']]],['Can you…','b',[['ayudarme','help me'],['repetir eso','repeat that'],['hacer una foto','take a photo'],['hacernos una foto','take a photo of us']]],['Ending','n',[no,['por favor','please']]]],
 f:(o,x)=>{const v=x[0]==2?'¿puede':'¿puedes',e=o[0][1].split(' (')[0]+',';return{t:[[o[0][0],e,'y',0],[v,'can you','b',-1],[o[1][0]+(x[2]?',':'?'),o[1][1],'b',1],...(x[2]?[['por favor?','please','n',2]]:[])],en:[e,'can you',o[1][1]+(x[2]?', please?':'?')],q:1,hint:x[0]==2?'polite, to a stranger':x[0]==1?'casual':'',tip:x[0]==2?'Disculpe is polite, so the verb changes with it: puede, not puedes.':'Puedes is for friends and people your age. Pick disculpe to see the polite form.'}}},
{n:'Say what\'s next',d:[1,0,0,0],
 s:x=>[['When','m',[no,['mañana','tomorrow'],['el sábado','on Saturday'],['la semana que viene','next week']]],['Who','b',[['voy a','I\'m going to'],['vas a','you\'re going to'],['vamos a','we\'re going to']]],['Do','b',[['descansar','rest'],['ver una peli','watch a film'],['cocinar','cook'],['trabajar','work'],['estudiar español','study Spanish'],['salir','go out']]],['Ending','m',[no,x[2]==5?['por la noche','at night']:['en casa','at home'],['con Ana','with Ana'],['con mis amigos','with my friends']]]],
 f:(o,x)=>({t:[[...o[0],'m',0],[...o[1],'b',1],[...o[2],'b',2],[...o[3],x[3]>1?'c':'m',3]],en:[o[0][1],o[1][1],o[2][1],o[3][1]],
 tip:'Voy a, vas a or vamos a, then the basic verb. The basic verb never changes: voy a comer, vamos a comer.'})},
{n:'Say what you did',d:[1,0,1],
 s:()=>[['When','m',[no,['ayer','yesterday'],['anoche','last night'],['la semana pasada','last week']]],['Did','b',[['fui al cine','I went to the cinema'],['vi una peli','I watched a film'],['salí','I went out'],['comí pescado','I ate fish'],['trabajé','I worked'],['compré una camiseta','I bought a T-shirt']]],['Ending','m',[no,['con Ana','with Ana'],['con mi familia','with my family']]]],
 f:(o,x)=>({t:[[...o[0],'m',0],[...o[1],'b',1],[...o[2],'c',2]],en:[o[0][1],o[1][1],o[2][1]],
 tip:x[1]<2?(x[1]?'Vi':'Fui')+' is one to learn whole. It doesn\'t follow the pattern.':x[1]==2||x[1]==3?'Verbs like comer and salir end in -í for “I did”. The accent makes the end loud.':'Verbs like trabajar and comprar end in -é for “I did”. The accent makes the end loud.'})},
{n:'Describe your day',d:[1,0,2],
 s:()=>[['How often','l',[no,['normalmente','normally'],['siempre','always'],['todos los días','every day'],['los domingos','on Sundays']]],['Do','b',[['me levanto','I get up'],['desayuno','I have breakfast'],['salgo de casa','I leave the house'],['ceno','I have dinner'],['me acuesto','I go to bed']]],['When','m',[['temprano','early'],['tarde','late'],['a las ocho','at eight'],['a las diez y media','at half past ten']]]],
 f:(o,x)=>({t:[[...o[0],'l',0],[...o[1],'b',1],[...o[2],'m',2]],en:x[0]>2?[o[0][1]+',',o[1][1],o[2][1]]:x[0]?['I',o[0][1],o[1][1].slice(2),o[2][1]]:[o[1][1],o[2][1]],
 tip:x[1]==0||x[1]==4?'Me is there because you do it to yourself. For “you”, it\'s te: te levantas, te acuestas.':'The -o ending already says “I”, so you don\'t need yo.'})},
{n:'Order at the bar',d:[1,0,0,1],
 s:()=>[['Opener','y',[no,['hola,','hello,'],['perdona,','excuse me,']]],['Ask','q',[['¿me pones','can I have'],['¿me traes','can you bring me']]],['Thing','m',[['un café con leche','a coffee with milk'],['una cerveza','a beer'],['una ración de jamón','a plate of ham'],['una tostada','some toast'],['un zumo de naranja','an orange juice']]],['Ending','n',[no,['por favor','please']]]],
 f:(o,x)=>({q:1,t:[[...o[0],'y',0],[...o[1],'q',1],[o[2][0]+(x[3]?',':'?'),o[2][1],'m',2],...(x[3]?[['por favor?','please','n',3]]:[])],en:[o[0][1],o[1][1],o[2][1]+(x[3]?', please?':'?')],
 tip:x[1]?'Me traes is for a waiter who comes to your table. More polite: ¿me trae…?':'Me pones is what people in Spain say at the bar itself. More polite: ¿me pone…?'})}];
function make(p,x){const sl=P[p].s(x),o=sl.map((s,i)=>s[2][x[i]][0]?s[2][x[i]].slice(0,2):['','']),r=P[p].f(o,x),t=r.t.filter(a=>a[0]).map(a=>[...a]);t[0][0]=cap(t[0][0]);if(!r.q)t[t.length-1][0]+='.';return{sl,t,es:t.map(a=>a[0]).join(' '),en:cap(r.en.filter(Boolean).join(' '))+(r.q?'':'.')+(r.hint?` (${r.hint})`:''),tip:r.tip}}
const roll=(p,not)=>{let x;const base=P[p].d.map(()=>0);do{x=[...base];P[p].s(base).forEach((s,i)=>x[i]=Math.floor(Math.random()*s[2].length))}while(make(p,x).es==not);return x};

