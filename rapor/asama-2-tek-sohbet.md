Durum: Bitti (eski plana göre) — main'e ALINMADI, doğrudan birleştirilmez
Aşama 2, tek sohbet — 11 Aralık 2026, 17:02–17:46

## Bu dal nedir?
Mehmet 17:02'de "450 Kelime uygulaması" yazdı. O saatte PLAN.md'de sıradaki iş Aşama 2'ydi (uygulama iskeleti + Gün 1–2 + sesler +
deneme yayını); bu sohbet onu yaptı. Aynı sırada başka bir sohbet (17:37) planı 5 paralel gruba böldü (PARALEL.md) ve main'e
Gün 1'in yeni içeriğini ve ortak ses aracını gönderdi. Bu yüzden bu çalışma main'e gönderilmedi; kaybolmasın diye bu dalda duruyor.
**Bu dal main ile doğrudan birleştirilmez** (ör. `kaynak/ses.py` iki tarafta farklı dosya). İşe yarayan parçalar elle alınır.

## İçindekiler (hepsi çalışıyor ve denendi)
- `kaynak/motor.js` — öğretim motoru, ekrandan bağımsız: kutu sistemi (0–6; 1/2/4/7/14/30 gün), 5 soru türü (+ harflerden dizme),
  türün kutuya göre seçimi ve eksik şartın zorla sorulması, esnek tempo (15 yeni kelime, 15 dk sınırı, tekrar yığılınca yeni kelime 0,
  günde en çok 100 tekrar), "ezberlendi" kuralı (3 gün + Türkçeden İngilizceye + sesle + kutu ≥ 4) ve sayaç düşmesi, yanlıştan sonra
  3–5 soru sonra yeniden sorma, sınavlar (her 50 kelimede 25 soru: 20 + 5; sonda 60 soruluk büyük sınav), puan / seri / rozet,
  bonus bölümler (15'lik sınıra sayılmaz, süre sınırına sayılır), gün 04:00'te değişir, yedek birleştirme.
- `kaynak/app.js`, `kaynak/style.css` — bütün ekranlar: ana ekran, ders (kart + 5 soru türü + geri bildirim), gün sonu, Sınavlar,
  sınav ve sonuç, Kelimelerim (30 gün + bonus), kelime kartı ve "ezberlendi" şartlarının durumu, Yanlışlarım, Araçlar (internetsiz kullanım,
  ilerleme yedeği KB1-…, ana ekrana ekle, ayarlar), Nasıl çalışır (kurallar, kaynaklar ve atıf, gizlilik).
- `kaynak/sw.js` — internetsiz çalışma (ingilizce'den uyarlandı: sayfa önce cihazdan, sesler ayrı kalıcı önbellekte, Range → 206).
- `kaynak/build.py` — derleme (içerik + veri/okunus.json → index.html, sw.js, manifest.json; kalıcı ses numaraları audiomap.json).
- `kaynak/gorsel.py` — simgeler ve WhatsApp önizleme kapağı (kapak.jpg 1200×630), og etiketleri build.py'de.
- `kaynak/icerik/gun01_02.py` — Gün 1–2'nin 30 kelimesi: anlam, açıklama, biçimler, 60 kalıp; her boşluk sorusu için elle seçilmiş,
  boşluğa konunca doğru cümle çıkmayan yanlış seçenekler (ikinci okumada tek tek denetlendi).
- `a/1.mp3 … a/120.mp3` — 120 kayıt (30 kelime × kadın/erkek + 60 kalıp). Hepsi Whisper'da TEK BAŞINA dinletilince tanındı
  (109 doğrudan, 8 taşıyıcı cümle içinden kesilerek, 1 vurgu eklenerek, 2 başka hızla); fonem denetimi 0 uyuşmazlık.
  "Excuse me" kalıbında excuse'un okunuşu düzeltildi (ɛkskjˈuːs → ɛkskjˈuːz). Erkek ses: am_michael (45 kelime + 10 kalıpla denendi:
  am_michael 40/45 + 10/10, am_adam 38/45 + 9/10).
- Denemeler: `kaynak/motortest.js` (450 kelimelik sahte veri, 5 sahte kullanıcı, 45–60 gün: 215.589 denetim, 0 hata),
  `kaynak/uitest.py` (1., 2., 4., 8., 15. günlerin dersleri gerçek tıklamayla, bilerek yanlışlarla; bütün ekranlar; 390 px ve 360 px'te
  taşma yok, sayfa hatası yok, eksik ses yok), `kaynak/offtest.py` (sesleri indir → ağı kes → hiç dinlenmemiş sesler çalıyor; Range 206;
  yarıda kesilen indirme kaldığı yerden; sesleri sil; yedek kodu başka tarayıcıda aynı ilerlemeyi getiriyor; 360 px — hepsi tamam),
  `kaynak/sescheck.py` (120/120 dosya yerinde).
- Yayınlanmadı (GitHub Pages açılmadı; gh-pages dalı yok). Gerçek telefonda denenmedi.

## PARALEL.md sözleşmesine göre ne işe yarar? (Grup 1 için)
- Motor, ekranlar, service worker, yedek, denemeler neredeyse aynen alınabilir (`uygulama/**`, `kaynak/deneme/**` altına).
- Değişmesi gerekenler: içerik `icerik/gun-NN.json`'dan okunmalı (alanlar: anlam listesi, kaliplar[].hedef/ses/phon); kayıtlar
  `ses/<kimlik>.mp3`'ten ortak `kaynak/ses.py` kimlik() ile bulunmalı; numaralar `kaynak/sesno.json`; derleme adı `kaynak/derle.py`.
- Sözleşmede boşluk sorusu için "yanlış seçenekler" alanı yok; motor bunları kendisi seçmeli. Bu dalda seçenekler elle yazıldığı için
  "yanlış seçenek boşluğa konunca doğru bir cümle çıkıyor" sorunu (ör. "Where is ___ bathroom?" → a) olmuyordu; otomatik seçimde buna
  dikkat edilmeli (aynı kelimenin başka biçimleri ya da sözleşmeye bir alan eklenmesi düşünülebilir — karar Mehmet'in / Birleştirme'nin).
- Bu daldaki Gün 1 içeriği main'deki Gün 1 (icerik/gun-01.json) ile değiştirilmez; main'deki geçerlidir. Gün 2 içeriği JSON'a çevrilebilir.
