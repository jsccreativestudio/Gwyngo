/* Single words. The idea: meet a word alone, see it in several different places, then recall it with nothing around it. */

/* Words that so far only lived inside phrases. [Spanish, English, job, how to say it, note] */
const ATOMS=[
['hasta','until','y','AS-ta','Works for time and place: until tomorrow, up to here.'],['el día','the day','m','DEE-a','Ends in -a but it\'s an el word.'],['la tarde','the afternoon','m','TAR-deh','Runs until it gets dark.'],['la noche','the night','m','NO-cheh','Evening and night.'],['mañana','tomorrow','m','ma-NYA-na','Also means “morning”: la mañana.'],['más','more','l','mas','With the accent.'],['menos','less','l','MEH-nos','The opposite of más.'],
['mi','my','c','mee','No accent. mí with one means “me” after a word like para.'],['el amigo','the friend','c','a-MEE-go','la amiga for a woman.'],['la madre','the mother','c','MA-dreh','mamá is “mum”.'],['el padre','the father','c','PA-dreh','papá is “dad”.'],['el hermano','the brother','c','air-MA-no','The h is silent.'],['la hermana','the sister','c','air-MA-na','Same word as brother, with -a.'],
['el nombre','the name','m','NOM-breh','Easy to mix up with hombre, man.'],['de','of, from','y','deh','One word does both jobs.'],['encantado','nice to meet you, delighted','l','en-kan-TA-do','encantada for a woman.'],['vivo','I live','b','BEE-bo','-o means I, for things happening now.'],['vives','you live','b','BEE-bes','-es means you.'],['en','in, on','y','en','Covers in, on and at.'],
['puedo','I can','b','PWEH-do','Follow it with any action: puedo ver.'],['ver','to see','b','vair','You know it from a ver, let\'s see.'],['para','for','y','PA-ra','Who or what something is for.'],['no','no, not','b','no','Goes right in front of the verb.'],
['puedes','you can','b','PWEH-des','As a question it asks a favour.'],['ayudar','to help','b','a-yoo-DAR','-ar is the ending for “to do something”.'],['repetir','to repeat','b','reh-peh-TEER','-ir is another “to do something” ending.'],['despacio','slowly','l','des-PA-thyo','The opposite is rápido.'],['otra','another, other','l','O-tra','otro for el words.'],['la vez','the time, occasion','m','beth','Counting times: once, twice. Time on a clock is hora. Time in general is tiempo.'],['significa','it means','b','seeg-nee-FEE-ka','Think “signifies”.'],
['hablo','I speak','b','AH-blo','-o means I, for things happening now.'],['aprendiendo','learning','b','a-pren-DYEN-do','-iendo is like -ing.'],['poco','little, not much','l','PO-ko','Un poco is “a little”.'],['cada','every, each','l','KA-da','Never changes its ending. Always followed by one thing: cada día.'],
['el baño','the toilet, bathroom','m','BA-nyo','ñ sounds like “ny” in canyon.'],['estamos','we are','b','es-TA-mos','-mos always means we.'],['la derecha','the right','m','deh-REH-cha','A la derecha: on the right.'],['la izquierda','the left','m','eeth-KYAIR-da','A la izquierda: on the left.'],['recto','straight','m','REK-to','Usually todo recto, straight on.'],['todo','all, everything','l','TO-do',''],
['la verdad','the truth','m','vair-DAD','-dad words are la words.'],['creo','I think, I believe','b','KREH-o',''],['así','like this, so','l','a-SEE',''],['serio','serious','l','SEH-ryo',''],['fuerte','strong','l','FWAIR-teh',''],['la idea','the idea','m','ee-DEH-a',''],['pasa','it happens','b','PA-sa','¿Qué pasa? is “what\'s happening?”'],['el tiempo','the time, weather','m','TYEM-po','Time you have or need, and also the weather. For “what time is it?” use hora.'],['la pena','the shame, pity','m','PEH-na','Shame as in “what a pity”. It also means sadness.'],
['la razón','the reason','m','ra-THON','Tener razón is “to be right”.'],['tienes','you have','b','TYEH-nes',''],['puede','he can, it can','b','PWEH-deh',''],['ser','to be','b','sair','For what something is. Soy, eres and es come from it.'],['igual','the same, equal','l','ee-GWAL','']];

/* Which single words each lesson teaches. */
const ONE={0:'hola estoy bien tú hasta luego',100:'día tarde noche mañana más menos',1:'yo tú él ella es mi',101:'amigo madre padre hermano hermana',2:'soy estoy está feliz muy',102:'cansado contento triste nervioso enfermo',3:'nombre cuál de dónde eres encantado',103:'vivo vives en cómo de',
4:'cuenta menú agua puedo ver',104:'café cerveza con sin para',5:'no quiero eso y',105:'quiero sí también nada nunca',6:'gracias entiendo puedes ayudar repetir',106:'despacio otra vez significa más',7:'hablo aprendiendo español inglés pero poco',107:'estudio trabajo escucho leo cada',8:'baño dónde aquí cerca estamos',108:'derecha izquierda recto todo lejos calle',
9:'guapa loco genial deliciosa mucho',109:'grande pequeño caro barato nuevo',10:'y~bueno pues mira oye verdad',110:'creo entonces además ahora vez',11:'porque primero luego eso pero',111:'así cuando aunque si o',12:'vale serio fuerte idea pasa',112:'venga tiempo pena madre bien',13:'razón tienes depende puede ser',113:'prefiero mejor peor igual todo'};

