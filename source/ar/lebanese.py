"""The Lebanese course, which is the main Arabic in the app. make.py checks every line of this and writes app/ar.js.
LB: every Lebanese word used anywhere: our spelling | Arabic letters, as people write them | what it means | how to say it, when the rule gets it wrong.
Lessons are written in our spelling and looked up in LB, so nothing can slip in that isn't on the list.
Word: (our spelling, english, job, how it works, options). Options: fo = formal Arabic with its vowel marks ('=' when it's the same), fon = a note on it, br = how a phrase breaks down.
Sentence: (tiles, english, formal Arabic). Jobs: c people, b doing, m things and times, l describing, y little words, q questions, n ready-made."""
LB={x[0]:x[1:] for x in [l.split('|') for l in '''
marḥaba|مرحبا|hello
ahla|أهلا|hi, welcome
w|و|and
sahla|سهلا|easy, in the old greeting “ahla w sahla”
ṣabāḥ|صباح|morning
l-khēr|الخير|goodness
n-nūr|النور|the light
masa|مسا|evening
maʿ|مع|with
s-salāme|السلامة|safety
bkhāṭrak|بخاطرك|with your permission, to a man|b-KHAAT-rak
shukran|شُكْرًا|thank you
mersi|ميرسي|thanks, from French
law|لو|if|lao
samaḥt|سمحت|you allowed, to a man
samaḥti|سمحتي|you allowed, to a woman
ʿafwan|عَفْوًا|you're welcome
ʿala|على|on
eh|إِيه|yes|ay
laʾ|لأ|no|la’
āsif|آسف|sorry
kīfak|كيفك|how are you? To a man
kīfik|كيفك|how are you? To a woman
kīf|كيف|how
mnīḥ|منيح|good, well
mnīḥa|منيحة|good, for a woman or a word that ends in a
l-ḥamdilla|الحَمْدِلله|thank God
ana|أنا|I
inta|إنت|you, to a man
inti|إنتي|you, to a woman
shū|شو|what
l-akhbār|الأخبار|the news
ismi|اسمي|my name
ismak|اسمك|your name, to a man
ismik|اسمك|your name, to a woman
min|من|from
briṭānya|بريطانيا|Britain
wēn|وين|where
tsharrafna|تشرفنا|pleased to meet you
Layla|ليلى|Layla, a woman's name|LAY-la
Karīm|كريم|Karim, a man's name
Joel|جُويِل|Joel|Joel
ḥabībi|حبيبي|my dear
yaʿṭīk|يعطيك|may he give you
l-ʿāfye|العافية|good health
tfaḍḍal|تفضل|here you go, go ahead
rāsi|راسي|my head
ahlan|أهلا|welcome
baddi|بدي|I want
ʾahwe|قهوة|coffee
shāy|شاي|tea
mayy|مي|water
hayda|هيدا|this
hayde|هيدي|this, for a word that ends in a or e
l-menyu|المنيو|the menu|l-MEN-yoo
l-ḥsāb|الحساب|the bill
ḥalīb|حليب|milk
sikkar|سكر|sugar
bala|بلا|without
sāda|سادة|plain, with no sugar
khibz|خبز|bread
djāj|دجاج|chicken|d-JAAJ
laḥme|لحمة|meat
samak|سمك|fish
rizz|رز|rice
baṭāṭa|بطاطا|potatoes
salaṭa|سلطة|salad
bēḍ|بيض|eggs
khuḍra|خضرة|vegetables
ʿaṣīr|عصير|juice
laymūn|ليمون|oranges
naʿnaʿ|نعنع|mint
ṭayyib|طيب|tasty, good
ṭaybe|طيبة|tasty, for a word that ends in a or e
sikhin|سخن|hot
bārid|بارد|cold
bārde|باردة|cold, for a word that ends in a or e
ktīr|كتير|very, a lot
ṣaḥtēn|صحتين|enjoy your meal
sh-shāy|الشاي|the tea
l-mayy|المي|the water
l-ʾahwe|القهوة|the coffee
wāḥad|واحد|one
waḥde|وحدة|one, for a word that ends in a or e
tnēn|تنين|two
tlāte|تلاتة|three
arbʿa|أربعة|four
khamse|خمسة|five
sitte|ستة|six
sabʿa|سبعة|seven
tmāne|تمانة|eight
tisʿa|تسعة|nine
ʿashra|عشرة|ten
ʾaddēsh|قديش|how much
dōlār|دولار|dollar
līra|ليرة|lira
ʿishrīn|عشرين|twenty
khamsīn|خمسين|fifty
miyye|مية|hundred
mīt|ميت|hundred, before a thing
ghāli|غالي|expensive
ghālye|غالية|expensive, for a word that ends in a or e
sūʾ|سوق|market
s-sūʾ|السوق|the market
rkhīṣ|رخيص|cheap
kbīr|كبير|big
kbīre|كبيرة|big, for a word that ends in a or e
zghīr|زغير|small
zghīre|زغيرة|small, for a word that ends in a or e
shwayy|شوي|a little
dikkān|دكان|corner shop
d-dikkān|الدكان|the corner shop
māshi|ماشي|OK
bas|بس|only, but
maṣāri|مصاري|money
siʿr|سعر|price
s-siʿr|السعر|the price
khalaṣ|خلص|that's it
l-ḥammām|الحمام|the toilet
ḥammām|حمام|toilet, bathroom
ōtēl|أوتيل|hotel
l-ōtēl|الأوتيل|the hotel
maḥaṭṭa|محطة|station
l-maḥaṭṭa|المحطة|the station
hōn|هون|here
hōnīk|هونيك|there
ʾarīb|قريب|near
ʾarībe|قريبة|near, for a word that ends in a or e
bʿīd|بعيد|far
bʿīde|بعيدة|far, for a word that ends in a or e
maṭʿam|مطعم|restaurant
l-maṭʿam|المطعم|the restaurant
madīne|مدينة|city
l-madīne|المدينة|the city
fī|في|there is
ʿal-yamīn|عاليمين|on the right|al ya-MEEN
ʿash-shmāl|عالشمال|on the left|ash sh-MAAL
dighri|دغري|straight on
baʿdēn|بعدين|then, later
ḥadd|حد|next to
taksi|تاكسي|taxi
sirvīs|سِرْفِيس|shared taxi
bāṣ|باص|bus
l-bāṣ|الباص|the bus
maṭār|مطار|airport
ʿal-maṭār|عالمطار|to the airport|al ma-TAAR
ʿa|ع|to
waʾʾif|وقف|stop, to a man
bayrūt|بيروت|Beirut|bay-ROOT
ṭrāblos|طرابلس|Tripoli, in the north of Lebanon
tazkara|تذكرة|ticket
aymta|أيمتى|when
hallaʾ|هلق|now|hal-LA’
l-yōm|اليوم|today
bukra|بكرا|tomorrow
nshalla|إِنْشَالله|God willing, hopefully|n-SHAL-lah
ma|ما|not
fhimt|فهمت|I understood
baʿrif|بعرف|I know
marra|مرة|a time
tānye|تانية|another
inglīzi|إِنْكْلِيزِي|English
yaʿni|يعني|it means
btiḥki|بتحكي|you speak, to a man
biḥki|بحكي|I speak
ʿam|عم|shows it's happening now
bitʿallam|بتعلم|I learn
ʿarabi|عربي|Arabic
libnāni|لبناني|Lebanese
lāzimni|لازمني|I need
musāʿade|مساعدة|help
ḥakīm|حكيم|doctor
farmashiyye|فرمشية|pharmacy
l-farmashiyye|الفرمشية|the pharmacy
shurṭa|شرطة|police
marīḍ|مريض|ill
ghurfe|غرفة|room
miftāḥ|مفتاح|key
l-miftāḥ|المفتاح|the key
layle|ليلة|night
mishkle|مشكلة|problem
ʿindi|عندي|I have
ḥajz|حجز|booking
rfīʾ|رفيق|friend
rfīʾi|رفيقي|my friend
rfīʾak|رفيقك|your friend, to a man
ʿayle|عيلة|family
l-ʿayle|العيلة|the family
ʿayilti|عيلتي|my family|IE-il-tee
ʿayiltak|عيلتك|your family, to a man|IE-il-tak
imm|إم|mother
immi|إمي|my mother
bayy|بي|father
bayyi|بيي|my father
khayy|خي|brother
khayyi|خيي|my brother
ikht|إخت|sister
ikhti|إختي|my sister
sākin|ساكن|living, for a man
b|ب|in
bishtighil|بشتغل|I work
bēt|بيت|house, home
bēti|بيتي|my house
maktab|مكتب|office
libnān|لبنان|Lebanon
bḥibb|بحب|I like, I love
btḥibb|بتحب|you like, to a man|bit-HIB
mūsīʾa|موسيقى|music
l-mūsīʾa|الموسيقى|music, with “the”
futbōl|فُوتْبُول|football
l-futbōl|الْفُوتْبُول|football, with “the”
baḥr|بحر|sea
l-baḥr|البحر|the sea
mabsūṭ|مبسوط|happy
taʿbān|تعبان|tired
jūʿān|جوعان|hungry
ʿaṭshān|عطشان|thirsty
jāhiz|جاهز|ready
mish|مش|not
ḥilo|حلو|nice, beautiful, sweet
ḥilwe|حلوة|nice, for a word that ends in a or e
jdīd|جديد|new
jdīde|جديدة|new, for a word that ends in a or e
ʾadīm|قديم|old
ʾadīme|قديمة|old, for a word that ends in a or e
hayyin|هين|easy
ṣaʿb|صعب|hard
ṣaʿbe|صعبة|hard, for a word that ends in a or e
l-ʿarabi|العربي|Arabic, with “the”
bākul|باكل|I eat
bishrab|بشرب|I drink
btishrab|بتشرب|you drink, to a man
brūḥ|بروح|I go
kil|كل|every
yōm|يوم|day
ṣ-ṣubḥ|الصبح|in the morning|s-SUBH
ʿashiyye|عشية|in the evening
ʿas-sūʾ|عالسوق|to the market|as-SOO’
ishtri|إشتري|to buy
shūf|شوف|to see
idfaʿ|إدفع|to pay
rūḥ|روح|to go
ʾākul|آكل|to eat
ishrab|إشرب|to drink
fiyyi|فيي|I can
fīk|فيك|you can, to a man
kart|كارت|card
bil-kart|بالكارت|by card
ʿal-madīne|عالمدينة|to the city|al ma-DEE-neh
ʿal-baḥr|عالبحر|to the sea|al BAHR
ʿal-ōtēl|عالأوتيل|to the hotel|al oh-TAYL
ʿal-maṭʿam|عالمطعم|to the restaurant|al MAT-am
t-tanēn|التنين|Monday
t-talāta|التلاتا|Tuesday
l-arbaʿa|الأربعا|Wednesday
l-khamīs|الخميس|Thursday
j-jimʿa|الجمعة|Friday
s-sabt|السبت|Saturday
l-aḥad|الأحد|Sunday
s-sāʿa|الساعة|the hour, the time
nuṣṣ|نص|half
ḍ-ḍuhr|الضهر|noon|d-DUH-hr
daʾīʾa|دقيقة|minute
riḥt|رحت|I went
akalt|أكلت|I ate
shribt|شربت|I drank
shift|شفت|I saw
shtarēt|اشتريت|I bought
mbāriḥ|مبارح|yesterday
ʿanjad|عنجد|really
akīd|أكيد|of course
kamān|كمان|also
yimkin|يمكن|maybe
yalla|يلا|come on, let's go
nrūḥ|نروح|we go
baddak|بدك|you want, to a man
baddo|بدو|he wants
badda|بَدّهَا|she wants
badna|بدنا|we want
huwwe|هو|he
hiyye|هي|she
byiḥki|بيحكي|he speaks
mniḥki|منحكي|we speak
kān|كان|it was
yōmak|يومك|your day, to a man
ʿyūni|عيوني|my eyes
ʿaynak|عينك|your eye
ktāb|كتاب|book
sayyāra|سيارة|car
shams|شمس|sun
ʾamar|قمر|moon
sh-shams|الشمس|the sun
l-ʾamar|القمر|the moon
yōmēn|يومين|two days
marrtēn|مرتين|twice
ḥāmoḍ|حامض|lemon
ʾuṭn|قطن|cotton
zarāfe|زرافة|giraffe
safar|سفر|travel
ṣifr|صفر|zero
maktabe|مكتبة|bookshop, library
kātib|كاتب|writer
ismo|اسمو|his name
sh-shaṭṭ|الشط|the beach
ʿash-shaṭṭ|عالشط|to the beach|ash-SHATT
l-laḥme|اللحمة|meat, with “the”
s-samak|السمك|the fish
r-rizz|الرز|the rice
ḥayāti|حياتي|my life
bitrīd|بتريد|you want, more politely
jīb|جيب|bring
taʿa|تعا|come here, to a man
ḥdaʿsh|حدعش|eleven|h-DASH
tnaʿsh|تنعش|twelve|t-NASH
tlattaʿsh|تلتعش|thirteen|t-lat-TASH
arbaʿtaʿsh|أربعتعش|fourteen|ar-ba-TASH
khamstaʿsh|خمستعش|fifteen|kham-sa-TASH
sittaʿsh|ستعش|sixteen|sit-TASH
sabaʿtaʿsh|سبعتعش|seventeen|sa-ba-TASH
tmantaʿsh|تمنتعش|eighteen|t-man-TASH
tisaʿtaʿsh|تسعتعش|nineteen|ti-sa-TASH
tlātīn|تلاتين|thirty
arbʿīn|أربعين|forty
sittīn|ستين|sixty
sabʿīn|سبعين|seventy
tmānīn|تمانين|eighty
tisʿīn|تسعين|ninety
niḥki|نحكي|we talk
brāvo|بْرَافُو|well done
mḥi|محي|rub out
'''.strip().split('\n')]}
del LB['mḥi'],LB['ahlan'],LB['bitrīd']

