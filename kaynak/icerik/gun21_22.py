"""Gün 21–22 (sıra 301–330) içeriği — tek sohbet dalı, 12 Aralık 2026.

Biçim gun01_02.py … gun19_20.py ile aynı (tr, ac, cek, bic, kal, kar). SIRA: liste sırası korundu.
Boşluk sorularının yanlış seçenekleri yalnız Gün 1–20'den, aynı günde daha önce tanıtılan kelimelerden ya da kartın kendi biçimlerinden seçildi.
Daha önce kullanılmış kalıplar ([The] check, please., Let me check., I'd like to check out., Please wait while I check., Check-in is at three
thirty., Please close the door., Go through that door., It's the second door on the left., Help yourself., Children under five are free.,
Please stand in line., I lost my phone., Can I have your phone number?, We've already ordered.) tekrar edilmedi.
Doğru cümle çıkaran seçeneklerden kaçınıldı: "Can I use your phone?" sorusunda phones yok ("your phones" doğru), "Can we get the check?"
sorusunda checks yok ("separate checks" gibi doğru), "Don't leave without me" sorusunda with yok, "I've been here since nine" sorusunda for
ve until yok ("for nine [days]" doğru okunabiliyor), "Since when?" sorusunda For / Until yok (ikisi de doğru soru), "This is my mother"
sorusunda dad yok, "That sounds good" / "How does that sound?" dışında Sounded / Sounding kurulmadı ("Sounded great!" kısaltma olarak doğru),
"What exactly do you mean?" sorusunda actually / really yok, "What's the reason?" kurulmadı ("What's the reasons?" konuşmada duyuluyor,
reasoning doğru), "For some reason" sorusunda reasons yok ("for some reasons" doğru), "It's easy to find" sorusunda hard / easier /
easiest yok, "Take it easy" sorusunda easier / hard / easily yok ("take it easier", "take it hard" doğru), "I passed the test" kurulmadı
(tests ile de doğru), "It's under the table" sorusunda over / on / in / off yok, "It's under my name" sorusunda over yok, "What's the
answer?" kurulmadı (question ile doğru), "I forgot my key" sorusunda forget yok ("I forget my key" geniş zamanla doğru), "Take care of
yourself" / "Enjoy yourself!" sorularında yourselves ve yours yok (ikisi de doğru cümle kurar), "It's between …" sorusunda with ve through yok ("through the bank" yol tarifinde doğru okunabiliyor),
"That's true" / "Is it true?" sorularında right, real, two, truer yok, "I miss you" sorusunda missed yok, "I missed my flight" sorusunda
miss yok, "This is my younger brother" kurulmadı (young / youngest ile de doğru), "It's a business trip" sorusunda work yok ("work trip"
doğru).
İkinci okuma (ayrı geçiş, 60 kalıp ve 120 yanlış seçenek tek tek cümleye konarak): 4 düzeltme — "Since when?" sorusunda Than çıkarıldı
("Than when?" karşılaştırmadan sonra doğru bir soru: "Ucuzladı." "Neye göre, ne zamana göre?") → Already; "Nobody's answering." → "Nobody is
answering." (yanlış seçenekler "Nobody's answer." biçiminde iyelik okunabiliyordu); "It's between the bank and the hotel" sorusunda through
çıkarıldı → into, than; business açıklamasındaki okunuş notu düzeltildi (u "i" okunur, i okunmaz; önceki not yanlıştı).
kar: Türkçesi eski bir kelimeyle çok yakın olanlar (such ↔ so/very "öyle, çok", sound ↔ seem "gibi …", since ↔ from "-den",
business ↔ work/job "iş", reason ↔ why "neden", line ↔ turn "sıra", person ↔ people, yourself ↔ own "kendi", between ↔ through
"arasında", true ↔ right/real "doğru, gerçek", able ↔ can/could "-ebilmek").
"""

SIRA = {
    21: ['such', 'listen', 'sound', 'without', 'since', 'phone', 'business', 'door', 'mother', 'exactly', 'reason', 'easy', 'check', 'worry', 'test'],
    22: ['person', 'under', 'line', 'answer', 'build', 'forget', 'order', 'yourself', 'between', 'drive', 'true', 'able', 'miss', 'young', 'cut'],
}

