#!/usr/bin/env python3
"""Kelime Bavulu derlemesi (Aşama 2, 11 Aralık 2026).

Girdi:  veri/liste.json, veri/okunus.json, veri/bonus.json, kaynak/icerik/*.py (içerik; bonus bölümler icerik/bonus.py), kaynak/motor.js,
        kaynak/app.js, kaynak/style.css
Çıktı:  index.html, sw.js, manifest.json, h/<saat>.ics (depo kökü) · kaynak/clips.json (gen.py için) · kaynak/audiomap.json (kalıcı ses numaraları)
Kullanım: python3 kaynak/build.py            (doğrular ve derler)

Ses numaraları kalıcıdır: audiomap.json'da "w:<kelime>:f|m" (kelime, kadın / erkek sesi) ve "k:<kalıbın tam metni>" anahtarları vardır;
var olan numara asla değişmez, yeni kayıt sondan numara alır. Kalıp metni değişirse yeni numara alır (eski kaydın numarası boşta kalır).

Bonus bölümler (15 Aralık 2026): icerik/bonus.py'deki BK sözlüğü, veri/bonus.json sırasıyla, ana kelimelerden SONRA eklenir (s = 0, g = 0,
bs = bölüm kimliği). Anahtar kelimenin yazımıdır ve büyük / küçük harf ayrılır: May (mayıs) ile may (-ebilir) iki ayrı karttır.
Bonus kartlarının boşluk seçenekleri önce bonus biçimlerinde (harfi harfine), sonra ana listede aranır; ana kartların araması değişmedi.
"""
import sys, os, re, json, glob, hashlib, importlib.util, html
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
ERKEK = 'am_michael'      # erkek ses (Aşama 2'de konuşma tanıma denemesiyle seçildi; PLAN.md bölüm 5)
SITE = 'https://ahmet571-es.github.io/kelime-bavulu/'
TITLE = 'Kelime Bavulu'
DESC = 'Konuşmada en çok lazım olan 510 İngilizce kelime — sesli, Türkçe okunuşlu, ezberletene kadar tekrarla. Ücretsiz, internetsiz de çalışır.'
SEARCH = ('Kelime Bavulu, İngilizce konuşmada en sık kullanılan kelimeleri sesli kartlar ve kısa sorularla ezberleten bir telefon uygulaması. '
          'Her gün yeni kelimeler ve aralıklı tekrar; Türkçe harflerle okunuş, dinleme, boşluk doldurma ve harflerden dizme soruları. '
          'Turuncu bavul simgeli, sayaçlı ve puanlı bir kelime kartı (flashcard) uygulaması.')
WARN_ORDER = ['θ', 'ð', 'w', 'æ', 'r', 'ŋ', 't']      # bir kartta en çok iki uyarı; önem sırası (PLAN 4.1)

REM_TITLE = 'Kelime Bavulu: bugünkü tekrar'
REM_HOURS = range(6, 24)      # hatırlatma saatleri (06:00 … 23:00); app.js'teki REMH ile aynı olmalı

def die(msg): print('HATA:', msg); sys.exit(1)

def fold(line, n=73):
    """iCalendar satırı en çok 75 bayt olur; uzun satır, harf ortasından bölünmeden, CRLF + boşlukla katlanır (RFC 5545 3.1)."""
    out = []; cur = ''
    for ch in line:
        if len((cur + ch).encode()) > n: out.append(cur); cur = ' ' + ch
        else: cur += ch
    return '\r\n'.join(out + [cur])

