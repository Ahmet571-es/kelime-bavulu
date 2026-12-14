"""Gün 1–2 (sıra 1–30) içeriği — Aşama 2, 11 Aralık 2026.

Her kelime:
  tr   Türkçe anlam (konuşmada en sık anlam; en çok iki anlam, "/" ile). Soru seçeneklerinde de bu yazı çıkar, kısa tutulur.
  ac   Kartta anlamın altındaki kısa açıklama (isteğe bağlı).
  cek  Kartta gösterilecek çekimler / biçimler (isteğe bağlı).
  bic  Boşluk sorusundaki seçeneklerin hangi kelimeye ait olduğunu bulmak için biçimler (boşlukla ayrılmış; kartta görünmez).
  kal  Kalıplar: (İngilizce, Türkçe, boşluk seçenekleri). İngilizcede köşeli parantez boşluğu gösterir: "How [are] you?".
       Boşluk seçenekleri yanlış seçeneklerdir; doğru seçenek parantezin içindekidir. Yanlış seçenekler boşluğa konunca
       DOĞRU BİR CÜMLE ÇIKMAMALI (ikinci okumada tek tek denetlendi). Seçenekler o güne kadar tanıtılmış kelimelerden seçilir;
       motor, henüz tanıtılmamış kelimeye ait seçeneği atar.
SIRA: gün içindeki tanıtım sırası (kalıplar anlamlı kurulabilsin diye sıklık sırasından farklı olabilir; günler arası kaydırma yok).
"""

SIRA = {
    1: ['I', 'you', 'be', 'it', 'a', 'the', 'and', 'to', 'do', 'not', 'have', 'we', 'he', 'that', 'of'],
    2: ['this', 'what', 'they', 'she', 'in', 'on', 'go', 'get', 'know', 'like', 'for', 'will', 'but', 'so', 'there'],
}

