#!/usr/bin/env python3
"""Kelime Bavulu — 450 kelimelik listeyi çıkarır (Aşama 1).

Kaynaklar (ham/ klasörüne konur; depoya ham hâlleri girmez):
  ham/NGSL-Spoken_12_stats.csv                    NGSL-Spoken 1.2 (Browne & Culligan), sıklık sırası
  ham/NGSL-Spoken_12_lemmatized_for_research.csv  NGSL-Spoken 1.2, her kökün çekimli biçimleri
  ham/subtlexus2.zip  (ya da içindeki .txt)        SUBTLEX-US (Brysbaert & New 2009), 74.286 biçim, sayımlar

Yöntem (PLAN.md bölüm 3.2):
  1. Adaylar = NGSL-Spoken kökleri. Eleme: özel isimler, duraksama sesleri, küfür, harfler (ELE tablosu).
     İngiliz yazımı Amerikan yazımına çevrilir (mum -> mom); aynı köke düşenler birleşir (tekrarlar).
  2. SUBTLEX-US biçim sayımları NGSL'nin biçim listesiyle köke toplanır (go = go+goes+going+went+gone).
     İki köke ait biçim (left: leave / left) sayımı o kökler arasında eşit bölünür ve raporda listelenir.
     Kesme işaretli parçalar ve konuşma kısaltmaları KISALTMA / PARCA tablolarına göre dağıtılır.
  3. NGSL sırası (adaylar arasında yeniden 1..N) ve SUBTLEX sırası (köke toplanmış sayıma göre).
  4. Ortak puan = (NGSL sırası + SUBTLEX sırası) / 2; eşitlikte NGSL sırası önce. İlk 450 seçilir.
  5. 30 gün: Gün 1 = 1–15. sıralar … Gün 30 = 436–450.
Çıktılar: ../veri/liste.json, ../veri/elenenler.json, ../veri/liste_rapor.md (elle denetim için: sınırdakiler,
iki kaynakta çok farklı sıradakiler, paylaşılan biçimler, sütun algılama bilgisi).

Kullanım: python3 liste.py [ham_klasörü] [--sayi 450] [--gun 30]
Sınama:  python3 liste.py --test   (uydurma küçük kaynak dosyalarıyla uçtan uca deneme; gerçek liste değildir)
"""
import csv, io, json, os, re, sys, zipfile, collections

KOK = os.path.dirname(os.path.abspath(__file__))
VERI = os.path.join(KOK, '..', 'veri')

# ---------------------------------------------------------------------------------------------------------
# Eleme kuralları (her biri raporda gerekçesiyle listelenir)
# ---------------------------------------------------------------------------------------------------------
DOLGU = set('um uh er erm mm mmm mhm hmm hm uh-huh uhuh huh-uh ah-ha aha hmmm ehm eh'.split())      # duraksama / dolgu sesi
KUFUR = set('fuck fucking fucked fucker shit shitty damn damned goddamn bitch bastard ass asshole crap piss pissed '
            'dick bloody hell bugger bollocks arse wanker sod'.split())                                    # küfür ve kaba söz
HARF = set('b c d e f g h j k l m n o p q r s t u v w x y z'.split())                                  # tek harf (a ve i kelimedir)
OZEL_IZIN = set('english monday tuesday wednesday thursday friday saturday sunday january february march april may june '
                'july august september october november december christmas'.split())   # büyük harfle yazılır ama günlük kelime
# İngiliz yazımı -> Amerikan yazımı (Mehmet Amerikan aksanını seçti)
AMERIKAN = dict(x.split('>') for x in '''mum>mom mummy>mommy colour>color favourite>favorite neighbour>neighbor centre>center
 theatre>theater metre>meter realise>realize organise>organize apologise>apologize recognise>recognize practise>practice
 programme>program travelling>traveling cheque>check grey>gray tyre>tire jewellery>jewelry pyjamas>pajamas
 catalogue>catalog analyse>analyze cosy>cozy towards>toward learnt>learned licence>license defence>defense
 humour>humor behaviour>behavior labour>labor honour>honor flavour>flavor harbour>harbor storey>story
 aeroplane>airplane maths>math'''.split())
