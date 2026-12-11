"""Gün 17–18 (sıra 241–270) içeriği — tek sohbet dalı, 12 Aralık 2026.

Biçim gun01_02.py … gun15_16.py ile aynı (tr, ac, cek, bic, kal, kar). SIRA: liste sırası korundu (wrong, matter'dan önce tanıtılıyor;
"What's the matter?" sorusunda wrong seçenek).
Boşluk sorularının yanlış seçenekleri yalnız Gün 1–16'dan, aynı günde daha önce tanıtılan kelimelerden ya da kartın kendi biçimlerinden seçildi.
Daha önce kullanılmış kalıplar (Take care!, Just a minute, Are you open today?, What time does it open?, Do you speak English?,
Can I talk to the manager?, Is something wrong?, I'm a bit lost, I can't find my passport, For two nights) tekrar edilmedi.
Doğru cümle çıkaran seçeneklerden kaçınıldı: "I'm not interested" sorusunda interesting yok ("I'm not interesting" dilbilgisi olarak
doğru), "Take the second left" kurulmadı ("Take the two left" / "the seconds left" doğru okunabiliyor) → "the second door on the left",
"I'll take both" sorusunda two ve all yok, "Thanks anyway" sorusunda again yok, "Anyway, I have to go" sorusunda Still yok, "Sort of"
sorusunda Kind yok, family / room / boy sorularında başka adlar (house, kid, man, home, place) yok ("with my house", "a little kid" de
cümle kurar), "Not yet" sorusunda now, again, even, ever yok, "What's wrong?" sorusunda right ve bad yok ("What's right?" doğru),
"Oh boy!" kurulmadı (her ad hitap olarak doğru okunabiliyor: "Oh, guys!"), "I sent you a message" sorusunda send yok ("I send you a
message" geniş zamanla doğru), "I lost my phone" sorusunda lose yok, "Is someone sitting here?" sorusunda something yok.
İkinci okuma (ayrı geçiş, 60 kalıp ve 120 yanlış seçenek tek tek cümleye konarak): 4 düzeltme — "Can we sit together?" sorusunda
with çıkarıldı (Amerika'nın bazı bölgelerinde "Can we sit with?" konuşmada doğru sayılıyor; "Can I come with?" gibi) → all, other;
sort anlamı en sık kullanılan önce gelecek biçimde "bir bakıma, sayılır (sort of) / tür" oldu (konuşmada en çok sort of); "Can someone
help me?" sorusunda some çıkarıldı ("Can some help me?" sınırda) → thing, every; "We're fully booked" Türkçesi "Yerimiz tamamen dolu" →
"Tamamen doluyuz. (yer yok)" (doğal Türkçe).
kar: Türkçesi eski bir kelimeyle çok yakın olanlar (different ↔ other/else/another "başka", together ↔ with "birlikte", room ↔ place
"yer", also ↔ too "de, da", open ↔ on "açık", sort ↔ kind "tür", anyway ↔ still "yine de", speak ↔ talk "konuşmak", few ↔ some,
someone ↔ somebody "biri", hold ↔ keep "tutmak" / wait "beklemek", matter ↔ point "mesele", boy ↔ kid/child/man, once ↔ time "kez" / one).
"""

SIRA = {
    17: ['care', 'girl', 'second', 'different', 'thirty', 'together', 'room', 'also', 'open', 'family', 'sort', 'interest', 'send', 'both', 'hard'],
    18: ['anyway', 'walk', 'dad', 'speak', 'wrong', 'few', 'someone', 'hold', 'case', 'book', 'matter', 'boy', 'lose', 'yet', 'once'],
}

