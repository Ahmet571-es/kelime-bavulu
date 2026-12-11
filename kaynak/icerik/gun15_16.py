"""Gün 15–16 (sıra 211–240) içeriği — tek sohbet dalı, 11 Aralık 2026.

Biçim gun01_02.py … gun13_14.py ile aynı (tr, ac, cek, bic, kal, kar). SIRA: liste sırası korundu.
Boşluk sorularının yanlış seçenekleri yalnız Gün 1–14'ten, aynı günde daha önce tanıtılan kelimelerden ya da kartın kendi
biçimlerinden seçildi. Daha önce kullanılmış kalıplar (Please sit down, Good morning, Turn right, Watch out!, Never mind,
Actually, I changed my mind, I'll give you my number, How long are you staying?, It's open seven days a week) tekrar edilmedi.
read eş yazımlıdır (geçmiş zaman "red" okunur): kalıplarda yalnız şimdiki / yalın biçim (Can you read…?, Did you read…?) kullanıldı.
Doğru cümle çıkaran seçeneklerden kaçınıldı: "I suppose so" sorusunda supposed yok ("I supposed so" doğru), "Is this real leather?"
sorusunda really yok ("Is this really leather?" doğru), most sorusunda More yok ("More people speak English here" doğru), number
sorularında numbers ve name yok ("your phone numbers", "your room name" doğru sayılabilir), word sorularında name yok ("What does this
name mean?" doğru), stuff sorusunda thing / things yok ("my things" doğru), idea sorularında ideas ve point yok ("I have no ideas",
"Good point!" doğru), whole sorularında seçenekler all / every ("the all week" yanlış), quite / enough sorularında very, too, much yok
("It's very far", "That's too much" doğru), "Not quite." kalıbı kurulmadı (Not much / Not many / Not very hepsi doğru cevap olur),
somebody sorusunda Something yok, hand sorusunda help yok, "My hand hurts" sorusunda hands var ("My hands hurts" yanlış: özne-fiil uyumu).
İkinci okuma (ayrı geçiş, 60 kalıp ve 120 yanlış seçenek tek tek cümleye konarak): 4 düzeltme ve 1 açıklama iyileştirmesi —
"See you in the morning" sorusunda mornings çıkarıldı ("See you in the mornings" her sabah anlamında doğru olabilir) → today, late;
most anlamı "en (çok) / çoğu" → "en çok / çoğu"; child anlamı "çocuk (bilette, tabelada)" → "çocuk / evlat" (kid ile kar zaten var,
kullanım farkı açıklamada); "I'm a bit lost" Türkçesi "Biraz kayboldum" → "Yolumu biraz şaşırdım" (doğal Türkçe); sit açıklaması sadeleşti.
kar: Türkçesi eski bir kelimeyle çok yakın olanlar (sit ↔ live "oturmak", stuff ↔ thing "şey", bit ↔ little/some "biraz", seem ↔ look
"görünmek", whole ↔ all "bütün", child ↔ kid "çocuk", suppose ↔ think/guess "sanmak", pretty ↔ nice "güzel", buy ↔ get "almak",
real ↔ really, hour ↔ time "saat / zaman", watch ↔ see/look, quite ↔ pretty/very "oldukça / çok").
"""

SIRA = {
    15: ['sit', 'read', 'stuff', 'most', 'bit', 'enough', 'seem', 'turn', 'morning', 'whole', 'mind', 'child', 'seven', 'number', 'suppose'],
    16: ['idea', 'pretty', 'write', 'part', 'buy', 'real', 'stay', 'word', 'hour', 'watch', 'hand', 'thousand', 'nine', 'quite', 'somebody'],
}