K = {
    # ---------------- Gün 1 ----------------
    'I': dict(tr='ben', ac='Her zaman büyük harfle yazılır.',
              cek='me (beni, bana) · my (benim)', bic='me my',      # mine Gün 24'te kendi kartıyla geliyor (14 Aralık 2026'da buradan çıkarıldı)
              kal=[('Excuse [me].', 'Affedersiniz.', ['I', 'my']),
                   ('[I] am sorry.', 'Özür dilerim.', ['You', 'It'])]),
    'you': dict(tr='sen, siz', ac='Tek kişiye de çok kişiye de you denir.',
                cek='your (senin, sizin)', bic='your yours',
                kal=[('Thank [you].', 'Teşekkür ederim.', ['I', 'we']),
                     ('See [you] later.', 'Sonra görüşürüz.', ['I', 'we'])]),
    'be': dict(tr='olmak', ac='Cümlede am, is, are biçimine girer ve "-im, -sin, -dir" anlamı verir: I am = ben …-im.',
               cek='am, is, are · was, were · been', bic='am is are was were been being',
               kal=[('How [are] you?', 'Nasılsın?', ['is', 'am']),
                    ('Where [is] it?', 'O nerede? (bir şey için)', ['are', 'am'])]),
    'it': dict(tr='o (şey, hayvan)', ac='Cansız şeyler ve hayvanlar için "o"; "onu, ona" anlamında da kullanılır.',
               cek='its (onun — şey için)', bic='its',
               kal=[('How much is [it]?', 'Ne kadar?', ['the', 'a']),
                    ('[It] is OK.', 'Sorun değil.', ['The', 'Of'])]),
    'a': dict(tr='bir', ac='Tek bir şeyden söz ederken: a car = bir araba. Ünlüyle başlayan kelimeden önce an olur: an apple.',
              cek='an (ünlüden önce)', bic='an',
              kal=[('Just [a] minute.', 'Bir dakika.', ['of', 'to']),
                   ('[A] coffee, please.', 'Bir kahve, lütfen.', ['Of', 'To'])]),
    'the': dict(tr='belirli tanımlık', ac='Türkçede karşılığı yok. Bilinen, belli bir şeyden söz ederken kullanılır ("o, şu" anlamına yakın).',
                kal=[('Where is [the] bathroom?', 'Tuvalet nerede?', ['of', 'to']),
                     ('[The] check, please.', 'Hesap, lütfen.', ['Of', 'It'])]),
    'and': dict(tr='ve',
                kal=[("I'm fine, [and] you?", 'İyiyim, ya sen?', ['the', 'of']),
                     ('Wait [and] see.', 'Bekle ve gör.', ['the', 'of'])]),
    'to': dict(tr='-e, -a (yön) / -mek, -mak', ac='Bir yere doğru: to the airport = havalimanına. Fiilden önce: to go = gitmek.',
               kal=[('Nice [to] meet you.', 'Tanıştığımıza memnun oldum.', ['of', 'and']),
                    ('[To] the airport, please.', 'Havalimanına, lütfen.', ['Of', 'It'])]),
    'do': dict(tr='yapmak', ac='Soru ve olumsuz cümle kurmaya da yarar: Do you…? = …-uyor musun? · I don\'t = …-mam.',
               cek='does · did · done', bic='does did done doing',
               kal=[('[Do] you speak English?', 'İngilizce konuşuyor musunuz?', ['Is', 'Have']),
                    ('What [do] you do?', 'Ne iş yapıyorsun?', ['is', 'have'])]),
    'not': dict(tr='değil (olumsuzluk)', ac='Konuşmada çoğu zaman kısalır: do not → don\'t, is not → isn\'t.',
                cek="-n't (don't, isn't)",
                kal=[('[Not] bad.', 'Fena değil.', ['Of', 'It']),
                     ('[Not] now.', 'Şimdi değil.', ['Of', 'It'])]),
    'have': dict(tr='sahip olmak / -meli (have to)', ac='I have a car = Bir arabam var. · I have to go = Gitmem lazım.',
                 cek='has (he, she, it ile) · had', bic='has had having',
                 kal=[('I [have] a question.', 'Bir sorum var.', ['has', 'is']),
                      ('I [have] to go.', 'Gitmem lazım.', ['has', 'is'])]),
    'we': dict(tr='biz', cek='us (bizi, bize) · our (bizim)', bic='us our ours',
               kal=[('Where are [we]?', 'Neredeyiz?', ['us', 'our']),
                    ('Can [we] go now?', 'Şimdi gidebilir miyiz?', ['us', 'our'])]),
    'he': dict(tr='o (erkek)', ac='Erkekler için "o".',
               cek='him (onu, ona) · his (onun)', bic='him his',
               kal=[('[He] is here.', 'O burada.', ['Him', 'We']),
                    ('Is [he] OK?', 'O iyi mi?', ['him', 'we'])]),
    'that': dict(tr='şu, o / ki', ac='Uzaktaki şeyi gösterir: şu. Cümleleri de bağlar: ki.',
                 cek='those (şunlar)', bic='those',
                 kal=[('What is [that]?', 'Şu ne?', ['the', 'a']),
                      ('[That] one, please.', 'Şunu, lütfen.', ['It', 'Of'])]),
    'of': dict(tr='-in, -ın (iyelik) / -den', ac='İki şeyi bağlar: a cup of tea = bir fincan çay.',
               kal=[('[Of] course.', 'Tabii ki.', ['To', 'And']),
                    ('A cup [of] tea.', 'Bir fincan çay.', ['to', 'it'])]),

    # ---------------- Gün 2 ----------------
    'this': dict(tr='bu', ac='Yakındaki şeyi gösterir.', cek='these (bunlar)', bic='these',
                 kal=[('What is [this]?', 'Bu ne?', ['the', 'a']),
                      ('[This] is my friend.', 'Bu benim arkadaşım.', ['The', 'A'])]),
    'what': dict(tr='ne / hangi',
                 kal=[('[What] is your name?', 'Adın ne?', ['Of', 'The']),
                      ('[What] time is it?', 'Saat kaç?', ['The', 'Of'])]),
    'they': dict(tr='onlar', cek='them (onları, onlara) · their (onların)', bic='them their theirs',
                 kal=[('Where are [they]?', 'Onlar nerede?', ['them', 'their']),
                      ('[They] are late.', 'Geç kaldılar.', ['Them', 'Their'])]),
    'she': dict(tr='o (kadın)', ac='Kadınlar için "o".', cek='her (onu, ona, onun)', bic='her hers',
                kal=[('[She] is my wife.', 'O benim eşim.', ['Her', 'They']),
                     ('Where is [she]?', 'O nerede? (bir kadın için)', ['her', 'they'])]),
    'in': dict(tr='içinde, -de', ac='Bir şeyin içinde: in the car = arabada.',
               kal=[('Come [in], please.', 'Girin, lütfen.', ['of', 'the']),
                    ('He is [in] the car.', 'O arabada.', ['of', 'to'])]),
    'on': dict(tr='üstünde / açık (çalışıyor)', ac='Bir şeyin üstünde: on the table = masanın üstünde. Cihaz için: açık.',
               kal=[('Come [on]!', 'Hadi!', ['of', 'the']),
                    ('It is [on] the left.', 'Solda.', ['of', 'and'])]),
    'go': dict(tr='gitmek', cek='goes · went · gone', bic='goes went gone going',
               kal=[("Let's [go].", 'Hadi gidelim.', ['goes', 'went']),
                    ('[Go] straight.', 'Düz git.', ['Goes', 'Went'])]),
    'get': dict(tr='almak / (bir yere) varmak', ac='Çok anlamlı bir fiil: get it = anlamak, get up = kalkmak, get there = oraya varmak.',
                cek='gets · got', bic='gets got gotten getting',
                kal=[('I [get] it.', 'Anladım.', ['gets', 'is']),
                     ('How do I [get] there?', 'Oraya nasıl giderim?', ['gets', 'got'])]),
    'know': dict(tr='bilmek / tanımak', cek='knows · knew · known', bic='knows knew known knowing',
                 kal=[("I don't [know].", 'Bilmiyorum.', ['knows', 'knew']),
                      ('Do you [know] him?', 'Onu tanıyor musun?', ['knows', 'knew'])]),
    'like': dict(tr='sevmek, hoşlanmak / gibi', ac="I'd like … = … istiyorum (kibar istek).",
                 cek='likes · liked', bic='likes liked liking',
                 kal=[('I [like] it.', 'Hoşuma gitti.', ['likes', 'is']),
                      ("I'd [like] a coffee, please.", 'Bir kahve istiyorum, lütfen.', ['likes', 'go'])]),
    'for': dict(tr='için',
                kal=[('This is [for] you.', 'Bu senin için.', ['of', 'and']),
                     ('A table [for] two, please.', 'İki kişilik bir masa, lütfen.', ['to', 'on'])]),
    'will': dict(tr='-ecek, -acak (gelecek zaman)', ac="Konuşmada kısalır: I will → I'll.",
                 cek="'ll (I'll, you'll)",
                 kal=[('I [will] call you.', 'Seni arayacağım.', ['is', 'to']),
                      ('It [will] be OK.', 'Her şey yoluna girecek.', ['is', 'to'])]),
    'but': dict(tr='ama, fakat',
                kal=[('Yes, [but] not now.', 'Evet ama şimdi değil.', ['the', 'of']),
                     ('Sorry, [but] no.', 'Üzgünüm ama hayır.', ['the', 'of'])]),
    'so': dict(tr='öyle / çok', ac='I think so = Sanırım öyle. · so much = çok.',
               kal=[('Thank you [so] much.', 'Çok teşekkür ederim.', ['of', 'the']),
                    ('I think [so].', 'Sanırım öyle.', ['to', 'of'])]),
    'there': dict(tr='orada, oraya / (there is) var', ac='There is … = … var: There is a problem = Bir sorun var.',
                  kal=[('Over [there].', 'Şurada.', ['the', 'of']),
                       ('[There] is a problem.', 'Bir sorun var.', ['The', 'Of'])]),
}

# Okunuşu düzeltilerek üretilecek kayıtlar (ses motoru yanlış okuyor; konuşma tanıma yakalayamaz). Anahtar: kalıbın tam metni.
# "Excuse me": ses motoru excuse'u isim gibi ("ekskyuus") okuyor; fiil okunuşu "ikskyuuz" (ingilizce/kaynak/README.txt, 7 Aralık 2026).
PHON = {
    'Excuse me.': [('ɛkskjˈuːs', 'ɛkskjˈuːz'), ('ɪkskjˈuːs', 'ɪkskjˈuːz')],
}