L=[
# ---------------- 0. First words
('Say hello','Hello, good morning and goodbye',0,[
 ('marḥaba','hello','n','Works with anyone, at any time of day.',dict(fo='مَرْحَبًا')),
 ('ahla','hi, welcome','n','Friendly. It also answers a hello.',dict(fo='أَهْلًا')),
 ('ṣabāḥ l-khēr','good morning','n','The answer is ṣabāḥ n-nūr, “morning of light”.',dict(fo='صَبَاح الْخَيْر',br='ṣabāḥ=morning|l-khēr=of goodness')),
 ('masa l-khēr','good evening','n','From late afternoon on. The answer is masa n-nūr.',dict(fo='مَسَاء الْخَيْر',br='masa=evening|l-khēr=of goodness')),
 ('bkhāṭrak','bye','n','Said by the person who\'s leaving, to a man. To a woman, bkhāṭrik. Plenty of people just say “bye”.',dict(fo='إِلَى اللِّقَاء',fon='Word for word, “until we meet”.')),
 ('maʿ s-salāme','goodbye','n','Said by the person who\'s staying. Word for word, “with safety”.',dict(fo='مَعَ السَّلَامَة',br='maʿ=with|s-salāme=safety'))],
 [('n:ṣabāḥ l-khēr،|c:Layla.','Good morning, Layla.','صَبَاح الْخَيْر، لَيْلَى.'),('n:marḥaba،|c:Karīm.','Hello, Karim.','مَرْحَبًا، كَرِيم.'),('n:maʿ s-salāme،|c:Layla.','Goodbye, Layla.','مَعَ السَّلَامَة، لَيْلَى.')]),
('Please and thank you','The words you\'ll use most',0,[
 ('shukran','thank you','n','For everything, with everyone.',dict(fo='=')),
 ('mersi','thanks','n','From French, and just as common. mersi ktīr is “thanks a lot”.',dict(fo='شُكْرًا')),
 ('law samaḥt','please, excuse me','n','To a man. To a woman, law samaḥti. Word for word, “if you allow”.',dict(fo='مِنْ فَضْلِك',br='law=if|samaḥt=you allow')),
 ('ʿafwan','you\'re welcome','n','The answer to shukran. tikram is warmer.',dict(fo='=')),
 ('eh','yes','n','Like a long “ay”.',dict(fo='نَعَم')),
 ('laʾ','no','n','It stops short, as if you caught your breath.',dict(fo='لَا')),
 ('āsif','sorry','n','If you\'re a man. A woman says āsfe. Many people just say “sorry”.',dict(fo='='))],
 [('n:eh،|n:shukran.','Yes, thank you.','نَعَم، شُكْرًا.'),('n:laʾ،|n:mersi.','No, thanks.','لَا، شُكْرًا.'),('n:āsif،|c:Karīm.','Sorry, Karim.','آسِف، كَرِيم.')]),
('How are you?','Ask, and answer',0,[
 ('kīfak?','how are you?','q','To a man. To a woman, kīfik.',dict(fo='كَيْفَ الْحَال؟')),
 ('mnīḥ','well, fine, good','l','For a man, and for most things. A woman says mnīḥa.',dict(fo='بِخَيْر',fon='Only for people. For things, formal Arabic says jayyid.')),
 ('l-ḥamdilla','thank God','n','Follows “I\'m well” almost every time, whatever someone believes.',dict(fo='الْحَمْدُ لِلّٰه')),
 ('ana','I, me','c','Arabic has no word for “am”. So “I\'m well” is just “I well”.',dict(fo='أَنَا')),
 ('w inta?','and you?','q','To a man. To a woman, w inti.',dict(fo='وَأَنْتَ؟',br='w=and|inta=you')),
 ('shū l-akhbār?','what\'s new?','q','Word for word, “what\'s the news?”. People often ask it straight after kīfak.',dict(fo='مَا الْأَخْبَار؟',br='shū=what|l-akhbār=the news'))],
 [('n:marḥaba،|q:kīfak?','Hello, how are you?','مَرْحَبًا، كَيْفَ الْحَال؟'),('c:ana|l:mnīḥ،|n:shukran.','I\'m well, thank you.','أَنَا بِخَيْر، شُكْرًا.'),('l:mnīḥ،|n:l-ḥamdilla.|q:w inta?','Well, thank God. And you?','بِخَيْر، الْحَمْدُ لِلّٰه. وَأَنْتَ؟')]),
('Say who you are','Your name, and where you\'re from',0,[
 ('ismi','my name is','c','ism is “name”. The i on the end makes it “my”.',dict(fo='اِسْمِي')),
 ('shū ismak?','what\'s your name?','q','To a man. To a woman, shū ismik?',dict(fo='مَا اسْمُك؟',br='shū=what|ismak=your name')),
 ('min','from','y','Before a place, or before where something starts.',dict(fo='مِنْ')),
 ('briṭānya','Britain','m','Swap in your own country.',dict(fo='بَرِيطَانِيَا')),
 ('min wēn inta?','where are you from?','q','To a man. To a woman the last word is inti.',dict(fo='مِنْ أَيْنَ أَنْتَ؟',br='min=from|wēn=where|inta=you')),
 ('tsharrafna','pleased to meet you','n','Word for word, “we\'re honoured”.',dict(fo='تَشَرَّفْنَا'))],
 [('n:marḥaba،|c:ismi|c:Joel.','Hello, my name is Joel.','مَرْحَبًا، اِسْمِي جُويِل.'),('c:ana|y:min|m:briṭānya.','I\'m from Britain.','أَنَا مِنْ بَرِيطَانِيَا.'),('n:tsharrafna،|c:Layla.|q:kīfik?','Pleased to meet you, Layla. How are you?','تَشَرَّفْنَا، لَيْلَى. كَيْفَ الْحَال؟')]),
('Words you\'ll hear all day','The ones that make it sound Lebanese',0,[
 ('ḥabībi','my dear, mate','c','Friends, family, taxi drivers, everyone. To a woman, ḥabībti.',dict(fo='حَبِيبِي',fon='Same word, but in formal Arabic it only means “my love”.')),
 ('ahla w sahla','welcome','n','When you arrive somewhere. People also say it after shukran.',dict(fo='أَهْلًا وَسَهْلًا',br='ahla=welcome|w=and|sahla=easy')),
 ('tfaḍḍal','here you go, go ahead','n','Handing you something, waving you in, offering a seat. To a woman, tfaḍḍali.',dict(fo='تَفَضَّلْ')),
 ('yaʿṭīk l-ʿāfye','nice work, keep it up','n','Said to anyone who\'s working: a waiter, a driver, a shopkeeper. There\'s no English for it. Word for word, “may God give you strength”.',dict(br='yaʿṭīk=may he give you|l-ʿāfye=good health')),
 ('ʿala rāsi','gladly, no problem','n','When someone asks you for something. Word for word, “on my head”.',dict(br='ʿala=on|rāsi=my head')),
 ('nshalla','hopefully, God willing','n','Goes with almost anything about the future. Hear it as “hopefully”, not as a firm yes.',dict(fo='إِنْ شَاءَ اللّٰه'))],
 [('n:ahla w sahla،|c:Joel!','Welcome, Joel!','أَهْلًا وَسَهْلًا، جُويِل!'),('n:tfaḍḍal،|c:ḥabībi.','Here you go, my dear.'),('n:yaʿṭīk l-ʿāfye،|c:Karīm.','Nice work, Karim.')]),
# ---------------- 1. Café and food
('Ask for something','Coffee, tea or water',1,[
 ('baddi','I want, I\'d like','b','Works for anything you can name or point at. You\'ll use it all day.',dict(fo='أُرِيدُ',fon='Completely different, and nobody says it in a café.')),
 ('ʾahwe','coffee','m','The q of formal Arabic disappears into a tiny catch in your breath. It comes strong, in a small cup. ʾahwe sāda has no sugar.',dict(fo='قَهْوَة')),
 ('shāy','tea','m','One long beat.',dict(fo='شَاي')),
 ('mayy','water','m','Rhymes with “my”.',dict(fo='مَاء')),
 ('hayda','this','m','Point and say it. Words that end in a or e take hayde instead.',dict(fo='هٰذَا')),
 ('w','and','y','In writing it joins on to the next word.',dict(fo='وَ'))],
 [('b:baddi|m:ʾahwe،|n:law samaḥt.','I\'d like a coffee, please.','أُرِيدُ قَهْوَة، مِنْ فَضْلِك.'),('b:baddi|m:hayda،|n:law samaḥt.','I\'d like this, please.','أُرِيدُ هٰذَا، مِنْ فَضْلِك.'),('m:shāy|y:w|m:mayy،|n:law samaḥt.','Tea and water, please.','شَاي وَمَاء، مِنْ فَضْلِك.')]),
('At the café','The menu, the bill, milk and sugar',1,[
 ('l-menyu','the menu','m','From French and English.',dict(fo='الْقَائِمَة')),
 ('l-ḥsāb','the bill','m','Say it, add please, and you\'ve asked for the bill.',dict(fo='الْحِسَاب')),
 ('ḥalīb','milk','m','The ḥ is a breathy h, like steaming up a window.',dict(fo='حَلِيب')),
 ('sikkar','sugar','m','Hold the k for a moment. English got the word from Arabic.',dict(fo='سُكَّر')),
 ('bala','without','y','Goes before the thing you don\'t want.',dict(fo='بِدُونِ')),
 ('maʿ','with','y','For people, and for what comes on the plate.',dict(fo='مَعَ'))],
 [('m:shāy|y:bala|m:sikkar،|n:law samaḥt.','Tea without sugar, please.','شَاي بِدُونِ سُكَّر، مِنْ فَضْلِك.'),('m:ʾahwe|y:maʿ|m:ḥalīb،|n:law samaḥt.','Coffee with milk, please.','قَهْوَة بِالْحَلِيب، مِنْ فَضْلِك.'),('m:l-ḥsāb،|n:law samaḥt.','The bill, please.','الْحِسَاب، مِنْ فَضْلِك.')]),
('Order some food','Chicken, fish, rice and bread',1,[
 ('khibz','bread','m','The kh is a scrape at the back of your throat, like the end of “loch”. In Lebanon it\'s thin and flat.',dict(fo='خُبْز')),
 ('djāj','chicken','m','Long second half. The j is soft, like the middle of “pleasure”.',dict(fo='دَجَاج')),
 ('laḥme','meat','m','Usually beef or lamb.',dict(fo='لَحْم')),
 ('samak','fish','m','Any kind of fish to eat.',dict(fo='سَمَك')),
 ('rizz','rice','m','A distant cousin of the English word.',dict(fo='أَرُزّ')),
 ('baṭāṭa','potatoes, chips','m','Ask for baṭāṭa and you\'ll usually get chips.',dict(fo='بَطَاطَا'))],
 [('m:djāj|y:maʿ|m:rizz،|n:law samaḥt.','Chicken with rice, please.','دَجَاج مَعَ أَرُزّ، مِنْ فَضْلِك.'),('y:bala|m:laḥme،|n:law samaḥt.','Without meat, please.','بِدُونِ لَحْم، مِنْ فَضْلِك.'),('m:samak|y:w|m:baṭāṭa،|n:law samaḥt.','Fish and chips, please.','سَمَك وَبَطَاطَا، مِنْ فَضْلِك.')]),
('More from the menu','Salad, eggs, orange juice and mint',1,[
 ('salaṭa','salad','m','The famous ones are tabbūle and fattūsh.',dict(fo='سَلَطَة')),
 ('bēḍ','eggs','m','One egg is bēḍa.',dict(fo='بَيْض')),
 ('khuḍra','vegetables','m','From the word for green.',dict(fo='خُضَر')),
 ('ʿaṣīr','juice','m','Name the fruit straight after it.',dict(fo='عَصِير')),
 ('laymūn','oranges','m','Careful: in formal Arabic, and in many other countries, it\'s a lemon. In Lebanon a lemon is ḥāmoḍ.',dict(fo='بُرْتُقَال')),
 ('naʿnaʿ','mint','m','The ʿ is a squeeze in your throat. If it won\'t come, pause for a moment there.',dict(fo='نَعْنَاع'))],
 [('m:ʿaṣīr|m:laymūn،|n:law samaḥt.','Orange juice, please.','عَصِير بُرْتُقَال، مِنْ فَضْلِك.'),('m:shāy|y:maʿ|m:naʿnaʿ،|n:law samaḥt.','Tea with mint, please.','شَاي بِالنَّعْنَاع، مِنْ فَضْلِك.'),('b:baddi|m:salaṭa|y:maʿ|m:bēḍ.','I\'d like a salad with eggs.','أُرِيدُ سَلَطَة مَعَ بَيْض.')]),
('Say it\'s good','Tasty, hot and cold',1,[
 ('ṭayyib','tasty, good','l','For food, and for kind people too. After a word that ends in a or e it\'s ṭaybe.',dict(fo='لَذِيذ')),
 ('sikhin','hot','l','For food and drinks. For hot weather, people say shōb.',dict(fo='سَاخِن')),
 ('bārid','cold','l','After a word that ends in a or e, and after mayy, it\'s bārde.',dict(fo='بَارِد')),
 ('ktīr','very, a lot','y','Goes before the word or after it: ktīr ṭayyib.',dict(fo='جِدًّا',fon='This one only goes after the word.')),
 ('ṣaḥtēn','enjoy your meal','n','To anyone who\'s about to eat, or who just has. Word for word, “two healths”.',dict(fo='شَهِيَّة طَيِّبَة')),],
 [('m:hayda|y:ktīr|l:ṭayyib!','This is very tasty!','هٰذَا لَذِيذ جِدًّا!'),('m:sh-shāy|l:sikhin.','The tea is hot.','الشَّاي سَاخِن.'),('m:l-mayy|l:bārde.','The water is cold.','الْمَاء بَارِد.')]),
# ---------------- 2. Numbers and money
('Count to five','One, two, three, four, five',2,[
 ('wāḥad','one','m','To order one of something, name it and skip the number.',dict(fo='وَاحِد')),
 ('tnēn','two','m','Sounds like “t-nayn”.',dict(fo='اِثْنَان')),
 ('tlāte','three','m','Formal Arabic has two th sounds here. Everyday Arabic turns them into t.',dict(fo='ثَلَاثَة')),
 ('arbʿa','four','m','Two beats, with a squeeze in the throat before the last a.',dict(fo='أَرْبَعَة')),
 ('khamse','five','m','Also the name of the hand-shaped charm people hang up.',dict(fo='خَمْسَة'))],
 [('m:wāḥad،|m:tnēn،|m:tlāte.','One, two, three.','وَاحِد، اِثْنَان، ثَلَاثَة.'),('m:tlāte،|m:arbʿa،|m:khamse.','Three, four, five.','ثَلَاثَة، أَرْبَعَة، خَمْسَة.'),('m:khamse،|m:arbʿa،|m:tlāte،|m:tnēn،|m:wāḥad.','Five, four, three, two, one.','خَمْسَة، أَرْبَعَة، ثَلَاثَة، اِثْنَان، وَاحِد.')]),
('Count to ten','Six, seven, eight, nine, ten',2,[
 ('sitte','six','m','Hold the t for a moment.',dict(fo='سِتَّة')),
 ('sabʿa','seven','m','Close to “sab-ah”.',dict(fo='سَبْعَة')),
 ('tmāne','eight','m','You\'ll hear tmānye too.',dict(fo='ثَمَانِيَة')),
 ('tisʿa','nine','m','Close to “tis-ah”.',dict(fo='تِسْعَة')),
 ('ʿashra','ten','m','The teens end in a short form of it.',dict(fo='عَشَرَة'))],
 [('m:sitte،|m:sabʿa،|m:tmāne.','Six, seven, eight.','سِتَّة، سَبْعَة، ثَمَانِيَة.'),('m:tmāne،|m:tisʿa،|m:ʿashra.','Eight, nine, ten.','ثَمَانِيَة، تِسْعَة، عَشَرَة.')]),
('How much is it?','Prices in dollars and lira',2,[
 ('ʾaddēsh','how much','q','For prices, and for how long or how far too.',dict(fo='بِكَمْ')),
 ('dōlār','dollar','m','In Lebanon, prices are often in US dollars.',dict(fo='دُولَار')),
 ('līra','lira','m','Lebanon\'s own money.',dict(fo='لِيرَة')),
 ('ʿishrīn','twenty','m','',dict(fo='عِشْرُون')),
 ('khamsīn','fifty','m','khamse is five. Change the end and it\'s fifty.',dict(fo='خَمْسُون')),
 ('miyye','hundred','m','Before the thing you\'re counting it becomes mīt.',dict(fo='مِئَة')),
 ('ghāli','expensive','l','A good first answer to any price.',dict(fo='غَالٍ'))],
 [('q:ʾaddēsh|m:hayda?','How much is this?','بِكَمْ هٰذَا؟'),('m:mīt|m:dōlār.','A hundred dollars.','مِئَةُ دُولَار.'),('m:hayda|y:ktīr|l:ghāli.','This is very expensive.','هٰذَا غَالٍ جِدًّا.')]),
('At the market','Big, small, cheap, a little',2,[
 ('sūʾ','market','m','English borrowed it as “souk”. Here the last letter is just a catch in your breath.',dict(fo='سُوق')),
 ('dikkān','corner shop','m','There\'s one on every street.',dict(fo='دُكَّان')),
 ('rkhīṣ','cheap','l','About the price.',dict(fo='رَخِيص')),
 ('kbīr','big','l','Also “old” about people.',dict(fo='كَبِير')),
 ('zghīr','small','l','The gh is a soft gargle, like a French r.',dict(fo='صَغِير')),
 ('shwayy','a little, a bit','y','One short beat. Said twice, it means “slowly”.',dict(fo='قَلِيلًا'))],
 [('m:s-sūʾ|y:ktīr|l:kbīr.','The market is very big.','السُّوق كَبِير جِدًّا.'),('m:hayda|l:zghīr|y:w|l:rkhīṣ.','This is small and cheap.','هٰذَا صَغِير وَرَخِيص.'),('m:d-dikkān|l:zghīr.','The corner shop is small.','الدُّكَّان صَغِير.')]),
('Agree on a price','OK, just one, that\'s it',2,[
 ('māshi','OK, all right','n','When you agree to something. Word for word, “walking”: it\'s going fine.',dict(fo='حَسَنًا')),
 ('bas','only, just, but','y','Tiny and everywhere. On its own it also means “enough!”.',dict(fo='فَقَط',fon='For “but”, formal Arabic has a different word, lākin.')),
 ('maṣāri','money','m','Coins and notes.',dict(fo='نُقُود')),
 ('siʿr','price','m','What something costs.',dict(fo='سِعْر')),
 ('khalaṣ','that\'s it, enough','n','Ends a deal, an argument, or the tea someone\'s pouring you.',dict(fo='يَكْفِي'))],
 [('m:s-siʿr|l:mnīḥ.','The price is good.','السِّعْر جَيِّد.'),('n:māshi،|b:baddi|m:hayda.','OK, I\'d like this.','حَسَنًا، أُرِيدُ هٰذَا.'),('m:wāḥad|y:bas،|n:law samaḥt.','Just one, please.','وَاحِد فَقَط، مِنْ فَضْلِك.')]),
# ---------------- 3. Finding your way
('Where is it?','The toilet, the hotel, the station',3,[
 ('wēn','where','q','Put the place straight after it. There\'s no “is”.',dict(fo='أَيْنَ')),
 ('l-ḥammām','the toilet, the bathroom','m','Polite anywhere.',dict(fo='الْحَمَّام')),
 ('ōtēl','hotel','m','From French.',dict(fo='فُنْدُق')),
 ('maḥaṭṭa','station','m','For buses, and for petrol too. Lebanon has no trains.',dict(fo='مَحَطَّة')),
 ('hōn','here','m','Point at the map and ask.',dict(fo='هُنَا')),
 ('hōnīk','there, over there','m','hōn with a tail on it.',dict(fo='هُنَاكَ'))],
 [('q:wēn|m:l-ḥammām،|n:law samaḥt?','Where is the toilet, please?','أَيْنَ الْحَمَّام، مِنْ فَضْلِك؟'),('q:wēn|m:l-maḥaṭṭa?','Where is the station?','أَيْنَ الْمَحَطَّة؟'),('m:l-ōtēl|m:hōnīk.','The hotel is over there.','الْفُنْدُق هُنَاكَ.')]),
('Near and far','Is it close? Is there one here?',3,[
 ('ʾarīb','near','l','Add min hōn for “near here”.',dict(fo='قَرِيب')),
 ('bʿīd','far','l','One beat: b-eed.',dict(fo='بَعِيد')),
 ('min hōn','from here','n','Also “this way”, if someone points.',dict(fo='مِنْ هُنَا',br='min=from|hōn=here')),
 ('fī','there is, there are','b','Say it as a question and it\'s “is there?”. To say there isn\'t any, ma fī.',dict(fo='يُوجَدُ')),
 ('maṭʿam','restaurant','m','From the word for food.',dict(fo='مَطْعَم')),
 ('madīne','city','m','Any city or town.',dict(fo='مَدِينَة'))],
 [('m:l-ōtēl|l:ʾarīb?','Is the hotel near?','هَلِ الْفُنْدُق قَرِيب؟'),('m:l-maṭʿam|l:ʾarīb|n:min hōn.','The restaurant is near here.','الْمَطْعَم قَرِيب مِنْ هُنَا.'),('b:fī|m:ḥammām|m:hōn?','Is there a toilet here?','هَلْ يُوجَدُ حَمَّام هُنَا؟')]),
('Left and right','Follow directions',3,[
 ('ʿal-yamīn','on the right','m','To remember it, think of Yemen.',dict(fo='عَلَى الْيَمِين')),
 ('ʿash-shmāl','on the left','m','shmāl also means north. Face the sunrise and north is on your left.',dict(fo='عَلَى الْيَسَار')),
 ('dighri','straight on','m','Keep going.',dict(fo='إِلَى الْأَمَام')),
 ('baʿdēn','then, later','y','For the next step, or for “not now”.',dict(fo='ثُمَّ')),
 ('ḥadd','next to','y','Goes before the place.',dict(fo='بِجَانِبِ'))],
 [('m:l-maḥaṭṭa|m:ʿal-yamīn.','The station is on the right.','الْمَحَطَّة عَلَى الْيَمِين.'),('m:dighri،|y:w|y:baʿdēn|m:ʿash-shmāl.','Straight on, and then on the left.','إِلَى الْأَمَام، ثُمَّ عَلَى الْيَسَار.'),('m:l-ōtēl|y:ḥadd|m:l-maṭʿam.','The hotel is next to the restaurant.','الْفُنْدُق بِجَانِبِ الْمَطْعَم.')]),
('Taxi and bus','To the airport, please',3,[
 ('taksi','taxi','m','The whole car is yours.',dict(fo='تَاكْسِي')),
 ('sirvīs','shared taxi','m','From French. You share it with people going the same way, and it costs much less.'),
 ('bāṣ','bus','m','City buses and coaches.',dict(fo='حَافِلَة')),
 ('maṭār','airport','m','Word for word, “flying place”.',dict(fo='مَطَار')),
 ('ʿa','to','y','It joins on to the next word: ʿal-maṭār, to the airport.',dict(fo='إِلَى')),
 ('waʾʾif hōn','stop here','n','To a man who\'s driving. Add please.',dict(fo='قِفْ هُنَا',br='waʾʾif=stop|hōn=here'))],
 [('m:ʿal-maṭār،|n:law samaḥt.','To the airport, please.','إِلَى الْمَطَار، مِنْ فَضْلِك.'),('n:waʾʾif hōn،|n:law samaḥt.','Stop here, please.','قِفْ هُنَا، مِنْ فَضْلِك.'),('q:wēn|m:l-bāṣ|y:ʿa|m:bayrūt?','Where is the bus to Beirut?','أَيْنَ الْحَافِلَة إِلَى بَيْرُوت؟')]),
('Tickets and times','When? Now, today or tomorrow',3,[
 ('tazkara','ticket','m','For buses, museums and shows.',dict(fo='تَذْكِرَة')),
 ('aymta','when','q','Goes first.',dict(fo='مَتَى')),
 ('hallaʾ','now','m','“Right now”. One of the words that tells people you learned Lebanese.',dict(fo='الْآن')),
 ('l-yōm','today','m','yōm is “day”.',dict(fo='الْيَوْم')),
 ('bukra','tomorrow','m','bukra, nshalla is “tomorrow, hopefully”.',dict(fo='غَدًا'))],
 [('q:aymta|m:l-bāṣ?','When is the bus?','مَتَى الْحَافِلَة؟'),('b:baddi|m:tazkara|y:ʿa|m:ṭrāblos.','I\'d like a ticket to Tripoli.','أُرِيدُ تَذْكِرَة إِلَى طَرَابُلُس.'),('m:bukra،|n:nshalla.','Tomorrow, hopefully.','غَدًا، إِنْ شَاءَ اللّٰه.')]),
# ---------------- 4. Getting by
('When you don\'t understand','Slowly, once more, I don\'t know',4,[
 ('ma fhimt','I didn\'t understand','n','ma goes in front of a verb to say “not”.',dict(fo='لَمْ أَفْهَم',br='ma=not|fhimt=I understood')),
 ('ma baʿrif','I don\'t know','n','On its own, or as the start of a longer answer.',dict(fo='لَا أَعْرِف',br='ma=not|baʿrif=I know')),
 ('marra tānye','once more, again','n','Add please to hear something again.',dict(fo='مَرَّة أُخْرَى',br='marra=a time|tānye=another')),
 ('shwayy shwayy','slowly','l','“Little by little”. The best thing to ask for when people talk fast.',dict(fo='بِبُطْء',br='shwayy=a little')),
 ('shū yaʿni?','what does it mean?','q','Put the word you don\'t know after it. On its own, yaʿni is also “I mean” and “sort of”.',dict(fo='مَا مَعْنَى؟',br='shū=what|yaʿni=it means')),
 ('inglīzi','English','m','The language, and the people.',dict(fo='الْإِنْجِلِيزِيَّة'))],
 [('n:āsif،|n:ma fhimt.','Sorry, I didn\'t understand.','آسِف، لَمْ أَفْهَم.'),('n:marra tānye،|n:law samaḥt.','Once more, please.','مَرَّة أُخْرَى، مِنْ فَضْلِك.'),('l:shwayy shwayy،|n:law samaḥt.','Slowly, please.','بِبُطْء، مِنْ فَضْلِك.')]),
('Do you speak English?','Say you\'re learning',4,[
 ('btiḥki','you speak','b','To a man. Say it as a question and it\'s “do you speak?”. To a woman, btiḥki too.',dict(fo='تَتَكَلَّمُ')),
 ('biḥki','I speak','b','The b at the front is there for things you do in general.',dict(fo='أَتَكَلَّمُ')),
 ('ʿam bitʿallam','I\'m learning','b','Say this early and people slow down for you. ʿam means it\'s happening now.',dict(fo='أَتَعَلَّمُ',br='ʿam=right now|bitʿallam=I learn')),
 ('ʿarabi','Arabic','m','The language, and the people.',dict(fo='الْعَرَبِيَّة')),
 ('libnāni','Lebanese','m','What people speak in Lebanon, and a man from there. A woman is libnāniyye.',dict(fo='لُبْنَانِيّ')),
 ('shū hayda?','what\'s this?','q','Good for markets and menus.',dict(fo='مَا هٰذَا؟',br='shū=what|hayda=this'))],
 [('b:btiḥki|m:inglīzi?','Do you speak English?','هَلْ تَتَكَلَّمُ الْإِنْجِلِيزِيَّة؟'),('b:biḥki|m:ʿarabi|y:shwayy.','I speak a little Arabic.','أَتَكَلَّمُ الْعَرَبِيَّة قَلِيلًا.'),('c:ana|b:ʿam bitʿallam|m:libnāni.','I\'m learning Lebanese.')]),
('If something goes wrong','A doctor, a pharmacy, the police',4,[
 ('lāzimni','I need','b','Name what you need straight after it.',dict(fo='أَحْتَاجُ إِلَى')),
 ('musāʿade','help','m','After “I need”.',dict(fo='مُسَاعَدَة')),
 ('ḥakīm','doctor','c','Word for word, “wise one”. doktōr works as well.',dict(fo='طَبِيب')),
 ('farmashiyye','pharmacy','m','From French. Look for the green cross.',dict(fo='صَيْدَلِيَّة')),
 ('shurṭa','police','c','The police as a whole.',dict(fo='شُرْطَة')),
 ('marīḍ','ill','l','For a man. A woman says marīḍa.',dict(fo='مَرِيض'))],
 [('c:ana|l:marīḍ.','I\'m ill.','أَنَا مَرِيض.'),('b:lāzimni|c:ḥakīm.','I need a doctor.','أَحْتَاجُ إِلَى طَبِيب.'),('q:wēn|m:l-farmashiyye?','Where is the pharmacy?','أَيْنَ الصَّيْدَلِيَّة؟')]),
('At the hotel','A room, the key, a problem',4,[
 ('ghurfe','room','m','Starts with the gargled gh. You\'ll also hear ūḍa.',dict(fo='غُرْفَة')),
 ('miftāḥ','key','m','From the word for “open”.',dict(fo='مِفْتَاح')),
 ('layle','night','m','Nearly the same as the name Layla.',dict(fo='لَيْلَة')),
 ('mishkle','problem','m','mish mishkle is “no problem”.',dict(fo='مُشْكِلَة')),
 ('ʿindi','I have','b','Word for word, “at me”. The i is “me”.',dict(fo='عِنْدِي')),
 ('ḥajz','booking','m','A room or a table.',dict(fo='حَجْز'))],
 [('b:ʿindi|m:ḥajz.','I have a booking.','عِنْدِي حَجْز.'),('b:ʿindi|m:mishkle.','I have a problem.','عِنْدِي مُشْكِلَة.'),('m:l-miftāḥ،|n:law samaḥt.','The key, please.','الْمِفْتَاح، مِنْ فَضْلِك.')]),
# ---------------- 5. About you
('Family and friends','Brother, sister, mother, father',5,[
 ('rfīʾ','friend','c','My friend is rfīʾi. A woman is rfīʾa.',dict(fo='صَدِيق')),
 ('ʿayle','family','c','Close family and the wider one.',dict(fo='عَائِلَة')),
 ('imm','mother','c','My mother is immi.',dict(fo='أُمّ')),
 ('bayy','father','c','Rhymes with “by”. My father is bayyi. This one is very Lebanese.',dict(fo='أَب')),
 ('khayy','brother','c','My brother is khayyi. Men say it to friends too.',dict(fo='أَخ')),
 ('ikht','sister','c','My sister is ikhti.',dict(fo='أُخْت'))],
 [('c:Karīm|c:rfīʾi.','Karim is my friend.','كَرِيم صَدِيقِي.'),('b:ʿindi|c:khayy|y:w|c:ikht.','I have a brother and a sister.','عِنْدِي أَخ وَأُخْت.'),('q:kīf|c:l-ʿayle?','How\'s the family?','كَيْفَ الْعَائِلَة؟')]),
('Where you live and work','In a city, in an office',5,[
 ('sākin','I live','b','Word for word, “living”. For a man. A woman says sākne.',dict(fo='أَسْكُنُ')),
 ('b','in, at','y','It joins on to the front of the next word.',dict(fo='فِي')),
 ('bishtighil','I work','b','Put b and the place after it.',dict(fo='أَعْمَلُ')),
 ('bēt','house, home','m','My house is bēti.',dict(fo='بَيْت')),
 ('maktab','office, desk','m','The writing place.',dict(fo='مَكْتَب')),
 ('libnān','Lebanon','m','The long a leans towards “air” when Lebanese people say it.',dict(fo='لُبْنَان'))],
 [('c:ana|b:sākin|y:b|m:briṭānya.','I live in Britain.','أَسْكُنُ فِي بَرِيطَانِيَا.'),('b:bishtighil|y:b|m:maktab.','I work in an office.','أَعْمَلُ فِي مَكْتَب.'),('c:ana|y:b|m:libnān.','I\'m in Lebanon.','أَنَا فِي لُبْنَان.')]),
('What you like','Music, football, the sea',5,[
 ('bḥibb','I like, I love','b','One verb for both.',dict(fo='أُحِبُّ')),
 ('ma bḥibb','I don\'t like','b','ma in front, as always.',dict(fo='لَا أُحِبُّ',br='ma=not|bḥibb=I like')),
 ('btḥibb','you like','b','To a man. Say it as a question and it\'s “do you like?”.',dict(fo='تُحِبُّ')),
 ('mūsīʾa','music','m','You can hear “music” in it.',dict(fo='مُوسِيقَى')),
 ('futbōl','football','m','Say the English with an Arabic accent and you\'re there.',dict(fo='كُرَة الْقَدَم',fon='Word for word, “ball of the foot”.')),
 ('baḥr','sea','m','Nearly always with “the” in front.',dict(fo='بَحْر'))],
 [('b:bḥibb|m:l-mūsīʾa.','I like music.','أُحِبُّ الْمُوسِيقَى.'),('b:bḥibb|m:l-baḥr|y:ktīr.','I love the sea.','أُحِبُّ الْبَحْر كَثِيرًا.'),('b:btḥibb|m:l-futbōl?','Do you like football?','هَلْ تُحِبُّ كُرَة الْقَدَم؟')]),
('How you feel','Happy, tired, hungry, thirsty',5,[
 ('mabsūṭ','happy, pleased','l','For a man. A woman says mabsūṭa.',dict(fo='سَعِيد')),
 ('taʿbān','tired','l','For a man. A woman says taʿbāne.',dict(fo='مُتْعَب')),
 ('jūʿān','hungry','l','For a man. A woman says jūʿāne.',dict(fo='جَائِع')),
 ('ʿaṭshān','thirsty','l','Useful in summer.',dict(fo='عَطْشَان')),
 ('jāhiz','ready','l','For food, rooms and people.',dict(fo='جَاهِز')),
 ('mish','not','y','For describing words and people. Verbs take ma instead.',dict(fo='لَيْسَ',fon='This one changes with the person: “I\'m not” is lastu.'))],
 [('c:ana|l:taʿbān|y:shwayy.','I\'m a bit tired.','أَنَا مُتْعَب قَلِيلًا.'),('c:ana|y:mish|l:jūʿān.','I\'m not hungry.','لَسْتُ جَائِعًا.'),('c:inta|l:jāhiz?','Are you ready?','هَلْ أَنْتَ جَاهِز؟')]),
('Describe things','Nice, new, old, easy, hard',5,[
 ('ḥilo','nice, beautiful, sweet','l','People, places, songs and coffee. After a word that ends in a or e it\'s ḥilwe.',dict(fo='جَمِيل')),
 ('jdīd','new','l','After the thing it describes.',dict(fo='جَدِيد')),
 ('ʾadīm','old','l','For things and places, not people.',dict(fo='قَدِيم')),
 ('hayyin','easy','l','sahl is fine too.',dict(fo='سَهْل')),
 ('ṣaʿb','hard, difficult','l','One beat, with the throat squeeze in the middle.',dict(fo='صَعْب'))],
 [('m:l-madīne|y:ktīr|l:ḥilwe.','The city is very beautiful.','الْمَدِينَة جَمِيلَة جِدًّا.'),('m:l-ʿarabi|l:ṣaʿb،|y:bas|l:ḥilo.','Arabic is hard, but beautiful.','الْعَرَبِيَّة صَعْبَة، لٰكِنْ جَمِيلَة.'),('m:l-ōtēl|l:ʾadīm|y:w|l:zghīr.','The hotel is old and small.','الْفُنْدُق قَدِيم وَصَغِير.')]),
# ---------------- 6. Everyday
('Eat, drink, go','What you do every day',6,[
 ('bākul','I eat','b','The b is for things you do in general.',dict(fo='آكُلُ')),
 ('bishrab','I drink','b','For anything you drink.',dict(fo='أَشْرَبُ')),
 ('brūḥ','I go','b','Followed by ʿa and the place.',dict(fo='أَذْهَبُ')),
 ('kil yōm','every day','m','Swap in another time: kil layle is every night.',dict(fo='كُلَّ يَوْم',br='kil=every|yōm=day')),
 ('ṣ-ṣubḥ','in the morning','m','No word for “in”.',dict(fo='فِي الصَّبَاح')),
 ('ʿashiyye','in the evening','m','From about sunset.',dict(fo='فِي الْمَسَاء'))],
 [('b:bishrab|m:ʾahwe|m:kil yōm.','I drink coffee every day.','أَشْرَبُ الْقَهْوَة كُلَّ يَوْم.'),('b:bākul|m:samak|y:maʿ|m:rizz.','I eat fish with rice.','آكُلُ السَّمَك مَعَ الْأَرُزّ.'),('b:brūḥ|m:ʿas-sūʾ|m:ṣ-ṣubḥ.','I go to the market in the morning.','أَذْهَبُ إِلَى السُّوق فِي الصَّبَاح.')]),
('What you want to do','Buy, see, pay by card',6,[
 ('ishtri','to buy','b','After baddi the b drops off: baddi ishtri, I want to buy.',dict(fo='أَشْتَرِي')),
 ('shūf','to see','b','Also “look!” when you say it to a man.',dict(fo='أَرَى')),
 ('idfaʿ','to pay','b','At the till or in a restaurant.',dict(fo='أَدْفَعُ')),
 ('rūḥ','to go','b','brūḥ without its b.',dict(fo='أَذْهَبُ')),
 ('fiyyi','I can, can I?','b','Say it as a question to ask if you may.',dict(fo='يُمْكِنُنِي')),
 ('bil-kart','by card','m','kart is from French.',dict(fo='بِالْبِطَاقَة'))],
 [('b:baddi|b:ishtri|m:hayda.','I want to buy this.','أُرِيدُ أَنْ أَشْتَرِيَ هٰذَا.'),('b:baddi|b:rūḥ|m:ʿal-madīne.','I want to go to the city.','أُرِيدُ أَنْ أَذْهَبَ إِلَى الْمَدِينَة.'),('b:fiyyi|b:idfaʿ|m:bil-kart?','Can I pay by card?','هَلْ يُمْكِنُنِي أَنْ أَدْفَعَ بِالْبِطَاقَة؟')]),
('Days of the week','Monday to Sunday',6,[
 ('t-tanēn','Monday','m','Day two: the week starts on Sunday.',dict(fo='الِاثْنَيْن')),
 ('t-talāta','Tuesday','m','Day three. You can hear tlāte in it.',dict(fo='الثُّلَاثَاء')),
 ('l-arbaʿa','Wednesday','m','Day four.',dict(fo='الْأَرْبِعَاء')),
 ('l-khamīs','Thursday','m','Day five.',dict(fo='الْخَمِيس')),
 ('j-jimʿa','Friday','m','The day for going to the mosque.',dict(fo='الْجُمُعَة')),
 ('s-sabt','Saturday','m','Related to “Sabbath”.',dict(fo='السَّبْت')),
 ('l-aḥad','Sunday','m','Day one. In Lebanon it\'s the day off.',dict(fo='الْأَحَد'))],
 [('m:l-yōm|m:j-jimʿa.','Today is Friday.','الْيَوْم الْجُمُعَة.'),('m:bukra|m:s-sabt.','Tomorrow is Saturday.','غَدًا السَّبْت.'),('b:brūḥ|m:ʿal-baḥr|m:l-aḥad.','I go to the sea on Sunday.','أَذْهَبُ إِلَى الْبَحْر يَوْمَ الْأَحَد.')]),
('What time is it?','Hours, half past, one minute',6,[
 ('ʾaddēsh s-sāʿa?','what time is it?','q','Word for word, “how much is the hour?”.',dict(fo='كَمِ السَّاعَة؟',br='ʾaddēsh=how much|s-sāʿa=the hour')),
 ('s-sāʿa waḥde','one o\'clock','m','“The hour one”. Swap in any number.',dict(fo='السَّاعَة الْوَاحِدَة',br='s-sāʿa=the hour|waḥde=one')),
 ('s-sāʿa tlāte','three o\'clock','m','The same numbers you already know.',dict(fo='السَّاعَة الثَّالِثَة',fon='Formal Arabic says “the third hour”.',br='s-sāʿa=the hour|tlāte=three')),
 ('w nuṣṣ','and a half, half past','m','Goes after the hour.',dict(fo='وَالنِّصْف',br='w=and|nuṣṣ=half')),
 ('ḍ-ḍuhr','noon, at noon','m','Lunchtime too.',dict(fo='ظُهْر')),
 ('daʾīʾa','minute','m','Hold up a finger and say it.',dict(fo='دَقِيقَة'))],
 [('m:s-sāʿa tlāte|m:w nuṣṣ.','It\'s half past three.','السَّاعَة الثَّالِثَة وَالنِّصْف.'),('q:ʾaddēsh s-sāʿa،|n:law samaḥt?','What time is it, please?','كَمِ السَّاعَة، مِنْ فَضْلِك؟'),('m:daʾīʾa،|n:law samaḥt.','One minute, please.','دَقِيقَة، مِنْ فَضْلِك.')]),
('What you did','Yesterday I went, I ate, I saw',6,[
 ('riḥt','I went','b','The t on the end means “I did”.',dict(fo='ذَهَبْتُ')),
 ('akalt','I ate','b','Same ending.',dict(fo='أَكَلْتُ')),
 ('shribt','I drank','b','Same ending.',dict(fo='شَرِبْتُ')),
 ('shift','I saw','b','Same ending. It really does sound like “shift”.',dict(fo='رَأَيْتُ')),
 ('shtarēt','I bought','b','Same ending.',dict(fo='اِشْتَرَيْتُ')),
 ('mbāriḥ','yesterday','m','First or last in the sentence.',dict(fo='أَمْس'))],
 [('m:mbāriḥ|b:riḥt|m:ʿas-sūʾ.','Yesterday I went to the market.','أَمْس ذَهَبْتُ إِلَى السُّوق.'),('b:akalt|m:samak|y:w|m:rizz.','I ate fish and rice.','أَكَلْتُ السَّمَك وَالْأَرُزّ.'),('b:shift|m:l-madīne|m:mbāriḥ.','I saw the city yesterday.','رَأَيْتُ الْمَدِينَة أَمْس.')]),
('Keep a chat going','Really? Me too. Of course!',6,[
 ('ʿanjad?','really?','n','Shows you\'re listening. Without the question mark it\'s “seriously”.',dict(fo='حَقًّا؟')),
 ('akīd','of course, sure','n','A cheerful yes.',dict(fo='طَبْعًا')),
 ('kamān','also, too','y','Goes at the end: ana kamān is “me too”. Before a thing it\'s “another”.',dict(fo='أَيْضًا')),
 ('yimkin','maybe','y','Goes first.',dict(fo='رُبَّمَا')),
 ('yalla','let\'s go, come on','n','Also “hurry up”, “OK then” and “here we go”.',dict(fo='هَيَّا بِنَا')),
 ('mish mishkle','no problem','n','When someone says sorry, or something goes wrong.',dict(fo='لَا مُشْكِلَة',br='mish=not|mishkle=a problem'))],
 [('n:ʿanjad?|c:ana|y:kamān!','Really? Me too!','حَقًّا؟ أَنَا أَيْضًا!'),('y:yimkin|m:bukra.','Maybe tomorrow.','رُبَّمَا غَدًا.'),('n:akīd،|n:yalla!','Of course, let\'s go!','طَبْعًا، هَيَّا بِنَا!')]),
]

