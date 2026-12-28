/* How people really talk. Spain first. Every entry has a dictionary label (colloquial, slang) or a named source: see checked.js.
   Word: [Spanish, English, colour, say, how, example or breakdown, example in English, what to say with anyone] */
const SL=[
{t:'Talk to your mates',d:'How friends say hello and “mate”',w:[
['buenas','hiya','n','BWEH-nas','Short for buenos días and the others, so it works at any time of day.','n:Buenas,|n:¿qué tal?','Hiya, how\'s it going?','hola'],
['tío','mate, dude','c','TEE-o','What friends call each other in Spain. It also means “uncle”.','n:Buenas,|c:tío.','Hiya, mate.','amigo'],
['tía','mate, girl','c','TEE-a','Tío for a woman. It also means “aunt”. For friends your age only.','n:Buenas,|c:tía.','Hiya, mate. (to a woman)','amiga'],
['colega','mate, friend','c','ko-LEH-ga','Same word for a man or a woman. It can also be a colleague.','c:Mi|c:colega|c:Pedro.','My mate Pedro.','amigo'],
['¿Qué pasa?','What\'s up?','n','keh PA-sa','Between friends it\'s a hello. They aren\'t asking if something is wrong.','n:Buenas,|n:¿qué pasa?','Hiya, what\'s up?','¿Qué tal?']],
o:[['n:Buenas,|c:tío,|n:¿qué tal?','Hiya mate, how\'s it going?'],['c:Pedro|b:es|c:mi colega.','Pedro is my mate.']]},
{t:'Say it\'s cool',d:'Five ways to like something',w:[
['guay','cool','l','GWAI','Same for everything: el bar es guay, la foto es guay.','l:¡Qué|l:guay!','How cool!','genial'],
['mola','it\'s cool','b','MO-la','Works like gusta: me mola means “I like it”.','m:El plan|b:mola.','The plan is cool.','me gusta'],
['chulo','cool, nice','l','CHOO-lo','Use it for things. Said about a person, it means cocky or worse. chula for la words.','m:Un plan|l:chulo.','A cool plan.','bonito'],
['Me flipa','I\'m crazy about it','b','meh FLEE-pa','Stronger than me mola. Put the thing straight after it.','b:Me flipa|m:España.','I\'m crazy about Spain.','me encanta'],
['¡Qué pasada!','That\'s amazing!','n','keh pa-SA-da','For something that really impresses you.','n:¡Qué pasada,|c:tío!','That\'s amazing, mate!','¡Increíble!']],
o:[['m:El bar|b:es|l:muy|l:guay.','The bar is really cool.'],['b:Me|b:mola|l:mucho.','I really like it.'],['b:Me flipa|m:España.','I\'m crazy about Spain.']]},
{t:'Cut it short',d:'Everyday words, cut down',w:[
['el finde','the weekend','m','FEEN-deh','Fin de semana, cut down.','m:Este|m:finde|b:trabajo.','This weekend I work.','el fin de semana'],
['la peli','the film','m','PEH-lee','Película, cut down. It keeps la.','b:Quiero|b:ver|m:la|m:peli.','I want to see the film.','la película'],
['porfa','please','n','POR-fa','Por favor, cut down. For friends, not for a letter or a boss.','m:Un café,|n:porfa.','A coffee, please.','por favor'],
['la uni','the uni','m','OO-nee','Universidad, cut down.','b:Estoy|y:en|m:la|m:uni.','I\'m at uni.','la universidad'],
['el boli','the pen','m','BO-lee','Bolígrafo, cut down. Said in Spain.','b:¿Tienes|m:un|m:boli?','Do you have a pen?','el bolígrafo']],
o:[['b:Quiero|b:ver|m:una peli|m:este finde.','I want to see a film this weekend.'],['m:Un café,|n:porfa.','A coffee, please.']]},
{t:'Work and money',d:'Jobs, cash and being worn out',w:[
['el curro','the job, work','m','KOO-rro','Curro can also be “I work”: hoy curro.','b:Estoy|y:en|m:el|m:curro.','I\'m at work.','el trabajo'],
['currar','to work','b','koo-RRAR','Tengo que currar: I have to work.','b:Tengo que|b:currar.','I have to work.','trabajar'],
['la pasta','the money, cash','m','PAS-ta','It\'s also the food, so listen to what they\'re talking about.','b:No tengo|m:pasta.','I have no money.','el dinero'],
['un montón','loads','l','oon mon-TON','Add de before a thing: un montón de curro.','b:Me gusta|l:un montón.','I like it loads.','mucho'],
['hecho polvo','shattered, exhausted','l','EH-cho POL-bo','Word for word “made dust”. A woman says hecha polvo.','b:Estoy|l:hecho polvo.','I\'m shattered.','muy cansado']],
o:[['b:Tengo|l:un montón de|m:curro.','I have loads of work.'],['b:Estoy|l:hecho polvo,|c:tío.','I\'m shattered, mate.']]},
{t:'Hassle',d:'When you can\'t be bothered',w:[
['un lío','a mess, a hassle','m','oon LEE-o','For a situation that\'s got complicated.','m:¡Qué|m:lío!','What a mess!','un problema'],
['Me da pereza','I can\'t be bothered','b','meh da peh-REH-tha','Word for word “it gives me laziness”. Put the action after it.','b:Me da pereza|b:currar.','I can\'t be bothered to work.','no me apetece'],
['Me da palo','I don\'t feel like it, it\'s a drag','b','meh da PA-lo','Same idea as me da pereza. Used in Spain.','b:Me da palo|b:currar.','Working is a drag.','no me apetece'],
['chungo','dodgy, bad','l','CHOON-go','For something bad, difficult or a bit risky. chunga for la words.','b:Es|l:chungo.','It\'s dodgy.','difícil'],
['tranqui','relax, chill','n','TRAN-kee','Tranquilo, cut down. Friendly, not rude.','n:Tranqui,|c:tío.','Chill, mate.','no te preocupes']],
o:[['n:Tranqui,|n:no pasa nada.','Relax, no worries.'],['b:Me da pereza|b:currar.','I can\'t be bothered to work.']]},
{t:'What under-30s say',d:'Newer words. Understand them first, use them lightly',w:[
['en plan','like, sort of','y','en PLAN','A filler, like “like” in English. Once or twice is plenty. More sounds put on.','m:Hoy|b:salimos|y:en plan|l:tranqui.','Today we\'re going out, like, a chilled one.','como'],
['bro','bro','c','bro','From English. Younger than tío.','n:Tranqui,|c:bro.','Chill, bro.','amigo'],
['Me renta','it\'s worth it for me','b','meh REN-ta','Also “I\'m up for that”. In Latin America rentar just means “to rent”.','m:El plan|b:me renta.','The plan works for me.','me compensa'],
['de locos','insane, amazing','l','deh LO-kos','Usually a good thing. Word for word “of crazy people”.','b:Es|l:de locos.','It\'s insane.','increíble'],
['literal','literally','y','lee-teh-RAL','The full word is literalmente.','b:Estoy|y:literal|l:hecho polvo.','I\'m literally shattered.','literalmente']],
o:[['m:El plan|b:es|l:de locos.','The plan is insane.'],['n:Tranqui,|c:bro.','Chill, bro.']]}];

