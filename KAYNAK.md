# Kelime Bavulu — Kelime listesi nasıl seçildi?

Son güncelleme: 11 Aralık 2026 (Aşama 1). Liste ve okunuşlar: **[LISTE.md](LISTE.md)**. Veri: `veri/liste.json`, `veri/okunus.json`, `veri/bonus.json`.
Bütün sayılar ve kararların ayrıntısı, programın ürettiği denetim raporunda: `veri/liste_rapor.md`.

## Kısaca

- Liste, gerçek konuşmadan çıkarılmış **iki bilimsel sıklık kaynağının ortak sırasıdır**: NGSL-Spoken 1.2 ve SUBTLEX-US.
- **450 kelime**, sıklık sırasıyla **30 güne** bölündü: günde 15 kelime.
- Bu 450 kelime (çekimli biçimleriyle: go, goes, went…) Amerikan film ve dizi konuşmalarında geçen sözcüklerin yaklaşık
  **%80'ini**, gerçek günlük konuşma derleminde (NGSL-Spoken) yaklaşık **%78'ini** oluşturur. Bu oranlar yaklaşıktır
  (nasıl hesaplandığı 7. bölümde).
- 450'nin dışında, Mehmet'in seçimiyle **30 kelimelik bonus bölüm** var: eksik sayılar, haftanın günleri, aylar (8. bölüm).

## 1. Neden bu iki kaynak?

İnternetteki "en çok kullanılan kelimeler" listelerinin çoğu gazete, kitap ya da web gibi **yazılı** metinlerden çıkarılmıştır
ya da kaynağı belirsizdir. Konuşma başkadır: "yeah, okay, gonna" konuşmada çok sık, yazıda seyrektir.