/* The same word in different places. */
const CX={
hola:[['n:Hola,|c:Pedro.','Hello, Pedro.'],['n:Hola|y:y|n:gracias.','Hello and thank you.'],['n:Hola,|b:soy|c:Joel.','Hello, I am Joel.']],
estoy:[['b:Estoy|l:cansado.','I am tired.'],['b:Estoy|m:en España.','I am in Spain.'],['b:No|b:estoy|l:mal.','I\'m not bad.']],
bien:[['b:Hablas|l:bien.','You speak well.'],['l:Todo|b:está|l:bien.','Everything is fine.'],['l:Muy|l:bien,|n:gracias.','Very well, thank you.']],
'tú':[['c:Tú|b:hablas|m:español.','You speak Spanish.'],['c:Tú|y:y|c:yo.','You and me.'],['c:Tú|y:primero.','You first.']],
y:[['c:Tú|y:y|c:yo.','You and me.'],['m:Agua|y:y|m:pan.','Water and bread.'],['b:Leo|y:y|b:escucho.','I read and listen.']],
hasta:[['y:Hasta|m:mañana.','Until tomorrow.'],['y:Hasta|m:aquí.','Up to here.'],['b:Trabajo|y:hasta|m:las dos.','I work until two.']],
luego:[['y:Luego|b:hablamos.','We\'ll talk later. (later we talk)'],['m:Agua|y:y|y:luego|m:café.','Water and then coffee.'],['y:Hasta|y:luego.','Until later.']],
'día':[['l:Cada|m:día|b:estudio.','Every day I study.'],['b:Es|c:mi|m:día.','It is my day.'],['b:Trabajo|l:todo el|m:día.','I work all day.']],
tarde:[['b:Estudio|m:por la|m:tarde.','I study in the afternoon.'],['m:Esta|m:tarde|b:trabajo.','This afternoon I work.']],
noche:[['b:Leo|m:por la|m:noche.','I read at night.'],['m:Esta|m:noche|b:trabajo.','Tonight I work.'],['l:Cada|m:noche|b:leo.','Every night I read.']],
'mañana':[['m:Mañana|b:trabajo.','Tomorrow I work.'],['m:¿Mañana|y:o|l:ahora?','Tomorrow or now?'],['y:Hasta|m:mañana.','Until tomorrow.']],
'más':[['b:Quiero|l:más.','I want more.'],['l:Más|m:agua,|n:por favor.','More water, please.'],['l:Más|l:despacio.','More slowly.']],
menos:[['l:Menos|m:agua.','Less water.'],['b:Hablo|l:menos.','I speak less.'],['l:Más|y:o|l:menos.','More or less.']],
yo:[['c:Yo|l:también.','Me too.'],['c:Tú|y:y|c:yo.','You and me.'],['c:Yo|b:trabajo|m:aquí.','I work here.']],
'él':[['c:Él|b:trabaja|m:aquí.','He works here.'],['b:Es|y:para|c:él.','It is for him.']],
ella:[['b:Es|y:para|c:ella.','It is for her.'],['c:Ella|b:trabaja|m:aquí.','She works here.']],
es:[['b:Es|c:mi|c:hermano.','He is my brother.'],['q:¿Cuánto|b:es?','How much is it?'],['c:Ella|b:es|c:mi|c:madre.','She is my mother.']],
mi:[['c:Mi|m:nombre|b:es|c:Joel.','My name is Joel.'],['c:Mi|m:casa.','My house.'],['b:Es|c:mi|m:café.','It is my coffee.']],
amigo:[['c:Mi|c:amigo|b:habla|m:inglés.','My friend speaks English. (a man)'],['c:Él|b:es|c:mi|c:amigo.','He is my friend.']],
madre:[['c:Mi|c:madre|b:lee.','My mother reads.'],['q:¿Dónde está|c:tu|c:madre?','Where is your mother?']],
padre:[['c:Mi|c:padre|b:trabaja.','My father works.'],['b:Es|y:para|c:mi|c:padre.','It is for my father.']],
hermano:[['c:Mi|c:hermano|b:está|l:enfermo.','My brother is ill.'],['b:Tengo|c:un|c:hermano.','I have a brother.']],
hermana:[['b:Tengo|c:una|c:hermana.','I have a sister.'],['c:Mi|c:hermana|b:lee.','My sister reads.']],
soy:[['b:Soy|y:de|m:Londres.','I am from London.'],['b:No|b:soy|c:Pedro.','I am not Pedro.'],['b:Soy|c:tu|c:amigo.','I am your friend.']],
'está':[['c:Pedro|b:está|m:aquí.','Pedro is here.'],['c:Mi|c:padre|b:está|l:cansado.','My father is tired.'],['q:¿Dónde|b:está|c:Pedro?','Where is Pedro?']],
feliz:[['c:Mi|c:hermano|b:está|l:feliz.','My brother is happy.'],['b:Estoy|l:feliz|m:aquí.','I am happy here.']],
muy:[['b:Es|l:muy|l:caro.','It is very expensive.'],['l:Muy|m:cerca.','Very near.'],['b:Hablas|l:muy|l:bien.','You speak very well.']],
cansado:[['c:Mi|c:padre|b:está|l:cansado.','My father is tired.'],['b:Estoy|l:cansado|l:ahora.','I am tired now.']],
contento:[['c:Pedro|b:está|l:contento.','Pedro is pleased.'],['b:No|b:estoy|l:contento.','I am not pleased.']],
triste:[['b:No|b:estoy|l:triste.','I am not sad.'],['q:¿Por qué|b:estás|l:triste?','Why are you sad?']],
nervioso:[['c:Mi|c:hermano|b:está|l:nervioso.','My brother is nervous.'],['b:No|b:estoy|l:nervioso.','I am not nervous.']],
enfermo:[['c:Mi|c:padre|b:está|l:enfermo.','My father is ill.'],['b:Creo que|b:estoy|l:enfermo.','I think I am ill.']],
nombre:[['c:Mi|m:nombre|b:es|c:Joel.','My name is Joel.'],['b:No sé|c:tu|m:nombre.','I don\'t know your name.'],['m:Un|m:nombre|m:español.','A Spanish name.']],
'cuál':[['q:¿Cuál|b:quieres?','Which one do you want?'],['q:¿Cuál|b:es|l:mejor?','Which one is better?']],
de:[['b:Soy|y:de|m:España.','I am from Spain.'],['m:La casa|y:de|c:Pedro.','Pedro\'s house. (the house of Pedro)'],['c:Un amigo|y:de|m:Londres.','A friend from London.']],
'dónde':[['q:¿Dónde|b:trabajas?','Where do you work?'],['q:¿Dónde|b:está|c:Pedro?','Where is Pedro?']],
eres:[['b:Eres|c:mi|c:amigo.','You are my friend.'],['b:Eres|y:de|m:Londres.','You are from London.'],['b:No|b:eres|c:Pedro.','You are not Pedro.']],
encantado:[['n:Hola,|l:encantado.','Hello, nice to meet you.'],['l:Encantado,|c:Pedro.','Nice to meet you, Pedro.']],
vivo:[['b:Vivo|y:con|c:Pedro.','I live with Pedro.'],['b:Vivo|m:aquí.','I live here.']],
vives:[['q:¿Dónde|b:vives?','Where do you live?'],['b:Vives|m:cerca.','You live near here.']],
en:[['b:Estoy|y:en|m:la calle.','I am in the street.'],['b:Vivo|y:en|m:España.','I live in Spain.'],['c:Ella|b:está|y:en|m:el baño.','She is in the bathroom.']],
'cómo':[['q:¿Cómo|b:estás?','How are you?'],['q:¿Cómo|b:se dice?','How do you say it?']],
cuenta:[['m:La|m:cuenta,|n:por favor.','The bill, please.'],['q:¿Dónde está|m:la|m:cuenta?','Where is the bill?'],['c:Mi|m:cuenta.','My bill.']],
'menú':[['m:El|m:menú|b:es|l:nuevo.','The menu is new.'],['b:No tengo|m:el|m:menú.','I don\'t have the menu.']],
agua:[['b:Quiero|m:agua.','I want water.'],['m:Agua|y:sin|m:gas.','Still water.'],['b:Necesito|m:agua.','I need water.']],
puedo:[['q:¿Puedo|b:ver?','Can I see?'],['b:No|b:puedo.','I can\'t.'],['q:¿Puedo|b:ayudar?','Can I help?']],
ver:[['b:Quiero|b:ver|m:el menú.','I want to see the menu.'],['q:¿Puedo|b:ver|m:la foto?','Can I see the photo?']],
'café':[['m:Un|m:café|y:sin|m:leche.','A coffee without milk.'],['m:El|m:café|b:está|m:aquí.','The coffee is here.']],
cerveza:[['m:Una|m:cerveza,|n:por favor.','A beer, please.'],['b:No quiero|m:cerveza.','I don\'t want beer.']],
con:[['b:Vivo|y:con|c:mi madre.','I live with my mother.'],['b:Hablo|y:con|c:Pedro.','I speak with Pedro.'],['m:Café|y:con|m:leche.','Coffee with milk.']],
sin:[['m:Café|y:sin|m:leche.','Coffee without milk.'],['y:Sin|m:duda.','Without a doubt.'],['b:Estoy|m:aquí|y:sin|c:Pedro.','I am here without Pedro.']],
para:[['m:Agua|y:para|c:Pedro.','Water for Pedro.'],['b:Es|y:para|c:ella.','It is for her.']],
no:[['n:No,|n:gracias.','No, thank you.'],['b:No|b:hablo|m:inglés.','I don\'t speak English.'],['n:¿Sí|y:o|n:no?','Yes or no?']],
quiero:[['b:Quiero|b:ver.','I want to see.'],['b:No|b:quiero|m:café.','I don\'t want coffee.'],['b:Quiero|m:agua.','I want water.']],
eso:[['q:¿Qué|b:es|m:eso?','What is that?'],['b:Quiero|m:eso.','I want that.'],['m:Eso|b:es|l:genial.','That is great.']],
'sí':[['n:Sí,|b:quiero.','Yes, I want to.'],['n:¿Sí|y:o|n:no?','Yes or no?'],['n:Sí,|n:gracias.','Yes, thank you.']],
'también':[['c:Tú|l:también.','You too.'],['b:Quiero|m:agua|l:también.','I want water too.']],
nada:[['b:No entiendo|m:nada.','I don\'t understand anything.'],['b:No tengo|m:nada.','I have nothing.'],['y:De|m:nada.','It\'s nothing, you\'re welcome.']],
nunca:[['l:Nunca|b:trabajo.','I never work.'],['b:No|b:leo|l:nunca.','I never read.']],
gracias:[['n:Gracias,|c:Pedro.','Thank you, Pedro.'],['n:No,|n:gracias.','No, thank you.'],['l:Muchas|n:gracias.','Many thanks.']],
entiendo:[['b:No|b:entiendo|m:nada.','I don\'t understand anything.'],['b:Entiendo|l:un poco.','I understand a little.']],
puedes:[['q:¿Puedes|b:ver?','Can you see?'],['b:Puedes|b:repetir.','You can repeat.'],['b:No|b:puedes.','You can\'t.']],
ayudar:[['b:Quiero|b:ayudar.','I want to help.'],['q:¿Puedo|b:ayudar?','Can I help?']],
repetir:[['q:¿Puedes|b:repetir?','Can you repeat?'],['b:Quiero|b:repetir.','I want to repeat.']],
despacio:[['l:Más|l:despacio.','More slowly.'],['b:Leo|l:despacio.','I read slowly.'],['b:Hablas|l:despacio.','You speak slowly.']],
otra:[['l:Otra|m:cerveza,|n:por favor.','Another beer, please.'],['l:Otra|m:foto.','Another photo.'],['b:Quiero|l:otra|m:cerveza.','I want another beer.']],
vez:[['l:Otra|m:vez.','Another time, again.'],['m:Esta|m:vez|b:entiendo.','This time I understand.'],['m:Una|m:vez.','One time, once.']],
significa:[['q:¿Qué|b:significa?','What does it mean?'],['b:No|b:significa|m:nada.','It doesn\'t mean anything.']],
hablo:[['b:Hablo|l:despacio.','I speak slowly.'],['b:Hablo|y:con|c:ella.','I speak with her.'],['b:No|b:hablo|m:inglés.','I don\'t speak English.']],
aprendiendo:[['b:Estoy|b:aprendiendo|l:mucho.','I am learning a lot.'],['c:Mi hermano|b:está|b:aprendiendo.','My brother is learning.']],
poco:[['b:Hablo|l:poco.','I speak little.'],['m:Un|l:poco|l:más.','A little more.'],['b:Entiendo|m:un|l:poco.','I understand a little.']],
'español':[['b:Entiendo|m:español.','I understand Spanish.'],['m:Un|m:nombre|m:español.','A Spanish name.']],
'inglés':[['b:Hablan|m:inglés|m:aquí.','They speak English here.'],['c:Mi padre|b:es|m:inglés.','My father is English.']],
pero:[['l:Caro,|y:pero|l:bueno.','Expensive, but good.'],['b:Quiero,|y:pero|b:no puedo.','I want to, but I can\'t.']],
estudio:[['b:Estudio|m:por la noche.','I study at night.'],['b:No|b:estudio|l:mucho.','I don\'t study much.']],
trabajo:[['b:Trabajo|m:cerca.','I work near here.'],['b:No|b:trabajo|m:aquí.','I don\'t work here.']],
escucho:[['b:Escucho|m:música.','I listen to music.'],['b:No|b:escucho.','I don\'t listen.']],
leo:[['b:Leo|l:mucho.','I read a lot.'],['b:Leo|m:el menú.','I read the menu.']],
cada:[['l:Cada|m:día.','Every day.'],['l:Cada|m:noche|b:leo.','Every night I read.'],['l:Cada|m:vez|l:mejor.','Better every time.']],
'baño':[['q:¿Dónde está|m:el|m:baño?','Where is the toilet?'],['m:El|m:baño|b:es|l:pequeño.','The bathroom is small.']],
'aquí':[['b:Vivo|m:aquí.','I live here.'],['m:Aquí|b:está.','Here it is.'],['y:Hasta|m:aquí.','Up to here.']],
cerca:[['b:Vivo|m:cerca.','I live near here.'],['l:Muy|m:cerca.','Very near.']],
estamos:[['b:Estamos|m:aquí.','We are here.'],['b:Estamos|l:bien.','We are well.'],['q:¿Dónde|b:estamos?','Where are we?']],
derecha:[['m:A la|m:derecha.','To the right.'],['m:La calle|b:está|m:a la|m:derecha.','The street is on the right.']],
izquierda:[['m:A la|m:izquierda.','To the left.'],['m:El baño|b:está|m:a la|m:izquierda.','The toilet is on the left.']],
recto:[['l:Todo|m:recto.','Straight on.'],['y:Luego|m:recto.','Then straight.']],
todo:[['l:Todo|b:está|l:bien.','Everything is fine.'],['b:Quiero|l:todo.','I want everything.'],['l:Todo|b:es|l:caro.','Everything is expensive.']],
lejos:[['b:Vivo|m:lejos.','I live far away.'],['l:Muy|m:lejos.','Very far.']],
calle:[['m:La|m:calle|b:es|l:grande.','The street is big.'],['b:Estoy|y:en|m:la|m:calle.','I am in the street.']],
guapa:[['c:Mi hermana|b:es|l:guapa.','My sister is beautiful.'],['c:Ella|b:es|l:muy|l:guapa.','She is very beautiful.']],
loco:[['b:¿Estás|l:loco?','Are you crazy?'],['c:Mi hermano|b:está|l:loco.','My brother is crazy.']],
genial:[['l:¡Genial,|n:gracias!','Great, thank you!'],['c:Pedro|b:es|l:genial.','Pedro is great.']],
deliciosa:[['m:La cerveza|b:está|l:deliciosa.','The beer is delicious.'],['m:La comida|b:es|l:deliciosa.','The food is delicious.']],
mucho:[['b:Trabajo|l:mucho.','I work a lot.'],['b:Hablas|l:mucho.','You speak a lot.'],['b:Me gusta|l:mucho.','I like it a lot.']],
grande:[['m:La calle|b:es|l:grande.','The street is big.'],['m:Un café|l:grande.','A big coffee.']],
'pequeño':[['m:Un café|l:pequeño.','A small coffee.'],['m:El menú|b:es|l:pequeño.','The menu is small.']],
caro:[['m:El menú|b:es|l:muy|l:caro.','The menu is very expensive.'],['m:El café|b:es|l:caro.','The coffee is expensive.']],
barato:[['b:Es|l:barato.','It is cheap.'],['m:Un café|l:barato.','A cheap coffee.']],
nuevo:[['b:Es|l:nuevo.','It is new.'],['m:Un menú|l:nuevo.','A new menu.']],
bueno:[['y:Bueno,|b:no sé.','Well, I don\'t know.'],['y:Bueno,|n:vale.','Well, OK.'],['y:Bueno,|n:hasta luego.','Well, see you later.']],
pues:[['y:Pues|n:sí.','Well, yes.'],['y:Pues|b:no quiero.','Well, I don\'t want to.']],
mira:[['y:Mira|m:eso.','Look at that.'],['y:Mira,|c:Pedro.','Look, Pedro.']],
oye:[['y:Oye,|c:Pedro.','Hey, Pedro.'],['y:Oye,|q:¿qué hora es?','Hey, what time is it?']],
verdad:[['b:Es|m:verdad.','It is true. (it is truth)'],['b:Quiero|m:la|m:verdad.','I want the truth.']],
creo:[['b:Creo|n:que sí.','I think so.'],['b:No|b:creo.','I don\'t think so.']],
entonces:[['y:Entonces|b:no quiero.','So then I don\'t want to.'],['y:Entonces,|q:¿qué|b:quieres?','So then, what do you want?']],
'además':[['y:Además,|b:es|l:caro.','Besides, it is expensive.'],['y:Además,|b:estoy|l:cansado.','Besides, I am tired.']],
ahora:[['b:Quiero|m:agua|l:ahora.','I want water now.'],['l:Ahora|b:entiendo.','Now I understand.']],
porque:[['y:Porque|b:quiero.','Because I want to.'],['b:Estudio|y:porque|b:me gusta.','I study because I like it.']],
primero:[['y:Primero,|m:agua.','First, water.'],['c:Tú|y:primero.','You first.']],
cuando:[['b:Leo|y:cuando|b:puedo.','I read when I can.'],['y:Cuando|b:trabajo,|b:no escucho.','When I work, I don\'t listen.']],
aunque:[['b:Es|l:bueno,|y:aunque|l:caro.','It is good, although expensive.'],['b:Trabajo|y:aunque|b:estoy|l:cansado.','I work although I am tired.']],
si:[['y:Si|b:puedes.','If you can.'],['b:No sé|y:si|b:puedo.','I don\'t know if I can.']],
o:[['n:¿Sí|y:o|n:no?','Yes or no?'],['m:¿Café|y:o|m:agua?','Coffee or water?']],
'así':[['l:Así|b:es.','That\'s how it is.'],['l:Así,|n:por favor.','Like this, please.']],
vale:[['n:Vale,|n:gracias.','OK, thank you.'],['n:Vale,|b:entiendo.','OK, I understand.']],
serio:[['c:Mi padre|b:es|l:serio.','My father is serious.'],['l:Muy|l:serio.','Very serious.']],
fuerte:[['c:Mi hermano|b:es|l:fuerte.','My brother is strong.'],['m:Un café|l:fuerte.','A strong coffee.']],
idea:[['b:Tengo|m:una|m:idea.','I have an idea.'],['b:Es|c:mi|m:idea.','It is my idea.']],
pasa:[['q:¿Qué|b:pasa?','What is happening?'],['b:No|b:pasa|m:nada.','Nothing is happening, no worries.']],
tiempo:[['b:No tengo|m:tiempo.','I don\'t have time.'],['b:Necesito|m:tiempo.','I need time.']],
pena:[['l:¡Qué|m:pena!','What a shame!'],['b:Es|m:una|m:pena.','It is a shame.']],
venga:[['n:Venga,|c:Pedro.','Come on, Pedro.'],['n:Venga,|n:vale.','Come on then, OK.']],
'razón':[['b:Tienes|m:razón.','You are right. (you have reason)'],['c:Pedro|b:tiene|m:razón.','Pedro is right. (he has reason)']],
tienes:[['b:¿Tienes|m:agua?','Do you have water?'],['b:Tienes|m:tiempo.','You have time.']],
depende:[['n:Depende|y:de|c:Pedro.','It depends on Pedro.'],['y:Bueno,|n:depende.','Well, it depends.']],
puede:[['c:Ella|b:puede|b:ayudar.','She can help.'],['c:Él|b:no|b:puede.','He can\'t.']],
ser:[['b:Puede|b:ser.','It can be, maybe.'],['b:Quiero|b:ser|c:tu amigo.','I want to be your friend.']],
prefiero:[['b:Prefiero|m:agua.','I prefer water.'],['b:Prefiero|m:el café.','I prefer the coffee.']],
mejor:[['l:Mucho|l:mejor.','Much better.'],['b:Estoy|l:mejor.','I am better.']],
peor:[['l:Mucho|l:peor.','Much worse.'],['b:Estoy|l:peor.','I am worse.']],
igual:[['b:Es|l:igual.','It is the same. (or: it doesn\'t matter)'],['l:Todo|b:es|l:igual.','Everything is the same.']]};