def reminders():
    """Günlük hatırlatma (14 Aralık 2026): uygulama bildirim gönderemez (sunucu yok, veri toplanmaz). Bunun yerine telefonun kendi takvimine
    her gün yinelenen bir etkinlik eklenir; bildirimi takvim gönderir. iPhone'da Safari gerçek bir .ics adresini doğrudan "Takvime ekle"
    ekranıyla açar (blob / data adresi güvenilir değil), bu yüzden her saat için hazır bir dosya üretilir: h/06.ics … h/23.ics.
    Saat "yüzen" yerel saattir (saat dilimi yok): telefon nerede olursa olsun o yerin saatiyle çalar. Kimlik (UID) hep aynıdır; başka
    saatle yeniden eklenince çoğu takvim eskisinin yerine yazar."""
    import datetime
    os.makedirs(ROOT + '/h', exist_ok=True)
    day = datetime.date.today().strftime('%Y%m%d')
    for h in REM_HOURS:
        lines = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Kelime Bavulu//Hatirlatma//TR', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH', 'BEGIN:VEVENT',
                 'UID:gunluk-tekrar@kelime-bavulu', 'DTSTAMP:%sT000000Z' % day, 'DTSTART:%sT%02d0000' % (day, h), 'DURATION:PT10M', 'RRULE:FREQ=DAILY',
                 'SUMMARY:' + REM_TITLE, 'DESCRIPTION:Bugünkü kelime tekrarını yap; birkaç dakika yeter.\\n' + SITE, 'URL:' + SITE,
                 'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:' + REM_TITLE, 'TRIGGER:PT0M', 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR']
        open(ROOT + '/h/%02d.ics' % h, 'w', newline='').write('\r\n'.join(fold(l) for l in lines) + '\r\n')

LISTE = json.load(open(ROOT + '/veri/liste.json'))
OKU = {o['kelime']: o for o in json.load(open(ROOT + '/veri/okunus.json'))}
BONUS = json.load(open(ROOT + '/veri/bonus.json'))
BYW = {x['yazim']: x for x in LISTE}

def load_content():
    K, SIRA, PHON, BK, YOL = {}, {}, {}, {}, {}
    for p in sorted(glob.glob(HERE + '/icerik/*.py')):
        spec = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        for w in m.K:
            if w in K: die('kelime iki içerik dosyasında: ' + w)
        for w in getattr(m, 'BK', {}):
            if w in BK or w in K: die('bonus kelime iki kez: ' + w)
        K.update(m.K); SIRA.update(m.SIRA); PHON.update(getattr(m, 'PHON', {})); BK.update(getattr(m, 'BK', {})); YOL.update(getattr(m, 'YOL', {}))
    return K, SIRA, PHON, BK, YOL

def oku(w): return OKU.get(w) or OKU.get(w.lower())
def md(s): return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', html.escape(s))

