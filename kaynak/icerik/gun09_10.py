"""Gün 9–10 (sıra 121–150) içeriği — tek sohbet dalı, 11 Aralık 2026.

Biçim gun01_02.py … gun07_08.py ile aynı (tr, ac, cek, bic, kal, kar). SIRA: liste sırası korundu.
Boşluk sorularının yanlış seçenekleri yalnız Gün 1–8'den, aynı günde daha önce tanıtılan kelimelerden (ör. kid → man) ya da kartın kendi
biçimlerinden seçildi. Daha önce kullanılmış kalıplar (Nice to meet you, Have a nice day!, Can I help you?, I need help, Thank you for your
help, Which one?, How long does it take?, I want to go home, Can you say that again?) tekrar edilmedi.
Doğru cümle çıkaran seçeneklerden kaçınıldı: sayılarda başka sayı yok (six → sixth / a), always için never ve still yok ("I never take the bus"
da doğru), after için before yok, kids için people yok ("I have two people" doğru), "What happens?" ve "What's happened?" doğru olduğu için
happen sorularında o biçimler yok, "Do you have a big one?" doğru olduğu için bigger sorusunda big yok.
İkinci okuma (ayrı geçiş, 60 kalıp ve 120 yanlış seçenek tek tek cümleye konarak): 2 düzeltme ve 3 açıklama iyileştirmesi —
"When is the still bus?" doğru bir cümle (still = durgun, hareketsiz; "still water" gibi) → still yerine much; "Can you help me with this?"
Türkçesi ("Buna yardım edebilir misiniz?" eşya taşımak gibi anlaşılıyor → "Bu konuda bana yardım edebilir misiniz?"); leave açıklamasına
"left = sol" notu (left biçimi sol anlamıyla karışmasın), hear açıklaması (listen örneği), big açıklamasında asıl karşıt small.
Ses için 2 okunuş düzeltmesi (PHON, dosya sonu): excuse (fiil) ve per (Amerikan).
kar: Türkçesi eski bir kelimeyle çok yakın olanlar (lot "çok" ↔ very/much/so/too/more, happen ↔ be "olmak", before ↔ first "önce",
ask ↔ want "istemek", which ↔ what "hangi", leave ↔ let "bırakmak" ve go, nice ↔ good/kind, after ↔ then "sonra", meet ↔ know
"tanımak", through ↔ in/into "içinden", great ↔ big "büyük", man ↔ he "erkek", might ↔ can/could/maybe "-ebilir, belki").
"""

SIRA = {
    9: ['lot', 'kind', 'man', 'happen', 'before', 'last', 'again', 'ask', 'keep', 'big', 'hear', 'long', 'which', 'maybe', 'start'],
    10: ['leave', 'hundred', 'always', 'home', 'nice', 'after', 'meet', 'through', 'great', 'kid', 'night', 'help', 'might', 'six', 'place'],
}

