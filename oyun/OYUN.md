# Bavi ve Unutkan — ezber oyunu (24 Aralık 2026)

Kelime Bavulu'nun oyun hâli. Yayın: https://ahmet571-es.github.io/kelime-bavulu/oyun/ (gh-pages dalında `oyun/`; Kelime Bavulu dosyalarına dokunulmaz).
Claude bağlantısı: slug `bf4d70da-3701-4d51-9203-bca682ce84dc`. İkisi aynı dosyalardır; açık sitede ayrıca manifest, simgeler, kapak ve sw.js vardır (`kaynak/site.py` ekler).

**İçerik:** 70 ada x 10 = 700 kelime: 540 ana kelime + 30 bonus + 130 yeni (cat, red, shirt, winter…). 1–20. adalar resimli (`kaynak/kelimeler.py`), 21–28. adalar resimli ek adalar (`kaynak/ek80.py`: giysi, mevsim, deniz ve dağ, mutfak…), 29–70. adalar cümleli (`kaynak/kelimeler2.txt`; `~` ile
başlayan soyut kelimenin resmi konuşma balonu içindedir). Cümleler, yanlış seçenekler ve sesler `kaynak/icerik/` ile `a/` klasöründen gelir. Yeni 130 kelimenin sesi `oyun/kaynak/ham_ses/`.

**Ada akışı (duraklar):** k köprü (eski 5 kelime) · t0 t1 t2 (tanışma → yutulan harf → oyun) · o dördüncü oyun · e perde (seçeneksiz: söyle, mikrofon dinler, doğruysa perde açılır; mikrofon yoksa harflerden kurulur) · h harf treni · d iki aşamalı düello. Resimli adalar `DIZI`, cümleli adalar (`cumleli(i)`) `DIZI2`. "Bavulumu topladım" (`topla`) büyüyen zincir oyunudur.
Haritada: günün görevleri (`GOREV`, 3 görev + sandık, `S.gv`), altın ada (`altinMi`: 10 kelimenin hepsi 5. basamakta), Bavi'ye dokununca kelime sorusu (`baviSor`).
Yanlış kelime aynı oyunda iki kez doğru bilinene kadar gelir. Takvim: 1, 2, 4, 8, 16, 35 gün (`ARA`). 70 ada bitince Unutkan'ın kalesi ve belge.

**Kayıt:** localStorage `bavi-kelime-oyunu-1`. Kayıtta `v:2` vardır; `v` yoksa kayıt 620 kelimelik sürümdendir ve `goc()` 20 ve sonrası ada numaralarını 8 kaydırır. Kelime adları değişmemeli. Araya ada eklenirse: yeni adaya
en büyük yeni paket numarası `p` verilir, `v` artırılır, `goc()` genişletilir. Yedek kodu `PSIRA`/`SIRA` düzenine (paket numarası sırası) dayandığı için eski kodlar geçerli kalır; `d10.py` bunu dener.

**Paketler:** `p/aN.json` {kelime: [resim, ses]}, `p/bN.json` {kelime: cümle sesi}, `p/c.json` + `p/c2.json` çıkartmalar (70). Paket numarası adanın sırası değil `ADALAR[i].p` değeridir (1–20, 63–70, 21–62) ve yayınlanan paketin içeriği değişmez; değişirse `site.py` içindeki sabit `P` önbellek adı da değiştirilmeli. Paketler depoda yalnız gh-pages'te durur. Yeniden üretme sırası: `varlik.py` → `paketle.py` → `paket2.py` → `site.py`
(betiklerdeki `/home/claude/work` yolları bu klasöre göre düzeltilir; resimler npm `@lobehub/fluent-emoji-3d` 1.1.0, yazı tipi `@fontsource/baloo-2`).

**Denemeler:** `d2.py ad=x ada=N w=390 h=800 hata=.1` bir adayı baştan sona oynatır ve taşmaları yazar; `d3.py` savunma, yıldırım, süsleme; `d7.py` kale, belge, yedek; `d8.py` 700 kelimenin resim, ses ve cümle denetimi;
`d10.py` 620'lik sürümün yedek kodu, Bavi sorusu, altın ada, günün görevleri (eski site derlemesi ister); `d9.py` uçak modu ve Kelime Bavulu ile yan yana çalışma. Gerçek telefonda ve kulakla denenmedi.

**Dinleme (24 Aralık 2026, Mehmet: "kullanıcının sesini sistem analiz etsin, kendi beyanına kalmasın"):** Tanışma, perde ve "yanlıştan sonra öğretme" adımlarında oyuncu kelimeyi söyler, doğruyu oyun bulur; "Bildim" düğmesi kalktı.
- `kulak.js` mikrofon, konuşma sonunu bulma, 16 kHz'e çevirme; `s/motor.js` işçi: fbank + küçük zipformer transducer + kelime puanı; `s/parca.json` kelimelerin parça dizileri, eşseslileri (sea/see) ve Türk ağzına hoşgörülü yazılışları (th→t/s/d, w→v).
- Motor ve model yalnız gh-pages'te: `s/ort.js` + `s/ort.bin` (onnxruntime-web 1.16.3 SIMD, gzip'li; MIT), `s/dinle.bin`, `kod.bin`, `birles.bin` (sherpa-onnx-kws-zipformer-gigaspeech-3.3M-2024-01-01 int8; Apache 2.0). Toplam 8,4 MB, ilk mikrofon izninde iner. **Ses cihazdan çıkmaz.**
- Kabul kuralı `motor.js` içindeki `bak()`: hedefin puanı en iyi rakipten ve serbest çözümden fazla geride kalmamalı; ikinci hakta eşikler gevşer. Ses bir de 1,14 kat kalınlaştırılıp denenir (çocuk sesi). Yeni kelime eklenince `parca.json` yeniden üretilir (`dinleme/sesk.py`).
- Aynı kelime iki kez yanlış söylenirse o kelime o turda harflerle sorulur; tanıma bir kelimede takılırsa oyuncu kilitlenmez. "Şimdi konuşamam" oturumu harflere çevirir, Ayarlar'da mikrofon düğmesi vardır (`S.mik`).
- Ölçüm (`dinleme/`): gerçek insan kayıtları (Speech Commands) %96, çocuk gibi inceltilmiş yapay ses %98, Türkçe okunuşuyla konuşan yapay ses %83 kabul; adadaki başka kelimeyi yanlışlıkla kabul %0–3, Türkçesini söyleyince %7. Gerçek çocukla ve gerçek telefonla ölçülmedi.
- `d11.py` sahte mikrofona ses vererek bütün durumları dener; `d2.py mik=1` adayı söyleyerek oynatır. `s/*.bin` ve `s/ort.js` değişirse `site.py` içindeki `P` değişmeli.
