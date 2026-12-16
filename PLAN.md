# Kelime Bavulu — PLAN

**Konuşmada en çok kullanılan 450 İngilizce kelime.** Sesli, okunuşlu, kalıp içinde, aralıklı tekrarla.
Hedef kitle: yurt dışına gidecek, İngilizcesi sıfır ya da çok az olan Türkler. Telefonda kullanılır, link WhatsApp'tan paylaşılır.
Yayın adresi (Aşama 2'den sonra): https://ahmet571-es.github.io/kelime-bavulu/

Bu dosya projenin tek doğru kaynağıdır. Her aşamanın sonunda güncellenir.

---

## 0. Yeni sohbette nasıl devam edilir

Mehmet yeni bir sohbette **"450 Kelime uygulaması"** (ya da "Kelime Bavulu") yazınca:
1. Bu depoyu (Ahmet571-es/kelime-bavulu) aç, bu dosyayı baştan sona oku.
2. Aşağıdaki **Durum** tablosunda sıradaki aşamayı bul.
3. **Soru sormadan** o aşamayı yap. Mehmet'in kararları aşağıda yazılı, yeniden sorma.
4. Aşamanın sonunda: Durum tablosunu ve "Aşama günlüğü"nü güncelle, depoya gönder, Mehmet'e linki ve dürüst bir özet ver
   (ne yapıldı, ne denendi, ne denenmedi, gerçek telefonda denenmedi).

Çalışma kuralları (Mehmet'in):
- Sade Türkçe. Teknik terim kullanılırsa anlamı da söylenir. Mehmet yazılım bilmiyor ve İngilizce bilmiyor.
- Plan sunulur, seçenek varsa Mehmet seçer. Seçtikten sonra her adımda onay sorulmadan iş sonuna kadar yapılır.
- Dürüstlük: bitmemiş işe "bitti" denmez, denenmemiş şeye "denendi" denmez. Emin olunmayan yer açıkça söylenir.
- Kalite hızdan önemli, ama tek sohbet aşırı uzatılmaz. İş aşamalara bölünür.
- **Ahmet571-es/ingilizce deposuna asla yazılmaz.** Oradaki `kaynak/` klasörü yalnız örnek alınır, işe yarayan kopyalanır.
  (Okumak için: `git clone --depth 1 https://github.com/Ahmet571-es/ingilizce` — salt okunur yeter.)

---

## 1. Durum

| Aşama | İş | Durum |
|---|---|---|
| 0 | Plan, seçimler, depo, PLAN.md | ✅ Bitti (11 Aralık 2026) |
| 1 | 450 kelimelik liste, 30 güne bölme, KAYNAK.md, fonetik yazım (IPA) | ✅ Bitti (11 Aralık 2026): `LISTE.md`, `KAYNAK.md`, `veri/` |
| 2 | Uygulama iskeleti + ilk 30 kelime (Gün 1–2) + sesler + deneme yayını | ⏳ **Sıradaki** |
| 3 | Gün 3–10 (120 kelime) + bonus bölümler (30 kelime: sayılar, günler, aylar) | Bekliyor |
| 4 | Gün 11–20 (150 kelime) | Bekliyor |
| 5 | Gün 21–30 (150 kelime) | Bekliyor |
| 6 | Genel denetim ve yayın sürümü | Bekliyor |

**Kaynak dosyaları (Aşama 1'de kullanıldı):** Mehmet 11 Aralık 2026'da üç dosyayı sohbete ekledi. Ham dosyalar depoda yok
(`ham/`, `.gitignore`); türetilmiş bütün veriler depoda (`veri/`), sonraki aşamalar için ham dosyaya gerek yok. Listeyi yeniden
üretmek gerekirse (KAYNAK.md bölüm 11) dosyalar yine aşağıdaki iki yoldan biriyle alınır. Çalışma ortamının internet erişimi
bir izin listesiyle sınırlı; bu kaynakların siteleri listede yok:
- **Yol A — izin vermek (önerilen):** claude.ai'yi bir web tarayıcısında aç → Settings (Ayarlar) → Capabilities (Yetenekler) →
  izin verilen alan adlarına (allowed domains) şu üçünü ekle: `newgeneralservicelist.com`, `static1.squarespace.com`, `ugent.be`
  (NGSL dosyaları newgeneralservicelist.com'dan static1.squarespace.com'a yönlendiriyor.)
- **Yol B — dosyaları göndermek:** Şu dosyaları telefona indirip yeni sohbete ekle:
  - https://www.newgeneralservicelist.com/s/NGSL-Spoken_12_stats.csv
  - https://www.newgeneralservicelist.com/s/NGSL-Spoken_12_lemmatized_for_research.csv
  - https://www.ugent.be/pp/experimentele-psychologie/en/research/documents/subtlexus/subtlexus2.zip

Aşama 1 başlarken ikisi de yoksa: kaynak gerektirmeyen hazırlıkları yap (araçları kur, okunuş kurallarını ve IPA aracını hazırla,
Aşama 2'nin motor iskeletine başla), Mehmet'e erişimi tek cümleyle hatırlat. Kaynaksız liste uydurma.
(11 Aralık 2026: araçlar hazırlandı, bkz. bölüm 3.3. Erişim hâlâ kapalıydı; Mehmet'ten üç dosyayı sohbete eklemesi istendi.)

---

## 2. Mehmet'in kararları (11 Aralık 2026)

| Konu | Karar |
|---|---|
| Ad | **Kelime Bavulu** — alt yazı: "Konuşmada en çok kullanılan 450 İngilizce kelime" |
| Depo / adres | `Ahmet571-es/kelime-bavulu` → `ahmet571-es.github.io/kelime-bavulu` |
| Kelime kaynağı | **İki kaynak birlikte:** NGSL-Spoken 1.2 + SUBTLEX-US, sıra ortalaması |
| Aksan | **Amerikan** (ses kayıtları ve Türkçe harfli okunuşlar Amerikan İngilizcesine göre) |
| Tempo | **Esnek, günde 15 yeni kelime:** tekrar birikince yeni kelime azalır, ders ~15 dakikayı geçmez |
| Aşamalar | Önce iskelet + ilk 30 kelime (deneme), sonra kalan kelimeler gruplar hâlinde, en sonda genel deneme ve yayın |
| Bonus bölümler (11 Aralık, Aşama 1 sonunda) | 450'ye dokunmadan üç bonus bölüm: **eksik sayılar** (zero, eleven, thirteen–eighteen, sixty, seventy, million), **haftanın günleri**, **aylar** — 30 kelime, `veri/bonus.json` |

---

## 3. Kelime listesi (Aşama 1)

### 3.1 Kaynaklar ve neden bunlar
"En çok kullanılan kelimeler" listelerinin çoğu yazılı metinlerden (gazete, kitap, web) çıkar ya da kaynağı belirsizdir.
Konuşma için yazılı sıklık yanıltıcıdır (örneğin "yeah, okay, gonna, oh" yazıda seyrek, konuşmada çok sıktır). Bu yüzden iki **konuşma** kaynağı:

1. **NGSL-Spoken 1.2** — Browne, C. ve Culligan, B. (2013, sürüm 1.2: Ekim 2017). *The New General Service List – Spoken.*
   https://www.newgeneralservicelist.com/ngsl-spoken
   - NGSL derleminin (Cambridge English Corpus'tan) üç konuşma alt bölümü incelenerek çıkarıldı. 721 kelime;
     senaryosuz konuşmanın yaklaşık %90'ını karşılıyor.
   - Yabancı dil öğrencileri için hazırlanmış, kök (lemma) temelli; kelimelerin çekimli biçimlerini veren "research" dosyası var.
   - Lisans: Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0). Adı yazılarak kullanılabilir;
     türetilen kelime listesi (veri/liste.json) de aynı lisansla yayınlanır.
   - Zayıf yanı: derlem ticari ve kapalı (kimse yeniden sayamaz); yaklaşık üçte ikisi İngiliz İngilizcesi.
2. **SUBTLEX-US** — Brysbaert, M. ve New, B. (2009). *Moving beyond Kučera and Francis.* Behavior Research Methods, 41(4), 977–990.
   https://www.ugent.be/pp/experimentele-psychologie/en/research/documents/subtlexus
   - 51 milyon kelimelik Amerikan film ve dizi altyazısı. Kelime tanıma sürelerini yazılı kaynaklara dayalı ölçülerden daha iyi
     tahmin ettiği gösterildi; konuşma diline yakın, açık ve yaygın kullanılan bir ölçü. Araştırma amacıyla serbestçe dağıtılıyor.
   - Zayıf yanı: senaryolu diyalog (film dili: "sir, kill, gun, dead" fazla) ve kök değil biçim temelli (go / went ayrı sayılır).

İki kaynak birbirinin zayıf yanını dengeler: biri gerçek, senaryosuz konuşma (İngiliz ağırlıklı), öbürü büyük, açık, Amerikan diyalog.

### 3.2 Yöntem
1. Aday kümesi: NGSL-Spoken 1.2'nin 721 kelimesi (stats dosyasındaki sıra = **NGSL sırası**).
2. Kök birleştirme: NGSL "lemmatized_for_research" dosyasındaki biçim listesiyle SUBTLEX-US'teki biçimlerin sıklıkları
   köke toplanır (go = go + goes + went + gone + going). Böylece iki kaynakta "kelime" tanımı aynı olur.
   - SUBTLEX'te kesme işaretinden bölünmüş parçalar kurala göre dağıtılır (son hâli KAYNAK.md bölüm 3): `t` → not;
     `ll`, `won` → will; `re`, `m` → be; `d` → would ile have'e yarı yarıya; `s` (is / has / iyelik) hiçbir köke sayılmaz.
     (Bu kelimeler zaten en üst sıralarda; sıralamayı pratikte etkilemez.)
   - "gonna, wanna, gotta" → go / want / get (have got) altında sayılır; uygulamada kalıp olarak öğretilir.
3. **SUBTLEX sırası:** adaylar köke toplanmış SUBTLEX sıklığına göre sıralanır.
4. **Ortak puan** = (NGSL sırası + SUBTLEX sırası) / 2. Eşitlikte NGSL sırası öne geçer. En küçük puanlı 450 kelime seçilir.
5. Eleme (sıralamadan önce): özel isimler; duraksama ve dolgu sesleri (um, uh, er, erm, mm, hmm); küfür ve kaba sözler;
   harf adları. "yeah, yes, no, oh, okay, hello, hi" gibi işlevli ünlemler **kalır**. Sayılar, günler sıklıkları yetiyorsa kalır.
6. Elle denetim: puanı en iyi 600 aday tek tek okunur. Sınırdaki kelimeler (420–480. sıralar) ve iki kaynakta sırası 300'den
   fazla farklı olanlar KAYNAK.md'de listelenir, her biri için karar ve gerekçe yazılır.
7. 30 güne bölme: Gün 1 = 1–15. sıralar, Gün 2 = 16–30 … Gün 30 = 436–450. (Mehmet'in isteği: sıklık sırası.)
   Gün içindeki **tanıtım sırası** kalıplar anlamlı kurulabilsin diye değiştirilebilir; günler arası kaydırma yapılmaz.
   Not: Gün 1–3 neredeyse tamamen küçük kelimelerden (the, be, to, of, and, a, I, you…) oluşur; bunlar kalıp içinde öğretilir.
8. Çıktılar: `veri/liste.json` (sıra, kök, çekimli biçimler, iki kaynaktaki sıra, ortak puan, gün), `KAYNAK.md` (Türkçe,
   sade: hangi kaynak, neden, nasıl, elenenler ve gerekçeleri, lisans ve atıf). Uygulamanın "Nasıl çalışır?" ekranında kısa atıf.
9. Okunuş ve IPA (`kaynak/okunus.py`, bölüm 3.3): 450 kelimenin hepsi için `veri/okunus.json` üretilir; işaretlenenler elle karara bağlanır.

### 3.3 Aşama 1'in araçları (11 Aralık 2026'da yazıldı ve sınandı) — kaldığı yerden devam
Kurulum: `pip install --break-system-packages cmudict kokoro-onnx` (kokoro-onnx yalnız ses motorunun okuyuşunu çözmek için; model gerekmez).

**`kaynak/liste.py`** — listeyi çıkarır (bölüm 3.2'deki yöntem).
- Kaynak dosyaları depo kökündeki `ham/` klasörüne konur (`.gitignore`'da; ham kaynaklar depoya girmez — SUBTLEX yalnız araştırma
  amacıyla dağıtılıyor, depoya yalnız türetilmiş liste girer). Dosya adları: `NGSL-Spoken_12_stats.csv`,
  `NGSL-Spoken_12_lemmatized_for_research.csv`, `subtlexus2.zip`.
- Çalıştır: `python3 kaynak/liste.py` → `veri/liste.json`, `veri/elenenler.json`, `veri/liste_rapor.md`.
- Sütun adları kaynak dosyadan kendiliğinden bulunur ve rapora yazılır; **önce raporun "Dosyalar ve sütunlar" bölümü okunur**
  (yanlış sütun seçilmişse düzeltilir). SUBTLEX'in kesme işaretli kelimeleri nasıl saydığı (don't tek simge mi, "don" + "t" mi)
  dosyada görülüp doğrulanır.
- Elle karar: "Büyük harfle yazılmış adaylar" (özel isim mi?) → özel isimler `calistir(..., ozel_isim={...})` ile elenir;
  günler, aylar, English, Christmas kalır (OZEL_IZIN). "Sınırdakiler" ve "sırası 300'den çok farklı olanlar" tek tek okunur,
  kararlar KAYNAK.md'ye yazılır.
- Gerçek dosyalarda bulunan sorunlar için eklenen kurallar (ayrıntı ve kanıtlar KAYNAK.md bölüm 3–4):
  `ETIKET` (döküm işaretleri: pause, unclear, laugh, laughter, breath, cough), Excel "TRUE" düzeltmesi, `EK_BICIM`
  (an, these, those, zamir biçimleri) + LemmInflect çekimleri (`pip install --break-system-packages lemminflect`),
  `CIKAR_BICIM` (left ≠ leave, won → will, better/best yalnız good), `SIMGE` (sayılar, dollar, percent: SUBTLEX rakamları
  saymamış → iki sıradan iyisi), `OZEL_PAY` + `GUVENSIZ_NGSL` ('cause = because: cause'a yalnız çekim oranı kadar, NGSL sırası
  kullanılmaz), `EK_ADAY` (oh, hey, hello, hi, bye: yalnız SUBTLEX sırası).
- Sınama: `python3 kaynak/liste.py --test` (uydurma küçük dosyalarla 26 denetim; hepsi geçti).
- `kaynak/liste_md.py` → `LISTE.md` (30 gün + bonus; okunuş, IPA, notlar). Liste ya da okunuş değişince yeniden çalıştırılır.

**`kaynak/okunus.py`** — her kelime için Türkçe harfli okunuş, IPA, uyarılar.
- Türkçe okunuş **ses motorunun (Kokoro / espeak-ng en-us) okuyuşundan** üretilir: kartta yazan, öğrencinin duyduğu kayıtla aynı olur.
  Uzun ii / uu yalnız vurgulu hecede yazılır; Türkçe hecelemede kelime içinde "s + ünsüz" hece başı yapılmaz (excuse: iks**kyuuz**).
- IPA **CMU sözlüğünden** gelir (Cambridge Amerikan yazımı: iː, uː, ɑː, ɔː, ɝː, ɚ, t̬); sözlükte birden çok okunuş varsa ses motorunun
  okuyuşuna en yakını seçilir; ana vurgudan sonraki ikincil vurgu gösterilmez.
- **İşaretler (elle denetim):** sözlük ile ses motoru farklıysa, vurgu farklıysa, sözlükte yoksa. Bu işaretler yanlış okunacak
  ses kaydının erken haberidir. `HOMOGRAF` tablosu: yazılışı aynı, okunuşu anlama göre değişen kelimelerde (live, use, close, read,
  excuse, minute…) öğretilecek anlamın okunuşu; ses motoru farklı okuyorsa "PHON düzeltmesi gerekir" diye işaretler
  (11 Aralık denemesinde live → layv, use → yuus, close → klous, excuse → ekskyuus yakalandı).
- `ZAYIF` tablosu: 45 küçük kelime ve biçimin tek başına ve cümle içindeki (zayıf) okunuşu. Bu kelimelerde kartın ana okunuşu
  ve IPA'sı **tek başına** biçimdir (kelime sesiyle aynı); ses motoru tek başına zayıf okuyorsa (than) PHON işareti konur.
- `ELLE` (yalnız yeah → yea) ve `ELLE_IPA` (yeah, around, yourself, anybody, Saturday). Kural: okunuş **kayıtta duyulanla aynı**
  olmalı; "daha doğal" diye kayıttan farklı okunuş yazılmaz (really → **ri**ıli, actually → **ek**çuıli, kayıt böyle okuyor).
- `HOMOGRAF` tablosunda öğretilecek okunuşlar ve PHON gerektirenler: live, use, close, worry (Amerikan /ˈwɝːi/), than,
  thirteen–nineteen (vurgu -teen'de; ses motoru ilk heceyi vurguluyor, thirteen/thirty karışır).
- Çalıştır: `python3 kaynak/okunus.py kelime …` (tablo) ya da `python3 kaynak/okunus.py --json kelimeler.txt > veri/okunus.json`.
- Sınama: `python3 kaynak/okunus.py --test` (52 kelimede beklenen okunuş ve IPA; hepsi tuttu).

### 3.4 Sonuç (11 Aralık 2026) — ayrıntı KAYNAK.md, liste LISTE.md
- 719 aday → 450 kelime, 30 gün × 15. Kapsama (yaklaşık): film/dizi konuşmalarının %79,9'u, NGSL konuşma derleminin %78,2'si.
- `veri/liste.json`: sıra, kelime, yazım (I), gün, NGSL / SUBTLEX sırası, puan, sayılan biçimler.
  `veri/okunus.json`: 450 + 30 bonus kelimenin okunuşu (heceler, vurgu, tr, tr_md), IPA, uyarılar, işaretler, güçlü/zayıf biçim.
  `veri/bonus.json`: 30 bonus kelime (sayılar 11, günler 7, aylar 12). `veri/elenenler.json`, `veri/liste_rapor.md`.
- Okunuş denetimi: 450 kelimenin 14'ü işaretlendi, hepsi karara bağlandı; 12 kelimede (6'sı bonus) seste PHON düzeltmesi gerekecek.

---

## 4. Her kelimenin içeriği

```
kelime        think
çekimler      thinks, thought            (gerekiyorsa; kalıpta da görünür)
türkçe        düşünmek / sanmak          (konuşmada en sık anlam; en çok iki anlam)
okunuş        tink                        (Türkçe harflerle, YAKLAŞIK — ekranda "yaklaşık okunuş" yazar)
uyarı         ⚠️ "th" Türkçede yok        + tek cümlelik ipucu
zayıf okunuş  (yalnız küçük kelimelerde) to: "tu" tek başına · "tı" cümlede
ipa           /θɪŋk/                      (gizli satır: "Fonetik yazımı göster")
kalıplar      I think so. — Sanırım öyle.   |  What do you think? — Ne düşünüyorsun?
ses           kelime: kadın + erkek ses     kalıp: tek ses
```

### 4.1 Türkçe harfli okunuş kuralları (Amerikan)
Vurgulu hece **kalın** yazılır (ı**baut**). Okunuşun yaklaşık olduğu her kartta yazar.
Kurallar `kaynak/okunus.py` içinde uygulanır (TR_V, TR_C, UYARI); okunuş ses motorunun okuyuşundan üretilir (bölüm 3.3).
Bir kartta en çok iki uyarı gösterilir, önem sırası: θ, ð, w, æ, r, ŋ, hızlı t.

| Ses (IPA) | Okunuşta | Uyarı / ipucu | Örnek |
|---|---|---|---|
| θ | t | ⚠️ Türkçede yok: dil ucunu üst dişlerin arasına koy, üfleyerek "t" de | think → tink |
| ð | d | ⚠️ Türkçede yok: dil ucu dişlerin arasında, titreşimli "d" | the → dı, this → dis |
| w | u (kısa) | ⚠️ "v" değil: dudakları öne yuvarla, alt dudak dişe değmesin | we → uii, what → uat |
| v | v | alt dudak üst dişlere değer (w ile karıştırma) | very → veri |
| æ | e | ⚠️ ağzını "e"den çok daha geniş aç; e ile a arası | have → hev, can → ken |
| ə (vurgusuz) | ı | | about → ı**baut** |
| ʌ | a | kısa, rahat "a" | but → bat, come → kam |
| ɑ | a | geniş "a" | hot → hat, want → uant |
| ɪ / i | i / ii | ⚠️ kısa–uzun farkı anlamı değiştirir | it → it, see → sii |
| ʊ / u | u / uu | kısa–uzun | good → gud, you → yuu |
| ɝ / ɚ | ör / ır | ⚠️ Amerikan r: dil geriye kıvrılır, damağa değmez | work → uörk, never → nevır |
| ɔ | o | geniş, a'ya yakın | talk → tok |
| eɪ, aɪ, ɔɪ, aʊ, oʊ | ey, ay, oy, au, ou | | day → dey, now → nau, go → gou |
| ŋ | ng | ⚠️ sondaki g neredeyse duyulmaz, ses burundan | thing → ting |
| ɹ | r | ⚠️ dil damağa değmez, titremez | right → rayt |
| t (iki ünlü arası, Amerikan) | d | ⚠️ hızlı, hafif "d" gibi | water → uadır, better → bedır |
| tʃ, dʒ, ʃ, ʒ, j | ç, c, ş, j, y | | much → maç, just → cast, she → şii |

**Zayıf okunuşlar** (küçük kelimeler cümlede hep zayıf söylenir; dinleyip anlamak için şart):
a → ı, an → ın, the → dı (ünlüden önce dii), to → tı, of → ıv, and → ın, for → fır, from → frım, at → ıt, can → kın,
was → uız, were → uır, have → ıv, has → ız, do → dı, you → yı, your → yır, he → ii, her → ır, him → ım, them → dım,
us → ıs, some → sım, than → dın, that (bağlaç) → dıt, but → bıt, or → ır, as → ız, are → ır, am → ım, will → ıl.

### 4.2 Türkçe anlam kuralları
- Konuşmada en sık kullanılan anlam; gerekirse ikinci anlam ("/" ile). Üçüncü anlam yok.
- Karşılığı olmayan küçük kelimelerde kısa açıklama: "the: belirli tanımlık — Türkçede karşılığı yok; 'o, şu' anlamına yakın".
- Her anlam ikinci bir okumada tek tek kontrol edilir; kontrol sonucu aşama günlüğüne yazılır.

### 4.3 Kalıp kuralları
- Her kelimeye 1–2 kalıp: 2–6 kelimelik, günlük konuşmada gerçekten söylenen, hazır kullanılabilir ("get up", "I have to go").
- Küçük kelimeler (the, to, of, get, have…) **mutlaka** kalıp içinde öğretilir.
- Kalıplarda mümkün olduğunca o güne kadar öğretilmiş kelimeler kullanılır; ilk günlerde bu imkânsız olduğu için
  kalıbın tamamının Türkçesi verilir.
- Her kalıbın Türkçesi ve ayrı ses kaydı olur. "Boşluk doldur" sorusu kalıptaki hedef kelimeyle kurulur; boşluk doğru
  seçenekle dolunca ses metniyle aynı cümle çıkmalı (ingilizce/kaynak/keycheck.py örneği).

---

## 5. Sesler

- Ses motoru: **Kokoro** (kokoro-onnx, kokoro-v1.0.onnx + voices-v1.0.bin; GitHub thewh1teagle/kokoro-onnx, model-files-v1.0).
  İnsan kaydı **değil**; Mehmet'e böyle söylendi, uygulamada da gizlenmez.
- Kelimeler iki sesle: kadın `af_heart` + bir erkek ses (Aşama 2'de am_michael, am_fenrir, am_puck vb. adaylar dinlenir,
  konuşma tanıma başarısına göre seçilir). Kalıplar tek sesle (kadın/erkek kalıptan kalıba sırayla). Hız 0,92 (ingilizce'deki gibi);
  uygulamada "Yavaş dinle" (0,8 oynatma hızı).
- Denetim 1 — **konuşma tanıma:** Whisper small.en (sherpa-onnx). Tanınan metin beklenen metinle karşılaştırılır
  (ingilizce/kaynak/gen.py same(), variants(), canon()). Geçmeyen kayıt başka ses / hız ile yeniden üretilir; olmazsa raporlanır.
- Denetim 2 — **fonem denetimi:** konuşma tanımanın yakalayamadığı hatalar için motora giden fonemler sözlükteki okunuşla
  (CMUdict) karşılaştırılır (ingilizce/kaynak/phoncheck.py mantığı). Özellikle:
  - eş yazımlı kelimeler: read, live, use, close, lead, minute, record, present, excuse…
  - eş sesliler (konuşma tanıma ayıramaz): to/two/too, for/four, know/no, right/write, there/their/they're, hear/here,
    by/buy/bye, one/won, would/wood, our/hour, see/sea, be/bee, new/knew, son/sun, week/weak, wait/weight…
  - tek başına okunan küçük kelimeler (a, the, of): motor bozuk okuyorsa "taşıyıcı cümle" yöntemi (ingilizce gen.py letter():
    kelime bir cümle içinde üretilip kesilir) ve iki denetimden de geçirilir.
- **Okunuşu düzeltilerek üretilecek kayıtlar** (`veri/okunus.json`'da "PHON" işaretli, 12 kelime): live /lɪv/, use /juːz/,
  close /kloʊz/, worry /ˈwɝːi/, than /ðæn/ (kelime sesi güçlü biçim), thirteen, fourteen, fifteen, sixteen, seventeen, eighteen,
  nineteen (vurgu -teen hecesinde: /ˌθɝːˈtiːn/ …). Fonemler `veri/okunus.json`'daki `ipa` / `cmu` alanından alınır; üretimden sonra
  phoncheck ile motora giden fonemlerin bu okunuşla aynı olduğu doğrulanır. Bu kelimeler kalıp içinde de geçerse aynı düzeltme kalıba da uygulanır.
- **Küçük kelimelerin kelime sesi** = tek başına (güçlü) biçim; kartta "tek başına: … · cümlede: …" yazar; zayıf biçim kalıp seslerinde duyulur.
- Kayıt numaraları kalıcıdır (`audiomap.json`: ad → numara; var olan numara değişmez, yeni kayıt sondan numara alır).
  Dosya adı metinden türetilir; aynı ada düşen farklı metinler (were / we're, its / it's, well / we'll) adlı kayıtla çözülür (ingilizce README'deki DIALOGS notu).
- Tahmini: ~900 kelime kaydı + ~700 kalıp kaydı ≈ 1.600 kayıt, 48 kbps mono mp3, toplam ~15–20 MB.
  Üretim + denetim kayıt başına ~3 saniye (2 işlemcili çalışma ortamı).
- Her aşamanın sonunda: kaç kayıt üretildi, kaçı ilk denemede geçti, hangileri yeniden üretildi, hangileri hâlâ şüpheli — Mehmet'e yazılır.

---

## 6. Ezber yöntemi

### 6.1 Kutu sistemi (aralıklı tekrar)
Her kelimenin bir kutusu (0–6) ve bir sonraki soru günü vardır.

| Kutu | Sonraki soru |
|---|---|
| 0 | aynı ders içinde (yeni kelime) |
| 1 | 1 gün sonra |
| 2 | 2 gün sonra |
| 3 | 4 gün sonra |
| 4 | 7 gün sonra |
| 5 | 14 gün sonra |
| 6 | 30 gün sonra |

- Doğru → bir üst kutu. Yanlış → aynı derste 3–5 soru sonra yeniden sorulur, kutusu 1'e iner (ertesi gün gelir).
- Gün, telefonun yerel saatiyle **gece 04:00'te** değişir (gece geç saatte çalışan kişinin günü bölünmesin).

### 6.2 Soru türleri ve sırası (kolaydan zora)
1. **Dinle ve doğru kelimeyi seç** (ses) — 4 seçenek.
2. **İngilizceyi gör (ve duy), Türkçesini seç** — tanıma.
3. **Türkçeyi gör, İngilizcesini bul** — önce seçenekli, sonra **harflerden diz** (Türkçeden İngilizceye).
4. **Kalıptaki boşluğu doldur** — seçenekli.
5. **Duyduğun kalıbı seç** (ses) — 3 seçenek.

| Kutu | Kullanılan türler |
|---|---|
| 0 | kart + 1, 2 |
| 1 | 2, 1, 3 (seçenekli) |
| 2 | 3 (seçenekli), 4, 5 |
| 3+ | 3 (harflerden diz), 5, 4, 1 — en uzun süredir sorulmayan tür öne geçer |

Yanlış seçenekler: o güne kadar tanıtılmış kelimelerden; aynı türden (fiile fiil) ve mümkünse sesçe/yazımca benzer olanlar.
Dinleme sorularında Türklerin karıştırdığı çiftler tercih edilir (live/leave, walk/work, full/fool, bad/bed, very/well) —
ikisi de tanıtılmışsa.

### 6.3 Günlük ders
> **12 Aralık 2026'dan beri geçersiz — yerine 6.8 (seviye düzeni).** Yeni kelimeler artık yalnız seviyelerle gelir; aşağıdaki
> günlük dersin tekrar kısmı "Günlük tekrar" olarak kaldı (yeni kelime getirmez, en çok ~100 tekrar). Esnek tempo ve "5 yeni kelime
> daha" kalktı. Aşağıdaki metin tarih için duruyor.

1. Zamanı gelmiş tekrarlar (en çok gecikmiş ve kutusu düşük olan önce).
2. Yeni kelimeler: kart (ses, okunuş, anlam, kalıplar) → hemen 2 kolay soru → dersin sonunda bir kez daha.
3. Gün sonu ekranı.

**Esnek tempo (Mehmet'in seçimi):** tahmini süre = tekrar sayısı × 7 sn + yeni kelime × 45 sn.
Yeni kelime sayısı 15'ten başlar; tahmini süre 15 dakikayı aşmayacak kadar azaltılır (gerekirse 0).
Tekrarlar tek başına 15 dakikayı aşıyorsa (uzun ara verilmişse) en çok ~100 tekrar sorulur, kalanı ertesi güne kalır.
Günlük hedef bitince "İstersen 5 yeni kelime daha" düğmesi çıkar (isteğe bağlı).
Kural uygulamanın "Nasıl çalışır?" ekranında sade Türkçeyle anlatılır.

### 6.4 "Ezberlendi" kuralı
Bir kelime şu dördü **birlikte** sağlanınca ezberlenmiş sayılır:
1. En az **3 farklı günde** doğru bilinmiş.
2. Doğrulardan en az biri **Türkçeden İngilizceye** (tür 3).
3. En az biri **sesle** (tür 1 ya da 5).
4. Kutusu **4 ya da üstü** — yani son doğru cevap en az 4 gün aradan sonra verilmiş (kısa süreli değil, kalıcı hafıza).

- 2. ya da 3. şart eksikse, sıradaki soruda eksik tür zorla seçilir.
- En erken: tanıtıldığı gün + 1 + 3 + 7. gün → yaklaşık 1 hafta sonra. 30. günün kelimeleri ~37. günde ezberlenebilir;
  tam bitiş ~5–6 hafta (Mehmet'e söylendi).
- Ezberlenmiş kelime yanlış bilinirse "ezberlendi" durumunu kaybeder, sayaç 1 düşer; şartlar yeniden sağlanınca geri sayılır.
  Sayaç her zaman o anki gerçeği gösterir.

### 6.5 Sınavlar
- Her 50 yeni kelime tanıtıldığında (50, 100 … 450) **karışık sınav**: 25 soru (20'si o 50 kelimeden, 5'i önceki kelimelerden),
  bütün türler, ipucu yok. Sonuç ekranı + yanlışların listesi. Toplam 9 sınav.
- Sonda **büyük sınav**: 60 soru, 450 kelimenin hepsinden.
- Sınavda yanlış yapılan kelime kutu 1'e döner ve **Yanlışlarım** listesine girer (kaybolmaz). Sınavdaki doğru cevaplar
  "farklı gün / tür" şartlarına sayılır ama kutuyu ilerletmez.
- Yanlışlarım: son yanlış yapılan ve hâlâ kutu 1–2'de olan kelimeler; istenince ayrıca çalışılabilir.

### 6.6 Oyun öğeleri (dersi gölgelemeyecek kadar)
- Puan: doğru +10, sınavda doğru +20. Süre baskısı yok.
- Günlük hedef halkası: günün dersini bitirmek.
- Gün serisi: hedefin tamamlandığı ardışık günler.
- Sayaç: "Ezberlediğim kelime: 120 / 450".
- Rozetler: her 50 ezberlenmiş kelimede bir; sınavı %80 ve üstüyle geçmek.

### 6.7 Bonus bölümler (Mehmet'in seçimi, 11 Aralık 2026)
- Üç bölüm: **Sayılar** (11), **Haftanın günleri** (7), **Aylar** (12) — `veri/bonus.json`. 450 sayacına girmez; ayrı sayaç
  ("Bonus: 12 / 30"). Aynı kutu sistemi ve "ezberlendi" kuralı; günlük derse, kişi bölümü başlattıktan sonra tekrarları girer.
- Bölüm, kişi isteyince başlar (Kelimelerim → Bonus). Öneri satırı: Sayılar, listedeki sayılar tanıtıldıktan sonra (Gün 10'dan sonra);
  günler ve aylar her zaman. Bir bölümün yeni kelimeleri günlük 15 yeni kelime sınırına sayılmaz ama esnek tempo süre sınırına sayılır.
- -teen / -ty farkı (thirteen / thirty) dinleme sorularında ayrıca çalıştırılır (fiyat ve saat dinlerken en sık karışan çift).
- 12 Aralık 2026'dan beri her bonus bölüm bir **bonus seviyesi** (Seviyeler ekranının altında, sırayla açılma şartı yok; 11 → 3+3+3+2,
  7 → 3+4, 12 → 3+3+3+3 tur). İçerik yazılınca kendiliğinden görünür.
- **15 Aralık 2026: bonus içeriği yazıldı ve yayınlandı** (`kaynak/icerik/bonus.py`, sesler 1801–1920). Ana ekranda "Bonus bölümler"
  satırı; Seviyeler'in altında üç bölüm, kelimeleriyle. Boşluk sorularında yanlış seçenek aynı bölümden başka gün / ay / sayıdır
  (tek doğru cevabı cümlenin altındaki Türkçe belirler); sayılarda ilk seçenek -teen / -ty eşidir. Ayrıntı: DEVAM.md günlüğü.
- **15 Aralık 2026 (akşam): beş bonus bölüm daha, 60 kelime** (Mehmet'in isteği; seçim Claude'da): Yolculuk, Otel ve şehir, Yemek,
  Sağlık ve acil durum, Alışveriş ve para — 12'şer kelime, 450'nin dışında. Toplam 8 bonus bölüm, 90 bonus kelime. Kelimeler ve
  seçim ölçütü DEVAM.md günlüğünde ve `kaynak/icerik/bonus.py`'nin başında.
- **15 Aralık 2026 (gece): bu 60 kelime Mehmet'in isteğiyle ana seviyelere taşındı** (Seviye 31–34, sıra 451–510; bölüm 6.11). Bonus
  bölümler yine üç tane, 30 kelime. Sayaç 510.

### 6.8 Seviye düzeni (Mehmet'in isteği ve seçimleri, 12 Aralık 2026)
Mehmet uygulamayı kullandı, eski günlük dersi kullanışlı bulmadı; seviye seviye, sürekli tekrar ettiren bir düzen istedi.
- **Seviye** = bir günün 15 kelimesi (Seviye n = Gün n, liste sırası). 30 seviye; hazır olanlar görünür.
- Bir seviye **3'er kelimelik 5 tur**: 3 kart (anlam, okunuş, ses, kalıplar) → her kelimeye **bir telaffuz sorusu** → 3 kelimeyi
  Türkçeleriyle **eşleştirme**. Telaffuz sorusu **sırayla** (Mehmet'in seçimi "ikisi sırayla"): tür 1 "sesi dinle, kelimeyi bul"
  (seçenekler: turun kelimeleri + daha önce öğrenilmiş, sesi benzeyen bir kelime) ve tür 6 "kelimeyi gör, okunuşu bul" (tuzaklar:
  kelimenin harf harf Türkçe okunuşu — worry → "vori", know → "knov" — ve okunuşu benzeyen kelimeler). Sesteş kelimeler (to / two /
  too, and / end …) bu iki soruda birbirine seçenek olmaz.
- **Birikimli tekrar** (Mehmet'in isteği, 12 Aralık 2026 öğleden sonra: "seviyenin içinde önceki turların kelimeleri de gelsin"):
  2. turdan itibaren eşleştirme 3 yeni + **önceki turlardan 3 kelime** (6'lı). Seçim: bu derste eski kelime olarak en az gelmiş olanlar,
  eşitlikte bu derste yanlış yapılanlar, sonra en eski tur; Türkçesi çok yakın (kar) kelime aynı eşleştirmeye girmez. Sonuç: 1–4.
  turların kelimeleri seviye içinde en az bir kez geri gelir (motortest: %99; kar yüzünden ertelenen birkaç kelime hariç), 5. turun
  kelimeleri seviye sonu tekrarında ve ertesi gün günlük tekrarda. Seviye ~2 dakika uzadı (yaklaşık 12 dakika).
- Yanlış yapılan kelime **turun sonunda bir kez daha** sorulur (eşleştirme yanlışı Türkçeden seçme sorusuyla); aynı turda ikinci kez eklenmez.
- Seviye bitince **isteğe bağlı "15 kelimeyi tekrar et"**: 5'lik eşleştirme + 5 karışık soru (Türkçeden seçme, ses, boşluk, okunuş,
  anlam), üç bölüm. Ya da "Tekrarı atla, sonraki seviyeye geç".
- Seviyeler **sırayla açılır** (Mehmet'in seçimi). Günde **istediği kadar** seviye (Mehmet'in seçimi); günlük hedef 1 seviye
  (hazır seviyelerin hepsi bittiyse günlük tekrarı bitirmek). Yarıda bırakılan seviye biten turlardan devam eder.
- Seviyede ilk cevaplanan kelime kutu 1'e girer, **ertesi gün "Günlük tekrar"da** sorulur (kutu sistemi 6.1, "ezberlendi" kuralı 6.4
  ve sınavlar 6.5 aynen). Günlük tekrar ana ekranda ayrı düğme (Mehmet'in seçimi "ayrı düğme olarak kalsın").
- Soruda gösterilen Türkçede, içinde kelimenin kendisi geçen İngilizce parantez gizlenir ("çok (a lot)" → "çok"); geri bildirimde tamamı görünür.
- **Eski sürümden geçiş:** seviye kaydı olmayan seviyede, baştan cevaplanmış kelimelerin bitirdiği turlar biter sayılır (eski sürüm
  kelimeleri sırayla tanıttığı için). Kelime kayıtlarına dokunulmaz. Yedek (KB1-) artık seviyeleri de taşır; seviyesiz eski yedek
  yüklenince seviyeler kelimelerden çıkarılır.
- Ekranlar: ana ekran (sıradaki seviye + "Günlük tekrar" + hedef notu), ders içinde "Yeni kelime 1/3 · Tur 2/5" etiketi, eşleştirme
  (İngilizceye dokununca sesi çalar; yanlış çift kırmızı yanıp söner), seviye sonu ekranı, "Seviyeler" ekranı (eski "Kelimelerim";
  bitmiş seviyede "Tekrar et" / "Baştan yap", sıradakinde "Başla / Devam et", sonrakiler kilitli).

### 6.9 Ezber odağı ve bitirileni yeniden yapma (14 Aralık 2026)
Mehmet: "Tamamen ezber odaklı bir uygulama olsun; isteyen, bitirdiği bölümü tekrardan yapabilsin." İnceleme sonunda değişenler:
- **Tur tekrarı:** biten her tur tek başına yeniden yapılır (Seviyeler → seviyeye dokun → turun yanında "Yeniden"): o turun 3 kartı,
  3 telaffuz sorusu, eşleştirme (önceki turlardan 3 kelimeyle). Seviye kaydını değiştirmez; doğru cevap kutuyu ilerletmez, yanlış cevap
  kelimeyi kutu 1'e indirir (ertesi gün günlük tekrar).
- **Baştan başla:** yarıda duran seviye 1. turdan yeniden başlatılabilir; biten tur sayısı azalmaz, "Devam et" yine kaldığı turdan sürer.
  Bitmiş seviyede "Baştan yap" ve "15 kelimeyi tekrar et" eskisi gibi. Bonus bölümde de bitince ikisi birlikte çıkar.
- **Seviyeler ekranı:** yalnız sıradaki seviye açık gelir ve ekran oraya kaydırılır (eskiden 22 seviyenin hepsi açıktı; sıradaki seviye
  çok aşağıda kalıyordu). Açılan seviyede kelimeler tur tur, tanıtım sırasıyla görünür. Karttan ya da dersten dönünce ekran kaldığı
  yerde açılır. Seviyeler'den başlatılan ders ✕ ile kapatılınca Seviyeler'e dönülür.
- **Günlük hedef:** günlük tekrarı bitirmek, bir seviyeyi baştan sona bitirmek (yeni ya da yeniden) ya da seviye tekrarını bitirmek.
  Eskiden yalnız yeni seviye sayılıyordu: yalnız tekrar yapan kişinin serisi bozuluyor, hazır seviyelerin hepsi bitip o gün tekrar da
  yoksa hedef hiç tamamlanamıyordu. Tek tur tekrarı ve karışık tekrar hedefe sayılmaz.
- **Önce tekrar:** zamanı gelen "Günlük tekrar" ana ekranda seviye düğmesinin üstünde ve vurgulu durur (ezberin asıl yapıldığı yer).
- **Karışık tekrar:** o gün sorulacak tekrar yokken ana ekranda çıkar: öğrenilmiş kelimelerden en uzun süredir sorulmayan 20 tanesi
  (eşitlikte kutusu düşük olan). İstenildiği kadar tur atılır; her turda başka kelimeler gelir. Doğru cevap kutuyu ve tekrar gününü
  değiştirmez (aralıklı tekrarın takvimi bozulmaz), yanlış cevap kutu 1'e indirir ve Yanlışlarım'a girer.
- **Tur sonu hatırlama** (aynı gün, Mehmet: "uygulama kelimeleri ezberletme odaklı olacak; ne gerekiyorsa yap"): eşleştirmeden sonra
  turun her kelimesi bir kez Türkçeden İngilizceye sorulur (tür 3, "Hatırla: İngilizcesi hangisi?"). Eşleştirme eleyerek de çözülür;
  bu soru kelimeyi tek başına akıldan çağırtır. Tur: 3 kart → 3 telaffuz sorusu → eşleştirme → 3 hatırlama (10 öğe; seviye 35 → 50
  öğe, yaklaşık 15 dakika). Eşleştirmede yanlış yapılan yeni kelime için ayrıca yeniden sorma eklenmez (hatırlama sorusu aynı tür);
  hatırlamada yanlış yapılan kelime turun sonunda bir kez daha sorulur.
- **Yeni soru türü 8 — "Dinle, Türkçesini seç":** kelimenin yazısı gösterilmez, yalnız sesi çalar; 4 Türkçe seçenek. Konuşmada
  gereken beceri (duyduğunu anlamak) daha önce hiç sorulmuyordu. Kutu 1, 2 ve 3+ tür listelerine, seviye tekrarına (tür 2'nin yerine)
  ve sınavlara girdi; "sesle doğru" şartına sayılır. Aynı okunan kelimenin (to / two / too) Türkçesi seçenek olmaz.
- Düzeltilen yanlış metinler: bitmiş seviyeyi yeniden yaparken ✕'e basınca "kaldığın turdan devam edersin" deniyordu (yeniden yapma
  kaldığı yerden sürmez); yeniden bitirince "bu 15 kelime yarından itibaren günlük tekrarda sorulacak" deniyordu; Yanlışlarım'da
  "doğru bildikçe listeden çıkarlar" yazıyordu ama kelime yalnız günlük tekrarda iki kez üst üste doğru bilinince çıkar.

### 6.11 Ezber odaklı düzen (Mehmet'in seçimleri, 15 Aralık 2026)
Mehmet: "uygulama kullanımı çok kolay, kullanıcı dostu olsun; tam anlamıyla kullanan kişiye ezberletecek, tam bir ezber odaklı uygulama
olsun." Soruldu, şunları seçti:
- **60 kelime sonda, sırayla:** Seviye 31–34 (30. seviyeden sonra açılır). Sayaç 450 → 510; ilk 450 sıklık sırasıyla, son 60 günlük hayat.
- **Önce tekrar, sonra yeni:** zamanı gelen günlük tekrar bitmeden yeni kelime getiren seviye (ve bonus bölüm) başlamaz; basılırsa günlük
  tekrar açılır. Günde en çok 100 tekrar sorulduğu için engel sınırlıdır. Biten seviyeyi / turu yeniden yapmak ve ezber sınavı engellenmez.
- **Yanlış kelime peşini bırakmaz:** yanlış yapılan kelime aynı derste **iki kez** doğru yapılana kadar yeniden sorulur (seviyede turun
  sonunda; önce yanlış yapılan türle, sonra harflerden dizerek). Yeniden sormada yine yanlış yapılırsa sayaç baştan başlar.
- **Her turda yazarak hatırlama:** turun sonunda her kelimenin Türkçesi gösterilir, İngilizcesi harflerden dizilir (seçenek yok).
- **Hepsi doğru olmadan bitmez:** 5 turdan sonra **ezber sınavı** — seviyenin 15 kelimesi tek tek; yanlış yapılan iki kez doğru yapılana
  kadar gelir. Sınav bitmeden seviye bitmiş sayılmaz, sonraki seviye açılmaz, günlük hedef tamamlanmaz. Yarıda bırakılırsa ders yalnız
  sınavdan sürer. Önceki sürümlerde biten seviyeler bitmiş kalır.
- **Tek büyük "Devam et" düğmesi:** ana ekranda sırada ne varsa onu açan tek düğme; öteki her şey altındaki menüde.
- **İlk açılışta kısa tanıtım:** hiç ilerlemesi olmayan kişiye üç ekran; "Geç" ile atlanır; bir daha çıkmaz.
Seçilmeyenler (yapılmadı): doğru cevaptan sonra kendiliğinden geçme; yazıları azaltma.

### 6.12 Ezber odağı incelemesi ve 30 kelime daha (16 Aralık 2026)
Mehmet: "uygulamaya en çok kullanılan, insanlara en çok lazım olacak 30 kelime daha ekle… uygulama tamamen kelime ezberleme odaklı
olacak şekilde tespit ettiğin tüm eksiklikleri sormadan hallet, canlıya al." Seçim ve kararlar Claude'a bırakıldı.

**30 kelime (Seviye 35–36, sıra 511–540; sayaç 510 → 540).** İki ölçüt birlikte: çok kullanılan (15'i uygulamanın kendi sıklık
sıralamasında 450'nin hemen ardından gelenlerden; kalan 15'i SUBTLEX-US'ta çok sık) ve her gün lazım olan. Soyut kelimeler (government,
situation, involve…) alınmadı. Liste ve gerekçe: `kaynak/icerik/gun35_36.py` başı, KAYNAK.md bölüm 8b.
- Seviye 35: excuse, welcome, enjoy · repeat, slowly, spell · yesterday, afternoon, evening · weekend, hot, cold · husband, son, daughter
- Seviye 36: sister, city, near · bank, apartment, bill · rent, date, fill · coffee, tea, tired · password, careful, safe

**Ezber odağında bulunan eksikler ve yapılanlar**
1. **Günlük tekrar tanımaya dayanıyordu.** Bir kelime ertesi gün "gör ve duy, Türkçesini seç" (en kolay tür), 3. gün boşluk doldurma,
   7. gün "duyduğun cümle hangisi" sorularıyla — yani seviyeden sonra İngilizcesini bir kez bile kendisi kurmadan — "ezberlendi"
   sayılabiliyordu. Şimdi günlük tekrar, karışık tekrar ve Yanlışlarım kelimeyi **akıldan çağırtır**: üç tür dönüşümlü gelir —
   Türkçesini gör, İngilizcesini **harflerden diz** (33) · yalnız **duy**, Türkçesini seç (8) · kalıptaki **boşluğu doldur** (4, kutu
   2'den itibaren). Hep doğru yapan kişide: 1. gün dizme ya da dinleme, 3. gün boşluk, 7. gün öteki; kelime "ezberlendi" olduğunda üçü
   de sorulmuş olur. Eksik şartlar da bu türlerle tamamlanır (Türkçeden İngilizceye: dizme; ses: tür 8). Kolay türler (1, 2, 3, 5, 6)
   seviyelerde, seviye tekrarında ve sınavlarda durur. Tekrar süresi tahmini soru başına 7 → 10 saniye.
2. **Tekrarda yanlış yapılan kelime başka (çoğu zaman daha kolay) bir türle yeniden soruluyordu.** Artık seviyelerdeki kural her derste
   geçerli: önce yanlış yapılan türle, o doğru yapılınca harflerden dizerek.
3. **Hatırlamayan kişi rastgele harf dizmek zorundaydı.** Harflerden dizme sorusuna "Hatırlamadım, cevabı göster" düğmesi eklendi:
   yanlış sayılır, doğrusu gösterilir ve okunur, kelime aynı derste yeniden sorulur.
4. **Kartta kelimeyi sesli söyleme yönlendirmesi yoktu.** Ders kartına tek satır: "Dinle, sonra yüksek sesle 3 kez söyle."
5. **Son kelimelerin sınavı yoktu.** 50'ye tam bölünmeyen sonda en az bir seviye kalıyorsa kendi sınavını alır: 11. sınav = 501–540.
   (510 kelimede son 10 kelime yalnız büyük sınavda, şansa bağlı soruluyordu.) Bütün kelimeler ezberlenince son rozet (540 kelime).
Dokunulmayanlar: Mehmet'in 15 Aralık'ta seçmedikleri (doğru cevaptan sonra kendiliğinden geçme, yazıları azaltma), seviyenin iç düzeni,
"ezberlendi" kuralı, kutu aralıkları. Eski kullanıcının ilerlemesi aynen kalır; 510'u bitiren kişide sıradaki Seviye 35 olur.

### 6.10 Günlük hatırlatma (14 Aralık 2026)
Uygulama kendisi bildirim gönderemez: gerçek bildirim için bir sunucu ve her telefonun kaydı gerekir; uygulama hiçbir veri toplamıyor
(Mehmet'in baştan seçimi). Çözüm: hatırlatmayı **telefonun kendi takvimi** yapar.
- Araçlar → "Günlük hatırlatma": saat seçilir (06:00–23:00, varsayılan 20:00). İki yol: **Google Takvim'e ekle** (hazır etkinlik
  bağlantısı; Android) ve **Telefonun takvimine ekle** (hazır `h/<saat>.ics` dosyası; iPhone'da Safari "Takvime ekle" ekranını açar).
  Etkinlik her gün yinelenir, tam saatinde uyarı verir, açıklamasında uygulamanın bağlantısı vardır. Saat yerel saattir.
- Kişi düğmeye basınca "kuruldu" sayılır (uygulama takvimi göremez); "Kuramadım / saati değiştir" ile sıfırlanır.
- Bir seviye bitirmiş ve hatırlatma kurmamış kişiye ana ekranda öneri çıkar; "Şimdi değil" denirse 3 gün sonra yeniden.
- Sınırlar: bildirim, o gün tekrar yapılmış olsa da gelir ve kaç kelime beklediğini söyleyemez. Bunlar ancak sunuculu gerçek bildirimle olur.

---

## 7. Ekranlar (hepsi Türkçe)

1. **Ana ekran:** sayaç, gün serisi, puan, büyük "Bugünün dersi" düğmesi ("22 tekrar + 15 yeni · ~12 dk"), günlük hedef halkası.
   Altta: Kelimelerim, Sınavlar, Yanlışlarım, Araçlar. Sesler inmemişse "İnternetsiz kullanım" paneli üstte.
2. **Ders ekranı:** üstte ilerleme çubuğu; sorular; doğru/yanlış geri bildirimi (cevaptan sonra doğru cevabın sesi çalar).
3. **Yeni kelime kartı:** büyük kelime, 🔊 kelime, yaklaşık okunuş + ⚠️ uyarı ve ipucu, Türkçe anlam, kalıplar (🔊 + Türkçe),
   gizli IPA satırı, çekimler.
4. **Gün sonu:** puan, seri, bugün ezberlenenler, yarın kaç tekrar.
5. **Sınav** ve sonuç ekranı.
6. **Kelimelerim:** 30 gün; her kelimenin durumu (yeni / öğreniliyor / ezberlendi); dokununca kart. Altta **Bonus** bölümleri
   (Sayılar, Günler, Aylar) ve kendi sayaçları.
7. **Araçlar:** "Sesleri telefona indir", "İlerleme yedeği" (yedek al / geri yükle), "Ana ekrana ekle" anlatımı (Android ve iPhone),
   "Nasıl çalışır?" (ezber kuralı, kaynaklar ve atıf, hiçbir veri toplanmadığı).

---

## 8. Teknik

- Tek sayfalık web uygulaması (PWA): `index.html` (içinde CSS + JS + kelime verisi), `sw.js`, `manifest.json`, simgeler, `kapak.jpg`, `a/<numara>.mp3`.
- Ana ekrana eklenebilir (manifest: Türkçe ad, tema rengi, `display: standalone`; iPhone için apple-touch-icon).
- **İnternetsiz çalışma** (ingilizce'den kopyalanacak, 11 Aralık 2026 sürümü): sayfa önce cihazdaki kopyadan açılır; sesler ayrı ve kalıcı
  ses önbelleğinde durur; "Sesleri telefona indir" bütün sesleri `?dl` ile indirir, yarıda kesilirse kaldığı yerden sürer; Safari için
  parça (Range) isteklerine önbellekten 206 döner; internet varken önbellekteki ses oturumda bir kez sorulur (düzeltilen kayıt telefona ulaşır).
  sw.js ile index.html her zaman aynı derlemeden birlikte yayınlanır.
- **İlerleme** telefonda (localStorage) saklanır. **İlerleme yedeği:** ilerleme `KB1-…` koduna çevrilir; kişi kopyalayıp kendine gönderir,
  başka telefonda yapıştırınca birleştirilir (hiçbir şey silinmez; her kelimede daha yeni kayıt geçerli, doğru günler birleşir).
- **Veri toplanmaz:** hesap, e-posta, kişisel bilgi yok; dış sunucuya hiçbir istek yok (yazı tipi, istatistik, CDN yok; sistem yazı tipi).
- Ses öğesi sınırı: en son kullanılan 24 ses öğesi saklanır, eskisi bırakılır (Chrome 1000 öğe sınırı; ingilizce app.js keepA dersi).
- **360 piksel:** hiçbir ekranda yatay taşma yok; her denemede ölçülür.
- **WhatsApp önizlemesi:** og: etiketleri (başlık "Kelime Bavulu", açıklama, `og:image` = tam adresli `kapak.jpg`, 1200×630).
- Yayın: GitHub Pages, `main` dalı kökünden. Pages açma Aşama 2'de önce API ile denenir (`repos/Ahmet571-es/kelime-bavulu/pages`);
  olmazsa Mehmet'in Chrome'u bağlıysa oradan (Settings → Pages → Branch: main → Save), o da yoksa Mehmet'e adım adım anlatılır.
- Kaynak ve araçlar depoda `kaynak/` altında; derleme `kaynak/build.py`.

### 8.1 ingilizce/kaynak'tan alınacaklar (yalnız kopyalanır, oraya yazılmaz)
tts.py (Kokoro), asr.py (Whisper), gen.py (üretim + denetim, same/variants/canon, letter, PHON), audit.py, phoncheck.py, sescheck.py,
offtest.py (internetsiz + yedek), swtest.py (service worker), uitest.py (telefon ekranında gerçek tıklama, 390 px + 360 px taşma),
audiocap.py, app.js'deki ses önbelleği / yedek / keepA bölümleri, sw.js, style.css'teki telefon düzeni.
Kurulum notları: ingilizce/kaynak/README.txt.

### 8.2 Her aşamada denemeler
- Motor benzetimi (yeni): 40 günlük sahte kullanıcı (farklı doğruluk oranları, ara verilen günler) — kutular, ezberlendi kuralı,
  sayaç düşmesi, esnek tempo (süre sınırı), sınav tetiklenmesi doğru mu.
- Ekran denemesi: Playwright ile telefon boyutunda gerçek tıklamalar (390 px), sonra 360 px'te bütün ekranlarda taşma ölçümü.
- İnternetsiz deneme: sesleri indir → ağı kes → hiç dinlenmemiş kelimede ses çalıyor mu; indirme yarıda kesilince devam; yedek kodu
  başka tarayıcıda aynı ilerlemeyi getiriyor mu.
- Ses: bütün yeni kayıtlar iki denetimden; sescheck ile her kartın istediği ses yerinde mi.
- **Gerçek telefonda deneme yapılamıyor** (Playwright bir telefon benzetimidir). Her aşamada bu açıkça yazılır; iPhone/Safari
  son denemesi Mehmet'e bırakılır.

---

## 9. Aşama ayrıntıları

**Aşama 1 — Liste.** ✅ 11 Aralık 2026 (bölüm 3.4, KAYNAK.md, LISTE.md).

**Aşama 2 — İskelet + Gün 1–2.** Girdi: `veri/liste.json` (Gün 1–2 = sıra 1–30), `veri/okunus.json` (okunuş, IPA, uyarı, güçlü/zayıf,
PHON işaretleri; elle yeniden üretme yok). Yazılacak içerik: her kelimeye Türkçe anlam (bölüm 4.2), 1–2 kalıp + Türkçesi
(bölüm 4.3), gerekirse çekimler (veri/liste.json `bicimler` alanı yalnız sayılanları gösterir; kartta gösterilecek çekimler elle seçilir:
be → am, is, are, was, were, been; I → me, my; go → goes, went, gone …). Gün 1–3 küçük kelimelerden oluşur; kalıplar burada çok önemli
(örneğin I kartında "Excuse me.", "Thank you." gibi yolcu ifadeleri).
Sıra: araçları kur (bölüm 8.1) → erkek sesi seç → motor (kutu sistemi, soru türleri, esnek tempo, ezberlendi kuralı, sınav altyapısı,
puan/seri/sayaç, bonus bölüm desteği) → bütün ekranlar → internetsiz çalışma + yedek → kapak resmi ve og etiketleri → ilk 30 kelimenin
içeriği ve ikinci okuma → sesler + iki denetim (PHON listesi bölüm 5) → bütün denemeler → GitHub Pages'te deneme yayını →
Mehmet telefonda dener, geri bildirimi Aşama 3'ün başında uygulanır.

**Aşama 3 / 4 / 5 — İçerik grupları.** Aşama 3: Gün 3–10 (120 kelime) + **bonus bölümler** (30 kelime). Aşama 4: Gün 11–20.
Aşama 5: Gün 21–30. Her biri: içerik → ikinci okuma → sesler + denetim → denemeler → yayın.
Her biri yayındaki kayıt numaralarını ve önceki kelimelerin verisini değiştirmez (yalnız ekler).

**Aşama 6 — Genel denetim.** Bütün kayıtların yeniden konuşma tanıma + fonem denetimi; bütün okunuş ve anlamların son okuması;
motor benzetimi; 360 px; internetsiz; yedek; sınavlar; WhatsApp önizlemesi → yayın sürümü ("Sürüm 1") → Mehmet'e dürüst rapor.

---

## 10. Aşama günlüğü

- **11 Aralık 2026 — Aşama 0.** Plan sunuldu; Mehmet seçti (bölüm 2). Oturumun GitHub izni API ile yeni depo açmaya yetmedi
  ("sessions are bound to their configured repositories"); depo, Mehmet'in isteğiyle onun Chrome'u üzerinden (Claude in Chrome)
  github.com/new sayfasından açıldı: Public, boş. Sonra oturuma yazma izniyle bağlandı (add_repo, push).
  Kaynak sitelerine çalışma ortamından erişim denendi: kapalı (bölüm 1'deki ön koşul).
  ingilizce/kaynak incelendi: Kokoro + Whisper araçları, internetsiz çalışma, yedek, denemeler hazır ve belgeli.
- **11 Aralık 2026 — Aşama 1 (yarım).** Mehmet "Bismillah ile 450 Kelime uygulaması" yazdı. Kaynak sitelerine erişim hâlâ kapalıydı
  (yeniden denendi: newgeneralservicelist.com, static1.squarespace.com, ugent.be reddedildi), sohbete dosya eklenmemişti.
  Kaynak gerektirmeyen işler yapıldı: `kaynak/liste.py` (liste çıkarma; uydurma verilerle 18 denetim geçti) ve `kaynak/okunus.py`
  (Türkçe okunuş + IPA + uyarılar + işaretler; 43 kelimelik beklenen değer sınaması geçti, 288 kelimelik denemede tanınmayan ses yok).
  Mehmet'ten üç dosyayı sohbete eklemesi istendi (bölüm 1).
- **11 Aralık 2026 — Aşama 1 bitti.** Mehmet üç kaynak dosyasını sohbete ekledi. Gerçek dosyalarda bulunan ve düzeltilen sorunlar:
  Excel "TRUE" bozulması; NGSL'de döküm işaretleri (pause 24., unclear 26., laughter 131. …: elendi); NGSL biçim dosyasında
  eksik -s çekimleri ve zamir biçimleri (eklendi); SUBTLEX'te rakamla yazılan sayıların hiç sayılmaması (sayılar, dollar,
  percent için iki sıradan iyisi); 'cause = because karışıklığı (çekim oranıyla ayrıştırıldı, cause 557. sıraya düştü);
  NGSL'nin ünlem almaması (oh, hey, hello, hi, bye film sırasıyla eklendi — hepsi listeye girdi). Sonuç: 719 aday → 450 kelime;
  kapsama ~%80 (filmler) / ~%78 (NGSL). Okunuş: 450 kelimede 14 işaret, hepsi karara bağlandı; ses motorunun -teen'li sayıları
  ilk heceden vurguladığı ve worry'yi İngiliz okuduğu yakalandı (PHON listesine girdi). Mehmet, 450'nin dışında üç bonus bölüm
  seçti: eksik sayılar, günler, aylar (30 kelime). Denemeler: liste.py 26/26, okunus.py 52/52.
  **Sıradaki iş: Aşama 2.**
- **12 Aralık 2026 — Seviye düzeni** (asama-2-tek-sohbet dalı, Gün 21–22'den sonra). Mehmet uygulamayı kullanıp eski günlük dersi
  kullanışlı bulmadı; seviye seviye, 3 kelimede bir test ve eşleştirme, seviye sonu isteğe bağlı tekrar istedi. Seçimleri: telaffuz sorusu
  sırayla ses / okunuş, seviyeler sırayla açılır, günlük tekrar ayrı düğme olarak kalır, günde istediği kadar seviye. Bölüm 6.8'e yazıldı;
  motor.js, app.js, style.css ve bütün denemeler (motortest, uitest, yenikart, gecistest, offtest) buna göre değişti.
- **12 Aralık 2026 — Birikimli tekrar.** Mehmet "tamamen ezber odaklı" olmasını, seviye içinde önceki turların kelimelerinin de
  gelmesini istedi. 2. turdan itibaren eşleştirmeye önceki turlardan 3 kelime eklendi (bölüm 6.8).
- **14 Aralık 2026 — Ezber odağı incelemesi.** Mehmet uygulamanın baştan sona incelenmesini, eksiklerin giderilip yayınlanmasını istedi
  ("tamamen ezber odaklı; isteyen bitirdiği bölümü tekrardan yapabilsin"). Bölüm 6.9'a yazıldı: tur tekrarı, baştan başla, Seviyeler
  ekranının tur tur düzeni, günlük hedefin günlük tekrarla da tamamlanması, tekrarın ana ekranda öne alınması, karışık tekrar.
  Yeni kelime ve ses yok (330 kelime, 1320 ses aynı; Gün 23–30 hâlâ yazılacak).
- **16 Aralık 2026 — 30 kelime daha ve ezber odağı incelemesi.** Mehmet en çok kullanılan / en çok lazım olan 30 kelimenin eklenmesini ve
  ezber odağındaki eksiklerin sorulmadan giderilip yayınlanmasını istedi. Seviye 35–36 (540 kelime, 2280 ses); günlük tekrar akıldan
  çağırmaya dayanır; "Hatırlamadım" düğmesi; kartta sesli söyleme satırı; 11. sınav (501–540). Bölüm 6.12, DEVAM.md günlüğü.