ESANLAM = {'ok': 'okay', 'o.k.': 'okay', 'o.k': 'okay', 'telly': 'tv', 'mom': 'mom'}       # aynı kelimenin başka yazımı

# ---------------------------------------------------------------------------------------------------------
# SUBTLEX'te konuşma kısaltmaları ve kesme işaretinden bölünmüş parçalar
# ---------------------------------------------------------------------------------------------------------
KISALTMA = {  # tek simge olarak geçen konuşma biçimi -> kök(ler); sayım her köke ayrı ayrı eklenir
    'gonna': ['go'], 'wanna': ['want'], 'gotta': ['get'], 'gimme': ['give'], 'lemme': ['let'], 'kinda': ['kind'],
    'sorta': ['sort'], 'outta': ['out'], 'dunno': ['know'], 'ya': ['you'], "y'all": ['you'], 'yall': ['you'],
    "don't": ['do', 'not'], "doesn't": ['do', 'not'], "didn't": ['do', 'not'], "isn't": ['be', 'not'], "aren't": ['be', 'not'],
    "wasn't": ['be', 'not'], "weren't": ['be', 'not'], "haven't": ['have', 'not'], "hasn't": ['have', 'not'],
    "hadn't": ['have', 'not'], "can't": ['can', 'not'], "couldn't": ['could', 'not'], "won't": ['will', 'not'],
    "wouldn't": ['would', 'not'], "shouldn't": ['should', 'not'], "mustn't": ['must', 'not'], "ain't": ['be', 'not'],
    "i'm": ['i', 'be'], "you're": ['you', 'be'], "we're": ['we', 'be'], "they're": ['they', 'be'], "it's": ['it', 'be'],
    "that's": ['that', 'be'], "what's": ['what', 'be'], "there's": ['there', 'be'], "he's": ['he', 'be'], "she's": ['she', 'be'],
    "let's": ['let', 'we'], "i'll": ['i', 'will'], "you'll": ['you', 'will'], "we'll": ['we', 'will'], "it'll": ['it', 'will'],
    "they'll": ['they', 'will'], "i've": ['i', 'have'], "you've": ['you', 'have'], "we've": ['we', 'have'],
    "they've": ['they', 'have'], "i'd": ['i', 'would'], "you'd": ['you', 'would'], "we'd": ['we', 'would'],
}
PARCA = {  # kesme işaretinden bölünerek sayılmış parçalar (SUBTLEX böyle saymışsa) -> [(kök, pay)]
    't': [('not', 1)], 'don': [('do', 1)], 'didn': [('do', 1)], 'doesn': [('do', 1)], 'isn': [('be', 1)], 'aren': [('be', 1)],
    'wasn': [('be', 1)], 'weren': [('be', 1)], 'haven': [('have', 1)], 'hasn': [('have', 1)], 'hadn': [('have', 1)],
    'couldn': [('could', 1)], 'wouldn': [('would', 1)], 'shouldn': [('should', 1)], 'mustn': [('must', 1)], 'ain': [('be', 1)],
    'm': [('be', 1)], 're': [('be', 1)], 'll': [('will', 1)], 've': [('have', 1)],
    'd': [('would', .5), ('have', .5)],        # 'd = would ya da had: yarı yarıya
    # 's (is / has / iyelik / let's) ayrıştırılamaz: hiçbir köke sayılmaz; be ve have zaten en üst sıralarda
}

# ---------------------------------------------------------------------------------------------------------
# Okuma yardımcıları
# ---------------------------------------------------------------------------------------------------------
def _read_text(path):
    raw = open(path, 'rb').read()
    for enc in ('utf-8-sig', 'cp1252', 'latin-1'):
        try: return raw.decode(enc)
        except UnicodeDecodeError: pass
def _rows(path):
    t = _read_text(path)
    try: dialect = csv.Sniffer().sniff(t[:5000], delimiters=',;\t')
    except csv.Error: dialect = csv.excel
    return [[c.strip() for c in r] for r in csv.reader(io.StringIO(t), dialect) if any(c.strip() for c in r)]

def _norm(w):
    w = w.strip().lower().replace('’', "'").replace('‘', "'")
    return w

def _isnum(x):
    try: float(x.replace(',', '')); return True
    except ValueError: return False

