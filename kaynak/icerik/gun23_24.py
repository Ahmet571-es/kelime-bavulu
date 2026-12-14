"""Gün 23–24 (sıra 331–360) içeriği — tek sohbet dalı, 14 Aralık 2026.

Biçim gun01_02.py … gun21_22.py ile aynı (tr, ac, cek, bic, kal, kar). SIRA: liste sırası korundu.
Boşluk sorularının yanlış seçenekleri yalnız Gün 1–22'den, aynı günde daha önce tanıtılan kelimelerden ya da kartın kendi biçimlerinden seçildi.
Daha önce kullanılmış kalıplar (Just water, please., Would you like some water?, Can I have some water?, More water, please., Still water,
please., Could you bring me some water?, I need a doctor., You should see a doctor., Are you guys ready?, Is my room ready yet?, Are you
ready to order?, My phone is dead., It's five dollars., It's a hundred dollars.) tekrar edilmedi.
Doğru cümle çıkaran seçeneklerden kaçınıldı: sayı kalıplarında (forty, nineteen) başka sayı yok, yalnız one / a (çoğul isimle yanlış:
"one dollars", "a years"); "Is that clear?" sorusunda cleared / clearing / easy yok; "Can you clear the table?" kendi biçimleriyle;
"Either one is fine." sorusunda Any / Each / Every yok; "I don't know either." sorusunda also yok, too var ("I don't know too" yanlıştır:
olumsuz cümlede either gelir — öğretilen nokta bu); "Happy birthday!" sorusunda Happiest yok (kartlarda yazılıyor); "I'm not happy with the
room." sorusunda happier / fine / okay yok; "What country are you from?" sorusunda place / world / state yok; "I spent too much money."
sorusunda spend yok (geniş zamanla doğru); "At least an hour." sorusunda most yok ("at most" doğru); "My phone died." sorusunda dies yok;
"Does anybody speak Turkish?" ve "I don't know anybody here." sorularında somebody / everybody / anything yok; "Do you have a baby seat?"
sorusunda child yok ("child seat" doğru); "One moment, please." sorusunda hour / second / minute yok; "I want to become a teacher."
sorusunda be yok; "Your table is ready." / "I'm not ready yet." sorularında set / sure yok; "I sometimes work from home." sorusunda
always / never / also yok; "That bag is mine." sorusunda yours yok; "He's a friend of mine." sorusunda me yok (konuşmada duyuluyor);
"Is this area safe?" sorusunda place / side yok; "Please call a doctor." ve "Is there a doctor here?" sorularında isim seçenek yok
(her isim doğru cümle kurar); "Which state are you from?" sorusunda country / area yok; "Do you have a room for tonight?" sorusunda
today / tomorrow yok; "We're a little early." sorusunda earlier / late yok; "Can I check in early?" sorusunda earlier / late / now yok.
Ses denetiminde 1 kalıp takıldı: "Is early check-in possible?" üç hızda da "Is early check impossible?" duyuldu (gerçekten iki türlü
anlaşılıyor) → "Can I check in early?"; yayınlanmamış 1436 numarası yeni kalıba verildi (audiomap.json).
İkinci okuma (ayrı geçiş, 60 kalıp ve 120 yanlış seçenek tek tek cümleye konarak): 3 düzeltme — "I don't know either." sorusunda both
çıkarıldı ("I don't know both." doğru bir cümle) → such; "What country are you from?" sorusunda countries çıkarıldı (birden çok kişiye
"What countries are you from?" doğru) → young; "Which state are you from?" sorusunda states aynı nedenle çıkarıldı → between.
Gün 1'deki I kartının biçimlerinden mine çıkarıldı (gun01_02.py): mine artık kendi kartının kelimesi; hiçbir eski soruda seçenek değildi.
kar: Türkçesi eski bir kelimeyle çok yakın olanlar (either ↔ too / also "de, da" ve both "ikisi"; myself ↔ yourself / own "kendi";
anybody ↔ somebody / someone "biri"; become ↔ be / happen "olmak"; ready ↔ set "hazır"; figure ↔ understand "anlamak" ve number
"rakam, sayı"; area ↔ place "yer"; state ↔ country "devlet, ülke"; tonight ↔ night "gece"; face ↔ hundred "yüz").
Tur denetimi (bir tur = sıradaki 3 kelime): aynı turda kar çifti ya da aynı okunuşlu iki kelime yok.
"""

