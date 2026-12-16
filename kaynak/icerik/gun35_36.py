"""Gün 35–36 (sıra 511–540) içeriği — "en çok lazım olan 30 kelime daha" (16 Aralık 2026).

Mehmet: "uygulamaya en çok kullanılan, insanlara en çok lazım olacak 30 kelime daha ekle". Seçim Claude'a bırakıldı. İki ölçüt birlikte:
  1. ÇOK KULLANILAN: 15 kelime, uygulamanın kendi sıklık sıralamasında (veri/liste_rapor.md, NGSL-Spoken + SUBTLEX-US ortak sıra) 450'nin
     hemen ardından gelenlerden: yesterday (458), date (464), enjoy (467), city (475), husband (479), sister (523), hot (553),
     afternoon (554), near (569), cold (572), bill (573), weekend (596), evening (609), fill (638), tea (664). Öteki 15 kelime NGSL-Spoken'ın
     721 köklük listesinde yok ama film / dizi konuşmalarında (SUBTLEX-US) çok sık: son, daughter, welcome, excuse, coffee, safe, tired,
     careful, bank, apartment, rent, repeat, slowly, spell, password.
  2. EN ÇOK LAZIM OLAN: yurt dışında İngilizcesi az olan birinin her gün ihtiyaç duyduğu ve 510 kelimede kartı OLMAYAN kelimeler:
     kibarlık (excuse me, you're welcome, enjoy), anlaşamayınca kurtaran üç kelime (repeat, slowly, spell), zaman (yesterday, afternoon,
     evening, weekend), sıcak / soğuk, aile (husband, son, daughter, sister), şehir ve ev (city, near, bank, apartment, bill, rent),
     resmî işler (date, fill), içecek (coffee, tea), hâl ve güvenlik (tired, careful, safe), wifi şifresi (password).
     Sıklık listesinin o aralığındaki soyut kelimeler (government, situation, involve, certain, general…) bilerek alınmadı.

Turlar (3'er kelime) tema içinde kalır:
  Seviye 35: Kibarlık · Anlaşmak · Zaman · Hafta sonu, sıcak, soğuk · Aile
  Seviye 36: Aile ve şehir · Banka ve ev · Kira ve resmî işler · İçecek · Günlük hayat ve güvenlik
Aynı tura Türkçesi çok yakın ya da okunuşu / yazımı karışan iki kelime konmadı (bill / fill ayrı turlarda).

Boşluk seçeneklerinde kural gun31_34.py ile aynıdır: yanlış seçenek aynı temadan / aynı turdan başka bir kelime ya da kelimenin kendi
biçimidir; cümle İngilizce olarak doğru kalsa bile tek doğru cevabı cümlenin hemen altındaki Türkçe belirler. Bu seviyelere gelen kişi
önceki 510 kelimenin hepsini görmüş olduğu için eski kelimeler de seçenek olabilir (brother, far, tomorrow).
"""

SIRA = {
    35: ['excuse', 'welcome', 'enjoy', 'repeat', 'slowly', 'spell', 'yesterday', 'afternoon', 'evening', 'weekend', 'hot', 'cold', 'husband', 'son', 'daughter'],
    36: ['sister', 'city', 'near', 'bank', 'apartment', 'bill', 'rent', 'date', 'fill', 'coffee', 'tea', 'tired', 'password', 'careful', 'safe'],
}