Object.assign(ONE,{200:'buenas tío tía colega',201:'guay mola chulo',202:'finde peli porfa uni boli',203:'curro currar pasta',204:'lío chungo tranqui',205:'bro literal'});
Object.assign(CX,{
buenas:[['n:Buenas,|n:¿qué tal?','Hiya, how\'s it going?'],['n:Buenas,|c:Pedro.','Hiya, Pedro.']],
'tío':[['n:Buenas,|c:tío.','Hiya, mate.'],['q:¿Qué hora es,|c:tío?','What time is it, mate?'],['c:Ese|c:tío|b:es|c:mi hermano.','That guy is my brother.']],
'tía':[['n:Buenas,|c:tía.','Hiya, mate. (to a woman)'],['b:Es|c:una|c:tía|l:muy guay.','She\'s a really cool girl.']],
colega:[['c:Mi|c:colega|c:Pedro.','My mate Pedro.'],['b:Es|c:mi|c:colega.','He\'s my mate.']],
guay:[['l:¡Qué|l:guay!','How cool!'],['b:Es|l:muy|l:guay.','It\'s really cool.'],['m:El bar|b:es|l:guay.','The bar is cool.']],
mola:[['m:El plan|b:mola.','The plan is cool.'],['b:Me|b:mola.','I like it.'],['b:Me|b:mola|l:mucho.','I really like it.']],
chulo:[['m:Un plan|l:chulo.','A cool plan.'],['m:El bar|b:es|l:muy|l:chulo.','The bar is really nice.']],
finde:[['m:Este|m:finde|b:trabajo.','This weekend I work.'],['m:El|m:finde|b:no trabajo.','I don\'t work at the weekend.']],
peli:[['b:Quiero|b:ver|m:la|m:peli.','I want to see the film.'],['m:Una|m:peli|l:muy guay.','A really cool film.']],
porfa:[['m:Un café,|n:porfa.','A coffee, please.'],['l:Más despacio,|n:porfa.','More slowly, please.']],
uni:[['b:Estoy|y:en|m:la|m:uni.','I\'m at uni.'],['b:Estudio|y:en|m:la|m:uni.','I study at uni.']],
boli:[['b:¿Tienes|m:un|m:boli?','Do you have a pen?'],['b:Necesito|m:un|m:boli.','I need a pen.']],
curro:[['b:Estoy|y:en|m:el|m:curro.','I\'m at work.'],['b:Tengo|l:mucho|m:curro.','I have a lot of work.']],
currar:[['b:Tengo que|b:currar.','I have to work.'],['b:No quiero|b:currar.','I don\'t want to work.']],
pasta:[['b:No tengo|m:pasta.','I have no money.'],['b:Es|l:mucha|m:pasta.','It\'s a lot of money.']],
'lío':[['m:¡Qué|m:lío!','What a mess!'],['b:Es|m:un|m:lío.','It\'s a mess.']],
chungo:[['b:Es|l:chungo.','It\'s dodgy.'],['m:Un bar|l:muy|l:chungo.','A really dodgy bar.']],
tranqui:[['n:Tranqui,|c:tío.','Chill, mate.'],['n:Tranqui,|n:no pasa nada.','Relax, no worries.']],
bro:[['n:Tranqui,|c:bro.','Chill, bro.'],['n:Buenas,|c:bro.','Hiya, bro.']],
literal:[['b:Estoy|y:literal|l:hecho polvo.','I\'m literally shattered.'],['y:Literal,|c:tío.','Literally, mate.']]});
Object.assign(NR,Object.fromEntries(`buenas:bien,nada,nuevas,nubes|bye;thanks;please;sorry
tío:río,frío,día,primo|river;cold;boss;cousin
tía:día,niña,tienda,prima|day;shop;boss;cousin
colega:colegio,cola,regla,vecino|school;queue;neighbour;boss
guay:hay,agua,muy,guion|boring;there is;ugly;warm
mola:mala,bola,cola,muela|it's boring;it hurts;it's hot;it's late
chulo:malo,chico,culto,claro|dirty;small;dark;boring
finde:fin,fiesta,fuente,lunes|end;party;week;holiday
peli:pelo,piel,pera,serie|hair;skin;series;song
porfa:porque,perfil,por,pero|sorry;hello;maybe;because
uni:una,unir,único,clase|school;one;class;union
boli:bola,bolsa,lápiz,bollo|ball;bag;pencil;book
curro:carro,corro,cura,curso|course;car;race;boss
currar:curar,cerrar,correr,comprar|to run;to close;to buy;to heal
pasta:pastel,pista,parte,pausa|cake;bank;bill;price
lío:frío,rico,libro,lado|joke;party;secret;game
chungo:chico,cinco,jugo,mango|easy;cheap;clean;safe
tranqui:tranvía,tronco,trampa,tampoco|hurry up;be careful;go away;me neither
bro:oro,pro,broma,brazo|gold;joke;arm;cousin
literal:litera,litoral,lateral,lugar|maybe;a little;finally;almost`.split('\n').map(l=>{const i=l.indexOf(':'),[a,b]=l.slice(i+1).split('|');return[l.slice(0,i),{es:a.split(','),en:b.split(';')}]})));
Object.assign(CLUE,{buenas:'to friends, any time of day','tío':'to a man you know well','tía':'to a woman you know well',colega:'the same for a man or a woman',porfa:'the short one, for friends',pasta:'money, not food',curro:'the slang one',currar:'the slang one',uni:'the short one',boli:'the short one',peli:'the short one',finde:'the short one',hola:'to anyone',amigo:'a man, the everyday word',trabajo:'the everyday word'});
[['amigo','tío','tía','colega','bro','mi amigo','mi colega'],['mucho','un montón'],['me gusta','me encanta','me flipa','mola','me renta'],['genial','guay','chulo','de locos','gran','qué pasada'],['me da pereza','me da palo','no me apetece'],['por favor','porfa'],['hola','buenas','qué pasa','qué tal','qué hay'],['trabajo','curro','currar'],['no te preocupes','tranqui','no pasa nada'],['cansado','hecho polvo'],['mal','chungo','peor'],['vale','venga']].forEach(g=>SAME.push(new Set(g)));
Object.assign(X,{'qué tal':'how\'s it going','ese':'that','el plan':'the plan','un plan':'a plan','el bar':'the bar','un bar':'a bar','una peli':'a film','este finde':'this weekend','mi colega':'my mate','muy guay':'really cool','tengo que':'I have to','mucha':'a lot of','un montón de':'loads of','hoy':'today','salimos':'we go out','no trabajo':'I don\'t work','me':'me, to me','qué hora es':'what time is it'});
Object.assign(ALT,{'buenas tío qué tal':['buenas qué tal tío'],'estoy hecho polvo tío':['tío estoy hecho polvo'],'tranqui no pasa nada':['no pasa nada tranqui'],'un café porfa':['porfa un café'],'quiero ver una peli este finde':['este finde quiero ver una peli'],'el bar es muy guay':['es muy guay el bar'],'el plan es de locos':['es de locos el plan'],'tranqui bro':['bro tranqui'],'pedro es mi colega':['mi colega es pedro']});