def oku_ngsl_stats(path, bilgi):
    rows = _rows(path)
    head = [h.lower() for h in rows[0]]
    has_head = not any(_isnum(h) for h in rows[0][1:2]) and any(re.search('word|lemma|headword|rank|freq', h) for h in head)
    data = rows[1:] if has_head else rows
    def col(*pats):
        for p in pats:
            for i, h in enumerate(head):
                if has_head and re.search(p, h): return i
        return None
    ci_word = col('lemma', 'headword', 'word') if has_head else 0
    if ci_word is None: ci_word = 0
    ci_rank = col(r'\brank')
    ci_freq = col('sfi', 'adjusted', 'freq', 'u ?value', r'\bu\b', 'count')
    bilgi.append('NGSL stats: %d satır; sütunlar: %s; kelime=%s, sıra=%s, sıklık=%s' % (
        len(data), rows[0] if has_head else '(başlık yok)', ci_word, ci_rank, ci_freq))
    out = []
    for n, r in enumerate(data):
        w = _norm(r[ci_word])
        if not w: continue
        rank = float(r[ci_rank]) if ci_rank is not None and ci_rank < len(r) and _isnum(r[ci_rank]) else None
        freq = float(r[ci_freq].replace(',', '')) if ci_freq is not None and ci_freq < len(r) and _isnum(r[ci_freq]) else None
        ham_w = r[ci_word].strip()
        out.append(dict(kelime=w, kaynak_sira=rank, siklik=freq, satir=n + 1, buyuk=ham_w[:1].isupper() and ham_w != 'I'))
    if all(o['kaynak_sira'] is not None for o in out):
        out.sort(key=lambda o: o['kaynak_sira']); bilgi.append('NGSL sırası: dosyadaki sıra sütunundan')
    elif all(o['siklik'] is not None for o in out):
        out.sort(key=lambda o: (-o['siklik'], o['satir'])); bilgi.append('NGSL sırası: sıklık sütununa göre (büyükten küçüğe)')
    else:
        bilgi.append('UYARI: NGSL dosyasında sıra/sıklık sütunu bulunamadı; dosyadaki satır sırası kullanıldı')
    return out

def oku_ngsl_bicim(path, bilgi):
    """Biçim listesi: ya 'kök, biçim1, biçim2, …' satırları ya da 'kök, biçim' çiftleri."""
    rows = _rows(path)
    head = [h.lower() for h in rows[0]]
    has_head = any(re.search('lemma|headword|word|form', h) for h in head) and len(rows) > 1
    data = rows[1:] if has_head else rows
    formlar = collections.defaultdict(set)
    for r in data:
        cells = [_norm(c) for c in r if c.strip()]
        if not cells: continue
        kok = cells[0]
        for c in cells:
            for parca in re.split(r'[\s/|]+', c):
                if parca: formlar[kok].add(parca)
    bilgi.append('NGSL biçim dosyası: %d kök, %d biçim' % (len(formlar), sum(len(v) for v in formlar.values())))
    return formlar

def oku_subtlex(path, bilgi):
    if path.endswith('.zip'):
        z = zipfile.ZipFile(path)
        name = next(n for n in z.namelist() if n.lower().endswith('.txt'))
        t = z.read(name).decode('utf-8', 'replace'); bilgi.append('SUBTLEX: %s içinden %s' % (os.path.basename(path), name))
    else:
        t = _read_text(path)
    lines = [l for l in t.splitlines() if l.strip()]
    delim = '\t' if '\t' in lines[0] else None
    head = lines[0].split(delim)
    hl = [h.lower() for h in head]
    ci_w = hl.index('word') if 'word' in hl else 0
    ci_f = hl.index('freqcount') if 'freqcount' in hl else next(i for i, h in enumerate(hl) if 'freq' in h)
    say = collections.Counter()
    for l in lines[1:]:
        c = l.split(delim)
        if len(c) <= max(ci_w, ci_f): continue
        try: say[_norm(c[ci_w])] += float(c[ci_f])
        except ValueError: pass
    toplam = sum(say.values())
    bilgi.append('SUBTLEX: %d biçim, toplam %.0f sözcük; sütunlar kelime=%s sayım=%s' % (len(say), toplam, head[ci_w], head[ci_f]))
    return say, toplam