K = {
    # ---------------- Gün 15 ----------------
    'sit': dict(tr='oturmak', ac='Düzensiz: sat (oturdu). Sit down = Oturun · Have a seat = Buyurun, oturun (daha kibar). Bir yerde oturmak (ev, şehir) ise live: I live here.',
                cek='sits · sat (oturdu) · sitting', bic='sits sat sitting', kar=['live'],
                kal=[('Can I [sit] here?', 'Buraya oturabilir miyim?', ['sat', 'sits']),
                     ('[Sit] anywhere you like.', 'İstediğiniz yere oturun. (garson söyler)', ['Sat', 'Sits'])]),
    'read': dict(tr='okumak', ac='Geçmiş zamanı da read yazılır ama "red" okunur: I read it yesterday = Dün okudum. read the menu = menüyü okumak.',
                 cek='reads · read (okudu, "red" okunur)', bic='reads reading',
                 kal=[('Can you [read] this for me?', 'Bunu benim için okuyabilir misiniz?', ['reads', 'reading']),
                      ('Did you [read] my message?', 'Mesajımı okudun mu?', ['reads', 'reading'])]),
    'stuff': dict(tr='eşya, şeyler', ac="Sayılmaz, stuffs denmez: my stuff = eşyalarım. Konuşmada things yerine çok kullanılır. I'm stuffed = Tıka basa doydum.",
                  cek='stuffed (tıka basa doymuş)', bic='stuffs stuffed', kar=['thing'],
                  kal=[('Where can I leave my [stuff]?', 'Eşyalarımı nereye bırakabilirim?', ['stuffs', 'much']),
                       ("I'm [stuffed].", 'Çok doydum. (yemekten sonra)', ['stuff', 'stuffs'])]),
    'most': dict(tr='en çok / çoğu', ac='the most = en çok · most people = çoğu insan · most of the time = çoğu zaman. Uzun sıfatlardan önce "en": the most popular = en sevilen.',
                 kal=[('[Most] people speak English here.', 'Burada çoğu insan İngilizce konuşuyor.', ['Much', 'Lot']),
                      ("What's your [most] popular dish?", 'En sevilen yemeğiniz hangisi? (garsona)', ['much', 'many'])]),
    'bit': dict(tr='biraz, azıcık (a bit)', ac='a bit = biraz (a little ile aynı, daha samimi): a bit tired = biraz yorgun · Wait a bit = Biraz bekle.',
                bic='bits', kar=['little', 'some'],
                kal=[("It's a [bit] expensive.", 'Biraz pahalı.', ['bits', 'much']),
                     ("I'm a [bit] lost.", 'Yolumu biraz şaşırdım.', ['bits', 'much'])]),
    'enough': dict(tr='yeterli, yeterince', ac="Adın önüne gelir: enough money = yeterli para. Sıfatın arkasına gelir: big enough = yeterince büyük. That's enough! = Yeter!",
                   kal=[("That's [enough], thanks.", 'Bu kadarı yeter, teşekkürler.', ['lot', 'very']),
                        ('Do we have [enough] time?', 'Yeterince vaktimiz var mı?', ['very', 'lot'])]),
    'seem': dict(tr='gibi görünmek', ac='You seem tired = Yorgun görünüyorsun · It seems fine = İyi görünüyor. Konuşmada look da aynı anlamda: You look tired.',
                 cek='seems · seemed', bic='seems seemed seeming', kar=['look'],
                 kal=[('You [seem] tired.', 'Yorgun görünüyorsun.', ['seems', 'seeming']),
                      ('What [seems] to be the problem?', 'Sorun nedir? (doktor ya da görevli sorar)', ['seem', 'seeming'])]),
    'turn': dict(tr='dönmek / sıra', ac="turn left / right = sola / sağa dön · turn on / turn off = açmak / kapatmak (ışık, cihaz) · It's your turn = Sıra sende.",
                 cek='turns · turned', bic='turns turned turning',
                 kal=[("It's your [turn].", 'Sıra sende.', ['turns', 'turned']),
                      ('How do I [turn] on the lights?', 'Işıkları nasıl açarım?', ['turns', 'turned'])]),
    'morning': dict(tr='sabah', ac='in the morning = sabahleyin · this morning = bu sabah · tomorrow morning = yarın sabah · Good morning = Günaydın (öğlene kadar).',
                    cek='mornings (sabahları)', bic='mornings',
                    kal=[('See you in the [morning].', 'Sabah görüşürüz.', ['today', 'late']),
                         ('I arrived this [morning].', 'Bu sabah geldim.', ['mornings', 'today'])]),
    'whole': dict(tr='bütün, tüm (the whole)', ac='the whole day = bütün gün (all day ile aynı) · the whole thing = hepsi, tamamı · the whole family = bütün aile.',
                  kar=['all'],
                  kal=[('I ate the [whole] thing!', 'Hepsini yedim!', ['all', 'every']),
                       ("We're here for the [whole] week.", 'Bütün hafta buradayız.', ['all', 'every'])]),
    'mind': dict(tr='akıl, zihin / sakıncası olmak', ac="I don't mind = Bana fark etmez · Do you mind if …? = …-sem sakıncası var mı? · Never mind = Boş ver · change my mind = fikrimi değiştirmek.",
                 cek='minds · minded', bic='minds minded minding',
                 kal=[("I don't [mind].", 'Bana fark etmez.', ['minds', 'minded']),
                      ('Do you [mind] if I sit here?', 'Buraya otursam sakıncası var mı?', ['minds', 'minded'])]),
    'child': dict(tr='çocuk / evlat', ac='Çoğulu düzensiz: children (çildrın). Konuşmada daha çok kid denir; bilet, menü ve tabelalarda child: child ticket = çocuk bileti.',
                  cek='children (çocuklar)', bic='children', kar=['kid'],
                  kal=[('Two adults and one [child].', 'İki yetişkin, bir çocuk. (bilet alırken)', ['children', 'kids']),
                       ('[Children] under five are free.', 'Beş yaş altı çocuklar ücretsiz.', ['Child', 'Kid'])]),
    'seven': dict(tr='yedi', ac="seven o'clock = saat yedi · seven thirty = yedi buçuk · seventh = yedinci.",
                  cek='seventh (yedinci)', bic='seventh sevens',
                  kal=[('We have a reservation at [seven].', 'Saat yedide rezervasyonumuz var.', ['seventh', 'sevens']),
                       ('Is this the [seventh] floor?', 'Burası yedinci kat mı?', ['seven', 'sevens'])]),
    'number': dict(tr='numara, sayı', ac='phone number = telefon numarası · room number = oda numarası · flight number = uçuş numarası.',
                   cek='numbers (numaralar)', bic='numbers numbered',
                   kal=[("What's your room [number]?", 'Oda numaranız kaç?', ['many', 'much']),
                        ('Can I have your phone [number]?', 'Telefon numaranızı alabilir miyim?', ['many', 'much'])]),
    'suppose': dict(tr='sanmak, farz etmek', ac="I suppose so = Herhalde öyle (pek istekli değil). be supposed to = …-mesi gerekiyor: Where am I supposed to go? = Nereye gitmem gerekiyor?",
                    cek='supposed (be supposed to: …-mesi gerek)', bic='supposes supposed supposing', kar=['think', 'guess'],
                    kal=[('I [suppose] so.', 'Herhalde öyle.', ['supposes', 'supposing']),
                         ('Where am I [supposed] to go?', 'Nereye gitmem gerekiyor?', ['suppose', 'supposes'])]),

    # ---------------- Gün 16 ----------------
    'idea': dict(tr='fikir', ac='Good idea! = İyi fikir! · I have no idea = Hiç bilmiyorum, hiçbir fikrim yok (çok sık söylenir).',
                 cek='ideas (fikirler)', bic='ideas',
                 kal=[('Good [idea]!', 'İyi fikir!', ['much', 'very']),
                      ('I have no [idea].', 'Hiçbir fikrim yok.', ['much', 'many'])]),
    'pretty': dict(tr='oldukça, epey / güzel, sevimli', ac='Amerika\'da konuşmada en çok "oldukça" anlamında: pretty good = gayet iyi · pretty sure = oldukça emin. Sıfat olarak: güzel, sevimli (a pretty dress).',
                   cek='prettier · prettiest', bic='prettier prettiest', kar=['nice'],
                   kal=[("I'm [pretty] sure.", 'Oldukça eminim.', ['prettier', 'prettiest']),
                        ('[Pretty] good, thanks.', 'Gayet iyi, teşekkürler. (Nasılsın? sorusuna)', ['Prettier', 'Prettiest'])]),
    'write': dict(tr='yazmak', ac='Düzensiz: wrote (yazdı), written. Can you write it down? = Bir kâğıda yazar mısınız? (adres, fiyat, saat için çok işe yarar). w okunmaz: "rayt".',
                  cek='writes · wrote (yazdı) · written', bic='writes wrote written writing',
                  kal=[('Can you [write] it down?', 'Bir kâğıda yazabilir misiniz?', ['wrote', 'writes']),
                       ('Please [write] your address here.', 'Adresinizi buraya yazın, lütfen.', ['wrote', 'writes'])]),
    'part': dict(tr='parça, kısım', ac='part of = …-in bir parçası · the best part = en güzel kısmı · the old part of town = şehrin eski kısmı · spare parts = yedek parça.',
                 cek='parts (parçalar)', bic='parts',
                 kal=[("That's the best [part].", 'En güzel kısmı da bu.', ['parts', 'much']),
                      ('Where is the old [part] of town?', 'Şehrin eski kısmı nerede?', ['parts', 'much'])]),
    'buy': dict(tr='satın almak', ac='Düzensiz: bought (satın aldı, "bot" okunur). Where can I buy …? = … nereden alabilirim? · I\'ll buy you a coffee = Sana bir kahve ısmarlayayım.',
                cek='buys · bought (satın aldı)', bic='buys bought buying', kar=['get'],
                kal=[('Where can I [buy] a ticket?', 'Nereden bilet alabilirim?', ['bought', 'buys']),
                     ('I need to [buy] a charger.', 'Şarj aleti almam lazım.', ['bought', 'buys'])]),
    'real': dict(tr='gerçek', ac='Is this real? = Bu gerçek mi? · real leather = hakiki deri · for real = cidden. really (gerçekten) bundan gelir.',
                 kar=['really'],
                 kal=[('Is this [real] leather?', 'Bu hakiki deri mi?', ['very', 'lot']),
                      ('Are you for [real]?', 'Ciddi misin?', ['really', 'very'])]),
    'stay': dict(tr='kalmak', ac='stay at a hotel = otelde kalmak · stay one more night = bir gece daha kalmak · Stay here = Burada kal.',
                 cek='stays · stayed', bic='stays stayed staying',
                 kal=[("I'm [staying] at a hotel.", 'Bir otelde kalıyorum.', ['stay', 'stayed']),
                      ('Can I [stay] one more night?', 'Bir gece daha kalabilir miyim?', ['stays', 'stayed'])]),
    'word': dict(tr='kelime, söz', ac='What does this word mean? = Bu kelime ne demek? · in other words = başka bir deyişle · I give you my word = Söz veriyorum.',
                 cek='words (kelimeler)', bic='words',
                 kal=[('What does this [word] mean?', 'Bu kelime ne demek?', ['words', 'many']),
                      ("I don't know the [word] in English.", 'Bunun İngilizcesini bilmiyorum.', ['much', 'many'])]),
    'hour': dict(tr='saat (süre)', ac='Süre için: two hours = iki saat. h okunmaz, bu yüzden an hour (a değil). Saati sorarken time: What time is it? = Saat kaç?',
                 cek='hours (saatler)', bic='hours', kar=['time'],
                 kal=[('It takes about an [hour].', 'Yaklaşık bir saat sürüyor.', ['hours', 'time']),
                      ('What are your opening [hours]?', 'Çalışma saatleriniz nedir?', ['hour', 'time'])]),
    'watch': dict(tr='izlemek / kol saati', ac='watch TV = televizyon izlemek · Watch out! = Dikkat et! · a watch = kol saati (duvar saati: clock).',
                  cek='watches · watched', bic='watches watched watching', kar=['see', 'look'],
                  kal=[('[Watch] your step.', 'Adımınıza dikkat edin.', ['Watches', 'Watched']),
                       ('Can you [watch] my bag?', 'Çantama göz kulak olur musunuz?', ['watches', 'watched'])]),
    'hand': dict(tr='el', ac='Can you give me a hand? = Bana yardım eder misin? · on the other hand = öte yandan · hand luggage = el bagajı.',
                 cek='hands (eller)', bic='hands handed',
                 kal=[('Can you give me a [hand]?', 'Bana yardım eder misin?', ['hands', 'much']),
                      ('My [hand] hurts.', 'Elim ağrıyor.', ['hands', 'handed'])]),
    'thousand': dict(tr='bin (1000)', ac='a thousand = bin · two thousand = iki bin (thousands olmaz) · thousands of = binlerce.',
                     cek='thousands (binlerce)', bic='thousands thousandth',
                     kal=[("It's two [thousand] dollars.", 'İki bin dolar.', ['thousands', 'thousandth']),
                          ('[Thousands] of people come here.', 'Buraya binlerce insan geliyor.', ['Thousand', 'Thousandth'])]),
    'nine': dict(tr='dokuz', ac="nine o'clock = saat dokuz · nine thirty = dokuz buçuk · ninth = dokuzuncu (e yazılmaz).",
                 cek='ninth (dokuzuncu)', bic='ninth nines',
                 kal=[('We open at [nine].', 'Saat dokuzda açıyoruz.', ['ninth', 'nines']),
                      ("It's [nine] thirty.", 'Saat dokuz buçuk.', ['ninth', 'nines'])]),
    'quite': dict(tr='oldukça, epeyce', ac='quite far = oldukça uzak · not quite = tam olarak değil: not quite sure = tam emin değil. Amerika\'da günlük konuşmada daha çok pretty denir.',
                  kar=['pretty', 'very'],
                  kal=[("It's [quite] far.", 'Oldukça uzak.', ['lot', 'many']),
                       ("I'm not [quite] sure.", 'Tam emin değilim.', ['lot', 'many'])]),
    'somebody': dict(tr='birisi, biri', ac='someone ile aynı. Soruda ve olumsuzda çoğu zaman anybody: Is anybody here? = Kimse var mı?',
                     kal=[('[Somebody] help me!', 'Biri bana yardım etsin!', ['Anything', 'Nothing']),
                          ('I need to talk to [somebody].', 'Biriyle konuşmam lazım.', ['some', 'any'])]),
}

# Okunuşu düzeltilerek üretilecek kayıtlar (ses motoru yanlış okuyor). Anahtar: kalıbın tam metni ya da "w:<kelime>".
# "We open at nine.": ses motoru nine'ın ardına tıslama ekledi (tislama.py 0,43; 0,85 hızda konuşma tanıma "nines" yazdı). Sondaki nokta
# fonemlerden çıkarılınca tıslama kalmıyor (0,92 / 1,0 / 0,85 hızda 0,01 / 0,00 / 0,01); okunuş aynı, yalnız cümle sonu işareti yok.
PHON = {
    'We open at nine.': [('æt nˈaɪn.', 'æt nˈaɪn')],
}