/* How formal each entry is, and where it belongs. 0 formal, 1 fine with anyone (the default), 2 casual, 3 slang. */
const LV={'anteriormente':[0],'en consecuencia':[0],'dicho sea de paso':[0],'por lo tanto':[0],'como resultado':[0],'debido a':[0],'Disculpe':[0],
'Vale':[2,'Spain'],'¡Venga!':[2,'Spain'],'oye':[2],'mira':[2],'fíjate':[2],'o sea':[2],'pues':[2],'total':[2],'en fin':[2],'¿Qué hay?':[2],'¿Qué cuentas?':[2],'¿Cómo estamos?':[2],'¡Madre mía!':[2],'Ni idea':[2],'No pasa nada':[2],'Me da igual':[2],'Para nada':[2],'¡Cuánto tiempo!':[2],'Dime qué pasa':[2],'loco':[2],'No me apetece':[1,'Spain'],'todo recto':[1,'Spain'],'Gusto en conocerte':[1,'Latin America'],'Un gusto':[1,'Latin America'],
'¡Qué fuerte!':[3,'Spain'],'¡Qué milagro!':[2,'Mexico'],
'buenas':[2],'colega':[2,'Spain'],'¿Qué pasa?':[2],'un montón':[2],'hecho polvo':[2],'un lío':[2],'Me da pereza':[2],'la peli':[2],'porfa':[2],'la uni':[2],'el boli':[2,'Spain'],'el finde':[2],'tranqui':[2],
'tío':[3,'Spain'],'tía':[3,'Spain'],'guay':[3,'Spain'],'mola':[3,'Spain'],'chulo':[2,'Spain'],'Me flipa':[3,'Spain'],'¡Qué pasada!':[3,'Spain'],'el curro':[3,'Spain'],'currar':[3,'Spain'],'la pasta':[3,'Spain'],'Me da palo':[3,'Spain'],'chungo':[2],'en plan':[3,'Spain'],'bro':[3],'Me renta':[3,'Spain'],'de locos':[3],'literal':[3]};

