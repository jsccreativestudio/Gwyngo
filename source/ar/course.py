"""The Arabic course. make.py checks every line of this and writes app/ar.js.
Writing: Arabic with its vowel marks. Our spelling and the say-it line are worked out from the marks by app/arabic.js.
Case endings on nouns are left off, the way people speak, but only where the plain spelling stays right without them.
Jobs: c people, b doing, m things and times, l describing, y little words, q questions, n ready-made, k letters.
Word: (arabic, our spelling, english, job, how it works, options). Our spelling is typed by hand on purpose: make.py works it out again and the two must agree.
Options: ma = what Morocco says, in our spelling, looked up word by word in MO ('=' when it's the same); man = a note on it; br = how a phrase breaks down.
Sentence: (tiles, english, what Morocco says)."""
# ---------- Moroccan words: our spelling, Arabic letters, how to say it
MO={x[0]:x[1:] for x in [l.split('|') for l in '''
salām|سَلَام|sa-LAAM
labās|لَابَاس|la-BAAS
bikhīr|بِخِير|be-KHEER
ana|أَنَا|A-nah
nta|نْتَا|n-TAH
u|وُ|oo
bslāma|بْسْلَامَة|b-SLAA-mah
ʿafāk|عَفَاك|a-FAAK
bla|بْلَا|blah
jmīl|جْمِيل|zh-MEEL
īyeh|إِيِّه|EE-yeh
lla|لَا|lah
shukran|شُكْرًا|SHOOK-ran
smeḥ|سْمَحْ|s-MEH
liya|لِيَا|LEE-yah
smīti|سْمِيتِي|s-MEE-tee
smītek|سْمِيتَك|s-MEE-tek
shnu|شْنُو|shnoo
men|مْنْ|men
mnīn|مْنِين|m-NEEN
mtsherrfīn|مْتْشَرّْفِين|mit-shar-FEEN
briṭānya|بْرِيطَانْيَا|bree-TAAN-yah
Layla|لَيْلَى|LAY-lah
Karīm|كَرِيم|ka-REEM
Joel|جُويِل|Joel
ṣbāḥ|صْبَاح|s-BAAH
l-khīr|الخِير|l-KHEER
msa|مْسَا|m-SAH
bghīt|بْغِيت|b-GHEET
qehwa|قَهْوَة|KAH-wah
atāy|أَتَاي|a-TIE
ma|مَا|mah
l-ma|المَا|l-MAH
hāda|هَادَا|HAA-dah
l-mīnu|المِينُو|l-mee-NOO
l-ḥsāb|الحْسَاب|l-h-SAAB
ḥlīb|حْلِيب|h-LEEB
bl-ḥlīb|بالحْلِيب|bil h-LEEB
skkar|سُكَّر|s-KAR
khobz|خُبْز|khobz
djāj|دْجَاج|d-ZHAAZH
lḥem|لْحَم|l-HEM
ḥūt|حُوت|hoot
rūz|رُوز|rooz
bīḍ|بِيض|beed
mʿa|مْعَ|m-AH
khoḍra|خُضْرَة|KHOD-rah
shlāḍa|شْلَاضَة|SHLAA-dah
līmūn|لِيمُون|lee-MOON
ʿaṣīr|عَصِير|a-SEER
bn-naʿnāʿ|بالنَّعْنَاع|bin na’-NAA
bnīn|بْنِين|b-NEEN
skhūn|سْخُون|s-KHOON
bārd|بَارْد|baard
bezzāf|بْزَّاف|b-ZAAF
bṣ-ṣeḥḥa|بالصَّحَّة|bis-SAH-hah
wāḥed|وَاحَد|WAA-hed
jūj|جُوج|zhoozh
tlāta|تْلَاتَة|t-LAA-tah
rebʿa|رَبْعَة|REB-ah
khamsa|خَمْسَة|KHAM-sah
setta|سَتَّة|SET-tah
sebʿa|سَبْعَة|SEB-ah
tmenya|تْمَنْيَة|t-MEN-yah
tesʿūd|تَسْعُود|tes-OOD
ʿeshra|عَشْرَة|ASH-rah
bshḥāl|بْشْحَال|b-sh-HAAL
shḥāl|شْحَال|sh-HAAL
derhem|دَرْهَم|DER-hem
ʿeshrīn|عَشْرِين|ash-REEN
khemsīn|خَمْسِين|khem-SEEN
mya|مْيَة|MEE-yah
myat|مْيَةْ|MEE-yat
ghāli|غَالِي|GHAA-lee
rkhīṣ|رْخِيص|r-KHEES
kbīr|كْبِير|k-BEER
ṣghīr|صْغِير|s-GHEER
shwiya|شْوِيَّة|SHWEE-yah
s-sūq|السُّوق|s-SOOK
mezyān|مَزْيَان|mez-YAAN
wākha|وَاخَا|WAA-khah
ghīr|غِير|gheer
flūs|فْلُوس|f-LOOS
ṣāfi|صَافِي|SAA-fee
taman|تَمَن|TA-man
t-taman|التَّمَن|t-TA-man
ākhir|آخِر|AA-kheer
nqeṣ|نْقَصْ|n-KES
kanshūf|كَنْشُوف|kan-SHOOF
fīn|فِين|feen
ṭ-ṭwālit|الطْوَالِيت|t-twaa-LEET
oṭīl|أُوطِيل|oh-TEEL
l-oṭīl|الأُوطِيل|loh-TEEL
l-maḥaṭṭa|المَحَطَّة|l-ma-HAT-tah
hna|هْنَا|h-NAH
temma|تْمَّا|TEM-mah
qrīb|قْرِيب|k-REEB
bʿīd|بْعِيد|b-EED
risṭora|رِيسْطُورَا|rees-TOH-rah
r-risṭora|الرِّيسْطُورَا|r-rees-TOH-rah
mdīna|مْدِينَة|m-DEE-nah
l-mdīna|المْدِينَة|l-m-DEE-nah
zenqa|زَنْقَة|ZEN-kah
wāsh|وَاشْ|waash
ʿla|عْلَى|a-LAH
līmen|لِيمَن|LEE-men
līser|لِيسَر|LEE-ser
nīshān|نِيشَان|nee-SHAAN
baʿd|بَعْد|ba’d
ḥda|حْدَا|h-DAH
ṭāksi|طَاكْسِي|TAAK-see
ṭobīs|طُوبِيس|toh-BEES
trān|تْرَان|t-RAAN
t-trān|التْرَان|t-t-RAAN
l|لْ|l
lel-maṭār|لِلمَطَار|lel-ma-TAAR
merrākesh|مَرَّاكَش|mer-RAA-kesh
fās|فَاس|faas
wqef|وْقَفْ|oo-KEF
werqa|وَرْقَة|WER-kah
fuqāsh|فُوقَاش|foo-KAASH
dāba|دَابَا|DAA-bah
l-yūm|اليُوم|l-YOOM
ghedda|غَدَّا|GHED-dah
fhemtsh|فْهَمْتْش|f-HEMTSH
ʿreftsh|عْرَفْتْش|a-REFTSH
ʿāwed|عَاوَدْ|AA-wed
b-shwiya|بْشْوِيَّة|b-SHWEE-yah
l-anglais|لُونْڭْلِي|long-LAY
kanhḍer|كَنْهْضَر|kan-h-DER
kathḍer|كَتْهْضَر|kat-h-DER
l-ʿerbiya|العَرْبِيَّة|l-ar-BEE-yah
kantʿellem|كَنْتْعَلَّم|kant-AL-lem
ʿāwenni|عَاوَنِّي|AA-wen-nee
ṭbīb|طْبِيب|t-BEEB
frmasyān|فَرْمَاسْيَان|fer-mas-YAAN
l-frmasyān|الفَرْمَاسْيَان|l-fer-mas-YAAN
būlīs|بُولِيس|boo-LEES
mrīḍ|مْرِيض|m-REED
khāṣṣni|خَاصّْنِي|KHAAS-nee
bīt|بِيت|beet
sārūt|سَارُوت|saa-ROOT
s-sārūt|السَّارُوت|s-saa-ROOT
līla|لِيلَة|LEE-lah
mushkil|مُشْكِل|MOOSH-keel
māshi|مَاشِي|MAA-shee
ʿendi|عَنْدِي|AN-dee
ṣāḥeb|صَاحَب|SAA-heb
ṣāḥbi|صَاحْبِي|SAAH-bee
lwālida|الوَالِيدَة|l-waa-LEE-dah
lwālid|الوَالِيد|l-waa-LEED
l-ʿāʾila|العَائِلَة|l-AA-i-lah
khūya|خُويَا|KHOO-yah
khti|خْتِي|KH-tee
sāken|سَاكَن|SAA-ken
f|فْ|f
khddām|خَدَّام|khed-DAAM
dār|دَار|daar
bīru|بِيرُو|BEE-roo
l-mghrib|المَغْرِب|l-MEGH-reeb
kayʿjebni|كَيْعْجَبْنِي|kay-ZHEB-nee
katʿjebni|كَتْعْجَبْنِي|kat-ZHEB-nee
kayʿjebnīsh|كَيْعْجَبْنِيش|kay-zheb-NEESH
l-mūsīqa|المُوسِيقَى|l-moo-SEE-kah
mūsīqa|مُوسِيقَى|moo-SEE-kah
l-kūra|الكُورَة|l-KOO-rah
l-bḥer|البْحَر|l-b-HER
ferḥān|فَرْحَان|fer-HAAN
ʿeyyān|عَيَّان|ay-YAAN
jīʿān|جِيعَان|zhee-AAN
wājed|وَاجَد|WAA-zhed
zwīn|زْوِين|z-WEEN
zwīna|زْوِينَة|z-WEE-nah
jdīd|جْدِيد|zh-DEED
qdīm|قْدِيم|k-DEEM
sāhel|سَاهَل|SAA-hel
ṣʿīb|صْعِيب|s-EEB
ṣʿība|صْعِيبَة|s-EE-bah
walākin|وَلَاكِن|wa-LAA-kin
kanākul|كَنَاكُل|ka-NAA-kol
kanshreb|كَنْشْرَب|kan-sh-REB
kanmshi|كَنْمْشِي|kan-m-SHEE
kull|كُلّ|kol
nhār|نْهَار|n-HAAR
ṣ-ṣbāḥ|الصّْبَاح|s-s-BAAH
l-ʿshiya|العْشِيَّة|l-ash-EE-yah
l-qehwa|القَهْوَة|l-KAH-wah
nshri|نْشْرِي|n-sh-REE
nemshi|نَمْشِي|NEM-shee
kanshri|كَنْشْرِي|kan-sh-REE
kankhelleṣ|كَنْخَلَّص|kan-KHEL-les
nkhelleṣ|نْخَلَّص|n-KHEL-les
yemken|يَمْكَن|YEM-ken
kārt|كَارْت|kart
bl-kārt|بالكَارْت|bil kart
t-tnīn|التّْنِين|t-t-NEEN
t-tlāta|التّْلَاتَة|t-t-LAA-tah
l-arbʿa|الأَرْبَعَة|LAR-ba-ah
l-khmīs|الخْمِيس|l-kh-MEES
j-jemʿa|الجَّمْعَة|zh-ZHEM-ah
s-sebt|السَّبْت|s-SEBT
l-ḥedd|الحَدّ|l-HED
s-sāʿa|السَّاعَة|s-SAA-ah
l-weḥda|الوَحْدَة|l-WEH-dah
neṣṣ|نُصّ|noss
ḍ-ḍhor|الضُّهْر|d-DOR
dqīqa|دْقِيقَة|d-KEE-kah
mshīt|مْشِيت|m-SHEET
klīt|كْلِيت|k-LEET
shrebt|شْرَبْت|sh-REBT
sheft|شَفْت|sheft
shrīt|شْرِيت|sh-REET
l-bāreḥ|البَارَح|l-BAA-reh
bṣ-ṣeḥḥ|بْصَّحّ|bes-SAH
ḥetta|حْتَّى|HET-tah
yallāh|يَالَّاه|YAL-lah
nshāllāh|إِنْشَاالله|n-shaal-LAAH
l-ḥamdu|الحَمْدُ|l-HAM-doo
llāh|لله|LAAH
kheddem|خَدَّم|KHED-dem
l-kuntur|الكُونْتُور|l-koon-TOOR
bghīti|بْغِيتِي|b-GHEE-tee
temshi|تَمْشِي|TEM-shee
ṣifr|صِفْر|SEE-fer
ḥḍāsh|حْضَاش|h-DAASH
ṭnāsh|طْنَاش|t-NAASH
telṭāsh|تَلْطَّاش|tel-TAASH
rbaʿṭāsh|رْبَعْطَاش|r-ba’-TAASH
khmesṭāsh|خْمَسْطَاش|kh-mes-TAASH
sṭṭāsh|سْطَّاش|s-TAASH
sbaʿṭāsh|سْبَعْطَاش|s-ba’-TAASH
tmenṭāsh|تْمَنْطَاش|t-men-TAASH
tsaʿṭāsh|تْسَعْطَاش|t-sa’-TAASH
tnayn|تْنَايْن|t-NINE
tlatīn|تْلَاتِين|t-laa-TEEN
rebʿīn|رَبْعِين|reb-EEN
settīn|سَتِّين|set-TEEN
sebʿīn|سَبْعِين|seb-EEN
tmanīn|تْمَانِين|t-maa-NEEN
tesʿīn|تَسْعِين|tes-EEN
'''.strip().split('\n')]}
S=[
# ---------------- 0. First words
('Say hello','Hello, good morning and goodbye',0,[
 ('مَرْحَبًا','marḥaban','hello','n','Works with anyone, at any time of day.',dict(ma='salām',man='Short and friendly. It means “peace”.')),
 ('السَّلَامُ عَلَيْكُم','as-salāmu ʿalaykum','peace be upon you, hello','n','The greeting you\'ll hear everywhere, and the polite thing to say when you walk into a shop or get in a taxi.',dict(ma='=',br='السَّلَام=the peace|عَلَيْكُم=upon you')),
 ('وَعَلَيْكُمُ السَّلَام','wa-ʿalaykumu s-salām','and upon you, hello back','n','The answer to as-salāmu ʿalaykum. It\'s the same words turned round.',dict(ma='=',br='وَعَلَيْكُمُ=and upon you|السَّلَام=the peace')),
 ('صَبَاح الْخَيْر','ṣabāḥ al-khayr','good morning','n','Until about midday.',dict(ma='ṣbāḥ l-khīr',br='صَبَاح=morning|الْخَيْر=of goodness')),
 ('مَسَاء الْخَيْر','masāʾ al-khayr','good evening, good afternoon','n','Any time after midday.',dict(ma='msa l-khīr',br='مَسَاء=evening|الْخَيْر=of goodness')),
 ('مَعَ السَّلَامَة','maʿa s-salāma','goodbye','n','Word for word, “with safety”.',dict(ma='bslāma',br='مَعَ=with|السَّلَامَة=safety'))],
 [('n:صَبَاح الْخَيْر،|c:لَيْلَى.','Good morning, Layla.','ṣbāḥ l-khīr, Layla.'),('n:مَرْحَبًا،|c:كَرِيم.','Hello, Karim.','salām, Karīm.'),('n:مَعَ السَّلَامَة،|c:لَيْلَى.','Goodbye, Layla.','bslāma, Layla.')]),
('Please and thank you','The words you\'ll use most',0,[
 ('شُكْرًا','shukran','thank you','n','For everything, with everyone.',dict(ma='=')),
 ('مِنْ فَضْلِك','min faḍlik','please','n','Goes at the end of what you ask for.',dict(ma='ʿafāk',man='The most useful word on this trip. It goes at the end, just the same.',br='مِنْ=from|فَضْلِك=your kindness')),
 ('عَفْوًا','ʿafwan','you\'re welcome','n','The answer to shukran. It also works as “excuse me”.',dict(ma='bla jmīl')),
 ('نَعَم','naʿam','yes','n','Two beats: na, am.',dict(ma='īyeh',man='A quick “ah” means yes too.')),
 ('لَا','lā','no','n','Add shukran to turn something down politely.',dict(ma='=')),
 ('آسِف','āsif','sorry','n','If you\'re a man. A woman says āsifa.',dict(ma='smeḥ liya',man='Said to a man. To a woman it\'s smḥi liya. It also works for “excuse me”.'))],
 [('n:نَعَم،|n:شُكْرًا.','Yes, thank you.','īyeh, shukran.'),('n:لَا،|n:شُكْرًا.','No, thank you.','lla, shukran.'),('n:آسِف،|c:كَرِيم.','Sorry, Karim.','smeḥ liya, Karīm.')]),
('How are you?','Ask, and answer',0,[
 ('كَيْفَ الْحَال؟','kayfa l-ḥāl','how are you?','q','Works for a man, a woman or a group.',dict(ma='labās',man='Said as a question it means “all good?”. Answer with the same word.',br='كَيْفَ=how|الْحَال=is the state')),
 ('بِخَيْر','bikhayr','well, fine','l','On its own, or after anā.',dict(ma='bikhīr')),
 ('الْحَمْدُ لِلّٰه','al-ḥamdu lillāh','thank God','n','Follows “I\'m well” almost every time, whatever someone believes.',dict(ma='l-ḥamdu llāh',br='الْحَمْدُ=praise|لِلّٰه=to God')),
 ('أَنَا','anā','I, me','c','Arabic has no word for “am”. So “I\'m well” is just “I well”.',dict(ma='=')),
 ('وَأَنْتَ؟','wa-anta','and you?','q','To a man. To a woman, wa-anti.',dict(ma='u nta',br='وَ=and|أَنْتَ=you'))],
 [('n:مَرْحَبًا،|q:كَيْفَ الْحَال؟','Hello, how are you?','salām, labās?'),('c:أَنَا|l:بِخَيْر،|n:شُكْرًا.','I\'m well, thank you.','ana bikhīr, shukran.'),('l:بِخَيْر،|n:الْحَمْدُ لِلّٰه.|q:وَأَنْتَ؟','Well, thank God. And you?','bikhīr, l-ḥamdu llāh. u nta?')]),
('Say who you are','Your name, and where you\'re from',0,[
 ('اِسْمِي','ismī','my name is','c','ism is “name”. The ī on the end makes it “my”.',dict(ma='smīti')),
 ('مَا اسْمُك؟','mā smuk','what\'s your name?','q','To anyone. In careful speech you\'ll hear ismuka to a man and ismuki to a woman.',dict(ma='shnu smītek',br='مَا=what|اسْمُك=is your name')),
 ('مِنْ','min','from','y','Before a place, or before where something starts.',dict(ma='men')),
 ('بَرِيطَانِيَا','barīṭāniyā','Britain','m','Swap in your own country.',dict(ma='briṭānya')),
 ('مِنْ أَيْنَ أَنْتَ؟','min ayna anta','where are you from?','q','To a man. To a woman the last word is anti. You\'ll be asked this a lot.',dict(ma='mnīn nta',br='مِنْ=from|أَيْنَ=where|أَنْتَ=you')),
 ('تَشَرَّفْنَا','tasharrafnā','pleased to meet you','n','Word for word, “we\'re honoured”.',dict(ma='mtsherrfīn'))],
 [('n:مَرْحَبًا،|c:اِسْمِي|c:جُويِل.','Hello, my name is Joel.','salām, smīti Joel.'),('c:أَنَا|y:مِنْ|m:بَرِيطَانِيَا.','I\'m from Britain.','ana men briṭānya.'),('n:تَشَرَّفْنَا،|c:لَيْلَى.|q:كَيْفَ الْحَال؟','Pleased to meet you, Layla. How are you?','mtsherrfīn, Layla. labās?')]),
# ---------------- 1. Café and food
('Ask for something','Coffee, tea or water',1,[
 ('أُرِيدُ','urīdu','I want, I\'d like','b','Works for anything you can name or point at. The last u is light, and some people leave it off.',dict(ma='bghīt',man='Completely different, and you\'ll use it all day.')),
 ('قَهْوَة','qahwa','coffee','m','The q is a k made further back in your throat. An ordinary k is understood.',dict(ma='qehwa',man='In Morocco it can mean a café too.')),
 ('شَاي','shāy','tea','m','One long beat.',dict(ma='atāy',man='Moroccan tea is green tea with mint and plenty of sugar.')),
 ('مَاء','māʾ','water','m','It stops short at the end, as if you caught your breath.',dict(ma='l-ma')),
 ('هٰذَا','hādhā','this','m','Point and say it. The dh is the th in “this”. Some words need hādhihi instead: see Grammar.',dict(ma='hāda')),
 ('وَ','wa','and','y','In writing it joins on to the next word.',dict(ma='u'))],
 [('b:أُرِيدُ|m:قَهْوَة،|n:مِنْ فَضْلِك.','I\'d like a coffee, please.','bghīt qehwa, ʿafāk.'),('b:أُرِيدُ|m:هٰذَا،|n:مِنْ فَضْلِك.','I\'d like this, please.','bghīt hāda, ʿafāk.'),('m:شَاي|y:وَ|m:مَاء،|n:مِنْ فَضْلِك.','Tea and water, please.','atāy u l-ma, ʿafāk.')]),
('At the café','The menu, the bill, milk and sugar',1,[
 ('الْقَائِمَة','al-qāʾima','the menu','m','Word for word, “the list”.',dict(ma='l-mīnu')),
 ('الْحِسَاب','al-ḥisāb','the bill','m','Say it, add please, and you\'ve asked for the bill.',dict(ma='l-ḥsāb')),
 ('حَلِيب','ḥalīb','milk','m','The ḥ is a breathy h, like steaming up a window.',dict(ma='ḥlīb')),
 ('سُكَّر','sukkar','sugar','m','Hold the k for a moment. English got the word from Arabic.',dict(ma='skkar')),
 ('بِدُونِ','bidūni','without','y','Goes before the thing you don\'t want.',dict(ma='bla'))],
 [('m:شَاي|y:بِدُونِ|m:سُكَّر،|n:مِنْ فَضْلِك.','Tea without sugar, please.','atāy bla skkar, ʿafāk.'),('m:قَهْوَة|m:بِالْحَلِيب،|n:مِنْ فَضْلِك.','Coffee with milk, please.','qehwa bl-ḥlīb, ʿafāk.'),('m:الْحِسَاب،|n:مِنْ فَضْلِك.','The bill, please.','l-ḥsāb, ʿafāk.')]),
('Order some food','Chicken, fish, rice and bread',1,[
 ('خُبْز','khubz','bread','m','The kh is a scrape at the back of your throat, like the end of “loch”.',dict(ma='khobz',man='It comes with almost every meal.')),
 ('دَجَاج','dajāj','chicken','m','Long second half: da-jaaj.',dict(ma='djāj')),
 ('لَحْم','laḥm','meat','m','Usually beef or lamb.',dict(ma='lḥem')),
 ('سَمَك','samak','fish','m','Any kind of fish to eat.',dict(ma='ḥūt',man='In general Arabic, ḥūt is a whale.')),
 ('أَرُزّ','aruzz','rice','m','A distant cousin of the English word.',dict(ma='rūz')),
 ('مَعَ','maʿa','with','y','For people, and for what comes on the plate.',dict(ma='mʿa'))],
 [('m:دَجَاج|y:مَعَ|m:أَرُزّ،|n:مِنْ فَضْلِك.','Chicken with rice, please.','djāj mʿa rūz, ʿafāk.'),('y:بِدُونِ|m:لَحْم،|n:مِنْ فَضْلِك.','Without meat, please.','bla lḥem, ʿafāk.'),('m:سَمَك|y:وَ|m:خُبْز،|n:مِنْ فَضْلِك.','Fish and bread, please.','ḥūt u khobz, ʿafāk.')]),
('More from the menu','Salad, eggs, orange juice and mint',1,[
 ('سَلَطَة','salaṭa','salad','m','Three quick beats.',dict(ma='shlāḍa')),
 ('بَيْض','bayḍ','eggs','m','One egg is bayḍa.',dict(ma='bīḍ')),
 ('خُضَر','khuḍar','vegetables','m','From the word for green.',dict(ma='khoḍra')),
 ('عَصِير','ʿaṣīr','juice','m','Name the fruit straight after it.',dict(ma='=')),
 ('بُرْتُقَال','burtuqāl','oranges','m','It comes from “Portugal”.',dict(ma='līmūn',man='Careful: in general Arabic, laymūn is a lemon.')),
 ('نَعْنَاع','naʿnāʿ','mint','m','The ʿ is a squeeze in your throat. If it won\'t come, pause for a moment there.',dict(ma='='))],
 [('m:عَصِير|m:بُرْتُقَال،|n:مِنْ فَضْلِك.','Orange juice, please.','ʿaṣīr līmūn, ʿafāk.'),('m:شَاي|m:بِالنَّعْنَاع،|n:مِنْ فَضْلِك.','Mint tea, please.','atāy bn-naʿnāʿ, ʿafāk.'),('b:أُرِيدُ|m:سَلَطَة|y:مَعَ|m:بَيْض.','I\'d like a salad with eggs.','bghīt shlāḍa mʿa bīḍ.')]),
('Say it\'s good','Delicious, hot and cold',1,[
 ('لَذِيذ','ladhīdh','delicious','l','After a word that ends in a, add an a here too: ladhīdha.',dict(ma='bnīn')),
 ('حَارّ','ḥārr','hot, spicy','l','For heat and for spice.',dict(ma='skhūn',man='This one is only for heat. For spicy food, Morocco says ḥārr too.')),
 ('بَارِد','bārid','cold','l','For drinks, food and weather.',dict(ma='bārd')),
 ('جِدًّا','jiddan','very','y','Goes after the word, not before it.',dict(ma='bezzāf')),
 ('بِسْمِ اللّٰه','bismi llāh','in the name of God','n','People say it before they start eating. Joining in is good manners.',dict(ma='=',br='بِسْمِ=in the name|اللّٰه=of God')),
 ('شَهِيَّة طَيِّبَة','shahiyya ṭayyiba','enjoy your meal','n','To anyone who\'s about to eat.',dict(ma='bṣ-ṣeḥḥa',man='Word for word, “to your health”. People also say it when you\'ve bought something new.',br='شَهِيَّة=appetite|طَيِّبَة=good'))],
 [('m:هٰذَا|l:لَذِيذ|y:جِدًّا!','This is very tasty!','hāda bnīn bezzāf!'),('m:الشَّاي|l:حَارّ.','The tea is hot.','atāy skhūn.'),('m:الْمَاء|l:بَارِد.','The water is cold.','l-ma bārd.')]),
# ---------------- 2. Numbers and money
('Count to five','One, two, three, four, five',2,[
 ('وَاحِد','wāḥid','one','m','To order one of something, name it and skip the number.',dict(ma='wāḥed')),
 ('اِثْنَان','ithnān','two','m','In everyday speech you\'ll also hear ithnayn.',dict(ma='jūj',man='Nothing like general Arabic, so learn this one before you go.')),
 ('ثَلَاثَة','thalātha','three','m','Both th sounds are the one in “think”.',dict(ma='tlāta')),
 ('أَرْبَعَة','arbaʿa','four','m','Three beats: ar, ba, ah.',dict(ma='rebʿa')),
 ('خَمْسَة','khamsa','five','m','Also the name of the hand-shaped charm you\'ll see in the markets.',dict(ma='='))],
 [('m:وَاحِد،|m:اِثْنَان،|m:ثَلَاثَة.','One, two, three.','wāḥed, jūj, tlāta.'),('m:ثَلَاثَة،|m:أَرْبَعَة،|m:خَمْسَة.','Three, four, five.','tlāta, rebʿa, khamsa.'),('m:خَمْسَة،|m:أَرْبَعَة،|m:ثَلَاثَة،|m:اِثْنَان،|m:وَاحِد.','Five, four, three, two, one.','khamsa, rebʿa, tlāta, jūj, wāḥed.')]),
('Count to ten','Six, seven, eight, nine, ten',2,[
 ('سِتَّة','sitta','six','m','Hold the t for a moment.',dict(ma='setta')),
 ('سَبْعَة','sabʿa','seven','m','Close to “sab-ah”.',dict(ma='sebʿa')),
 ('ثَمَانِيَة','thamāniya','eight','m','Lean on the second beat.',dict(ma='tmenya')),
 ('تِسْعَة','tisʿa','nine','m','Close to “tis-ah”.',dict(ma='tesʿūd')),
 ('عَشَرَة','ʿashara','ten','m','The teens end in a short form of it.',dict(ma='ʿeshra'))],
 [('m:سِتَّة،|m:سَبْعَة،|m:ثَمَانِيَة.','Six, seven, eight.','setta, sebʿa, tmenya.'),('m:ثَمَانِيَة،|m:تِسْعَة،|m:عَشَرَة.','Eight, nine, ten.','tmenya, tesʿūd, ʿeshra.')]),
('How much is it?','Prices in dirhams',2,[
 ('بِكَمْ','bikam','how much','q','Word for word, “for how much?”. Only for prices.',dict(ma='bshḥāl')),
 ('دِرْهَم','dirham','dirham','m','Morocco\'s money. After the numbers 3 to 10 it becomes darāhim.',dict(ma='derhem')),
 ('عِشْرُون','ʿishrūn','twenty','m','In speech you\'ll also hear ʿishrīn.',dict(ma='ʿeshrīn')),
 ('خَمْسُون','khamsūn','fifty','m','khamsa is five. Change the end and it\'s fifty.',dict(ma='khemsīn')),
 ('مِئَة','miʾa','hundred','m','Before the thing you\'re counting it becomes miʾatu.',dict(ma='mya',man='Before the thing you\'re counting it becomes myat.')),
 ('غَالٍ','ghālin','expensive','l','Many people just say ghālī.',dict(ma='ghāli'))],
 [('q:بِكَمْ|m:هٰذَا؟','How much is this?','bshḥāl hāda?'),('m:مِئَةُ|m:دِرْهَم.','A hundred dirhams.','myat derhem.'),('m:هٰذَا|l:غَالٍ|y:جِدًّا.','This is very expensive.','hāda ghāli bezzāf.')]),
('At the market','Big, small, cheap, a lot',2,[
 ('سُوق','sūq','market','m','English borrowed it as “souk”.',dict(ma='=')),
 ('رَخِيص','rakhīṣ','cheap','l','About the price.',dict(ma='rkhīṣ')),
 ('كَبِير','kabīr','big','l','Also “old” about people.',dict(ma='kbīr')),
 ('صَغِير','ṣaghīr','small','l','The gh is a soft gargle, like a French r.',dict(ma='ṣghīr')),
 ('كَثِير','kathīr','a lot, too much','l','Good for turning down a price.',dict(ma='bezzāf',man='The same word does “very”, “a lot” and “too much”.')),
 ('قَلِيل','qalīl','a little','l','The opposite of kathīr.',dict(ma='shwiya'))],
 [('m:هٰذَا|l:كَثِير!','That\'s a lot!','hāda bezzāf!'),('m:السُّوق|l:كَبِير|y:جِدًّا.','The market is very big.','s-sūq kbīr bezzāf.'),('m:هٰذَا|l:صَغِير|y:وَ|l:رَخِيص.','This is small and cheap.','hāda ṣghīr u rkhīṣ.')]),
('Agree on a price','Good, OK, just one, that\'s enough',2,[
 ('جَيِّد','jayyid','good','l','For things, prices and ideas.',dict(ma='mezyān')),
 ('حَسَنًا','ḥasanan','OK, all right','n','When you agree to something.',dict(ma='wākha')),
 ('فَقَط','faqaṭ','only, just','y','Goes after the thing.',dict(ma='ghīr',man='This one goes in front: ghīr wāḥed is “just one”.')),
 ('نُقُود','nuqūd','money','m','Coins and notes.',dict(ma='flūs')),
 ('ثَمَن','thaman','price','m','What something costs.',dict(ma='taman')),
 ('يَكْفِي','yakfī','that\'s enough','n','When someone\'s pouring your tea, or adding more to the bag.',dict(ma='ṣāfi',man='It means “that\'s it”, “done” and “OK then”. You\'ll hear it all the time.'))],
 [('m:الثَّمَن|l:جَيِّد.','The price is good.','t-taman mezyān.'),('n:حَسَنًا،|b:أُرِيدُ|m:هٰذَا.','OK, I\'d like this.','wākha, bghīt hāda.'),('m:وَاحِد|y:فَقَط،|n:مِنْ فَضْلِك.','Just one, please.','ghīr wāḥed, ʿafāk.')]),
# ---------------- 3. Finding your way
('Where is it?','The toilet, the hotel, the station',3,[
 ('أَيْنَ','ayna','where','q','Put the place straight after it. There\'s no “is”.',dict(ma='fīn')),
 ('الْحَمَّام','al-ḥammām','the toilet, the bathroom','m','Polite anywhere.',dict(ma='ṭ-ṭwālit',man='In Morocco a ḥammām is a steam bath, so ask for this instead.')),
 ('فُنْدُق','funduq','hotel','m','An old word for an inn.',dict(ma='oṭīl')),
 ('مَحَطَّة','maḥaṭṭa','station','m','For trains and buses.',dict(ma='=')),
 ('هُنَا','hunā','here','m','Point at the map and ask.',dict(ma='hna')),
 ('هُنَاكَ','hunāka','there, over there','m','hunā with a tail on it.',dict(ma='temma'))],
 [('q:أَيْنَ|m:الْحَمَّام،|n:مِنْ فَضْلِك؟','Where is the toilet, please?','fīn ṭ-ṭwālit, ʿafāk?'),('q:أَيْنَ|m:الْمَحَطَّة؟','Where is the station?','fīn l-maḥaṭṭa?'),('m:الْفُنْدُق|m:هُنَاكَ.','The hotel is over there.','l-oṭīl temma.')]),
('Near and far','Is it close? Can I walk?',3,[
 ('هَلْ','hal','makes it a question','q','Goes first, and nothing else moves. It\'s only for yes or no questions.',dict(ma='wāsh')),
 ('قَرِيب','qarīb','near','l','Add min hunā for “near here”.',dict(ma='qrīb')),
 ('بَعِيد','baʿīd','far','l','Two beats: ba, eed.',dict(ma='bʿīd')),
 ('مِنْ هُنَا','min hunā','from here','n','Also “this way”, if someone points.',dict(ma='men hna',br='مِنْ=from|هُنَا=here')),
 ('مَطْعَم','maṭʿam','restaurant','m','From the word for food.',dict(ma='risṭora')),
 ('مَدِينَة','madīna','city','m','Any city or town.',dict(ma='mdīna',man='l-mdīna often means the old walled part of a city.'))],
 [('q:هَلِ|m:الْفُنْدُق|l:قَرِيب؟','Is the hotel near?','wāsh l-oṭīl qrīb?'),('m:الْمَطْعَم|l:قَرِيب|n:مِنْ هُنَا.','The restaurant is near here.','r-risṭora qrīb men hna.'),('m:السُّوق|l:بَعِيد.','The market is far.','s-sūq bʿīd.')]),
('Left and right','Follow directions',3,[
 ('عَلَى الْيَمِين','ʿalā l-yamīn','on the right','m','To remember it, think of Yemen.',dict(ma='ʿla līmen',br='عَلَى=on|الْيَمِين=the right')),
 ('عَلَى الْيَسَار','ʿalā l-yasār','on the left','m','To remember it, listen for the s, as in “sinister”. That\'s Latin for left.',dict(ma='ʿla līser',br='عَلَى=on|الْيَسَار=the left')),
 ('إِلَى الْأَمَام','ilā l-amām','straight ahead','m','Word for word, “to the front”.',dict(ma='nīshān',br='إِلَى=to|الْأَمَام=the front')),
 ('ثُمَّ','thumma','then','y','For the next step.',dict(ma='men baʿd')),
 ('بِجَانِبِ','bi-jānibi','next to','y','Goes before the place.',dict(ma='ḥda')),
 ('شَارِع','shāriʿ','street','m','A proper street with cars.',dict(ma='zenqa',man='A lane or a side street. A big street is shāriʿ here too.'))],
 [('m:الْمَحَطَّة|m:عَلَى الْيَمِين.','The station is on the right.','l-maḥaṭṭa ʿla līmen.'),('m:إِلَى الْأَمَام،|y:ثُمَّ|m:عَلَى الْيَسَار.','Straight ahead, then on the left.','nīshān, u men baʿd ʿla līser.'),('m:الْفُنْدُق|y:بِجَانِبِ|m:الْمَطْعَم.','The hotel is next to the restaurant.','l-oṭīl ḥda r-risṭora.')]),
('Taxi, bus and train','To the airport, please',3,[
 ('تَاكْسِي','tāksī','taxi','m','English, with Arabic vowels.',dict(ma='ṭāksi')),
 ('حَافِلَة','ḥāfila','bus','m','City buses and coaches.',dict(ma='ṭobīs',man='For city buses. A coach between cities is l-kār.')),
 ('قِطَار','qiṭār','train','m','Hold the second half.',dict(ma='trān')),
 ('مَطَار','maṭār','airport','m','Word for word, “flying place”.',dict(ma='=')),
 ('إِلَى','ilā','to','y','Goes before the place. Enough on its own in a taxi.',dict(ma='l')),
 ('قِفْ هُنَا','qif hunā','stop here','n','To a man who\'s driving. Add please.',dict(ma='wqef hna',br='قِفْ=stop|هُنَا=here'))],
 [('y:إِلَى|m:الْمَطَار،|n:مِنْ فَضْلِك.','To the airport, please.','lel-maṭār, ʿafāk.'),('n:قِفْ هُنَا،|n:مِنْ فَضْلِك.','Stop here, please.','wqef hna, ʿafāk.'),('q:أَيْنَ|m:الْقِطَار|y:إِلَى|m:مَرَّاكُش؟','Where is the train to Marrakesh?','fīn t-trān l merrākesh?')]),
('Tickets and times','When? Now, today or tomorrow',3,[
 ('تَذْكِرَة','tadhkira','ticket','m','For trains, buses and museums.',dict(ma='werqa',man='Word for word, “paper”.')),
 ('مَتَى','matā','when','q','Goes first.',dict(ma='fuqāsh',man='You\'ll hear imta too.')),
 ('الْآن','al-ān','now','m','“Right now”.',dict(ma='dāba')),
 ('الْيَوْم','al-yawm','today','m','yawm is “day”.',dict(ma='l-yūm')),
 ('غَدًا','ghadan','tomorrow','m','Starts with the gargled gh.',dict(ma='ghedda')),
 ('إِنْ شَاءَ اللّٰه','in shāʾa llāh','God willing, hopefully','n','Goes with almost anything about the future. Hear it as “hopefully”, not as a firm yes.',dict(ma='nshāllāh',br='إِنْ=if|شَاءَ=wills|اللّٰه=God'))],
 [('q:مَتَى|m:الْقِطَار؟','When is the train?','fuqāsh t-trān?'),('b:أُرِيدُ|m:تَذْكِرَة|y:إِلَى|m:فَاس.','I\'d like a ticket to Fes.','bghīt werqa l fās.'),('m:غَدًا،|n:إِنْ شَاءَ اللّٰه.','Tomorrow, God willing.','ghedda, nshāllāh.')]),
# ---------------- 4. Getting by
('When you don\'t understand','Slowly, once more, I don\'t know',4,[
 ('لَا أَفْهَم','lā afham','I don\'t understand','n','lā goes in front of a verb to say “don\'t”.',dict(ma='ma fhemtsh',man='Moroccan “not” wraps round the verb: ma in front, sh on the end.',br='لَا=don\'t|أَفْهَم=I understand')),
 ('لَا أَعْرِف','lā aʿrif','I don\'t know','n','On its own, or as the start of a longer answer.',dict(ma='ma ʿreftsh',br='لَا=don\'t|أَعْرِف=I know')),
 ('مَرَّة أُخْرَى','marra ukhrā','once more, again','n','Add please to hear something again.',dict(ma='ʿāwed',man='Word for word, “repeat”. Said to a man.',br='مَرَّة=a time|أُخْرَى=another')),
 ('بِبُطْء','bi-buṭʾ','slowly','l','The best thing to ask for when people talk fast.',dict(ma='b-shwiya')),
 ('قَلِيلًا','qalīlan','a little, a bit','l','For how much you do something.',dict(ma='shwiya')),
 ('الْإِنْجِلِيزِيَّة','al-injilīziyya','English','m','The language. You\'ll also hear inglīziyya, with a hard g.',dict(ma='l-anglais',man='Borrowed from French, l\'anglais.'))],
 [('n:آسِف،|n:لَا أَفْهَم.','Sorry, I don\'t understand.','smeḥ liya, ma fhemtsh.'),('n:مَرَّة أُخْرَى،|n:مِنْ فَضْلِك.','Once more, please.','ʿāwed, ʿafāk.'),('l:بِبُطْء،|n:مِنْ فَضْلِك.','Slowly, please.','b-shwiya, ʿafāk.')]),
('Do you speak English?','Say you\'re learning',4,[
 ('هَلْ تَتَكَلَّمُ','hal tatakallamu','do you speak','q','To a man. Name the language after it.',dict(ma='wāsh kathḍer',br='هَلْ=makes it a question|تَتَكَلَّمُ=you speak')),
 ('أَتَكَلَّمُ','atakallamu','I speak','b','The a at the front means “I”.',dict(ma='kanhḍer')),
 ('أَتَعَلَّمُ','ataʿallamu','I\'m learning','b','Say this early and people slow down for you.',dict(ma='kantʿellem')),
 ('الْعَرَبِيَّة','al-ʿarabiyya','Arabic','m','The language.',dict(ma='l-ʿerbiya')),
 ('مَا هٰذَا؟','mā hādhā','what\'s this?','q','Good for markets and menus.',dict(ma='shnu hāda',br='مَا=what|هٰذَا=this'))],
 [('q:هَلْ تَتَكَلَّمُ|m:الْإِنْجِلِيزِيَّة؟','Do you speak English?','wāsh kathḍer l-anglais?'),('b:أَتَكَلَّمُ|m:الْعَرَبِيَّة|l:قَلِيلًا.','I speak a little Arabic.','kanhḍer l-ʿerbiya shwiya.'),('c:أَنَا|b:أَتَعَلَّمُ|m:الْعَرَبِيَّة.','I\'m learning Arabic.','ana kantʿellem l-ʿerbiya.')]),
('If something goes wrong','A doctor, a pharmacy, the police',4,[
 ('أَحْتَاجُ إِلَى','aḥtāju ilā','I need','b','Name what you need straight after it.',dict(ma='khāṣṣni',br='أَحْتَاجُ=I need|إِلَى=to')),
 ('مُسَاعَدَة','musāʿada','help','m','After “I need”.',dict(ma='ʿāwenni',man='This one is “help me”, said on its own.')),
 ('طَبِيب','ṭabīb','doctor','c','A woman is ṭabība.',dict(ma='ṭbīb')),
 ('صَيْدَلِيَّة','ṣaydaliyya','pharmacy','m','Look for the green sign.',dict(ma='frmasyān')),
 ('شُرْطَة','shurṭa','police','c','The police as a whole.',dict(ma='būlīs')),
 ('مَرِيض','marīḍ','ill','l','For a man. A woman says marīḍa.',dict(ma='mrīḍ'))],
 [('c:أَنَا|l:مَرِيض.','I\'m ill.','ana mrīḍ.'),('b:أَحْتَاجُ إِلَى|c:طَبِيب.','I need a doctor.','khāṣṣni ṭbīb.'),('q:أَيْنَ|m:الصَّيْدَلِيَّة؟','Where is the pharmacy?','fīn l-frmasyān?')]),
('At the hotel','A room, the key, a problem',4,[
 ('غُرْفَة','ghurfa','room','m','Starts with the gargled gh.',dict(ma='bīt',man='In general Arabic, bayt is a house.')),
 ('مِفْتَاح','miftāḥ','key','m','From the word for “open”.',dict(ma='sārūt')),
 ('لَيْلَة','layla','night','m','Nearly the same as the name Layla.',dict(ma='līla')),
 ('مُشْكِلَة','mushkila','problem','m','Polite and clear.',dict(ma='mushkil')),
 ('عِنْدِي','ʿindī','I have','b','Word for word, “at me”. The ī is “me”.',dict(ma='ʿendi')),
 ('حَجْز','ḥajz','booking','m','A room or a table.')],
 [('b:عِنْدِي|m:حَجْز.','I have a booking.'),('b:عِنْدِي|m:مُشْكِلَة.','I have a problem.','ʿendi mushkil.'),('m:الْمِفْتَاح،|n:مِنْ فَضْلِك.','The key, please.','s-sārūt, ʿafāk.')]),
# ---------------- 5. About you
('Family and friends','Brother, sister, mother, father',5,[
 ('صَدِيق','ṣadīq','friend','c','A man. A woman is ṣadīqa.',dict(ma='ṣāḥeb')),
 ('عَائِلَة','ʿāʾila','family','c','Close family and the wider one.',dict(ma='=')),
 ('أُمّ','umm','mother','c','My mother is ummī.',dict(ma='lwālida',man='Said like “the mother”, but it means your own.')),
 ('أَب','ab','father','c','My father is abī.',dict(ma='lwālid',man='Said like “the father”, but it means your own.')),
 ('أَخ','akh','brother','c','My brother is akhī.',dict(ma='khūya',man='This is “my brother”. Men say it to friends too.')),
 ('أُخْت','ukht','sister','c','My sister is ukhtī.',dict(ma='khti',man='This is “my sister”.'))],
 [('c:كَرِيم|c:صَدِيقِي.','Karim is my friend.','Karīm ṣāḥbi.'),('b:عِنْدِي|c:أَخ|y:وَ|c:أُخْت.','I have a brother and a sister.'),('q:كَيْفَ|c:عَائِلَتُك؟','How is your family?','labās ʿla l-ʿāʾila?')]),
('Where you live and work','In a city, in an office',5,[
 ('أَسْكُنُ','askunu','I live','b','Put fī and the place after it.',dict(ma='sāken',man='For a man. A woman says sākna.')),
 ('فِي','fī','in, at','y','For places, and for times of day.',dict(ma='f')),
 ('أَعْمَلُ','aʿmalu','I work','b','Put fī and the place after it.',dict(ma='khddām',man='For a man. A woman says khddāma.')),
 ('بَيْت','bayt','house, home','m','My house is baytī.',dict(ma='dār',man='bīt is a room here, so home is dār.')),
 ('مَكْتَب','maktab','office, desk','m','The writing place.',dict(ma='bīru')),
 ('الْمَغْرِب','al-maghrib','Morocco','m','Word for word, “the place of the sunset”.',dict(ma='l-mghrib'))],
 [('b:أَسْكُنُ|y:فِي|m:بَرِيطَانِيَا.','I live in Britain.','sāken f briṭānya.'),('b:أَعْمَلُ|y:فِي|m:مَكْتَب.','I work in an office.','khddām f bīru.'),('c:أَنَا|y:فِي|m:الْمَغْرِب.','I\'m in Morocco.','ana f l-mghrib.')]),
('What you like','Music, football, the sea',5,[
 ('أُحِبُّ','uḥibbu','I like, I love','b','One verb for both.',dict(ma='kayʿjebni',man='Word for word, “it pleases me”. After a word that ends in a, it\'s katʿjebni.')),
 ('لَا أُحِبُّ','lā uḥibbu','I don\'t like','b','lā in front, as always.',dict(ma='ma kayʿjebnīsh',br='لَا=don\'t|أُحِبُّ=I like')),
 ('مُوسِيقَى','mūsīqā','music','m','You can hear “music” in it.',dict(ma='mūsīqa')),
 ('كُرَة الْقَدَم','kurat al-qadam','football','m','Exactly the English: ball of the foot.',dict(ma='l-kūra',man='Just “the ball”.',br='كُرَة=ball|الْقَدَم=of the foot')),
 ('بَحْر','baḥr','sea','m','Nearly always with “the” in front.',dict(ma='l-bḥer')),
 ('كَثِيرًا','kathīran','a lot, very much','y','Goes at the end.',dict(ma='bezzāf'))],
 [('b:أُحِبُّ|m:الْمُوسِيقَى.','I like music.','katʿjebni l-mūsīqa.'),('b:أُحِبُّ|m:الْبَحْر|y:كَثِيرًا.','I love the sea.','kayʿjebni l-bḥer bezzāf.'),('q:هَلْ تُحِبُّ|m:كُرَة الْقَدَم؟','Do you like football?')]),
('How you feel','Happy, tired, hungry, thirsty',5,[
 ('سَعِيد','saʿīd','happy','l','For a man. A woman says saʿīda.',dict(ma='ferḥān')),
 ('مُتْعَب','mutʿab','tired','l','For a man. A woman says mutʿaba.',dict(ma='ʿeyyān')),
 ('جَائِع','jāʾiʿ','hungry','l','For a man. A woman says jāʾiʿa.',dict(ma='jīʿān')),
 ('عَطْشَان','ʿaṭshān','thirsty','l','Useful in summer.',dict(ma='=')),
 ('جَاهِز','jāhiz','ready','l','For food, rooms and people.',dict(ma='wājed')),
 ('هَلْ أَنْتَ','hal anta','are you','q','To a man. Put how he feels after it.',dict(ma='wāsh nta',br='هَلْ=makes it a question|أَنْتَ=you'))],
 [('c:أَنَا|l:مُتْعَب|l:قَلِيلًا.','I\'m a bit tired.','ana ʿeyyān shwiya.'),('c:أَنَا|l:جَائِع|y:جِدًّا.','I\'m very hungry.','ana jīʿān bezzāf.'),('q:هَلْ أَنْتَ|l:جَاهِز؟','Are you ready?','wāsh nta wājed?')]),
('Describe things','Beautiful, new, old, easy, hard',5,[
 ('جَمِيل','jamīl','beautiful, lovely','l','For people, places and things. Add an a after a word that ends in a: jamīla.',dict(ma='zwīn',man='Everything nice is zwīn or zwīna.')),
 ('جَدِيد','jadīd','new','l','After the thing it describes.',dict(ma='jdīd')),
 ('قَدِيم','qadīm','old','l','For things and places, not people.',dict(ma='qdīm')),
 ('سَهْل','sahl','easy','l','One beat.',dict(ma='sāhel')),
 ('صَعْب','ṣaʿb','hard, difficult','l','One beat, with the throat squeeze in the middle.',dict(ma='ṣʿīb')),
 ('لٰكِنْ','lākin','but','y','It joins two halves of a sentence, the same as in English.',dict(ma='walākin'))],
 [('m:الْمَدِينَة|l:جَمِيلَة|y:جِدًّا.','The city is very beautiful.','l-mdīna zwīna bezzāf.'),('m:الْعَرَبِيَّة|l:صَعْبَة،|y:لٰكِنْ|l:جَمِيلَة.','Arabic is hard, but beautiful.','l-ʿerbiya ṣʿība, walākin zwīna.'),('m:الْفُنْدُق|l:قَدِيم|y:وَ|l:صَغِير.','The hotel is old and small.','l-oṭīl qdīm u ṣghīr.')]),
# ---------------- 6. Everyday
('Eat, drink, go','What you do every day',6,[
 ('آكُلُ','ākulu','I eat','b','The long ā at the front is “I”.',dict(ma='kanākul')),
 ('أَشْرَبُ','ashrabu','I drink','b','For anything you drink.',dict(ma='kanshreb')),
 ('أَذْهَبُ','adhhabu','I go','b','Followed by ilā and the place.',dict(ma='kanmshi')),
 ('كُلَّ يَوْم','kulla yawm','every day','m','Swap in another time: kulla layla is every night.',dict(ma='kull nhār',br='كُلَّ=every|يَوْم=day')),
 ('صَبَاح','ṣabāḥ','morning','m','You know it from “good morning”.',dict(ma='ṣbāḥ')),
 ('مَسَاء','masāʾ','evening','m','You know it from “good evening”.',dict(ma='l-ʿshiya'))],
 [('b:أَشْرَبُ|m:الْقَهْوَة|m:كُلَّ يَوْم.','I drink coffee every day.','kanshreb l-qehwa kull nhār.'),('b:آكُلُ|m:السَّمَك|y:مَعَ|m:الْأَرُزّ.','I eat fish with rice.'),('b:أَذْهَبُ|y:إِلَى|m:السُّوق|y:فِي|m:الصَّبَاح.','I go to the market in the morning.','kanmshi l s-sūq f ṣ-ṣbāḥ.')]),
('What you want to do','Buy, see, pay by card',6,[
 ('أَنْ','an','to (before a verb)','y','Goes between “I want” and what you want to do. The verb after it ends in a.'),
 ('أَشْتَرِي','ashtarī','I buy','b','After an it\'s ashtariya.',dict(ma='kanshri')),
 ('أَرَى','arā','I see','b','For looking and for understanding.',dict(ma='kanshūf')),
 ('أَدْفَعُ','adfaʿu','I pay','b','At the till or in a restaurant.',dict(ma='kankhelleṣ')),
 ('هَلْ يُمْكِنُنِي','hal yumkinunī','can I, may I','q','Polite. Put an and a verb after it.',dict(ma='wāsh yemken liya',br='هَلْ=makes it a question|يُمْكِنُنِي=it\'s possible for me')),
 ('بِطَاقَة','biṭāqa','card','m','A bank card, an ID card or a postcard.',dict(ma='kārt'))],
 [('b:أُرِيدُ|y:أَنْ|b:أَشْتَرِيَ|m:هٰذَا.','I want to buy this.','bghīt nshri hāda.'),('b:أُرِيدُ|y:أَنْ|b:أَذْهَبَ|y:إِلَى|m:الْمَدِينَة.','I want to go to the city.','bghīt nemshi l l-mdīna.'),('q:هَلْ يُمْكِنُنِي|y:أَنْ|b:أَدْفَعَ|m:بِالْبِطَاقَة؟','Can I pay by card?','wāsh yemken liya nkhelleṣ bl-kārt?')]),
('Days of the week','Monday to Sunday',6,[
 ('الِاثْنَيْن','al-ithnayn','Monday','m','Day two: the week starts on Sunday.',dict(ma='t-tnīn')),
 ('الثُّلَاثَاء','ath-thulāthāʾ','Tuesday','m','Day three. You can hear thalātha in it.',dict(ma='t-tlāta')),
 ('الْأَرْبِعَاء','al-arbiʿāʾ','Wednesday','m','Day four.',dict(ma='l-arbʿa')),
 ('الْخَمِيس','al-khamīs','Thursday','m','Day five.',dict(ma='l-khmīs')),
 ('الْجُمُعَة','al-jumuʿa','Friday','m','The day for going to the mosque. Many shops close for a while at midday.',dict(ma='j-jemʿa')),
 ('السَّبْت','as-sabt','Saturday','m','Related to “Sabbath”.',dict(ma='s-sebt')),
 ('الْأَحَد','al-aḥad','Sunday','m','Day one.',dict(ma='l-ḥedd'))],
 [('m:الْيَوْم|m:الْجُمُعَة.','Today is Friday.','l-yūm j-jemʿa.'),('m:غَدًا|m:السَّبْت.','Tomorrow is Saturday.','ghedda s-sebt.'),('b:أَذْهَبُ|y:إِلَى|m:السُّوق|m:يَوْمَ الْأَحَد.','I go to the market on Sunday.','kanmshi l s-sūq nhār l-ḥedd.')]),
('What time is it?','Hours, half past, one minute',6,[
 ('كَمِ السَّاعَة؟','kami s-sāʿa','what time is it?','q','Word for word, “how much is the hour?”.',dict(ma='shḥāl f s-sāʿa',br='كَمِ=how much|السَّاعَة=the hour')),
 ('السَّاعَة الْوَاحِدَة','as-sāʿa l-wāḥida','one o\'clock','m','Arabic says “the first hour”, “the third hour”.',dict(ma='l-weḥda',br='السَّاعَة=the hour|الْوَاحِدَة=number one')),
 ('السَّاعَة الثَّالِثَة','as-sāʿa th-thālitha','three o\'clock','m','thālitha is “third”.',dict(ma='t-tlāta',br='السَّاعَة=the hour|الثَّالِثَة=the third')),
 ('وَالنِّصْف','wan-niṣf','and a half, half past','m','Goes after the hour.',dict(ma='u neṣṣ',br='وَ=and|النِّصْف=the half')),
 ('ظُهْر','ẓuhr','noon','m','fī ẓ-ẓuhr is “at noon”.',dict(ma='ḍ-ḍhor')),
 ('دَقِيقَة','daqīqa','minute','m','Hold up a finger and say it.',dict(ma='dqīqa'))],
 [('m:السَّاعَة الثَّالِثَة|m:وَالنِّصْف.','It\'s half past three.','t-tlāta u neṣṣ.'),('q:كَمِ السَّاعَة،|n:مِنْ فَضْلِك؟','What time is it, please?','shḥāl f s-sāʿa, ʿafāk?'),('m:دَقِيقَة،|n:مِنْ فَضْلِك.','One minute, please.','dqīqa, ʿafāk.')]),
('What you did','Yesterday I went, I ate, I saw',6,[
 ('ذَهَبْتُ','dhahabtu','I went','b','The tu on the end means “I did”.',dict(ma='mshīt')),
 ('أَكَلْتُ','akaltu','I ate','b','Same ending.',dict(ma='klīt')),
 ('شَرِبْتُ','sharibtu','I drank','b','Same ending.',dict(ma='shrebt')),
 ('رَأَيْتُ','raʾaytu','I saw','b','Same ending.',dict(ma='sheft')),
 ('اِشْتَرَيْتُ','ishtaraytu','I bought','b','Same ending.',dict(ma='shrīt')),
 ('أَمْس','ams','yesterday','m','First or last in the sentence.',dict(ma='l-bāreḥ'))],
 [('m:أَمْس|b:ذَهَبْتُ|y:إِلَى|m:السُّوق.','Yesterday I went to the market.','l-bāreḥ mshīt l s-sūq.'),('b:أَكَلْتُ|m:السَّمَك|y:وَ|m:الْأَرُزّ.','I ate the fish and the rice.'),('b:رَأَيْتُ|m:الْمَدِينَة|m:أَمْس.','I saw the city yesterday.','sheft l-mdīna l-bāreḥ.')]),
('Keep a chat going','Really? Me too. Of course!',6,[
 ('حَقًّا؟','ḥaqqan','really?','n','Shows you\'re listening.',dict(ma='bṣ-ṣeḥḥ')),
 ('طَبْعًا','ṭabʿan','of course','n','A cheerful yes.',dict(ma='=')),
 ('أَيْضًا','ayḍan','also, too','y','Goes at the end: anā ayḍan is “me too”.',dict(ma='ḥetta',man='This one goes in front: ḥetta ana.')),
 ('رُبَّمَا','rubbamā','maybe','y','Goes first.',dict(ma='yemken')),
 ('هَيَّا بِنَا','hayyā binā','let\'s go','n','Everywhere you\'ll also hear yallā.',dict(ma='yallāh',br='هَيَّا=come on|بِنَا=with us')),
 ('مَا شَاءَ اللّٰه','mā shāʾa llāh','how lovely','n','Said when you admire something or someone, a baby above all.',dict(ma='=',br='مَا=what|شَاءَ=willed|اللّٰه=God'))],
 [('n:حَقًّا؟|c:أَنَا|y:أَيْضًا!','Really? Me too!','bṣ-ṣeḥḥ? ḥetta ana!'),('y:رُبَّمَا|m:غَدًا.','Maybe tomorrow.','yemken ghedda.'),('n:طَبْعًا،|n:هَيَّا بِنَا!','Of course, let\'s go!')]),
]
# ---------- Morocco lessons: after which lesson, title, line, unit, words, sentences. All of it in Moroccan Arabic.
MA=[
(3,'Morocco: hello','Greet people the way Moroccans do',0,[
 ('salām','hi','n','What you\'ll hear most. The full as-salāmu ʿalaykum is just as good.'),
 ('labās','how are you? all good','q','Ask it, and answer with it. People often say it twice.'),
 ('bikhīr','fine','l','Follow it with l-ḥamdu llāh.'),
 ('ʿafāk','please','n','On the end of everything you ask for.'),
 ('bla jmīl','you\'re welcome','n','Word for word, “no favour”.'),
 ('bslāma','bye','n','Leaving a shop, a taxi or a friend.')],
 [('n:salām،|q:labās؟','Hi, how are you?'),('l:bikhīr،|n:shukran.','Fine, thanks.'),('n:shukran،|n:bslāma.','Thanks, bye.')]),
(8,'Morocco: order','I want a mint tea, and the bill',1,[
 ('bghīt','I want','b','Say the thing straight after it. Add ʿafāk and it\'s polite.'),
 ('atāy','tea','m','It comes sweet. Ask for it bla skkar if you\'d rather it didn\'t.'),
 ('bla','without','y','bla skkar, bla lḥem.'),
 ('wākha','OK','n','Yes, fine, deal.'),
 ('bnīn','delicious','l','The cook will be pleased.'),
 ('l-ḥsāb','the bill','m','With ʿafāk after it.')],
 [('b:bghīt|m:atāy،|n:ʿafāk.','I\'d like a tea, please.'),('m:atāy|y:bla|m:skkar،|n:ʿafāk.','Tea without sugar, please.'),('m:l-ḥsāb،|n:ʿafāk.','The bill, please.')]),
(12,'Morocco: prices','How much? Too much!',2,[
 ('bshḥāl','how much','q','Point, and add hāda.'),
 ('bezzāf','a lot, too much, very','y','After the word it goes with.'),
 ('shwiya','a little','l','The opposite of bezzāf.'),
 ('jūj','two','m','For two of something, say jūj d and the thing.'),
 ('flūs','money','m','ma ʿendīsh flūs is “I haven\'t got any money”.'),
 ('ghāli','expensive','l','A good first answer to any price.')],
 [('q:bshḥāl|m:hāda؟','How much is this?'),('l:ghāli|y:bezzāf!','Too expensive!'),('m:jūj،|n:ʿafāk.','Two, please.')]),
(13,'Morocco: haggle','Bring the price down',2,[
 ('nqeṣ shwiya','lower it a bit','b','Said about the price, with a smile. It\'s expected in the souks, not in shops with price tags.'),
 ('ākhir taman','last price','m','Ask it as a question near the end.'),
 ('ghīr kanshūf','just looking','n','Friendly, and it gives you room to walk on.'),
 ('mezyān','good','l','For prices, food and ideas.'),
 ('ṣāfi','that\'s it, enough, done','n','Ends a deal, and stops someone filling your glass.'),
 ('lla shukran','no, thank you','n','Say it once, smile and keep walking.')],
 [('l:ghāli.|b:nqeṣ shwiya،|n:ʿafāk.','It\'s expensive. Lower it a bit, please.'),('m:ākhir taman؟','Last price?'),('n:wākha،|n:ṣāfi.|n:shukran.','OK, done. Thank you.')]),
(15,'Morocco: where is it?','Find the toilet, the hotel, the station',3,[
 ('fīn','where','q','The place goes straight after it.'),
 ('ṭ-ṭwālit','the toilet','m','From French, as plenty of Moroccan words are.'),
 ('hna','here','m','temma is “there”.'),
 ('nīshān','straight on','m','Keep going.'),
 ('ʿla līmen','on the right','m','Listen for the m.'),
 ('ʿla līser','on the left','m','Listen for the s.')],
 [('q:fīn|m:ṭ-ṭwālit،|n:ʿafāk؟','Where is the toilet, please?'),('q:fīn|m:l-maḥaṭṭa؟','Where is the station?'),('m:nīshān،|y:u|y:men baʿd|m:ʿla līmen.','Straight on, and then on the right.')]),
(18,'Morocco: take a taxi','Where to, stop here, when',3,[
 ('ṭāksi ṣghīr','small taxi, city taxi','m','Small taxis work inside a city. Big ones go between towns.'),
 ('bghīt nemshi l','I want to go to','b','Then the place.'),
 ('wqef hna','stop here','n','With ʿafāk after it.'),
 ('dāba','now','m','Sometimes it means “in a while”.'),
 ('fuqāsh','when','q','For trains, buses and plans.'),
 ('werqa','ticket','m','Also a sheet of paper.')],
 [('b:bghīt nemshi l|m:l-mdīna.','I want to go to the medina.'),('n:wqef hna،|n:ʿafāk.','Stop here, please.'),('q:fuqāsh|m:t-trān؟','When is the train?')]),
(20,'Morocco: when you\'re stuck','I don\'t understand, no problem',4,[
 ('wāsh','makes it a question','q','Goes first. Nothing else moves.'),
 ('ma fhemtsh','I didn\'t understand','n','ma in front, sh on the end: that\'s how Moroccan says “not”.'),
 ('ma ʿreftsh','I don\'t know','n','Same shape.'),
 ('b-shwiya','slowly','l','Also “gently” and “careful”.'),
 ('smeḥ liya','excuse me, sorry','n','To a man. To a woman, smḥi liya.'),
 ('māshi mushkil','no problem','n','You\'ll hear it all day.')],
 [('n:smeḥ liya،|n:ma fhemtsh.','Sorry, I didn\'t understand.'),('l:b-shwiya،|n:ʿafāk.','Slowly, please.'),('q:wāsh|m:l-oṭīl|l:qrīb؟','Is the hotel near?')]),
(25,'Morocco: make friends','Names, where you\'re from, what you like',5,[
 ('shnu smītek','what\'s your name?','q','To anyone.'),
 ('smīti','my name is','c','Your name goes straight after it.'),
 ('mnīn nta','where are you from?','q','To a man. To a woman, mnīn nti.'),
 ('zwīn','beautiful, nice','l','Add an a after a word that ends in a: zwīna.'),
 ('kayʿjebni','I like it','b','Put what you like after it.'),
 ('mtsherrfīn','pleased to meet you','n','After you\'ve swapped names.')],
 [('c:smīti|c:Joel.|q:shnu smītek؟','My name is Joel. What\'s your name?'),('c:ana|y:men|m:briṭānya.','I\'m from Britain.'),('b:kayʿjebni|m:l-mghrib|y:bezzāf.','I really like Morocco.')]),
]
# ---------- the letters: four at a time, each with its name, its sound and a word that starts with it
KA=[('ا ب ت ث','The boat and its dots',[('بَاب','bāb','door','m','It reads the same both ways: b, long a, b.')]),
('ج ح خ د ذ','Hooks and corners',[('تَاج','tāj','crown','m','t, long a, j.')]),
('ر ز س ش ص ض','Tails and teeth',[('شَمْس','shams','sun','m','Starts with three dots over three teeth.')]),
('ط ظ ع غ ف ق','Loops',[('قِطّ','qiṭṭ','cat','m','Two heavy letters: q and ṭ.')]),
('ك ل م ن','K, l, m and n',[('كَلْب','kalb','dog','m','k, l, b.')]),
('ه و ي ء ة ى','The last ones',[('وَلَد','walad','boy','c','w, l, d. Three letters, and only the vowels are missing.')])]
KN={'ا':('ā, or a place to hang a vowel','alif. A tall line. It\'s the long a in the middle of a word.'),
'ب':('b','bāʾ. A boat with one dot below.'),'ت':('t','tāʾ. The same boat, two dots above.'),'ث':('th, as in think','thāʾ. Three dots above. In Lebanon it\'s usually said t.'),
'ج':('j','jīm. A hook with a dot inside. In Lebanon it\'s soft, like the middle of “pleasure”.'),'ح':('ḥ, a breathy h','ḥāʾ. The same hook, no dot. Steam up a window.'),'خ':('kh, as in loch','khāʾ. The same hook, dot above.'),'د':('d','dāl. A small corner. It never joins to the letter after it.'),'ذ':('dh, as in this','dhāl. The corner with a dot. In Lebanon it\'s usually d or z.'),
'ر':('r, rolled','rāʾ. A short tail that dips below the line.'),'ز':('z','zāy. The same tail with a dot.'),'س':('s','sīn. Three little teeth and a bowl.'),'ش':('sh','shīn. The teeth with three dots.'),'ص':('ṣ, a heavy s','ṣād. A loop and a bowl. Say s with the back of your tongue raised.'),'ض':('ḍ, a heavy d','ḍād. The loop with a dot.'),
'ط':('ṭ, a heavy t','ṭāʾ. A loop with a mast.'),'ظ':('ẓ, a heavy th as in this','ẓāʾ. The same with a dot.'),'ع':('ʿ, a squeeze in the throat','ʿayn. English has nothing like it. Say “ah” and tighten your throat.'),'غ':('gh, a soft gargle','ghayn. The same shape with a dot. Like a French r.'),'ف':('f','fāʾ. A small loop, one dot.'),'ق':('q, a k far back','qāf. A small loop, two dots, a deep bowl. In Lebanon it\'s only a catch in the breath.'),
'ك':('k','kāf. An ordinary k.'),'ل':('l','lām. A tall line with a hook. With alif it makes “the”.'),'م':('m','mīm. A small round knot.'),'ن':('n','nūn. A bowl with a dot floating in it.'),
'ه':('h','hāʾ. An ordinary h. Its shape changes a lot depending on where it sits.'),'و':('w, or long ū','wāw. Also the word “and”.'),'ي':('y, or long ī','yāʾ. Two dots below.'),'ء':('ʾ, a catch in the breath','hamza. The little stop in the middle of “uh-oh”.'),'ة':('a or e, at the end of a word','tāʾ marbūṭa. A tied-up t. It marks most feminine words.'),'ى':('ā, at the end of a word','alif maqṣūra. Looks like yāʾ without its dots, and sounds like a long a.')}
UN=['First words','Café and food','Numbers and money','Finding your way','Getting by','About you','Everyday']

