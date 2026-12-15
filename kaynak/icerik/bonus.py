"""Bonus bölümlerin içeriği (15 Aralık 2026): Sayılar (11), Haftanın günleri (7), Aylar (12) — 30 kelime, veri/bonus.json sırasıyla.
Aynı gün eklenen 60 "günlük hayat" kelimesi önce beş bonus bölümdü; Mehmet'in isteğiyle ana seviyelere alındı: Seviye 31–34,
içerikleri gun31_34.py'de. Bonus olarak yalnız bu üç bölüm kaldı.

450 kelimenin dışındadır; build.py bu kelimeleri ana kelimelerden SONRA ekler (ses numaraları 1801'den başlar, eski numaralar değişmez).
Biçim gunAA_BB.py ile aynıdır (tr, ac, cek, bic, kal, kar); sözlüğün adı BK'dır, anahtar kelimenin yazımıdır (Monday, May, zero).
K ve SIRA boş durur: build.py bütün içerik dosyalarından ikisini de okur.

Boşluk seçeneklerinde bu dosyaya özel kural (ana kelimelerdeki kuraldan bilerek ayrılır):
  Ana kelimelerde yanlış seçenek boşluğa konunca doğru bir İngilizce cümle çıkmamalıdır. Gün, ay ve sayı adlarında bu mümkün değil
  ("See you on Monday / Tuesday" ikisi de doğru cümle) ve asıl öğretilecek şey de bu adları birbirinden ayırmaktır. Bu yüzden yanlış
  seçenekler AYNI BÖLÜMDEN başka bir gün / ay / sayıdır; tek doğru cevabı, soruda cümlenin hemen altında yazan Türkçe belirler
  ("Çarşamba görüşürüz!" → Wednesday). Sayılarda ilk seçenek, en çok karışan -teen / -ty eşidir (fifteen ↔ fifty).
  Motor, kişinin henüz görmediği kelimeye ait seçeneği atar ve ilk iki geçerli seçeneği kullanır; bu yüzden her kalıpta üç seçenek var
  ve en az ikisi aynı bölümde o kelimeden ÖNCE ya da aynı turda tanıtılan kelimelerdendir (bölüme ana seviyelerden önce başlayan kişide
  de soru çıkar). Seçeneklerde küçük harfli may (ana kelime) kullanılmaz; ay adı May büyük harfle ayrı bir karttır.

Ses: thirteen–eighteen tek başına söylenirken vurgu -teen'dedir; ses motoru ilk heceyi vurguluyor → 'w:<kelime>' PHON (nineteen örneği:
gun23_24.py). Cümle sonunda geçen -teen'li kalıplarda da vurgu -teen'e alınır (thirty / thirteen kulakta ayrılsın); addan önce
("fifteen minutes") İngilizcede vurgu zaten başa kayar, orada ses motorunun okuyuşu doğru.
"""

SIRA = {}
K = {}