# ---------------------------------------------------------------------------------------------------------
# Ana iş
# ---------------------------------------------------------------------------------------------------------
def neden_ele(w):
    if w in DOLGU: return 'duraksama / dolgu sesi'
    if w in KUFUR: return 'küfür / kaba söz'
    if w in HARF: return 'tek harf'
    if re.fullmatch(r'[\d.,]+', w): return 'rakam'
    return None

def calistir(ham, sayi=450, gunsayi=30, ozel_isim=(), yaz=True):
    bilgi = []
    f_stats = os.path.join(ham, 'NGSL-Spoken_12_stats.csv')
    f_bicim = os.path.join(ham, 'NGSL-Spoken_12_lemmatized_for_research.csv')
    f_sub = next((os.path.join(ham, f) for f in ('subtlexus2.zip', 'SUBTLEXus74286wordstextversion.txt') if os.path.exists(os.path.join(ham, f))), None)
    if f_sub is None:
        f_sub = next((os.path.join(ham, f) for f in sorted(os.listdir(ham)) if f.lower().startswith('subtlex')), None)
    for f in (f_stats, f_bicim, f_sub):
        if not f or not os.path.exists(f): sys.exit('Kaynak dosyası yok: %s' % f)
    ngsl = oku_ngsl_stats(f_stats, bilgi)
    formlar = oku_ngsl_bicim(f_bicim, bilgi)
    say, toplam = oku_subtlex(f_sub, bilgi)

    # 1) adaylar: eleme, Amerikan yazımı, tekrarlar
    elenen, adaylar, gorulen = [], [], {}
    buyuk = [o['kelime'] for o in ngsl if o.get('buyuk') and o['kelime'] not in OZEL_IZIN and o['kelime'] not in ozel_isim]
    for o in ngsl:
        w0 = o['kelime']
        w = ESANLAM.get(w0, AMERIKAN.get(w0, w0))
        neden = neden_ele(w0) or ('özel isim' if w0 in ozel_isim else None)
        if neden: elenen.append(dict(kelime=w0, neden=neden)); continue
        if w in gorulen:
            elenen.append(dict(kelime=w0, neden='tekrar: "%s" ile aynı kelime' % gorulen[w])); continue
        gorulen[w] = w0
        biçimler = set(formlar.get(w0, set())) | {w0, w}
        biçimler |= {AMERIKAN.get(b, b) for b in list(biçimler)}
        adaylar.append(dict(kelime=w, ngsl_kelime=w0, bicimler=biçimler))
    # 2) biçim -> kök(ler)
    sahip = collections.defaultdict(list)
    for a in adaylar:
        for b in a['bicimler']: sahip[b].append(a['kelime'])
    paylasilan = {b: k for b, k in sahip.items() if len(k) > 1}
    lem = collections.Counter()
    kullanilan = set()
    for b, ks in sahip.items():
        sb = b.replace("'", '') if b.startswith("'") else b          # NGSL "'s"/"n't" biçimleri SUBTLEX'te "s"/"t" olabilir
        c = say.get(b, 0) or say.get(sb, 0)
        if b == "n't": c = c or say.get('t', 0)
        if c:
            kullanilan.add(b if say.get(b) else (sb if say.get(sb) else 't'))
            for k in ks: lem[k] += c / len(ks)
    adaylar_set = {a['kelime'] for a in adaylar}
    for b, ks in KISALTMA.items():
        if b in say and b not in kullanilan:
            for k in ks:
                if k in adaylar_set: lem[k] += say[b]
            kullanilan.add(b)
    for b, pay in PARCA.items():
        if b in say and b not in kullanilan:
            for k, oran in pay:
                if k in adaylar_set: lem[k] += say[b] * oran
            kullanilan.add(b)
    # 3) sıralar
    for n, a in enumerate(adaylar): a['ngsl_sira'] = n + 1
    sub_sirali = sorted(adaylar, key=lambda a: (-lem[a['kelime']], a['ngsl_sira']))
    for n, a in enumerate(sub_sirali):
        a['subtlex_sira'] = n + 1
        a['subtlex_sayim'] = lem[a['kelime']]
        a['subtlex_milyonda'] = round(lem[a['kelime']] * 1e6 / toplam, 1) if toplam else 0
    for a in adaylar: a['puan'] = (a['ngsl_sira'] + a['subtlex_sira']) / 2
    ortak = sorted(adaylar, key=lambda a: (a['puan'], a['ngsl_sira']))
    for n, a in enumerate(ortak): a['sira'] = n + 1
    secilen = ortak[:sayi]
    gun_basi = sayi // gunsayi
    liste = [dict(sira=a['sira'], kelime=a['kelime'], gun=(a['sira'] - 1) // gun_basi + 1, ngsl_sira=a['ngsl_sira'],
                  subtlex_sira=a['subtlex_sira'], puan=a['puan'], subtlex_milyonda=a['subtlex_milyonda'],
                  ngsl_kelime=a['ngsl_kelime'], bicimler=sorted(a['bicimler'])) for a in secilen]
    sonuc = dict(liste=liste, elenen=elenen, bilgi=bilgi, paylasilan=paylasilan, ortak=ortak, sayi=sayi, buyuk=buyuk)
    if yaz: rapor_yaz(sonuc)
    return sonuc

