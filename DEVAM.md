# Kelime Bavulu — tek sohbet dalında devam (asama-2-tek-sohbet)

Bu dal, Mehmet'in telefonda denediği çalışan uygulamadır (Claude bağlantısı:
https://claude.ai/artifact/NJAkACnqqwK5C5X9y7f2a3). Her sohbet sıradaki **30 kelimeyi (2 gün)** ekler. Bu dosya o sohbetin iş tarifidir.

**Kesin kurallar**
- Kaynaklar yalnız `asama-2-tek-sohbet` dalına, derlenmiş site yalnız `gh-pages` dalına yazılır (Mehmet 11 Aralık'ta siteyi GitHub'da yayınlamak istedi).
  `main`, `grup-*` dallarına, PARALEL.md'ye ve ana daldaki dosyalara dokunulmaz. (Ana dalda başka sohbetin paralel planı duruyor; Mehmet bu dalla devam etmeyi seçti.)
- **Ahmet571-es/ingilizce deposuna asla yazılmaz.**
- Mehmet İngilizce ve yazılım bilmez: her şey sade Türkçe. Bitmeyen işe "bitti", denenmeyene "denendi" denmez.
- Önce çalış, sonda tek rapor ver; her adımda onay sorma.

## 1. Hazırlık (~5 dakika)
```
# add_repo: Ahmet571-es/kelime-bavulu, push izniyle
git clone --depth 1 -b asama-2-tek-sohbet https://github.com/Ahmet571-es/kelime-bavulu /home/claude/kelime-bavulu
cd /home/claude/kelime-bavulu
pip install --break-system-packages -q kokoro-onnx sherpa-onnx playwright cmudict lemminflect cairocffi
mkdir -p /home/claude/work/tts && cd /home/claude/work/tts
curl -sSLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -sSLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
curl -sSL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.en.tar.bz2 | tar xj
cd /home/claude/kelime-bavulu && python3 kaynak/build.py && python3 kaynak/sescheck.py     # "sorunlu 0" çıkmalı
```

## 2. Hangi kelimeler?
`kaynak/icerik/` içinde en son `gunAA_BB.py` dosyasına bak; sıradaki iki gün (BB+1, BB+2) yazılır. Kelimeler: `LISTE.md` (o günlerin
tabloları) ve `veri/liste.json` (`gun` alanı). Okunuş, IPA, uyarılar, "tek başına / cümlede" okunuşu `veri/okunus.json`'dan **kendiliğinden**
gelir; elle yazılmaz. O kelimelerde `isaret` alanı doluysa oku (ör. yeah: ses motoru "jˈɛh" okuyor, `kaynak/gen.py genel()` düzeltiyor).

**450'den sonra yeni seviye eklemek (16 Aralık 2026'da Seviye 35–36 böyle eklendi; sıklık listesinde yeni gün yoktur):**
1. `veri/liste.json` sonuna kelimeler (sira sürer, `gun` = seviye, `ek` alanına neden eklendiği; sıklık sırası varsa `veri/liste_rapor.md`'den).
2. Okunuşlar: kelimeleri bir dosyaya yaz, `python3 kaynak/okunus.py --json <dosya>` çıktısını `veri/okunus.json`'un sonuna ekle (işaretli
   kelimeye PHON; ses motoru yanlış ses veriyorsa okunus.py ELLE — ör. husband).