/* Near misses for multiple choice: look-alikes, opposites and wrong forms. Spanish | English */
const NR=Object.fromEntries(`hola:adiós,vale,gracias,ayer|goodbye;thank you;please;OK
estoy:soy,estás,está,eres|you are;he is;I was;I have
bien:bueno,mal,muy,mejor|badly;very;better;a lot
tú:yo,él,tu,te|I;he;your;we
y:o,pero,ni,a|or;but;if;with
hasta:desde,hacia,antes,entre|since;for;before;between
luego:lejos,ahora,antes,hoy|now;before;far;today
día:noche,tarde,mes,hora|night;week;hour;month
tarde:noche,semana,hora,cena|night;morning;evening meal;week
noche:tarde,mañana,semana,hora|afternoon;morning;day;week
mañana:ayer,hoy,noche,tarde|yesterday;today;tonight;later
más:menos,muy,mucho,casi|less;very;enough;almost
menos:más,mucho,muy,casi|more;a lot;almost;never
yo:tú,él,mi,me|you;he;me;we
él:ella,el,yo,tú|she;the;it;they
ella:él,ellos,esta,yo|he;they;this;we
es:está,son,eres,soy|he has;they are;you are;I am
mi:me,tu,su,yo|me;your;his;I
amigo:amiga,hermano,vecino,primo|brother;neighbour;cousin;boss
madre:padre,hermana,hija,abuela|father;sister;daughter;grandmother
padre:madre,hermano,hijo,abuelo|mother;brother;son;grandfather
hermano:hermana,primo,amigo,hijo|sister;cousin;son;friend
hermana:hermano,prima,hija,madre|brother;cousin;daughter;mother
soy:estoy,eres,es,son|you are;he is;they are;I have
está:esta,estoy,es,estás|this;I am;they are;you are
feliz:triste,fácil,cansado,fuerte|sad;easy;tired;lucky
muy:mucho,más,tan,poco|a lot;more;almost;too
cansado:casado,contento,enfermo,callado|married;pleased;bored;hungry
contento:cansado,triste,callado,tranquilo|tired;calm;sad;excited
triste:feliz,tímido,cansado,serio|happy;shy;angry;serious
nervioso:tranquilo,cansado,enfadado,contento|calm;angry;bored;sad
enfermo:sano,cansado,entero,nervioso|healthy;tired;hungry;closed
nombre:número,apellido,hombre,hambre|number;man;word;age
cuál:quién,cuándo,cómo,cuánto|who;when;how;where
de:en,a,por,con|in;to;with;for
dónde:cuándo,cómo,quién,cuál|when;how;who;why
eres:soy,es,estás,son|I am;he is;they are;you have
encantado:cansado,cantando,emocionado,enfadado|excited;tired;grateful;angry
vivo:vives,voy,bebo,vive|you live;I go;I drink;I see
vives:vivo,vive,vas,ves|I live;he lives;you go;you see
en:de,a,con,por|from;to;with;for
cómo:dónde,cuándo,quién,como|where;when;why;who
cuenta:cuento,cena,carta,comida|story;dinner;menu;change
menú:mesa,plato,mes,postre|table;plate;bill;dessert
agua:vino,leche,zumo,hielo|wine;milk;juice;ice
puedo:puedes,quiero,puede,tengo|you can;I want;he can;I must
ver:ir,ser,tener,oír|to go;to be;to have;to hear
café:té,vaso,zumo,caña|tea;cup;juice;cake
cerveza:cereza,cerca,copa,cabeza|cherry;bottle;head;drink
con:sin,por,en,para|without;for;in;from
sin:con,si,por,en|with;if;for;under
para:por,pero,hasta,con|but;until;with;from
no:sí,ni,nada,nunca|yes;never;nothing;nor
quiero:quieres,quiere,puedo,creo|you want;I can;I think;he wants
eso:este,esta,esto,ella|this;those;here;it
sí:no,si,así,también|no;if;so;maybe
también:tampoco,tan,siempre,todavía|neither;always;still;only
nada:nadie,nunca,todo,algo|nobody;never;everything;something
nunca:siempre,nada,nadie,ya|always;nothing;sometimes;nobody
gracias:perdón,hola,gratis,gracioso|sorry;please;free;hello
entiendo:entiendes,tengo,entonces,aprendo|you understand;I have;I learn;I listen
puedes:puedo,quieres,puede,debes|I can;you want;he can;you must
ayudar:andar,ayer,hablar,buscar|to walk;to speak;to look for;to call
repetir:pedir,recibir,decir,seguir|to ask for;to say;to receive;to continue
despacio:rápido,deprisa,después,despierto|quickly;loudly;afterwards;clearly
otra:esta,toda,una,otro|this;every;one;none
vez:voz,día,hora,vaso|voice;day;hour;way
significa:explica,dice,cree,sirve|it says;it explains;it works;it costs
hablo:hablas,habla,hablan,hago|you speak;he speaks;I do;I hear
aprendiendo:aprendo,entendiendo,hablando,leyendo|understanding;speaking;reading;teaching
poco:mucho,pico,nada,más|a lot;nothing;enough;too much
español:España,inglés,francés,especial|English;French;Spain;Italian
inglés:español,Inglaterra,francés,iglesia|Spanish;England;French;German
pero:para,porque,perro,o|because;dog;so;or
estudio:trabajo,estudias,leo,escucho|I work;you study;I read;I teach
trabajo:trabajas,estudio,viajo,busco|I travel;you work;I study;I look for
escucho:escribo,hablo,escuchas,leo|I write;I speak;you listen;I see
leo:veo,escribo,lees,luego|I see;I write;you read;I hear
cada:casa,todo,nada,otra|house;all;none;other
baño:año,bar,barrio,piso|year;kitchen;floor;bedroom
aquí:allí,ahí,ahora,así|there;now;outside;nowhere
cerca:lejos,cerveza,derecha,dentro|far;inside;straight;behind
estamos:somos,están,estoy,vamos|they are;we have;we go;I am
derecha:izquierda,recto,derecho,esquina|left;straight;corner;back
izquierda:derecha,esquina,recto,entrada|right;corner;entrance;end
recto:correcto,resto,lejos,cerca|left;far;near;behind
todo:nada,poco,solo,otro|nothing;only;other;enough
lejos:cerca,luego,allí,lento|near;then;there;high
calle:casa,calor,plaza,carta|house;square;letter;town
guapa:guapo,fea,grande,simpática|ugly;friendly;big;clever
loco:poco,local,listo,serio|clever;little;serious;lazy
genial:general,igual,especial,normal|general;equal;normal;awful
deliciosa:delicioso,preciosa,dulce,caliente|gorgeous;sweet;hot;cheap
mucho:muy,más,poco,tanto|very;more;a little;enough
grande:pequeño,ancho,largo,alto|small;long;new;heavy
pequeño:grande,corto,poco,joven|big;short;few;young
caro:barato,claro,raro,cara|cheap;clear;strange;free
barato:caro,bajo,gratis,barco|expensive;low;free;small
nuevo:nueve,viejo,joven,bueno|nine;old;young;good
bueno:bien,buena,malo,nuevo|look;but;listen;also
pues:después,pero,porque,puedes|but;never;later;listen
mira:oye,dime,ver,miro|listen;tell me;wait;come
oye:mira,hoy,dime,oír|look;today;tell me;wait
verdad:mentira,ciudad,edad,verde|lie;city;age;reason
creo:quiero,crees,sé,digo|I want;you think;I know;I say
entonces:antes,además,aunque,todavía|before;besides;still;although
además:entonces,aunque,antes,demasiado|although;before;too much;instead
ahora:antes,hora,luego,hoy|before;later;hour;today
porque:por qué,pero,aunque,para|why;but;although;for
primero:último,segundo,primo,tercero|last;second;cousin;next
cuando:cuándo,cuanto,donde,como|where;how much;who;while
aunque:porque,además,hasta,cuando|because;besides;until;when
si:sí,sin,ni,así|yes;without;nor;so
o:y,ni,a,no|and;nor;if;but
así:aquí,si,allí,casi|here;if;almost;there
vale:vela,claro,vamos,vaya|of course;come on;no way;sorry
serio:cierto,triste,solo,seguro|certain;sad;alone;sure
fuerte:suerte,frente,débil,fuera|luck;weak;outside;front
idea:día,duda,palabra,pregunta|doubt;word;question;day
pasa:pasas,para,pesa,paso|it stops;it weighs;you pass;it begins
tiempo:vez,templo,hora,trabajo|hour;work;temple;minute
pena:suerte,fiesta,risa,pan|bread;luck;laugh;fear
venga:vengo,venta,viene,tenga|stop it;let go;look out;never mind
razón:corazón,ración,verdad,duda|heart;portion;truth;doubt
tienes:tengo,tiene,quieres,vienes|I have;he has;you want;you come
depende:aprende,defiende,entiende,después|it ends;he learns;it seems;it matters
puede:puedo,pueden,quiere,debe|I can;they can;he wants;he must
ser:estar,es,ver,ir|to have;to see;to go;to know
prefiero:quiero,prefieres,puedo,pido|I want;you prefer;I ask for;I need
mejor:mayor,peor,mujer,bueno|worse;older;woman;good
peor:mejor,pero,menor,malo|better;but;younger;bad
igual:siempre,ideal,alguno,distinto|always;ideal;different;every`.split('\n').map(l=>{const i=l.indexOf(':'),[a,b]=l.slice(i+1).split('|');return[l.slice(0,i),{es:a.split(','),en:b.split(';')}]}));
Object.assign(X,{'las dos':'two o\'clock','pan':'bread','por la':'in the','esta':'this','trabaja':'he or she works','trabajas':'you work','lee':'he or she reads','casa':'house','tengo':'I have','un':'a','una':'a','tu':'your','la casa':'the house','se dice':'do you say, one says','duda':'doubt','muchas':'many','a la':'to the, on the','la':'the','el':'the','todo el':'all the','que sí':'that yes, so','no puedo':'I can\'t','tiene':'he or she has','necesito':'I need','la cerveza':'the beer','mi hermano':'my brother','mi hermana':'my sister','mi padre':'my father','mi amigo':'my friend','por la noche':'at night','no escucho':'I don\'t listen','tu amigo':'your friend','muchas gracias':'many thanks','quiero':'I want','comida':'food'});

