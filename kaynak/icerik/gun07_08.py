"""Gün 7–8 (sıra 91–120) içeriği — tek sohbet dalı, 11 Aralık 2026.

Biçim gun01_02.py, gun03_04.py ve gun05_06.py ile aynı (tr, ac, cek, bic, kal, kar).
SIRA: liste sırası korundu; too, much'tan önce ("That's too much." kalıbı), day, year'dan önce ("days" yanlış seçeneği) geliyor.
Boşluk sorularının yanlış seçenekleri yalnız Gün 1–6'dan, aynı günde daha önce tanıtılan kelimelerden ya da kartın kendi biçimlerinden
seçildi. Sayılarda (three, five, four) başka bir sayı seçenek olamaz ("There are two of us" de doğru cümle); bu yüzden çoğul isimle
uyuşmayan one / a ya da biçimler (third) kullanıldı. Geçmiş zaman biçimi zaman belirtilmemiş cümlede doğru olabildiği için
("I felt sick") böyle yerlerde -s / -ing biçimleri seçildi.
kar: Türkçesi eski bir kelimeyle çok yakın olanlar (little/some "biraz", any/no ve never/no "hiç", over/on "üstünde", should/have "-meli",
too/very/so/more "çok, fazla", much/very/so/more/too, only/just "sadece", into/in, anything/something/any/thing, sure/okay, than/from/of "-den").
İkinci okuma (ayrı geçiş, 60 kalıp ve 120 yanlış seçenek tek tek cümleye konarak): 4 düzeltme — "How much does it cost?" Türkçesi
("Ne kadar tutuyor?" → "Fiyatı ne kadar?"), "No, thanks." Türkçesi ("Hayır, sağ ol." → "Hayır, teşekkürler.": yabancıya da söylenir),
"third floor" Türkçesine ABD kat numarası notu (first kartında "first floor = zemin kat" yazıyor; çelişmesin), much açıklaması
("much water" olumlu cümlede doğal değil → not much / a lot).
"""

SIRA = {
    7: ['talk', 'three', 'little', 'any', 'over', 'should', 'too', 'call', 'put', 'other', 'much', 'only', 'day', 'year', 'try'],
    8: ['off', 'find', 'use', 'never', 'five', 'thank', 'into', 'four', 'first', 'even', 'anything', 'feel', 'sure', 'than', 'still'],
}

