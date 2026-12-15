"""Gün 25–26 (sıra 361–390) içeriği — tek sohbet dalı, 15 Aralık 2026.

Biçim gun01_02.py … gun23_24.py ile aynı (tr, ac, cek, bic, kal, kar). SIRA: liste sırası korundu.
Boşluk sorularının yanlış seçenekleri yalnız Gün 1–24'ten, aynı günde daha önce tanıtılan kelimelerden ya da kartın kendi biçimlerinden seçildi.
Daha önce kullanılmış kalıplar (How do I turn on the lights?, Fifty percent off., Get well soon., As soon as possible., I hope you feel
better soon., It's a small world!, Does the train run at night?, Do I need to change trains?) tekrar edilmedi.
Doğru cümle çıkaran seçeneklerden kaçınıldı: isim boşluklarında başka isim yok (her isim doğru cümle kurar: "This is my baby.", "Is there
a small discount?"), yerine sıfat / zarf ya da kartın kendi biçimi kondu; "It tastes funny." sorusunda funnier yok; "Perhaps another time."
ve "Perhaps you're right." sorularında Maybe / Probably yok; "A small coffee, please." sorusunda smaller yok; "I fell down the stairs."
sorusunda fall yok (geniş zamanla doğru); "My parents are from Turkey." sorusunda family yok; "I wonder why." sorusunda wondered yok;
"Certainly not!" sorusunda Perhaps / Probably yok; "It's sold out." sorusunda selling yok; "Whether you like it or not." sorusunda
Either yok ("Either you like it or not" doğru); sayı kalıplarında (twelve) başka sayı yok, yalnız one / a (çoğul isimle yanlış);
"Do you want to play a game?" sorusunda isim yok; "Which platform is the train on?" sorusunda isim yok.
İkinci okuma (ayrı geçiş, 60 kalıp ve 120 yanlış seçenek tek tek cümleye konarak): 4 düzeltme — "Perhaps you're right." sorusunda
Exactly çıkarıldı (virgülle "Exactly, you're right." söylenir) → Without; "See you soon!" ve "I'll be back soon." sorularında sooner
çıkarıldı ("I'll be back sooner." doğru) → soonest; "Are you going to the party?" sorusunda parties çıkarıldı (doğru cümle) → soon.
Ses denetiminde 1 kalıp takıldı: "Walk along this street." erkek seste üç hızda da "Walk along the street." duyuldu (this + street
birleşiyor) → "Walk along the river."; yayınlanmamış 1528 numarası yeni kalıba verildi (audiomap.json).
kar: Türkçesi eski bir kelimeyle çok yakın olanlar (percent ↔ hundred "yüz"; perhaps ↔ maybe / probably "belki"; finish ↔ end "bitmek";
father ↔ dad "baba"; small ↔ little "küçük"; kill ↔ die "ölmek"; begin ↔ start "başlamak"; certainly ↔ sure / course "tabii";
rather ↔ quite / pretty "oldukça"; along ↔ with / together "birlikte"; expect ↔ wait "beklemek", hope "ummak", guess "tahmin";
whether ↔ if; save ↔ keep "saklamak"; sense ↔ mean "anlam", feel "his", mind; issue ↔ problem "sorun", matter / point "mesele").
Tur denetimi (bir tur = sıradaki 3 kelime): aynı turda kar çifti ya da aynı okunuşlu iki kelime yok.
"""

SIRA = {
    25: ['light', 'funny', 'percent', 'paper', 'perhaps', 'finish', 'soon', 'father', 'small', 'kill', 'wear', 'begin', 'fall', 'party', 'parent'],
    26: ['wonder', 'student', 'certainly', 'top', 'sell', 'rather', 'along', 'expect', 'whether', 'twelve', 'game', 'save', 'sense', 'issue', 'train'],
}