**NGSL-Spoken 1.2** — Browne, C. ve Culligan, B. (2013; sürüm 1.2: Ekim 2017)
- Senaryosuz, gerçek günlük konuşmalardan (Cambridge English Corpus'un üç konuşma bölümü) çıkarılmış, yabancı dil öğrencileri
  için hazırlanmış **721 kelimelik** liste. Yazarlarına göre senaryosuz konuşmanın %90'a kadarını karşılar.
- Kök temellidir: go, goes, went tek kelime sayılır.
- Lisansı açık: CC BY-SA 4.0.
- Zayıf yanı: derlem kapalıdır (başkası yeniden sayamaz), yaklaşık üçte ikisi İngiliz İngilizcesidir ve toplantı, ders gibi
  kurum konuşmalarını da içerir (bu yüzden issue, term, area gibi kelimeler yüksek çıkar).

**SUBTLEX-US** — Brysbaert, M. ve New, B. (2009), *Behavior Research Methods* 41(4), 977–990
- Amerikan film ve dizi altyazılarından çıkarılmış sıklık listesi (51 milyon sözcük; dosyada 49,7 milyon sözcük, 74.286 biçim).
- Araştırmalarda, kelimelerin ne kadar hızlı tanındığını yazılı kaynaklardan daha iyi tahmin ettiği gösterildi.
- Zayıf yanı: senaryolu film dilidir ("kill, gun, dead, sir" fazladır), biçim temellidir (went ayrı sayılır) ve rakamla yazılan
  sayıları hiç saymamıştır (3. bölüm).

İki kaynak birbirinin zayıf yanını dengeler: bir kelimenin listeye girmesi için **ikisinde de yeterince üst sırada** olması gerekir.

## 2. Nasıl seçildi? (adım adım)

1. **Adaylar:** NGSL-Spoken'ın 721 kökü. Aşağıdaki kurallarla 7'si elendi, 5 ünlem eklendi: **719 aday**.
2. **Kök birleştirme:** SUBTLEX'teki biçimlerin sayımları köklerinde toplandı. Örnek: go = go + goes + going + went + gone + gonna.
   Biçimler üç yerden geldi:
   - NGSL'nin biçim dosyası,
   - LemmInflect adlı dil bilgisi aracının ürettiği düzenli çekimler (NGSL dosyasında "-s" çekimleri yoktu: does, goes, women, cities…),
   - elle eklenenler: a → an; this → these; that → those; I → me, my; he → him, his; she → her, hers; we → us, our, ours;
     you → your, yours; it → its; they → them, their, theirs.

   Başka bir aday olan biçim eklenmedi: could, might, more ayrı kelimelerdir.
3. **İki sıra:** her adayın NGSL'deki sırası ve SUBTLEX'teki sırası (köke toplanmış sayıma göre).
4. **Ortak puan** = iki sıranın ortalaması. En küçük puanlı 450 kelime seçildi (eşitlikte NGSL sırası önde).
5. **30 güne bölme:** Gün 1 = 1.–15. sıralar … Gün 30 = 436.–450. sıralar. Gün içindeki tanıtım sırası, kalıplar anlamlı
   kurulabilsin diye içerik aşamasında değişebilir; günler arasında kaydırma yapılmaz.

## 3. Kaynak dosyalarında bulunan sorunlar ve çözümleri

| Sorun | Kanıt | Çözüm |
|---|---|---|
| **Excel bozulması:** NGSL dosyasında "true" kelimesi Excel'de TRUE mantıksal değerine dönmüş, sırası "#N/A" olmuş. | Sıralamadaki tek boşluk: 337 | true, 337. sıraya geri kondu. |
| **Konuşma dökümü işaretleri:** pause (NGSL 24.), unclear (26.), laugh (80.), laughter (131.), breath (307.), cough (438.). Bunlar kayıt yazıya geçirilirken konan [duraklama], [anlaşılmıyor], [gülüşme] gibi işaretler. | Filmlerde 49,7 milyon sözcükte pause 275, unclear 75, laughter 704 kez geçiyor. | Elendi. laugh gerçek bir kelime ama NGSL sırası işaretlerle şişmiş; filmlerdeki sıklığı listeye girmeye yetmiyor. |
| **Eksik çekimler:** NGSL biçim dosyasında "-s" çekimleri ve bazı zamir biçimleri yok. | does, goes, women, cities, me, your, these… yok | 2. bölümdeki gibi eklendi. |
| **Sayılar eksik sayılmış:** SUBTLEX'te rakam içeren tek bir girdi yok; altyazıda "20 dollars" gibi rakamla yazılan sayılar hiç sayılmamış. | twenty, filmlerde 49,7 milyon sözcükte yalnız 1.378 kez | Sayı kelimeleri, dollar ve percent için iki sıradan iyisi kullanıldı (çoğunlukla NGSL sırası). Böylece thirty, fifty, forty, twelve, nineteen, ninety, eighty, dollar, percent listeye girdi. |
| **'cause (= because):** altyazılarda, büyük ihtimalle NGSL dökümlerinde de, because'ın kısası "cause" diye yazılmış. | cause'un çekimleri (caused, causing, causes) kökün 0,15 katı; benzer fiillerde (happen, change, decide, allow, expect) 0,65–2,8 kat. | cause'a yalnız çekimleri kadar kök sayımı verildi, filmlerdeki "cause" sayımının %85'i because'a geçti. NGSL sırası güvenilir olmadığı için yalnız film sırası kullanıldı: cause 557. sırada, listede yok. 'cause konuşma biçimi "because" kartında öğretilecek. |
| **Kesme işaretli parçalar:** SUBTLEX "don't" sözcüğünü "don" + "t", "I'm" sözcüğünü "i" + "m" diye saymış. | | t → not; don, didn, doesn → do; m, re, isn, aren, wasn, weren, ain → be; ll, won → will; haven, hasn, hadn → have; 'd → would ile have arasında yarı yarıya. 's (is / has / iyelik eki) birbirinden ayrılamadığı için hiçbir köke sayılmadı; be ve have zaten en üst sıralarda. |
| **İki anlama gelen biçimler** | | left (sol / leave'in geçmişi) leave'e sayılmadı (NGSL de saymamış); won (won't / kazandı) will'e sayıldı (NGSL de öyle); lives (live / life) ikisine yarı yarıya. |

## 4. Eleme ve ekleme kuralları

- **Özel isimler** (kişi, yer adları): NGSL-Spoken'da yok.
- **Duraksama sesleri** (um, uh, er, hmm…): NGSL'de yok; eklenmedi.
- **Küfür ve kaba söz:** bloody (NGSL 451.) elendi.
- **Tekrarlar:** ok = okay. İngiliz yazımı Amerikan yazımına çevrildi (centre → center), çünkü Mehmet Amerikan aksanını seçti.
- **İşlevli ünlemler:** NGSL-Spoken ünlemleri hiç almıyor. Planda "oh, hello, hi gibi işlevli ünlemler listede kalır" dendiği için
  5 ünlem, NGSL sırası olmadığından yalnız film sırasıyla aday yapıldı. Hepsi listeye girdi: oh (49.), hey (76.), hello (166.),
  hi (175.), bye (396.).

## 5. İki kaynağın anlaşamadığı kelimeler

Bu kelimelerde iki kaynaktaki sıra 300'den fazla farklı. Karar, yöntemin kendisine (ortalamaya) bırakıldı; elle değiştirilmedi.
- **Filmlerde çok, gerçek konuşmada az:** kill (NGSL 643. / film 129. → ortak 370.), doctor, father, baby, miss, wife, marry,
  sleep, hit, brother.
- **Gerçek konuşmada (toplantı ve ders konuşmaları dahil) çok, filmlerde az:** sort ("sort of"; NGSL 91. / film 422. → 251.),
  issue, term, area, student, whether, round, obviously, pound (İngiliz parası).

## 6. Sınır

- Listeye son girenler (441.–450.): eighty, less, cost, foot, absolutely, grow, level, brother, win, card.
- Hemen dışarıda kalanlar (451.–470.): government, situation, sing, fire, throw, shop, short, yesterday, trouble, sixty, letter,
  food, item, date, involve, certain, enjoy, across, somewhere, eye.
- Sıra yönteme göre kesindir; "daha kullanışlı" diye elle kelime değiştirilmedi.

**Listede olmayıp filmlerde çok geçen kelimeler:** mr, sir, god, mom, son, excuse, alone, honey, beautiful, crazy, shut, dead…
Bunlar NGSL-Spoken'ın 721 kelimesinde yok (yani gerçek günlük konuşmada ilk 721'e girmiyorlar) ya da elenen gruplardan.
Yolcu için şart olan "Excuse me", "Thank you", "Nice to meet you" gibi ifadeler, listedeki kelimelerin **kalıpları** olarak
öğretilecek (örneğin "Excuse me", I kartında me biçimiyle).

## 7. Kapsama nasıl hesaplandı?

- **Filmler:** seçilen 450 kökün, çekimleri ve parçalarıyla birlikte SUBTLEX'teki toplam sayımı, bütün sözcüklerin %79,9'u.
- **Gerçek konuşma:** NGSL'nin her kelime için verdiği "U" değeri (milyon sözcükte tahmini geçiş sayısı) toplandı: %78,2.
  Aynı hesapla NGSL-Spoken'ın 721 kelimesinin tamamı %82,7 çıkıyor (yazarların %90'ı farklı bir sayım yöntemine dayanıyor).
- Bu oranlar yaklaşıktır: "Bu 450 kelime, konuşmada duyacağın sözcüklerin aşağı yukarı beşte dördü" demektir;
  kalan beşte birlik kısım çok sayıda, seyrek kelimeden oluşur.

## 8. Bonus bölümler (450'nin dışında)

Sıklık yöntemiyle 450'ye 20 sayı girdi (one–ten, twelve, nineteen, twenty, thirty, forty, fifty, eighty, ninety, hundred,
thousand). Kalanlar ve haftanın günleri, aylar NGSL-Spoken'da ya hiç yok ya da sınırın altında. Mehmet 11 Aralık 2026'da üç bonus
bölümü seçti. Bu 30 kelime 450 sayacına girmez, ayrı bölümlerde öğretilir:
- **Sayılar (11):** zero, eleven, thirteen, fourteen, fifteen, sixteen, seventeen, eighteen, sixty, seventy, million
- **Haftanın günleri (7):** Monday – Sunday
- **Aylar (12):** January – December