/* The chat. Your turn: a = right answer, e = its English, x = [wrong answer, its English, why it is wrong]. */
TK.length=0;TK.push(
['n:Hola, ¿qué tal?','Hi, how\'s it going?'],
{a:'b:Estoy|l:bien,|n:¿y tú?',e:'I\'m well, and you?',x:[['Soy bien, ¿y tú?','I am good (as a person), and you?','How you feel takes estoy. Soy is for who you are.'],['Estás bien, ¿y tú?','You are well, and you?','Estás is “you are”. For I am, end it in -oy.'],['Estoy bien, ¿y yo?','I\'m well, and me?','Yo is “I”. To turn it back to him, use tú.']]},
['l:Muy bien.|q:¿Cuál|b:es|m:tu nombre?','Very well. What\'s your name?'],
{a:'c:Mi|m:nombre|b:es|c:Joel.|l:Encantado.',e:'My name is Joel. Nice to meet you.',x:[['Tu nombre es Joel. Encantado.','Your name is Joel. Nice to meet you.','Tu is “your”. Yours is mi.'],['Me nombre es Joel. Encantado.','Me name is Joel. Nice to meet you.','Me is “me”. My is mi.'],['Mi nombre está Joel. Encantado.','My name is Joel. (wrong “is”)','Saying what something is takes es. Está is for how or where it is.']]},
['q:¿Hablas|m:español?','Do you speak Spanish?'],
{a:'b:Hablo|l:un poco.|b:Estoy aprendiendo.',e:'I speak a little. I\'m learning.',x:[['Hablas un poco. Estás aprendiendo.','You speak a little. You\'re learning.','The -as ending is “you”. For I, use -o.'],['Habla un poco. Está aprendiendo.','He speaks a little. He\'s learning.','That talks about someone else.'],['Hablo un poco. Soy aprendiendo.','I speak a little. I am learning. (wrong “am”)','With an -ing word like aprendiendo, “I am” is always estoy.']]},
['l:¡Genial!|q:¿Te gusta|m:la comida|m:en España?','Great! Do you like the food in Spain?'],
{h:'You didn\'t catch that. Ask him to say it again.',a:'n:Disculpa,|b:¿puedes|b:repetir|m:eso?',e:'Sorry, can you repeat that?',x:[['Disculpa, ¿puedo repetir eso?','Sorry, can I repeat that?','Puedo is “I can”. You want him to do it.'],['Disculpa, ¿puedes pedir eso?','Sorry, can you order that?','Pedir is “to ask for” or “order”. Repeat is repetir.'],['Disculpa, ¿puedes repites eso?','Sorry, can you you-repeat that?','After puedes the action stays in its -r form: repetir.']]},
['n:No te preocupes.|q:¿Te gusta|m:la comida?','Don\'t worry. Do you like the food?'],
{h:'You like it a lot.',a:'n:Sí,|b:me gusta|l:mucho.',e:'Yes, I like it a lot.',x:[['Sí, te gusta mucho.','Yes, you like it a lot.','Te is for “you”. Answer with me.'],['Sí, mi gusta mucho.','Yes, my like it a lot.','Mi is “my”. It has to be me gusta.'],['Sí, me gusta muy.','Yes, I like it very.','Muy needs a describing word after it. On its own, use mucho.']]},
['y:Bueno,|y:hasta|m:mañana.','Well, see you tomorrow.'],
{a:'n:Vale,|y:hasta|m:mañana.',e:'OK, see you tomorrow.',x:[['Vale, desde mañana.','OK, from tomorrow.','Desde is “from” or “since”. Until is hasta.'],['Vale, hasta ayer.','OK, until yesterday.','Ayer is “yesterday”.'],['Vale, hasta luego mañana.','OK, until later tomorrow.','Pick one: hasta luego or hasta mañana.']]});