K = {
    # ---------------- Gün 25 ----------------
    'light': dict(tr='ışık / hafif', ac="turn on / off the light = ışığı açmak / kapatmak · traffic light = trafik ışığı · green light = yeşil ışık. Sıfat olarak \"hafif\" (karşıtı heavy) ve \"açık renk\": a light bag = hafif çanta · light blue = açık mavi.",
                  cek='lights · lighter (daha hafif)', bic='lights lighter lightest lighting lit',
                  kal=[("The [light] doesn't work.", 'Işık çalışmıyor. (otelde)', ['lights', 'lit']),
                       ("It's very [light].", 'Çok hafif.', ['lights', 'lighting'])]),
    'funny': dict(tr='komik / tuhaf', ac="That's funny = Çok komik · a funny story = komik bir hikâye. \"Tuhaf, garip\" anlamı da var: It smells funny = Tuhaf kokuyor · I feel funny = Kendimi tuhaf hissediyorum. fun (eğlence) ile karıştırma: It was fun = Eğlenceliydi.",
                  cek='funnier · funniest', bic='funnier funniest',
                  kal=[("That's so [funny]!", 'Çok komik!', ['funnier', 'funniest']),
                       ('It tastes [funny].', 'Tadı tuhaf.', ['funniest', 'happy'])]),
    'percent': dict(tr='yüzde', ac="Sayıdan sonra gelir, çoğul eki almaz: ten percent = yüzde on · fifty percent off = yüzde elli indirim. Amerika'da restoranda yüzde 15–20 bahşiş (tip) beklenir. Vurgu sonda: \"pırSENT\".",
                    kar=['hundred'],
                    kal=[('A twenty [percent] tip is normal.', 'Yüzde yirmi bahşiş normaldir.', ['percents', 'hundred']),
                         ("I'm a hundred [percent] sure.", 'Yüzde yüz eminim.', ['percents', 'thousand'])]),
    'paper': dict(tr='kâğıt / evrak (papers)', ac="a piece of paper = bir kâğıt (\"a paper\" denmez) · toilet paper = tuvalet kâğıdı · paper bag = kâğıt torba · papers = evrak, belgeler · the paper = gazete.",
                  cek='papers (evrak, belgeler)', bic='papers papered papering',
                  kal=[('Can I have a piece of [paper]?', 'Bir kâğıt alabilir miyim?', ['papers', 'papered']),
                       ('Is there any toilet [paper]?', 'Tuvalet kâğıdı var mı?', ['papers', 'papered'])]),
    'perhaps': dict(tr='belki (daha resmî)', ac="maybe ile aynı anlamda; biraz daha kibar ve resmî, yazıda daha sık. Günlük konuşmada Amerikalılar çoğu zaman maybe der. Vurgu sonda: \"pırHEPS\".",
                    kar=['maybe', 'probably'],
                    kal=[('[Perhaps] another time.', 'Belki başka zaman.', ['Exactly', 'Already']),
                         ("[Perhaps] you're right.", 'Belki haklısınız.', ['Already', 'Without'])]),
    'finish': dict(tr='bitirmek, bitmek', ac="Are you finished? = Bitirdiniz mi? (garson tabağı alırken sorar) · I'm finished = Bitirdim · finish work = işi bitirmek · Let me finish = Bitireyim, sözümü kesme. -ing ile: finish eating = yemeği bitirmek.",
                   cek='finishes · finished · finishing', bic='finishes finished finishing', kar=['end'],
                   kal=[('Are you [finished]?', 'Bitirdiniz mi? (garson sorar)', ['finish', 'finishes']),
                        ('What time do you [finish]?', 'İşiniz saat kaçta bitiyor?', ['finishes', 'finished'])]),
    'soon': dict(tr='yakında, birazdan', ac="See you soon = Yakında görüşürüz · as soon as possible = mümkün olduğunca çabuk (yazıda ASAP) · sooner or later = er ya da geç · How soon? = Ne kadar çabuk?",
                 cek='sooner · soonest', bic='sooner soonest',
                 kal=[('See you [soon]!', 'Yakında görüşürüz!', ['soonest', 'ago']),
                      ("I'll be back [soon].", 'Birazdan dönerim.', ['soonest', 'ago'])]),
    'father': dict(tr='baba (daha resmî)', ac="dad'in resmî hali; formlarda ve resmî konuşmada father geçer: father's name = baba adı. Günlük konuşmada dad denir. th titreşimlidir: dilin ucu dişlerin arasında.",
                   cek='fathers', bic='fathers', kar=['dad'],
                   kal=[('This is my [father].', 'Bu benim babam.', ['fathers', 'happy']),
                        ("What's your [father]'s name?", 'Babanızın adı ne? (formlarda sorulur)', ['fathers', 'happy'])]),
    'small': dict(tr='küçük (boyut, beden)', ac="Boyut ve beden söylerken: small / medium / large = küçük / orta / büyük boy · It's too small = Çok küçük · a small coffee = küçük boy kahve. little daha çok sevimlilik ya da \"biraz\" anlamı taşır.",
                  cek='smaller · smallest', bic='smaller smallest', kar=['little'],
                  kal=[("It's too [small] for me.", 'Bana çok küçük.', ['smaller', 'smallest']),
                       ('A [small] coffee, please.', 'Küçük boy kahve, lütfen.', ['smallest', 'soon'])]),
    'kill': dict(tr='öldürmek', ac="Günlük konuşmada abartı için çok geçer: My feet are killing me = Ayaklarım çok ağrıyor · kill time = vakit öldürmek · You're killing me! = Beni öldüreceksin! (gülerken) · It won't kill you = Bir şey olmaz.",
                 cek='kills · killed · killing', bic='kills killed killing', kar=['die'],
                 kal=[('My feet are [killing] me.', 'Ayaklarım çok ağrıyor. (deyim)', ['kill', 'killed']),
                      ("It won't [kill] you.", 'Bir şey olmaz, ölmezsin. (deyim)', ['kills', 'killed'])]),
    'wear': dict(tr='giymek, takmak', ac="Giysi, gözlük, takı, kemer için tek fiil: wear a coat = palto giymek · wear glasses = gözlük takmak · wear a seat belt = emniyet kemeri takmak. Geçmişi wore. where (nerede) ile aynı okunur.",
                 cek='wears · wore (giydi) · wearing', bic='wears wore worn wearing',
                 kal=[('What should I [wear]?', 'Ne giymeliyim?', ['wears', 'wore']),
                      ('Please [wear] your seat belt.', 'Lütfen emniyet kemerinizi takın.', ['wears', 'wearing'])]),
    'begin': dict(tr='başlamak (daha resmî)', ac="start ile aynı anlamda, biraz daha resmî: The movie begins at eight = Film sekizde başlıyor. Geçmişi began. beginning = başlangıç: in the beginning = başlangıçta. Vurgu sonda: \"biGİN\".",
                  cek='begins · began (başladı) · beginning', bic='begins began begun beginning', kar=['start'],
                  kal=[('When does it [begin]?', 'Ne zaman başlıyor?', ['begins', 'began']),
                       ('The show [begins] at eight.', 'Gösteri sekizde başlıyor.', ['begin', 'beginning'])]),
    'fall': dict(tr='düşmek / sonbahar', ac="fall down = yere düşmek · Geçmişi fell: I fell = Düştüm · fall asleep = uykuya dalmak · fall in love = âşık olmak. Amerika'da fall \"sonbahar\" demektir (Britanya'da autumn): in the fall = sonbaharda.",
                 cek='falls · fell (düştü) · falling', bic='falls fell fallen falling',
                 kal=[("Be careful, don't [fall].", 'Dikkat et, düşme.', ['falls', 'fell']),
                      ('I [fell] down the stairs.', 'Merdivenden düştüm.', ['falls', 'falling'])]),
    'party': dict(tr='parti / grup (restoranda)', ac="birthday party = doğum günü partisi · have a party = parti vermek. Restoranda \"grup\" demektir: How many in your party? = Kaç kişisiniz? · a party of four = dört kişilik grup. Amerikan okunuşunda t yumuşar: \"pardi\".",
                  cek='parties', bic='parties',
                  kal=[('Are you going to the [party]?', 'Partiye gidiyor musun?', ['funny', 'soon']),
                       ('A [party] of four, please.', 'Dört kişiyiz, lütfen. (restoranda)', ['parties', 'funny'])]),
    'parent': dict(tr='anne ya da baba, ebeveyn', ac="a parent = anne ya da baba; parents = anne ve baba birlikte: my parents = annemle babam. Formlarda parent's name = veli adı. Akraba için relative denir; parent yalnız anne-babadır.",
                   cek='parents (anne ve baba)', bic='parents parenting',
                   kal=[('My [parents] are from Turkey.', 'Annemle babam Türkiyeli.', ['parent', 'parenting']),
                        ('Are you a [parent]?', 'Çocuğunuz var mı? (anne ya da baba mısınız?)', ['parents', 'parenting'])]),

    # ---------------- Gün 26 ----------------
    'wonder': dict(tr='merak etmek / acaba (I wonder)', ac="I wonder … = Acaba …: I wonder where it is = Acaba nerede · I was wondering if … = Acaba … (çok kibar rica) · No wonder! = Şaşmamalı! wander (dolaşmak) ile karıştırma.",
                   cek='wonders · wondered · wondering', bic='wonders wondered wondering',
                   kal=[('I [wonder] why.', 'Acaba neden?', ['wonders', 'wondering']),
                        ('I was [wondering] if you could help.', 'Acaba yardım edebilir misiniz? (çok kibar)', ['wonder', 'wondered'])]),
    'student': dict(tr='öğrenci', ac="student discount = öğrenci indirimi · student ID = öğrenci kimliği · student visa = öğrenci vizesi · I'm a student = Öğrenciyim. Amerikan okunuşu \"stuudınt\".",
                    cek='students', bic='students',
                    kal=[("I'm a [student].", 'Öğrenciyim.', ['students', 'funny']),
                         ('Is there a [student] discount?', 'Öğrenci indirimi var mı?', ['students', 'soon'])]),
    'certainly': dict(tr='kesinlikle / elbette', ac="Kibar bir \"evet, tabii\" olarak da söylenir: Certainly! = Elbette! (garson, resepsiyon görevlisi) · Certainly not = Kesinlikle hayır · I certainly hope so = Kesinlikle öyle umuyorum.",
                      kar=['sure', 'course'],
                      kal=[('I [certainly] hope so.', 'Kesinlikle öyle umuyorum.', ['ago', 'soon']),
                           ('[Certainly] not!', 'Kesinlikle hayır!', ['Exactly', 'Already'])]),
    'top': dict(tr='üst, tepe / en üst', ac="at the top = en üstte · the top floor = en üst kat · on top of … = …-in üstünde. Giyimde top \"üst\" demektir (tişört, bluz). topping = pizzanın ya da dondurmanın üstüne konan malzeme.",
                cek='tops', bic='tops topped topping toppings',
                kal=[("It's on the [top] floor.", 'En üst katta.', ['tops', 'topping']),
                     ("It's at the [top] of the hill.", 'Tepenin en üstünde.', ['tops', 'topped'])]),
    'sell': dict(tr='satmak', ac="Do you sell …? = … satıyor musunuz? · Geçmişi sold · sold out = tükendi, bilet kalmadı · for sale = satılık · on sale = indirimde.",
                 cek='sells · sold (sattı) · selling', bic='sells sold selling',
                 kal=[('Do you [sell] umbrellas?', 'Şemsiye satıyor musunuz?', ['sells', 'sold']),
                      ("It's [sold] out.", 'Tükendi, kalmadı.', ['sell', 'sells'])]),
    'rather': dict(tr="tercih ederim (I'd rather) / oldukça", ac="I'd rather … = …-yi tercih ederim: I'd rather walk = Yürümeyi tercih ederim · I'd rather not = İstemem (kibar ret) · rather than = … yerine. \"Oldukça\" anlamı da var: rather cold = oldukça soğuk.",
                   kar=['quite', 'pretty'],
                   kal=[("I'd [rather] stay here.", 'Burada kalmayı tercih ederim.', ['quite', 'either']),
                        ("I'd [rather] not.", 'İstemem. (kibar ret)', ['quite', 'such'])]),
    'along': dict(tr='boyunca / birlikte (come along)', ac="along the river = nehir boyunca · walk along the street = cadde boyunca yürümek. come along = birlikte gelmek: Come along! = Sen de gel! · get along = iyi geçinmek · along with = ile birlikte.",
                  kar=['with', 'together'],
                  kal=[('Can I come [along]?', 'Ben de gelebilir miyim?', ['since', 'than']),
                       ('Walk [along] the river.', 'Nehir boyunca yürü.', ['since', 'without'])]),
    'expect': dict(tr='beklemek, ummak (olmasını)', ac="Bir şeyin olmasını beklemek: I didn't expect that = Bunu beklemiyordum · I expect so = Sanırım öyle · be expecting (a baby) = bebek beklemek. Birini ya da otobüsü beklemek ise wait for.",
                   cek='expects · expected · expecting', bic='expects expected expecting', kar=['wait', 'hope', 'guess'],
                   kal=[("I didn't [expect] that.", 'Bunu beklemiyordum.', ['expects', 'expected']),
                        ("We're [expecting] a baby.", 'Bebek bekliyoruz.', ['expect', 'expected'])]),
    'whether': dict(tr='olup olmadığı', ac="\"… olup olmadığını\" demektir; konuşmada çoğu zaman yerine if söylenir: I don't know whether (if) it's open = Açık olup olmadığını bilmiyorum · whether … or not = … olsa da olmasa da. weather (hava durumu) ile aynı okunur.",
                    kar=['if'],
                    kal=[("I don't know [whether] it's open.", 'Açık olup olmadığını bilmiyorum.', ['either', 'rather']),
                         ('[Whether] you like it or not.', 'Hoşuna gitse de gitmese de.', ['Rather', 'Along'])]),
    'twelve': dict(tr='on iki', ac="eleven = on bir, twelve = on iki, thirteen = on üç. twelve o'clock = saat on iki · twelve noon = öğlen on iki · twelfth = on ikinci. twenty (yirmi) ile karıştırma.",
                   cek='twelfth (on ikinci)', bic='twelfth twelves',
                   kal=[("It's [twelve] dollars.", 'On iki dolar.', ['one', 'a']),
                        ('I slept [twelve] hours.', 'On iki saat uyudum.', ['one', 'a'])]),
    'game': dict(tr='oyun / maç', ac="play a game = oyun oynamak · video game = video oyunu. Amerika'da spor karşılaşmasına da game denir: a baseball game = beyzbol maçı · What's the score? = Maç kaç kaç?",
                 cek='games', bic='games gamed gaming',
                 kal=[('What time is the [game]?', 'Maç saat kaçta?', ['games', 'gaming']),
                      ('Do you want to play a [game]?', 'Oyun oynamak ister misin?', ['games', 'gamed'])]),
    'save': dict(tr='biriktirmek, kaydetmek / kurtarmak', ac="save money = para biriktirmek, tasarruf etmek · save time = zaman kazanmak · save a seat = yer tutmak · save a file = dosyayı kaydetmek · You saved my life = Hayatımı kurtardın.",
                 cek='saves · saved · saving', bic='saves saved saving savings', kar=['keep'],
                 kal=[('Can you [save] my seat?', 'Yerimi tutar mısınız?', ['saves', 'saved']),
                      ("I'm [saving] money for a trip.", 'Bir yolculuk için para biriktiriyorum.', ['save', 'saved'])]),
    'sense': dict(tr='mantık, anlam (make sense) / duyu', ac="make sense = mantıklı, anlaşılır olmak: That makes sense = Mantıklı, anladım · It doesn't make sense = Mantıklı değil. common sense = sağduyu · sense of humor = espri anlayışı. since (-den beri) ile karıştırma.",
                  cek='senses', bic='senses sensed sensing', kar=['mean', 'feel', 'mind'],
                  kal=[('That makes [sense].', 'Mantıklı. / Anladım.', ['senses', 'sensed']),
                       ("It doesn't make any [sense].", 'Hiç mantıklı değil.', ['senses', 'sensing'])]),
    'issue': dict(tr='sorun, konu', ac="problem'in daha kibar, resmî hali; görevliler sık kullanır: There's an issue with your booking = Rezervasyonunuzda bir sorun var · No issue = Sorun yok. Fiil olarak \"vermek, düzenlemek\": issue a ticket = bilet kesmek.",
                  cek='issues', bic='issues issued issuing', kar=['problem', 'matter', 'point'],
                  kal=[('Is there an [issue]?', 'Bir sorun mu var?', ['issues', 'issued']),
                       ("There's an [issue] with my card.", 'Kartımla ilgili bir sorun var.', ['issues', 'issuing'])]),
    'train': dict(tr='tren / antrenman yapmak', ac="train station = tren istasyonu · by train = trenle · get on / off the train = trene binmek / inmek · platform = peron. Fiil olarak \"eğitmek, antrenman yapmak\": I train every day = Her gün antrenman yaparım.",
                  cek='trains', bic='trains trained training',
                  kal=[('Where is the [train] station?', 'Tren istasyonu nerede?', ['trains', 'trained']),
                       ('Which platform is the [train] on?', 'Tren hangi peronda?', ['trains', 'trained'])]),
}

PHON = {}