/* The same thing said two ways: [English, with anyone, with friends] */
const SW=[['I like it a lot','b:Me gusta|l:mucho.','b:Me mola|l:un montón.'],
['Hello, how are you?','n:Hola,|q:¿cómo estás?','n:Buenas,|c:tío,|n:¿qué tal?'],
['It\'s very good','b:Es|l:muy|l:bueno.','b:Es|l:muy|l:guay.'],
['I\'m very tired','b:Estoy|l:muy|l:cansado.','b:Estoy|l:hecho polvo.'],
['I have a lot of work','b:Tengo|l:mucho|m:trabajo.','b:Tengo|l:un montón de|m:curro.'],
['I love Spain','b:Me encanta|m:España.','b:Me flipa|m:España.'],
['Don\'t worry','n:No te preocupes.','n:Tranqui.'],
['I don\'t feel like working','b:No me apetece|b:trabajar.','b:Me da pereza|b:currar.'],
['It\'s a lot of money','b:Es|l:mucho|m:dinero.','b:Es|l:mucha|m:pasta.'],
['I want to see a film this weekend','b:Quiero|b:ver|m:una película|m:este fin de semana.','b:Quiero|b:ver|m:una peli|m:este finde.']];
Object.assign(X,{'me mola':'I like it','trabajar':'to work','dinero':'money','una película':'a film','este fin de semana':'this weekend'});