## 8b. Sıklık yönteminin dışından eklenen kelimeler (Seviye 31–36)

İlk 450 kelime (Seviye 1–30) yalnız yönteme göre seçildi. Sonradan Mehmet'in isteğiyle 90 kelime daha eklendi; bunlar ana sayaçta sayılır:
- **Seviye 31–34 (60 kelime, 15 Aralık 2026) — günlük hayat:** yolculuk, otel ve şehir, yemek, sağlık ve acil durum, alışveriş ve para.
  Ölçüt: yurt dışına yeni giden birinin ilk günlerde en çok ihtiyaç duyacağı, 450'de kartı olmayan somut kelimeler.
- **Seviye 35–36 (30 kelime, 16 Aralık 2026) — çok kullanılan ve en çok lazım olan:** iki ölçüt birlikte arandı.
  - 15 kelime, bu belgedeki ortak sıralamada 450'nin ardından gelenlerden (parantezde ortak sıra): yesterday (458), date (464),
    enjoy (467), city (475), husband (479), sister (523), hot (553), afternoon (554), near (569), cold (572), bill (573), weekend (596),
    evening (609), fill (638), tea (664). Aradaki soyut kelimeler (government, situation, item, involve, certain, general, program…)
    yolcunun gündelik ihtiyacı olmadığı için bilerek atlandı; yani bu 30 kelimede "sıra yönteme göre kesindir" kuralı geçerli değildir.
  - 15 kelime NGSL-Spoken'ın 721 köklük listesinde yok, ama SUBTLEX-US'ta (film ve dizi konuşmaları) sık geçiyor ve her gün lazım:
    excuse, welcome, repeat, slowly, spell, son, daughter, bank, apartment, rent, coffee, tired, password, careful, safe.
  Gerekçe ve tur düzeni: `kaynak/icerik/gun35_36.py` başındaki açıklama.