SIRA = {
    23: ['clear', 'water', 'either', 'happy', 'country', 'spend', 'least', 'drink', 'die', 'myself', 'story', 'anybody', 'baby', 'report', 'moment'],
    24: ['become', 'ready', 'sometimes', 'learn', 'mine', 'forty', 'figure', 'area', 'doctor', 'state', 'tonight', 'nineteen', 'face', 'early', 'round'],
}

K = {
    # ---------------- Gün 23 ----------------
    'clear': dict(tr='net, anlaşılır / berrak', ac="Is that clear? = Anlaşıldı mı? · It's not clear = Net değil, anlaşılmıyor · clear water = berrak su · The road is clear = Yol açık. Fiil olarak \"temizlemek, boşaltmak\": clear the table = masayı toplamak.",
                  cek='clearer · clears · cleared', bic='clearer clearest clears cleared clearing',
                  kal=[('Is that [clear]?', 'Anlaşıldı mı?', ['clears', 'since']),
                       ('Can you [clear] the table?', 'Masayı toplar mısınız?', ['clears', 'cleared'])]),
    'water': dict(tr='su', ac="a glass of water = bir bardak su · a bottle of water = bir şişe su · tap water = musluk suyu · sparkling water = maden suyu · hot water = sıcak su. Amerikan okunuşunda t yumuşar, d'ye yaklaşır: \"uodır\".",
                  cek='waters (sular; sulamak)', bic='waters watered watering',
                  kal=[('A glass of [water], please.', 'Bir bardak su, lütfen.', ['waters', 'watered']),
                       ("There's no hot [water].", 'Sıcak su yok. (otelde)', ['waters', 'watering'])]),
    'either': dict(tr='ikisinden biri / de, da (olumsuz)', ac="Olumsuz cümleye katılırken too yerine either gelir: I don't know either = Ben de bilmiyorum (olumluda: Me too). either one = ikisinden biri, hangisi olursa · either … or … = ya … ya …: either today or tomorrow = ya bugün ya yarın.",
                   kar=['too', 'also', 'both'],
                   kal=[("I don't know [either].", 'Ben de bilmiyorum.', ['too', 'such']),
                        ('[Either] one is fine.', 'Hangisi olsa olur.', ['Both', 'Such'])]),
    'happy': dict(tr='mutlu / memnun', ac="Happy birthday! = Doğum günün kutlu olsun! · Happy New Year! = Mutlu yıllar! · I'm happy to help = Memnuniyetle yardım ederim · happy with … = …-den memnun: I'm happy with it = Memnunum.",
                  cek='happier · happiest', bic='happier happiest',
                  kal=[('[Happy] birthday!', 'Doğum günün kutlu olsun!', ['Happier', 'Able']),
                       ("I'm not [happy] with the room.", 'Odadan memnun değilim.', ['true', 'able'])]),
    'country': dict(tr='ülke', ac="What country are you from? = Hangi ülkedensiniz? · in this country = bu ülkede · country code = ülke kodu (telefonda) · Çoğulu countries. the country \"şehir dışı, kırsal\" anlamına da gelir.",
                    cek='countries', bic='countries',
                    kal=[('What [country] are you from?', 'Hangi ülkedensiniz?', ['person', 'young']),
                         ("It's a beautiful [country].", 'Çok güzel bir ülke.', ['countries', 'between'])]),
    'spend': dict(tr='harcamak / (zaman) geçirmek', ac="spend money = para harcamak · spend time = zaman geçirmek: We spent a week there = Orada bir hafta geçirdik. Geçmişi spent. Neye harcandığı on ile söylenir: spend money on food = yemeğe para harcamak.",
                  cek='spends · spent (harcadı) · spending', bic='spends spent spending',
                  kal=[('How much do you want to [spend]?', 'Ne kadar harcamak istiyorsunuz?', ['spends', 'spent']),
                       ('I [spent] too much money.', 'Çok fazla para harcadım.', ['spends', 'spending'])]),
    'least': dict(tr='en az', ac="at least = en az, en azından: at least two hours = en az iki saat · At least it's not raining = En azından yağmur yağmıyor · the least = en azı. Karşıtı most (en çok). last (son) ile karıştırma: least \"liist\", last \"lest\".",
                  kal=[('At [least] an hour.', 'En az bir saat.', ['last', 'few']),
                       ("That's the [least] I can do.", 'Ne demek, lafı olmaz. (elimden gelenin en azı)', ['much', 'few'])]),
    'drink': dict(tr='içmek / içecek', ac="Something to drink? = İçecek bir şey? · a drink = bir içecek; çoğu zaman alkollü içki: Let's have a drink = Bir şeyler içelim · drinking water = içme suyu. Geçmişi drank: I drank too much = Çok içtim.",
                  cek='drinks · drank (içti) · drinking', bic='drinks drank drunk drinking',
                  kal=[('Something to [drink]?', 'İçecek bir şey ister misiniz?', ['drinks', 'drank']),
                       ("I don't [drink] alcohol.", 'Alkol kullanmıyorum.', ['drinks', 'drank'])]),
    'die': dict(tr='ölmek', ac="Geçmişi died: He died last year = Geçen yıl öldü. -ing hali dying. Telefon ve pil için de söylenir: My phone died = Telefonumun şarjı bitti. Abartı olarak: I'm dying for a coffee = Canım çok kahve çekti. \"day\" diye okunur; day (gün) ise \"dey\".",
                cek='dies · died (öldü) · dying', bic='dies died dying',
                kal=[('My phone [died].', 'Telefonumun şarjı bitti.', ['dying', 'die']),
                     ("I'm [dying] for a coffee.", 'Canım çok kahve çekti.', ['die', 'died'])]),
    'myself': dict(tr='kendim, kendimi', ac="by myself = tek başıma, kendi başıma: I'm traveling by myself = Tek başıma seyahat ediyorum · I'll do it myself = Kendim yaparım · I hurt myself = Bir yerimi incittim. Vurgu sonda: \"maySELF\".",
                   kar=['yourself', 'own'],
                   kal=[("I'm here by [myself].", 'Burada tek başımayım.', ['yourself', 'me']),
                        ("I'll do it [myself].", 'Kendim yaparım.', ['yourself', 'my'])]),
    'story': dict(tr='hikâye', ac="It's a long story = Uzun hikâye · a true story = gerçek bir hikâye · tell a story = hikâye anlatmak · Çoğulu stories. Amerika'da bina katı için de denir: a two-story house = iki katlı ev.",
                  cek='stories', bic='stories',
                  kal=[("It's a long [story].", 'Uzun hikâye.', ['stories', 'person']),
                       ('Is that a true [story]?', 'Bu gerçek bir hikâye mi?', ['stories', 'door'])]),
    'anybody': dict(tr='herhangi biri / kimse', ac="Soruda ve olumsuz cümlede kullanılır: Is anybody there? = Kimse var mı? · I don't know anybody = Kimseyi tanımıyorum. anyone ile aynı anlamdadır. Olumlu cümlede somebody (birisi) gelir.",
                    kar=['somebody', 'someone'],
                    kal=[('Does [anybody] speak Turkish?', 'Türkçe bilen var mı?', ['any', 'every']),
                         ("I don't know [anybody] here.", 'Burada kimseyi tanımıyorum.', ['every', 'such'])]),
    'baby': dict(tr='bebek', ac="have a baby = bebek sahibi olmak, doğum yapmak · baby seat = bebek koltuğu · baby food = bebek maması · Çoğulu babies. Sevgiliye hitap olarak da söylenir.",
                 cek='babies', bic='babies',
                 kal=[('We have a [baby] with us.', 'Yanımızda bebek var.', ['babies', 'young']),
                      ('Do you have a [baby] seat?', 'Bebek koltuğunuz var mı?', ['babies', 'person'])]),
    'report': dict(tr='rapor / bildirmek', ac="report a theft = hırsızlığı bildirmek · police report = polis tutanağı (sigorta için istenir) · weather report = hava raporu · report to the front desk = resepsiyona başvurmak. Vurgu ikinci hecede: \"riPORT\".",
                   cek='reports · reported · reporting', bic='reports reported reporting',
                   kal=[('I want to [report] a theft.', 'Bir hırsızlığı bildirmek istiyorum.', ['reports', 'reported']),
                        ('I need a police [report].', 'Polis tutanağına ihtiyacım var.', ['reported', 'reporting'])]),
    'moment': dict(tr='an / kısa süre', ac="One moment, please = Bir saniye, lütfen · Just a moment = Bir dakika · at the moment = şu anda · in a moment = birazdan · for a moment = bir an için.",
                   cek='moments', bic='moments',
                   kal=[('One [moment], please.', 'Bir saniye, lütfen.', ['moments', 'ago']),
                        ("He's not here at the [moment].", 'Şu anda burada değil.', ['moments', 'ago'])]),

    # ---------------- Gün 24 ----------------
    'become': dict(tr='(bir şey) olmak, haline gelmek', ac="Zamanla değişmeyi anlatır: become a doctor = doktor olmak · It became a problem = Sorun haline geldi. Geçmişi became. Konuşmada sıfatla çoğu zaman get söylenir: get cold = soğumak, get better = iyileşmek.",
                   cek='becomes · became (oldu) · becoming', bic='becomes became becoming', kar=['be', 'happen'],
                   kal=[('I want to [become] a teacher.', 'Öğretmen olmak istiyorum.', ['becomes', 'became']),
                        ('It [became] a big problem.', 'Büyük bir sorun haline geldi.', ['become', 'becoming'])]),
    'ready': dict(tr='hazır', ac="Are you ready? = Hazır mısın? · ready to go = gitmeye hazır · get ready = hazırlanmak: I'm getting ready = Hazırlanıyorum · Your order is ready = Siparişiniz hazır.",
                  kar=['set'],
                  kal=[("I'm not [ready] yet.", 'Henüz hazır değilim.', ['already', 'readies']),
                       ('Your table is [ready].', 'Masanız hazır.', ['already', 'readies'])]),
    'sometimes': dict(tr='bazen', ac="Cümlenin başına, sonuna ya da fiilin önüne gelir: Sometimes I walk = Bazen yürürüm. s'siz sometime \"bir ara\" demektir: See you sometime = Bir ara görüşürüz.",
                      kal=[('I [sometimes] work from home.', 'Bazen evden çalışırım.', ['some', 'times']),
                           ("[Sometimes] it's very crowded.", 'Bazen çok kalabalık oluyor.', ['Some', 'Times'])]),
    'learn': dict(tr='öğrenmek', ac="I'm learning English = İngilizce öğreniyorum · learn to drive = araba kullanmayı öğrenmek · learn about … = … hakkında bilgi edinmek. Geçmişi learned. Öğretmek ise teach.",
                  cek='learns · learned · learning', bic='learns learned learning',
                  kal=[("I'm [learning] English.", 'İngilizce öğreniyorum.', ['learn', 'learned']),
                       ('Where did you [learn] English?', 'İngilizceyi nerede öğrendin?', ['learns', 'learned'])]),
    'mine': dict(tr='benimki, benim', ac="Arkasından isim gelmez: It's mine = Benim, benimki · That's mine = O benim · a friend of mine = bir arkadaşım. İsimle birlikte my söylenir: my bag = benim çantam.",
                 kal=[('That bag is [mine].', 'O çanta benim.', ['my', 'me']),
                      ("He's a friend of [mine].", 'O benim bir arkadaşım.', ['my', 'I'])]),
    'forty': dict(tr='kırk', ac="Yazımına dikkat: four ama forty (u yok). forty-five = kırk beş · fortieth = kırkıncı. Vurgu başta: \"FORdi\". fourteen (on dört) ile karıştırma: onda vurgu sonda (for-TİİN).",
                  cek='fortieth (kırkıncı)', bic='forties fortieth',
                  kal=[("It's [forty] dollars.", 'Kırk dolar.', ['one', 'a']),
                       ("I'm [forty] years old.", 'Kırk yaşındayım.', ['one', 'a'])]),
    'figure': dict(tr='çözmek, anlamak (figure out) / rakam', ac="figure out = çözmek, bir yolunu bulmak: I can't figure it out = Çözemiyorum · I figured = Tahmin etmiştim · figures = rakamlar · Go figure! = Gel de anla!",
                   cek='figures · figured · figuring', bic='figures figured figuring', kar=['understand', 'number'],
                   kal=[("I can't [figure] it out.", 'Bunu çözemiyorum.', ['figures', 'figured']),
                        ("I'll [figure] something out.", 'Bir yolunu bulurum.', ['figures', 'figured'])]),
    'area': dict(tr='bölge, alan', ac="in this area = bu bölgede · area code = alan kodu (telefonda) · smoking area = sigara içme alanı · parking area = park alanı · Çoğulu areas.",
                 cek='areas', bic='areas', kar=['place'],
                 kal=[('Is this [area] safe?', 'Bu bölge güvenli mi?', ['areas', 'between']),
                      ('Is there a smoking [area]?', 'Sigara içme alanı var mı?', ['areas', 'under'])]),
    'doctor': dict(tr='doktor', ac="see a doctor = doktora görünmek · go to the doctor = doktora gitmek · call a doctor = doktor çağırmak. Hitapta ve yazıda Dr. diye kısalır. İlk hece vurgulu: \"DAKtır\".",
                   cek='doctors', bic='doctors',
                   kal=[('Is there a [doctor] here?', 'Burada doktor var mı?', ['doctors', 'young']),
                        ('Please call a [doctor].', 'Lütfen bir doktor çağırın.', ['doctors', 'young'])]),
    'state': dict(tr='eyalet / devlet', ac="Amerika 50 eyaletten oluşur: the United States = Amerika Birleşik Devletleri · Which state are you from? = Hangi eyalettensiniz? · state law = eyalet yasası. \"Durum\" anlamı da var: in a bad state = kötü durumda.",
                  cek='states', bic='states stated stating', kar=['country'],
                  kal=[('Which [state] are you from?', 'Hangi eyalettensiniz?', ['young', 'between']),
                       ("I'm going to the United [States].", "Amerika'ya gidiyorum.", ['State', 'Countries'])]),
    'tonight': dict(tr='bu gece, bu akşam', ac="Hem bu akşam hem bu gece için söylenir: See you tonight = Bu akşam görüşürüz · tonight at eight = bu akşam sekizde. \"this night\" denmez.",
                    kar=['night'],
                    kal=[('Do you have a room for [tonight]?', 'Bu gece için odanız var mı?', ['night', 'ago']),
                         ('What are you doing [tonight]?', 'Bu akşam ne yapıyorsun?', ['night', 'ago'])]),
    'nineteen': dict(tr='on dokuz', ac="Tek başına söylenirken vurgu sonda: \"nayn-TİİN\". ninety (doksan) ile karıştırma: onda vurgu başta (NAYNdi). Fiyat ve saat dinlerken en çok karışan çiftlerden. nineteenth = on dokuzuncu.",
                     cek='nineteenth (on dokuzuncu)', bic='nineteenth nineteenths',
                     kal=[("It's [nineteen] dollars each.", 'Tanesi on dokuz dolar.', ['one', 'a']),
                          ("She's [nineteen] years old.", 'On dokuz yaşında.', ['one', 'a'])]),
    'face': dict(tr='yüz (surat)', ac="wash your face = yüzünü yıkamak · face to face = yüz yüze · face mask = yüz maskesi. Fiil olarak \"yüzleşmek\": Let's face it = Kabul edelim, gerçek bu.",
                 cek='faces · faced', bic='faces faced facing', kar=['hundred'],
                 kal=[("Let's [face] it.", 'Kabul edelim, gerçek bu.', ['faces', 'faced']),
                      ('Do I need a [face] mask?', 'Maske takmam gerekiyor mu?', ['faces', 'faced'])]),
    'early': dict(tr='erken', ac="early in the morning = sabah erkenden · We're early = Erken geldik · early check-in = erken giriş (otelde) · earlier = daha erken, daha önce: an earlier flight = daha erken bir uçuş. Karşıtı late.",
                  cek='earlier · earliest', bic='earlier earliest',
                  kal=[("We're a little [early].", 'Biraz erken geldik.', ['earliest', 'ago']),
                       ('Can I check in [early]?', 'Erken giriş yapabilir miyim? (otelde)', ['earliest', 'ago'])]),
    'round': dict(tr='yuvarlak / tur', ac="round trip = gidiş-dönüş: a round-trip ticket = gidiş-dönüş bileti · a round table = yuvarlak masa · This round is on me = Bu tur benden (içki ısmarlarken) · all year round = bütün yıl boyunca.",
                  cek='rounds', bic='rounds rounded rounding',
                  kal=[('A [round]-trip ticket, please.', 'Gidiş-dönüş bileti, lütfen.', ['rounds', 'around']),
                       ('This [round] is on me.', 'Bu tur benden.', ['rounds', 'around'])]),
}

# Okunuşu düzeltilerek üretilecek kayıtlar (ses motoru yanlış okuyor). Anahtar: kalıbın tam metni ya da "w:<kelime>".
# nineteen: ses motoru tek başına ilk heceyi vurguluyor (nˈaɪntiːn; ninety ile karışır); öğretilen okunuş /ˌnaɪnˈtiːn/ (okunus.json işareti).
# Kalıplarda (nineteen dollars, nineteen years) vurgu doğal olarak başa kayar; orada düzeltme yok.
# "We're a little early.": tıslama taramasında şüpheli çıktı (tislama.py 0,71; sonda "i"den sonra tıslama). Gün 15–16'daki "We open at
# nine." gibi sondaki nokta çıkarılarak yeniden üretildi.
PHON = {
    'w:nineteen': [('nˈaɪntiːn', 'nˌaɪntˈiːn')],
    "We're a little early.": [('ˈɜːli.', 'ˈɜːli')],
}