def rapor_yaz(s):
    os.makedirs(VERI, exist_ok=True)
    json.dump(s['liste'], open(os.path.join(VERI, 'liste.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(s['elenen'], open(os.path.join(VERI, 'elenenler.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    n = s['sayi']; o = s['ortak']
    L = ['# Liste raporu (elle denetim için)', '', '## Dosyalar ve sütunlar', ''] + ['- ' + b for b in s['bilgi']]
    L += ['', '## Büyük harfle yazılmış adaylar (özel isim olabilir; elle karar)', '', ', '.join(s['buyuk']) or '(yok)']
    L += ['', '## Elenenler (%d)' % len(s['elenen']), ''] + ['- %s — %s' % (e['kelime'], e['neden']) for e in s['elenen']]
    L += ['', '## Sınırdakiler (%d–%d. sıralar)' % (n - 30, n + 30), '', '| Sıra | Kelime | NGSL | SUBTLEX | Puan |', '|---|---|---|---|---|']
    L += ['| %d | %s | %d | %d | %.1f |%s' % (a['sira'], a['kelime'], a['ngsl_sira'], a['subtlex_sira'], a['puan'],
                                              ' ← sınır' if a['sira'] == n else '') for a in o[max(0, n - 31):n + 30]]
    fark = sorted((a for a in o if a['sira'] <= n + 100 and abs(a['ngsl_sira'] - a['subtlex_sira']) > 300),
                  key=lambda a: -abs(a['ngsl_sira'] - a['subtlex_sira']))
    L += ['', '## İki kaynakta sırası 300\'den çok farklı olanlar (ilk %d + 100 içinde)' % n, '',
          '| Kelime | NGSL | SUBTLEX | Ortak sıra |', '|---|---|---|---|']
    L += ['| %s | %d | %d | %d |' % (a['kelime'], a['ngsl_sira'], a['subtlex_sira'], a['sira']) for a in fark]
    L += ['', '## İki köke ait biçimler (sayım eşit bölündü)', ''] + ['- %s: %s' % (b, ', '.join(k)) for b, k in sorted(s['paylasilan'].items())]
    open(os.path.join(VERI, 'liste_rapor.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')

# ---------------------------------------------------------------------------------------------------------
# Uydurma verilerle uçtan uca sınama (gerçek kaynak değildir!)
# ---------------------------------------------------------------------------------------------------------
def _test():
    import tempfile
    d = tempfile.mkdtemp()
    stats = 'Lemma,Rank,Adjusted Frequency\n' + '\n'.join('%s,%d,%d' % (w, i + 1, 10000 - i * 100) for i, w in enumerate(
        'the be i you um know go yeah ok okay mum leave left see shit get b do not want will would have city john'.split()))
    open(os.path.join(d, 'NGSL-Spoken_12_stats.csv'), 'w').write(stats)
    bicim = '\n'.join(['the,the', 'be,be,am,is,are,was,were,been,being', 'i,i,me', 'you,you', 'know,know,knows,knew,known,knowing',
                       'go,go,goes,going,went,gone', 'leave,leave,leaves,leaving,left', 'left,left', 'see,see,sees,saw,seen,seeing',
                       'get,get,gets,got,gotten,getting', 'do,do,does,did,done,doing', 'not,not,n\'t', 'want,want,wants,wanted,wanting',
                       'will,will', 'would,would', 'have,have,has,had,having', 'mum,mum,mums', 'city,city,cities'])
    open(os.path.join(d, 'NGSL-Spoken_12_lemmatized_for_research.csv'), 'w').write(bicim)
    sub = 'Word\tFREQcount\tCDcount\n' + '\n'.join('%s\t%d\t1' % (w, c) for w, c in [
        ('the', 1500), ('is', 900), ('was', 400), ('i', 2000), ('you', 2100), ('know', 600), ('went', 100), ('go', 300),
        ('gonna', 250), ('yeah', 700), ('okay', 300), ('mom', 200), ('left', 90), ('leave', 60), ('see', 300), ('get', 500),
        ('don', 400), ('t', 800), ('m', 300), ('ll', 200), ('d', 100), ('wanna', 50), ('want', 200), ('will', 100),
        ('would', 150), ('have', 700), ('city', 20), ('john', 90)])
    open(os.path.join(d, 'subtlexus.txt'), 'w').write(sub)
    s = calistir(d, sayi=12, gunsayi=4, ozel_isim={'john'}, yaz=False)
    ok = True
    def bak(kosul, metin):
        nonlocal ok
        print(('  tamam  ' if kosul else '  HATA   ') + metin); ok &= kosul
    el = {e['kelime']: e['neden'] for e in s['elenen']}
    bak(el.get('um') == 'duraksama / dolgu sesi', 'um elendi (duraksama)')
    bak(el.get('shit') == 'küfür / kaba söz', 'shit elendi (küfür)')
    bak(el.get('b') == 'tek harf', 'b elendi (tek harf)')
    bak(el.get('john') == 'özel isim', 'john elendi (özel isim)')
    bak('tekrar' in el.get('okay', ''), 'ok / okay tek kelime sayıldı')
    o = {a['kelime']: a for a in s['ortak']}
    bak('mom' in o and 'mum' not in o, 'mum -> mom (Amerikan yazımı)')
    bak(o['go']['subtlex_milyonda'] > o['know']['subtlex_milyonda'], 'go = go + went + gonna (köke toplama)')
    bak(o['leave']['subtlex_sayim'] == 60 + 45 and o['left']['subtlex_sayim'] == 45, 'left sayımı leave ile left arasında eşit bölündü')
    bak('left' in s['paylasilan'], 'paylaşılan biçim raporda')
    bak(o['not']['subtlex_sayim'] == 800, "n't / t parçası not'a sayıldı")
    bak(o['be']['subtlex_sayim'] == 900 + 400 + 300, "be = is + was + 'm parçası")
    bak(o['will']['subtlex_sayim'] == 100 + 200, "will = will + 'll parçası")
    bak(o['would']['subtlex_sayim'] == 150 + 50 and o['have']['subtlex_sayim'] == 700 + 50, "'d parçası would ile have arasında yarı yarıya")
    bak(o['do']['subtlex_milyonda'] > 0, 'don parçası do köküne sayıldı')
    bak(o['want']['subtlex_sayim'] == 200 + 50, 'wanna want köküne sayıldı')
    bak(o['go']['subtlex_sayim'] == 300 + 100 + 250, 'go = go + went + gonna')
    bak(len(s['liste']) == 12 and [a['gun'] for a in s['liste']] == [1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4], '12 kelime 4 güne 3er bölündü')
    p = [a['puan'] for a in s['ortak']]
    bak(p == sorted(p), 'ortak puana göre sıralı')
    print('sınama ' + ('BAŞARILI' if ok else 'BAŞARISIZ'))
    return ok

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--test']: sys.exit(0 if _test() else 1)
    ham = a[0] if a and not a[0].startswith('--') else os.path.join(KOK, '..', 'ham')
    sayi = int(a[a.index('--sayi') + 1]) if '--sayi' in a else 450
    gun = int(a[a.index('--gun') + 1]) if '--gun' in a else 30
    s = calistir(ham, sayi, gun)
    print('\n'.join(s['bilgi']))
    print('seçilen: %d, elenen: %d, paylaşılan biçim: %d' % (len(s['liste']), len(s['elenen']), len(s['paylasilan'])))
    print('rapor: veri/liste_rapor.md')