## 9. Okunuş ve fonetik yazım (IPA)

- **Türkçe harfli okunuş:** ses motorunun (Kokoro) o kelimeyi okurken kullandığı seslerden üretildi. Kartta yazan okunuş,
  kayıtta duyulanla aynıdır. Yaklaşıktır; vurgulu hece kalın yazılır.
- **IPA:** CMU Pronouncing Dictionary'den (Amerikan) alındı, Cambridge Dictionary'nin Amerikan yazım geleneğine göre yazıldı.
- 450 kelimenin **210'unda** Türkçede olmayan en az bir ses var: Amerikan r (131 kelime), w (43), geniş e / æ (35),
  th (32), ng (12), Amerikan hızlı t (8). Her kartta en çok iki uyarı gösterilir.
- 45 küçük kelime ve biçimin **tek başına** ve **cümle içindeki** okunuşu ayrıca verildi (to: "tuu" / cümlede "tı").
  Bunların 29'u listede başlık kelime; 16'sı (me, him, was gibi) başlık kelimelerin çekimli biçimi ve kalıplarda kullanılacak.
- Elle denetlenen kelimelerde ses motoru 12 kelimeyi öğretilecek okunuştan farklı okuyor. Bunlar ses kayıtlarında
  düzeltilecek:
  - live (liv), use (yuuz), close (klouz): ses motoru sıfat ya da isim okuyuşunu veriyor.
  - worry: ses motoru İngiliz okuyuşunu veriyor; öğretilecek olan Amerikan okuyuşu (**uö**ri).
  - than: kelime sesi güçlü biçimle olacak.
  - thirteen–nineteen: vurgu -teen hecesinde olacak (tör**tiin**). Ses motoru ilk heceyi vurguluyor; böyle okununca
    thirteen ile thirty birbirine karışır.
- Bilinen bir yakınlık: bad ve bed Türkçe harflerle ikisi de "bed" yazılır. Fark, "geniş e" uyarısıyla ve dinleme sorularıyla
  öğretilecek.

## 10. Lisans ve atıf

- **NGSL-Spoken:** Browne, C. ve Culligan, B. (2013). *The New General Service List – Spoken* (sürüm 1.2).
  https://www.newgeneralservicelist.com — Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0).
  Bu depodaki türetilmiş liste (`veri/liste.json`, `LISTE.md`) de **CC BY-SA 4.0** ile, bu atıfla yayınlanır.
- **SUBTLEX-US:** Brysbaert, M. ve New, B. (2009). Moving beyond Kučera and Francis… *Behavior Research Methods*, 41(4), 977–990.
  Araştırma amacıyla serbestçe dağıtılıyor. Ham dosya depoya konmadı; depoda yalnız türetilmiş sıralar var.
- **CMU Pronouncing Dictionary** (Carnegie Mellon Üniversitesi), **LemmInflect** (MIT lisansı), **Kokoro** ses motoru (Apache 2.0).

## 11. Yeniden üretme

```
# ham/ klasörüne: NGSL-Spoken_12_stats.csv, NGSL-Spoken_12_lemmatized_for_research.csv, subtlexus2.zip
pip install --break-system-packages lemminflect cmudict kokoro-onnx
python3 kaynak/liste.py                 # veri/liste.json, veri/elenenler.json, veri/liste_rapor.md
python3 -c "import json; L=json.load(open('veri/liste.json')); B=json.load(open('veri/bonus.json')); \
  open('/tmp/k.txt','w').write('\n'.join([x['kelime'] for x in L]+[b['kelime'] for b in B]))"
python3 kaynak/okunus.py --json /tmp/k.txt > veri/okunus.json
python3 kaynak/liste_md.py              # LISTE.md
python3 kaynak/liste.py --test && python3 kaynak/okunus.py --test     # sınamalar
```
