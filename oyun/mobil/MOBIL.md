# Bavi ve Unutkan — Android uygulaması (24 Aralık 2026)

Oyunun aynısı, bütün dosyaları paketin içinde (yaklaşık 17 MB). İnternet izni yoktur; izinleri titreşim ve (1.1 sürümünden beri) mikrofondur. Mikrofon izni yalnız oyunun kendi sayfasına verilir (`Oyun.mikrofon`). Android 8 ve üstü (min 26, hedef 36).

**Değişmeyecekler:** paket adı `io.github.ahmet571_es.bavi`, `Oyun.EV` adresi (kayıt ona bağlı), imza anahtarı. **Anahtar ve şifresi bu depoda YOKTUR ve konmamalıdır** (depo herkese açık);
Mehmet'e "Bavi ve Unutkan imza anahtarı.zip" olarak verildi. Yeni sürüm için ondan istenir. İmzanın SHA-256'sı `DB:C2:FE:08:…:65:AB:42`.

**Yeni sürüm:** oyun dosyaları `oyun/` klasöründen alınır → `yap.py` içinde `SURUM_NO` bir artırılır, `SURUM` değişir → `python3 yap.py` → `cikti/Bavi ve Unutkan.apk`. `python3 yap.py deneme` hata ayıklanabilir kopyadır, dağıtılmaz.
Betiklerdeki `/home/claude/...` yolları klasöre göre düzeltilir. Araçlar (`arac/`, hepsi açık kaynak): Maven Central `org.robolectric:android-all:16-robolectric-13921718`; Google Maven `aapt2` 9.5.3 (linux, `arac/a2/`), `r8` 9.6.3, `apksig` 9.5.3.

**Uygulamaya özel parçalar:** `Oyun.java` (tam ekran, çentik, geri tuşu, dosya sunumu), `uyg.js` (köprü: kaydın ikinci kopyası, panoya kopyalama, geri), `uyg.css` (çentik payı). Oyun kodu değişmez, `yap.py` paketlerken ekler.

**Denemeler:** `web_dene.py` ve `paket_d2.py` paketin içindeki oyunu Chromium'da internetsiz oynatır; `test/` (`gradle test`) uygulamayı Android 8, 13 ve 16 sistem koduyla açar. Gerçek telefonda denenmedi.

**Play Store (yapılmadı):** `.aab` paketi, mağaza metinleri ve görselleri gerekir; hesap ve ücret Mehmet'te. Mikrofon izni olduğu için gizlilik politikası sayfası da istenir.