K = {
    # ---------------- Gün 9 ----------------
    'lot': dict(tr='çok (a lot)', ac='a lot = çok: Thanks a lot = Çok sağ ol · a lot of people = çok insan. Amerika\'da parking lot = otopark.',
                cek='lots (lots of = çok)', bic='lots', kar=['very', 'much', 'so', 'too', 'more'],
                kal=[('Thanks a [lot].', 'Çok sağ ol.', ['much', 'very']),
                     ("There's a [lot] of traffic.", 'Trafik çok yoğun.', ['much', 'very'])]),
    'kind': dict(tr='tür, çeşit / nazik', ac='What kind of …? = Ne tür …? · kind of = biraz, bir nevi (konuşmada çok sık). That\'s very kind of you = Çok naziksiniz.',
                 cek='kinds (türler)', bic='kinds',
                 kal=[('What [kind] of food is this?', 'Bu ne tür bir yemek?', ['kinds', 'thing']),
                      ("That's very [kind] of you.", 'Çok naziksiniz.', ['kinds', 'much'])]),
    'man': dict(tr='adam, erkek', ac='Çoğulu düzensiz: men = adamlar, erkekler. Konuşmada ünlem olarak da: Oh man! = Hay aksi! / Vay be!',
                cek='men (adamlar, erkekler)', bic='men', kar=['he'],
                kal=[('Who is that [man]?', 'Şu adam kim?', ['men', 'people']),
                     ('That [man] took my bag.', 'O adam çantamı aldı.', ['men', 'people'])]),
    'happen': dict(tr='olmak (olay) / meydana gelmek', ac='Bir olay için kullanılır: What happened? = Ne oldu? · What\'s happening? = Neler oluyor? "-dir" anlamındaki olmak be\'dir.',
                   cek='happens · happened', bic='happens happened happening', kar=['be'],
                   kal=[('What [happened]?', 'Ne oldu?', ['happen', 'happening']),
                        ("What's [happening]?", 'Neler oluyor?', ['happen', 'happens'])]),
    'before': dict(tr='-den önce / daha önce', ac="before dinner = akşam yemeğinden önce · I've been here before = Buraya daha önce geldim.",
                   kar=['first'],
                   kal=[('Have you been here [before]?', 'Buraya daha önce geldin mi?', ['than', 'from']),
                        ('Call me [before] you come.', 'Gelmeden önce beni ara.', ['than', 'from'])]),
    'last': dict(tr='son / geçen (last week)', ac='the last bus = son otobüs · last week = geçen hafta · last night = dün gece. Fiil olarak "sürmek": It lasts two hours = İki saat sürüyor.',
                 cek='lasts · lasted (fiil: sürmek)', bic='lasts lasted',
                 kal=[('When is the [last] bus?', 'Son otobüs ne zaman?', ['lasts', 'much']),
                      ("I didn't sleep [last] night.", 'Dün gece uyumadım.', ['lasts', 'still'])]),
    'again': dict(tr='tekrar, yine', ac='Once again = bir kez daha. Anlamadığında: Sorry, again? = Pardon, bir daha?',
                  kal=[('Please try [again] later.', 'Lütfen daha sonra tekrar deneyin.', ['still', 'than']),
                       ('Can you check [again]?', 'Tekrar kontrol edebilir misiniz?', ['even', 'than'])]),
    'ask': dict(tr='sormak / istemek (ask for)', ac='ask a question = soru sormak · ask for … = … istemek, rica etmek: ask for help = yardım istemek.',
                cek='asks · asked', bic='asks asked asking', kar=['want'],
                kal=[('Can I [ask] a question?', 'Bir soru sorabilir miyim?', ['asks', 'asked']),
                     ('You can [ask] at the front desk.', 'Resepsiyona sorabilirsiniz.', ['asks', 'asked'])]),
    'keep': dict(tr='tutmak, saklamak / devam etmek', ac='Keep the change = Para üstü kalsın · keep going = devam et · Can I keep it? = Bende kalabilir mi?',
                 cek='keeps · kept', bic='keeps kept keeping',
                 kal=[('[Keep] the change.', 'Üstü kalsın.', ['Keeps', 'Keeping']),
                      ('Can I [keep] this?', 'Bu bende kalabilir mi?', ['keeps', 'kept'])]),
    'big': dict(tr='büyük', ac='bigger = daha büyük · too big = fazla büyük. Tersi small ya da little (küçük).',
                cek='bigger (daha büyük) · biggest (en büyük)', bic='bigger biggest',
                kal=[("It's too [big].", 'Çok büyük. (giysi, ayakkabı)', ['bigger', 'biggest']),
                     ('Do you have a [bigger] one?', 'Daha büyüğü var mı?', ['biggest', 'much'])]),
    'hear': dict(tr='duymak', ac="I can't hear you = Sizi duyamıyorum (telefonda). Dinlemek ise listen: listen to music = müzik dinlemek.",
                 cek='hears · heard', bic='hears heard hearing',
                 kal=[("I can't [hear] you.", 'Sizi duyamıyorum.', ['heard', 'hears']),
                      ('Can you [hear] me?', 'Beni duyabiliyor musunuz?', ['heard', 'hears'])]),
    'long': dict(tr='uzun / uzun süre', ac='How long? = Ne kadar (süre)? · a long time = uzun zaman · a long way = epey uzak.',
                 cek='longer (daha uzun)', bic='longer longest',
                 kal=[('How [long] are you staying?', 'Ne kadar kalacaksınız? (pasaport kontrolünde)', ['longer', 'longest']),
                      ('[Long] time no see!', 'Görüşmeyeli uzun zaman oldu!', ['Longer', 'Longest'])]),
    'which': dict(tr='hangi, hangisi', ac='Seçenek az ve belliyse: Which one? = Hangisi? · Which bus? = Hangi otobüs?',
                  kar=['what'],
                  kal=[('[Which] way is the station?', 'İstasyon ne tarafta?', ['Who', 'How']),
                       ('[Which] bus goes to the airport?', 'Havalimanına hangi otobüs gidiyor?', ['Who', 'Where'])]),
    'maybe': dict(tr='belki', ac='Kararsız ya da kibar bir cevap: Maybe later = Belki sonra.',
                  kal=[('[Maybe] later.', 'Belki sonra.', ['Very', 'Too']),
                       ("[Maybe] you're right.", 'Belki haklısın.', ['Very', 'Too'])]),
    'start': dict(tr='başlamak / başlatmak', ac='What time does it start? = Saat kaçta başlıyor? · start the car = arabayı çalıştırmak.',
                  cek='starts · started', bic='starts started starting',
                  kal=[('What time does it [start]?', 'Saat kaçta başlıyor?', ['starts', 'started']),
                       ("The car won't [start].", 'Araba çalışmıyor.', ['starts', 'started'])]),

    # ---------------- Gün 10 ----------------
    'leave': dict(tr='ayrılmak, çıkmak / bırakmak', ac='What time do we leave? = Saat kaçta çıkıyoruz? · Leave me alone = Beni rahat bırak. Geçmişi left: I left my bag = Çantamı unuttum (bıraktım). left aynı zamanda "sol" demektir: turn left.',
                  cek='leaves · left', bic='leaves left leaving', kar=['let', 'go'],
                  kal=[('What time do we [leave]?', 'Saat kaçta çıkıyoruz?', ['leaves', 'left']),
                       ('I [left] my bag on the bus.', 'Çantamı otobüste unuttum.', ['leaves', 'leaving'])]),
    'hundred': dict(tr='yüz (100)', ac='a hundred / one hundred = yüz · two hundred = iki yüz (sayıdan sonra -s almaz) · hundreds of = yüzlerce.',
                    cek='hundreds (yüzlerce)', bic='hundreds',
                    kal=[("It's a [hundred] dollars.", 'Yüz dolar.', ['hundreds', 'one']),
                         ("It's two [hundred] dollars a night.", 'Gecesi iki yüz dolar. (otelde)', ['hundreds', 'first'])]),
    'always': dict(tr='her zaman, hep', ac="Fiilden önce gelir: I always … = Hep …-rim. be'den sonra gelir: It's always busy = Hep kalabalık.",
                   kal=[('I [always] take the bus.', 'Hep otobüse binerim.', ['very', 'much']),
                        ('You can [always] call me.', 'Beni her zaman arayabilirsin.', ['very', 'much'])]),
    'home': dict(tr='ev / eve, evde', ac='go home = eve gitmek (to almaz) · at home = evde · Make yourself at home = Kendi evin gibi rahat ol.',
                 cek='homes (evler)', bic='homes',
                 kal=[("I'm going [home].", 'Eve gidiyorum.', ['homes', 'at']),
                      ("I'm at [home].", 'Evdeyim.', ['homes', 'there'])]),
    'nice': dict(tr='güzel, hoş / kibar', ac="That's nice = Ne güzel. Kişi için kibar, iyi kalpli: She's very nice = Çok iyi biridir.",
                 cek='nicer · nicest', bic='nicer nicest', kar=['good', 'kind'],
                 kal=[("That's [nice].", 'Ne güzel.', ['nicest', 'very']),
                      ('Have a [nice] trip!', 'İyi yolculuklar!', ['nicest', 'well'])]),
    'after': dict(tr='-den sonra / ardından', ac='after lunch = öğle yemeğinden sonra · After you = Önce siz buyurun (kibarca yol verirken). Tersi before.',
                  kar=['then'],
                  kal=[('Take it [after] meals.', 'Yemeklerden sonra alın. (ilaç)', ['than', 'of']),
                       ("I'll call you [after] lunch.", 'Öğle yemeğinden sonra seni ararım.', ['than', 'of'])]),
    'meet': dict(tr='tanışmak / buluşmak', ac="Nice to meet you = Tanıştığımıza memnun oldum · Let's meet at six = Altıda buluşalım. Geçmişi met.",
                 cek='meets · met', bic='meets met meeting', kar=['know'],
                 kal=[('Where should we [meet]?', 'Nerede buluşalım?', ['met', 'meets']),
                      ('Have we [met] before?', 'Daha önce tanıştık mı?', ['meet', 'meets'])]),
    'through': dict(tr='içinden, arasından', ac='go through = içinden geçmek · get through = (kalabalıktan) geçmek. thought (düşündü) ve three (üç) ile karıştırma.',
                    kar=['in', 'into'],
                    kal=[('Go [through] that door.', 'Şu kapıdan geçin.', ['thought', 'three']),
                         ('Excuse me, can I get [through]?', 'Pardon, geçebilir miyim?', ['thought', 'three'])]),
    'great': dict(tr='harika / büyük', ac='Great! = Harika! · a great idea = harika bir fikir. "Büyük, önemli" anlamı da var: a great city = büyük bir şehir.',
                  cek='greater · greatest', bic='greater greatest', kar=['big'],
                  kal=[("That's [great]!", 'Harika!', ['greatest', 'very']),
                       ("I'm doing [great], thanks.", 'Çok iyiyim, teşekkürler.', ['greatest', 'very'])]),
    'kid': dict(tr='çocuk', ac='Konuşmada child yerine çok sık: kids = çocuklar. Are you kidding? = Şaka mı yapıyorsun? (kid = şaka yapmak).',
                cek='kids (çocuklar) · kidding (şaka yapmak)', bic='kids kidding',
                kal=[('I have two [kids].', 'İki çocuğum var.', ['kid', 'man']),
                     ('Are you [kidding] me?', 'Şaka mı yapıyorsun?', ['kid', 'kids'])]),
    'night': dict(tr='gece', ac='Good night = İyi geceler (yatarken, ayrılırken) · last night = dün gece · at night = geceleyin.',
                  cek='nights (geceler)', bic='nights',
                  kal=[('Good [night]!', 'İyi geceler!', ['nights', 'still']),
                       ('How much is it per [night]?', 'Gecesi ne kadar? (otelde)', ['nights', 'first'])]),
    'help': dict(tr='yardım etmek / yardım', ac='Help! = İmdat! · Can you help me? = Bana yardım eder misiniz? · Help yourself = Buyurun, kendiniz alın.',
                 cek='helps · helped', bic='helps helped helping',
                 kal=[('Can you [help] me with this?', 'Bu konuda bana yardım edebilir misiniz?', ['helps', 'helped']),
                      ('[Help] yourself.', 'Buyurun, kendiniz alın.', ['Helps', 'Helped'])]),
    'might': dict(tr='-ebilir, -abilir (olasılık)', ac='Bir şeyin olabileceğini söyler: I might be late = Geç kalabilirim. Ardından fiil yalın gelir.',
                  kar=['can', 'could', 'maybe'],
                  kal=[('I [might] be late.', 'Geç kalabilirim.', ['am', 'have']),
                       ('It [might] rain.', 'Yağmur yağabilir.', ['are', 'have'])]),
    'six': dict(tr='altı', ac='sixth = altıncı.', cek='sixth (altıncı)', bic='sixth',
                kal=[("It's [six] o'clock.", 'Saat altı.', ['sixth', 'a']),
                     ('The bus leaves at [six].', 'Otobüs altıda kalkıyor.', ['sixth', 'a'])]),
    'place': dict(tr='yer, mekân', ac='a nice place = güzel bir yer. Konuşmada my place = benim evim: Come to my place = Bize gel.',
                  cek='places (yerler)', bic='places',
                  kal=[('This [place] is great.', 'Burası harika.', ['places', 'people']),
                       ('Is there a good [place] to eat?', 'Buralarda yemek yiyecek iyi bir yer var mı?', ['places', 'other'])]),
}

# Okunuşu düzeltilerek üretilecek kayıtlar (ses motoru yanlış okuyor). Anahtar: kalıbın tam metni ya da "w:<kelime>".
# "Excuse me, can I get through?": ses motoru excuse'u isim gibi ("ekskyuus") okuyor; fiil okunuşu (gun01_02.py "Excuse me." ile aynı düzeltme).
# "How much is it per night?": per'i r'siz İngiliz okunuşuyla (pɜː) veriyor; Amerikan okunuşu /pɚ/.
PHON = {
    'Excuse me, can I get through?': [('ɛkskjˈuːs', 'ɛkskjˈuːz')],
    'How much is it per night?': [('pɜː ', 'pɚ ')],
}
