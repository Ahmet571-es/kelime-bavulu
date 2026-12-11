"""Gün 11–12 (sıra 151–180) içeriği — tek sohbet dalı, 11 Aralık 2026.

Biçim gun01_02.py … gun09_10.py ile aynı (tr, ac, cek, bic, kal, kar). SIRA: liste sırası korundu.
Boşluk sorularının yanlış seçenekleri yalnız Gün 1–10'dan, aynı günde daha önce tanıtılan kelimelerden (ör. everything → every,
house → live) ya da kartın kendi biçimlerinden seçildi. Daha önce kullanılmış kalıplar (Of course, I am sorry, No problem, There is a problem,
What is your name?, Just a minute, Give me five minutes, The same thing, Who is next?, See you next year!, Not bad) tekrar edilmedi.
Doğru cümle çıkaran seçeneklerden kaçınıldı: hi / hello sorularında hey yok ("Hey there!" de doğru), more yok ("More coffee, please" doğru),
like yok ("I'd like to" doğru), bad sorularında worse yok ("Is it worse?" doğru), week sorularında day / year yok ("back in a day" doğru),
"Can I have your names, please?" doğru olduğu için o soruda names yok, "That's live" (canlı yayın) doğru olduğu için ikinci life sorusunda
live yok, around sorularında about / over / up yok ("over here", "up here" doğru), away sorularında out / off / back yok ("far off", "Go back!").
İkinci okuma (ayrı geçiş, 60 kalıp ve 120 yanlış seçenek tek tek cümleye konarak): 3 düzeltme ve 1 açıklama iyileştirmesi —
"Same here" sorusunda Some yerine Other ("Some here." eksiltili bir cevap olarak doğru sayılabilir); "Where can I change money?" Türkçesi
("para bozdurmak" bozuk para gibi anlaşılıyor → "Nerede döviz bozdurabilirim?"); "I'll be back in a week." Türkçesi ("bir hafta içinde"
değil, "bir hafta sonra"); another açıklaması (an + other, ardından tekil isim).
lives hem live'ın hem life'ın biçimi: bic'te yalnız life'ta duruyor (iki kelimeye birden ait olamaz); live sorularında lives kullanılmadı.
kar: Türkçesi eski bir kelimeyle çok yakın olanlar (around ↔ about "yaklaşık", another ↔ other/more, guy ↔ man "adam", course ↔ sure
"tabii", love ↔ like "sevmek", hello / hi ↔ hey "selam", house ↔ home "ev", everything ↔ all, next ↔ then/after "sonra",
must ↔ should/have "-meli").
"""

SIRA = {
    11: ['new', 'around', 'old', 'money', 'live', 'away', 'another', 'remember', 'guy', 'move', 'course', 'sorry', 'bad', 'same', 'love'],
    12: ['hello', 'name', 'problem', 'house', 'twenty', 'play', 'every', 'life', 'everything', 'hi', 'actually', 'week', 'next', 'minute', 'must'],
}

