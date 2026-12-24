"""Oyunun kelime listesi: 20 ada x 10 kelime. Kelime, kısa Türkçesi, resim (emoji; 'svg' ise elle çizim)."""
ADALAR = [
 ('Hayvan Adası', 'cat', '#7CC36A', [
  ('cat','kedi','🐱'),('dog','köpek','🐶'),('fish','balık','🐟'),('horse','at','🐴'),('cow','inek','🐮'),
  ('sheep','koyun','🐑'),('rabbit','tavşan','🐰'),('lion','aslan','🦁'),('bear','ayı','🐻'),('monkey','maymun','🐵')]),
 ('Renk Adası', 'red', '#F58AA5', [
  ('red','kırmızı','svg'),('blue','mavi','svg'),('green','yeşil','svg'),('yellow','sarı','svg'),('white','beyaz','svg'),
  ('black','siyah','svg'),('orange','turuncu','svg'),('pink','pembe','svg'),('big','büyük','svg'),('small','küçük','svg')]),
 ('Lezzet Adası', 'cake', '#F4A640', [
  ('apple','elma','🍎'),('banana','muz','🍌'),('milk','süt','🥛'),('egg','yumurta','🥚'),('cheese','peynir','🧀'),
  ('cake','pasta','🎂'),('juice','meyve suyu','🧃'),('bread','ekmek','🍞'),('meat','et','🥩'),('water','su','💧')]),
 ('Sayı Adası', 'three', '#5FB3E6', [
  ('one','bir','svg'),('two','iki','svg'),('three','üç','svg'),('four','dört','svg'),('five','beş','svg'),
  ('six','altı','svg'),('seven','yedi','svg'),('eight','sekiz','svg'),('nine','dokuz','svg'),('ten','on','svg')]),
 ('Vücut Adası', 'eye', '#E99C7A', [
  ('eye','göz','👁️'),('ear','kulak','👂'),('nose','burun','👃'),('mouth','ağız','👄'),('hair','saç','💇‍♀️'),
  ('leg','bacak','🦵'),('head','baş','👤'),('face','yüz','🙂'),('hand','el','✋'),('foot','ayak','🦶')]),
 ('Aile Adası', 'baby', '#B79AE8', [
  ('mother','anne','👩‍🍼'),('father','baba','👨‍🍼'),('sister','kız kardeş','👭'),('brother','erkek kardeş','👬'),('baby','bebek','👶'),
  ('boy','erkek çocuk','👦'),('girl','kız çocuk','👧'),('man','adam','👨'),('woman','kadın','👩'),('friend','arkadaş','🧑‍🤝‍🧑')]),
 ('Doğa Adası', 'tree', '#58BFA0', [
  ('sun','güneş','🌞'),('moon','ay (gökteki)','🌙'),('star','yıldız','⭐'),('tree','ağaç','🌳'),('flower','çiçek','🌸'),
  ('bird','kuş','🐦'),('rain','yağmur','🌧️'),('snow','kar','❄️'),('hot','sıcak','🥵'),('cold','soğuk','🥶')]),
 ('Ev Adası', 'house', '#E8B65A', [
  ('house','ev','🏠'),('door','kapı','🚪'),('window','pencere','🪟'),('chair','sandalye','🪑'),('table','masa','svg'),
  ('bed','yatak','🛏️'),('key','anahtar','🔑'),('phone','telefon','📱'),('light','ışık','💡'),('picture','resim','🖼️')]),
 ('Okul Adası', 'pencil', '#EF7F6B', [
  ('school','okul','🏫'),('teacher','öğretmen','👩‍🏫'),('student','öğrenci','👩‍🎓'),('pencil','kurşun kalem','✏️'),('book','kitap','📕'),
  ('bag','çanta','🎒'),('paper','kâğıt','📄'),('ball','top','⚽'),('toy','oyuncak','🧸'),('game','oyun','🎮')]),
 ('Hareket Adası', 'jump', '#6CC2C9', [
  ('jump','zıplamak','🦘'),('sing','şarkı söylemek','🎤'),('dance','dans etmek','💃'),('swim','yüzmek','🏊'),('draw','çizmek','🎨'),
  ('fly','uçmak','✈️'),('run','koşmak','🏃'),('walk','yürümek','🚶'),('sleep','uyumak','😴'),('eat','yemek yemek','😋')]),
 ('Selam Adası', 'hello', '#F2C14B', [
  ('hello','selam, merhaba','🙋'),('bye','hoşça kal','👋'),('yes','evet','✅'),('no','hayır','❌'),('please','lütfen','🙏'),
  ('sorry','üzgünüm','🙇'),('happy','mutlu','😄'),('tired','yorgun','🥱'),('hungry','aç (karnı)','🤤'),('love','sevmek','❤️')]),
 ('Yolculuk Adası', 'passport', '#6F9CE8', [
  ('car','araba','🚗'),('bus','otobüs','🚌'),('train','tren','🚆'),('taxi','taksi','🚕'),('airport','havalimanı','🛫'),
  ('ticket','bilet','🎫'),('passport','pasaport','🛂'),('hotel','otel','🏨'),('road','yol','🛣️'),('city','şehir','🏙️')]),
 ('Kafe Adası', 'coffee', '#C99067', [
  ('coffee','kahve','☕'),('tea','çay','🍵'),('food','yiyecek','🍲'),('breakfast','kahvaltı','🍳'),('lunch','öğle yemeği','🥪'),
  ('dinner','akşam yemeği','🍝'),('chicken','tavuk','🍗'),('menu','menü','📋'),('restaurant','restoran','🍽️'),('drink','içmek, içecek','🥤')]),
 ('Çarşı Adası', 'money', '#7FC77B', [
  ('money','para','💵'),('card','kart','💳'),('bank','banka','🏦'),('store','mağaza','🏪'),('price','fiyat','🏷️'),
  ('cheap','ucuz','🪙'),('expensive','pahalı','💎'),('buy','satın almak','🛒'),('open','açık, açmak','🔓'),('close','kapatmak','🔒')]),
 ('Acil Yardım Adası', 'ambulance', '#F0808A', [
  ('doctor','doktor','🧑‍⚕️'),('hospital','hastane','🏥'),('police','polis','👮'),('medicine','ilaç','💊'),('ambulance','ambulans','🚑'),
  ('help','yardım','🆘'),('pain','ağrı','🤕'),('fever','ateş (hastalık)','🤒'),('sick','hasta','🤢'),('pharmacy','eczane','⚕️')]),
 ('Zaman Adası', 'hour', '#9BA6E8', [
  ('day','gün','🌞2'),('night','gece','🌃'),('morning','sabah','🌅'),('evening','akşam','🌆'),('today','bugün','📅'),
  ('tomorrow','yarın','⏩'),('yesterday','dün','⏪'),('hour','saat (60 dakika)','⏰'),('week','hafta','🗓️'),('month','ay (30 gün)','📆')]),
 ('Fiil Adası', 'write', '#63BE8D', [
  ('read','okumak','📖'),('write','yazmak','✍️'),('sit','oturmak','🧘'),('stand','ayakta durmak','🧍'),('listen','dinlemek','🎧'),
  ('look','bakmak','👀'),('play','oynamak','🎲'),('drive','araba sürmek','🚘'),('stop','durmak','🛑'),('wait','beklemek','⏳')]),
 ('Soru Adası', 'why', '#EF9A5B', [
  ('what','ne','❓'),('who','kim','🕵️'),('where','nerede','📍'),('when','ne zaman','🕒'),('why','neden','🤔'),
  ('how','nasıl','🔧'),('which','hangi','🔀'),('here','burada','👇'),('there','orada','👉'),('now','şimdi','⚡')]),
 ('Zıtlar Adası', 'good', '#D98AC9', [
  ('new','yeni','🎁'),('old','yaşlı, eski','👴'),('young','genç','🧒'),('good','iyi','👍'),('bad','kötü','👎'),
  ('easy','kolay','👌'),('hard','zor','🧗'),('long','uzun','🦒'),('full','dolu','🔋'),('safe','güvenli','🛡️')]),
 ('Sohbet Adası', 'speak', '#5DB7DB', [
  ('want','istemek','🤲'),('need','ihtiyacı olmak','🛟'),('like','beğenmek','🥰'),('know','bilmek','🧠'),('think','düşünmek','💭'),
  ('speak','konuşmak','🗣️'),('understand','anlamak','🤓'),('learn','öğrenmek','📚'),('give','vermek','💐'),('take','almak','🫳')]),
]