3. İçerik `kaynak/icerik/gunAA_BB.py` (örnek: gun35_36.py; boşluk seçeneği kuralı gun31_34.py'deki gibi).
4. Sayıyı taşıyan yerler: `build.py` DESC, `gorsel.py` (kapak; `python3 kaynak/gorsel.py`), README.md, `liste_md.py` (`python3 kaynak/liste_md.py`),
   app.js "Nasıl çalışır?" metni, denemelerdeki seviye / kelime / sınav sayıları (ezbertest, uitest, bonustest, gecistest, motortest NW).
5. Sınavlar kendiliğinden uyar: her 50 kelimeye bir sınav, sonda en az 15 kelime kalıyorsa onlara da bir sınav (motor.js examBlocks).

## 3. İçerik: `kaynak/icerik/gunCC_DD.py` (ör. gun03_04.py)
**Örnek ve biçim: `kaynak/icerik/gun01_02.py`** — baştaki açıklamayı oku, tarzı aynen sürdür. Her kelime:
`tr` (en sık anlam, en çok iki, "/" ile; kısa, soru seçeneği olarak da çıkar), `ac` (kısa açıklama), `cek` (kartta biçimler), `bic` (biçimler,
boşlukla), `kal` = 2 kalıp: `("How [are] you?", "Nasılsın?", ["is", "am"])`.

Kalıp kuralları (öğretmen gözüyle):
- 2–7 kelime, günlük konuşmada **gerçekten söylenen**, Amerikan İngilizcesi; öncelik yurt dışında hayatta kalma (selam, teşekkür, yol,
  otel, alışveriş, fiyat, restoran, ulaşım, doktor, iş). Kişi adı yok. Türkçesi doğal konuşma dili.
- Mümkün olduğunca önceki günlerin kelimeleriyle kurulur. Aynı kalıp iki kez kullanılmaz (build.py yakalar).
- Köşeli parantez = boşluk sorusunun hedefi; kartın kelimesi ya da biçimi olmalı.
- **Yanlış seçenekler (en az 2):** o güne kadar tanıtılmış kelimelerden ya da hedefin başka biçimlerinden; boşluğa konunca **doğru bir cümle
  çıkmamalı** (ör. "Where is [the] bathroom?" için "a" OLMAZ: "Where is a bathroom?" de doğru). Her birini tek tek cümleye koyup oku.
  Cümle başındaysa seçenekler de büyük harfle başlar.
- Türkçe anlamlar bütün kelimeler arasında tekil olmalı; aynı Türkçe gerekirse ayırt edici ek yaz ("o (erkek)", "o (kadın)").
- `kar` (isteğe bağlı, Gün 3–4'te eklendi): Türkçesi çok yakın kelimeler (yes "evet" / yeah "evet (samimi)", a "bir" / one "bir (sayı)",
  good / well). Motor "Türkçesi hangisi? / İngilizcesi hangisi?" sorularında bunları birbirine seçenek yapmaz (iki doğru cevap çıkmasın).
  Bir tarafa yazmak yeter: `kar=['yes']`. Yeni kelime eskilerden biriyle aynı Türkçeye düşüyorsa ekle.
- Boşluk seçeneklerini Gün 1'den o güne kadarki kelimelerden, aynı günün **daha önce tanıtılan** kelimelerinden ya da kartın kendi
  biçimlerinden seç; yoksa motor seçeneği atar ve soru düşebilir.
- Ses motorunun yanlış okuduğu eş yazımlı kelime (live, use, close, read, excuse, minute…) kalıpta geçerse `PHON` sözlüğüne düzeltme yaz
  (dosyanın sonundaki örneğe bak) ve `python3 -c "import sys;sys.path.insert(0,'kaynak');import gen;print(gen.phon_final('...',[]))"` ile fonemlere bak.
- Kelimenin **kendi kaydı** yanlış okunuyorsa (okunus.json `isaret`: "PHON düzeltmesi gerekir" / "kelime sesi güçlü biçimle üretilmeli")
  anahtar `'w:<kelime>'` olur, kadın ve erkek kaydına uygulanır (Gün 7–8: `'w:use'`, `'w:than'`; gun07_08.py sonu). gen.py düzeltilmiş
  okunuşun kartın IPA'sıyla aynı olduğunu da denetler. Gün 11–12'de `'w:live'`, Gün 19–20'de `'w:close'`, Gün 21–22'de `'w:worry'`
  eklendi (gun11_12.py, gun19_20.py, gun21_22.py sonu). worry'de ses motorunun Amerikan yazımı ɜːɹ (hurry gibi), kartın IPA'sı ɝː; gen.py
  bu karşılaştırmada ikisini aynı sayıyor. Sıradaki işaretli kelimeler: thirteen–nineteen (bonus). (ɔɪ'li kelimeler — point, boy — için PHON gerekmez: gen.py Gün 13–14'ten beri denetimde
  oɪ kuralını uyguluyor.)

**İkinci okuma** (ayrı bir geçiş, bitirmeden önce): her anlam doğru ve en sık anlam mı; kalıp doğal mı, Türkçesi doğru mu; her yanlış
seçenek gerçekten yanlış mı. Bulduklarını düzelt, sayısını rapora yaz.

## 4. Derle, seslendir, denetle
```
python3 kaynak/build.py          # doğrular (hata varsa söyler), yeni seslere numara verir; var olan numaralar değişmez
python3 kaynak/gen.py            # eksik sesleri üretir: kelime başına kadın + erkek, kalıp başına bir ses (~3 sn/kayıt)
python3 kaynak/build.py && python3 kaynak/sescheck.py
```
`gen.py` sonunda "takılan 0 · fonem uyuşmayan 0" olmalı. Takılan kalıp varsa kalıbı başka doğal bir kalıpla değiştir ya da PHON yaz, sonra
`python3 kaynak/gen.py <numara>`. Takılan kelime kaydı varsa raporda açıkça yaz. (Yollar: doğrudan, vurgulu, taşıyıcı cümleden kesme,
Gün 15–16'dan beri en sonda noktasız, Gün 21–22'den beri s/z/f ile başlayıp biten kelimede en sonda "kırpma" — ayrıntı gen.py.) Kelime kaydı yalnız "taşıyıcı cümlede tanındı" ise ve tek başına başka bir kelime
duyuluyorsa (ör. sit → "set", quite → "quiet") `gen.py <numara>` ile yeniden üret; noktasız yol çoğu zaman tek başına tanınır.
gen.py yarıda kesilirse son 20'lik grubun kayıtları dosya olarak durur ama raporda yoktur: sonda "kayıt" sayısı istenen sesten azsa
raporda olmayan numaraları bul ve `gen.py <numaralar>` ile yeniden üret (Gün 15–16'da 6 kayıt böyle bulundu).
**İkinci görüş (15 Aralık 2026'dan beri, yeni seslerde zorunlu):** `python3 kaynak/ikincigorus.py <ilk> <son>` yeni kayıtları başka bir
konuşma tanıma programına (Parakeet; hazırlığı dosyanın başında, ~630 MB) dinletir. Kalıplarda "farklı yazılan 0" olmalı; farklı çıkan
kalıp için başka hız / yol denenir ve üç programın da (Whisper, Parakeet, Moonshine) doğru yazdığı yol `kaynak/icerik/yol.py`'ye yazılır
(örnekler orada), sonra `gen.py <numara>`. Tek kelimelik kayıtlarda farklı yazım olağandır (eş sesliler; Parakeet tek başına sayıyı hiç
yazmıyor), yalnız iki programın AYNI yanlışı yazdığı kayda bakılır. s / ş ile başlayan kelimede baştaki fazladan ünlüyü gen.py artık
kendisi kırpıyor ("baş kırpma", gen.py headcut()).
Ardından `python3 kaynak/tislama.py <ilk yeni numara> <son yeni numara>` → "şüpheli 0" olmalı. Ses motoru bazen soru sonuna tıslama ekliyor;
konuşma tanıma bunu her zaman yakalamıyor (Gün 5–6'da "What do you mean?" böyle çıktı). Şüpheli kayıtta PHON ile okunuşu düzelt
(gun05_06.py sonundaki iki örnek), `gen.py <numara>` ile yeniden üret, taramayı tekrarla.

## 5. Denemeler (hepsi geçmeden yayın yok)
```
node kaynak/motortest.js         # "0 hata"
python3 kaynak/uitest.py --shots # "HATA YOK" (390 + 360 px, bütün soru türleri; 50 kelimeyi geçince 1. sınavı ekrandan çözer)
python3 kaynak/offtest.py        # "HEPSİ TAMAM"
python3 kaynak/gecistest.py      # "HEPSİ TAMAM" — eski sürümdeki telefonun yeni sürüme geçişi (commit'ten ÖNCE çalıştır)
python3 kaynak/yenikart.py 151 180 …   # "HATA YOK" — yeni seviyeler ekranda baştan sona (kart, ses / okunuş sorusu, eşleştirme), Seviyeler'deki kartlar, her yeni kelimeye boşluk sorusu
python3 kaynak/bonustest.py      # "HATA YOK" — bonus bölümler ekranda baştan sona (15 Aralık 2026; uygulama ya da bonus içeriği değişince)
python3 kaynak/ezbertest.py --shots   # "HATA YOK" — ezber kuralları ekrandan (15 Aralık 2026): ilk açılış tanıtımı, tek büyük düğme, yanlışın iki kez doğru yapılana kadar gelmesi, yazarak hatırlama, ezber sınavı, önce tekrar kuralı, 34 seviye / 510 kelime
python3 kaynak/claudepaket.py && python3 kaynak/claudetest.py   # "HEPSİ TAMAM" — Claude bağlantısının paketi (bölüm 6)
```
**16 Aralık 2026'dan beri günlük tekrar akıldan çağırmaya dayanır** (PLAN.md 6.12): türü belli olmayan sorular (günlük tekrar, karışık
tekrar, Yanlışlarım) 33 (harflerden diz) / 8 (duy, Türkçesini seç) / 4 (boşluk) türlerinden gelir; ekran denemesinde tekrar çözen döngü
harflerden dizmeyi de bilmelidir (ezbertest.py `ans()` örneği). Harflerden dizme sorusunda `button.idk` ("Hatırlamadım, cevabı göster")
vardır. gecistest.py'de eski sürüm (HEAD) ilk açılışta tanıtım gösterir; `load()` "Geç"e basar. Denemeler arka arkaya ~15 dakika sürer
(uitest ve bonustest en uzunları); deneme sürerken `build.py` çalıştırma (denemeler depo kökündeki index.html'i açar).
uitest.py ~70 kelimeye kadar ilerler; yeni günlerin kartları orada çıkmaz. Bu yüzden `yenikart.py` (Gün 7–8'de eklendi): ilk iki sayı yeni
kelimelerin sıra aralığı, ardından ekran görüntüsü alınacak kelimeler. Görüntüler `/home/claude/work/shots/yeni_*.png`; en az ikisine bak
(`yeni_eslestir_*` uzun Türkçelerle eşleştirme ekranı, `yeni_okunus_*` okunuş sorusu).
**15 Aralık 2026'dan beri ezber odaklı düzen** (PLAN.md 6.11): seviye = 5 tur + ezber sınavı; turun sonunda harflerden dizme; yanlış
kelime iki kez doğru yapılana kadar geri gelir; tekrar beklerken yeni seviye açılmaz. Ekran denemelerinde ilk açılış tanıtımı
`localStorage['kelime-bavulu-v1-intro'] = '1'` ile atlanır (her denemenin başında init script); ders çözen döngüler `k: "info"` öğesini
(ezber sınavı girişi) "#nextb" ile geçer. Seviye kaydı: turlar bitince `r = R`, ezber sınavı da bitince `r = R + 1` ve `d` (bitiş günü).
**12 Aralık 2026'dan beri uygulama seviye düzeninde** (PLAN.md 6.8): yeni gün = yeni seviye, içerik dosyalarının biçimi değişmedi.
Yeni içerik yazarken ek dikkat: bir tur = listedeki ardışık 3 kelime; aynı turda Türkçesi çok yakın (kar) iki kelime ya da aynı okunuşlu
(`o`) iki kelime olursa eşleştirme / dinleme sorusu belirsizleşir — motortest bunu yakalamaz, derlemeden sonra şununla bak:
`python3 -c "import json,re; D=json.loads(re.search(r'const D = (\{.*?\});\n',open('index.html').read(),re.S).group(1)); W=[x for x in D['W'] if not x.get('bs')]; print([(W[i]['w'],W[j]['w']) for i in range(len(W)) for j in range(i+1,len(W)) if i//3==j//3 and (W[j]['w'] in (W[i].get('x') or []) or W[i]['o']==W[j]['o'])])"` → `[]` olmalı.
Türkçede kelimenin kendisi parantez içinde İngilizce geçiyorsa ("çok (a lot)") soruda gizlenir; sorun değil.

## 6. Yayın (aynı link kalır)
Claude bağlantısını **güncelle**, yeni bağlantı açma: artifact slug `ac758f9b-ff4b-456b-85ca-24eb014e2ef0`.
**Gün 9–10'dan beri sesler Claude bağlantısında gün paketlerinde** (bir sürüm en çok 512 dosya tutuyor; 600 ses tek tek yüklenemedi):
```
python3 kaynak/claudepaket.py    # /home/claude/work/claude/: index.html (paket okuyuculu), p/g01.mp3 … (gün başına bir dosya), manifest, 2 simge
python3 kaynak/claudetest.py     # "HEPSİ TAMAM" — çerçeve içinde açılır; her ses paketten çözülüyor, geciken paketteki ses inince çalıyor
```
`get_artifact` (version) → `publish_files` (slug + base_version, **mode replace**, o klasördeki bütün dosyalar: index.html, manifest.json,
icon-192.png, apple-touch-icon.png, p/gNN.mp3'lerin hepsi). Sonra `list_files` ile index.html'in sha256'sı yereldekiyle karşılaştırılır.
GitHub sitesi bundan etkilenmez: orada sesler yine tek tek `a/<numara>.mp3` (service worker ve internetsiz indirme onlara göre kurulu).
**GitHub sitesi (Mehmet'in WhatsApp'ta paylaştığı link: https://ahmet571-es.github.io/kelime-bavulu/)** da güncellenir: `gh-pages` dalı
yalnız derlenmiş siteyi tutar (index.html, sw.js, manifest.json, simgeler, kapak.jpg, a/, h/ (hatırlatma takvim dosyaları, 14 Aralık 2026), .nojekyll). Dalı ayrı bir klasöre indir
(`git clone --depth 1 -b gh-pages … /home/claude/site`), bu dosyaları üstüne kopyala, commit → `git push origin gh-pages`.
index.html ile sw.js her zaman aynı derlemeden birlikte gönderilir. Var olan ses numaraları değişmediği için eski kullanıcıların ilerlemesi korunur.
Sonra depoya: `git add -A && git commit` (sonuna oturumun attribution satırları) → `git push origin asama-2-tek-sohbet`.
Bu dosyanın sonundaki günlüğe bir satır ekle.

## 7. Mehmet'e rapor (sade Türkçe, kısa)
Ne eklendi (gün ve kelime sayısı), kaç kayıt üretildi / kaçı ilk denemede geçti / şüpheli var mı, denemelerin sonucu, link (aynı link),
gerçek telefonda denenmediği. Sıradaki sohbet için bir sonraki istemi hazır ver (aynı istem, yalnız gün numaraları değişir).

## Günlük
- 11 Aralık 2026 — Gün 1–2 (1–30. kelimeler), uygulama, 120 kayıt; bütün denemeler geçti; Claude bağlantısı açıldı.
- 11 Aralık 2026 — Mehmet'in isteğiyle site `gh-pages` dalına gönderildi (derleme kb-7f80a94a07). GitHub Pages, dal gönderilince
  kendiliğinden açıldı (ayara dokunulmadı); https://ahmet571-es.github.io/kelime-bavulu/ adresinden index.html ve manifest.json'ın
  yeni sürümü okunarak doğrulandı.
- 11 Aralık 2026 — Gün 3–4 (31–60. kelimeler), 120 yeni kayıt (121–240; 111'i ilk denemede, takılan 0, fonem uyuşmayan 0); yakın anlamlı
  kelimeler için `kar` alanı (motor + build + motortest), motortest 450'ye kadar her içerik boyuna uyarlandı, yeni `gecistest.py`
  (eski sürümden geçiş). Bütün denemeler geçti. Claude bağlantısı ve gh-pages güncellendi (derleme kb-786590ed9e); canlı sitede sw.js
  sürümü ve yeni ses dosyası (a/240.mp3) okunarak doğrulandı.
- 11 Aralık 2026 — Gün 5–6 (61–90. kelimeler), 120 yeni kayıt (241–360; 115'i ilk denemede, 4'ü ikinci yolla, 1'i takıldı → PHON ile
  geçti; takılan 0, fonem uyuşmayan 0). İkinci okumada 8 düzeltme. Yeni `kaynak/tislama.py` (kayıt sonunda tıslama taraması): yeni
  kayıtlarda 1 şüpheli (279 "What do you mean?") PHON ile düzeltildi → şüpheli 0. Eski kayıtlarda 2 şüpheli var, dokunulmadı:
  47 "Where are we?" (0,51) ve 129 "One." (0,23) — istenirse ayrı bir sohbette dinlenip yenilenebilir (numara aynı kalır, ilerleme bozulmaz).
  Bütün denemeler geçti. gh-pages ve Claude bağlantısı güncellendi (derleme kb-427a26e1ca); canlı sitede sw.js sürümü ve a/360.mp3 doğrulandı.
- 11 Aralık 2026 — Gün 7–8 (91–120. kelimeler), 120 yeni kayıt (361–480; 107'si ilk denemede, 13'ü taşıyıcı cümleden kesme ya da başka
  hızla; takılan 0, fonem uyuşmayan 0, tıslama şüphelisi 0). İkinci okumada 4 düzeltme. Kelimenin kendi kaydı için PHON (`'w:<kelime>'`,
  build.py + gen.py): use → /juːz/, than → /ðæn/; "It's cheaper than a taxi." zayıf than ile. Yeni `kaynak/yenikart.py` (yeni kelimelerin
  ders kartı, Kelimelerim kartı ve her birine ekranda boşluk sorusu; 390 + 360 px). Bütün denemeler geçti. gh-pages ve Claude bağlantısı
  güncellendi (derleme kb-0ab612b0cd); canlı sitede sw.js sürümü ve a/480.mp3 doğrulandı (WebFetch önbelleği eski kopya veriyor;
  adres sonuna ?v=<sürüm> eklenerek okundu — çalışma ortamının kabuğundan github.io'ya erişim yok).
- 11 Aralık 2026 — Gün 9–10 (121–150. kelimeler), 120 yeni kayıt (481–600; 111'i ilk denemede, 7'si taşıyıcı cümleden kesme, 2'si (hundred,
  kadın + erkek) taşıyıcı cümlede tanındı — tek başına konuşma tanıma "100" yazıyor; takılan 0, fonem uyuşmayan 0, tıslama şüphelisi 0).
  İkinci okumada 2 düzeltme + 3 açıklama iyileştirmesi; 2 PHON (Excuse me, can I get through? · per → /pɚ/). Bütün denemeler geçti.
  gh-pages güncellendi (derleme kb-5a260d0c7d); canlı sitede sw.js sürümü ve a/600.mp3 doğrulandı (a/601.mp3 yok → kıyas).
  Claude bağlantısı 512 dosya sınırına takıldı ("manifest exceeds 512 entries"): yeni `kaynak/claudepaket.py` sesleri gün başına bir dosyada
  topluyor, sayfa sesi paketten kesip çalıyor; `kaynak/claudetest.py` geçti; bağlantı mode replace ile güncellendi (14 dosya; aynı link).
- 11 Aralık 2026 — Gün 11–12 (151–180. kelimeler), 120 yeni kayıt (601–720; 118'i ilk denemede, 1'i (Bad, kadın) taşıyıcı cümleden kesilerek,
  1'i (Course, erkek) yalnız taşıyıcı cümlede tanındı — tek başına konuşma tanıma "cores" yazıyor; takılan 0, fonem uyuşmayan 0). İkinci
  okumada 3 düzeltme + 1 açıklama iyileştirmesi. PHON: `'w:live'` (lˈaɪv → lˈɪv). Tıslama taramasında 1 şüpheli (611 "How old are you?",
  0,72) → zayıf are + vurgulu you (`ɑːɹ juː?` → `ɚ jˈuː?`) ile yeniden üretildi (0,02) → şüpheli 0. Bütün denemeler geçti (motortest 0 hata,
  uitest, offtest, gecistest, yenikart 151–180, claudetest). gh-pages güncellendi (derleme kb-1040fa5466); canlı sitede sw.js sürümü ve
  a/720.mp3 doğrulandı (a/721.mp3 yok → kıyas). Claude bağlantısı mode replace ile güncellendi (16 dosya, p/g11–g12 eklendi; index.html
  sha256 yereldekiyle aynı).
- 11 Aralık 2026 — Gün 13–14 (181–210. kelimeler), 120 yeni kayıt (721–840; 115'i ilk denemede, 3'ü (Show, School, Own) taşıyıcı cümleden
  kesilerek, 2'si (End, kadın + erkek) yalnız taşıyıcı cümlede tanındı — tek başına konuşma tanıma "and" yazıyor; bilerek "and" okutulan
  kontrol kaydı taşıyıcıda "and" çıktığı için test ayırt edici, kayıt doğru kabul edildi; takılan 0, fonem uyuşmayan 0, tıslama şüphelisi 0).
  İkinci okumada 2 düzeltme + 2 açıklama iyileştirmesi; ekran incelemesinde run biçim satırı düzeltildi. gen.py: kelime fonem denetimi
  ses motoruna giden ɔɪ → oɪ kuralını beklenen okunuşa da uyguluyor (point sahte uyuşmazlık veriyordu; boy da aynı). Bütün denemeler geçti
  (motortest 0 hata, uitest, offtest, gecistest, yenikart 181–210, claudetest). gh-pages güncellendi (derleme kb-4e28354611); canlı sitede
  sw.js sürümü ve a/840.mp3 doğrulandı (a/841.mp3 yok → kıyas). Claude bağlantısı mode replace ile güncellendi (18 dosya, p/g13–g14
  eklendi; index.html sha256 yereldekiyle aynı).
- 11 Aralık 2026 — Gün 15–16 (211–240. kelimeler), 120 yeni kayıt (841–960; 111'i ilk denemede, 6'sı taşıyıcı cümleden kesilerek, 1'i başka
  hızla, 2'si noktasız yolla; hepsi tek başına konuşma tanımayla tanındı; takılan 0, fonem uyuşmayan 0). İkinci okumada 4 düzeltme + 1 açıklama iyileştirmesi. ses.py hatası düzeltildi: para tablosu
  ile "üretilen kaydın adı" aynı adı (CUR) taşıyordu, "$2,000" diye tanınan kayıtta denetim çöküyordu → tablo PARA oldu; seem/seam eş
  sesli olarak eklendi. gen.py'ye son yol olarak "noktasız" eklendi: kadın sesi sit ("set" duyuluyordu) ve erkek sesi quite ("quiet")
  bu yolla tek başına tanındı. Tıslama taramasında 1 şüpheli (951 "We open at nine.", 0,43) → PHON ile sondaki nokta çıkarıldı → şüpheli 0.
  Bütün denemeler geçti (motortest 0 hata, uitest, offtest, gecistest, yenikart 211–240, claudetest). gh-pages güncellendi (derleme
  kb-fb8277f6e2); canlı sitede sw.js sürümü ve a/960.mp3 doğrulandı (a/961.mp3 yok → kıyas). Claude bağlantısı mode replace ile
  güncellendi (20 dosya, p/g15–g16 eklendi; index.html ve yeni paketlerin sha256'sı yereldekiyle aynı).
- 12 Aralık 2026 — Gün 17–18 (241–270. kelimeler), 120 yeni kayıt (961–1080; 109'u ilk denemede; 2'si (980 "Check-in is at three thirty.",
  1041 Few, kadın) ilk yolla üretilen aynı kayıtla, denetim aracı düzeltilince geçti; 7'si taşıyıcı cümleden kesme ya da noktasız yolla
  tek başına tanındı; 2'si yalnız taşıyıcı cümlede tanındı: Sort (erkek, tek başına "sword") ve Send (kadın, tek başına "sand") — bilerek
  "sword" / "sand" okutulan kontrol kayıtları taşıyıcıda "sword" / "sand" çıktığı için test ayırt edici, kayıtlar doğru kabul edildi;
  takılan 0, fonem uyuşmayan 0, tıslama şüphelisi 0). İkinci okumada 4 düzeltme. ses.py: iki noktasız saat ("330" = three thirty,
  yalnız saat 1–12 / dakika 01–59) ve few/phew eş sesli; gen.py: tek kelimeye en sona iki noktasız yol daha (0,88 / 1,05 hız; Speak
  erkek, Once erkek bununla tek başına tanındı); offtest.py: ses sayısı 1000'i geçince sayfa "1.080" yazıyor, denetim Türkçe sayı biçimine
  bakıyor (uygulamada hata yoktu, denemedeki beklenti eskiydi). Bütün denemeler geçti (motortest 0 hata, uitest, offtest, gecistest,
  yenikart 241–270, claudetest). gh-pages güncellendi (derleme kb-3cbd7e7dcc); canlı sitede sw.js sürümü ve a/1080.mp3 doğrulandı
  (a/1081.mp3 yok → kıyas). Claude bağlantısı mode replace ile güncellendi (22 dosya, p/g17–g18 eklendi; index.html ve yeni paketlerin
  sha256'sı yereldekiyle aynı).
- 12 Aralık 2026 — Gün 19–20 (271–300. kelimeler), 120 yeni kayıt (1081–1200; 107'si ilk denemede (biri takılan kalıbın yerine yazılan yeni
  kalıp), 11'i taşıyıcı cümleden kesilerek, 1'i (Set, kadın) başka hızla, 1'i (Pick, kadın) yeni yolla — 0,85–1,05 hızda tek başına "PEC" duyuluyor, yalnız taşıyıcıda tanınıyordu; gen.py'ye en sona noktasız 0,80 hız
  eklendi, tek başına "pick" tanındı; hepsi tek başına konuşma tanımayla tanındı; takılan 0, fonem uyuşmayan 0, tıslama şüphelisi 0).
  1 kalıp takıldı: "It's on this side." (konuşma tanıma üç hızda da, vurgulu this ile de "It's on the side.") → "Which side is it on?";
  yayınlanmamış 1163 numarası yeni kalıba verildi (audiomap.json). İkinci okumada 4 düzeltme. PHON: `'w:close'` (klˈoʊs → klˈoʊz).
  Bütün denemeler geçti (motortest 0 hata, uitest, offtest, gecistest, yenikart 271–300, claudetest). gh-pages güncellendi (derleme
  kb-8b860e19a0); canlı sitede sw.js sürümü ve a/1200.mp3 doğrulandı (a/1201.mp3 yok → kıyas). Claude bağlantısı mode replace ile
  güncellendi (24 dosya, p/g19–g20 eklendi; index.html ve yeni paketlerin sha256'sı yereldekiyle aynı).
- 12 Aralık 2026 — Gün 21–22 (301–330. kelimeler), 120 yeni kayıt (1201–1320). İlk üretimde 110'u ilk denemede, 8'i başka yolla (5'i
  taşıyıcı cümleden kesilerek, 2'si noktasız, 1'i başka hızla; hepsi tek başına tanındı), 2'si takıldı: "Take it easy." (erkek; kaygan t ile
  üç hızda da "Take care, easy" duyuldu) → PHON ile açık t (ɪt), ilk denemede geçti; "Since." erkek sesi (1218) → ses motoru kelimenin önüne
  ve arkasına ünlü ekliyordu ("Ascenta", "A center"); gen.py'ye en sona yeni "kırpma" yolu eklendi (sürtünmeli sesle başlayıp biten
  kelimede sonu "..." ile üretip baştaki / sondaki ünlüyü kırpar) → tek başına "since" tanındı; aynı yolla üretilen "sense" iki seste de
  "since" duyulmadı (test ayırt edici). Son durum: takılan 0, fonem uyuşmayan 0, tıslama şüphelisi 0. İkinci okumada 4 düzeltme; ekran
  incelemesinde worry açıklamasındaki fonetik işaret (/ɝː/) sade Türkçeyle değiştirildi. PHON: `'w:worry'` (wˈʌɹi → wˈɜːɹi) + iki worry
  kalıbı, per → /pɚ/, "Take it easy." Bir kalıp ses üretiminden önce değişti ("Nobody's answering." → "Nobody is answering."); yayınlanmamış
  1201–1320 numaraları sırayla yeniden verildi (eski numaralar değişmedi). Bütün denemeler geçti (motortest 0 hata, uitest, offtest,
  gecistest, yenikart 301–330, claudetest). gh-pages güncellendi (derleme kb-675f80ea70); canlı sitede sw.js sürümü ve a/1320.mp3
  doğrulandı (a/1321.mp3 yok → kıyas). Claude bağlantısı mode replace ile güncellendi (26 dosya, p/g21–g22 eklendi; index.html ve yeni
  paketlerin sha256'sı yereldekiyle aynı).
- 12 Aralık 2026 (öğleden sonra) — **Seviye düzeni.** Mehmet uygulamayı kullandı, eski günlük dersi kullanışlı bulmadı; seviye seviye
  (15 kelime, 3'er kelimelik 5 tur: kartlar → her kelimeye telaffuz sorusu → eşleştirme; yanlış turun sonunda bir kez daha; seviye sonu
  isteğe bağlı 15 kelimelik tekrar) istedi. Seçimleri: telaffuz sorusu sırayla ses / okunuş, seviyeler sırayla açılır, günlük tekrar ayrı
  düğme, günde istediği kadar seviye. PLAN.md 6.8. Yeni soru türleri: 6 (okunuşu bul; tuzak harf harf okuma) ve 7 (eşleştirme). Soruda
  Türkçedeki kelimenin kendisini içeren İngilizce parantez gizlenir (35 kelime). Eski sürümden geçiş: seviyeler başlanmış kelimelerden
  çıkarılır, kelime kayıtlarına dokunulmaz; yedek seviyeleri de taşır. Denemeler yeniden yazıldı ve geçti: motortest 267.085 denetim 0 hata,
  uitest (390 + 360, bütün türler 1–7), yenikart 301–330 (iki yeni seviye ekranda baştan sona), gecistest (gerçek eski sürüm → yeni:
  100 kelimelik kullanıcı Seviye 7 Tur 4'ten devam), offtest, claudetest. Yeni kelime ve ses yok (330 kelime, 1320 ses aynı).
  Yayın: gh-pages (yalnız index.html + sw.js, derleme kb-0309b080f2; canlı sw.js'de doğrulandı), Claude bağlantısı yalnız index.html ile
  güncellendi (patch; 22 gün paketi aynen duruyor, sha256 yereldekiyle aynı). Gerçek telefonda denenmedi.
- 12 Aralık 2026 (akşamüstü) — **Birikimli tekrar.** Mehmet seviye içinde önceki turların kelimelerinin de gelmesini istedi: 2. turdan
  itibaren eşleştirme 3 yeni + önceki turlardan 3 kelime (en az tekrar edilmiş önce, eşitlikte yanlışlar; kar çakışması yok). motortest
  269.673 denetim 0 hata (seviye içinde geri gelme %99), uitest, yenikart 301–330, gecistest (önceki seviye sürümü → yeni), offtest,
  claudetest geçti; 6'lı eşleştirme 360 px'te ekran görüntüsüyle bakıldı. Gerçek telefonda denenmedi.
- 14 Aralık 2026 — **Ezber odağı incelemesi** (PLAN.md 6.9). Mehmet uygulamanın incelenip eksiklerin giderilmesini istedi. Eklenenler:
  biten turu tek başına yeniden yapma ("Yeniden"), yarıda duran seviyede "Baştan başla", Seviyeler ekranında yalnız sıradaki seviye açık +
  kelimeler tur tur + kaldığı yere dönme, günlük hedefin günlük tekrar / seviye / seviye tekrarıyla tamamlanması (eskiden yalnız yeni
  seviye; hepsi bitince hedef tamamlanamıyordu), zamanı gelen günlük tekrar ana ekranda seviyenin üstünde, tekrar yokken "Karışık tekrar"
  (en uzun süredir sorulmayan 20 kelime; doğru cevap takvimi değiştirmez). Üç yanlış metin düzeltildi. Denemeler: motortest 269.708
  denetim 0 hata (yeni bölüm: tur tekrarı, baştan başla, hedef, karışık tekrar), uitest (390 + 360; yeni akışların hepsi ekrandan),
  offtest, gecistest (yayındaki sürüm → yeni), yenikart 301–330, claudetest geçti. Seviyeler ekranı değiştiği için yenikart / offtest /
  claudetest kelimenin seviyesini açıp karta dokunuyor. Yeni kelime ve ses yok. Gerçek telefonda denenmedi.
  Yayın: kaynaklar `asama-2-tek-sohbet`, site `gh-pages` (yalnız index.html + sw.js, derleme kb-217c2bd332); canlı sitede sw.js sürümü
  okundu ve site bulut tarayıcıda açılıp Seviyeler ekranının yeni düzeni görüldü. Claude bağlantısı (artifact) bu oturumda güncellenmedi.
- 14 Aralık 2026 (ikinci tur) — **Hatırlama + tür 8** (PLAN.md 6.9). Mehmet "uygulama kelimeleri ezberletme odaklı olacak, ne gerekiyorsa
  yap" dedi. Turun sonuna her kelime için Türkçeden İngilizceye hatırlama sorusu eklendi (tur 7 → 10 öğe, seviye yaklaşık 15 dakika);
  yeni soru türü 8 "Dinle, Türkçesini seç" (yazı yok, yalnız ses) günlük tekrara, seviye tekrarına ve sınavlara girdi. motortest 325.043
  denetim 0 hata, uitest (tür 8 ve hatırlama ekranda görüldü), offtest, gecistest, yenikart 301–330, claudetest geçti.
  **Yeni içerik yazan sohbet için not:** aynı turda aynı okunuşlu iki kelime kuralı (bölüm 5) tür 8 için de geçerli.
  Yayın: gh-pages (index.html + sw.js, derleme kb-b3008c3173; canlı sw.js'de doğrulandı). Claude bağlantısı güncellenemedi: Mehmet istedi
  ama slug `ac758f9b-…` ve artifact linki bu oturumun hesabında "not found" döndü (listede de yok). Paket hazır: `kaynak/claudepaket.py`.
- 14 Aralık 2026 — Gün 23–24 (331–360. kelimeler), 120 yeni kayıt (1321–1440; 114'ü ilk denemede, 4'ü taşıyıcı cümleden kesilerek tek
  başına tanındı (Spend kadın, Face kadın, Early erkek, Round kadın), 1'i (State, erkek) yalnız taşıyıcı cümlede tanındı — tek başına
  konuşma tanıma "STAB" yazıyor; bilerek "stab" okutulan kontrol kaydı taşıyıcıda "stab" çıktığı için test ayırt edici, kayıt doğru kabul
  edildi; 1 kalıp takıldı: "Is early check-in possible?" üç hızda da "Is early check impossible?" duyuldu → "Can I check in early?",
  yayınlanmamış 1436 numarası yeni kalıba verildi; takılan 0, fonem uyuşmayan 0). Tıslama taramasında 1 şüpheli (1435 "We're a little
  early.", 0,71) → PHON ile sondaki nokta çıkarıldı → şüpheli 0. İkinci okumada 3 düzeltme. PHON: `'w:nineteen'` (nˈaɪntiːn → nˌaɪntˈiːn).
  I kartının biçimlerinden mine çıkarıldı (mine artık Gün 24'ün kendi kartı; hiçbir eski soruda seçenek değildi). Bütün denemeler geçti
  (motortest 322.892 denetim 0 hata, uitest, offtest, gecistest, yenikart 331–360, claudetest; tur çakışması denetimi []).
  gh-pages güncellendi (derleme kb-039a427f9b); canlı sitede ana ekranda "24 seviye (360 kelime)" görüldü, a/1440.mp3 açıldı
  (a/1441.mp3 yok → kıyas). Claude bağlantısı güncellenmedi (bu hesapta bulunamıyor). Sıradaki: Gün 25–26 (361–390. kelimeler).
- 14 Aralık 2026 — **Günlük hatırlatma** (PLAN.md 6.10). Mehmet "uygulama kimseye bugün tekrarın var demiyor, bunu da hallet" dedi.
  Sunucu ve veri toplama olmadan: telefonun kendi takvimine her gün yinelenen etkinlik kurduruluyor. Araçlar → "Günlük hatırlatma"
  (saat 06–23 seçilir; "Google Takvim'e ekle" bağlantısı + iPhone için hazır `h/<saat>.ics`), bir seviye bitirene ana ekranda öneri
  ("Hatırlatma kur" / "Şimdi değil" → 3 gün sonra yeniden). build.py `h/06.ics … h/23.ics` üretir (yayında h/ klasörü de gönderilir;
  DTSTART derleme günü). Denemeler: uitest (öneri, saat seçimi, bağlantılar, dosya içeriği, kuruldu durumu), offtest 8. adım (https
  sitede iki bağlantı; dosya service worker üzerinden text/calendar olarak geliyor), icalendar ile dosyalar okundu; motortest,
  gecistest, claudetest geçti. **Gerçek telefonda denenmedi:** iPhone'da "Takvime ekle" ekranının açıldığı ve bildirimin geldiği
  Mehmet'in denemesiyle doğrulanmalı.
- 15 Aralık 2026 — Gün 25–26 (361–390. kelimeler), 120 yeni kayıt (1441–1560; 111'i ilk denemede; Percent erkek kaydı tek başına "%"
  diye yazıldı (doğru), taşıyıcı cümlede "percent"; 1 kalıp takıldı: "Walk along this street." erkek seste "the street" duyuldu →
  "Walk along the river.", yayınlanmamış 1528 numarası yeni kalıba verildi; takılan 0, fonem uyuşmayan 0; tıslama şüphelisi 0).
  İkinci okumada 4 düzeltme. Bütün denemeler geçti (motortest 328.372 denetim 0 hata, uitest, gecistest, offtest, yenikart 361–390,
  claudetest; tur çakışması []). gh-pages güncellendi.
- 15 Aralık 2026 — Gün 27–28 (391–420. kelimeler), 120 yeni kayıt (1561–1680; 112'si ilk denemede; Full erkek kaydı yalnız taşıyıcı
  cümlede tanındı — tek başına "form" yazılıyor; aynı yolla "fool" ve "form" kontrol kayıtları taşıyıcıda kendi adlarıyla çıktı, test
  ayırt edici, kayıt kabul edildi; 1 kalıp takıldı: "Go past the bank." erkek seste "Go pass the bank." duyuldu → "That's all in the
  past.", yayınlanmamış 1628 numarası yeni kalıba verildi; takılan 0, fonem uyuşmayan 0; tıslama şüphelisi 0). record: isim (REkırd) ve
  fiil (riKORD) okunuşu birer kalıpta; ses motoru ikisini de doğru okuyor (fonem dökümü). İkinci okumada 1 düzeltme. Bütün denemeler
  geçti (motortest 325.380 denetim 0 hata, uitest, gecistest, offtest, yenikart 391–420, claudetest; tur çakışması []). gh-pages güncellendi.
- 15 Aralık 2026 — **Gün 29–30 (421–450. kelimeler): 450 kelime tamamlandı.** 120 yeni kayıt (1681–1800; 112'si ilk denemede; Marry
  erkek kaydı tek başına "Mary" yazıldı (aynı okunur), taşıyıcıda "marry"; 1 kayıt takıldı: "Can you change a twenty-dollar bill?" —
  konuşma tanıma "a $20 bill" yazdı, kayıt doğruydu; ses.py variants() artık para simgesinden sonra isim gelirse tekil okunuşu da
  kabul ediyor ("It's $20." yine yalnız "twenty dollars" ile eşleşir; beş örnekle denendi); takılan 0, fonem uyuşmayan 0; tıslama
  şüphelisi 0). İkinci okumada 2 düzeltme. Uygulamadaki "kalanlar sırayla eklenecek" yazıları 450 kelime hazır olunca değişiyor
  (ana ekran alt yazısı, hepsi bitince kutu, son seviyenin bitiş ekranı). Bütün denemeler geçti (motortest 329.043 denetim 0 hata,
  uitest, gecistest, offtest, yenikart 421–450, claudetest; tur çakışması []). gh-pages güncellendi.
  **Kalan iş:** üç bonus bölüm (sayılar 11, haftanın günleri 7, aylar 12 = 30 kelime). build.py henüz bonus kelime üretmiyor
  (yalnız bölüm adlarını yazıyor); motor `bs` alanını destekliyor. Önce build.py'ye bonus içerik + ses numarası desteği gerekir.
  thirteen–eighteen için `'w:<kelime>'` PHON (vurgu -teen'de) gerekecek (nineteen örneği: gun23_24.py).

- 15 Aralık 2026 — **Bonus bölümler eklendi: Sayılar (11), Haftanın günleri (7), Aylar (12) = 30 kelime; uygulamada eksik içerik kalmadı.**
  Mehmet, bağımsız kontrol raporunun ardından "bonus bölümleri de yapıp canlıya alalım" dedi (kontrolde bulunan küçük kusurlarla birlikte).
  - İçerik `kaynak/icerik/bonus.py` (BK sözlüğü; anahtar kelimenin yazımı: Monday, May, zero). build.py bonus kelimeleri ana kelimelerden
    sonra ekliyor (s = 0, g = 0, bs = bölüm; ses numaraları 1801–1920, eskiler değişmedi). May (mayıs) ile may (-ebilir) iki ayrı kart;
    birbirine seçenek olmuyor (kar). **Boşluk seçeneklerinde bonusa özel kural:** yanlış seçenek aynı bölümden başka gün / ay / sayı
    (sayılarda ilk seçenek -teen / -ty eşi); tek doğru cevabı cümlenin altındaki Türkçe belirler — gerekçesi bonus.py'nin başında.
  - Uygulama: ana ekranda "🎁 Bonus bölümler" satırı (Seviyeler'in altındaki bonus bölümüne götürür), Seviyeler'de bonus kelimelerin
    listesi (dokununca kart), bonus bitiş ekranında "Bonus bölümlere dön". Sıradaki seviye yokken (Seviye 30, bonus) bitiş yazısından
    "sonra sıradaki seviyeye geç" çıkarıldı. ninety / nineteen notlarındaki "NAYNdi" karttaki okunuşla aynı yapıldı ("NAYNti").
  - Ses: 120 yeni kayıt (118'i ilk denemede; Fifteen kadın taşıyıcıdan kesilerek, Sixty erkek 0,85 hızda tek başına tanındı; takılan 0,
    fonem uyuşmayan 0, tıslama şüphelisi 0). thirteen–eighteen kelime kayıtlarında ve cümle sonundaki dört kalıpta vurgu -teen'e alındı
    (PHON); Whisper bütün sayıları doğru rakamla yazdı (13 / 30 karışmıyor). ses.py artık "$17.50" ve "$2 million" yazımlarını tanıyor;
    gen.py PHON denetimi ɛ = e, ɹ = r sayıyor. İkinci görüş (ikincigorus.py, Parakeet): 60 kalıbın 60'ı aynı; kelimelerde yalnız tek
    başına sayılar boş dönüyor (olağan), Moonshine yazdıklarını doğru yazdı.
  - **Eski kayıtlarda düzeltilenler (numaralar aynı, ilerleme etkilenmez):** üç programla seçilen yeni yol — 1630 Class (erkek; "glass"
    duyuluyordu), 699 "Hi, how are you?" ve 1151 "Half an hour." (başta patlamalı ses) → `icerik/yol.py`. Baş kırpma (kelimenin önündeki
    40–130 ms'lik fazladan ünlü; "The system", "A sixteen", "Zix" diye duyuluyordu) — 594 six (e), 1614 system (e), 898 suppose (e),
    970 second (e), 814 stop (e), 537 start (k), 741 show (k), 1001 sort (k), 1033 speak (k), 1417 state (k). Aynı ölçümde çıkan ama
    kırpılmış hâli Whisper'dan geçmeyen ya da daha iyi olmayan dört kayıt eskisi gibi bırakıldı: 1834 sixty (e), 1202 such (e), 74 she (e),
    841 sit (k), ayrıca 1658 service (e; kırpılınca Parakeet "servicing" yazdı, eski dosyaya dönüldü).
  - Denemeler: motortest 329.043 denetim 0 hata, uitest, offtest, gecistest (bonus kelimeler "ana kelime" sayısına girmediği için
    karşılaştırma düzeltildi), yenikart 421–450, yeni **bonustest.py** (390 + 360 px: üç bölüm baştan sona, 30 kelime × 7 soru türü,
    yalnız bonus bilinirken boşluk seçenekleri, seviye tekrarı, günlük tekrar), claudetest (bonus sesleri p/g99.mp3 paketinde).
  **Kalan iş yok** (içerik tamam). İleride: gerçek telefonda deneme Mehmet'te (hatırlatma bildirimi dahil).
- 15 Aralık 2026 (akşam) — **60 kelime daha: beş yeni bonus bölüm (12'şer kelime), 450'nin dışında.** Mehmet "sen de en çok faydalı
  olacak 60 kelime daha ekleyip canlıya alabilirsin" dedi; seçim Claude'a bırakıldı. Karar: 450 sayacı ve uygulamanın adı bozulmasın
  diye ana listeye değil bonus bölümlere eklendi. Ölçüt: yurt dışına yeni giden birinin ilk günlerde en çok ihtiyaç duyacağı ve 450'de
  kartı olmayan somut kelimeler (sıklık listesi bunları dışarıda bırakmıştı; çoğu ana kalıplarda zaten geçiyordu).
  **Yolculuk:** passport, visa, ticket, airport, flight, gate, seat, bag, customs, luggage, taxi, bus · **Otel ve şehir:** hotel,
  reservation, key, bathroom, elevator, floor, address, street, station, left, straight, corner · **Yemek:** restaurant, menu, table,
  breakfast, lunch, dinner, food, hungry, bread, chicken, meat, pork · **Sağlık ve acil durum:** hospital, pharmacy, medicine, sick, pain,
  fever, hurt, emergency, ambulance, police, insurance, appointment · **Alışveriş ve para:** store, price, cash, cheap, expensive,
  discount, size, receipt, sale, free, tax, tip. Artık 8 bonus bölüm, 90 bonus kelime; toplam 540 kelime, 2160 ses (22,1 MB).
  - Nasıl eklenir (yeni bonus bölüm tarifi): kelimeler `veri/bonus.json`'a (bolum, bolum_adi, sira), okunuşları
    `python3 kaynak/okunus.py --json <kelime dosyası>` çıktısıyla `veri/okunus.json`'a eklenir; içerik `kaynak/icerik/bonus.py` BK'ya;
    `python3 kaynak/liste_md.py` (LISTE.md). Tur başına 3 kelime: aynı tura yakın anlamlı (kar) iki kelime düşmesin (pain / hurt,
    discount / sale, bag / luggage ayrı turlarda). Yanlış seçenekler aynı bölümden, o kelimeden önce ya da aynı turda tanıtılanlardan.
  - Ses: 240 yeni kayıt (1921–2160; 225'i ilk denemede; takılan 1 kalıp: "The bathroom is down the hall." üç hızda "down the hole"
    duyuldu → "The bathroom is over there.", yayınlanmamış 1984 numarası yeni kalıba verildi; fonem uyuşmayan 0). İkinci görüş
    (Parakeet): 120 kalıbın 120'si aynı; kelimelerde erkek seste dördü farklıydı (Passport "Passboard", Straight "Strayed", Tip "Simple",
    Key boş) → üç programın da doğru yazdığı yol `icerik/yol.py`'ye yazıldı (yol.py artık taşıyıcı cümle sırasını da alıyor), sonuç 120 / 120.
    Tıslama: 1976 "I need to cancel my reservation." (0,25) PHON ile sondaki nokta çıkarıldı → şüpheli 0; tislama.py artık "ɡ" ile biten
    kelimeyi (bag) patlamalı sayıyor. s ile başlayan 7 kelime kaydına baş kırpma kendiliğinden uygulandı.
  - Uygulama: ana ekran satırı "8 bölüm · 90 kelime · günlük hayat, sayılar, günler, aylar"; alt yazıda bölüm adları. build.py cümle
    başındaki büyük harfli bonus seçeneğini tanıyor ("Dinner is ready!" → Lunch). bonustest.py bölüm ve kelime sayısına göre genellendi.
  - Denemeler: motortest 329.043 denetim 0 hata, uitest, offtest, gecistest, bonustest (8 bölüm, 90 kelime × 7 soru türü, 390 + 360 px),
    claudetest (bonus paketi p/g99.mp3, 360 ses). gh-pages, çalışma dalı ve Claude bağlantısı güncellendi.
- **15 Aralık 2026 (gece) — ezber odaklı düzen + 60 kelime ana seviyelere** (Mehmet: "ana seviyelere katılsın… kullanımı çok kolay olsun…
  tam bir ezber odaklı uygulama olsun"; seçimleri: 60 kelime sonda sırayla; dört ezber kuralının dördü; tek büyük düğme + ilk açılış tanıtımı).
  - İçerik: beş bonus bölümün 60 kelimesi `veri/liste.json`'a sıra 451–510, gün 31–34 olarak taşındı (`kaynak/icerik/gun31_34.py`;
    `bonus.py` ve `veri/bonus.json` yine 30 kelime). Kelime içeriği, kalıplar ve **ses numaraları değişmedi** (yeni kayıt yok; 2160 ses).
    Seviye 31 yolculuk, 32 otel-şehir-yemek, 33 yemek-sağlık, 34 acil durum-alışveriş-para. Aynı tura benzer anlamlı / aynı okunuşlu iki
    kelime düşmüyor (bölüm 5'teki denetim `[]`). Sayaç 510; 10 sınav + büyük sınav. build.py: 31+ seviyelerde boşluk seçeneğinin kelimesi
    yazımdan bulunur (bu kelimeler sıklık listesinin biçim tablosunda yok).
  - Motor (motor.js): `NEED = 2` (yanlış kelime aynı derste iki kez doğru yapılana kadar yeniden; ilk yeniden sorma yanlış yapılan türle,
    ikincisi harflerden dizerek; yeni yanlış sayacı baştan başlatır; sınavlarda yok). Turun sonundaki hatırlama tür 33 (harflerden dizme;
    tek harfli I / a seçenekli kalır). Ezber sınavı: turlardan sonra `k: "info"` + her kelimeye bir soru (turda sesi sorulana Türkçeden
    seçenekli 3, okunuşu sorulana "dinle, Türkçesini seç" 8); sahte tur `r = R`. `lvDone`: `r >= R` ve (`d` var ya da `r > R`) — eski
    sürümde biten seviyelerde `d` olduğu için bitmiş kalırlar. `reviewFirst(key)`: bekleyen günlük tekrar sayısı (yeni kelime getiren
    seviye için). Sınavlar artık "ilk n × 50 kelimenin hepsi görülmüş" ise açılır (taşınan kelimeleri bonus bölümde görmüş kişide boş
    sınav açılmasın).
  - Uygulama (app.js): ana ekranda tek `button.main` (tekrar varsa `revbtn` "Devam et · Günlük tekrar", yoksa sıradaki seviye, hepsi
    bittiyse karışık tekrar) + `.menu` (Seviyeler, Karışık tekrar, Bonus bölümler, Sınavlar, Yanlışlarım, Araçlar); ses indirme paneli
    menünün altında. `start()` tekrar beklerken "lv" / "lvb" isteğini günlük tekrara çevirir ve haber verir. Görünüm `intro` (üç ekran;
    `S.cfg.intro`). Seviye sonunda asıl düğme "Sıradaki seviyeye geç". Kapak görseli ve açıklama 510 kelime.
  - Eski kullanıcı: ilerleme aynen kalır; tanıtım çıkmaz; biten seviyeler bitmiş kalır; yarım seviye kaldığı turdan sürer ve sonunda ezber
    sınavı gelir. Taşınan 60 kelimeye bonus bölümde başlamış kişide kelime kayıtları kalır, kelimeler ana sayaçta sayılır, 31–34'te
    baştan itibaren görülmüş turlar bitmiş görünür (gecistest bunu "Yolculuk" bölümüyle dener). Eski `b:yolculuk` … kayıtları durur, kullanılmaz.
  - Denemeler: motortest 567.622 denetim 0 hata (510 kelimelik benzetim; yeni kurallar ve geçiş durumları), uitest, **ezbertest (yeni)**,
    yenikart 451–510 (60 kart, yazarak hatırlama ve ezber sınavı ekranda), bonustest, offtest, gecistest, claudetest. Gerçek telefonda
    ve kulakla denenmedi.
  - Yayın: derleme **kb-f2cdc0c638** — gh-pages `7ca4bf4`, çalışma dalı `40ceab8`, Claude bağlantısı sürüm `1797341769-6dac` (39 dosya:
    paketler g01–g34 + g99). Canlı adreste doğrulandı: index.html / sw.js / manifest / kapak depodakiyle aynı; 31–34. seviyelerden 49 ses
    örneği aynı; gerçek Chrome ile yeni kullanıcı (tanıtım → Seviye 1 → ezber sınavı), Seviye 31 baştan sona, önceki sürümden geçiş
    (ilk açılış eski, ikinci açılış yeni, ilerleme aynen), 2160 / 2160 ses indirme ve uçak modu. Bu canlı denetim aracı depoda değil
    (sohbetin çalışma klasöründeydi); gerekirse ezbertest.py + gecistest.py + offtest.py aynı şeyleri yerelde dener.
- **16 Aralık 2026 — 30 kelime daha (Seviye 35–36; 540 kelime) + ezber odağı incelemesi** (Mehmet: "en çok kullanılan, insanlara en çok
  lazım olacak 30 kelime daha ekle… uygulama tamamen kelime ezberleme odaklı olacak şekilde tespit ettiğin tüm eksiklikleri sormadan hallet,
  canlıya al"). Seçim ve kararlar Claude'da; ayrıntı PLAN.md 6.12, KAYNAK.md 8b.
  - Kelimeler (sıra 511–540): excuse, welcome, enjoy, repeat, slowly, spell, yesterday, afternoon, evening, weekend, hot, cold, husband, son,
    daughter · sister, city, near, bank, apartment, bill, rent, date, fill, coffee, tea, tired, password, careful, safe. 15'i uygulamanın
    kendi sıklık sıralamasında 450'nin ardından gelenlerden, 15'i SUBTLEX-US'ta sık geçen ve her gün lazım olanlardan
    (`kaynak/icerik/gun35_36.py` başı). İkinci okumada 2 düzeltme (yanlış seçenek doğru cümle veriyordu: "You're sorry.", "I really enjoy the food.").
  - Ses: 120 yeni kayıt (2161–2280; 111'i ilk denemede, 7'si taşıyıcı cümleden kesilerek, 4'üne baş kırpma; takılan 0, fonem uyuşmayan 0).
    1 kayıt (2205 Cold, kadın) Whisper'da yalnız taşıyıcı cümlede tanındı; ikinci program (Parakeet) tek başına doğru yazdı. PHON: `'w:excuse'`
    (fiil okunuşu, z ile) ve `'w:husband'` (ses motoru s ile okuyor; doğrusu z — okunus.py ELLE: "HAZbınd") + dört kalıp. Tıslama: 1 şüpheli
    (2195 "Good evening, everyone.", 0,60) → sondaki nokta çıkarıldı → şüpheli 0. İkinci görüş: 60 kalıbın 60'ı aynı; kelimelerde yalnız
    Fill → "Phil" (eş sesli, olağan).
  - Ezber odağında bulunan eksikler ve yapılanlar (motor.js TYPES / answer / exams, app.js): (1) günlük tekrar, karışık tekrar ve Yanlışlarım
    artık kelimeyi akıldan çağırtıyor: 33 harflerden diz ↔ 8 duy, Türkçesini seç ↔ 4 boşluk (eskiden bir kelime seviyeden sonra İngilizcesini
    hiç kurmadan, 2 / 4 / 5 türleriyle "ezberlendi" olabiliyordu); eksik şartlar da 33 / 8 ile tamamlanıyor; (2) bu derslerde yanlış kelime
    önce yanlış yapılan türle, sonra harflerden dizerek yeniden soruluyor; (3) harflerden dizmede "Hatırlamadım, cevabı göster" düğmesi;
    (4) ders kartında "Dinle, sonra yüksek sesle 3 kez söyle" satırı; (5) 11. sınav (501–540) ve 540 kelime rozeti; tekrar süresi tahmini
    soru başına 10 saniye. Mehmet'in 15 Aralık'ta seçmedikleri (kendiliğinden geçme, yazıları azaltma) yine yapılmadı.
  - Denemeler (hepsi son derlemede): motortest 533.705 denetim 0 hata (540 kelimelik benzetim; yeni bölüm: tekrar türleri, yeniden sorma,
    11. sınav, rozet, 510'u bitirmiş eski kullanıcı), uitest, ezbertest (H bölümü eklendi), yenikart 511–540 (30 kart, 30 boşluk sorusu),
    bonustest, offtest, gecistest (yayındaki 510 sürümü → 540: ilerleme aynen, sıradaki seviye doğru), claudetest. Ekran görüntülerine
    bakıldı (yeni kartlar, Hatırlamadım, Sınavlar, kapak). **Gerçek telefonda ve kulakla denenmedi.**
  - Yayın: derleme **kb-d0b9ee83fd** — gh-pages `d902447` (index.html, sw.js, manifest, kapak, h/, 120 yeni ses; eski sesler değişmedi),
    Claude bağlantısı sürüm `1797415863-c6e3` (41 dosya; index.html, manifest, p/g35, p/g36 yüklendi, öteki paketlerin sha256'sı aynıydı).
    Canlı adreste doğrulandı: sw.js sürümü kb-d0b9ee83fd, sayfa açıklaması "540 İngilizce kelime", a/2280.mp3 açılıyor (a/2281.mp3 yok → kıyas).
    Not: WhatsApp bağlantı önizlemesini (kapak görseli "510 kelime") bir süre önbellekten gösterebilir; kendiliğinden yenilenir.
  **Kalan iş yok.** Sıradaki fikirler (istenirse): Play Store paketi (15 Aralık'ta soruldu), seviye tekrarında da harflerden dizme.
- **24 Aralık 2026 — Oyun: Bavi ve Unutkan** (Mehmet: "uygulamayı eğlenceli, ezberletici bir oyun hâline getirmek istiyorum"). Ayrı oyun, ayrı adres: gh-pages `oyun/`, kaynak ve kurallar `oyun/OYUN.md`.
  620 kelime, 62 ada. Kelime Bavulu'nun hiçbir dosyası değişmedi; iki uygulamanın çevrimdışı dosyaları yan yana denendi (`oyun/kaynak/d9.py`).
  Aynı gün 700 kelimeye çıktı (Mehmet: "bir tık daha eğlenceli, ezber kısmına bir tık daha odaklan"): 20. adadan sonra 8 resimli ada (80 kelime), Perde, Bavulumu topladım, günün görevleri, altın ada, Bavi'ye dokununca soru.
  Yayın: gh-pages `0f5158c`, derleme bavi-309334765d. Eski kayıtlar ve yedek kodları kendiliğinden taşınır. Botlarla denendi; gerçek telefonda ve kulakla denenmedi.
- **24 Aralık 2026 — Android uygulaması:** Mehmet "mobil uygulamaya çevirebilir misin" dedi; Bavi ve Unutkan 1.0 paketi üretildi. Kaynak ve kurallar `oyun/mobil/MOBIL.md`. İmza anahtarı depoda değil, Mehmet'te.
  Aynı gün dinleme eklendi: oyuncunun söylediği kelimeyi cihaz içindeki küçük model değerlendirir (`oyun/OYUN.md` "Dinleme"). Yayın derlemesi bavi-1877df2060, Android paketi 1.1.