BK = {
    # ---------------- Sayılar ----------------
    'zero': dict(tr='sıfır', ac='Telefon ve oda numarası söylerken 0 için çoğu zaman "oh" denir: five-oh-two = 502. Sayılan şey çoğul olur: zero degrees. Amerika\'da sıcaklık Fahrenhayt ile söylenir: zero degrees ≈ −18 °C. below zero = sıfırın altında.',
                 cek='zeros', bic='zeros',
                 kal=[("It's [zero] degrees outside.", 'Dışarısı sıfır derece.', ['eleven', 'thirteen', 'one']),
                      ('The number starts with [zero].', 'Numara sıfırla başlıyor.', ['eleven', 'thirteen', 'million'])]),
    'eleven': dict(tr='on bir', ac='ten = on, eleven = on bir, twelve = on iki. eleven o\'clock = saat on bir · eleventh = on birinci. Vurgu ortada: "iLEvın".',
                   cek='eleventh (on birinci)', bic='eleventh',
                   kal=[('Checkout is at [eleven].', 'Otelden çıkış saat on birde.', ['twelve', 'zero', 'thirteen']),
                        ('I have [eleven] dollars left.', 'On bir dolarım kaldı.', ['twelve', 'thirteen', 'zero'])]),
    'thirteen': dict(tr='on üç', ac='Tek başına söylenirken vurgu sonda: "tör-TİİN". thirty (otuz) ile karıştırma: onda vurgu başta (TÖRdi). Fiyat ve saat dinlerken en çok karışan çiftlerden. thirteenth = on üçüncü.',
                     cek='thirteenth (on üçüncü)', bic='thirteenth',
                     kal=[('My daughter is [thirteen].', 'Kızım on üç yaşında.', ['thirty', 'eleven', 'zero']),
                          ('Go to gate [thirteen].', 'On üç numaralı kapıya gidin.', ['thirty', 'eleven', 'zero'])]),
    'fourteen': dict(tr='on dört', ac='Vurgu sonda: "for-TİİN". forty (kırk) ile karıştırma: onda vurgu başta (FORdi). fourteenth = on dördüncü: the fourteenth floor = on dördüncü kat.',
                     cek='fourteenth (on dördüncü)', bic='fourteenth',
                     kal=[('The bus leaves in [fourteen] minutes.', 'Otobüs on dört dakika sonra kalkıyor.', ['forty', 'thirteen', 'eleven']),
                          ("I'm on the [fourteenth] floor.", 'On dördüncü kattayım.', ['fourteen', 'forty', 'thirteen'])]),
    'fifteen': dict(tr='on beş', ac='Vurgu sonda: "fif-TİİN". fifty (elli) ile karıştırma: onda vurgu başta. fifteen minutes = on beş dakika, çeyrek saat. fifteenth = on beşinci.',
                    cek='fifteenth (on beşinci)', bic='fifteenth',
                    kal=[("I'll be ready in [fifteen] minutes.", 'On beş dakikaya hazırım.', ['fifty', 'fourteen', 'thirteen']),
                         ("That's [fifteen] dollars, please.", 'On beş dolar, lütfen. (kasada)', ['fifty', 'fourteen', 'eleven'])]),
    'sixteen': dict(tr='on altı', ac='Vurgu sonda: "siks-TİİN". sixty (altmış) ile karıştırma: onda vurgu başta. Amerika\'da çoğu eyalette ehliyet yaşı 16\'dır. sixteenth = on altıncı.',
                    cek='sixteenth (on altıncı)', bic='sixteenth',
                    kal=[('My seat is [sixteen] A.', 'Koltuğum on altı A. (uçakta)', ['sixty', 'fifteen', 'fourteen']),
                         ('You must be [sixteen] to drive.', 'Araba kullanmak için on altı yaşında olmalısın.', ['sixty', 'fifteen', 'thirteen'])]),
    'seventeen': dict(tr='on yedi', ac='Vurgu sonda: "sevın-TİİN". seventy (yetmiş) ile karıştırma: onda vurgu başta. seventeenth = on yedinci.',
                      cek='seventeenth (on yedinci)', bic='seventeenth',
                      kal=[("It's [seventeen] dollars and fifty cents.", 'On yedi dolar elli sent.', ['seventy', 'sixteen', 'fifteen']),
                           ('The train leaves from platform [seventeen].', 'Tren on yedinci perondan kalkıyor.', ['seventy', 'sixteen', 'fourteen'])]),
    'eighteen': dict(tr='on sekiz', ac='Vurgu sonda: "ey-TİİN". eighty (seksen) ile karıştırma: onda vurgu başta (EYdi). Amerika\'da reşit olma yaşı 18, alkol alma yaşı 21\'dir. eighteenth = on sekizinci.',
                     cek='eighteenth (on sekizinci)', bic='eighteenth',
                     kal=[('You have to be [eighteen].', 'On sekiz yaşında olmanız gerekiyor.', ['eighty', 'seventeen', 'sixteen']),
                          ('My son is [eighteen] years old.', 'Oğlum on sekiz yaşında.', ['eighty', 'seventeen', 'sixteen'])]),
    'sixty': dict(tr='altmış', ac='Vurgu başta: "SİKSti". sixteen (on altı) ile karıştırma: onda vurgu sonda. sixty-five = altmış beş · sixtieth = altmışıncı. Yollarda hız mil ile yazar: 60 mil ≈ 97 km.',
                  cek='sixtieth (altmışıncı)', bic='sixtieth',
                  kal=[('The speed limit is [sixty].', 'Hız sınırı altmış. (mil; yaklaşık 97 km)', ['sixteen', 'seventeen', 'eighteen']),
                       ("It's [sixty] dollars a night.", 'Gecesi altmış dolar.', ['sixteen', 'seventeen', 'eighteen'])]),
    'seventy': dict(tr='yetmiş', ac='Vurgu başta: "SEvınti". seventeen (on yedi) ile karıştırma: onda vurgu sonda. seventy-five = yetmiş beş · seventieth = yetmişinci. Hava durumunda seventy degrees ≈ 21 °C (Fahrenhayt).',
                    cek='seventieth (yetmişinci)', bic='seventieth',
                    kal=[("It's [seventy] degrees today.", 'Bugün hava yetmiş derece. (Fahrenhayt; yaklaşık 21 °C)', ['seventeen', 'sixty', 'sixteen']),
                         ('My father is [seventy].', 'Babam yetmiş yaşında.', ['seventeen', 'sixty', 'eighteen'])]),
    'million': dict(tr='milyon', ac='a million = bir milyon · two million = iki milyon (millions olmaz) · millions of = milyonlarca. Thanks a million! = Çok teşekkürler! (deyim). "MİLyın" diye de duyarsın.',
                    cek='millions (milyonlarca)', bic='millions',
                    kal=[('Thanks a [million]!', 'Çok teşekkürler! (deyim)', ['millions', 'zero', 'sixty']),
                         ('It costs two [million] dollars.', 'İki milyon dolar tutuyor.', ['millions', 'zero', 'seventy'])]),

    # ---------------- Haftanın günleri ----------------
    'Monday': dict(tr='pazartesi', ac='Gün adları her zaman büyük harfle başlar ve önüne on gelir: on Monday = pazartesi günü · on Mondays = pazartesileri · next Monday = gelecek pazartesi. Kısaltması Mon.',
                   cek='Mondays (pazartesileri)', bic='Mondays',
                   kal=[('See you on [Monday]!', 'Pazartesi görüşürüz!', ['Tuesday', 'Wednesday', 'Sunday']),
                        ("We're closed on [Mondays].", 'Pazartesileri kapalıyız.', ['Tuesdays', 'Wednesdays', 'Sundays'])]),
    'Tuesday': dict(tr='salı', ac='on Tuesday = salı günü · Tuesday night = salı akşamı (araya on girmeden de söylenir). Thursday (perşembe) ile karıştırma: Tuesday "TUUZdey". Kısaltması Tue.',
                    cek='Tuesdays (salıları)', bic='Tuesdays',
                    kal=[('I arrive on [Tuesday].', 'Salı günü geliyorum.', ['Thursday', 'Monday', 'Wednesday']),
                         ('Are you free [Tuesday] night?', 'Salı akşamı boş musun?', ['Thursday', 'Monday', 'Wednesday'])]),
    'Wednesday': dict(tr='çarşamba', ac='Ortadaki d okunmaz: "UENZdey". on Wednesday = çarşamba günü · until Wednesday = çarşambaya kadar. Kısaltması Wed.',
                      cek='Wednesdays (çarşambaları)', bic='Wednesdays',
                      kal=[('The meeting is on [Wednesday].', 'Toplantı çarşamba günü.', ['Monday', 'Tuesday', 'Thursday']),
                           ("I'm here until [Wednesday].", 'Çarşambaya kadar buradayım.', ['Tuesday', 'Monday', 'Friday'])]),
    'Thursday': dict(tr='perşembe', ac='Baştaki th için dilin ucu dişlerin arasında: "TÖRZdey". Tuesday (salı) ile karıştırma. on Thursday = perşembe günü · next Thursday = gelecek perşembe. Kısaltması Thu.',
                     cek='Thursdays (perşembeleri)', bic='Thursdays',
                     kal=[('My flight is on [Thursday].', 'Uçuşum perşembe günü.', ['Tuesday', 'Wednesday', 'Friday']),
                          ('See you next [Thursday].', 'Gelecek perşembe görüşürüz.', ['Tuesday', 'Monday', 'Saturday'])]),
    'Friday': dict(tr='cuma', ac='on Friday = cuma günü · Friday night = cuma akşamı. Thank God it\'s Friday! = Şükür, cuma oldu! (hafta sonu geliyor; kısaca TGIF). Kısaltması Fri.',
                   cek='Fridays (cumaları)', bic='Fridays',
                   kal=[("Thank God it's [Friday]!", 'Şükür, cuma oldu!', ['Thursday', 'Monday', 'Sunday']),
                        ('I leave on [Friday] morning.', 'Cuma sabahı ayrılıyorum.', ['Thursday', 'Saturday', 'Tuesday'])]),
    'Saturday': dict(tr='cumartesi', ac='Saturday and Sunday = hafta sonu (the weekend). on Saturday = cumartesi günü · Saturday night = cumartesi akşamı. Amerikan okunuşunda t yumuşar: "SEdırdey". Kısaltması Sat.',
                     cek='Saturdays (cumartesileri)', bic='Saturdays',
                     kal=[('Are you open on [Saturday]?', 'Cumartesi günü açık mısınız?', ['Sunday', 'Friday', 'Thursday']),
                          ("Let's meet on [Saturday] night.", 'Cumartesi akşamı buluşalım.', ['Sunday', 'Friday', 'Monday'])]),
    'Sunday': dict(tr='pazar (gün)', ac='on Sunday = pazar günü · on Sundays = pazarları. Amerikan takvimlerinde hafta çoğu zaman Sunday ile başlar; birçok mağaza pazar günü daha erken kapanır. Kısaltması Sun.',
                   cek='Sundays (pazarları)', bic='Sundays',
                   kal=[("I don't work on [Sundays].", 'Pazarları çalışmıyorum.', ['Mondays', 'Saturdays', 'Fridays']),
                        ('See you [Sunday] morning.', 'Pazar sabahı görüşürüz.', ['Saturday', 'Monday', 'Friday'])]),

    # ---------------- Aylar ----------------
    'January': dict(tr='ocak', ac='Ay adları büyük harfle başlar ve önüne in gelir: in January = ocakta. Günle birlikte on: on January fifth = beş ocakta. Amerika\'da tarih ay / gün / yıl sırasıyla yazılır: 1/5 = 5 Ocak. Kısaltması Jan.',
                    kal=[('I was born in [January].', 'Ocakta doğdum.', ['February', 'March', 'June']),
                         ('The class starts in [January].', 'Kurs ocakta başlıyor.', ['February', 'March', 'July'])]),
    'February': dict(tr='şubat', ac='in February = şubatta. En kısa ay: 28 gün, dört yılda bir 29. Valentine\'s Day (Sevgililer Günü) 14 Şubat\'tır. Konuşmada ilk r çoğu zaman düşer: "FEByueri" diye de duyarsın. Kısaltması Feb.',
                     kal=[("It's very cold in [February].", 'Şubatta hava çok soğuk.', ['January', 'March', 'August']),
                          ('My visa ends in [February].', 'Vizem şubatta bitiyor.', ['January', 'March', 'April'])]),
    'March': dict(tr='mart', ac='in March = martta. Amerika\'da saatler martta bir saat ileri alınır (yaz saati). İlkbahar = spring. Kısaltması Mar.',
                  kal=[("I'm coming back in [March].", 'Martta geri geliyorum.', ['May', 'January', 'February']),
                       ('Spring starts in [March].', 'İlkbahar martta başlıyor.', ['January', 'February', 'June'])]),
    'April': dict(tr='nisan', ac='in April = nisanda. April Fools\' Day = 1 Nisan şakası günü. Amerika\'da gelir vergisi beyannamesi nisan ortasında verilir. Kısaltması Apr.',
                  kal=[('My birthday is in [April].', 'Doğum günüm nisanda.', ['August', 'March', 'May']),
                       ('It rains a lot in [April].', 'Nisanda çok yağmur yağar.', ['August', 'February', 'June'])]),
    'May': dict(tr='mayıs', ac='Ay adı büyük harfle yazılır: May = mayıs · in May = mayısta. Küçük harfle may ise "-ebilir" demektir: May I …? = …-ebilir miyim? Mother\'s Day (Anneler Günü) mayısın ikinci pazarıdır.',
                kar=['may'],
                kal=[('The wedding is in [May].', 'Düğün mayısta.', ['March', 'April', 'June']),
                     ('School ends in [May].', 'Okul mayısta bitiyor.', ['March', 'April', 'July'])]),
    'June': dict(tr='haziran', ac='in June = haziranda. July (temmuz) ile karıştırma: June "cuun", July "cuLAY". Okulların yaz tatili haziranda başlar. Kısaltması Jun.',
                 kal=[("We're going on vacation in [June].", 'Haziranda tatile gidiyoruz.', ['July', 'May', 'April']),
                      ('I graduate in [June].', 'Haziranda mezun oluyorum.', ['July', 'May', 'January'])]),
    'July': dict(tr='temmuz', ac='in July = temmuzda. Vurgu sonda: "cuLAY". the Fourth of July = 4 Temmuz, Amerika\'nın Bağımsızlık Günü: resmî tatil, havai fişek gösterileri. Kısaltması Jul.',
                 kal=[('Happy Fourth of [July]!', '4 Temmuz kutlu olsun! (Bağımsızlık Günü)', ['June', 'May', 'April']),
                      ("It's very hot in [July].", 'Temmuzda hava çok sıcak.', ['June', 'January', 'February'])]),
    'August': dict(tr='ağustos', ac='in August = ağustosta. Vurgu başta: "OGıst". Çoğu eyalette okullar ağustosta açılır. Kısaltması Aug.',
                   kal=[("I'm on vacation in [August].", 'Ağustosta tatildeyim.', ['April', 'July', 'June']),
                        ('School starts in [August].', 'Okul ağustosta başlıyor.', ['April', 'June', 'July'])]),
    'September': dict(tr='eylül', ac='in September = eylülde. Vurgu ortada: "sepTEMbır". Labor Day (İşçi Bayramı) eylülün ilk pazartesisidir ve resmî tatildir. Kısaltması Sep ya da Sept.',
                      kal=[('My lease ends in [September].', 'Kira sözleşmem eylülde bitiyor.', ['October', 'August', 'July']),
                           ('I moved here in [September].', 'Buraya eylülde taşındım.', ['November', 'August', 'June'])]),
    'October': dict(tr='ekim', ac='in October = ekimde. Vurgu ortada: "akTOUbır". Halloween (Cadılar Bayramı) 31 Ekim\'dedir: çocuklar kapı kapı dolaşıp şeker toplar. Kısaltması Oct.',
                    kal=[('Halloween is in [October].', 'Cadılar Bayramı ekimde.', ['September', 'November', 'December']),
                         ('I have an appointment in [October].', 'Ekimde randevum var.', ['September', 'November', 'August'])]),
    'November': dict(tr='kasım', ac='in November = kasımda. Vurgu ortada: "nouVEMbır". Thanksgiving (Şükran Günü) kasımın dördüncü perşembesidir; ertesi gün büyük indirim günü Black Friday\'dir. Kısaltması Nov.',
                     kal=[('Thanksgiving is in [November].', 'Şükran Günü kasımda.', ['September', 'October', 'December']),
                          ('It gets dark early in [November].', 'Kasımda hava erken kararıyor.', ['October', 'December', 'September'])]),
    'December': dict(tr='aralık', ac='in December = aralıkta. Vurgu ortada: "diSEMbır". Christmas (Noel) 25 Aralık\'tadır ve resmî tatildir; yılın son gecesi New Year\'s Eve. Kısaltması Dec.',
                     kal=[('Christmas is in [December].', 'Noel aralıkta.', ['November', 'October', 'September']),
                          ("I'm going home in [December].", 'Aralıkta eve dönüyorum.', ['November', 'October', 'September'])]),
}

# Ses düzeltmeleri. 'w:<kelime>': kelimenin kendi kaydı (kadın + erkek) — vurgu -teen'e. Kalıp anahtarları: cümle sonundaki -teen.
PHON = {
    'w:thirteen': [('θˈɜːtiːn', 'θˌɜːtˈiːn')],
    'w:fourteen': [('fˈɔːɹtiːn', 'fˌɔːɹtˈiːn')],
    'w:fifteen': [('fˈɪftiːn', 'fˌɪftˈiːn')],
    'w:sixteen': [('sˈɪkstiːn', 'sˌɪkstˈiːn')],
    'w:seventeen': [('sˈɛvəntˌiːn', 'sˌɛvəntˈiːn')],
    'w:eighteen': [('ˈeɪtiːn', 'ˌeɪtˈiːn')],
    'My daughter is thirteen.': [('θˈɜːtiːn', 'θˌɜːtˈiːn')],
    'Go to gate thirteen.': [('θˈɜːtiːn', 'θˌɜːtˈiːn')],
    'The train leaves from platform seventeen.': [('sˈɛvəntˌiːn', 'sˌɛvəntˈiːn')],
    'You have to be eighteen.': [('ˈeɪtiːn', 'ˌeɪtˈiːn')],
}
