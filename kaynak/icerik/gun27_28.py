"""Gün 27–28 (sıra 391–420) içeriği — tek sohbet dalı, 15 Aralık 2026.

Biçim gun01_02.py … gun25_26.py ile aynı (tr, ac, cek, bic, kal, kar). SIRA: liste sırası korundu.
Boşluk sorularının yanlış seçenekleri yalnız Gün 1–26'dan, aynı günde daha önce tanıtılan kelimelerden ya da kartın kendi biçimlerinden seçildi.
Daha önce kullanılmış kalıplar (You can ask at the front desk., Hello, is this the front desk?, Where is the old part of town?,
Nobody is answering., She is my wife.) tekrar edilmedi.
Doğru cümle çıkaran seçeneklerden kaçınıldı: isim boşluklarında başka isim yok (her isim doğru cümle kurar), yerine sıfat / zarf ya da
kartın kendi biçimi kondu; "Bye, see you later!" sorusunda aynı okunan By / Buy yok (dinleme sorusunda ayırt edilemez); "I'm almost
ready." sorusunda already yok; "Can you take our picture?" sorusunda pictures yok; "Nobody knows." sorusunda Anybody / Everybody yok;
"I agree with you." sorusunda agreed yok (geçmiş zamanla doğru); "I lost my ring." sorusunda rings yok; sayı kalıplarında (ninety)
başka sayı yok, yalnız one / a (çoğul isimle yanlış); "I'm at the office." sorusunda offices yok.
record: isimken vurgu başta (/ˈrekɚd/, kartın okunuşu), fiilken sonda (/rɪˈkɔːrd/). Bir kalıp isim ("a new world record"), bir kalıp
fiil ("Can I record this?"); ses motorunun ikisini de doğru okuduğu fonem dökümüyle doğrulandı (açıklaması kartta).
İkinci okuma (ayrı geçiş, 60 kalıp ve 120 yanlış seçenek tek tek cümleye konarak): 1 düzeltme — "I'm full, thank you." sorusunda fuller
çıkarıldı ("I'm fuller" karşılaştırma olarak doğru sayılabilir) → follow.
Ses denetiminde 1 kalıp takıldı: "Go past the bank." erkek seste üç hızda da "Go pass the bank." duyuldu (past + the birleşince pass
gibi) → "That's all in the past."; yayınlanmamış 1628 numarası yeni kalıba verildi (audiomap.json). Yol tarifi anlamı kartın
açıklamasında duruyor.
kar: Türkçesi eski bir kelimeyle çok yakın olanlar (follow ↔ watch "izlemek"; company ↔ business "iş, işletme"; group ↔ party "grup";
nobody ↔ anybody "kimse"; past ↔ last "geçen", ago "önce"; class ↔ course "ders"; ring ↔ play "çalmak"; piece ↔ part "parça", bit;
pass ↔ past "geçmek / geçe"; alright ↔ okay / fine "tamam, iyi"; record ↔ save "kaydetmek").
Tur denetimi (bir tur = sıradaki 3 kelime): aynı turda kar çifti ya da aynı okunuşlu iki kelime yok.
"""

SIRA = {
    27: ['follow', 'company', 'full', 'against', 'front', 'bye', 'group', 'almost', 'pound', 'picture', 'dog', 'decide', 'information', 'system', 'town'],
    28: ['nobody', 'past', 'class', 'office', 'chance', 'ring', 'stick', 'piece', 'pass', 'service', 'alright', 'agree', 'ninety', 'wife', 'record'],
}