K = {
    # ---------------- Gün 11 ----------------
    'new': dict(tr='yeni', ac="What's new? = Ne var ne yok? (selamlaşmada) · I'm new here = Burada yeniyim. knew (bildi) ile aynı okunur.",
                cek='newer (daha yeni) · newest (en yeni)', bic='newer newest',
                kal=[("What's [new]?", 'Ne var ne yok?', ['knew', 'no']),
                     ("I'm [new] here.", 'Burada yeniyim.', ['knew', 'no'])]),
    'around': dict(tr='etrafında / civarında, yaklaşık', ac='around here = buralarda · around five = beş civarı (about gibi) · turn around = arkanı dön.',
                   kar=['about'],
                   kal=[('Is there a pharmacy [around] here?', 'Buralarda eczane var mı?', ['with', 'of']),
                        ("[Around] five o'clock.", 'Saat beş civarı.', ['Of', 'With'])]),
    'old': dict(tr='eski / yaşlı', ac='Yaş sorarken de kullanılır: How old are you? = Kaç yaşındasın? · I\'m 30 years old = 30 yaşındayım.',
                cek='older (daha eski, daha yaşlı) · oldest (en eski, en yaşlı)', bic='older oldest',
                kal=[('How [old] are you?', 'Kaç yaşındasın?', ['older', 'oldest']),
                     ("I'm too [old] for this.", 'Ben bunlar için fazla yaşlıyım.', ['older', 'oldest'])]),
    'money': dict(tr='para', ac='Sayılmaz: a money denmez, -s almaz. Nakit para cash: I only have cash = Sadece nakit param var.',
                  kal=[('I have no [money].', 'Hiç param yok.', ['much', 'lot']),
                       ('Where can I change [money]?', 'Nerede döviz bozdurabilirim?', ['lot', 'very'])]),
    'live': dict(tr='yaşamak / oturmak (bir yerde)', ac='Where do you live? = Nerede oturuyorsun? "Canlı (yayın)" anlamında okunuşu farklıdır: /laɪv/ (layv). Hayat ise life.',
                 cek='lives · lived', bic='lived living',
                 kal=[('Where do you [live]?', 'Nerede oturuyorsun?', ['lived', 'living']),
                      ('I [live] in Turkey.', "Türkiye'de yaşıyorum.", ['living', 'like'])]),
    'away': dict(tr='uzakta, uzağa', ac="Go away! = Git buradan! · It's ten minutes away = On dakika uzaklıkta · far away = çok uzakta.",
                 kal=[('Go [away]!', 'Git buradan!', ['way', 'of']),
                      ('Is it far [away]?', 'Uzak mı?', ['way', 'of'])]),
    'another': dict(tr='bir … daha / başka bir', ac='another coffee = bir kahve daha · another day = başka bir gün. an + other birleşik yazılır; ardından tekil isim gelir.',
                    kar=['other', 'more'],
                    kal=[('[Another] coffee, please.', 'Bir kahve daha, lütfen.', ['Other', 'Any']),
                         ('Do you have [another] color?', 'Başka renginiz var mı?', ['other', 'others'])]),
    'remember': dict(tr='hatırlamak', ac="I don't remember = Hatırlamıyorum · Remember me? = Beni hatırladın mı?",
                     cek='remembers · remembered', bic='remembers remembered remembering',
                     kal=[("I don't [remember].", 'Hatırlamıyorum.', ['remembers', 'remembered']),
                          ('Do you [remember] me?', 'Beni hatırlıyor musunuz?', ['remembers', 'remembered'])]),
    'guy': dict(tr='adam (samimi) / arkadaşlar (guys)', ac='Konuşmada man yerine çok sık: a nice guy = iyi biri. guys = arkadaşlar, millet; you guys = siz (çoğul; kadınlar için de).',
                cek='guys (arkadaşlar, millet)', bic='guys', kar=['man'],
                kal=[('Are you [guys] ready?', 'Hazır mısınız?', ['guy', 'man']),
                     ("He's a nice [guy].", 'İyi biridir.', ['guys', 'people'])]),
    'move': dict(tr='taşınmak / hareket etmek', ac="We moved here = Buraya taşındık · Don't move! = Kıpırdama! · move the car = arabayı çekmek.",
                 cek='moves · moved', bic='moves moved moving',
                 kal=[('Can you [move] your car?', 'Arabanızı çeker misiniz?', ['moved', 'moves']),
                      ('We [moved] here last year.', 'Geçen yıl buraya taşındık.', ['move', 'moving'])]),
    'course': dict(tr='tabii (of course) / kurs, ders', ac='Konuşmada neredeyse hep of course = tabii ki. Of course not = Tabii ki hayır. Ayrıca kurs: an English course = İngilizce kursu.',
                   cek='courses (kurslar)', bic='courses', kar=['sure'],
                   kal=[('Of [course] not.', 'Tabii ki hayır.', ['courses', 'kind']),
                        ('Yes, of [course].', 'Evet, tabii.', ['courses', 'way'])]),
    'sorry': dict(tr='özür dilerim, pardon / üzgün', ac="Sorry! = Pardon! / Özür dilerim. Anlamadığında: Sorry? = Efendim? · I'm sorry to hear that = Buna üzüldüm.",
                  cek='sorrier · sorriest', bic='sorrier sorriest',
                  kal=[("[Sorry], I'm late.", 'Kusura bakmayın, geç kaldım.', ['Sorrier', 'Sorriest']),
                       ('[Sorry], what did you say?', 'Pardon, ne dediniz?', ['Sorrier', 'Sorriest'])]),
    'bad': dict(tr='kötü', ac="Düzensiz: worse = daha kötü · worst = en kötü. That's too bad = Çok yazık. Not bad = Fena değil.",
                cek='worse (daha kötü) · worst (en kötü)', bic='worse worst',
                kal=[("That's too [bad].", 'Çok yazık.', ['worse', 'worst']),
                     ("It's getting [worse].", 'Gittikçe kötüleşiyor. (doktora)', ['worst', 'much'])]),
    'same': dict(tr='aynı', ac='Çoğu zaman the ile: the same = aynı, aynısı. Same here = Ben de öyle · Same to you = Sana da (iyi dileğe karşılık).',
                 kal=[('[Same] here.', 'Ben de öyle.', ['Other', 'Very']),
                      ('[Same] to you!', 'Sana da!', ['Some', 'Other'])]),
    'love': dict(tr='çok sevmek / aşk', ac="like'tan güçlü: I love it! = Bayıldım! · I'd love to = Çok isterim (davete cevap) · I love you = Seni seviyorum.",
                 cek='loves · loved', bic='loves loved loving', kar=['like'],
                 kal=[('I [love] it!', 'Bayıldım!', ['loves', 'loving']),
                      ("I'd [love] to.", 'Çok isterim. (davete cevap)', ['loves', 'loving'])]),

    # ---------------- Gün 12 ----------------
    'hello': dict(tr='merhaba / alo (telefonda)', ac='Her yerde kullanılır; telefonu açarken de: Hello? = Alo? Samimi hâli hi.',
                  cek='hellos', bic='hellos', kar=['hey'],
                  kal=[('[Hello], is this the front desk?', 'Alo, resepsiyon mu? (otelde telefonla)', ['Hellos', 'How']),
                       ('Say [hello] to your family.', 'Ailene selam söyle.', ['how', 'here'])]),
    'name': dict(tr='ad, isim', ac="My name is … = Benim adım … · last name = soyadı · first name = ad. Fiil olarak \"ad koymak\": named = adlı.",
                 cek='names (adlar)', bic='names named naming',
                 kal=[('Can I have your [name], please?', 'Adınızı alabilir miyim, lütfen?', ['named', 'who']),
                      ("What's your last [name]?", 'Soyadınız ne?', ['names', 'named'])]),
    'problem': dict(tr='sorun, problem', ac="No problem = Sorun değil (teşekküre cevap olarak da) · What's the problem? = Sorun ne?",
                    cek='problems (sorunlar)', bic='problems',
                    kal=[("What's the [problem]?", 'Sorun ne?', ['problems', 'happen']),
                         ('I have a [problem] with my room.', 'Odamla ilgili bir sorunum var.', ['problems', 'happened'])]),
    'house': dict(tr='ev (bina)', ac='house = ev binası. Yuva, evde, eve anlamında home kullanılır: go home = eve gitmek.',
                  cek='houses (evler)', bic='houses housing', kar=['home'],
                  kal=[('Is this your [house]?', 'Bu sizin eviniz mi?', ['houses', 'live']),
                       ('We live in a big [house].', 'Büyük bir evde oturuyoruz.', ['houses', 'housing'])]),
    'twenty': dict(tr='yirmi', ac='twenty-one = yirmi bir (tireyle) · twentieth = yirminci.',
                   cek='twentieth (yirminci)', bic='twentieth twenties',
                   kal=[("I'm [twenty] years old.", 'Yirmi yaşındayım.', ['twentieth', 'a']),
                        ("It's about [twenty] minutes away.", 'Yaklaşık yirmi dakika uzaklıkta.', ['twenties', 'a'])]),
    'play': dict(tr='oynamak / çalmak (müzik)', ac='play football = futbol oynamak · play the guitar = gitar çalmak · play music = müzik açmak.',
                 cek='plays · played', bic='plays played playing',
                 kal=[('Where can the kids [play]?', 'Çocuklar nerede oynayabilir?', ['plays', 'played']),
                      ('Do you [play] any sports?', 'Spor yapıyor musun?', ['plays', 'played'])]),
    'every': dict(tr='her', ac='Tekil isimle gelir: every day = her gün · every week = her hafta · every ten minutes = on dakikada bir.',
                  kal=[('Is it open [every] day?', 'Her gün açık mı?', ['much', 'very']),
                       ('The bus comes [every] ten minutes.', 'Otobüs on dakikada bir geliyor.', ['all', 'much'])]),
    'life': dict(tr='hayat, yaşam', ac="Çoğulu lives (hayatlar). How's life? = Nasıl gidiyor? Yaşamak fiili ise live.",
                 cek='lives (hayatlar)', bic='lives',
                 kal=[("How's [life]?", 'Hayat nasıl gidiyor?', ['lives', 'live']),
                      ("That's [life].", 'Hayat bu.', ['lives', 'very'])]),
    'everything': dict(tr='her şey', ac="every + thing birleşik yazılır. Is everything okay? = Her şey yolunda mı? (garson sık sorar)",
                       kar=['all'],
                       kal=[('Is [everything] okay?', 'Her şey yolunda mı?', ['every', 'thing']),
                            ('Thanks for [everything].', 'Her şey için teşekkürler.', ['every', 'thing'])]),
    'hi': dict(tr='selam, merhaba (kısa)', ac='hello\'nun kısa ve samimi hâli; Amerika\'da mağazada, otelde herkes kullanır.',
               kar=['hello', 'hey'],
               kal=[('[Hi], how are you?', 'Selam, nasılsın?', ['Who', 'His']),
                    ('[Hi] there!', 'Selam!', ['He', 'His'])]),
    'actually': dict(tr='aslında', ac='Konuşmada çok sık: Actually, … = Aslında, … (bir şeyi düzeltirken ya da fikir değiştirirken).',
                     kal=[('[Actually], I changed my mind.', 'Aslında fikrimi değiştirdim.', ['Very', 'Even']),
                          ("It's [actually] not bad.", 'Aslında fena değil.', ['very', 'much'])]),
    'week': dict(tr='hafta', ac='last week = geçen hafta · next week = gelecek hafta · a week = bir hafta.',
                 cek='weeks (haftalar)', bic='weeks',
                 kal=[("It's open seven days a [week].", 'Haftanın yedi günü açık.', ['weeks', 'time']),
                      ("I'll be back in a [week].", 'Bir hafta sonra dönerim.', ['weeks', 'lot'])]),
    'next': dict(tr='sonraki, gelecek / yanında (next to)', ac='next week = gelecek hafta · the next stop = sonraki durak · next to the hotel = otelin yanında.',
                 kar=['then', 'after'],
                 kal=[('See you [next] week!', 'Haftaya görüşürüz!', ['then', 'after']),
                      ("It's [next] to the hotel.", 'Otelin yanında.', ['by', 'then'])]),
    'minute': dict(tr='dakika', ac="Just a minute / Wait a minute = Bir dakika · five minutes = beş dakika.",
                   cek='minutes (dakikalar)', bic='minutes',
                   kal=[('Wait a [minute].', 'Bir dakika bekle.', ['minutes', 'time']),
                        ('Five more [minutes], please.', 'Beş dakika daha, lütfen.', ['minute', 'time'])]),
    'must': dict(tr='-meli, -malı (zorunluluk)', ac='should\'dan güçlü. Tahmin için de: You must be tired = Yorgun olmalısın. Ardından fiil yalın gelir.',
                 kar=['should', 'have'],
                 kal=[('You [must] be tired.', 'Yorgun olmalısın.', ['have', 'are']),
                      ('It [must] be here somewhere.', 'Buralarda bir yerde olmalı.', ['has', 'is'])]),
}

# Okunuşu düzeltilerek üretilecek kayıtlar (ses motoru yanlış okuyor). Anahtar: kalıbın tam metni ya da "w:<kelime>".
# live: ses motoru kelimeyi tek başına "canlı" okunuşuyla (lˈaɪv) veriyor; öğretilen /lɪv/ (fiil: yaşamak). Kalıplarda gen.py phon_final()
# bu düzeltmeyi zaten her kayda uyguluyor; kelimenin kendi kaydında beklenen okunuş da düzeltilsin diye 'w:live'.
# "How old are you?": ses motoru soru sonundaki you'nun ardına tıslama ekledi (tislama.py 0,72; "yous" gibi). Konuşmadaki zayıf are (/ɚ/)
# ve vurgulu you ile yeniden üretildi (0,02); Amerikan konuşmasında doğal okunuş budur.
PHON = {
    'w:live': [('lˈaɪv', 'lˈɪv')],
    'How old are you?': [('ɑːɹ juː?', 'ɚ jˈuː?')],
}