/* One idea, five places. [English, everywhere, Spain, Mexico, Argentina, Colombia] */
const PL=['Everywhere','Spain','Mexico','Argentina','Colombia'];
const RG=[['cool','genial','guay','chido','copado','bacano'],['mate','amigo','tío','güey','che','parce'],['work','trabajo','curro','chamba','laburo','chamba'],['money','dinero','pasta','lana','guita','plata'],['What\'s up?','¿Qué tal?','¿Qué pasa?','¿Qué onda?','¿Qué onda?','¿Qué tal?'],['car','','coche','carro','auto','carro'],['mobile phone','teléfono','móvil','celular','celular','celular']];
const RGN={Everywhere:'Safe in every Spanish-speaking country. Start here if you don\'t know where someone is from.',Spain:'What this app teaches first.',Mexico:'Güey is for close friends only. Said the wrong way, it\'s an insult.',Argentina:'Che gets someone\'s attention, like “hey, mate”. Uruguay shares most of these.',Colombia:'Bacano and parce are the most Colombian of these.'};

/* Relaxed sounds: [written, heard, note, 1 = copy it, 0 = just know it] */
const SND=[['¿Cómo estás?','comoestás','Words run together, with no gap between them. Everyone does this, everywhere.',1],
['cansado','cansao','In -ado words the d fades away. Normal in relaxed speech in Spain, for educated speakers too.',1],
['verdad, Madrid','verdá, Madrí','A d at the very end is barely there.',1],
['cansada, comido','keep the d','Don\'t drop it here. Outside the south of Spain and Chile it sounds rough.',1],
['para','pa','Very casual. Some people find it sloppy, so listen for it but say para.',0],
['nada, todo, muy','na, to, mu','You\'ll hear these mostly in very relaxed speech. Don\'t write them.',0],
['más o menos','má o meno','In the south, an s at the end of a word fades out.',0]];