# Looked at by hand. OK: real, but too rare in these sources. SOUND: why we spell the sound differently from them.
OK={'sirvīs':'four Beirut guides say it “servees”','zarāfe':'giraffe, the same word as in the dictionaries',
 **dict.fromkeys('ḥdaʿsh tnaʿsh tlattaʿsh arbaʿtaʿsh khamstaʿsh sittaʿsh sabaʿtaʿsh tmantaʿsh tisaʿtaʿsh'.split(),'Wikivoyage\'s Lebanese phrasebook and lebanese-arabic.com both write them this way')}
_e='the sources write the small vowel that slips in between the last two consonants';_f='the sources have the form for the other person, or another word with the same letters';_s='Lebanon says i where its neighbours say u'
_d='the same word, spelled a little differently';_j='the source is from a place that says y for j';_a='the source leaves the vowel of “the” in, or has another version of the day'
SOUND={'ikhti':_s,'kart':_d,'samaḥt':_e,'eh':_d,'ismik':_f,'briṭānya':_d,'Joel':'a name','l-menyu':'from French','sikkar':_s,'khibz':_s,'laymūn':_d,'ṭaybe':_f,'līra':_d,'mīt':_f,'kbīre':_d,'dikkān':_s,'d-dikkān':_s,'taksi':_d,
 'bayrūt':_d,'ṭrāblos':_d,'fhimt':_e,'layle':'Lebanon keeps ay when a vowel follows','ʿayle':'Lebanon keeps ay when a vowel follows','l-ʿayle':'Lebanon keeps ay when a vowel follows','ḥajz':_j,'rfīʾak':_d,'ikht':_s,'btḥibb':_d,'mūsīʾa':_d,'l-mūsīʾa':_d,
 'jūʿān':_j,'jāhiz':_j,'bil-kart':_d,'t-talāta':_a,'l-arbaʿa':_a,'j-jimʿa':_j,'riḥt':_e,'akalt':_e,'shribt':_e,'shift':_e,'ʾuṭn':_e,**{k:v for k,v in OK.items() if k.endswith('ʿsh')}}
UNSURE={'l-menyu':'A borrowed word, so how it sounds changes from place to place.','sirvīs':'This one comes from Beirut travel guides, because people say it far more than they write it.',
 'farmashiyye':'Some people say the formal word instead. Both are understood.','bil-kart':'A borrowed word, and no source shows how common it is. Show your card as you say it.'}
