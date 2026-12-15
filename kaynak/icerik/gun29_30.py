"""Gün 29–30 (sıra 421–450) içeriği — tek sohbet dalı, 15 Aralık 2026. 450 kelimenin son 30'u.

Biçim gun01_02.py … gun27_28.py ile aynı (tr, ac, cek, bic, kal, kar). SIRA: liste sırası korundu.
Boşluk sorularının yanlış seçenekleri yalnız Gün 1–28'den, aynı günde daha önce tanıtılan kelimelerden ya da kartın kendi biçimlerinden seçildi.
Daha önce kullanılmış kalıplar (Pull over here, please., I didn't sleep last night., We're a married couple., How much does it cost?,
Cash or card?, Can I pay by card?, There's an issue with my card., dolarlı fiyat kalıpları: It's five / fifty / forty / twelve / ninety …
dollars.) tekrar edilmedi.
Doğru cümle çıkaran seçeneklerden kaçınıldı: isim boşluklarında başka isim yok (her isim doğru cümle kurar); "It's cold outside."
sorusunda out yok ("It's cold out." doğru); "Is everyone here?" ve "Hello, everyone!" sorularında everybody / anybody yok; "Thank you
for your concern." sorusunda concerns yok; "I wish I could." sorusunda wished yok; "It costs too much." sorusunda cost yok (geçmiş
zamanla doğru); "It takes less than an hour." sorusunda more yok; "Absolutely not." ve "You're absolutely right." sorularında
Certainly / exactly / quite yok; "I grew up in Turkey." ve "Kids grow up so fast." sorularında öteki zaman yok; sayı kalıplarında
(eighty) başka sayı yok, yalnız one / a; "I'm six feet tall" kalıbı yazılmadı ("six foot tall" da söylenir).
dear: kişi adı kullanılmadığı için mektup başı kalıbı "Dear Sir or Madam," oldu.
İkinci okuma (ayrı geçiş, 60 kalıp ve 120 yanlış seçenek tek tek cümleye konarak): 2 düzeltme — "What type of room do you want?"
sorusunda types çıkarıldı ("What types of room" doğru sayılabilir) → typing; "I agree to the terms." sorusunda term çıkarıldı → along.
kar: Türkçesi eski bir kelimeyle çok yakın olanlar (everyone ↔ everybody / all "herkes, hepsi"; sign ↔ point "işaret"; fun ↔ funny;
outside ↔ out "dışarı"; rest ↔ break "mola"; cover ↔ close "kapatmak"; concern ↔ worry "endişe", interest "ilgi", care; obviously ↔
certainly / clear; type ↔ kind / sort "tür", write "yazmak"; road ↔ way "yol"; wish ↔ hope / want; less ↔ least "az"; cost ↔ hold / keep
"tutmak", pay; absolutely ↔ certainly / exactly / sure / course "kesinlikle, tabii"; card ↔ pass "kart").
Tur denetimi (bir tur = sıradaki 3 kelime): aynı turda kar çifti ya da aynı okunuşlu iki kelime yok.
"""

SIRA = {
    29: ['pull', 'dear', 'everyone', 'bed', 'sign', 'fun', 'marry', 'dollar', 'outside', 'sleep', 'rest', 'teach', 'cover', 'concern', 'obviously'],
    30: ['hit', 'type', 'road', 'wish', 'term', 'eighty', 'less', 'cost', 'foot', 'absolutely', 'grow', 'level', 'brother', 'win', 'card'],
}