K = {
    # ---------------- Kibarlık ----------------
    'excuse': dict(tr='affedersiniz, pardon (excuse me)', ac='Excuse me = Affedersiniz, bakar mısınız? Birine seslenirken, yol isterken, soru sormadan önce söylenir. Özür dilemek için sorry denir. Sondaki s, z gibi okunur: "iksKYUUZ".',
                   cek='excuses · excused', bic='excuses excused', kar=['sorry'],
                   kal=[('[Excuse] me, do you work here?', 'Affedersiniz, burada mı çalışıyorsunuz?', ['Welcome', 'Enjoy', 'Sorry']),
                        ('[Excuse] me, what time is it?', 'Affedersiniz, saat kaç?', ['Welcome', 'Enjoy', 'Please'])]),
    'welcome': dict(tr='hoş geldiniz / rica ederim (you\'re welcome)', ac='Welcome! = Hoş geldiniz! · Welcome to … = …-e hoş geldiniz. Teşekküre cevap: You\'re welcome = Rica ederim, bir şey değil. w için dudaklar yuvarlanır: "UELkam".',
                    kal=[("You're [welcome].", 'Rica ederim.', ['excuse', 'enjoy', 'please']),
                         ('[Welcome] to our home!', 'Evimize hoş geldiniz!', ['Excuse', 'Enjoy', 'Sorry'])]),
    'enjoy': dict(tr='keyfini çıkarmak, zevk almak', ac='Enjoy your meal! = Afiyet olsun! Garson yemeği getirince yalnızca "Enjoy!" der. I enjoyed it = Çok hoşuma gitti. Vurgu sonda: "enCOY".',
                  cek='enjoys · enjoyed · enjoying', bic='enjoys enjoyed enjoying', kar=['like'],
                  kal=[('[Enjoy] your meal!', 'Afiyet olsun!', ['Excuse', 'Welcome', 'Enjoyed']),
                       ('I really [enjoyed] the food.', 'Yemek çok hoşuma gitti.', ['enjoying', 'excused', 'welcome'])]),

    # ---------------- Anlaşmak ----------------
    'repeat': dict(tr='tekrar etmek, tekrarlamak', ac='Anlamadığında: Can you repeat that? = Tekrar eder misiniz? · Repeat after me = Benden sonra tekrar edin. Vurgu sonda: "riPİİT".',
                   cek='repeats · repeated · repeating', bic='repeats repeated repeating', kar=['again'],
                   kal=[('Can you [repeat] that, please?', 'Onu tekrar eder misiniz, lütfen?', ['excuse', 'enjoy', 'repeated']),
                        ('[Repeat] after me.', 'Benden sonra tekrar edin.', ['Excuse', 'Enjoy', 'Welcome'])]),
    'slowly': dict(tr='yavaşça, yavaş yavaş', ac='slow = yavaş, slowly = yavaşça. Karşındaki hızlı konuşunca en çok işe yarayan cümle: Please speak slowly = Lütfen yavaş konuşun. Tersi: fast, quickly = hızlı.',
                   cek='slow (yavaş) · slower (daha yavaş)', bic='slow slower',
                   kal=[('Please speak [slowly].', 'Lütfen yavaş konuşun.', ['repeat', 'enjoy', 'welcome']),
                        ('Can you say that more [slowly]?', 'Onu daha yavaş söyler misiniz?', ['repeat', 'welcome', 'excuse'])]),
    'spell': dict(tr='harf harf söylemek, hecelemek', ac='How do you spell it? = Nasıl yazılıyor? Adını soyadını söyleyince çoğu zaman bunu sorarlar; harfleri tek tek söylersin. spelling = yazım, imla.',
                  cek='spells · spelled · spelling', bic='spells spelled spelling',
                  kal=[('How do you [spell] that?', 'O nasıl yazılıyor?', ['enjoy', 'slowly', 'spelled']),
                       ('Can you [spell] your last name?', 'Soyadınızı harf harf söyler misiniz?', ['enjoy', 'excuse', 'spelling'])]),

    # ---------------- Zaman ----------------
    'yesterday': dict(tr='dün', ac='yesterday = dün · today = bugün · tomorrow = yarın. yesterday morning = dün sabah · the day before yesterday = evvelsi gün. Dün gece = last night.',
                      kal=[('I called you [yesterday].', 'Dün seni aradım.', ['tomorrow', 'afternoon', 'evening']),
                           ('Where were you [yesterday]?', 'Dün neredeydin?', ['tomorrow', 'afternoon', 'evening'])]),
    'afternoon': dict(tr='öğleden sonra', ac='Good afternoon = Tünaydın, iyi günler (öğlen 12 ile akşam 5–6 arası selam) · this afternoon = bugün öğleden sonra · in the afternoon = öğleden sonraları. Vurgu sonda: "eftırNUUN".',
                      cek='afternoons', bic='afternoons',
                      kal=[('Good [afternoon]!', 'Tünaydın! (İyi günler!)', ['yesterday', 'tomorrow', 'afternoons']),
                           ('See you this [afternoon].', 'Öğleden sonra görüşürüz.', ['yesterday', 'tomorrow', 'afternoons'])]),
    'evening': dict(tr='akşam', ac='Good evening = İyi akşamlar (karşılaşınca söylenir; ayrılırken ve yatarken Good night denir) · this evening = bu akşam · in the evening = akşamları. İki hecede söylenir: "İİVning".',
                    cek='evenings', bic='evenings', kar=['tonight'],
                    kal=[('Good [evening], everyone.', 'Herkese iyi akşamlar.', ['yesterday', 'tomorrow', 'evenings']),
                         ('I work in the [evening].', 'Akşamları çalışıyorum.', ['yesterday', 'tomorrow', 'today'])]),
    'weekend': dict(tr='hafta sonu', ac='Cumartesi ve pazar. Have a nice weekend! = İyi hafta sonları! · this weekend = bu hafta sonu · on the weekend = hafta sonunda. Hafta içi gün = weekday.',
                    cek='weekends', bic='weekends',
                    kal=[('Have a nice [weekend]!', 'İyi hafta sonları!', ['yesterday', 'ago', 'weekends']),
                         ('What are you doing this [weekend]?', 'Bu hafta sonu ne yapıyorsun?', ['yesterday', 'ago', 'weekends'])]),

    # ---------------- Sıcak ve soğuk ----------------
    'hot': dict(tr='sıcak / acı (baharatlı)', ac='hot water = sıcak su · It\'s hot = Hava sıcak · hot coffee. Yemekte "acı, baharatlı" demektir (spicy de denir). Ilık = warm. o harfi a gibi okunur: "hat".',
                cek='hotter · hottest', bic='hotter hottest',
                kal=[("It's too [hot] in here.", 'Burası fazla sıcak.', ['cold', 'weekend', 'hotter']),
                     ('Is this food very [hot]?', 'Bu yemek çok acı mı?', ['cold', 'weekend', 'hotter'])]),
    'cold': dict(tr='soğuk / nezle, soğuk algınlığı', ac='It\'s cold = Hava soğuk · I\'m cold = Üşüyorum · cold water = soğuk su. İsim olarak "nezle, soğuk algınlığı": I have a cold = Nezleyim · catch a cold = üşütmek.',
                 cek='colder · coldest · colds', bic='colder coldest colds',
                 kal=[("I'm [cold].", 'Üşüyorum.', ['hot', 'weekend', 'colder']),
                      ('I have a bad [cold].', 'Fena nezle oldum.', ['hot', 'weekend', 'colder'])]),

    # ---------------- Aile ----------------
    'husband': dict(tr='koca, eş (erkek)', ac='my husband = kocam, eşim · husband and wife = karı koca. Eşin kadınsa wife. Resmî formlarda ikisi için de spouse yazar. s, z gibi okunur: "HAZbınd".',
                    cek='husbands', bic='husbands', kar=['wife'],
                    kal=[('This is my [husband].', 'Bu benim eşim. (kocam)', ['son', 'daughter', 'husbands']),
                         ('My [husband] is at work.', 'Eşim işte. (kocam)', ['son', 'daughter', 'husbands'])]),
    'son': dict(tr='oğul, erkek evlat', ac='my son = oğlum · son-in-law = damat. Kız evlat = daughter. sun (güneş) ile aynı okunur: "san".',
                cek='sons', bic='sons', kar=['boy', 'child'],
                kal=[("He's my [son].", 'O benim oğlum.', ['daughter', 'husband', 'sons']),
                     ('I have two [sons].', 'İki oğlum var.', ['son', 'daughter', 'husband'])]),
    'daughter': dict(tr='kız evlat', ac='my daughter = kızım · daughter-in-law = gelin. Erkek evlat = son. gh okunmaz; Amerikan okunuşunda t yumuşar: "DOdır".',
                     cek='daughters', bic='daughters', kar=['girl', 'child'],
                     kal=[("She's my [daughter].", 'O benim kızım.', ['son', 'husband', 'daughters']),
                          ('My [daughter] goes to school here.', 'Kızım burada okula gidiyor.', ['husband', 'son', 'daughters'])]),
    'sister': dict(tr='kız kardeş', ac='older sister = abla · younger / little sister = küçük kız kardeş. İngilizcede abla ve kız kardeş için tek kelime vardır. Erkek kardeş ve ağabey = brother.',
                   cek='sisters', bic='sisters',
                   kal=[("She's my older [sister].", 'O benim ablam.', ['brother', 'daughter', 'sisters']),
                        ('Do you have any brothers or [sisters]?', 'Kardeşin var mı?', ['sister', 'daughter', 'husband'])]),

    # ---------------- Şehir ----------------
    'city': dict(tr='şehir', ac='a big city = büyük şehir · downtown = şehir merkezi · New York City. town daha küçük yerleşimdir. Amerikan okunuşunda t yumuşar: "Sİdi". Çoğulu cities.',
                 cek='cities', bic='cities', kar=['town'],
                 kal=[("It's a very big [city].", 'Çok büyük bir şehir.', ['sister', 'near', 'cities']),
                      ('Which [city] are you from?', 'Hangi şehirdensin?', ['sister', 'near', 'cities'])]),
    'near': dict(tr='yakın, yakınında', ac='near the station = istasyonun yakınında · near here = buraya yakın · nearby = yakınlarda · the nearest = en yakın. Tersi far = uzak. close to da aynı anlama gelir.',
                 cek='nearer · nearest · nearby', bic='nearer nearest nearby', kar=['soon'],
                 kal=[('Is it [near] here?', 'Buraya yakın mı?', ['far', 'city', 'nearest']),
                      ('The hotel is [near] the station.', 'Otel istasyonun yakınında.', ['far', 'city', 'nearest'])]),

    # ---------------- Banka ve ev ----------------
    'bank': dict(tr='banka', ac='bank account = banka hesabı · open an account = hesap açmak · ATM = bankamatik. Amerika\'da bankalar çoğunlukla 9.00–17.00 arası açıktır. a harfi geniş e gibi okunur: "benk".',
                 cek='banks', bic='banks',
                 kal=[('I need to go to the [bank].', 'Bankaya gitmem gerekiyor.', ['city', 'sister', 'banks']),
                      ('I want to open a [bank] account.', 'Banka hesabı açmak istiyorum.', ['city', 'near', 'banks'])]),
    'apartment': dict(tr='daire, apartman dairesi', ac='Amerika\'da apartment kiralık dairedir (İngiltere\'de flat); binanın tamamı apartment building. one-bedroom apartment = tek yatak odalı daire (1+1). Vurgu ortada: "ıPARTmınt".',
                      cek='apartments', bic='apartments',
                      kal=[("I'm looking for an [apartment].", 'Daire arıyorum.', ['bank', 'city', 'apartments']),
                           ('We live in a small [apartment].', 'Küçük bir dairede oturuyoruz.', ['bank', 'city', 'apartments'])]),
    'bill': dict(tr='fatura / kâğıt para', ac='electric / phone / water bill = elektrik / telefon / su faturası · pay the bills = faturaları ödemek. a ten-dollar bill = on dolarlık banknot. Restoranda hesap Amerika\'da check, İngiltere\'de bill\'dir.',
                 cek='bills', bic='bills',
                 kal=[('I have to pay the phone [bill].', 'Telefon faturasını ödemem gerekiyor.', ['bank', 'apartment', 'bills']),
                      ('The electric [bill] is very high.', 'Elektrik faturası çok yüksek.', ['bank', 'apartment', 'bills'])]),

    # ---------------- Kira ve resmî işler ----------------
    'rent': dict(tr='kira / kiralamak', ac='pay the rent = kirayı ödemek · for rent = kiralık · rent a car = araba kiralamak · rent an apartment = daire tutmak. Ev sahibi = landlord · kiracı = tenant.',
                 cek='rents · rented · renting', bic='rents rented renting',
                 kal=[('How much is the [rent]?', 'Kira ne kadar?', ['bill', 'bank', 'rented']),
                      ('We [rent] an apartment downtown.', 'Şehir merkezinde kirada oturuyoruz.', ['bill', 'bank', 'fill'])]),
    'date': dict(tr='tarih (gün, ay, yıl)', ac='What\'s the date today? = Bugün ayın kaçı? · date of birth = doğum tarihi (formlarda DOB). Amerika\'da tarih ay / gün / yıl sırasıyla yazılır: 12/25/2026 = 25 Aralık 2026. Ayrıca "romantik buluşma" demektir.',
                 cek='dates', bic='dates',
                 kal=[("What's the [date] today?", 'Bugün ayın kaçı?', ['rent', 'bill', 'dates']),
                      ("What's your [date] of birth?", 'Doğum tarihiniz nedir?', ['rent', 'fill', 'dates'])]),
    'fill': dict(tr='doldurmak', ac='fill out a form = form doldurmak (fill in de denir) · fill up = ağzına kadar doldurmak: Fill it up, please = Depoyu doldurun, lütfen (benzin istasyonunda). Dolu = full.',
                 cek='fills · filled · filling', bic='fills filled filling',
                 kal=[('Please [fill] out this form.', 'Lütfen bu formu doldurun.', ['rent', 'date', 'filled']),
                      ('[Fill] it up, please.', 'Doldurun, lütfen. (depoyu, bardağı)', ['Rent', 'Date', 'Filled'])]),

    # ---------------- İçecek ----------------
    'coffee': dict(tr='kahve', ac='black coffee = sade (sütsüz) kahve · iced coffee = buzlu kahve · coffee shop = kahve dükkânı. Sipariş verirken boyu sorulur: small / medium / large. "KOfi" diye okunur.',
                   cek='coffees', bic='coffees',
                   kal=[('Do you want some [coffee]?', 'Kahve ister misin?', ['tea', 'tired', 'coffees']),
                        ('I drink [coffee] every morning.', 'Her sabah kahve içerim.', ['tea', 'fill', 'coffees'])]),
    'tea': dict(tr='çay', ac='a cup of tea = bir fincan çay · iced tea = buzlu çay · green tea = yeşil çay. Amerika\'da çay çoğu zaman poşet çaydır (tea bag); isteyince sıcak su ve poşet gelir. ea uzun i okunur: "tii".',
                cek='teas', bic='teas',
                kal=[("I'd like some hot [tea].", 'Sıcak bir çay istiyorum.', ['coffee', 'date', 'teas']),
                     ('Do you drink [tea] with sugar?', 'Çayı şekerli mi içersin?', ['coffee', 'rent', 'teas'])]),
    'tired': dict(tr='yorgun', ac='I\'m tired = Yorgunum · get tired = yorulmak · tired of … = …-den bıkmış: I\'m tired of waiting = Beklemekten bıktım. Uykum var = I\'m sleepy.',
                  kal=[("I'm really [tired] today.", 'Bugün çok yorgunum.', ['coffee', 'tea', 'near']),
                       ('Are you [tired]?', 'Yorgun musun?', ['coffee', 'tea', 'date'])]),

    # ---------------- Günlük hayat ve güvenlik ----------------
    'password': dict(tr='şifre, parola', ac='wifi password = wifi şifresi · forgot password = şifremi unuttum · change your password = şifreni değiştir. Banka kartının 4 haneli şifresi PIN\'dir. Kullanıcı adı = username.',
                     cek='passwords', bic='passwords',
                     kal=[("What's the wifi [password]?", 'Wifi şifresi ne?', ['tea', 'coffee', 'passwords']),
                          ('I forgot my [password].', 'Şifremi unuttum.', ['tired', 'tea', 'passwords'])]),
    'careful': dict(tr='dikkatli', ac='Be careful! = Dikkat et! · careful with … = …-e dikkat et · carefully = dikkatlice: Drive carefully = Dikkatli sür. care (önemsemek) kelimesinden gelir.',
                    cek='carefully (dikkatlice) · more careful (daha dikkatli)', bic='carefully',
                    kal=[("[Careful], it's hot!", 'Dikkat, sıcak!', ['Tired', 'Password', 'Carefully']),
                         ('Please be [careful] with that.', 'Lütfen ona dikkat edin.', ['tired', 'password', 'carefully'])]),
    'safe': dict(tr='güvenli, emniyetli', ac='Is it safe? = Güvenli mi? · Have a safe trip! = İyi yolculuklar! · safe and sound = sağ salim. Tersi dangerous = tehlikeli. İsim olarak safe "kasa" demektir (otel odasındaki kasa).',
                 cek='safer · safest · safely', bic='safer safest safely',
                 kal=[('Is it [safe] to walk here?', 'Burada yürümek güvenli mi?', ['careful', 'tired', 'safely']),
                      ('Have a [safe] trip!', 'İyi yolculuklar!', ['careful', 'tired', 'safely'])]),
}