def main():
    K, SIRA, PHON, BK, YOL = load_content()
    # ---- doğrulama ----
    days = sorted(SIRA)
    if days != list(range(1, len(days) + 1)): die('günler 1\'den başlayıp kesintisiz olmalı: %s' % days)
    order = []
    for g in days:
        want = sorted(x['yazim'] for x in LISTE if x['gun'] == g)
        if sorted(SIRA[g]) != want: die('Gün %d tanıtım sırası listedeki kelimelerle aynı değil: fazla %s eksik %s' % (g, set(SIRA[g]) - set(want), set(want) - set(SIRA[g])))
        order += SIRA[g]
    if set(order) != set(K): die('SIRA ile K aynı kelimeleri içermeli: %s' % (set(order) ^ set(K)))
    # bonus kelimeler: bölüm ve sıra veri/bonus.json'daki gibi; içerik yazılmamışsa (BK boş) bölümler "yakında" kalır
    border = [b['yazim'] for b in BONUS] if BK else []
    BSEC = {b['yazim']: b['bolum'] for b in BONUS}
    if BK and set(border) != set(BK): die('bonus içeriği bonus.json ile aynı kelimeleri içermeli: %s' % (set(border) ^ set(BK)))
    if set(BK) & set(K): die('bonus kelime ana içerikte de var: %s' % (set(BK) & set(K)))
    ALLK = dict(K); ALLK.update(BK)
    forms = {}      # biçim → kelime (boşluk seçeneklerinin hangi kelimeye ait olduğu)
    for x in LISTE:
        forms.setdefault(x['yazim'].lower(), x['yazim'])
    for w, c in K.items():
        for f in c.get('bic', '').split(): forms[f.lower()] = w
    for x in LISTE:
        for f in x['bicimler']: forms.setdefault(f.lower(), x['yazim'])
    BF = {}         # bonus biçimi (harfi harfine: Mondays, fourteenth, May) → bonus kelime
    for w in border:
        BF[w] = w
        for f in BK[w].get('bic', '').split():
            if f in BF: die('bonus biçimi iki kelimede: ' + f)
            BF[f] = w
    OWN = {w: set([w.lower()] + [f.lower() for f in c.get('bic', '').split()]) for w, c in K.items()}
    YAZ = {x['yazim'].lower(): x['yazim'] for x in LISTE}
    def lemma(tok, w):      # seçeneğin / boşluğun ait olduğu kelime; bonus kartında önce bonus biçimleri
        # (cümle başındaki büyük harfli seçenek küçük harfli bonus biçimiyle de eşleşir; May önce harfi harfine aranır)
        if w in BK: return BF.get(tok) or BF.get(tok[:1].lower() + tok[1:]) or forms.get(tok.lower())
        # ana kart: kelimenin kendi biçimi önce o karta sayılır (left hem ayrı bir kart — sol — hem leave'in geçmişi; 15 Aralık 2026)
        if tok.lower() in OWN[w]: return w
        # Seviye 31+ kartlarında seçenek önce kelimenin kendisi olarak aranır (corner kartındaki "left" seçeneği sol demektir, leave'in
        # geçmişi değil); Gün 1–30 kartlarının araması değişmedi (o kartların verisi aynı kalsın).
        if BYW[w]['gun'] >= 31 and tok.lower() in YAZ: return YAZ[tok.lower()]
        return forms.get(tok.lower())
    trs = {}
    for w in order + border:
        c = ALLK[w]
        if not c.get('tr'): die('Türkçe anlam yok: ' + w)
        if c['tr'].count('/') > 1: die('en çok iki anlam: ' + w)
        if c['tr'] in trs: die('aynı Türkçe anlam iki kelimede: %s, %s' % (w, trs[c['tr']]))
        trs[c['tr']] = w
        if not 1 <= len(c['kal']) <= 2: die('1–2 kalıp olmalı: ' + w)
        if not oku(w): die('okunus.json\'da yok: ' + w)
        for e, t, alt in c['kal']:
            n = e.count('[')
            if n > 1 or e.count(']') != n: die('kalıpta en çok bir boşluk: ' + e)
            words = len(re.findall(r"[A-Za-z']+", e.replace('[', '').replace(']', '')))
            if not 2 <= words <= 7: die('kalıp 2–7 kelime olmalı: ' + e)
            if n:
                bl = re.search(r'\[([^\]]+)\]', e).group(1)
                lem = lemma(bl, w)
                if lem != w: die('boşluktaki biçim (%s) kartın kelimesine (%s) ait değil: %s' % (bl, w, e))
                if len(alt) < 2: die('boşluk için en az iki yanlış seçenek: ' + e)
                for a in alt:
                    if a == bl: die('yanlış seçenek doğru cevapla aynı: ' + e)
                    if not lemma(a, w): die('yanlış seçenek listede yok (%s): %s' % (a, e))
                    if lemma(a, w) == 'may' and w in BK: die('bonus kartında küçük harfli may seçenek olmaz: ' + e)
                    if 'I' not in (a, bl) and bl[0].isupper() != a[0].isupper(): die('seçeneğin büyük/küçük harfi boşlukla uyuşmuyor (%s): %s' % (a, e))
            if not t.strip(): die('kalıbın Türkçesi yok: ' + e)
    KAR = {w: set() for w in order + border}      # Türkçesi çok yakın kelimeler (iki yönlü): "Türkçesi / İngilizcesi hangisi?" sorularında birbirine seçenek olmaz
    for w in order + border:
        for z in ALLK[w].get('kar', []):
            if z not in ALLK or z == w: die('kar alanındaki kelime içerikte yok: %s → %s' % (w, z))
            KAR[w].add(z); KAR[z].add(w)
    texts = [e.replace('[', '').replace(']', '') for w in order + border for e, t, a in ALLK[w]['kal']]
    if len(texts) != len(set(texts)): die('aynı kalıp iki kez: %s' % [x for x in texts if texts.count(x) > 1])
    for k in PHON:
        if k.startswith('w:'):      # kelimenin kendi kaydı (kadın + erkek), ör. 'w:use' (Gün 7–8'de eklendi)
            if k[2:] not in ALLK: die('PHON kelime anahtarı içerikte yok: ' + k)
        elif k not in texts: die('PHON anahtarı hiçbir kalıpla eşleşmiyor: ' + k)

    # ---- ses numaraları ----
    amp = HERE + '/audiomap.json'
    AM = json.load(open(amp)) if os.path.exists(amp) else {}
    nxt = max(AM.values(), default=0) + 1
    def num(key):
        nonlocal nxt
        if key not in AM: AM[key] = nxt; nxt += 1
        return AM[key]
    clips = {}
    W = []; ki = 0
    for w in order + border:      # bonus kelimeler sonda: numaraları ana kelimelerden sonra gelir
        c = ALLK[w]; o = oku(w); x = BYW[w] if w in K else {'sira': 0, 'gun': 0}
        af = num('w:%s:f' % w); am = num('w:%s:m' % w)
        say = w if w == 'I' else w[0].upper() + w[1:]
        wp = PHON.get('w:' + w, [])
        clips[str(af)] = {'text': say + '.', 'voice': 'f', 'kind': 'w', 'word': w, 'phon': wp}
        clips[str(am)] = {'text': say + '.', 'voice': 'm', 'kind': 'w', 'word': w, 'phon': wp}
        ks = []
        for e, t, alt in c['kal']:
            full = e.replace('[', '').replace(']', '')
            a = num('k:' + full)
            clips[str(a)] = {'text': full, 'voice': 'f' if ki % 2 == 0 else 'm', 'kind': 'k', 'word': w, 'phon': PHON.get(full, [])}
            ki += 1
            m = re.search(r'\[([^\]]+)\]', e)
            if m: ks.append({'e': full, 'pre': e[:m.start()], 'bl': m.group(1), 'post': e[m.end():], 't': t, 'alt': alt, 'altl': [lemma(z, w) for z in alt], 'a': a})
            else: ks.append({'e': full, 'pre': '', 'bl': '', 'post': '', 't': t, 'alt': [], 'altl': [], 'a': a})
        us = sorted(o.get('uyari_metin', []), key=lambda u: WARN_ORDER.index(u['kod']) if u['kod'] in WARN_ORDER else 99)[:2]
        ipa = o['ipa']
        if o.get('ipa_zayif') and o.get('ipa_guclu'): ipa = '%s (tek başına) · %s (cümlede)' % (o['ipa_guclu'], o['ipa_zayif'])
        W.append({'w': w, 's': x['sira'], 'g': x['gun'], 'tr': c['tr'], 'ac': c.get('ac', ''), 'cek': c.get('cek', ''),
                  'o': o['tr'], 'oh': md(o['tr_md']), 'z': o.get('zayif') if o.get('zayif') and o.get('guclu') else '',
                  'ipa': ipa, 'u': [{'s': u['ses'], 'e': u['etiket'], 'i': u['ipucu']} for u in us], 'k': ks, 'af': af, 'am': am})
        if w in BK: W[-1]['bs'] = BSEC[w]
        if KAR[w]: W[-1]['x'] = sorted(KAR[w])
    for key, yol in YOL.items():      # belirli kayıtlar için önce denenecek üretim yolu (icerik/yol.py)
        if key not in AM: die('YOL anahtarı hiçbir kayıtla eşleşmiyor: ' + key)
        clips[str(AM[key])]['yol'] = list(yol)
    json.dump(AM, open(amp, 'w'), ensure_ascii=False, indent=0)
    json.dump({'male': ERKEK, 'clips': clips}, open(HERE + '/clips.json', 'w'), ensure_ascii=False, indent=0)

    secs = []
    for b in BONUS:
        if not any(s['id'] == b['bolum'] for s in secs): secs.append({'id': b['bolum'], 'ad': b['bolum_adi'], 'n': 0})
        next(s for s in secs if s['id'] == b['bolum'])['n'] += 1
    D = {'W': W, 'B': secs, 'N': len(LISTE), 'ALL': [[x['yazim'], x['gun']] for x in LISTE]}

    # ---- sayfa ----
    nums = sorted({n for x in W for n in [x['af'], x['am']] + [k['a'] for k in x['k']]})
    have = [ROOT + '/a/%d.mp3' % n for n in nums if os.path.exists(ROOT + '/a/%d.mp3' % n)]
    amb = round(sum(os.path.getsize(p) for p in have) / 1e6, 1) if len(have) == len(nums) else 0
    if len(have) < len(nums): print('uyarı: %d sesin %d tanesi a/ altında yok (gen.py çalıştırılmalı)' % (len(nums), len(nums) - len(have)))
    data = json.dumps(D, ensure_ascii=False, separators=(',', ':'))
    build = hashlib.sha256((data + open(HERE + '/app.js').read() + open(HERE + '/motor.js').read() + open(HERE + '/style.css').read()).encode()).hexdigest()[:8]
    js = 'const D = ' + data + ';\nconst AMB = ' + json.dumps(amb) + ';\nconst BUILD = "' + build + '";\n' + open(HERE + '/motor.js').read() + '\n' + open(HERE + '/app.js').read()
    js = js.replace('</script', '<\\/script')
    og = ('<meta property="og:type" content="website">\n<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n'
          '<meta property="og:url" content="%s">\n<meta property="og:image" content="%skapak.jpg">\n<meta property="og:image:width" content="1200">\n'
          '<meta property="og:image:height" content="630">\n<meta property="og:locale" content="tr_TR">\n<meta name="twitter:card" content="summary_large_image">\n') % (TITLE, html.escape(DESC), SITE, SITE)
    page = ('<!DOCTYPE html>\n<html lang="tr">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s</title>\n<meta name="claude:search" content="%s">\n<meta name="description" content="%s">\n<meta name="theme-color" content="#1f3a5f">\n<link rel="manifest" href="manifest.json">\n'
            '<link rel="icon" href="icon-192.png">\n<link rel="apple-touch-icon" href="apple-touch-icon.png">\n<meta name="apple-mobile-web-app-capable" content="yes">\n'
            '<meta name="apple-mobile-web-app-title" content="Kelime Bavulu">\n%s<style>\n%s</style>\n</head>\n<body>\n<div id="app"><p style="padding:20px">Yükleniyor…</p></div>\n'
            '<noscript><p style="padding:20px">Kelime Bavulu için tarayıcıda JavaScript açık olmalı.</p></noscript>\n<script>\n%s\n</script>\n</body>\n</html>\n') % (
            TITLE, html.escape(SEARCH), html.escape(DESC), og, open(HERE + '/style.css').read(), js)
    open(ROOT + '/index.html', 'w').write(page)
    h = hashlib.sha256(page.encode()).hexdigest()[:10]
    sw = open(HERE + '/sw.js').read()
    sw = re.sub(r'^const V = "kb-[0-9a-f]*";', 'const V = "kb-%s";' % h, sw, count=1, flags=re.M)
    open(ROOT + '/sw.js', 'w').write(sw)
    reminders()
    json.dump({'name': 'Kelime Bavulu', 'short_name': 'Kelime Bavulu', 'description': DESC, 'lang': 'tr', 'start_url': './', 'scope': './', 'display': 'standalone',
               'background_color': '#f5efe4', 'theme_color': '#1f3a5f',
               'icons': [{'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any maskable'},
                         {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any maskable'}]},
              open(ROOT + '/manifest.json', 'w'), ensure_ascii=False)
    print('derlendi: %d kelime + %d bonus, %d kalıp, %d ses (%d var, %.1f MB), sayfa %d KB, sürüm kb-%s'
          % (len(order), len(border), sum(len(x['k']) for x in W), len(nums), len(have), amb, len(page) // 1024, h))

if __name__ == '__main__':
    main()