K = {
    # ---------------- Gün 17 ----------------
    'care': dict(tr='önemsemek, umursamak / bakım', ac="take care of = ilgilenmek, bakmak · Take care! = Kendine iyi bak · I don't care = Umurumda değil (kaba kaçabilir; kibarı I don't mind) · careful = dikkatli.",
                 cek='cares · cared · careful (dikkatli)', bic='cares cared caring careful',
                 kal=[("I'll take [care] of it.", 'Ben hallederim. / Ben ilgilenirim.', ['cares', 'cared']),
                      ('Be [careful]!', 'Dikkatli ol!', ['care', 'cares'])]),
    'girl': dict(tr='kız', ac='little girl = küçük kız · girlfriend = kız arkadaş (sevgili). Kız evlat için daughter da denir.',
                 cek='girls (kızlar)', bic='girls',
                 kal=[('I have two [girls].', 'İki kızım var.', ['girl', 'child']),
                      ('Who is that [girl]?', 'O kız kim?', ['girls', 'kids'])]),
    'second': dict(tr='saniye / ikinci', ac="Just a second = Bir saniye (çok sık) · second floor = ikinci kat. Amerika'da zemin kat first floor sayılır; second floor bizim 1. katımızdır.",
                   cek='seconds (saniyeler)', bic='seconds',
                   kal=[('Just a [second].', 'Bir saniye.', ['seconds', 'two']),
                        ("It's the [second] door on the left.", 'Soldaki ikinci kapı.', ['two', 'seconds'])]),
    'different': dict(tr='farklı', ac='different from = …-den farklı · a different size = başka (farklı) bir beden. Tersi: same (aynı).',
                      kar=['other', 'else', 'another'],
                      kal=[('Do you have a [different] size?', 'Başka bedeniniz var mı?', ['other', 'another']),
                           ('The food is very [different] here.', 'Burada yemekler çok farklı.', ['other', 'another'])]),
    'thirty': dict(tr='otuz', ac="Saatte thirty = buçuk: three thirty = üç buçuk · thirty minutes = yarım saat · thirtieth = otuzuncu.",
                   cek='thirtieth (otuzuncu)', bic='thirties thirtieth',
                   kal=[('It takes [thirty] minutes.', 'Otuz dakika sürüyor.', ['third', 'thirtieth']),
                        ('Check-in is at three [thirty].', 'Otele giriş saat üç buçukta.', ['third', 'thirties'])]),
    'together': dict(tr='birlikte, beraber', ac='Garson sorar: Together or separate? = Hesap birlikte mi, ayrı mı? · all together = hep birlikte.',
                     kar=['with'],
                     kal=[('[Together] or separate?', 'Hesap birlikte mi, ayrı mı? (garson sorar)', ['With', 'All']),
                          ('Can we sit [together]?', 'Yan yana oturabilir miyiz?', ['all', 'other'])]),
    'room': dict(tr='oda / yer (boş alan)', ac='room key = oda anahtarı (kartı) · bathroom = banyo, tuvalet · Is there room for one more? = Bir kişilik daha yer var mı?',
                 cek='rooms (odalar)', bic='rooms', kar=['place'],
                 kal=[("I'd like a [room] for two nights.", 'İki gecelik bir oda istiyorum.', ['rooms', 'much']),
                      ("My [room] key doesn't work.", 'Oda kartım çalışmıyor.', ['rooms', 'much'])]),
    'also': dict(tr='ayrıca / de, da', ac='Fiilden önce gelir: I also need … = Bir de … lazım. Cümle sonunda ise too: I need it too.',
                 kar=['too'],
                 kal=[('I [also] need a receipt.', 'Bir de fiş lazım.', ['very', 'more']),
                      ('[Also], is breakfast included?', 'Bir de, kahvaltı dahil mi?', ['Too', 'Very'])]),
    'open': dict(tr='açık / açmak', ac='Kapalı: closed. open 24 hours = 24 saat açık · Can you open the door? = Kapıyı açar mısınız?',
                 cek='opens · opened · opening', bic='opens opened opening', kar=['on'],
                 kal=[('What time do you [open]?', 'Saat kaçta açıyorsunuz?', ['opens', 'opened']),
                      ('Is the bank [open] today?', 'Banka bugün açık mı?', ['opens', 'into'])]),
    'family': dict(tr='aile', ac='Tekil sayılır: My family is … = Ailem … · family room = aile odası (otelde) · family name = soyadı.',
                   cek='families (aileler)', bic='families',
                   kal=[('My [family] is in Turkey.', "Ailem Türkiye'de.", ['families', 'many']),
                        ("How's your [family]?", 'Ailen nasıl?', ['families', 'much'])]),
    'sort': dict(tr='bir bakıma, sayılır (sort of) / tür', ac="Konuşmada en çok sort of: Sort of = Sayılır, biraz · I'm sort of tired = Biraz yorgunum. sort out = halletmek. what sort of = ne tür (kind of ile aynı).",
                 cek='sorts · sorted · sort out (halletmek)', bic='sorts sorted sorting', kar=['kind'],
                 kal=[('[Sort] of.', 'Sayılır. / Biraz.', ['Sorts', 'Lot']),
                      ("We'll [sort] it out.", 'Hallederiz.', ['sorts', 'sorted'])]),
    'interest': dict(tr='ilgi / faiz', ac="interested = ilgilenen: I'm not interested = İlgilenmiyorum (sokak satıcısına) · interesting = ilginç · interest rate = faiz oranı.",
                     cek='interested (ilgilenen) · interesting (ilginç)', bic='interests interested interesting',
                     kal=[("I'm not [interested], thanks.", 'İlgilenmiyorum, teşekkürler.', ['interest', 'interests']),
                          ("That's very [interesting].", 'Çok ilginç.', ['interested', 'interests'])]),
    'send': dict(tr='göndermek, yollamak', ac='Düzensiz: sent (gönderdi). send a message = mesaj atmak · Can you send me …? = Bana … gönderir misiniz?',
                 cek='sends · sent (gönderdi)', bic='sends sent sending',
                 kal=[('Can you [send] me the address?', 'Bana adresi gönderebilir misiniz?', ['sent', 'sends']),
                      ('I [sent] you a message.', 'Sana mesaj attım.', ['sends', 'sending'])]),
    'both': dict(tr='ikisi de, her ikisi', ac='both of us = ikimiz de · Both are fine = İkisi de olur. İki şey için; daha fazlası için all.',
                 kal=[("I'll take [both].", 'İkisini de alayım.', ['every', 'whole']),
                      ("It's for [both] of us.", 'İkimiz için.', ['every', 'whole'])]),
    'hard': dict(tr='zor / sert', ac='hard to find = bulması zor · work hard = çok çalışmak · hard bread = sert ekmek. Kolay: easy.',
                 cek='harder · hardest', bic='harder hardest',
                 kal=[('Is it [hard] to find?', 'Bulması zor mu?', ['very', 'big']),
                      ("Don't work too [hard].", 'Kendini çok yorma.', ['harder', 'hardest'])]),

    # ---------------- Gün 18 ----------------
    'anyway': dict(tr='neyse / yine de', ac='Konuyu kapatırken: Anyway, … = Neyse, … · Thanks anyway = Yine de teşekkürler (yardım edemeyen birine).',
                   kar=['still'],
                   kal=[('Thanks [anyway].', 'Yine de teşekkürler.', ['still', 'even']),
                        ('[Anyway], I have to go.', 'Neyse, gitmem lazım.', ['Even', 'Anything'])]),
    'walk': dict(tr='yürümek', ac='walk there = oraya yürümek · go for a walk = yürüyüşe çıkmak · a ten-minute walk = yürüyerek on dakika. l okunmaz: "uok".',
                 cek='walks · walked · walking', bic='walks walked walking',
                 kal=[('Can I [walk] there?', 'Oraya yürüyerek gidebilir miyim?', ['walks', 'walked']),
                      ("It's a five-minute [walk].", 'Yürüyerek beş dakika.', ['walks', 'walking'])]),
    'dad': dict(tr='baba', ac='Konuşmada father yerine çoğu zaman dad denir; çocuk dilinde daddy. Anne: mom.',
                cek='dads (babalar)', bic='dads',
                kal=[('This is my [dad].', 'Bu benim babam.', ['dads', 'him']),
                     ("My [dad] isn't feeling well.", 'Babam kendini iyi hissetmiyor.', ['dads', 'his'])]),
    'speak': dict(tr='konuşmak (bir dil)', ac='Dil için speak: Do you speak English? · Can I speak to …? = … ile görüşebilir miyim? (telefonda). Sohbet için daha çok talk. Düzensiz: spoke (konuştu), spoken.',
                  cek='speaks · spoke (konuştu) · spoken', bic='speaks spoke spoken speaking', kar=['talk'],
                  kal=[("I don't [speak] English well.", 'İngilizcem pek iyi değil.', ['speaks', 'spoke']),
                       ('Does anyone here [speak] Turkish?', 'Burada Türkçe bilen var mı?', ['speaks', 'spoke'])]),
    'wrong': dict(tr='yanlış', ac="What's wrong? = Ne oldu? Bir sorun mu var? · wrong number = yanlış numara · Something is wrong = Bir sorun var. w okunmaz: \"rong\".",
                  kal=[("What's [wrong]?", 'Ne oldu? / Bir sorun mu var?', ['problem', 'happen']),
                       ("I think I'm on the [wrong] bus.", 'Sanırım yanlış otobüse bindim.', ['much', 'happen'])]),
    'few': dict(tr='birkaç (a few)', ac='a few = birkaç (sayılan şeyler): a few days = birkaç gün. a olmadan few = pek az: few people = pek az kişi. Sayılmayanlarda a little: a little water.',
                cek='fewer (daha az)', bic='fewer fewest', kar=['some'],
                kal=[('For a [few] days.', 'Birkaç günlüğüne.', ['little', 'lot']),
                     ('I have a [few] questions.', 'Birkaç sorum var.', ['little', 'bit'])]),
    'someone': dict(tr='biri, birisi', ac='somebody ile aynı anlam; ikisi de çok kullanılır. Soruda ve olumsuzda çoğu zaman anyone: Is anyone here? = Kimse var mı?',
                    kar=['somebody'],
                    kal=[('Can [someone] help me?', 'Biri bana yardım edebilir mi?', ['thing', 'every']),
                         ('Is [someone] sitting here?', 'Burada oturan var mı?', ['some', 'one'])]),
    'hold': dict(tr='tutmak / beklemek (hold on)', ac='Hold on = Bir saniye, bekle (telefonda: hatta kalın) · hold the door = kapıyı tutmak. Düzensiz: held (tuttu).',
                 cek='holds · held (tuttu)', bic='holds held holding', kar=['keep', 'wait'],
                 kal=[('[Hold] on, please.', 'Bir saniye, lütfen. (hatta kalın)', ['Held', 'Holds']),
                      ('Can you [hold] this for me?', 'Bunu benim için tutar mısınız?', ['held', 'holds'])]),
    'case': dict(tr='durum / kılıf, kutu', ac='Just in case = Ne olur ne olmaz · in that case = o zaman, öyleyse · phone case = telefon kılıfı · in case of fire = yangın durumunda.',
                 cek='cases', bic='cases',
                 kal=[('Just in [case].', 'Ne olur ne olmaz.', ['cases', 'way']),
                      ("In that [case], I'll wait.", 'O zaman beklerim.', ['cases', 'kind'])]),
    'book': dict(tr='kitap / ayırtmak (rezervasyon)', ac='Fiil olarak yer ayırtmak: book a room / a table / a flight = oda / masa / uçuş ayırtmak · booking = rezervasyon · fully booked = tamamen dolu.',
                 cek='books · booked · booking (rezervasyon)', bic='books booked booking',
                 kal=[("I'd like to [book] a room.", 'Bir oda ayırtmak istiyorum.', ['books', 'booked']),
                      ("We're fully [booked].", 'Tamamen doluyuz. (yer yok)', ['book', 'books'])]),
    'matter': dict(tr='önemli olmak / mesele', ac="It doesn't matter = Fark etmez, önemli değil · What's the matter? = Ne oldu? Neyin var? · no matter what = ne olursa olsun.",
                   cek='matters · mattered', bic='matters mattered', kar=['point'],
                   kal=[("It doesn't [matter].", 'Fark etmez. / Önemli değil.', ['matters', 'mattered']),
                        ("What's the [matter]?", 'Ne oldu? / Neyin var?', ['matters', 'wrong'])]),
    'boy': dict(tr='oğlan, erkek çocuk', ac='Oh boy! = Vay be! / Eyvah! (şaşırınca) · boyfriend = erkek arkadaş (sevgili). Erkek evlat için son da denir.',
                cek='boys (oğlanlar)', bic='boys', kar=['kid', 'child', 'man'],
                kal=[('Have you seen a little [boy]?', 'Küçük bir erkek çocuk gördünüz mü? (kayıp çocuk)', ['boys', 'girls']),
                     ('Is it a [boy] or a girl?', 'Oğlan mı, kız mı? (bebek için)', ['boys', 'kids'])]),
    'lose': dict(tr='kaybetmek', ac="Düzensiz: lost (kaybetti). I'm lost = Kayboldum · lost and found = kayıp eşya bürosu. loose (bol, gevşek) ile karıştırma.",
                 cek='loses · lost (kaybetti; kaybolmuş)', bic='loses lost losing',
                 kal=[('I [lost] my phone.', 'Telefonumu kaybettim.', ['loses', 'losing']),
                      ("I think we're [lost].", 'Sanırım kaybolduk.', ['lose', 'loses'])]),
    'yet': dict(tr='henüz (not yet)', ac='Not yet = Henüz değil · Soruda "oldu mu?": Is it ready yet? = Hazır oldu mu? · Are we there yet? = Geldik mi? (yolda)',
                kal=[('Not [yet].', 'Henüz değil.', ['still', 'than']),
                     ('Is my room ready [yet]?', 'Odam hazır oldu mu?', ['than', 'ever'])]),
    'once': dict(tr='bir kez, bir kere', ac='once a day = günde bir kez · once more = bir kez daha · at once = hemen. İki kez: twice.',
                 kar=['time', 'one'],
                 kal=[('Take it [once] a day.', 'Günde bir kez alın. (ilaç)', ['one', 'first']),
                      ("I've been here [once] before.", 'Buraya daha önce bir kez geldim.', ['one', 'ever'])]),
}

# Okunuşu düzeltilerek üretilecek kayıtlar (ses motoru yanlış okuyor). Anahtar: kalıbın tam metni ya da "w:<kelime>".
PHON = {
}