# Looked at by hand. OK2: right, but the two dictionaries don't list that exact form. MEAN: the meaning, where the dictionary words it differently. SEEN: where a Moroccan word was found.
OK2={'قِفْ':'the order form of وَقَفَ, to stop','بَرِيطَانِيَا':'Wiktionary spells it this way; Buckwalter leaves the first vowel out','الْإِنْجِلِيزِيَّة':'Buckwalter leaves the i after the j out','جُويِل':'a name','مَرَّاكُش':'a place',
'أَشْتَرِيَ':'after an, the verb takes an a','اِشْتَرَيْتُ':'','نَتَكَلَّمْ':''}
MEAN={'يُوجَدُ':'be found, exist: “there is”','يُمْكِنُنِي':'it is possible for me','وَأَنْتَ؟':'and + you','بَرِيطَانِيَا':'Britain','حَسَنًا':'well, fine, okay, good','بِجَانِبِ':'beside','الْإِنْجِلِيزِيَّة':'English','عِنْدِي':'with + me','أَشْتَرِي':'purchase','الِاثْنَيْن':'Monday','ذَهَبْتُ':'go, depart','أَكَلْتُ':'eat, consume','شَرِبْتُ':'drink','رَأَيْتُ':'see','اِشْتَرَيْتُ':'purchase','هٰذَا':'this'}
SEEN={'Layla':'a name','Joel':'a name','merrākesh':'a place','kayʿjebnīsh':'the “not” shape of kayʿjebni','l-anglais':'Darija Open Dataset, as “l anglais”','temshi':'the “you” shape of nemshi','nshāllāh':'Darija Open Dataset, as “inchallah”','l-ḥamdu':'Darija Open Dataset, as “hamdollah”','llāh':'Darija Open Dataset, as “hamdollah”'}
# What a Moroccan word means on its own, where no lesson says so.
GLO={'ana':'I','l-ḥamdu':'praise','llāh':'to God','shnu':'what','mnīn':'from where','nta':'you, to a man','u':'and','jmīl':'favour','lla':'no','shukran':'thank you','smeḥ':'forgive, to a man','liya':'me, to me','smītek':'your name','men':'from','Layla':'Layla','Karīm':'Karim','Joel':'Joel','ṣbāḥ':'morning','l-khīr':'goodness','msa':'evening','ma':'not (goes with sh on the end)','hāda':'this','bl-ḥlīb':'with milk','ʿaṣīr':'juice','bn-naʿnāʿ':'with mint','khamsa':'five','myat':'hundred, before a thing','s-sūq':'the market','t-taman':'the price','l-oṭīl':'the hotel','l-maḥaṭṭa':'the station','r-risṭora':'the restaurant','l-mdīna':'the medina, the old town','ʿla':'on, about','līmen':'right','līser':'left','baʿd':'after','t-trān':'the train','lel-maṭār':'to the airport','merrākesh':'Marrakesh','fās':'Fes','wqef':'stop','fhemtsh':'I understood (with ma: I didn\'t)','ʿreftsh':'I know (with ma: I don\'t)','kathḍer':'you speak','l-frmasyān':'the pharmacy','s-sārūt':'the key','māshi':'not, isn\'t','mushkil':'problem','ṣāḥbi':'my friend','l-ʿāʾila':'the family','katʿjebni':'I like it (for a word that ends in a)','kayʿjebnīsh':'I like it (with ma: I don\'t)','l-mūsīqa':'music','zwīna':'beautiful (for a word that ends in a)','ṣʿība':'hard (for a word that ends in a)','kull':'every','nhār':'day','ṣ-ṣbāḥ':'the morning','l-qehwa':'the coffee','nshri':'to buy','nemshi':'to go','nkhelleṣ':'to pay','bl-kārt':'by card','s-sāʿa':'the hour','shḥāl':'how much, how many','neṣṣ':'half','kheddem':'turn on, make it work','l-kuntur':'the meter','bghīti':'you want','temshi':'you go','ākhir':'last','nqeṣ':'lower it, to a man','kanshūf':'I\'m looking','ghīr':'only, just','briṭānya':'Britain','wāsh':'makes it a question',
'ṣifr':'zero','ḥḍāsh':'eleven','ṭnāsh':'twelve','telṭāsh':'thirteen','rbaʿṭāsh':'fourteen','khmesṭāsh':'fifteen','sṭṭāsh':'sixteen','sbaʿṭāsh':'seventeen','tmenṭāsh':'eighteen','tsaʿṭāsh':'nineteen','tnayn':'two, in bigger numbers','tlatīn':'thirty','rebʿīn':'forty','settīn':'sixty','sebʿīn':'seventy','tmanīn':'eighty','tesʿīn':'ninety'}
UNSURE={'الْحَمَّام':'Dictionaries give both “bathroom” and “bathhouse”. In Morocco people usually mean the bathhouse.','شَهِيَّة طَيِّبَة':'What people say before a meal changes a lot from one country to the next.','بِكَمْ':'Some people say bikam, others just kam. Both are understood.','حَجْز':'There\'s no Moroccan version here. Hotels use several words, many of them French, and no source settled it.','بِطَاقَة':'kārt is from French. In Morocco it can also mean an ID card, so show your card as you say it.','مُسَاعَدَة':'If it\'s urgent, pointing and a raised voice beat perfect Arabic.'}