# Okunuşu düzeltilerek üretilen kayıtlar (ses motoru yanlış okuyor):
# excuse: ses motoru isim gibi ("ekskyuus") okuyor; öğretilen fiil okunuşu /ɪkˈskjuːz/ ("Excuse me."deki düzeltmeyle aynı, gun01_02.py).
# husband: ses motoru s ile (hˈʌsbənd) okuyor; doğrusu z ile /ˈhʌzbənd/ (okunus.py ELLE: "HAZbınd").
PHON = {
    'w:excuse': [('ɛkskjˈuːs', 'ɪkskjˈuːz')],
    'Excuse me, do you work here?': [('ɛkskjˈuːs', 'ɪkskjˈuːz')],
    'Excuse me, what time is it?': [('ɛkskjˈuːs', 'ɪkskjˈuːz')],
    'w:husband': [('hˈʌsbənd', 'hˈʌzbənd')],
    'This is my husband.': [('hˈʌsbənd', 'hˈʌzbənd')],
    'My husband is at work.': [('hˈʌsbənd', 'hˈʌzbənd')],
    # tıslama taraması (0,60; sonda n'den sonra tıslama): sondaki nokta çıkarılınca temiz ("We're a little early." örneği, gun23_24.py)
    'Good evening, everyone.': [('ˈɛvɹɪwˌʌn.', 'ˈɛvɹɪwˌʌn')],
}