/* Some English words have two Spanish answers. Alone, they need a clue. */
const CLUE={luego:'after that, or later on',entonces:'so, in that case',soy:'who you are',estoy:'how you feel, or where you are',es:'what something is like','está':'where it is, or how it is right now',vez:'counting: once, twice',tiempo:'what you have or need, or the weather',amigo:'a man',guapa:'about a woman',otra:'for a la word',deliciosa:'for a la word',caro:'for an el word',grande:'after the thing it describes',cuando:'joining two parts, not asking','cómo':'asking',eres:'who someone is, or what they are like',estamos:'where we are, or how we feel',ser:'what something is, not how or where',para:'who something is for',cada:'before one thing, like “day”',derecha:'the opposite of left',bien:'how something is going','y~bueno':'to open a sentence',pues:'to open a sentence, with a pause','cuál':'choosing between things',bueno:'describes a thing'};
Object.assign(X,{'dar las gracias':'to say thank you (give the thanks)','que':'that','en español':'in Spanish','un amigo':'a friend','un menú':'a menu'});

/* Phrases that can answer the same question. They are never set against each other as right and wrong. */
const SAME=`antes que nada,para empezar,primero|por lo tanto,en consecuencia,por eso,así que,como resultado,entonces,total,pues|debido a,a causa de,gracias a|es decir,o sea,quiero decir,en otras palabras,mejor dicho,me refiero a|específicamente,en particular,en especial,especialmente,sobre todo,principalmente|en realidad,de verdad,realmente,la verdad es que,lo cierto es que,en serio|sin lugar a dudas,sin duda,definitivamente,por supuesto,claro,obviamente,seguro,exacto,así es|cambiando de tema,hablando de otra cosa|por cierto,a propósito,de paso,dicho sea de paso,entre paréntesis,como comentario aparte,ya que estamos,hablando de eso|en fin,total,en resumen,para terminar,en conclusión,finalmente,al final|como sea,de todas formas,en cualquier caso,en fin|después,luego,más tarde,entonces,después de|antes,anteriormente|mientras tanto,al mismo tiempo|ya que,como,porque,debido a,pues|no sé,no lo sé,ni idea|no creo,no me parece,lo dudo,para nada,no estoy de acuerdo|te quiero,te amo|guapa,hermosa,preciosa,eres una mujer hermosa,eres muy guapa|gusto en conocerte,encantado de conocerte,un gusto,encantado|hola,qué tal,hola qué tal,hola cómo estás,cómo va todo,cómo estamos,qué hay,qué cuentas|hasta luego,adiós te veo pronto,hasta mañana|qué milagro,cuánto tiempo|no pasa nada,no te preocupes|me gusta,me encanta|quiero,me gustaría|mi nombre es joel,me llamo|cuál es tu nombre,cómo te llamas|soy,estoy|es,está|en el,en la|disculpe,lo siento|qué fuerte,madre mía,en serio|mira,fíjate,oye|puedes repetir eso,qué significa|genial,gran,bueno|vale,claro,por supuesto|cuál,qué|bien,bueno,estoy bien`.split('|').map(g=>new Set(g.split(',')));

