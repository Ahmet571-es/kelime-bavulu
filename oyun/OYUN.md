# Bavi ve Unutkan — ezber oyunu (24 Aralık 2026)

Kelime Bavulu'nun oyun hâli. Yayın: https://ahmet571-es.github.io/kelime-bavulu/oyun/ (gh-pages dalında `oyun/`; Kelime Bavulu dosyalarına dokunulmaz).
Claude bağlantısı: slug `bf4d70da-3701-4d51-9203-bca682ce84dc`. İkisi aynı dosyalardır; açık sitede ayrıca manifest, simgeler, kapak ve sw.js vardır (`kaynak/site.py` ekler).

**İçerik:** 62 ada x 10 = 620 kelime: 540 ana kelime + 30 bonus + 50 yeni (cat, red, apple…). 1–20. adalar resimli (`kaynak/kelimeler.py`), 21–62. adalar cümleli (`kaynak/kelimeler2.txt`; `~` ile
başlayan soyut kelimenin resmi konuşma balonu içindedir). Cümleler, yanlış seçenekler ve sesler `kaynak/icerik/` ile `a/` klasöründen gelir. Yeni 50 kelimenin sesi `oyun/kaynak/ham_ses/`.

**Ada akışı (duraklar):** k köprü (eski 5 kelime) · t0 t1 t2 (tanışma → yutulan harf → oyun) · o dördüncü oyun · h harf treni · d iki aşamalı düello. İlk 20 ada `DIZI`, sonrası `DIZI2`.
Yanlış kelime aynı oyunda iki kez doğru bilinene kadar gelir. Takvim: 1, 2, 4, 8, 16, 35 gün (`ARA`). 62 ada bitince Unutkan'ın kalesi ve belge.

**Kayıt:** localStorage `bavi-kelime-oyunu-1`. Kelime adları ve ada sırası değişmemeli; yeni kelime SONA eklenir (yedek kodu `SIRA` düzenine dayanır).

**Paketler:** `p/aN.json` {kelime: [resim, ses]}, `p/bN.json` {kelime: cümle sesi}, `p/c.json` çıkartmalar; depoda yalnız gh-pages'te durur. Yeniden üretme sırası: `varlik.py` → `paketle.py` → `paket2.py` → `site.py`
(betiklerdeki `/home/claude/work` yolları bu klasöre göre düzeltilir; resimler npm `@lobehub/fluent-emoji-3d` 1.1.0, yazı tipi `@fontsource/baloo-2`).

**Denemeler:** `d2.py ad=x ada=N w=390 h=800 hata=.1` bir adayı baştan sona oynatır ve taşmaları yazar; `d3.py` savunma, yıldırım, süsleme; `d7.py` kale, belge, yedek; `d8.py` 620 kelimenin resim, ses ve cümle denetimi;
`d9.py` uçak modu ve Kelime Bavulu ile yan yana çalışma. Gerçek telefonda ve kulakla denenmedi.
