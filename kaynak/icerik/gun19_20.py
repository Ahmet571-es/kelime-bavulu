"""Gün 19–20 (sıra 271–300) içeriği — tek sohbet dalı, 12 Aralık 2026.

Biçim gun01_02.py … gun17_18.py ile aynı (tr, ac, cek, bic, kal, kar). SIRA: liste sırası korundu.
Boşluk sorularının yanlış seçenekleri yalnız Gün 1–18'den, aynı günde daha önce tanıtılan kelimelerden ya da kartın kendi biçimlerinden seçildi.
Daha önce kullanılmış kalıplar (I'm fine, and you?, I already paid., It's five dollars., Why is it closed?, Is it far away?, It's quite far.,
It's ten dollars each., It's on the other side., I'm leaving today., Long time no see!, Thanks anyway.) tekrar edilmedi.
Doğru cümle çıkaran seçeneklerden kaçınıldı: "I hope so" sorusunda hoped yok ("I hoped so" geçmiş zamanla doğru), "It's broken" kısa
kalıbı kurulmadı ("It's breaking" / "It's broke" doğru okunabiliyor) → "The shower is broken" (break, breaks), "I already have one"
sorusunda still yok ("I still have one" doğru), "Where is everybody?" / "Hi, everybody!" sorularında everything yok ("Is everything …"
benzeri cümleler doğru çıkıyor), "Sorry, we're closed" kurulmadı (close / closing ile de doğru), "That's a fact" sorusunda thing yok
("That's a thing" konuşmada doğru), "How far is it?" sorusunda long, much, big yok (üçü de doğru soru kurar), "Five minutes ago"
kurulmadı (before / later ile de doğru), "See you tomorrow!" sorusunda today yok, "We're open until ten" sorusunda at, after, by yok,
"How much is each one?" sorusunda every yok ("every one" doğru), "It's a small world!" sorusunda word yok ("a small word" doğru),
"What's the plan?" kurulmadı ("What's the plans?" konuşmada duyuluyor), "Sauce on the side" sorusunda right / left yok, "I have a
headache" sorusunda head yok ("I have a head" dilbilgisi olarak doğru), "It's fifty dollars" kalıbında euros yok (ses motoru "euros"u
bozuk okuyor). Ses denetiminde "It's on this side." takıldı (konuşma tanıma üç hızda da, vurgulu this ile de "It's on the side."
yazdı) → yerine "Which side is it on?" (Hangi tarafta?); yayınlanmamış 1163 numarası yeni kalıba verildi.
İkinci okuma (ayrı geçiş, 60 kalıp ve 120 yanlış seçenek tek tek cümleye konarak): 4 düzeltme — "I hope so" Türkçesi "Umarım." →
"Umarım öyledir."; "It's nice, though" Türkçesi "Ama güzel." → "Gerçi güzel. / Güzel ama." (though cümle sonunda gerçi anlamı verir);
"No big deal" sorusunda deals çıkarıldı ("No big deals." tabela / ilan dili olarak doğru okunabiliyor) → dealt, dealing; "I have an
important meeting" sorusunda interest çıkarıldı ("interest meeting" ABD'de okul kulüplerinin "tanışma toplantısı" adı, cümle doğru
çıkıyor) → matter, interested.
kar: Türkçesi eski bir kelimeyle çok yakın olanlar (fine ↔ good/well/okay "iyi", whatever ↔ anything, while ↔ when, everybody ↔ all/every,
close ↔ off "kapalı", fact ↔ real/actually, though ↔ but/still/anyway, head ↔ go, each ↔ every/one, side ↔ by/next, ago ↔ before/first,
pick ↔ get/take/buy "almak", far ↔ away, important ↔ matter, couple ↔ few/two/both, until ↔ as/to "kadar", stand ↔ stop "durmak").
"""

SIRA = {
    19: ['eat', 'whatever', 'hope', 'fine', 'fifty', 'month', 'break', 'while', 'already', 'set', 'everybody', 'close', 'fact', 'though', 'deal'],
    20: ['head', 'plan', 'half', 'world', 'each', 'side', 'ago', 'pick', 'far', 'tomorrow', 'important', 'couple', 'until', 'stand', 'high'],
}