K = {
    # ---------------- Gün 21 ----------------
    'such': dict(tr='öyle, böyle / çok (such a)', ac="such a + isim: such a nice day = öyle güzel bir gün, ne güzel bir gün · such as = gibi, örneğin · no such … = öyle bir … yok. so ile farkı: so nice (çok güzel), such a nice day (öyle güzel bir gün).",
                 kar=['so', 'very'],
                 kal=[("You've been [such] a help.", 'Çok yardımcı oldunuz.', ['so', 'very']),
                      ("It's [such] a nice day!", 'Ne güzel bir gün!', ['much', 'too'])]),
    'listen': dict(tr='dinlemek', ac="listen to … = …-i dinlemek (to gelir): listen to music = müzik dinlemek · Listen! = Dinle! / Bak! (söze başlarken). t okunmaz: \"lisın\". Kulağa kendiliğinden gelen ses için hear (duymak).",
                   cek='listens · listened · listening', bic='listens listened listening',
                   kal=[('[Listen] to me.', 'Beni dinle.', ['Hear', 'Listens']),
                        ("I'm [listening].", 'Dinliyorum.', ['listen', 'listens'])]),
    'sound': dict(tr='ses / kulağa … gelmek', ac="That sounds good = Kulağa iyi geliyor, olur · Sounds great! = Harika, olur! (bir öneriye) · How does that sound? = Nasıl, uyar mı? · I heard a sound = Bir ses duydum.",
                  cek='sounds · sounded', bic='sounds sounded sounding', kar=['seem'],
                  kal=[('That [sounds] good.', 'Kulağa iyi geliyor. / Olur.', ['sound', 'sounding']),
                       ('How does that [sound]?', 'Nasıl, uyar mı? (bir öneriden sonra)', ['sounds', 'sounding'])]),
    'without': dict(tr='-siz, -sız / olmadan', ac="without ice = buzsuz · without sugar = şekersiz · without me = bensiz · Karşıtı with (ile, -li). th burada yumuşak (ð): \"uidaut\".",
                    kal=[('[Without] ice, please.', 'Buzsuz, lütfen.', ['Through', 'Than']),
                         ("Don't leave [without] me!", 'Bensiz gitmeyin!', ['than', 'until'])]),
    'since': dict(tr='-den beri, -dan beri', ac="since nine = dokuzdan beri · since Monday = pazartesiden beri · Since when? = Ne zamandan beri? Süre söylenirken for: for two hours = iki saattir. Bazen \"madem, çünkü\" anlamında da gelir.",
                  kar=['from'],
                  kal=[("I've been here [since] nine.", 'Dokuzdan beri buradayım.', ['ago', 'than']),
                       ('[Since] when?', 'Ne zamandan beri?', ['Ago', 'Already'])]),
    'phone': dict(tr='telefon', ac="phone number = telefon numarası · on the phone = telefonda · cell phone = cep telefonu (Amerika) · My phone is dead = Telefonumun şarjı bitti. ph = f: \"foun\".",
                  cek='phones · phoned (telefon etti)', bic='phones phoned phoning',
                  kal=[('My [phone] is dead.', 'Telefonumun şarjı bitti.', ['phones', 'phoned']),
                       ('Can I use your [phone]?', 'Telefonunuzu kullanabilir miyim?', ['phoned', 'phoning'])]),
    'business': dict(tr='iş, ticaret / işletme', ac="on business = iş için · business trip = iş seyahati · business card = kartvizit · business hours = çalışma saatleri · Pasaport kontrolünde sorulur: Business or pleasure? = İş mi, gezi mi? Yazıldığı gibi okunmaz: u \"i\" okunur, i hiç okunmaz: \"biznıs\".",
                     cek='businesses (işletmeler)', bic='businesses', kar=['work', 'job'],
                     kal=[("I'm here on [business].", 'İş için buradayım.', ['businesses', 'job']),
                          ("It's a [business] trip.", 'İş seyahati.', ['businesses', 'buy'])]),
    'door': dict(tr='kapı', ac="front door = ön kapı, giriş · next door = hemen yan taraf, yan daire · Kapı üstünde: PUSH = itiniz, PULL = çekiniz. Amerikan r'si: \"dor\".",
                 cek='doors', bic='doors',
                 kal=[('The [door] is locked.', 'Kapı kilitli.', ['doors', 'do']),
                      ("It's next [door].", 'Hemen yan tarafta. / Yan binada.', ['doors', 'side'])]),
    'mother': dict(tr='anne', ac="Konuşmada çoğu zaman mom (\"mam\"): my mom = annem. mother-in-law = kayınvalide. th yumuşak (ð): \"madır\". Baba: father, samimisi dad.",
                   cek='mothers · mom (anne, samimi)', bic='mothers mom',
                   kal=[('This is my [mother].', 'Bu benim annem.', ['mothers', 'other']),
                        ('How is your [mother]?', 'Annen nasıl?', ['mothers', 'more'])]),
    'exactly': dict(tr='tam olarak / aynen', ac="Exactly! = Aynen! Kesinlikle! (karşıdakine katılırken) · at nine exactly = tam dokuzda · What exactly …? = Tam olarak ne …? · exact = tam, kesin.",
                    cek='exact (tam, kesin)', bic='exact',
                    kal=[('What [exactly] do you mean?', 'Tam olarak ne demek istiyorsun?', ['exact', 'each']),
                         ("It's [exactly] the same.", 'Tıpatıp aynı.', ['exact', 'very'])]),
    'reason': dict(tr='sebep, neden', ac="for some reason = nedense · for no reason = sebepsiz yere · the reason is … = sebebi şu … · Soru kelimesi \"neden?\" ise why.",
                   cek='reasons', bic='reasons reasoned reasoning', kar=['why'],
                   kal=[("For some [reason], it doesn't work.", 'Nedense çalışmıyor.', ['why', 'way']),
                        ('Is there a [reason]?', 'Bir sebebi var mı?', ['reasons', 'why'])]),
    'easy': dict(tr='kolay', ac="It's easy to find = Bulması kolay · Take it easy = Sakin ol, kafana takma (vedalaşırken: kendine iyi bak) · easier = daha kolay. Karşıtı hard (zor).",
                 cek='easier · easiest', bic='easier easiest easily',
                 kal=[("It's [easy] to find.", 'Bulması kolay.', ['easily', 'really']),
                      ('Take it [easy].', 'Sakin ol. / Kafana takma.', ['easiest', 'is'])]),
    'check': dict(tr='kontrol etmek / hesap (restoranda)', ac="Let me check = Bir bakayım · check in / check out = otele (uçuşa) giriş / otelden çıkış yapmak · Can we get the check? = Hesabı alabilir miyiz? (Amerika) · Bankadaki çek de check.",
                  cek='checks · checked · checking', bic='checks checked checking',
                  kal=[('Can we get the [check]?', 'Hesabı alabilir miyiz?', ['checked', 'checking']),
                       ('I need to [check] in.', 'Giriş yapmam gerek. (otel, uçuş)', ['checks', 'checked'])]),
    'worry': dict(tr='endişelenmek, kaygılanmak', ac="Don't worry = Merak etme, endişelenme · No worries = Sorun değil, rica ederim (samimi) · I'm worried = Endişeliyim. Amerikalılar \"uöri\" der (İngilizler \"uari\").",
                  cek='worries · worried (endişeli)', bic='worries worried worrying',
                  kal=[("Don't [worry].", 'Merak etme. / Endişelenme.', ['worried', 'worries']),
                       ('No [worries].', 'Sorun değil. / Rica ederim.', ['worried', 'world'])]),
    'test': dict(tr='test, sınav / tahlil', ac="blood test = kan tahlili · driving test = ehliyet sınavı · test drive = deneme sürüşü · It's just a test = Sadece bir deneme.",
                 cek='tests · tested', bic='tests tested testing',
                 kal=[('I need a blood [test].', 'Kan tahlili yaptırmam gerek.', ['tests', 'tested']),
                      ("It's just a [test].", 'Sadece bir deneme.', ['tests', 'testing'])]),

    # ---------------- Gün 22 ----------------
    'person': dict(tr='kişi, insan', ac="Çoğulu people (insanlar, kişiler). per person = kişi başı: How much per person? = Kişi başı ne kadar? · in person = yüz yüze, bizzat · a nice person = iyi biri.",
                   cek='people (çoğulu)', bic='persons', kar=['people'],
                   kal=[('How much per [person]?', 'Kişi başı ne kadar?', ['people', 'persons']),
                        ("She's a nice [person].", 'O iyi biri.', ['people', 'persons'])]),
    'under': dict(tr='altında', ac="under the table = masanın altında · under 18 = 18 yaş altı · under $20 = 20 doların altında · It's under my name = Benim adıma (rezervasyon). Karşıtı over (üstünde).",
                  kal=[("It's [under] the table.", 'Masanın altında.', ['than', 'since']),
                       ("It's [under] my name.", 'Benim adıma. (rezervasyon)', ['into', 'than'])]),
    'line': dict(tr='sıra, kuyruk / hat', ac="stand in line = sırada beklemek · Is this the line? = Sıra bu mu? · metro line = metro hattı · The line is busy = Hat meşgul. Çizgi anlamı da var.",
                 cek='lines', bic='lines lined lining', kar=['turn'],
                 kal=[('Is this the [line]?', 'Sıra bu mu?', ['lines', 'lined']),
                      ('Which [line] goes downtown?', 'Hangi hat şehir merkezine gidiyor?', ['lines', 'lined'])]),
    'answer': dict(tr='cevap / cevap vermek', ac="answer the phone = telefonu açmak · Nobody is answering = Kimse açmıyor · the answer = cevap. w okunmaz: \"ensır\".",
                   cek='answers · answered · answering', bic='answers answered answering',
                   kal=[('Nobody is [answering].', 'Kimse açmıyor. (telefon)', ['answer', 'answers']),
                        ('Please [answer] the phone.', 'Lütfen telefonu aç.', ['answers', 'answered'])]),
    'build': dict(tr='inşa etmek / bina (building)', ac="building = bina: Which building? = Hangi bina? · When was it built? = Ne zaman yapıldı? Düzensiz: built (\"bilt\"). u okunmaz: \"bild\".",
                  cek='builds · built (yaptı, yapıldı) · building (bina)', bic='builds built building buildings',
                  kal=[('Which [building] is it?', 'Hangi bina?', ['built', 'builds']),
                       ('When was it [built]?', 'Ne zaman yapıldı?', ['build', 'builds'])]),
    'forget': dict(tr='unutmak', ac="Don't forget = Unutma · I forgot = Unuttum · Forget it = Boş ver. Düzensiz: forgot (unuttu), forgotten.",
                   cek='forgets · forgot (unuttu) · forgotten', bic='forgets forgot forgotten forgetting',
                   kal=[('I [forgot] my key.', 'Anahtarımı unuttum.', ['forgotten', 'forgets']),
                        ("Don't [forget] your bag.", 'Çantanı unutma.', ['forgot', 'forgets'])]),
    'order': dict(tr='sipariş / sipariş vermek', ac="Are you ready to order? = Sipariş vermeye hazır mısınız? (garson sorar) · I'd like to order = Sipariş vermek istiyorum · out of order = bozuk, çalışmıyor (makine, asansör).",
                  cek='orders · ordered · ordering', bic='orders ordered ordering',
                  kal=[('Are you ready to [order]?', 'Sipariş vermeye hazır mısınız?', ['ordered', 'orders']),
                       ("It's out of [order].", 'Bozuk. / Çalışmıyor.', ['orders', 'ordered'])]),
    'yourself': dict(tr='kendin, kendini / kendiniz', ac="Take care of yourself = Kendine iyi bak · Enjoy yourself! = İyi eğlenceler! · by yourself = tek başına. Birden çok kişiye yourselves.",
                     cek='yourselves (kendiniz, çoğul)', bic='yourselves', kar=['own'],
                     kal=[('Take care of [yourself].', 'Kendine iyi bak.', ['your', 'our']),
                          ('Enjoy [yourself]!', 'İyi eğlenceler!', ['your', 'you'])]),
    'between': dict(tr='arasında (iki şey)', ac="between the bank and the hotel = bankayla otelin arasında · between nine and ten = dokuzla on arası · between you and me = aramızda kalsın.",
                    kar=['through'],
                    kal=[("It's [between] the bank and the hotel.", 'Bankayla otelin arasında.', ['into', 'than']),
                         ('Come [between] nine and ten.', 'Dokuzla on arasında gel.', ['until', 'since'])]),
    'drive': dict(tr='araba sürmek, kullanmak', ac="Can you drive? = Araba kullanabiliyor musun? · It's a ten-minute drive = Arabayla on dakika · driver = şoför, sürücü · driver's license = ehliyet. Düzensiz: drove (sürdü), driven.",
                  cek='drives · drove (sürdü) · driven · driver (şoför)', bic='drives drove driven driving driver',
                  kal=[('Can you [drive]?', 'Araba kullanabiliyor musun?', ['drove', 'driven']),
                       ('Please [drive] slowly.', 'Lütfen yavaş sürün.', ['drove', 'drives'])]),
    'true': dict(tr='doğru, gerçek', ac="That's true = Doğru (haklısın) · Is it true? = Doğru mu? Gerçekten mi? · come true = gerçek olmak · Karşıtı false (yanlış).",
                 cek='truer · truest', bic='truer truest', kar=['right', 'real'],
                 kal=[("That's [true].", 'Doğru.', ['too', 'truest']),
                      ('Is it [true]?', 'Doğru mu? / Gerçekten mi?', ['to', 'truest'])]),
    'able': dict(tr='-ebilmek (be able to)', ac="be able to = -ebilmek; can'in her zamana uyan biçimi: I won't be able to come = Gelemeyeceğim · Were you able to …? = …-ebildin mi? · unable = -emez.",
                 kar=['can', 'could'],
                 kal=[("I won't be [able] to come.", 'Gelemeyeceğim.', ['can', 'could']),
                      ('Were you [able] to find it?', 'Bulabildin mi?', ['can', 'could'])]),
    'miss': dict(tr='özlemek / kaçırmak', ac="I miss you = Seni özledim (İngilizcede şimdiki zamanla söylenir) · I missed the bus = Otobüsü kaçırdım · missing = kayıp · Miss = Hanımefendi (genç kadına hitap).",
                 cek='misses · missed · missing (kayıp)', bic='misses missed missing',
                 kal=[('I [miss] you.', 'Seni özledim.', ['misses', 'missing']),
                      ('I [missed] my flight.', 'Uçağımı kaçırdım.', ['misses', 'missing'])]),
    'young': dict(tr='genç', ac="You look young = Genç görünüyorsun · young people = gençler · younger = daha genç; kardeş için küçük: my younger sister = küçük kız kardeşim. Karşıtı old. ng sesi: \"yang\".",
                  cek='younger · youngest', bic='younger youngest',
                  kal=[('You look so [young]!', 'Çok genç görünüyorsun!', ['younger', 'youngest']),
                       ("He's too [young] to drive.", 'Araba kullanmak için çok küçük.', ['younger', 'youngest'])]),
    'cut': dict(tr='kesmek / kesik', ac="Geçmişi de cut: I cut my finger = Parmağımı kestim · haircut = saç kesimi · cut in line = sıraya kaçak girmek · Cut it out! = Kes şunu!",
                cek='cuts · cut (kesti) · cutting', bic='cuts cutting',
                kal=[('I [cut] my finger.', 'Parmağımı kestim.', ['cuts', 'cutting']),
                     ('Can you [cut] it in half?', 'İkiye bölebilir misiniz?', ['cuts', 'cutting'])]),
}