K = {
    # ---------------- Gün 27 ----------------
    'follow': dict(tr='takip etmek / uymak (kurala)', ac="Follow me = Beni takip edin · follow the signs = tabelaları izlemek · follow the rules = kurallara uymak. \"Anlamak\" anlamı da var: I don't follow = Anlayamadım. Sosyal medyada follow = takip etmek.",
                   cek='follows · followed · following', bic='follows followed following', kar=['watch'],
                   kal=[('[Follow] me, please.', 'Beni takip edin, lütfen.', ['Follows', 'Followed']),
                        ("I don't [follow] you.", 'Ne dediğinizi anlayamadım.', ['follows', 'followed'])]),
    'company': dict(tr='şirket, firma', ac="work for a company = bir şirkette çalışmak · company car = şirket arabası. \"Eşlik, arkadaşlık\" anlamı da var: Thanks for the company = Eşlik ettiğin için sağ ol · I have company = Misafirim var. Çoğulu companies.",
                    cek='companies', bic='companies', kar=['business'],
                    kal=[("It's a big [company].", 'Büyük bir şirket.', ['companies', 'follow']),
                         ('I work for a Turkish [company].', 'Bir Türk şirketinde çalışıyorum.', ['companies', 'follow'])]),
    'full': dict(tr='dolu / tok', ac="I'm full = Doydum · The hotel is full = Otel dolu · full name = ad ve soyad · full tank = dolu depo · full time = tam zamanlı. Karşıtı empty (boş).",
                 cek='fuller · fullest', bic='fuller fullest',
                 kal=[("I'm [full], thank you.", 'Doydum, teşekkürler.', ['fullest', 'follow']),
                      ("What's your [full] name?", 'Adınız soyadınız nedir?', ['fullest', 'follow'])]),
    'against': dict(tr='karşı, aykırı / -e dayalı', ac="against the law / rules = yasaya / kurallara aykırı · I'm against it = Ben buna karşıyım · I have nothing against it = Bir itirazım yok · against the wall = duvara dayalı. Vurgu sonda: \"ıGENST\".",
                    kal=[("It's [against] the law.", 'Yasalara aykırı.', ['between', 'without']),
                         ('I have nothing [against] it.', 'Buna bir itirazım yok.', ['between', 'since'])]),
    'front': dict(tr='ön, ön taraf', ac="in front of … = …-in önünde · the front door = ön kapı · front desk = resepsiyon · front seat = ön koltuk · at the front = önde. Karşıtı back (arka). \"frant\" diye okunur.",
                  cek='fronts', bic='fronts fronted fronting',
                  kal=[("It's in [front] of the hotel.", 'Otelin önünde.', ['fronts', 'full']),
                       ('Can I sit in the [front]?', 'Öne oturabilir miyim? (takside)', ['fronts', 'fronted'])]),
    'bye': dict(tr='hoşça kal', ac="goodbye'ın kısa, günlük hali: Bye! = Hoşça kal! · Bye-bye! (daha samimi) · Bye for now = Şimdilik hoşça kal. by (ile) ve buy (satın almak) ile aynı okunur.",
                kal=[('[Bye], see you later!', 'Hoşça kal, sonra görüşürüz!', ['Front', 'Full']),
                     ('[Bye] for now.', 'Şimdilik hoşça kal.', ['Front', 'Full'])]),
    'group': dict(tr='grup', ac="a group of friends = bir grup arkadaş · group tour = grup turu · group discount = grup indirimi · group photo = toplu fotoğraf. Restoranda kişi sayısı için party de denir.",
                  cek='groups', bic='groups grouped grouping', kar=['party'],
                  kal=[("We're a [group] of six.", 'Altı kişilik bir grubuz.', ['groups', 'grouped']),
                       ('Is there a [group] discount?', 'Grup indirimi var mı?', ['groups', 'grouped'])]),
    'almost': dict(tr='neredeyse, az kalsın', ac="almost ready = neredeyse hazır · almost there = neredeyse vardık · almost every day = neredeyse her gün · I almost forgot = Az kalsın unutuyordum.",
                   kal=[("I'm [almost] ready.", 'Neredeyse hazırım.', ['along', 'against']),
                        ("We're [almost] there.", 'Neredeyse vardık.', ['along', 'against'])]),
    'pound': dict(tr='pound (≈ yarım kilo) / sterlin', ac="Amerika'da ağırlık pound ile ölçülür: 1 pound ≈ 454 gram (yarım kilodan biraz az); kısaltması lb. Markette fiyat pound başınadır: two dollars a pound. İngiltere'nin parası da pound'dur (sterlin).",
                  cek='pounds', bic='pounds pounded pounding',
                  kal=[("It's two dollars a [pound].", 'Yarım kilosu iki dolar. (bir poundu)', ['pounds', 'pounded']),
                       ('I lost ten [pounds].', 'Dört buçuk kilo verdim. (on pound)', ['pound', 'pounded'])]),
    'picture': dict(tr='fotoğraf, resim', ac="take a picture = fotoğraf çekmek · Can you take our picture? = Fotoğrafımızı çeker misiniz? · a picture of … = …-in fotoğrafı / resmi. photo ile aynı anlamda kullanılır.",
                    cek='pictures', bic='pictures pictured picturing',
                    kal=[('Can you take our [picture]?', 'Fotoğrafımızı çeker misiniz?', ['pictured', 'picturing']),
                         ('Can I take a [picture]?', 'Fotoğraf çekebilir miyim?', ['pictures', 'pictured'])]),
    'dog': dict(tr='köpek', ac="Amerika'da köpekle karşılaşmak çok olağandır; sevmeden önce sahibine sormak kibarlıktır: Can I pet your dog? = Köpeğinizi sevebilir miyim? · hot dog = sosisli sandviç · Çoğulu dogs.",
                cek='dogs', bic='dogs',
                kal=[('Is your [dog] friendly?', 'Köpeğiniz uysal mı?', ['dogs', 'full']),
                     ("I'm afraid of [dogs].", 'Köpeklerden korkarım.', ['dog', 'dogged'])]),
    'decide': dict(tr='karar vermek', ac="I can't decide = Karar veremiyorum · Have you decided? = Karar verdiniz mi? (garson sorar) · decide to go = gitmeye karar vermek · It's up to you to decide = Karar senin. Vurgu sonda: \"diSAYD\".",
                   cek='decides · decided · deciding', bic='decides decided deciding',
                   kal=[("I can't [decide].", 'Karar veremiyorum.', ['decides', 'decided']),
                        ('Have you [decided] yet?', 'Karar verdiniz mi? (garson sorar)', ['decide', 'deciding'])]),
    'information': dict(tr='bilgi', ac="Sayılamaz: çoğul eki almaz, an ile kullanılmaz (some information = biraz bilgi). information desk = danışma · tourist information = turizm danışma bürosu. Konuşmada kısaca info denir.",
                        kal=[('Where is the [information] desk?', 'Danışma nerede?', ['almost', 'against']),
                             ('I need more [information].', 'Daha fazla bilgiye ihtiyacım var.', ['almost', 'against'])]),
    'system': dict(tr='sistem', ac="The system is down = Sistem çalışmıyor (kasada, bankada sık duyulur) · the subway system = metro ağı · health system = sağlık sistemi · Çoğulu systems.",
                   cek='systems', bic='systems',
                   kal=[('The [system] is down.', 'Sistem çalışmıyor.', ['systems', 'almost']),
                        ('How does the [system] work?', 'Sistem nasıl çalışıyor?', ['systems', 'against'])]),
    'town': dict(tr='kasaba / şehir (in town)', ac="a small town = küçük bir kasaba · in town = şehirde: I'm in town = Şehirdeyim · out of town = şehir dışında · downtown = şehir merkezi · hometown = memleket.",
                 cek='towns', bic='towns',
                 kal=[("I'm from a small [town].", 'Küçük bir kasabadanım.', ['towns', 'almost']),
                      ('Are you in [town] this week?', 'Bu hafta şehirde misin?', ['towns', 'against'])]),

    # ---------------- Gün 28 ----------------
    'nobody': dict(tr='hiç kimse', ac="no one ile aynı anlamda. İngilizcede tek olumsuzluk yeter: Nobody knows = Kimse bilmiyor (\"Nobody doesn't know\" denmez). Fiil olumsuzsa anybody gelir: I don't know anybody = Kimseyi tanımıyorum.",
                   kar=['anybody'],
                   kal=[('[Nobody] knows.', 'Kimse bilmiyor.', ['Any', 'Every']),
                        ("There's [nobody] here.", 'Burada kimse yok.', ['anybody', 'any'])]),
    'past': dict(tr='geçe (saatte), geçince / geçmiş', ac="Saat söylerken \"geçe\": ten past nine = dokuzu on geçe · half past nine = dokuz buçuk (Amerika'da çoğu zaman nine thirty). Yol tarifinde \"geçince\": past the bank = bankayı geçince. the past = geçmiş.",
                 kar=['last', 'ago'],
                 kal=[("It's half [past] nine.", 'Saat dokuz buçuk.', ['last', 'ago']),
                      ("That's all in the [past].", 'Hepsi geçmişte kaldı.', ['last', 'ago'])]),
    'class': dict(tr='ders, sınıf / mevki', ac="have a class = dersi olmak · take a class = ders almak · English class = İngilizce dersi. Uçakta ve trende \"mevki\": first class = birinci mevki · business class · economy class.",
                  cek='classes', bic='classes classed', kar=['course'],
                  kal=[('I have a [class] at nine.', 'Saat dokuzda dersim var.', ['classes', 'classed']),
                       ('Is this first [class]?', 'Burası birinci mevki mi?', ['classes', 'classed'])]),
    'office': dict(tr='ofis, büro', ac="post office = postane · doctor's office = muayenehane · ticket office = bilet gişesi · at the office = ofiste · office hours = çalışma saatleri.",
                   cek='offices', bic='offices',
                   kal=[('Where is the post [office]?', 'Postane nerede?', ['offices', 'past']),
                        ("I'm at the [office].", 'Ofisteyim.', ['past', 'against'])]),
    'chance': dict(tr='fırsat, şans / ihtimal', ac="Give me a chance = Bana bir fırsat ver · no chance = hiç ihtimal yok · by any chance = acaba, bir ihtimal: Do you have a pen, by any chance? \"Şanslı olmak\" için lucky denir.",
                   cek='chances', bic='chances chanced',
                   kal=[('Give me one more [chance].', 'Bana bir şans daha ver.', ['chances', 'chanced']),
                        ('Is there any [chance] of rain?', 'Yağmur ihtimali var mı?', ['chances', 'chanced'])]),
    'ring': dict(tr='yüzük / çalmak (zil, telefon)', ac="a ring = yüzük: wedding ring = alyans. Fiil olarak zil ve telefon için \"çalmak\": The phone is ringing = Telefon çalıyor · ring the bell = zili çalmak. Geçmişi rang.",
                 cek='rings · rang (çaldı) · ringing', bic='rings rang rung ringing', kar=['play'],
                 kal=[('My phone is [ringing].', 'Telefonum çalıyor.', ['ring', 'rang']),
                      ('I lost my [ring].', 'Yüzüğümü kaybettim.', ['rang', 'ringing'])]),
    'stick': dict(tr='yapışmak, sıkışmak / çubuk', ac="be stuck = sıkışmak, takılıp kalmak: The door is stuck = Kapı sıkıştı · I'm stuck in traffic = Trafikte kaldım. stick to … = …-e bağlı kalmak. İsim olarak \"çubuk, sopa\". Geçmişi stuck.",
                  cek='sticks · stuck (sıkıştı) · sticking', bic='sticks stuck sticking',
                  kal=[("I'm [stuck] in traffic.", 'Trafikte kaldım.', ['stick', 'sticking']),
                       ("Let's [stick] to the plan.", 'Plana bağlı kalalım.', ['sticks', 'stuck'])]),
    'piece': dict(tr='parça, dilim', ac="a piece of … = bir parça / dilim / tane …: a piece of cake = bir dilim pasta (deyim olarak \"çocuk oyuncağı\") · a piece of paper = bir kâğıt · a piece of luggage = bir parça bagaj. peace (barış) ile aynı okunur.",
                  cek='pieces', bic='pieces pieced', kar=['part', 'bit'],
                  kal=[('A [piece] of cake, please.', 'Bir dilim pasta, lütfen.', ['pieces', 'pieced']),
                       ('How many [pieces] of luggage?', 'Kaç parça bagaj? (havalimanında sorulur)', ['piece', 'pieced'])]),
    'pass': dict(tr='geçmek, uzatmak / kart (geçiş)', ac="pass the salt = tuzu uzatmak · pass a test = sınavı geçmek · pass by = önünden geçmek. İsim olarak \"geçiş kartı\": boarding pass = biniş kartı · day pass = günlük bilet. I'll pass = Ben almayayım.",
                 cek='passes · passed · passing', bic='passes passed passing', kar=['past'],
                 kal=[('Can you [pass] the salt?', 'Tuzu uzatır mısınız?', ['passes', 'passed']),
                      ("Here's my boarding [pass].", 'Biniş kartım burada.', ['passes', 'passed'])]),
    'service': dict(tr='hizmet, servis', ac="room service = oda servisi · customer service = müşteri hizmetleri · service charge = servis ücreti · out of service = hizmet dışı · no service = (telefon) çekmiyor.",
                    cek='services', bic='services serviced',
                    kal=[('Is [service] included?', 'Servis ücreti dahil mi?', ['services', 'serviced']),
                         ('The [service] was great.', 'Hizmet çok iyiydi.', ['services', 'serviced'])]),
    'alright': dict(tr='peki, tamam / iyi (sorun yok)', ac="all right'ın bitişik yazılışı; okay ile aynı işi görür: Alright = Tamam, peki · Are you alright? = İyi misin? · It's alright = Sorun değil · That's alright = Önemli değil.",
                    kar=['okay', 'fine'],
                    kal=[("[Alright], let's go.", 'Peki, gidelim.', ['Against', 'Along']),
                         ('Are you [alright]?', 'İyi misin?', ['almost', 'along'])]),
    'agree': dict(tr='katılmak, aynı fikirde olmak', ac="I agree = Katılıyorum · I agree with you = Size katılıyorum · I don't agree = Katılmıyorum · agree to … = …-i kabul etmek · Agreed! = Anlaştık! \"I am agree\" denmez.",
                  cek='agrees · agreed · agreeing', bic='agrees agreed agreeing',
                  kal=[('I [agree] with you.', 'Size katılıyorum.', ['agrees', 'agreeing']),
                       ("I don't [agree].", 'Katılmıyorum.', ['agrees', 'agreed'])]),
    'ninety': dict(tr='doksan', ac="nineteen (on dokuz) ile karıştırma: ninety'de vurgu başta (NAYNdi), nineteen'de sonda (nayn-TİİN). ninety-nine = doksan dokuz · ninetieth = doksanıncı. Amerikan okunuşunda t yumuşar.",
                   cek='ninetieth (doksanıncı)', bic='nineties ninetieth',
                   kal=[("It's [ninety] dollars.", 'Doksan dolar.', ['one', 'a']),
                        ("It's [ninety] miles away.", 'Doksan mil uzakta.', ['one', 'a'])]),
    'wife': dict(tr='eş, karı', ac="wife = kadın eş; erkek eş husband. my wife = eşim, karım · Çoğulu wives. Resmî formlarda spouse (eş) yazar.",
                 cek='wives', bic='wives',
                 kal=[('This is my [wife].', 'Bu benim eşim.', ['wives', 'happy']),
                      ('My [wife] is waiting outside.', 'Eşim dışarıda bekliyor.', ['wives', 'happy'])]),
    'record': dict(tr='kayıt, rekor / kaydetmek (ses, video)', ac="İsimken vurgu başta, \"REkırd\": kayıt, rekor, plak: medical records = sağlık kayıtları · a world record = dünya rekoru. Fiilken vurgu sonda, \"riKORD\": kaydetmek (ses, video): Can I record this? = Bunu kaydedebilir miyim?",
                   cek='records · recorded · recording', bic='records recorded recording', kar=['save'],
                   kal=[("It's a new world [record].", 'Yeni bir dünya rekoru.', ['records', 'recorded']),
                        ('Can I [record] this?', 'Bunu kaydedebilir miyim? (ses, video)', ['records', 'recorded'])]),
}

PHON = {}