/* A second chat. Lucía is your age and from Madrid. Same shape as the first. */
const TK2=[['n:Buenas,|c:tío.|n:¿Qué pasa?','Hiya, mate. What\'s up?'],
{h:'Tell her you\'re shattered, with loads of work.',a:'b:Estoy|l:hecho polvo.|l:Un montón de|m:curro.',e:'I\'m shattered. Loads of work.',x:[['Soy hecho polvo. Un montón de curro.','I\'m shattered. Loads of work. (wrong “am”)','How you feel takes estoy.'],['Estoy hecho pollo. Un montón de curro.','I\'m made of chicken. Loads of work.','Pollo is “chicken”. Polvo is “dust”.'],['Estoy hecho polvo. Un montón de carro.','I\'m shattered. Loads of cart.','A carro is a cart, or a car in Latin America. Work is curro.']]},
['n:Tranqui.|b:¿Vemos|m:una peli|m:este finde?','Chill. Shall we watch a film this weekend?'],
{h:'You like the plan.',a:'n:Vale,|b:me mola|m:el plan.',e:'OK, I like the plan.',x:[['Vale, molo el plan.','OK, I am cool the plan.','Mola works like gusta: it\'s me mola.'],['Vale, mi mola el plan.','OK, my like the plan.','Mi is “my”. It has to be me.'],['Disculpe, me gustaría mucho.','Excuse me, I would like that very much.','Correct, but far too polite for a mate. Disculpe is for strangers.']]},
['n:¡Guay!|m:¿El sábado?','Cool! Saturday?'],
{h:'You work on Saturday. Offer Sunday.',a:'m:El sábado|b:curro.|m:¿Y el domingo?',e:'I work on Saturday. How about Sunday?',x:[['El sábado curra. ¿Y el domingo?','He works on Saturday. How about Sunday?','Curra is he or she. For I, use -o.'],['El sábado cura. ¿Y el domingo?','He heals on Saturday. How about Sunday?','Cura is from curar, “to heal”. A priest is un cura too.'],['La sábado curro. ¿Y la domingo?','I work on Saturday. How about Sunday? (wrong “the”)','Days are el words: el sábado, el domingo.']]},
['n:Vale.|n:Venga,|n:¡nos vemos!','OK. Right, see you!'],
{a:'n:Venga,|y:hasta|m:el domingo,|c:tía.',e:'Right, see you Sunday, mate.',x:[['Venga, desde el domingo, tía.','Right, since Sunday, mate.','Desde is “since”. Until is hasta.'],['Venga, hasta el dominó, tía.','Right, until dominoes, mate.','Dominó is the game. Sunday is domingo.'],['Vengo, hasta el domingo, tía.','I\'m coming, until Sunday, mate.','Vengo is “I\'m coming”. The word you want is venga.']]}];
Object.assign(X,{'el sábado':'Saturday','el domingo':'Sunday','y el domingo':'and Sunday','vemos':'we watch, shall we watch','nos vemos':'see you','un montón de':'loads of','curro':'work, I work'});
PV.push(['Joder','F***, damn','Spain. You\'ll hear it all day from friends. Still a swear word, so never with strangers or at work.'],['Hostia','Bloody hell','Spain. It comes from the word for communion bread, so it can offend.'],['Coño','Damn, bloody hell','Spain. Milder than the English word it comes from, but still rude.'],['De puta madre','F***ing brilliant','Spain. A compliment, and very rude.']);

/* Right words for the moment: [English, to friends in Madrid, to your boss] */
const PR=[['I have a lot of work','Tengo un montón de curro.','Tengo mucho trabajo.'],['I\'m very tired','Estoy hecho polvo.','Estoy muy cansado.'],['It\'s very good','Es muy guay.','Es muy bueno.'],['Hello','Buenas, tío.','Hola, buenos días.'],['Please','Porfa.','Por favor.'],['That\'s amazing!','¡Qué pasada, tío!','¡Es increíble!'],['It\'s a problem','Es un lío, tío.','Es un problema.'],['I like the plan','Me mola el plan.','Me gusta el plan.']];