# Okunuşu düzeltilerek üretilecek kayıtlar (ses motoru yanlış okuyor). Anahtar: kalıbın tam metni ya da "w:<kelime>".
# worry: ses motoru İngiliz okunuşunu veriyor (wˈʌɹi, "uari"); öğretilen Amerikan okunuşu /ˈwɝːi/. Ses motorunun Amerikan yazımında bu ses
# hurry, curry'deki gibi ɜːɹ ile verilir (hˈɜːɹi). Kelimenin kendi kaydı 'w:worry'; kalıplarda (Don't worry., No worries.) aynı düzeltme.
# Take it easy.: erkek seste kaygan t (ɪɾ) ile "it" kayboluyor, konuşma tanıma üç hızda da "Take care, easy" yazdı; açık t (ɪt) ile üç hızda
# da "Take it easy." tanındı.
# per: "How much is it per night?" (gun09_10.py) ile aynı — ses motoru zayıf per'i İngiliz okunuşuyla (pɜː) veriyor → Amerikan /pɚ/.
PHON = {
    'w:worry': [('wˈʌɹi', 'wˈɜːɹi')],
    "Don't worry.": [('wˈʌɹi', 'wˈɜːɹi')],
    'No worries.': [('wˈʌɹi', 'wˈɜːɹi')],
    'How much per person?': [('pɜː ', 'pɚ ')],
    'Take it easy.': [('ɪɾ ˈiːzi', 'ɪt ˈiːzi')],
}
