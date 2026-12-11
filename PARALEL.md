# Kelime Bavulu — Paralel çalışma: 5 grup + Birleştirme

Bu dosya, 5 sohbetin aynı anda çalışıp sonunda sorunsuz birleşebilmesi için **ortak kural kitabıdır** (11 Aralık 2026).
Her sohbet önce bunu baştan sona, sonra PLAN.md'yi okur. Paralel çalışma boyunca bu dosya ile PLAN.md çelişirse **bu dosya geçerlidir**.
Bu sohbetler "450 Kelime uygulaması" kuralıyla (PLAN.md bölüm 0, "sıradaki aşamayı yap") değil, kendi istemindeki **GRUP** talimatıyla çalışır.

## 1. Gruplar

| Grup | İşi | Kelimeler (veri/liste.json sırası) | Dal |
|---|---|---|---|
| — | **Gün 1: hazır** (örnek gün; 11 Aralık'ta yazıldı, 60 kaydın hepsi denetimden geçti) | 1–15 | main |
| **1** | **Uygulamanın kendisi** (motor, ekranlar, internetsiz çalışma, yedek, derleme aracı, deneme yayını) + **Gün 2** içeriği ve sesleri | 16–30 | `grup-1` |
| **2** | Gün 3–10 içeriği ve sesleri (120 kelime) | 31–150 | `grup-2` |
| **3** | Gün 11–17 içeriği ve sesleri (105 kelime) | 151–255 | `grup-3` |
| **4** | Gün 18–24 içeriği ve sesleri (105 kelime) | 256–360 | `grup-4` |
| **5** | Gün 25–30 (90 kelime) + **bonus bölümler** (30 kelime: sayılar, günler, aylar) içeriği ve sesleri | 361–450 + bonus | `grup-5` |
| **Birleştirme** | 5 dalı main'e alır, bütün içeriği ve sesleri yeniden denetler, uygulamayı derler, dener, yayınlar | hepsi | main, gh-pages |

**Her grubun yazabileceği dosyalar** (başka hiçbir dosyaya yazılmaz; dosya kümeleri ayrık olduğu için birleştirmede çakışma olmaz):
- Grup 2–5: kendi günlerinin `icerik/gun-NN.json` dosyaları (Grup 5 ayrıca `icerik/bonus-sayilar.json`, `icerik/bonus-gunler.json`,
  `icerik/bonus-aylar.json`), bu dosyaların kayıtları `ses/<kimlik>.mp3`, ses raporları `rapor/ses/<dosya>.ses.json`, grup raporu `rapor/grup-N.md`.
- Grup 1: `icerik/gun-02.json` ve onun sesleri/raporu, `rapor/grup-1.md`, ayrıca uygulama dosyaları: `uygulama/**`, `kaynak/derle.py`,
  `kaynak/deneme/**`, `kaynak/sesno.json` (kayıt numaraları) ve **deneme yayını için `gh-pages` dalı**.

**Kimse dokunmaz** (yalnız Birleştirme): `main` dalı, PLAN.md, PARALEL.md, KAYNAK.md, LISTE.md, README.md, `veri/**`,
`kaynak/ses.py`, `kaynak/ses_kur.sh`, `kaynak/icerik_denetle.py`, `kaynak/okunus.py`, `kaynak/liste*.py`, `icerik/gun-01.json` ve sesleri.
Ortak bir araçta hata bulan grup aracı **depoda değiştirmez**; raporunun "Araç sorunları" bölümüne yazar. İşini durduruyorsa
yalnız kendi çalışma alanında geçici yama yapabilir (depoya göndermez) ve bunu raporuna yazar.
**Ahmet571-es/ingilizce deposuna asla yazılmaz** (yalnız okunur, işe yarayan kopyalanır).

## 2. Başlangıç (her grup aynı)

```
# 1) depoyu bağla ve indir (add_repo: Ahmet571-es/kelime-bavulu, push izniyle)
git clone https://github.com/Ahmet571-es/kelime-bavulu /home/claude/kelime-bavulu && cd /home/claude/kelime-bavulu
git checkout -b grup-N            # dal zaten varsa (yarıda kalmış iş): git fetch origin grup-N && git checkout grup-N
git push -u origin grup-N
# 2) ses araçlarını kur (~1 GB model, birkaç dakika)
bash kaynak/ses_kur.sh
# 3) araçlar çalışıyor mu? (TEMİZ çıkmalı)
python3 kaynak/icerik_denetle.py --ses icerik/gun-01.json
```
Sonra oku: `icerik/gun-01.json` (**örnek gün — tarzı buna uydur**), LISTE.md'de kendi günlerin, `veri/okunus.json`'da kendi kelimelerin
(okunuş, IPA, uyarılar, tek başına / cümlede okunuş, "PHON" işaretleri), KAYNAK.md bölüm 9.

## 3. İçerik dosyası biçimi (`icerik/gun-NN.json`)

Dosya, o günün 15 kelimesinin listesidir; **listedeki sıra = uygulamada tanıtılma sırası** (sıklık sırası olmak zorunda değil;
kalıpların anlamlı kurulmasına göre seçilir, örneğin zamirler önce). Bonus dosyaları aynı biçimde, o bölümün kelimeleri.
Alanlar (fazlası yasak; okunuş, IPA, uyarılar buraya **yazılmaz**, derleme `veri/okunus.json`'dan alır):

| Alan | Zorunlu | Açıklama |
|---|---|---|
| `kelime` | ✓ | `veri/liste.json`'daki kelime (küçük harf; I için `"i"`, günler/aylar küçük harf) |
| `yazim` | ✓ | Ekranda görünen: `"I"`, `"Monday"`; diğerlerinde `kelime` ile aynı |
| `tur` | ✓ | isim, fiil, sıfat, zarf, zamir, edat, bağlaç, ünlem, tanımlık, yardımcı fiil, sayı, soru sözcüğü, belirleyici, kalıp fiil |
| `anlam` | ✓ | 1 ya da 2 Türkçe anlam (liste); konuşmada en sık olan önce; her biri kısa (≤ 40 karakter) |
| `aciklama` | | Kısa not (≤ 140 karakter) ya da yok. Karşılığı olmayan küçük kelimelerde şart gibi (the, a, of…) |
| `cekimler` | | Kartta gösterilecek biçimler: `[{"en": "went", "not": "geçmiş"}]` — elle seçilir, en sık olanlar, en çok ~5 |
| `kaliplar` | ✓ | 1–2 kalıp; **küçük kelimelerde 2 şart** (veri/okunus.json'da `zayif` alanı olanlar) |
| `karisan` | | Sesçe ya da yazımca karışan liste kelimeleri (dinleme sorularında yan seçenek): live → `["leave"]`, thirteen → `["thirty"]` |
| `okunus_duzelt` | | Okunuşta hata bulunursa: `{"heceler": [...], "vurgu": n, "ipa": "/…/", "neden": "…"}` — `neden` şart |
| `not` | | Öğretmen notu (kartta "Bilgi" olarak çıkar), kısa |

Kalıp alanları: `en` (İngilizce, sonda . ? !), `tr` (doğal Türkçe), `hedef` (kalıptaki hedef kelime ya da çekimi, kalıpta **aynen** geçer;
boşluk doldurma sorusu bundan yapılır), `ses` (`"k"` kadın / `"e"` erkek; iki kalıp varsa biri k biri e), isteğe bağlı `phon`
(fonem düzeltmesi: `[["yanlış", "doğru"]]`) ya da `phon_kontrol: true` (riskli kelime var, fonemlere bakıldı, doğru).

Örnek (icerik/gun-01.json'dan):
```json
{"kelime": "i", "yazim": "I", "tur": "zamir", "anlam": ["ben"],
 "aciklama": "Her zaman büyük harfle yazılır.",
 "cekimler": [{"en": "me", "not": "beni, bana"}, {"en": "my", "not": "benim"}],
 "kaliplar": [
  {"en": "Excuse me.", "tr": "Affedersiniz.", "hedef": "me", "ses": "k", "phon": [["ɛkskjˈuːs", "ɛkskjˈuːz"]]},
  {"en": "I'm sorry.", "tr": "Özür dilerim.", "hedef": "I'm", "ses": "e"}]}
```

## 4. Yazım kuralları (öğretmen ve sözlükçü kuralları)

**Türkçe anlam**
- Konuşmada **en sık** kullanılan anlam önce; ikinci anlam yalnız gerçekten sık ise. Üçüncü anlam yok.
- Kısa ve sade: "düşünmek", "sanmak". Fiiller mastar (-mek/-mak), isimler yalın.
- Karşılığı olmayan küçük kelimede anlam kısa ad + `aciklama` (bkz. the, a, of örnekleri).

**Kalıplar** — kalıp, kelimenin öğretildiği yerdir; dikkatle seçilir:
- Günlük konuşmada **gerçekten söylenen**, tek başına kullanılabilen, 2–7 kelimelik hazır ifadeler ("I have to go.", "See you!").
- Öncelik: yurt dışında hayatta kalma durumları — selamlaşma, teşekkür/özür, yol sorma, otel, alışveriş ve fiyat, restoran,
  ulaşım, doktor/eczane, iş ve okul, telefon. Sonra genel günlük konuşma.
- Doğal **Amerikan** İngilizcesi (Mehmet'in seçimi): bathroom, apartment, check, cell phone…
- Kalıptaki öbür kelimeler mümkünse **aynı ya da önceki günlerin** kelimeleri olmalı (LISTE.md). Denetleyici, Gün 4'ten sonra
  öğretilmemiş kelimeleri UYARI olarak gösterir; birkaç tane olabilir, kalıbın tamamının Türkçesi zaten verilir.
- Küçük kelimeler (to, of, the, have…) mutlaka kalıp içinde öğretilir; zayıf okunuşları kalıp sesinde duyulur.
- `hedef` kalıpta aynen geçmeli; kısaltma da olabilir ("I'm", "don't", "That's"). Bir kalıbın hedefi başka kelimenin biçimi olmamalı.
- Aynı kalıp iki kelimede kullanılmaz (Birleştirme bütün günlerde çift kalıp arar).
- Uygunsuz, kaba, siyasi, dinî ya da kimseyi küçümseyen kalıp yok. Özel isim (kişi adı) kullanma; konuşma tanıma şaşırıyor.
- Türkçesi doğal ve konuşma dilinde ("Gitmem lazım.", "Sorun değil."); kelime kelime çeviri değil.

**Fonem (okunuş) denetimi — kalıplarda**
- Kalıpta "riskli" bir kelime varsa (live, use, close, read, lead, minute, record, present, excuse, worry, -teen sayıları … tam liste
  `kaynak/ses.py` → RISKLI) fonemlere bak: `python3 kaynak/ses.py fonem "I live here."` → yanlışsa kalıba
  `"phon": [["lˈaɪv", "lˈɪv"]]`, doğruysa `"phon_kontrol": true` yaz. Denetleyici bakılmamışsa HATA verir.
- Bilinen: ses motoru "Excuse me" kalıbında excuse'u isim gibi okur → `[["ɛkskjˈuːs", "ɛkskjˈuːz"]]` şart.
- Kelime kayıtlarındaki 12 düzeltme (live, use, close, worry, than, thirteen–nineteen) ve "yeah" düzeltmesi araçta hazır; yazar bir şey yapmaz.

**İkinci okuma** (her grup kendi işini bitirmeden önce, ayrı bir geçişte): her kelimede anlam doğru ve en sık anlam mı;
kalıp doğal mı, Türkçesi doğru mu; hedef doğru mu; okunuş/uyarı kartla uyumlu mu (`veri/okunus.json`). Bulunan okunuş hatası
`okunus_duzelt` ile ve gerekçesiyle yazılır, raporda listelenir.

## 5. Sesler (yalnız ortak araçla)

- Araç: `kaynak/ses.py` (Kokoro ses motoru + Whisper small.en konuşma tanıma). Kurulum: `bash kaynak/ses_kur.sh`.
- `python3 kaynak/ses.py uret icerik/gun-NN.json …` → eksik kayıtları üretir, her birini dinletip denetler; sonuç `rapor/ses/`.
- `python3 kaynak/ses.py denetle icerik/gun-NN.json …` → var olan kayıtları yeniden dinletir (bitirirken bir kez).
- Her kelime iki kayıt (kadın `af_heart`, erkek `am_michael`); her kalıp kendi `ses` alanındaki sesle bir kayıt. Hız 0,92.
- **Erkek ses seçimi (11 Aralık 2026):** 26 örnek kelime ve kalıp, ilk denemede doğru tanınan: af_heart 24, **am_michael 22**,
  am_eric 21, am_fenrir 18, am_puck 18. Tanınmayanların çoğu tek başına küçük kelimelerdi (of, a, I, yeah).
- **Tek kelime kayıtlarında katmanlı yol** (araç kendisi yapar): vurgusuz küçük kelimeye vurgu eklenir → 4 hızda doğrudan dinletme →
  "The word is …" taşıyıcı cümlesiyle ikinci denetim → sondaki kalıntı sesi kesme (have → "halves" sorunu) → kelimeyi
  "word. word. X." cümlesinin sonunda üretip kesme. Hangi yolla geçtiği rapordaki `yol` alanında. Kalıplar yalnız doğrudan denetlenir.
- Genel düzeltmeler (her kayda): yeah → /jeə/ (motor "jˈɛh" okuyup h'yi seslendiriyordu), ɔɪ → oɪ.
- **Dosya adı (kimlik)** metinden, sesten ve varsa fonem düzeltmesinden türetilir (`kimlik()`); aynı metin + aynı ses her grupta aynı adı
  verir. Kayıt numaraları (a/1.mp3 …) grupların işi değil: derleme ve Birleştirme verir (`kaynak/sesno.json`).
- Hedef: **0 şüpheli**. Kalıp kaydı tekrar tekrar geçmiyorsa kalıbı değiştir (başka doğal kalıp) ya da `phon` ile düzelt.
  Kelime kaydı geçmiyorsa raporda "Şüpheli kayıtlar" bölümüne yaz (Birleştirme bakar).
- Gün 1 ölçümü: 60 kayıt, 60 geçti (58 doğrudan, 2 kuyruk kesme), kayıt başına ~3,3 saniye. 120 kelimelik grup ≈ 450 kayıt ≈ 25 dakika.

## 6. Bitirme (her grup)

1. `python3 kaynak/icerik_denetle.py --ses <kendi dosyaların>` → **0 HATA** (UYARI'lar tek tek gözden geçirilir).
2. `python3 kaynak/ses.py denetle <kendi dosyaların>` → 0 şüpheli (ya da gerekçe raporda).
3. `rapor/grup-N.md` yaz (şablon aşağıda). İlk satır: `Durum: Bitti` ya da `Durum: Yarım — <ne kaldı>`.
4. Yalnız izinli dosyaları ekle (`git add icerik/gun-NN.json ses/ rapor/` …) → commit → `git push origin grup-N`.
   Uzun işte her gün dosyası bitince ara commit + push yapılır (sohbet yarıda kalırsa iş kaybolmasın).
5. Mehmet'e kısa, sade Türkçe rapor: ne bitti, kaç kayıt, kaç şüpheli, ne kaldı. Bitmeyen işe "bitti" denmez.

Grup raporu şablonu (`rapor/grup-N.md`):
```
Durum: Bitti
Grup N — Gün A–B (+ bonus) — tarih
- Kelime: X / X   Kalıp: Y   Kayıt: Z (geçti Z1, şüpheli Z2; yol: doğrudan …, taşıyıcı …, kuyruk …, cümle-kes …)
- Denetleyici: 0 HATA, U UYARI (kalanların gerekçesi: …)
- Okunuş düzeltmeleri (okunus_duzelt): …
- Fonem düzeltmeleri (kalıplarda phon): …
- Şüpheli kayıtlar: …
- Araç sorunları: …
- Birleştirmeye notlar: …
```

## 7. Grup 1'in uygulama işi

Uygulama PLAN.md bölüm 6–8'deki gibi kurulur (kutu sistemi, 5 soru türü, esnek tempo, "ezberlendi" kuralı, sınavlar, puan/seri/sayaç,
bonus bölümler 6.7, bütün ekranlar, internetsiz çalışma, ilerleme yedeği, kapak + og etiketleri, 360 px). ingilizce/kaynak'tan
kopyalanabilecekler PLAN.md 8.1'de. Bu sözleşmeye uyulur:
- **Derleme `kaynak/derle.py`**: `icerik/*.json` içinde **ne varsa** onu alır (deneme yayınında yalnız Gün 1–2; Birleştirmede hepsi),
  `veri/okunus.json` + içerikteki `okunus_duzelt` + `veri/liste.json` + `veri/bonus.json` ile birleştirir; kayıtları `ses/<kimlik>.mp3`'ten
  `kimlik()` ile bulur (`from ses import kimlik, FONEM` — aynı fonksiyon), `kaynak/sesno.json`'a göre `a/<numara>.mp3` olarak kopyalar
  (var olan numara asla değişmez, yeni kayıt sondan numara alır). Eksik ses ya da içerik hatası varsa derleme durur ve söyler.
- Çıktı klasörü (yayın): `index.html`, `sw.js`, `manifest.json`, simgeler, `kapak.jpg`, `a/*.mp3`. Yayın **`gh-pages` dalı** kökünden;
  `main` yalnız kaynakları tutar. GitHub Pages'i aç: önce API (`repos/Ahmet571-es/kelime-bavulu/pages`, kaynak gh-pages), olmazsa
  Mehmet'in Chrome'u bağlıysa oradan (Settings → Pages → Branch: gh-pages → Save), o da olmazsa Mehmet'e adım adım anlat.
- Motor, bütün 30 günü ve bonusları **sahte veriyle** dener (liste kelimeleriyle üretilmiş geçici içerik; depoya girmez):
  40 günlük benzetim (doğruluk oranları, ara verilen günler, esnek tempo süre sınırı, sınav tetiklenmesi, sayaç düşmesi).
- Deneme yayını: Gün 1–2 ile gerçek tıklama denemeleri (390 px + 360 px taşma), internetsiz deneme, yedek deneme → `gh-pages`'e yayın →
  canlı adresten ses denetimi. Gerçek telefonda denenemediği açıkça yazılır.
- Grup 1, Gün 2 içeriğini Grup 2–5 ile aynı kurallarla yazar ve seslendirir.

## 8. Birleştirme (5 grup bittikten sonra, ayrı sohbet)

1. Her dalda `rapor/grup-N.md` ilk satırı `Durum: Bitti` mi? (`git fetch origin` → `git show origin/grup-N:rapor/grup-N.md`).
   Biri bitmediyse **dur**, hangi grubun ne eksik bıraktığını Mehmet'e söyle; birleştirme yapma.
2. `main`'e sırayla `git merge --no-ff origin/grup-1` … `origin/grup-5`. Dosya kümeleri ayrık olduğu için çakışma beklenmez.
   Aynı `ses/<kimlik>.mp3` iki dalda farklı içerikle gelirse (aynı metin + aynı ses): önceki grubunki kalır (ikisi de aynı metnin kaydı); raporda yaz.
3. `python3 kaynak/icerik_denetle.py --hepsi --ses` → 0 HATA. "Dosyalar arası" çift kalıplar giderilir (biri değiştirilir, yeniden seslendirilir).
4. Tutarlılık okuması: aynı Türkçe karşılıkların günler arasında tutarlı yazılışı, tarz (gruplar arası), rastgele %10 kelimede anlam ve kalıp kontrolü.
5. `python3 kaynak/ses.py denetle` ile **bütün** dosyaların bütün kayıtları yeniden dinletilir → 0 şüpheli (≈1.700 kayıt).
6. `python3 kaynak/derle.py` → bütün denemeler (Grup 1'in betikleri: bütün günler gerçek tıklama, 360 px, internetsiz, yedek, motor benzetimi,
   sescheck). Sorun varsa düzelt.
7. Yayın: `main`'e gönder; derlenmiş site `gh-pages`'e. Canlı adresi aç, sesleri canlıdan denetle, WhatsApp önizleme etiketlerini kontrol et.
8. PLAN.md (durum tablosu, günlük), README, `rapor/birlestirme.md` güncellenir; Mehmet'e dürüst rapor ve link.
