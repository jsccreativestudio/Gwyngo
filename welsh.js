/* Welsh: how a word is said, how its first letter changes, and which word a changed one came from.
   The say-it line is worked out from the spelling, in the way people speak in the south. Words that don't follow the rules are in OWN. */
const CYS=(()=>{
const ZW='\u2063',isN=t=>t.includes(ZW),mk=t=>t&&!isN(t)?ZW+t:t,show=t=>t.replace(/\u2063/g,'');   // the mark in front of a line from the north, so it gets the northern voice
const pun=t=>show(t).replace(/[.,!?…:;“”"()]/g,'').replace(/[’‘]/g,"'").trim(),low=t=>pun(t).toLowerCase();
/* ---------- the three ways a first letter changes ---------- */
const SOFT=[['p','b'],['t','d'],['c','g'],['b','f'],['dd','dd'],['d','dd'],['g',''],['m','f'],['ll','l'],['rh','r']],NASAL=[['p','mh'],['t','nh'],['c','ngh'],['b','m'],['dd','dd'],['d','n'],['g','ng']],BREATH=[['ph','ph'],['p','ph'],['th','th'],['t','th'],['ch','ch'],['c','ch']];
function mut(w,kind){const t=kind=='soft'?SOFT:kind=='nasal'?NASAL:BREATH,l=w.toLowerCase();if(/^(ch|ph|th)/.test(l))return w;for(const [a,b] of t)if(l.startsWith(a)){const r=b+w.slice(a.length);return w[0]!=l[0]?r[0].toUpperCase()+r.slice(1):r}return w}
/* ---------- how to say it ---------- */
const OWN={i:'ee',"i'n":'een',"i'r":'eer',"i'w":'yoo',ti:'tee',"ti'n":'teen',fi:'vee',di:'dee',"di'n":'deen',chi:'khee',ni:'nee',"ni'n":'neen',"ni'r":'neer',hi:'hee',"hi'n":'heen',e:'eh',"e'n":'ehn',fe:'veh',y:'uh',yr:'ur',yn:'un',"y'n":'un',fy:'vuh',dy:'duh',ei:'ee',eu:'ay',yng:'ung',ym:'um',ym:'um',
dw:'doo',mae:'my',"mae'n":'mine',"mae'r":'mire',maen:'mine',"'ma":'mah',"'na":'nah',"'ma'n":'mahn',"'da":'dah',"wi'n":'ween',"sa":'sah',sut:'sit',wyt:'ooit',nhw:'noo',nac:'nack',ac:'ack',a:'ah',"a'r":'ahr',â:'ah',"â'r":'ahr',na:'nah',o:'oh',"o'r":'ohr',"o'n":'ohn',"o't":'oht',"ro'n":'rohn',ar:'ahr',am:'am',at:'aht',er:'ehr',os:'oss',cyn:'kin',nes:'ness',hwn:'hoon',
diolch:'DEE-olkh',ie:'EE-eh',siop:'shop',siwgr:'SHOO-goor',shwmae:'shoo-MY',shwd:'shood',"s'mae":'smy',bil:'bill',bws:'booss',car:'kar',te:'teh',tost:'tosst',help:'help',swil:'swill',gwybod:'GWIB-od',gwbod:'GOO-bod',dwlu:'DOO-lee',moyn:'moyn',ffrind:'frind',cymru:'KUM-ree',gymru:'GUM-ree',nghymru:"ng-HUM-ree",problem:'PROB-lem',iaith:'yithe',"iaith?":'yithe',dyw:'dew',yw:'yoo',"yw'r":'yoor',"yw'ch":'yookh',ydy:'UH-dee',"ydy'r":'UH-deer',ydw:'UH-doo',
glanhau:'glan-HIGH',mwynhau:'mooin-HIGH',"mwynhau'r":'mooin-HIGHR',"rysáit":'russ-ITE',gyferbyn:'guh-VAIR-bin',dramor:'DRAH-mor',hoffwn:'HOFF-oon',olau:'OL-eye',
"mam-gu":'mam-GHEE',"tad-cu":'tad-KEE',gloch:'glohkh',cloch:'klohkh',"o'r gloch":'or GLOHKH',plîs:'pleess',hanner:'HAN-er',awr:'owr',nesa:'NESS-ah',stedda:'STEDH-ah',popeth:'POB-eth',ddim:'dhim',dim:'dim',"'chydig":'KHUD-ig',pob:'pohb',lwc:'look',hwyl:'hooil',gwrs:'goorss',wrth:'oorth',ystlum:'USST-lim',ŷd:'eed',gêm:'gehm',jocan:'JOCK-an',traffig:'TRAFF-ig',batri:'BAT-ree',
hoci:'HOCK-ee',rygbi:'RUG-bee',siarad:'SHAR-ad',siaradwch:'shar-AD-ookh',neithiwr:'NAYTH-yoor',syniad:'SUN-yad',gwesty:'GWEST-ee',eistedda:'ay-STEDH-ah',esgusodwch:'ess-gis-OD-ookh',"wir":'weer',gwir:'gweer',"sian":'shahn',"siân":'shahn',rhys:'hreess',joel:'JOH-el',mair:'mire',llanelli:'hlan-EHL-ee',medi:'MED-ee',dyma:'DUM-ah',dyna:'DUN-ah',"llofft":'hloft',lofft:'loft',mewn:'MEH-oon',hawdd:'howdh',cwrdd:'koordh',gwrdd:'goordh',hwrdd:'hoordh',
un:'een',gwin:'gween',llun:'hleen',sul:'seel',hen:'hehn',tal:'tahl',dal:'dahl',mis:'meess',ôl:'ohl',yna:'UN-ah',yma:'UM-ah',ynys:'UN-iss',eto:'ET-oh',wedi:'WED-ee',gwedi:'GWED-ee',ydych:'UD-ikh',dych:'deekh',dyn:'din',"dy'n":'deen',heibio:'HAYB-yoh',rhag:'hrahg',
be:'beh',"be'":'beh',beth:'behth',lle:'hleh',ble:'bleh',pen:'pen',nain:'nine',taid:'tide',llai:'hligh',nai:'nigh',dau:'die',"dau'r":'dire',gorau:'GOR-eye',da:'dah',dda:'dhah',bron:'bron',mor:'mor',"môr":'mohr',sy:'see',"sy'n":'seen',lan:'lan',bant:'bant',cant:'kant',gant:'gant',fory:'VOR-ee',falle:'VAHL-eh',ella:'EHL-ah',efo:'EV-oh',isio:'ISH-oh',dos:'dohss',tyrd:'tird',mwy:'mooy',pwy:'pooy',dwy:'dooy',trwy:'trooy',cadw:'KAD-oo',"cadw'n":'KAD-oon',enw:'EN-oo',
"gwerth":'gwairth',werth:'wairth',yfed:'UV-ed',dŵr:'door',stori:'STOR-ee',radio:'RAD-yoh',"i'":'ee',cacen:'KACK-en',gacen:'GACK-en',"rownd":'rownd',llond:'hlond',"lond":'lond',dere:'DER-eh',swper:'SOOP-er',cer:'kair',rho:'hroh',"rho'r":'hrohr',ceffyl:'KEFF-il',sdim:'sdim',gwres:'gwress',"cig":'keeg',gig:'geeg',"gawl":'gowl',pam:'pam',ryw:'rew',siwt:'shoot',siec:'sheck',sinema:'SIN-em-ah',"hufen":'HIV-en',iâ:'yah',ugain:'IG-ine',"deugain":'DAYG-ine',hawlio:'HOWL-yoh',arhoses:'ar-HOSS-ess',arhosais:'ar-HOSS-ess',arhoson:'ar-HOSS-on',gwna:'goonah',wna:'oonah',wnei:'oonay',gwnei:'goonay',gwnawn:'goonown','gwnân':'goonahn',gwnewch:'goonay-ookh',gwnaiff:'goonyfe',arhosa:'ar-HOSS-ah',arhosi:'ar-HOSS-ee',arhosiff:'ar-HOSS-if',arhoswn:'ar-HOSS-oon',arhoswch:'ar-HOSS-ookh',arhosan:'ar-HOSS-an',arhosest:'ar-HOSS-est',arhosodd:'ar-HOSS-odh',arhosoch:'ar-HOSS-okh',parhau:'par-HIGH',ddwedodd:'DHWED-odh',cyrhaeddodd:'kur-HIGH-dhodh',cyrhaeddon:'kur-HIGH-dhon',gyrhaeddon:'gur-HIGH-dhon',ynghyd:'ung-HEED',rhyddhad:'hrudh-HAHD',ryddhad:'rudh-HAHD',cyrraedd:'KUR-edh',allweddi:'ahl-WEDH-ee',prisiau:'PRISH-eye',cwestiwn:'KWEST-yoon',bowlen:'BOH-len',powlen:'POH-len',cydweithwyr:'kud-WAYTH-weer',dwedodd:'DWED-odh',glywest:'GLUH-west',tywydd:'TUH-widh',llyfrgell:'HLUV-ir-gehl',aberystwyth:'ab-er-UST-ooith',wych:'weekh',gwych:'gweekh',wyntog:'WUN-tog',wyrdd:'wirdh',wragedd:'WRAG-edh',gwragedd:'GWRAG-edh',dost:'dosst',maes:'mice',hir:'heer',bwydlen:'BOOID-len',fwydlen:'VOOID-len',niwl:'NEE-ool',ewch:'EH-ookh',awn:'AH-oon',trowch:'TROH-ookh',llefrith:'HLEV-rith',noswaith:'NOSS-wythe',saesneg:'SICE-neg',mynd:'minnd',fynd:'vinnd',wnes:'ooness',wnest:'oonest',wnaeth:'oonythe',wneud:'oonayd',gwneud:'goonayd',neud:'nayd',rhywun:'HREW-in',rhywbeth:'HREW-beth',rhywle:'HREW-leh',anghytuno:'ang-huh-TIN-oh',anghofio:'ang-HOV-yoh',gwylio:'GWIL-yoh',"gwylio'r":'GWIL-yohr',gwyliau:'GWIL-yeye',wyliau:'WIL-yeye',priod:'PREE-od',briod:'BREE-od',cefnder:'KEVN-der',nghefnder:'ng-HEVN-der',hiraeth:'HEER-eth',ofn:'OH-von',siocled:'SHOK-led',neis:'nice',penwythnos:'pen-OOITH-noss',gwneud:'goonayd',awyren:'ow-UR-en',llyfr:'HLUH-vir',cwbl:'KOO-bool',pobl:'POB-ol',bobl:'BOB-ol',theatr:'THEH-at-er',ffenest:'FEN-est',chwaith:'khwythe',gwaith:'gwythe',"gwaith,":'gwythe'};
const C2=['ngh','ch','dd','ff','ng','ll','ph','rh','th','mh','nh'],CS={ngh:'ng-h',ch:'kh',dd:'dh',ff:'f',ng:'ng',ll:'hl',ph:'f',rh:'hr',th:'th',mh:'mh',nh:'nh',c:'k',f:'v'};
const V2=['ae','ai','au','aw','ei','eu','ew','ey','iw','oe','oi','ou','ow','uw','wy','yw'],VOW='aeiouwyâêîôûŵŷáéíóúẃýäëïöüẅÿàèìòùẁỳ';
const plainV=v=>v.normalize('NFD').replace(/[\u0300-\u036f]/g,'');
/* Cuts a word into sounds: consonants and vowels, with the gliding i and w put with the consonants. */
function cut(w){const o=[];let i=0;const isV=c=>c&&VOW.includes(c),at=j=>w[j]||'';
 while(i<w.length){const t3=w.slice(i,i+3),t2=w.slice(i,i+2),c=w[i];if(t3=='ngh'){o.push({c:'ngh'});i+=3;continue}if(C2.includes(t2)){o.push({c:t2});i+=2;continue}
  if(!isV(c)){if(/[a-z]/.test(c))o.push({c});i++;continue}
  const L=o.at(-1);
  if(c=='i'&&isV(at(i+1))&&!/[iwy]/.test(at(i+1))&&(L?.c||!o.length)){if(L?.c=='s'){L.c='sh';i++;continue}o.push({c:'y'});i++;continue}
  if(c=='w'&&isV(at(i+1))&&at(i+1)!='w'&&(!L||L.v||/^(g|ch|ng|ngh|h)$/.test(L.c)&&(at(i+1)!='y'||L.c!='h'&&/^wy(n|r|l|ch|dd|b)/.test(w.slice(i))&&!/^wy(ddyn|no)/.test(w.slice(i))))&&!(!L&&at(i+1)=='y')){o.push({c:'w'});i++;continue}
  if(c=='w'&&/[lrn]/.test(at(i+1))&&L?.c=='g'&&isV(at(i+2))&&o.length==1&&/^gw[lr]/.test(w)){o.push({c:'w'});i++;continue}
  if(c=='w'&&L?.c&&o.length>1&&isV(at(i+1))&&!/[wyŵŷ]/.test(at(i+1))){o.push({c:'w'});i++;continue}
  if(/[ey]/.test(c)&&at(i+1)=='w'&&isV(at(i+2))&&at(i+2)!='w'&&!/^yw/.test(w.slice(i))|| c=='y'&&at(i+1)=='w'&&isV(at(i+2))&&at(i+2)!='w'){o.push({v:c});o.push({c:'w'});i+=2;continue}
  const q=t2;if(V2.includes(q)&&!(q=='wy'&&0)&&!(['aw','ew','iw','yw','uw','ow'].includes(q)&&isV(at(i+2))&&at(i+2)!='w')){o.push({v:q});i+=2;continue}
  if(['aw','ew','ow'].includes(q)&&isV(at(i+2))){o.push({v:q});i+=2;continue}
  o.push({v:plainV(c),l:/[âêîôûŵŷ]/.test(c)?1:0,s:/[áéíóú]/.test(c)?1:0});i++}
 return o}
const AI={k:'kye',s:'sigh',t:'tie',n:'nigh',h:'high',m:'my',r:'rye',w:'why',g:'guy',d:'die',b:'bye',p:'pie',y:'yigh',sh:'shy',l:'lie',v:'vie',f:'fie',hl:'hligh',hr:'hrye',tr:'try',br:'bry',dh:'dhigh'};
function nuc(v,coda,on,open,fin,str){const one=coda.length==1;
 switch(v.v){case'ae':case'ai':case'au':if(!str&&fin&&v.v=='ae'&&coda.join()=='th')return'e';return open?str?null:'eye':one?'y_e':'igh';case'ei':case'eu':case'ey':return'ay';case'aw':return'ow';case'ew':return open?'eh-oo':'eoo';case'ow':return'oh-oo';case'oe':case'oi':case'ou':return'oy';case'iw':case'uw':case'yw':return on.at(-1)=='y'?'oo':'ew';case'wy':return open?'ooy':'ooi'}
 return null}
function word(w0){const w=low(w0);if(!w)return'';if(OWN[w])return OWN[w];if(CYS.more?.[w])return CYS.more[w];if(/^\d+$/.test(w))return'';
 if(w.includes('-')){return w.split('-').map(word).join('-')}
 const ap=w.match(/^(.*[a-zâêîôûŵŷ])'(n|r|ch|u|w|i|th)$/);if(ap&&(OWN[ap[1]]||ap[1].length>1)){const b=word(ap[1]),k={n:'n',r:'r',ch:'kh',u:'ee',w:'oo',i:'ee',th:'th'}[ap[2]];return/^(ee|oo)$/.test(k)?b:b.replace(/h$/,m=>/(eh|ah|oh)$/.test(b)?'h':m)+k}
 const S=cut(w.replace(/'/g,'')),vi=S.map((x,i)=>x.v?i:-1).filter(i=>i>=0),n=vi.length;if(!n)return w;
 /* consonants between two vowels: one goes with the beat before it, more are shared out */
 const syl=vi.map((i,k)=>({on:[],v:S[i],co:[]}));S.slice(0,vi[0]).forEach(x=>syl[0].on.push(x.c));
 for(let k=0;k<n;k++){const a=S.slice(vi[k]+1,k<n-1?vi[k+1]:S.length).map(x=>x.c);if(k==n-1){syl[k].co=a;break}const big=syl[k].v.v.length>1,st=k==n-2;if(a.length==1&&/^(ngh|mh|nh)$/.test(a[0])){syl[k].co=[a[0].slice(0,-1)];syl[k+1].on=['h']}else if(a.length==2&&a[0]==a[1]&&/^[nr]$/.test(a[0])){syl[k].co=[a[0]];}else if(a.length==1){(st&&!big&&!/^(sh|ngh|nh|mh|h)$/.test(a[0])?syl[k].co:syl[k+1].on).push(a[0])}else{let cutAt=a.length>2||/^[ywrl]$/.test(a.at(-1))&&!/^[lrnm]$/.test(a.at(-2))?a.length-2:1;if(a.at(-1)=='y')cutAt=a.length-1;if(a.length==2&&st&&!big)cutAt=1;if(big&&a.length==2&&cutAt==1&&a[1]=='y')cutAt=1;syl[k].co=a.slice(0,cutAt);syl[k+1].on=a.slice(cutAt)}}
 const acc=S.findIndex(x=>x.s),str=acc>=0?vi.indexOf(acc):n>1?n-2:0;
 return syl.map((s,k)=>{const on=s.on.map(c=>CS[c]||c).join(''),fin=k==n-1,st=k==str,mono=n==1,open=!s.co.length,c0=s.co[0]||'',one=s.co.length==1;let co=s.co.map(c=>CS[c]||c).join('').replace(/^s$/,'ss').replace(/^k$/,'ck').replace(/ks$/,'x').replace(/sg/,'ssg').replace(/^sd?$/,'ss'),t;
  let m=nuc(s.v,s.co,s.on.map(c=>CS[c]||c),open,fin,st||mono);
  if(s.v.v.length>1&&/^(ae|ai|au)$/.test(s.v.v)&&open&&(st||mono))t=(AI[on]||on+'igh');
  else if(m=='y_e')t=on+(/^(r|n|d|t|l)$/.test(co)?'i':'y')+co.replace('ss','c')+'e';
  else if(m!=null)t=on+m+co;
  else{const L=s.v.l||mono&&(open||one&&/^(b|ch|d|dd|f|ff|g|s|th)$/.test(c0))?1:0,v=s.v.v;let x;
   if(v=='a')x=L||open&&(fin||st)?'ah':'a';else if(v=='e')x=L||open&&(fin||st)?'eh':'e';else if(v=='o')x=L||open&&(fin||st)?'oh':'o';else if(v=='i'||v=='u')x=L||open?'ee':'i';else if(v=='w')x='oo';else x=fin&&(n>1||mono)?L||open?'ee':'i':open?'uh':'u';
   t=on+x+co}
  return st&&n>1?t.toUpperCase():t}).join('-')}
const say=t=>show(t).split(/\s+/).filter(Boolean).map(w=>{const p=w.match(/[.,!?…]+$/)?.[0]||'',s=word(w);return s?s+p.replace('…',''):''}).filter(Boolean).join(' ');
/* a word's beats, for building it from its sounds: the letters of Welsh, where ll, dd and ch are one each */
const letters=t=>{const o=[];let i=0;while(i<t.length){const q=t.slice(i,i+2).toLowerCase();if(['ch','dd','ff','ng','ll','ph','rh','th'].includes(q)){o.push(t.slice(i,i+2));i+=2}else o.push(t[i++])}return o};
/* Backwards: every word that a changed one could have come from. And which change it was, in plain words. */
function undo(w){const o=[w],go=(a,b)=>{if(w.startsWith(a)&&(a||/^[aeiouwyâêîôûŵŷlrn]/.test(w)))o.push(b+w.slice(a.length))};go('ngh','c');if(!/^ngh/.test(w))go('ng','g');go('mh','p');go('nh','t');go('ph','p');go('th','t');go('ch','c');go('b','p');if(!/^dd/.test(w))go('d','t');go('g','c');if(!/^ff/.test(w)){go('f','b');go('f','m')}go('dd','d');if(!/^ll/.test(w))go('l','ll');if(!/^rh/.test(w))go('r','rh');if(!/^mh/.test(w))go('m','b');if(!/^(nh|ng)/.test(w))go('n','d');go('','g');if(/^h[aeiouwyâêîôûŵŷ]/.test(w))o.push(w.slice(1));return o}
const KIND={soft:SOFT,nasal:NASAL,breath:BREATH};
/* base and the form it took: {k: which change, a: letter before, b: letter after}, or null if the start is the same */
function change(base,form){if(base==form)return null;for(const k in KIND){if(mut(base,k)!=form)continue;const [a,b]=KIND[k].find(x=>base.startsWith(x[0]));return{k,a,b}}return null}
/* The name a recorded line goes by. A question keeps its mark, because the voice goes up. */
const key=t=>(isN(t)?'^':'')+low(t).replace(/\s+/g,' ')+(/\?\s*$/.test(t)?'?':'');
return{ZW,isN,mk,show,pun,low,mut,say,word,letters,undo,change,key}})();
if(typeof module!='undefined')module.exports=CYS;