/* Build it: other orders that are also good Spanish, so a right answer is never marked wrong. */
const ALT={'estoy muy bien gracias':['gracias estoy muy bien'],'ella es mi amiga':['mi amiga es ella'],'él es mi hermano':['mi hermano es él'],'ella está feliz':['está feliz ella'],
'me gustaría la cuenta por favor':['por favor me gustaría la cuenta'],'primero me gustaría agua por favor':['por favor primero me gustaría agua','primero por favor me gustaría agua','me gustaría agua primero por favor'],
'lo siento no me gusta eso':['no me gusta eso lo siento','lo siento eso no me gusta','eso no me gusta lo siento'],'me gusta la comida':['la comida me gusta'],'lo siento no entiendo eso':['no entiendo eso lo siento'],
'dónde está el baño':['el baño dónde está'],'el baño está cerca':['está cerca el baño','cerca está el baño'],'a ver el menú está aquí':['a ver aquí está el menú','a ver está aquí el menú'],'mira el baño está aquí':['mira aquí está el baño','mira está aquí el baño'],
'la comida es deliciosa':['es deliciosa la comida'],'él está loco':['está loco él'],'lo siento ni idea':['ni idea lo siento'],'para mí un café con leche por favor':['por favor para mí un café con leche','un café con leche para mí por favor','un café con leche por favor para mí'],
'me gustaría una cerveza por favor':['por favor me gustaría una cerveza'],'quiero agua por favor':['por favor quiero agua'],'lo siento no quiero nada':['no quiero nada lo siento'],'disculpa más despacio por favor':['disculpa por favor más despacio','más despacio por favor disculpa'],
'estudio español cada día':['cada día estudio español','estudio cada día español'],'el baño está a la derecha':['a la derecha está el baño','está a la derecha el baño'],'el café es muy barato':['es muy barato el café'],'el baño es un poco pequeño':['es un poco pequeño el baño'],
'creo que el baño está aquí':['creo que aquí está el baño','creo que está aquí el baño'],'a veces no entiendo':['no entiendo a veces'],'me gusta aunque es muy caro':['aunque es muy caro me gusta'],'no entiendo cuando hablas':['cuando hablas no entiendo'],'lo siento qué pena':['qué pena lo siento'],'madre mía qué bien':['qué bien madre mía'],'me encanta españa':['españa me encanta']};