K = {
    # ---------------- Gün 29 ----------------
    'pull': dict(tr='çekmek', ac="Kapılarda PULL = ÇEKİNİZ, PUSH = İTİNİZ yazar. pull over = aracı kenara çekmek · pull out = çekip çıkarmak · pull a muscle = kası incitmek · pull up = (araçla) yanaşmak.",
                 cek='pulls · pulled · pulling', bic='pulls pulled pulling',
                 kal=[('Do I push or [pull]?', 'İteyim mi, çekeyim mi?', ['pulls', 'pulled']),
                      ('I [pulled] a muscle.', 'Kasımı incittim.', ['pulls', 'pulling'])]),
    'dear': dict(tr='sayın, sevgili (hitapta)', ac="Mektup ve e-posta başında: Dear … = Sayın … / Sevgili … · Oh dear! = Eyvah!, Vah vah! (şaşırma, üzülme). Yaşlılar hitapta söyler: Thank you, dear = Sağ ol canım.",
                 kal=[("Oh [dear], I'm so sorry.", 'Eyvah, çok özür dilerim.', ['dears', 'pull']),
                      ('[Dear] Sir or Madam,', 'Sayın Yetkili, (mektup ve e-posta başı)', ['Dears', 'Pull'])]),
    'everyone': dict(tr='herkes, hepiniz', ac="everybody ile aynı anlamda; biraz daha resmî. Fiil tekil gelir: Everyone is here = Herkes burada. Hello, everyone! = Herkese merhaba! · everyone else = diğer herkes.",
                     kar=['everybody', 'all'],
                     kal=[('Hello, [everyone]!', 'Herkese merhaba!', ['every', 'such']),
                          ('Is [everyone] here?', 'Herkes burada mı?', ['every', 'such'])]),
    'bed': dict(tr='yatak', ac="go to bed = yatmaya gitmek · in bed = yatakta · make the bed = yatağı toplamak · a double bed = çift kişilik yatak · two beds = iki ayrı yatak · bed and breakfast = oda ve kahvaltı (pansiyon).",
                cek='beds', bic='beds bedded',
                kal=[("I'm going to [bed].", 'Yatmaya gidiyorum.', ['beds', 'dear']),
                     ('One room with two [beds], please.', 'İki yataklı bir oda, lütfen.', ['bed', 'bedded'])]),
    'sign': dict(tr='imzalamak / tabela, işaret', ac="sign here = burayı imzalayın · signature = imza. İsim olarak \"tabela, levha\": stop sign = dur levhası · exit sign = çıkış tabelası. sign in / sign up = giriş yapmak / kaydolmak. g okunmaz: \"sayn\".",
                 cek='signs · signed · signing', bic='signs signed signing', kar=['point'],
                 kal=[('Where do I [sign]?', 'Nereyi imzalıyorum?', ['signs', 'signed']),
                      ('What does that [sign] say?', 'O tabelada ne yazıyor?', ['signs', 'signed'])]),
    'fun': dict(tr='eğlence, eğlenceli', ac="Have fun! = İyi eğlenceler! · It was fun = Eğlenceliydi · for fun = eğlence olsun diye · make fun of … = …-le dalga geçmek. funny \"komik\" demektir; \"eğlenceli\" için fun söylenir.",
                kar=['funny'],
                kal=[('Have [fun]!', 'İyi eğlenceler!', ['funny', 'funnier']),
                     ('That was so much [fun].', 'Çok eğlenceliydi.', ['funny', 'funniest'])]),
    'marry': dict(tr='evlenmek', ac="be married = evli olmak: I'm married = Evliyim · get married = evlenmek: We got married in May = Mayısta evlendik · marry someone = biriyle evlenmek (with denmez). Bekâr = single.",
                  cek='marries · married · marrying', bic='marries married marrying',
                  kal=[('Are you [married]?', 'Evli misiniz?', ['marry', 'marries']),
                       ('Will you [marry] me?', 'Benimle evlenir misin?', ['marries', 'married'])]),
    'dollar': dict(tr='dolar', ac="Simgesi $; konuşmada buck da denir: ten bucks = on dolar. Sayıyla çoğul olur: five dollars; ama isimden önce tekil kalır: a five-dollar bill = beş dolarlık banknot. 1 dolar = 100 cent.",
                   cek='dollars', bic='dollars',
                   kal=[('Just a few [dollars].', 'Sadece birkaç dolar.', ['dollar', 'dear']),
                        ('Can you change a twenty-[dollar] bill?', 'Yirmi doları bozabilir misiniz?', ['dollars', 'dear'])]),
    'outside': dict(tr='dışarıda (açık havada) / dışında', ac="It's cold outside = Dışarısı soğuk · sit outside = dışarıda oturmak · wait outside = dışarıda beklemek · outside the hotel = otelin dışında. Karşıtı inside (içeride).",
                    kar=['out'],
                    kal=[("It's cold [outside].", 'Dışarısı soğuk.', ['outsides', 'against']),
                         ('Can we sit [outside]?', 'Dışarıda oturabilir miyiz?', ['outsides', 'against'])]),
    'sleep': dict(tr='uyumak / uyku', ac="sleep well = iyi uyumak · go to sleep = uykuya dalmak · Geçmişi slept: I slept well = İyi uyudum · sleepy = uykulu: I'm sleepy = Uykum var · Sleep tight! = İyi uykular!",
                  cek='sleeps · slept (uyudu) · sleeping', bic='sleeps slept sleeping',
                  kal=[("I can't [sleep].", 'Uyuyamıyorum.', ['sleeps', 'slept']),
                       ('Did you [sleep] well?', 'İyi uyudun mu?', ['sleeps', 'slept'])]),
    'rest': dict(tr='dinlenmek / kalan kısım (the rest)', ac="get some rest = biraz dinlenmek · rest area = dinlenme alanı (otoyolda) · restroom = tuvalet (Amerika'da kibar söyleyiş). the rest = geri kalan: the rest of the day = günün geri kalanı.",
                 cek='rests · rested · resting', bic='rests rested resting', kar=['break'],
                 kal=[('I need to [rest].', 'Dinlenmem lazım.', ['rests', 'rested']),
                      ('Where is the [rest] of the group?', 'Grubun geri kalanı nerede?', ['rests', 'rested'])]),
    'teach': dict(tr='öğretmek', ac="teach = öğretmek, ders vermek; learn = öğrenmek. Can you teach me? = Bana öğretir misin? · teacher = öğretmen · Geçmişi taught (\"tot\"): She taught me = Bana o öğretti.",
                  cek='teaches · taught (öğretti) · teaching', bic='teaches taught teaching',
                  kal=[('Can you [teach] me?', 'Bana öğretir misin?', ['teaches', 'taught']),
                       ('My wife [teaches] English.', 'Eşim İngilizce öğretiyor.', ['teach', 'teaching'])]),
    'cover': dict(tr='örtmek, kapsamak / kapak', ac="Cover your mouth = Ağzını kapat. Sigortada \"karşılamak\": Does it cover …? = …-i karşılıyor mu? · cover charge = giriş ücreti (bar, kulüp) · book cover = kitap kapağı.",
                  cek='covers · covered · covering', bic='covers covered covering', kar=['close'],
                  kal=[('Does my insurance [cover] this?', 'Sigortam bunu karşılıyor mu?', ['covers', 'covered']),
                       ('Is there a [cover] charge?', 'Giriş ücreti var mı? (barda, kulüpte)', ['covers', 'covering'])]),
    'concern': dict(tr='endişe, kaygı / ilgilendirmek', ac="Thank you for your concern = İlginiz için teşekkürler · be concerned about … = … için endişelenmek. It doesn't concern you = Seni ilgilendirmez. Resmî yazı başı: To whom it may concern = İlgili makama.",
                    cek='concerns · concerned', bic='concerns concerned concerning', kar=['worry', 'interest', 'care'],
                    kal=[('Thank you for your [concern].', 'İlginiz için teşekkürler.', ['concerned', 'concerning']),
                         ("I'm [concerned] about the weather.", 'Hava durumundan endişeliyim.', ['concern', 'concerns'])]),
    'obviously': dict(tr='belli ki, apaçık', ac="\"Belli ki, apaçık, tabii ki\" demektir: Obviously! = Tabii ki!, Belli! · It's obviously wrong = Yanlış olduğu apaçık. Vurgu başta: \"ABviısli\".",
                      kar=['certainly', 'clear'],
                      kal=[('[Obviously], I was wrong.', 'Belli ki yanılmışım.', ['Along', 'Against']),
                           ("It's [obviously] a mistake.", 'Bu apaçık bir hata.', ['along', 'against'])]),

    # ---------------- Gün 30 ----------------
    'hit': dict(tr='vurmak, çarpmak', ac="Geçmişi de hit: I hit my head = Kafamı çarptım · hit the brakes = frene basmak · hit traffic = trafiğe yakalanmak. İsim olarak \"çok tutulan şey\": a big hit = büyük başarı.",
                cek='hits · hit (vurdu) · hitting', bic='hits hitting',
                kal=[('I [hit] my head.', 'Kafamı çarptım.', ['hits', 'hitting']),
                     ('We [hit] traffic.', 'Trafiğe yakalandık.', ['hits', 'hitting'])]),
    'type': dict(tr='tip, tür / klavyeyle yazmak', ac="type of … = … türü: What type of food? = Ne tür yemek? · blood type = kan grubu. Fiil olarak \"klavyeyle yazmak\": type your name = adını yaz. He's not my type = Benim tipim değil.",
                 cek='types · typed · typing', bic='types typed typing', kar=['kind', 'sort', 'write'],
                 kal=[('What [type] of room do you want?', 'Ne tür bir oda istiyorsunuz?', ['typed', 'typing']),
                      ('[Type] your password here.', 'Şifrenizi buraya yazın.', ['Types', 'Typed'])]),
    'road': dict(tr='yol, karayolu', ac="Araçların gittiği yol: main road = ana yol · road sign = yol levhası · road trip = arabayla uzun yolculuk · on the road = yolda. Adreslerde Rd. diye kısalır. way ise \"yön, güzergâh\" demektir.",
                 cek='roads', bic='roads', kar=['way'],
                 kal=[('Is this the [road] to the airport?', 'Havalimanına giden yol bu mu?', ['roads', 'type']),
                      ('The [road] is closed.', 'Yol kapalı.', ['roads', 'hit'])]),
    'wish': dict(tr='dilemek, keşke (I wish) / dilek', ac="I wish … = Keşke …: I wish I could = Keşke yapabilsem · I wish you luck = Sana şans diliyorum · Make a wish! = Bir dilek tut! · Best wishes = En iyi dileklerimle (kart, e-posta sonu).",
                 cek='wishes · wished', bic='wishes wished wishing', kar=['hope', 'want'],
                 kal=[('I [wish] I could.', 'Keşke yapabilsem.', ['wishes', 'wishing']),
                      ('Best [wishes]!', 'En iyi dileklerimle!', ['wish', 'wished'])]),
    'term': dict(tr='terim, dönem / koşullar (terms)', ac="terms = koşullar, şartlar: terms and conditions = şartlar ve koşullar (her sözleşmede ve uygulamada). term = terim: a medical term = tıp terimi; okulda \"dönem\". long-term / short-term = uzun / kısa vadeli.",
                 cek='terms (koşullar)', bic='terms termed',
                 kal=[('I agree to the [terms].', 'Koşulları kabul ediyorum.', ['termed', 'along']),
                      ('What does this [term] mean?', 'Bu terim ne demek?', ['terms', 'termed'])]),
    'eighty': dict(tr='seksen', ac="eighteen (on sekiz) ile karıştırma: eighty'de vurgu başta (EYdi), eighteen'de sonda (ey-TİİN). eighty-five = seksen beş · eightieth = sekseninci. Amerikan okunuşunda t yumuşar.",
                   cek='eightieth (sekseninci)', bic='eighties eightieth',
                   kal=[("It's [eighty] dollars.", 'Seksen dolar.', ['one', 'a']),
                        ("He's [eighty] years old.", 'Seksen yaşında.', ['one', 'a'])]),
    'less': dict(tr='daha az', ac="Sayılamayanlarla: less sugar = daha az şeker · less than … = …-den az · more or less = aşağı yukarı. Sayılabilenlerle fewer denir: fewer people = daha az insan. Karşıtı more.",
                 kar=['least'],
                 kal=[('A little [less], please.', 'Biraz daha az, lütfen.', ['least', 'few']),
                      ('It takes [less] than an hour.', 'Bir saatten az sürer.', ['least', 'few'])]),
    'cost': dict(tr='mal olmak, (fiyatı) tutmak / ücret', ac="How much does it cost? = Ne kadar? · It costs ten dollars = On dolar tutuyor · Geçmişi de cost: It cost a lot = Çok tuttu. İsim olarak \"ücret, maliyet\": the cost of living = hayat pahalılığı.",
                 cek='costs · cost (tuttu)', bic='costs costing costed', kar=['hold', 'keep', 'pay'],
                 kal=[('It [costs] too much.', 'Çok pahalıya geliyor.', ['costing', 'costed']),
                      ("What's the total [cost]?", 'Toplam ücret ne kadar?', ['costs', 'costed'])]),
    'foot': dict(tr='ayak / fit (≈ 30 cm)', ac="Çoğulu feet: my feet = ayaklarım · on foot = yürüyerek. Amerika'da uzunluk ölçüsüdür: 1 foot ≈ 30 cm; boy söylerken: five feet ten = 5 fit 10 inç (≈ 1,78 m). Kısaltması ft.",
                 cek='feet (ayaklar; fit)', bic='feet foots',
                 kal=[('My [foot] hurts.', 'Ayağım ağrıyor.', ['feet', 'foots']),
                      ('I came on [foot].', 'Yürüyerek geldim.', ['feet', 'foots'])]),
    'absolutely': dict(tr='kesinlikle, tamamen', ac="Güçlü bir \"evet\": Absolutely! = Kesinlikle!, Tabii ki! · Absolutely not = Kesinlikle hayır · absolutely right = tamamen haklı · absolutely free = tamamen ücretsiz. Vurgu üçüncü hecede: \"ebsıLUUTli\".",
                       kar=['certainly', 'exactly', 'sure', 'course'],
                       kal=[('[Absolutely] not.', 'Kesinlikle hayır.', ['Along', 'Against']),
                            ("You're [absolutely] right.", 'Kesinlikle haklısınız.', ['along', 'against'])]),
    'grow': dict(tr='büyümek / yetiştirmek', ac="grow up = büyümek (insan): I grew up in … = …-de büyüdüm · Where did you grow up? = Nerede büyüdün? · grow vegetables = sebze yetiştirmek. Geçmişi grew. grown-up = yetişkin.",
                 cek='grows · grew (büyüdü) · growing', bic='grows grew grown growing',
                 kal=[('I [grew] up in Turkey.', "Türkiye'de büyüdüm.", ['grows', 'growing']),
                      ('Kids [grow] up so fast.', 'Çocuklar çok çabuk büyüyor.', ['grows', 'growing'])]),
    'level': dict(tr='seviye, düzey', ac="beginner level = başlangıç seviyesi · sea level = deniz seviyesi. Otoparkta ve alışveriş merkezinde \"kat\": level two = ikinci kat. Oyunlarda: next level = sonraki seviye.",
                  cek='levels', bic='levels leveled',
                  kal=[('Parking is on [level] two.', 'Otopark ikinci katta.', ['levels', 'leveled']),
                       ('My English is beginner [level].', 'İngilizcem başlangıç seviyesinde.', ['levels', 'leveled'])]),
    'brother': dict(tr='erkek kardeş', ac="older brother = ağabey · younger brother = küçük erkek kardeş · brothers and sisters = kardeşler. Kız kardeş sister. Arkadaşlar arasında hitap: bro.",
                    cek='brothers', bic='brothers',
                    kal=[('This is my [brother].', 'Bu benim erkek kardeşim.', ['brothers', 'happy']),
                         ('I have two [brothers].', 'İki erkek kardeşim var.', ['brother', 'happy'])]),
    'win': dict(tr='kazanmak (oyun, ödül)', ac="win a game = maçı, oyunu kazanmak · win a prize = ödül kazanmak · Geçmişi won (\"uan\"): We won! = Kazandık! · You win! = Sen kazandın, tamam! Çalışarak para kazanmak ise earn ya da make money.",
                cek='wins · won (kazandı) · winning', bic='wins winning',
                kal=[('Who is [winning]?', 'Kim kazanıyor?', ['win', 'wins']),
                     ('You [win]!', 'Sen kazandın!', ['wins', 'winning'])]),
    'card': dict(tr='kart', ac="credit card = kredi kartı · debit card = banka kartı · ID card = kimlik kartı · business card = kartvizit · birthday card = doğum günü kartı. Barda \"I was carded\" = Kimlik sordular.",
                 cek='cards', bic='cards carded', kar=['pass'],
                 kal=[('Do you take credit [cards]?', 'Kredi kartı geçiyor mu?', ['card', 'carded']),
                      ('My [card] was declined.', 'Kartım reddedildi.', ['cards', 'carded'])]),
}

PHON = {}