K = {
    # ---------------- Gün 19 ----------------
    'eat': dict(tr='yemek', ac='Fiil: yemek yemek. Düzensiz: ate (yedi), eaten. something to eat = yiyecek bir şey · eat out = dışarıda yemek.',
                cek='eats · ate (yedi) · eaten', bic='eats ate eaten eating',
                kal=[("Let's get something to [eat].", 'Bir şeyler yiyelim.', ['ate', 'eats']),
                     ("I don't [eat] pork.", 'Domuz eti yemiyorum.', ['ate', 'eats'])]),
    'whatever': dict(tr='her ne / fark etmez', ac="whatever you want = ne istersen · Whatever works = Hangisi uyarsa. Tek başına Whatever. = Her neyse, bana ne (soğuk kaçar; kibarı I don't mind).",
                     kar=['anything'],
                     kal=[('[Whatever] you want.', 'Ne istersen.', ['Ever', 'Every']),
                          ('[Whatever] works for you.', 'Size nasıl uygunsa. / Hangisi işine gelirse.', ['Ever', 'Every'])]),
    'hope': dict(tr='umut etmek, ummak / umut', ac='I hope so = Umarım (öyledir) · I hope not = Umarım değildir · I hope you … = Umarım sen …',
                 cek='hopes · hoped · hoping', bic='hopes hoped hoping',
                 kal=[('I [hope] so.', 'Umarım öyledir.', ['hopes', 'hoping']),
                      ('I [hope] you feel better soon.', 'Umarım yakında iyileşirsin. (geçmiş olsun)', ['hopes', 'hoping'])]),
    'fine': dict(tr='iyi, olur / para cezası', ac="I'm fine = İyiyim · That's fine = Olur, sorun değil · fine = para cezası (park cezası, trafik cezası).",
                 cek='fines (cezalar)', bic='fines fined finer finest', kar=['good', 'well', 'okay'],
                 kal=[("That's [fine].", 'Olur. / Sorun değil.', ['fines', 'very']),
                      ('How much is the [fine]?', 'Ceza ne kadar?', ['fines', 'fined'])]),
    'fifty': dict(tr='elli', ac='fifty dollars = elli dolar · fifty-fifty = yarı yarıya · fiftieth = ellinci. fifteen (on beş) ile karıştırma: fifty\'de vurgu başta ("FİF-ti").',
                  cek='fiftieth (ellinci)', bic='fifties fiftieth',
                  kal=[("It's [fifty] dollars.", 'Elli dolar.', ['fiftieth', 'fifties']),
                       ('[Fifty] percent off.', 'Yüzde elli indirim.', ['Fiftieth', 'Fifties'])]),
    'month': dict(tr='ay (takvim)', ac='last month = geçen ay · next month = gelecek ay · a month = ayda, aylık: How much is it a month? = Aylığı ne kadar? Gökteki ay ise moon.',
                  cek='months (aylar)', bic='months',
                  kal=[('How much is it a [month]?', 'Aylığı ne kadar?', ['months', 'many']),
                       ("I'm staying for two [months].", 'İki ay kalacağım.', ['month', 'much'])]),
    'break': dict(tr='kırmak, bozmak / mola', ac="Düzensiz: broke (kırdı), broken (kırık, bozuk). It's broken = Bozuk · take a break = mola vermek · breakfast (kahvaltı) da buradan gelir.",
                  cek='breaks · broke (kırdı) · broken (bozuk, kırık)', bic='breaks broke broken breaking',
                  kal=[("Let's take a [break].", 'Biraz mola verelim.', ['broke', 'broken']),
                       ('The shower is [broken].', 'Duş bozuk.', ['break', 'breaks'])]),
    'while': dict(tr='-ken / bir süre (a while)', ac="while I wait = ben beklerken · for a while = bir süreliğine · It's been a while! = Görüşmeyeli epey oldu! wh'deki h okunmaz: \"uayl\".",
                  kar=['when'],
                  kal=[("It's been a [while]!", 'Görüşmeyeli epey oldu!', ['when', 'whole']),
                       ('Please wait [while] I check.', 'Ben kontrol ederken lütfen bekleyin.', ['whole', 'which'])]),
    'already': dict(tr='zaten, çoktan', ac='Bir şey beklenenden önce olduysa: I already paid = Ödedim zaten · Are you leaving already? = Şimdiden mi gidiyorsun? Henüz değil için yet.',
                    kal=[('I [already] have one, thanks.', 'Bende zaten var, teşekkürler.', ['yet', 'ever']),
                         ("We've [already] ordered.", 'Siparişimizi verdik zaten.', ['yet', 'ever'])]),
    'set': dict(tr='kurmak, ayarlamak / hazır (all set)', ac="set an alarm = alarm kurmak · Are you all set? = Her şey tamam mı? Hazır mısınız? (garson, kasiyer çok sorar) · You're all set = İşleminiz tamam · settings = ayarlar (telefonda). Geçmişi de set.",
                cek='sets · set (kurdu) · settings (ayarlar)', bic='sets setting settings',
                kal=[("You're all [set].", 'İşleminiz tamam. / Her şey hazır.', ['sets', 'setting']),
                     ("I'll [set] an alarm.", 'Alarm kurayım.', ['sets', 'setting'])]),
    'everybody': dict(tr='herkes', ac='everyone ile aynı anlam. Fiil tekil gelir: Everybody is here = Herkes burada.',
                      kar=['all', 'every'],
                      kal=[('Hi, [everybody]!', 'Herkese merhaba!', ['every', 'some']),
                           ('Where is [everybody]?', 'Herkes nerede?', ['every', 'any'])]),
    'close': dict(tr='kapatmak, kapanmak', ac='closed = kapalı (dükkân kapısında yazar). Yakın anlamında da kullanılır ama o zaman s ile okunur: close to the hotel = otele yakın ("klous", /kloʊs/).',
                  cek='closes · closed (kapalı) · closing', bic='closes closed closing', kar=['off'],
                  kal=[('What time do you [close]?', 'Saat kaçta kapatıyorsunuz?', ['closed', 'closes']),
                       ('Please [close] the door.', 'Lütfen kapıyı kapatın.', ['closed', 'closes'])]),
    'fact': dict(tr='gerçek, olgu / aslında (in fact)', ac="in fact = aslında, hatta (söyleneni güçlendirir): It's good. In fact, it's great! = İyi. Hatta harika! · That's a fact = Bu bir gerçek.",
                 cek='facts', bic='facts', kar=['real', 'actually'],
                 kal=[("That's a [fact].", 'Bu bir gerçek.', ['facts', 'real']),
                      ("In [fact], it's really good.", 'Hatta gerçekten çok iyi.', ['facts', 'thing'])]),
    'though': dict(tr='gerçi, ama / -e rağmen (even though)', ac="Konuşmada çoğu zaman cümle sonunda: It's nice, though = Güzel ama (gerçi). even though = -e rağmen. through (içinden) ve thought (düşündü) ile karıştırma; gh okunmaz: \"dou\".",
                   kar=['but', 'still', 'anyway'],
                   kal=[("It's nice, [though].", 'Gerçi güzel. / Güzel ama.', ['through', 'thought']),
                        ('Thanks, [though].', 'Ama yine de sağ ol.', ['through', 'thought'])]),
    'deal': dict(tr='anlaşma / ilgilenmek (deal with)', ac="It's a deal! / Deal! = Anlaştık! · a good deal = iyi fiyat, kârlı alışveriş · No big deal = Önemli değil, dert etme · I'll deal with it = Ben hallederim. Düzensiz: dealt (\"delt\").",
                 cek='deals · dealt', bic='deals dealt dealing',
                 kal=[("It's a [deal]!", 'Anlaştık!', ['deals', 'dealt']),
                      ('No big [deal].', 'Önemli değil. / Dert etme.', ['dealt', 'dealing'])]),

    # ---------------- Gün 20 ----------------
    'head': dict(tr='baş, kafa / yönelmek (head to)', ac="headache = baş ağrısı · head to / be heading to = …-e gitmek (yolda): We're heading home = Eve gidiyoruz · head office = merkez ofis.",
                 cek='heads · heading · headache (baş ağrısı)', bic='heads headed heading headache', kar=['go'],
                 kal=[('I have a [headache].', 'Başım ağrıyor.', ['heads', 'headed']),
                      ('Where are you [heading]?', 'Nereye gidiyorsunuz?', ['head', 'heads'])]),
    'plan': dict(tr='plan / planlamak', ac='plan to = …-meyi planlamak: We plan to stay = Kalmayı düşünüyoruz · Any plans tonight? = Bu akşam bir planın var mı? · Change of plans = Plan değişti.',
                 cek='plans · planned · planning', bic='plans planned planning',
                 kal=[('What are your [plans]?', 'Planların ne?', ['plan', 'planned']),
                      ('We [plan] to stay a week.', 'Bir hafta kalmayı düşünüyoruz.', ['plans', 'planning'])]),
    'half': dict(tr='yarım, yarı', ac="half an hour = yarım saat · half price = yarı fiyatına · l okunmaz: \"hef\". Saatte buçuk için Amerika'da çoğu zaman thirty denir: nine thirty = dokuz buçuk.",
                 cek='halves (yarılar)', bic='halves',
                 kal=[('[Half] an hour.', 'Yarım saat.', ['Halves', 'Both']),
                      ("It's [half] price.", 'Yarı fiyatına.', ['halves', 'both'])]),
    'world': dict(tr='dünya', ac="all over the world = bütün dünyada · It's a small world! = Dünya küçük! (tanıdık biriyle beklenmedik karşılaşınca) · word (kelime) ile karıştırma.",
                  cek='worlds', bic='worlds',
                  kal=[("It's a small [world]!", 'Dünya küçük!', ['worlds', 'would']),
                       ("It's the best in the [world].", 'Dünyanın en iyisi.', ['worlds', 'would'])]),
    'each': dict(tr='her biri / tanesi', ac='five dollars each = tanesi beş dolar · each one = her biri · each other = birbiri: We know each other = Birbirimizi tanıyoruz.',
                 kar=['every', 'one'],
                 kal=[('How much is [each] one?', 'Tanesi ne kadar?', ['all', 'both']),
                      ('We know [each] other.', 'Birbirimizi tanıyoruz.', ['every', 'all'])]),
    'side': dict(tr='taraf, yan', ac='on this side = bu tarafta · on the other side = öbür tarafta · on the side = ayrı tabakta (sos, garnitür) · side effect = yan etki (ilaç).',
                 cek='sides (taraflar)', bic='sides sided', kar=['by', 'next'],
                 kal=[('Which [side] is it on?', 'Hangi tarafta?', ['sides', 'sided']),
                      ('Sauce on the [side], please.', 'Sos ayrı gelsin, lütfen.', ['sided', 'part'])]),
    'ago': dict(tr='… önce (geçmişte)', ac='Süreden sonra gelir: two days ago = iki gün önce · a long time ago = uzun zaman önce · How long ago? = Ne kadar önce? Bir olaydan önce için before.',
                kar=['before', 'first'],
                kal=[('About an hour [ago].', 'Yaklaşık bir saat önce.', ['once', 'yet']),
                     ('I arrived two days [ago].', 'İki gün önce geldim.', ['once', 'ever'])]),
    'pick': dict(tr='seçmek / almak (pick up)', ac="pick up = (birini arabayla) almak, (bir şeyi) teslim almak: I'll pick you up = Seni alırım · pick = seçmek: You pick = Sen seç.",
                 cek='picks · picked · picking', bic='picks picked picking', kar=['get', 'take', 'buy'],
                 kal=[('Can you [pick] me up?', 'Beni (arabayla) alabilir misin?', ['picks', 'picked']),
                      ('You [pick].', 'Sen seç.', ['picks', 'picking'])]),
    'far': dict(tr='uzak', ac="How far is it? = Ne kadar uzak? · not far = uzak değil · So far, so good = Şimdilik her şey yolunda. Yakın: near.",
                cek='farther · farthest (daha uzak, en uzak)', bic='farther farthest further furthest', kar=['away'],
                kal=[('How [far] is it?', 'Ne kadar uzak?', ['away', 'farther']),
                     ('So [far], so good.', 'Şimdilik her şey yolunda.', ['long', 'much'])]),
    'tomorrow': dict(tr='yarın', ac='tomorrow morning = yarın sabah · the day after tomorrow = öbür gün · See you tomorrow! = Yarın görüşürüz!',
                     kal=[('See you [tomorrow]!', 'Yarın görüşürüz!', ['morning', 'night']),
                          ('Can I come back [tomorrow]?', 'Yarın tekrar gelebilir miyim?', ['morning', 'night'])]),
    'important': dict(tr='önemli', ac="It's very important = Çok önemli · the most important thing = en önemli şey. \"Önemli değil\" derken çoğu zaman It doesn't matter denir.",
                      kar=['matter'],
                      kal=[("It's very [important].", 'Çok önemli.', ['matter', 'interest']),
                           ('I have an [important] meeting.', 'Önemli bir toplantım var.', ['matter', 'interested'])]),
    'couple': dict(tr='çift / birkaç (a couple of)', ac='a couple of days = birkaç (iki-üç) gün · a couple = (sevgili, evli) çift: a married couple = evli çift. ou burada "a" okunur: "kapıl".',
                   cek='couples (çiftler)', bic='couples', kar=['few', 'two', 'both'],
                   kal=[('Give me a [couple] of minutes.', 'Bana birkaç dakika verin.', ['few', 'couples']),
                        ("We're a married [couple].", 'Evli bir çiftiz.', ['couples', 'two'])]),
    'until': dict(tr='-e kadar (zaman)', ac="until ten = saat ona kadar · until tomorrow = yarına kadar · Konuşmada kısası till de denir.",
                  kar=['as', 'to'],
                  kal=[("We're open [until] ten.", 'Saat ona kadar açığız.', ['while', 'than']),
                       ('Wait [until] tomorrow.', 'Yarına kadar bekle.', ['while', 'than'])]),
    'stand': dict(tr='ayakta durmak / dayanmak (can\'t stand)', ac="stand in line = sırada beklemek · stand up = ayağa kalkmak · I can't stand it = Buna dayanamıyorum. Düzensiz: stood (durdu).",
                  cek='stands · stood (durdu)', bic='stands stood standing', kar=['stop'],
                  kal=[('Please [stand] in line.', 'Lütfen sıraya girin.', ['stood', 'stands']),
                       ("I can't [stand] it.", 'Buna dayanamıyorum.', ['stood', 'stands'])]),
    'high': dict(tr='yüksek', ac='high price = yüksek fiyat · high fever = yüksek ateş · high school = lise · gh okunmaz: "hay". İnsan boyu için tall.',
                 cek='higher · highest', bic='higher highest highs',
                 kal=[('I have a [high] fever.', 'Yüksek ateşim var.', ['highs', 'highest']),
                      ('The price is too [high].', 'Fiyat çok yüksek.', ['highs', 'highest'])]),
}

# Okunuşu düzeltilerek üretilecek kayıtlar (ses motoru yanlış okuyor). Anahtar: kalıbın tam metni ya da "w:<kelime>".
# close: ses motoru kelimeyi tek başına "yakın" okunuşuyla (klˈoʊs) veriyor; öğretilen /kloʊz/ (fiil: kapatmak). Kalıplarda gen.py
# phon_final() bu düzeltmeyi zaten her kayda uyguluyor; kelimenin kendi kaydında beklenen okunuş da düzeltilsin diye 'w:close'.
PHON = {
    'w:close': [('klˈoʊs', 'klˈoʊz')],
}