K = {
    # ---------------- Gün 7 ----------------
    'talk': dict(tr='konuşmak', ac='talk to … = … ile konuşmak. Bir dili konuşmak için speak denir: speak English.',
                 cek='talks · talked', bic='talks talked talking',
                 kal=[('Can I [talk] to the manager?', 'Müdürle görüşebilir miyim?', ['talks', 'talked']),
                      ('Nice [talking] to you.', 'Seninle konuşmak güzeldi.', ['talk', 'talks'])]),
    'three': dict(tr='üç', ac='third = üçüncü: the third floor = üçüncü kat.',
                  cek='third (üçüncü)', bic='third',
                  kal=[('There are [three] of us.', 'Üç kişiyiz.', ['third', 'one']),
                       ("It's on the [third] floor.", "Üçüncü katta. (ABD'de giriş katı 1. kat sayılır)", ['three', 'two'])]),
    'little': dict(tr='küçük / biraz (a little)', ac='a little = biraz: a little English = biraz İngilizce. Tek başına "küçük" demektir: a little girl = küçük bir kız.',
                   kar=['some'],
                   kal=[('I speak a [little] English.', 'Biraz İngilizce konuşuyorum.', ['very', 'some']),
                        ('Just a [little], please.', 'Sadece biraz, lütfen.', ['more', 'some'])]),
    'any': dict(tr='hiç / herhangi bir', ac="Soruda ve olumsuz cümlede kullanılır: Do you have any …? = Hiç … var mı? · I don't have any = Hiç yok. Olumlu cümlede some denir.",
                kar=['no'],
                kal=[('Do you have [any] rooms?', 'Boş odanız var mı?', ['a', 'one']),
                     ("I don't have [any] cash.", 'Hiç nakit param yok.', ['a', 'one'])]),
    'over': dict(tr="üzerinde / bitti (it's over)", ac="over there = şurada · over 50 = 50'den fazla · It's over = Bitti. pull over = (arabayı) kenara çekmek.",
                 kar=['on'],
                 kal=[('Pull [over] here, please.', 'Burada kenara çekin, lütfen. (taksiye)', ['of', 'at']),
                      ('Is it [over]?', 'Bitti mi?', ['of', 'at'])]),
    'should': dict(tr='-meli, -malı (tavsiye)', ac='Tavsiye ve öneri: You should … = …-melisin. What should I do? = Ne yapmalıyım? Zorunlulukta have to denir.',
                   cek="shouldn't (-memeli)", bic="shouldn't", kar=['have'],
                   kal=[('What [should] I do?', 'Ne yapmalıyım?', ['is', 'have']),
                        ('You [should] see a doctor.', 'Doktora görünmelisin.', ['have', 'are'])]),
    'too': dict(tr='de, da (me too) / fazla, aşırı', ac='Me too = Ben de. Sıfattan önce "fazla, aşırı" anlamı verir: too expensive = çok (fazla) pahalı. two ve to ile aynı okunur.',
                kar=['very', 'so', 'more'],
                kal=[('Me [too].', 'Ben de.', ['two', 'to']),
                     ("It's [too] expensive.", 'Çok pahalı.', ['to', 'two'])]),
    'call': dict(tr='aramak (telefonla) / çağırmak', ac='call me = beni ara · call a taxi = taksi çağırmak · What do you call this? = Buna ne denir?',
                 cek='calls · called', bic='calls called calling',
                 kal=[('Can you [call] a taxi?', 'Taksi çağırabilir misiniz?', ['calls', 'called']),
                      ('Please [call] an ambulance.', 'Lütfen ambulans çağırın.', ['calls', 'called'])]),
    'put': dict(tr='koymak', ac='put on = giymek, takmak. Geçmiş zamanı da put: I put it here = Buraya koydum.',
                cek='puts · put (geçmişi de aynı)', bic='puts putting',
                kal=[('Where can I [put] this?', 'Bunu nereye koyabilirim?', ['puts', 'putting']),
                     ('[Put] it here, please.', 'Buraya koyun, lütfen.', ['Puts', 'Putting'])]),
    'other': dict(tr='diğer, başka', ac='the other one = öbürü · the other side = öbür taraf. Çoğulu: others = diğerleri.',
                  cek='others (diğerleri)', bic='others',
                  kal=[('The [other] one, please.', 'Öbürü, lütfen.', ['others', 'some']),
                       ("It's on the [other] side.", 'Öbür tarafta.', ['others', 'some'])]),
    'much': dict(tr='çok (miktar) / ne kadar (how much)', ac='How much? = Ne kadar? · too much = çok fazla · not much = fazla değil. Olumlu cümlede "çok" için çoğu zaman a lot denir.',
                 kar=['very', 'so', 'more', 'too'],
                 kal=[('How [much] does it cost?', 'Fiyatı ne kadar?', ['very', 'more']),
                      ("That's too [much].", 'Bu çok fazla.', ['very', 'more'])]),
    'only': dict(tr='sadece, yalnızca / tek', ac='only one = sadece bir tane · the only … = tek …: the only way = tek yol.',
                 kar=['just'],
                 kal=[('[Only] one night.', 'Sadece bir gece. (otelde)', ['One', 'Very']),
                      ('I [only] have cash.', 'Sadece nakit param var.', ['one', 'very'])]),
    'day': dict(tr='gün', ac='Have a nice day! = İyi günler! · every day = her gün · one day = bir gün.',
                cek='days (günler)', bic='days',
                kal=[('Have a nice [day]!', 'İyi günler!', ['days', 'well']),
                     ('How many [days]?', 'Kaç gün?', ['day', 'time'])]),
    'year': dict(tr='yıl, sene', ac="next year = seneye · last year = geçen yıl. Yaş söylerken: I'm twenty years old = Yirmi yaşındayım.",
                 cek='years (yıllar)', bic='years',
                 kal=[("I'm here for a [year].", 'Bir yıllığına buradayım.', ['years', 'days']),
                      ('See you next [year]!', 'Seneye görüşürüz!', ['years', 'days'])]),
    'try': dict(tr='denemek', ac="try on = (giysi) denemek · try to … = …-meye çalışmak: I'll try to come = Gelmeye çalışırım.",
                cek='tries · tried', bic='tries tried trying',
                kal=[('Can I [try] it on?', 'Deneyebilir miyim? (giysi)', ['tries', 'tried']),
                     ('Let me [try].', 'Bir deneyeyim.', ['tries', 'tried'])]),

    # ---------------- Gün 8 ----------------
    'off': dict(tr='kapalı (cihaz) / inmek (get off)', ac='turn off = kapatmak · get off = (otobüsten, trenden) inmek · day off = izin günü · 20% off = %20 indirim. Tersi on.',
                kal=[('Where do I get [off]?', 'Nerede inmeliyim? (otobüste)', ['of', 'with']),
                     ('Turn it [off], please.', 'Kapatın, lütfen.', ['of', 'at'])]),
    'find': dict(tr='bulmak', ac="I can't find … = …-i bulamıyorum. find out = öğrenmek.",
                 cek='finds · found', bic='finds found finding',
                 kal=[("I can't [find] my passport.", 'Pasaportumu bulamıyorum.', ['found', 'finds']),
                      ('Where can I [find] a pharmacy?', 'Nerede eczane bulabilirim?', ['found', 'finds'])]),
    'use': dict(tr='kullanmak', ac='Can I use …? = … kullanabilir miyim? Fiil olarak "yuuz" okunur; isim olarak (kullanım) "yuus".',
                cek='uses · used', bic='uses used using',
                kal=[('Can I [use] the bathroom?', 'Tuvaleti kullanabilir miyim?', ['uses', 'used']),
                     ('How do I [use] this?', 'Bu nasıl kullanılıyor?', ['uses', 'used'])]),
    'never': dict(tr='asla, hiçbir zaman', ac="Fiil olumlu kalır: I never drink coffee = Hiç kahve içmem. Never mind = Boş ver / Önemli değil.",
                  kar=['no', 'any'],
                  kal=[('[Never] mind.', 'Boş ver. / Önemli değil.', ['Not', 'No']),
                       ("I've [never] been here.", 'Buraya hiç gelmedim.', ['no', 'any'])]),
    'five': dict(tr='beş', ac='fifth = beşinci.', cek='fifth (beşinci)', bic='fifth',
                 kal=[('Give me [five] minutes.', 'Bana beş dakika verin.', ['one', 'a']),
                      ("It's [five] dollars.", 'Beş dolar.', ['one', 'a'])]),
    'thank': dict(tr='teşekkür etmek', ac='Thank you = Teşekkür ederim. Thanks = Sağ ol, teşekkürler (daha samimi). "Thanks you" denmez.',
                  cek='thanks (teşekkürler, sağ ol) · thanked', bic='thanks thanked thanking',
                  kal=[('[Thank] you for your help.', 'Yardımınız için teşekkür ederim.', ['Thanks', 'Think']),
                       ('No, [thanks].', 'Hayır, teşekkürler.', ['thank', 'think'])]),
    'into': dict(tr='içine (hareket)', ac='Bir şeyin içine doğru hareketi anlatır: get into the car = arabaya binmek. in "içinde" (durum), into "içine" (hareket) demektir.',
                 kar=['in'],
                 kal=[('Get [into] the car.', 'Arabaya bin.', ['of', 'for']),
                      ('Can I change this [into] dollars?', 'Bunu dolara çevirebilir miyim?', ['of', 'at'])]),
    'four': dict(tr='dört', ac='for (için) ile aynı okunur; hangisi olduğu cümleden anlaşılır. fourth = dördüncü.',
                 cek='fourth (dördüncü)', bic='fourth',
                 kal=[('It takes [four] hours.', 'Dört saat sürüyor.', ['for', 'one']),
                      ('Is this gate [four]?', 'Burası dört numaralı kapı mı? (havalimanında)', ['for', 'of'])]),
    'first': dict(tr='ilk, birinci / önce', ac="first time = ilk kez · first floor = birinci kat (Amerika'da zemin kat) · First, … = Önce, …",
                  kal=[("It's my [first] time here.", 'Buraya ilk gelişim.', ['a', 'the']),
                       ('You go [first].', 'Önce siz buyurun.', ['one', 'a'])]),
    'even': dict(tr='bile / hatta', ac='Sözü güçlendirir: even better = daha da iyi · not even … = … bile değil.',
                 kal=[("It's [even] better.", 'Daha da iyi.', ['very', 'so']),
                      ("I don't [even] know.", 'Bilmiyorum bile.', ['very', 'so'])]),
    'anything': dict(tr='herhangi bir şey / hiçbir şey', ac="Soruda ve olumsuz cümlede: Anything else? = Başka bir şey? · I don't need anything = Hiçbir şeye ihtiyacım yok. Olumlu cümlede something denir.",
                     kar=['something', 'any', 'thing'],
                     kal=[('[Anything] else?', 'Başka bir şey?', ['Thing', 'Any']),
                          ("I don't need [anything].", 'Hiçbir şeye ihtiyacım yok.', ['thing', 'what'])]),
    'feel': dict(tr='hissetmek', ac="I feel sick = Kendimi hasta hissediyorum. I don't feel well = Kendimi iyi hissetmiyorum.",
                 cek='feels · felt', bic='feels felt feeling',
                 kal=[('I [feel] sick.', 'Kendimi hasta hissediyorum.', ['feels', 'feeling']),
                      ('How are you [feeling]?', 'Nasıl hissediyorsunuz? (doktor sorar)', ['feel', 'feels'])]),
    'sure': dict(tr='emin / tabii', ac="Sure! = Tabii! / Olur. I'm not sure = Emin değilim. Are you sure? = Emin misin?",
                 kar=['okay'],
                 kal=[("I'm not [sure].", 'Emin değilim.', ['of', 'too']),
                      ('[Sure], no problem.', 'Tabii, sorun değil.', ['Of', 'Very'])]),
    'than': dict(tr='-den, -dan (karşılaştırma)', ac='Karşılaştırmada: cheaper than … = …-den ucuz · more than … = …-den fazla. then (sonra) ile karıştırma.',
                 kar=['from', 'of'],
                 kal=[('Better [than] nothing.', 'Hiç yoktan iyidir.', ['then', 'that']),
                      ("It's cheaper [than] a taxi.", 'Taksiden daha ucuz.', ['then', 'that'])]),
    'still': dict(tr='hâlâ / yine de', ac='Are you still here? = Hâlâ burada mısın? Restoranda: still water = gazsız su.',
                  kal=[("I'm [still] waiting.", 'Hâlâ bekliyorum.', ['very', 'much']),
                       ('[Still] water, please.', 'Gazsız su, lütfen.', ['Very', 'So'])]),
}

# Okunuşu düzeltilerek üretilecek kayıtlar (ses motoru yanlış okuyor). Anahtar: kalıbın tam metni ya da "w:<kelime>" (kelimenin kendi
# kaydı, kadın ve erkek sesi; Gün 7–8'de eklendi, build.py ve gen.py bunu tanır).
# use: ses motoru tek başına isim okunuşunu ("yuus", jˈuːs) veriyor; öğretilen fiil okunuşu /juːz/ (okunus.json işareti). Kalıplarda
#      ("Can I use the bathroom?", "How do I use this?") motor zaten fiil okuyor (jˈuːz), düzeltme gerekmiyor.
# than: tek başına zayıf okuyor (ðɐn); kelime kaydı güçlü biçimle (/ðæn/, kartta "tek başına: den"). Kalıpta zayıf biçim kalır;
#      "It's cheaper than a taxi." cümlesinde motor "ðˌænə" (güçlü, vurgulu) okuyordu → günlük konuşmadaki zayıf biçim (/ðən ə/, kartta "dın").
PHON = {
    'w:use': [('jˈuːs', 'jˈuːz')],
    'w:than': [('ðɐn', 'ðˈæn')],
    "It's cheaper than a taxi.": [('ðˌænə', 'ðən ɐ')],
}
