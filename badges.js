/* The badge library. Each family is one thing you do, with steps that get harder.
   A badge is only ever read from what's saved, so anything you've already done counts. Never change an id: earned badges are stored against it. */
const BCAT=[['days','Showing up','fire','c'],['xp','Points and levels','bolt','y'],['les','Lessons','learn','b'],['word','Words','words','m'],['gr','Gwyngo','gringo','y'],['sen','Sentences','build','l'],['gram','Grammar','grammar','b'],['play','Practice','practise','q'],['acc','Getting it right','target','m'],['sl','Real talk','talk','c'],['odd','Special moments','gift','b']];
const BADGES=(LSN,UNITS,LG={})=>{
const L=[],JP=LG.JP,AR=LG.AR,NL=JP||AR,GM=LG.gm||15;
/* cat, family key, icon, colour, what it reads, what to do, steps: [goal, name, id if it isn't key+goal] */
const F=(cat,key,ic,k,v,how,st)=>st.forEach(([g,n,id],i)=>L.push({id:id||key+g,cat,fam:key,ic,k,v,g,n,how:how(g.toLocaleString('en-GB'),g),i,of:st.length}));
const one=(cat,id,ic,k,v,n,how)=>L.push({id,cat,fam:id,ic,k,v,g:1,n,how,i:0,of:1});
const s=(g,a,b)=>g==1?a:b;

F('days','s','fire','c',x=>x.best,g=>`Play ${g} days in a row`,[[3,'Three days'],[7,'One week'],[14,'Two weeks'],[21,'Three weeks'],[30,'One month'],[50,'Fifty days'],[75,'Unbroken'],[100,'Triple digits'],[150,'Second nature'],[200,'Two hundred'],[365,'A full year']]);
F('days','ad','cal','m',x=>x.active,g=>`Play on ${g} different days`,[[5,'Finding time'],[10,'Ten days in'],[25,'A regular'],[50,'Part of the week'],[100,'A hundred days'],[200,'Always around'],[300,'Part of the furniture'],[500,'Five hundred days']]);
F('days','gd','target','y',x=>x.goal,(g,n)=>`Meet your daily goal ${s(n,'once',g+' times')}`,[[1,'On target'],[5,'Five for five'],[10,'Ten out of ten'],[25,'Reliable'],[50,'Like clockwork'],[100,'Goal machine'],[200,'Never short']]);

F('xp','x','bolt','y',x=>x.xp,g=>`Earn ${g} XP in total`,[[500,'Warming up'],[1000,'First thousand'],[2500,'Gathering pace'],[5000,'Five thousand'],[10000,'Ten thousand'],[20000,'Heavy hitter'],[35000,'Powerhouse'],[50000,'Fifty thousand'],[75000,'Unstoppable'],[100000,'Six figures']]);
F('xp','xd','fire','c',x=>x.day,g=>`Earn ${g} XP in one day`,[[300,'Good day'],[500,'Big day'],[750,'Huge day'],[1000,'Thousand in a day'],[1500,'All in'],[2000,'What a day']]);
F('xp','lv','star','l',x=>x.lvl,g=>`Reach level ${g}`,[[3,'Level 3'],[5,'Level 5'],[7,'Level 7'],[10,'Level 10'],[15,'Level 15'],[20,'Level 20'],[25,'Level 25'],[30,'Level 30'],[40,'Level 40']]);

F('les','l','learn','b',x=>x.les,(g,n)=>n==1?'Finish a lesson':n==LSN?'Finish every lesson':`Finish ${g} lessons`,[[1,'First lesson','first'],[5,'Five down'],[10,'Double figures'],...(NL?[[20,'Twenty down'],[Math.round(LSN/2),'Halfway','half'],[LSN-10,'Nearly there']]:[[17,'Halfway','half'],[25,'Nearly there']]),[LSN,'The whole course','lall']]);
F('les','st','star','y',x=>x.stars,(g,n)=>n==LSN*3?'Earn every star':`Earn ${g} lesson stars`,[[10,'Ten stars'],[25,'Stargazer'],[50,'Fifty stars'],[75,'Constellation'],...(NL?[[120,'Galaxy']]:[]),[LSN*3,'Every star','stall']]);
F('les','p3','star','m',x=>x.three,(g,n)=>n==1?'Get 3 stars on a lesson':n==LSN?'Get 3 stars on every lesson':`Get 3 stars on ${g} lessons`,[[1,'Spotless','clean'],[5,'High standards'],[10,'Ten clean sheets'],[20,'Perfectionist'],[LSN,'Flawless','p3all']]);
UNITS.forEach((u,i)=>one('les','u'+i,'learn','byl'[i%3],x=>x.unit[i]?1:0,u,`Finish every lesson in “${u}”`));

F('word','w','words','m',x=>x.met,g=>`Meet ${g} words and phrases`,[[10,'Ten words'],[25,'25 words'],[50,'Fifty words'],[75,'Seventy-five'],[100,'100 words'],[150,'Growing fast'],[200,'Two hundred words'],[250,'Walking dictionary'],[300,'Three hundred words'],[NL?LG.w:370,'The whole bank']]);
F('word','k','fixes','y',x=>x.known,(g,n)=>`Know ${g} ${s(n,'word','words')} by heart (all three dots)`,[[1,'It stuck'],[10,'Solid ten'],[25,'Solid 25'],[50,'Solid fifty'],[100,'Rock solid'],[150,'Carved in stone'],[200,'Total recall'],[300,'Never forgets']]);
F('word','nd','add','b',x=>x.newDay,g=>`Meet ${g} new words in one day`,[[10,'Hungry'],[20,'Very hungry'],[30,'Word feast']]);
F('word','ow','add','l',x=>x.own,(g,n)=>`Add ${s(n,'your own word',g+' words of your own')}`,[[1,'Collector','own'],[5,'Curator'],[10,'Your own shelf'],[25,'Your own library'],[50,'Lexicographer']]);
for(const[c,n,a,b]of[['c','people','People person','Full house'],['b','doing','Get moving','Man of action'],['m','thing','Name that thing','Label maker'],['l','describing','Colourful','Fine detail'],['y','linking','Joined up','Glue'],['q','question','Curious','Interrogator'],['n','ready-made','Ready to go','Never stuck']]){
 F('word','wc_'+c+'_','words',c,x=>x.met_[c]||0,g=>`Meet ${g} ${n} words`,[[10,a],[c=='q'?20:25,b]]);
 one('word','wk_'+c,'star',c,x=>(x.known_[c]||0)/10>=1?1:0,`${a} for good`,`Know 10 ${n} words by heart`)}

if(AR){F('word','lt','letters','b',x=>x.let_,(g,n)=>`Meet ${g} letters`,[[6,'First letters'],[LG.k,'The whole alphabet']]);F('word','lk','letters','y',x=>x.letK,g=>`Know ${g} letters by heart`,[[6,'Reading bits'],[LG.k,'Reads everything']])}
if(JP){F('word','lt','letters','b',x=>x.let_,(g,n)=>n==LG.k?'':`Meet ${g} letters`,[[10,'First letters'],[46,'A whole alphabet'],[90,'Both alphabets']]);F('word','lk','letters','y',x=>x.letK,g=>`Know ${g} letters by heart`,[[10,'Reading bits'],[46,'Reading for real'],[90,'Reads everything']])}
F('gr','gr','gringo','y',x=>x.ev.gr||0,(g,n)=>`Say ${s(n,'something',g+' things')} to Gwyngo`,[[1,'First words out loud'],[10,'Breaking the ice'],[25,'Chatty'],[50,'Good company'],[100,'A hundred replies'],[250,'Old friends'],[500,'Never shuts up'],[1000,'A thousand replies']]);
F('gr','gl','chat','q',x=>x.ev.gl||0,g=>`Give ${g} replies in one conversation`,[[5,'Proper chat'],[10,'Lost track of time'],[20,'Put the world to rights']]);
F('gr','gg','fixes','m',x=>x.ev.gg||0,(g,n)=>`Say ${s(n,'something Gwyngo doesn\'t need to correct',g+' things Gwyngo doesn\'t need to correct')}`,[[1,'No notes'],[10,'Ten without a fix'],[50,'Hard to fault'],[100,'Smooth talker'],[250,'Sounds natural']]);
F('gr','ge','ear','b',x=>x.ev.ge||0,(g,n)=>`Say a line back so every word comes through${s(n,'',`, ${g} times`)}`,[[1,'Loud and clear'],[10,'Clear speaker'],[50,'Crystal clear']]);
for(const[k,n,h]of[['chat','Small talk pro','Just chat'],['bar',NL?'Café regular':'Regular at the bar',NL?'Order in a café':'Order in a bar'],['meet','Life of the party','Meet someone'],['way','Knows the way','Ask the way'],['plan','Social planner','Make plans'],['day','How was your day?','About your day']])L.push({id:'gs'+k,cat:'gr',fam:'gs'+k,ic:'gringo',k:{chat:'q',bar:'y',meet:'c',way:'m',plan:'b',day:'l'}[k],v:x=>x.ev['gs_'+k]||0,g:5,n,how:`Give 5 replies in “${h}”`,i:0,of:1});
F('gr','gsn','gringo','l',x=>x.scenes,g=>`Try ${g} of Gwyngo's scenes`,[[3,'Out and about'],[6,'Seen every scene']]);

F('sen','b','build','l',x=>x.sum.b,(g,n)=>`Win ${g} sentence ${s(n,'challenge','challenges')}`,[[1,'First sentence'],[10,'Bricklayer'],[25,'Site manager'],[50,'Architect'],[100,'Master builder'],[250,'Built a city']]);
F('sen','ch','chat','q',x=>x.ev.chat||0,(g,n)=>`Finish the written chat${s(n,'',` ${g} times`)}`,[[1,'Small talker','chat'],[5,'Keeps talking'],[20,'Knows the script']]);
F('sen','t','chat','c',x=>x.sum.t,g=>`Give ${g} replies, to Gwyngo or in the chat`,[[10,'Ten replies'],[50,'Always answers'],[100,'Hundred replies'],[300,'Good talker'],[750,'Could talk all day']]);

F('gram','gt','grammar','b',x=>x.gmt,(g,n)=>n==GM?'Practise every grammar rule':`Practise ${g} grammar ${s(n,'rule','rules')}`,[[1,'Rule of one'],[5,'Making sense'],[10,'Rule book'],[GM,'Knows the rules']]);
F('gram','g3','star','y',x=>x.gm3,(g,n)=>`Get 3 stars on ${n==GM?'every grammar rule':g+' grammar '+s(n,'rule','rules')}`,[[1,'Stickler'],[5,'Sharp eye'],[10,'Grammar guru'],[GM,'No slip gets past']]);
F('gram','gq','fixes','m',x=>x.ev.gq||0,g=>`Get ${g} grammar questions right`,[[25,'Getting the pattern'],[100,'Pattern spotter'],[250,'Second skin'],[500,'Thinks in '+(LG.n||'Spanish')]]);
F('gram','gk','shield','l',x=>x.ev.gk||0,(g,n)=>`Check ${s(n,'something you\'ve written',g+' things you\'ve written')}`,[[1,'First draft'],[10,'Proofreader'],[50,'Editor'],[100,'Published author']]);

F('play','r','practise','q',x=>x.sum.r,g=>`Finish ${g} rounds`,[[5,'Five rounds'],[10,'Ten rounds'],[25,'In the habit'],[50,'Fifty rounds'],[100,'Hundred rounds'],[250,'Marathon'],[500,'Ultra marathon'],[1000,'A thousand rounds']]);
F('play','rd','fire','c',x=>x.max.r,g=>`Finish ${g} rounds in one day`,[[5,'On a roll'],[10,'Can\'t stop'],[20,'Send help']]);
F('play','sp','clock','b',x=>x.ev.speed||0,g=>`Score ${g} in a speed round`,[[10,'Quick start'],[15,'Quick thinker','speed'],[20,'Fast'],[25,'Very fast'],[30,'Lightning'],[35,'Blur'],[40,'Untouchable']]);
F('play','sr','clock','m',x=>x.sum.s,(g,n)=>`Play ${g} speed ${s(n,'round','rounds')}`,[[1,'On your marks'],[10,'Sprinter'],[50,'Lives for the clock']]);
for(const[k,ic,c,n,h]of[['spell','fixes','l','Speller','Spell it'],['match','pairs','m','Matchmaker','Match up'],['hear','ear','b','Good listener','Listening'],['lis','wave','m','Sharp ears','Listen and build'],['num','numbers','q','Number cruncher','Numbers']])F('play','g'+k,ic,c,x=>x.ev['g_'+k]||0,(g,n)=>n==1?`Finish a round of ${h}`:`Finish ${g} rounds of ${h}`,[[1,n],[10,n+' II'],[50,n+' III']]);
F('play','ms','bolt','y',x=>x.ms,(g,n)=>`Finish ${g} daily ${s(n,'mission','missions')}`,[[1,'Mission done'],[10,'Agent'],[25,'Special agent'],[50,'Top agent'],[100,'Hundred missions'],[250,'Legendary agent']]);
F('play','m3','target','c',x=>x.msAll,(g,n)=>`Finish all three missions in a day${s(n,'',`, ${g} times`)}`,[[1,'Clean sweep'],[7,'Seven sweeps'],[30,'Thirty sweeps']]);

F('acc','c','bolt','y',x=>x.max.c,g=>`Get ${g} right in a row in one round`,[[5,'Five in a row'],[10,'Ten in a row'],[15,'Fifteen in a row'],[20,'Twenty in a row']]);
F('acc','cx','fire','c',x=>x.ev.cx||0,g=>`Get ${g} right in a row, across rounds, without closing the app`,[[25,'Hot streak'],[50,'On fire'],[75,'Red hot'],[100,'A hundred in a row'],[200,'Is this even hard?']]);
F('acc','ok','fixes','m',x=>x.ev.ok||0,g=>`Get ${g} answers right`,[[50,'Fifty right'],[250,'250 right'],[500,'Five hundred right'],[1000,'A thousand right'],[2500,'2,500 right'],[5000,'Five thousand right'],[10000,'Ten thousand right']]);
F('acc','pf','star','l',x=>x.ev.pf||0,(g,n)=>`Finish ${s(n,'a practice round',g+' practice rounds')} with no mistakes`,[[1,'Clean round'],[10,'Ten clean rounds'],[25,'Steady hand'],[50,'Fifty clean rounds'],[100,'Ice cold']]);

if(AR){F('sl','gmo','pairs','b',x=>x.ev.g_mo||0,(g,n)=>n==1?'Finish a round of Say it in Moroccan':`Finish ${g} rounds of Say it in Moroccan`,[[1,'Two ways to say it'],[10,'Switches easily']]);F('sl','ml','flag','c',x=>x.maLes,(g,n)=>n==8?'Finish every Morocco lesson':`Finish ${g} Morocco ${s(n,'lesson','lessons')}`,[[1,'First taste of Morocco'],[4,'Halfway to the souk'],[8,'Ready for Morocco']]);F('sl','mw','talk','y',x=>x.maMet,g=>`Meet ${g} Moroccan words`,[[6,'Salām'],[24,'Sounds local'],[48,'Labās!']]);F('sl','mo','words','m',x=>x.ev.mo||0,(g,n)=>`See how Morocco says it${s(n,'',`, ${g} times`)}`,[[1,'Curious'],[25,'Two for one'],[100,'Knows both']]);for(const[k,n,h]of[['souk','Hard bargain','In a Moroccan market'],['mcafe','One mint tea','In a Moroccan café'],['mtaxi','Front seat','In a Moroccan taxi']])L.push({id:'gs'+k,cat:'sl',fam:'gs'+k,ic:'gringo',k:{souk:'y',mcafe:'c',mtaxi:'m'}[k],v:x=>x.ev['gs_'+k]||0,g:5,n,how:`Give 5 replies in “${h}”`,i:0,of:1})}
if(!NL){F('sl','sl','talk','c',x=>x.slang,g=>`Meet ${g} slang and casual words`,[[5,'Picking it up'],[10,'Street smart'],[20,'One of the group'],[30,'Fluent in slang']]);
F('sl','sn','learn','q',x=>x.slLes,(g,n)=>n==6?'Finish every slang lesson':`Finish ${g} slang ${s(n,'lesson','lessons')}`,[[1,'Off the textbook'],[3,'Half the slang'],[6,'Real talker']]);
F('sl','rg','pairs','y',x=>x.ev.g_reg||0,(g,n)=>`Play Slang or not ${s(n,'once',g+' times')}`,[[1,'Knows the room'],[10,'Reads the room'],[30,'Owns the room']])}

one('odd','early','sun','y',x=>x.ev.h_early||0,'Early bird','Earn XP between 5 and 8 in the morning');
one('odd','lunch','sun','l',x=>x.ev.h_lunch||0,'Lunch break','Earn XP between 12 and 2');
one('odd','owl','moon','b',x=>x.ev.h_owl||0,'Night owl','Earn XP between 11 at night and 2 in the morning');
one('odd','wkend','cal','c',x=>x.weekend,'Weekender','Play on a Saturday and the Sunday after it');
F('odd','mon','cal','m',x=>x.mondays,g=>`Play on ${g} Mondays`,[[4,'Monday person'],[20,'Loves Mondays']]);
F('odd','mo','cal','y',x=>x.months,g=>`Play in ${g} different months`,[[2,'New month'],[6,'Half the calendar'],[12,'All year round']]);
one('odd','back','fire','m',x=>x.back,'Welcome back','Come back after a week or more away');
F('odd','hr','ear','b',x=>x.ev.hr||0,g=>`Play the sound of a word ${g} times`,[[25,'All ears'],[100,'Turn it up'],[500,'On repeat']]);
one('odd','flag','flag','l',x=>x.flags?1:0,'Good question','Question something in the app that looks wrong');
for(const[d,ic,c,n,h]of AR?[['01-01','gift','y','New year, new words','Play on New Year\'s Day'],['02-14','heart','q','Love language','Play on Valentine\'s Day'],['07-30','crown','c','Throne Day','Play on 30 July, when Morocco celebrates its king'],['09-26','talk','m','Day of Languages','Play on 26 September, the European Day of Languages'],['10-31','moon','l','Spooky session','Play on Halloween'],['11-18','flag','c','Independence Day','Play on 18 November, Morocco\'s Independence Day'],['12-18','talk','b','Arabic Language Day','Play on 18 December, the UN\'s Arabic Language Day'],['12-25','gift','c','Christmas cracker','Play on Christmas Day'],['12-31','star','y','Last one of the year','Play on New Year\'s Eve']]:JP?[['01-01','gift','y','New year, new words','Play on New Year\'s Day'],['02-14','heart','q','Love language','Play on Valentine\'s Day'],['05-05','gift','m','Children\'s Day','Play on 5 May, when Japan celebrates its children'],['07-07','star','b','Star festival','Play on 7 July, the night of Tanabata'],['09-26','talk','m','Day of Languages','Play on 26 September, the European Day of Languages'],['10-31','moon','l','Spooky session','Play on Halloween'],['11-03','flag','c','Culture Day','Play on 3 November, Japan\'s Culture Day'],['12-25','gift','c','Christmas cracker','Play on Christmas Day'],['12-31','star','y','Last one of the year','Play on New Year\'s Eve']]:[['01-01','gift','y','New year, new words','Play on New Year\'s Day'],['01-06','crown','c','Kings\' Day','Play on 6 January, when Spain celebrates the Three Kings'],['02-14','heart','q','Love language','Play on Valentine\'s Day'],['04-23','learn','b','Spanish Language Day','Play on 23 April, the UN\'s Spanish Language Day'],['09-26','talk','m','Day of Languages','Play on 26 September, the European Day of Languages'],['10-12','flag','c','Spain\'s big day','Play on 12 October, Spain\'s national day'],['10-31','moon','l','Spooky session','Play on Halloween'],['12-25','gift','c','Christmas cracker','Play on Christmas Day'],['12-31','star','y','Last one of the year','Play on New Year\'s Eve']])one('odd','d'+d,ic,c,x=>x.dates.has(d)?1:0,n,h);
return L};
