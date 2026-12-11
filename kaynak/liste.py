#!/usr/bin/env python3
"""Kelime Bavulu — 450 kelimelik listeyi çıkarır (Aşama 1).

Kaynaklar (depo kökündeki ham/ klasörüne konur; ham hâlleri depoya girmez, .gitignore):
  ham/NGSL-Spoken_12_stats.csv                    NGSL-Spoken 1.2 (Browne & Culligan): Lemma, Rank, SFI, U
  ham/NGSL-Spoken_12_lemmatized_for_research.csv  NGSL-Spoken 1.2: her satır "kök, biçim, biçim, …"
  ham/subtlexus2.zip                              SUBTLEX-US (Brysbaert & New 2009): Word, FREQcount, …  (74.286 biçim)

Yöntem (PLAN.md bölüm 3.2; ayrıntılı ve sade anlatım KAYNAK.md'de):
  1. Adaylar = NGSL-Spoken kökleri. Excel bozulması düzeltilir (TRUE -> true, eksik sıra boşluktan bulunur).
     Eleme: döküm işaretleri (pause, unclear, laughter …), duraksama sesleri, küfür, tek harf, özel isim.
     NGSL'nin bilerek dışarıda bıraktığı işlevli ünlemler (oh, hey, hello, hi, bye) aday yapılır (EK_ADAY);
     bunların NGSL sırası olmadığından iki bileşen için de SUBTLEX sırası kullanılır.
  2. SUBTLEX-US biçim sayımları köke toplanır. Biçimler = NGSL biçim dosyası + LemmInflect'in ürettiği düzenli çekimler
     (NGSL dosyasında -s çekimleri yok: does, goes, women …) + elle eklenen biçimler (EK_BICIM: an, these, those, zamirler).
     Başka bir aday kök olan biçim eklenmez (could, might, more …). Kesme işaretinden bölünmüş parçalar (don + t …) ve
     konuşma kısaltmaları (gonna …) PARCA / KISALTMA tablolarına göre dağıtılır. Belirsiz biçimler OZEL_PAY ile bölünür.
     İki köke ait biçimin sayımı o kökler arasında eşit bölünür.
  3. NGSL sırası (adaylar arasında 1..N, kaynaktaki sıra korunur) ve SUBTLEX sırası (köke toplanmış sayıma göre).
  4. Ortak puan = (NGSL sırası + SUBTLEX sırası) / 2; eşitlikte NGSL sırası önce. İlk 450 seçilir.
  5. 30 gün: Gün 1 = 1–15. sıralar … Gün 30 = 436–450.
Çıktılar: veri/liste.json, veri/elenenler.json, veri/liste_rapor.md (elle denetim raporu).

Kullanım: python3 kaynak/liste.py [ham_klasörü] [--sayi 450] [--gun 30]
Sınama:  python3 kaynak/liste.py --test   (uydurma küçük kaynak dosyalarıyla uçtan uca deneme; gerçek liste değildir)
Gerekenler: pip install --break-system-packages lemminflect
"""
import csv, io, json, os, re, sys, zipfile, collections

KOK = os.path.dirname(os.path.abspath(__file__))
VERI = os.path.join(KOK, '..', 'veri')

# ---------------------------------------------------------------------------------------------------------
# Eleme ve ekleme kuralları (her biri raporda ve KAYNAK.md'de gerekçesiyle listelenir)
# ---------------------------------------------------------------------------------------------------------
ETIKET = set('pause unclear laughter laugh cough breath'.split())       # konuşma dökümündeki işaretler ([gülüşme] gibi)
DOLGU = set('um uh er erm mm mmm mhm hmm hm uh-huh uhuh huh-uh ah-ha aha hmmm ehm eh ah huh ooh whoa ha'.split())
KUFUR = set('fuck fucking fucked fucker shit shitty damn damned goddamn bitch bastard ass asshole crap piss pissed '
            'dick bloody hell bugger bollocks arse wanker sod'.split())
HARF = set('b c d e f g h j k l m n o p q r s t u v w x y z'.split())   # tek harf (a ve i kelimedir)
OZEL_IZIN = set('english monday tuesday wednesday thursday friday saturday sunday january february march april may june '
                'july august september october november december christmas'.split())
# Altyazıda rakam ya da simgeyle yazılan kelimeler: SUBTLEX'te rakam içeren hiçbir girdi yok ("20", "$5", "50%" sayılmamış),
# bu yüzden bu kelimeler filmlerde olduğundan çok az sayılmış görünür; ortak puanda yalnız NGSL sırası kullanılır
SIMGE = set('''one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen
 eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million billion zero dollar percent'''.split())
# NGSL-Spoken ünlemleri listeye almıyor; planda "işlevli ünlemler kalır" dendiği için bunlar SUBTLEX sırasıyla aday olur
EK_ADAY = ['oh', 'hey', 'hello', 'hi', 'bye']
# İngiliz yazımı -> Amerikan yazımı (Mehmet Amerikan aksanını seçti); kelime kartında Amerikan yazımı görünür
AMERIKAN = dict(x.split('>') for x in '''mum>mom mummy>mommy colour>color favourite>favorite neighbour>neighbor centre>center
 theatre>theater metre>meter realise>realize organise>organize apologise>apologize recognise>recognize practise>practice
 programme>program travelling>traveling cheque>check grey>gray tyre>tire jewellery>jewelry pyjamas>pajamas
 catalogue>catalog analyse>analyze cosy>cozy towards>toward learnt>learned licence>license defence>defense
 humour>humor behaviour>behavior labour>labor honour>honor flavour>flavor harbour>harbor storey>story
 aeroplane>airplane maths>math'''.split())
ESANLAM = {'ok': 'okay', 'o.k.': 'okay', 'o.k': 'okay'}        # aynı kelimenin başka yazımı (tekrar sayılır)

# Kökte eksik kalan biçimler (NGSL biçim dosyası bunları vermiyor; standart kök tanımında bu köke aittir)
EK_BICIM = {
    'a': ['an'], 'this': ['these'], 'that': ['those'], 'i': ['me', 'my'], 'he': ['him', 'his'], 'she': ['her', 'hers'],
    'we': ['us', 'our', 'ours'], 'you': ['your', 'yours'], 'it': ['its'], 'they': ['them', 'their', 'theirs', 'em'],
}
# Belirsiz olduğu için o köke SAYILMAYAN biçimler
CIKAR_BICIM = {
    'leave': ['left'],      # left = sol (yön) ile leave'in geçmişi ayrılamıyor; NGSL de leave altına koymamış
    'ought': ['outta'],     # NGSL outta'yı ought altına koymuş; outta = out of (KISALTMA'da out'a)
    'win': ['won'],         # won = won't parçası ile win'in geçmişi ayrılamıyor; PARCA'da will'e (NGSL de will altına koymuş)
    'well': ['better', 'best'], 'wrong': ['worse', 'worst'],   # LemmInflect'in eklediği; NGSL bunları good ve bad altında sayar
    'stay': ['staves'],
}

# ---------------------------------------------------------------------------------------------------------
# SUBTLEX'te konuşma kısaltmaları ve kesme işaretinden bölünmüş parçalar
# (SUBTLEX-US kesme işaretinden böler: don't = "don" + "t"; I'm = "i" + "m")
# ---------------------------------------------------------------------------------------------------------
KISALTMA = {  # tek simge olarak geçen konuşma biçimi -> kök(ler); sayım her köke ayrı ayrı eklenir
    'gonna': ['go'], 'gunna': ['go'], 'wanna': ['want'], 'gotta': ['get'], 'gimme': ['give'], 'lemme': ['let'],
    'kinda': ['kind'], 'sorta': ['sort'], 'outta': ['out'], 'dunno': ['know'], 'ya': ['you'], 'yall': ['you'],
    'cos': ['because'], 'coz': ['because'], 'cuz': ['because'], 'lotta': ['lot'], 'hafta': ['have'],
}
PARCA = {  # kesme işaretinden bölünmüş parçalar -> [(kök, pay)]
    't': [('not', 1)], 'don': [('do', 1)], 'didn': [('do', 1)], 'doesn': [('do', 1)], 'isn': [('be', 1)], 'aren': [('be', 1)],
    'wasn': [('be', 1)], 'weren': [('be', 1)], 'haven': [('have', 1)], 'hasn': [('have', 1)], 'hadn': [('have', 1)],
    'couldn': [('could', 1)], 'wouldn': [('would', 1)], 'shouldn': [('should', 1)], 'mustn': [('must', 1)],
    'needn': [('need', 1)], 'ain': [('be', 1)], 'won': [('will', 1)],
    'm': [('be', 1)], 're': [('be', 1)], 'll': [('will', 1)], 've': [('have', 1)],
    'd': [('would', .5), ('have', .5)],        # 'd = would ya da had: yarı yarıya
    # 's (is / has / iyelik / let's) ayrıştırılamaz: hiçbir köke sayılmaz; be ve have zaten en üst sıralarda
}
OZEL_PAY = {  # yazılışı aynı ama iki ayrı kelimeye ait olabilen SUBTLEX biçimleri -> [(kök, pay)] ya da 'oran'
    # altyazıda 'cause (= because) kesme işaretsiz "cause" olarak sayılmış. Kanıt: cause'un çekimleri (caused, causing, causes)
    # kökün yalnız 0,15 katı; benzer fiillerde 0,65–2,8 kat. Tahmin: gerçek "cause" kökü, çekimleri kadar geçer; kalanı because'a.
    'cause': 'oran',
}
ORAN_CEKIM = {'cause': (['caused', 'causing', 'causes'], 'because')}
# NGSL sırası güvenilir olmayan kökler: ortak puanda yalnız SUBTLEX sırası kullanılır
GUVENSIZ_NGSL = {'cause': "NGSL dökümlerinde de 'cause (= because) büyük ihtimalle cause diye yazılmış; sırası şişkin"}
_PARCA_HEPSI = set(PARCA) | set(KISALTMA) | set(OZEL_PAY) | {'s', "'s", "n't", "'re", "'m", "'ll", "'ve", "'d"}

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
    return w.strip().lower().replace('’', "'").replace('‘', "'")

def _num(x):
    try: return float(x.replace(',', ''))
    except (ValueError, AttributeError): return None

def oku_ngsl_stats(path, bilgi):
    rows = _rows(path)
    head = [h.lower() for h in rows[0]]
    def col(*pats):
        for p in pats:
            for i, h in enumerate(head):
                if re.fullmatch(p, h): return i
        return None
    ci_w = col('lemma', 'headword', 'word') or 0
    ci_r, ci_u, ci_sfi = col('rank'), col('u'), col('sfi')
    bilgi.append('NGSL stats: %d satır; başlık %s; kelime=%s, sıra=%s, U=%s, SFI=%s' % (len(rows) - 1, rows[0], ci_w, ci_r, ci_u, ci_sfi))
    out = []
    for n, r in enumerate(rows[1:]):
        ham_w = r[ci_w].strip()
        w = _norm(ham_w)
        if not w: continue
        if ham_w in ('TRUE', 'FALSE'):              # Excel "true" kelimesini mantıksal değere çevirmiş
            bilgi.append('Excel bozulması düzeltildi: satır %d "%s" -> "%s" (sıra ve değerler "#N/A"; sıra boşluktan bulunur)' % (n + 2, ham_w, w))
        out.append(dict(kelime=w, sira=_num(r[ci_r]) if ci_r is not None else None,
                        u=_num(r[ci_u]) if ci_u is not None and ci_u < len(r) else None,
                        buyuk=ham_w[:1].isupper() and ham_w not in ('I', 'TRUE', 'FALSE')))
    eksik = [o for o in out if o['sira'] is None]
    var = {int(o['sira']) for o in out if o['sira'] is not None}
    bos = [k for k in range(1, len(out) + 1) if k not in var]
    if len(eksik) == len(bos) == 1:
        eksik[0]['sira'] = float(bos[0])
        bilgi.append('Eksik sıra: "%s" kelimesine sıra %d verildi (sıralamadaki tek boşluk)' % (eksik[0]['kelime'], bos[0]))
    elif eksik:
        sys.exit('NGSL stats: %d satırın sırası yok, boşluk %s — elle bakılmalı' % (len(eksik), bos))
    out.sort(key=lambda o: o['sira'])
    bilgi.append('NGSL sırası: dosyadaki Rank sütunundan (satır sırası karışık, Rank\'e göre sıralandı)')
    return out

def oku_ngsl_bicim(path, bilgi):
    formlar = collections.defaultdict(set)
    for r in _rows(path):
        cells = [_norm(c) for c in r if c.strip()]
        if cells:
            formlar[cells[0]].update(cells)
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
    head = lines[0].split(delim); hl = [h.lower() for h in head]
    ci_w = hl.index('word') if 'word' in hl else 0
    ci_f = hl.index('freqcount') if 'freqcount' in hl else next(i for i, h in enumerate(hl) if 'freq' in h)
    say = collections.Counter()
    for l in lines[1:]:
        c = l.split(delim)
        if len(c) > max(ci_w, ci_f):
            f = _num(c[ci_f])
            if f is not None: say[_norm(c[ci_w])] += f
    toplam = sum(say.values())
    bilgi.append('SUBTLEX: %d biçim, toplam %.0f sözcük; sütunlar kelime=%s sayım=%s' % (len(say), toplam, head[ci_w], head[ci_f]))
    return say, toplam

def cekimler(kok):
    """LemmInflect ile düzenli ve düzensiz çekimler (bütün sözcük türleri)."""
    try:
        from lemminflect import getAllInflections
    except ImportError:
        return set()
    s = set()
    for v in getAllInflections(kok).values(): s.update(x.lower() for x in v)
    return s

# ---------------------------------------------------------------------------------------------------------
# Ana iş
# ---------------------------------------------------------------------------------------------------------
def neden_ele(w, ozel_isim):
    if w in ETIKET: return 'döküm işareti ([duraklama], [anlaşılmıyor], [gülüşme] gibi): konuşmanın kendisi değil'
    if w in DOLGU: return 'duraksama / dolgu sesi'
    if w in KUFUR: return 'küfür / kaba söz'
    if w in HARF: return 'tek harf'
    if re.fullmatch(r'[\d.,]+', w): return 'rakam'
    if w in ozel_isim: return 'özel isim'
    return None

def calistir(ham, sayi=450, gunsayi=30, ozel_isim=(), yaz=True, ek_aday=EK_ADAY):
    bilgi = []
    f_stats = os.path.join(ham, 'NGSL-Spoken_12_stats.csv')
    f_bicim = os.path.join(ham, 'NGSL-Spoken_12_lemmatized_for_research.csv')
    f_sub = next((os.path.join(ham, f) for f in sorted(os.listdir(ham)) if f.lower().startswith('subtlex')), None)
    for f in (f_stats, f_bicim, f_sub):
        if not f or not os.path.exists(f): sys.exit('Kaynak dosyası yok: %s' % f)
    ngsl = oku_ngsl_stats(f_stats, bilgi)
    formlar = oku_ngsl_bicim(f_bicim, bilgi)
    say, toplam = oku_subtlex(f_sub, bilgi)

    # 1) adaylar
    elenen, adaylar, gorulen = [], [], {}
    for o in ngsl:
        w0 = o['kelime']
        w = ESANLAM.get(w0, AMERIKAN.get(w0, w0))
        neden = neden_ele(w0, ozel_isim)
        if neden: elenen.append(dict(kelime=w0, neden=neden, ngsl_sira=int(o['sira']))); continue
        if w in gorulen:
            elenen.append(dict(kelime=w0, neden='tekrar: "%s" ile aynı kelime' % gorulen[w], ngsl_sira=int(o['sira']))); continue
        gorulen[w] = w0
        adaylar.append(dict(kelime=w, ngsl_kelime=w0, ek=False, u=o['u'], ngsl_kaynak_sira=int(o['sira'])))
    for w in ek_aday:
        if w not in gorulen:
            gorulen[w] = w
            adaylar.append(dict(kelime=w, ngsl_kelime=None, ek=True, u=None, ngsl_kaynak_sira=None))
    kokler = {a['kelime'] for a in adaylar} | {a['ngsl_kelime'] for a in adaylar if a['ngsl_kelime']}
    # 2) biçimler
    for a in adaylar:
        w, w0 = a['kelime'], a['ngsl_kelime'] or a['kelime']
        b = set(formlar.get(w0, set())) | {w0, w}
        b |= cekimler(w0) - (kokler - {w, w0})                       # başka aday kök olan biçim eklenmez
        b |= set(EK_BICIM.get(w0, []))
        b |= {AMERIKAN.get(x, x) for x in list(b)}
        b -= set(CIKAR_BICIM.get(w0, []))
        b -= (_PARCA_HEPSI - set(OZEL_PAY)) - {w}                     # parçalar aşağıda kendi kurallarıyla dağıtılır
        b -= set(OZEL_PAY)                                             # belirsiz biçimler (cause) yalnız OZEL_PAY ile bölünür
        a['bicimler'] = b
    sahip = collections.defaultdict(list)
    for a in adaylar:
        for b in a['bicimler']: sahip[b].append(a['kelime'])
    paylasilan = {b: k for b, k in sahip.items() if len(k) > 1 and say.get(b)}
    lem = collections.Counter()
    for b, ks in sahip.items():
        for k in ks: lem[k] += say.get(b, 0) / len(ks)
    aday_set = {a['kelime'] for a in adaylar}
    dagitim = []
    for b, ks in KISALTMA.items():
        if say.get(b):
            for k in ks:
                if k in aday_set: lem[k] += say[b]
            dagitim.append('%s (%d) -> %s' % (b, say[b], ', '.join(ks)))
    ozel = {}
    for b, pay in OZEL_PAY.items():
        if pay == 'oran':
            if not say.get(b): continue
            cek, diger = ORAN_CEKIM[b]
            kok_pay = min(1.0, sum(say.get(x, 0) for x in cek) / say[b])
            pay = [(b, kok_pay), (diger, 1 - kok_pay)]
        ozel[b] = pay
    for tablo in (PARCA, ozel):
        for b, pay in tablo.items():
            if say.get(b):
                for k, oran in pay:
                    if k in aday_set: lem[k] += say[b] * oran
                dagitim.append('%s (%d) -> %s' % (b, say[b], ', '.join('%s %%%d' % (k, round(o * 100)) for k, o in pay)))
    if say.get('s'): dagitim.append('s (%d) -> hiçbir köke sayılmadı (is / has / iyelik ayrılamaz)' % say['s'])
    # 3) sıralar
    ngsl_ad = [a for a in adaylar if not a['ek']]
    for n, a in enumerate(ngsl_ad): a['ngsl_sira'] = n + 1
    for n, a in enumerate(sorted(adaylar, key=lambda a: (-lem[a['kelime']], a.get('ngsl_sira') or 10 ** 6))):
        a['subtlex_sira'] = n + 1
        a['subtlex_sayim'] = round(lem[a['kelime']], 1)
        a['subtlex_milyonda'] = round(lem[a['kelime']] * 1e6 / toplam, 1) if toplam else 0
    for a in adaylar:
        if a['ek']: a['ngsl_sira'] = a['subtlex_sira']              # NGSL sırası yok: SUBTLEX sırası iki kez
        a['simge'] = a['kelime'] in SIMGE and not a['ek']
        a['puan'] = (a['ngsl_sira'] + a['subtlex_sira']) / 2
        if a['simge']: a['puan'] = min(a['puan'], a['ngsl_sira'])   # simge: SUBTLEX eksik saymışsa yalnız NGSL
        a['guvensiz'] = a['kelime'] in GUVENSIZ_NGSL
        if a['guvensiz']: a['puan'] = a['subtlex_sira']                 # NGSL sırası güvenilmez: yalnız SUBTLEX
    ortak = sorted(adaylar, key=lambda a: (a['puan'], a['ngsl_sira']))
    for n, a in enumerate(ortak): a['sira'] = n + 1
    secilen = ortak[:sayi]
    gun_basi = sayi // gunsayi
    liste = [dict(sira=a['sira'], kelime=a['kelime'], yazim='I' if a['kelime'] == 'i' else a['kelime'], gun=(a['sira'] - 1) // gun_basi + 1, ngsl_sira=None if a['ek'] else a['ngsl_sira'],
                  subtlex_sira=a['subtlex_sira'], puan=a['puan'], subtlex_milyonda=a['subtlex_milyonda'],
                  ngsl_kelime=a['ngsl_kelime'], ek_aday=a['ek'], yalniz_ngsl=a['simge'],
                  bicimler=sorted(x for x in a['bicimler'] if x != a['kelime'] and say.get(x)))
             for a in secilen]
    # kapsama (yaklaşık): seçilen köklerin filmlerdeki ve NGSL konuşma derlemindeki payı
    kap_sub = sum(lem[a['kelime']] for a in secilen) / toplam if toplam else 0
    kap_ngsl = sum(a['u'] or 0 for a in secilen) / 1e6
    kap_ngsl_hepsi = sum(o['u'] or 0 for o in ngsl) / 1e6
    # SUBTLEX'te sık olup hiçbir adaya bağlanmayan biçimler (KAYNAK.md için)
    bagli = set(sahip) | set(KISALTMA) | set(PARCA) | set(OZEL_PAY) | {'s'}
    disarida = [(w, c) for w, c in say.most_common(400) if w not in bagli]
    sonuc = dict(liste=liste, elenen=elenen, bilgi=bilgi, paylasilan=paylasilan, ortak=ortak, sayi=sayi, dagitim=dagitim,
                 buyuk=[o['kelime'] for o in ngsl if o['buyuk'] and o['kelime'] not in OZEL_IZIN], toplam=toplam,
                 kapsama=dict(subtlex=kap_sub, ngsl=kap_ngsl, ngsl_hepsi=kap_ngsl_hepsi), disarida=disarida)
    if yaz: rapor_yaz(sonuc)
    return sonuc

def rapor_yaz(s):
    os.makedirs(VERI, exist_ok=True)
    json.dump(s['liste'], open(os.path.join(VERI, 'liste.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(s['elenen'], open(os.path.join(VERI, 'elenenler.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    n, o, k = s['sayi'], s['ortak'], s['kapsama']
    L = ['# Liste raporu (elle denetim için; `kaynak/liste.py` üretir)', '', '## Dosyalar ve sütunlar', ''] + ['- ' + b for b in s['bilgi']]
    L += ['', '## Kapsama (yaklaşık)', '',
          '- Seçilen %d kök, SUBTLEX-US film/dizi konuşmalarındaki sözcüklerin %%%.1f\'i (çekimli biçimler ve parçalarla)' % (n, k['subtlex'] * 100),
          '- NGSL-Spoken derleminde seçilenlerin U toplamı milyonda %.0f (%%%.1f); NGSL-S\'nin 721 kökünün tamamı %%%.1f' % (k['ngsl'] * 1e6, k['ngsl'] * 100, k['ngsl_hepsi'] * 100)]
    L += ['', '## Büyük harfle yazılmış adaylar (özel isim olabilir; elle karar)', '', ', '.join(s['buyuk']) or '(yok)']
    L += ['', '## Elenenler (%d)' % len(s['elenen']), ''] + ['- %s (NGSL %s) — %s' % (e['kelime'], e['ngsl_sira'], e['neden']) for e in s['elenen']]
    L += ['', '## Parçaların ve kısaltmaların dağıtımı (SUBTLEX)', ''] + ['- ' + d for d in s['dagitim']]
    L += ['', '## Sınırdakiler (%d–%d. sıralar)' % (n - 30, n + 30), '', '| Sıra | Kelime | NGSL | SUBTLEX | Puan |', '|---|---|---|---|---|']
    L += ['| %d | %s | %s | %d | %.1f |%s' % (a['sira'], a['kelime'], '—' if a['ek'] else a['ngsl_sira'], a['subtlex_sira'], a['puan'],
                                              ' ← sınır' if a['sira'] == n else '') for a in o[max(0, n - 31):n + 30]]
    fark = sorted((a for a in o if a['sira'] <= n + 100 and abs(a['ngsl_sira'] - a['subtlex_sira']) > 300),
                  key=lambda a: -abs(a['ngsl_sira'] - a['subtlex_sira']))
    L += ['', '## İki kaynakta sırası 300\'den çok farklı olanlar (ilk %d + 100 içinde)' % n, '',
          '| Kelime | NGSL | SUBTLEX | Ortak sıra |', '|---|---|---|---|']
    L += ['| %s | %d | %d | %d |' % (a['kelime'], a['ngsl_sira'], a['subtlex_sira'], a['sira']) for a in fark]
    L += ['', '## Rakam ya da simgeyle yazılan kelimeler (yalnız NGSL sırası)', '']
    L += ['- %s: NGSL %d, SUBTLEX %d, puan %.1f, ortak %d. sıra%s' % (a['kelime'], a['ngsl_sira'], a['subtlex_sira'], a['puan'], a['sira'],
          ' (listede)' if a['sira'] <= n else ' (listede değil)') for a in o if a.get('simge')]
    L += ['', '## Ünlem adayları (NGSL\'de yok; SUBTLEX sırasıyla)', '']
    L += ['- %s: SUBTLEX %d. sıra, ortak %d. sıra%s' % (a['kelime'], a['subtlex_sira'], a['sira'], ' (listede)' if a['sira'] <= n else ' (listede değil)')
          for a in o if a['ek']]
    L += ['', '## İki köke ait biçimler (sayım eşit bölündü)', ''] + ['- %s: %s' % (b, ', '.join(k)) for b, k in sorted(s['paylasilan'].items())]
    L += ['', '## SUBTLEX\'in en sık 400 biçimi içinde hiçbir adaya bağlanmayanlar', '',
          ', '.join('%s (%d)' % (w, c) for w, c in s['disarida'])]
    L += ['', '## Bütün adaylar (ortak sırayla)', '', '| Sıra | Kelime | NGSL | SUBTLEX | Puan | SUBTLEX milyonda |', '|---|---|---|---|---|---|']
    L += ['| %d | %s | %s | %d | %.1f | %.1f |' % (a['sira'], a['kelime'], '—' if a['ek'] else a['ngsl_sira'], a['subtlex_sira'], a['puan'],
                                                  a['subtlex_milyonda']) for a in o]
    open(os.path.join(VERI, 'liste_rapor.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')

# ---------------------------------------------------------------------------------------------------------
# Uydurma verilerle uçtan uca sınama (gerçek kaynak değildir!)
# ---------------------------------------------------------------------------------------------------------
def _test():
    import tempfile
    d = tempfile.mkdtemp()
    kel = 'the be i you pause know go yeah ok okay mum leave left see shit get b do not want will would have city john live life because cause'.split()
    rows = ['Lemma,Rank,SFI,U'] + ['%s,%d,%.2f,%.2f' % (w, i + 1, 80 - i, 10000 - i * 100) for i, w in enumerate(kel)]
    rows.insert(5, 'TRUE,#N/A,#N/A,#N/A')                               # Excel bozulması: "true", sırası boşluktan bulunmalı
    open(os.path.join(d, 'NGSL-Spoken_12_stats.csv'), 'w').write('\n'.join(rows) + '\n')
    bicim = '\n'.join(['the', 'be,m,is,isn,s,are,re,was,were,been,being', 'i,my', 'you,yer,yours', 'know,knew,knowing,known',
                       'go,went,going,gone,gonna', 'leave,leaving', 'left', 'see,saw,seeing,seen', 'get,got,getting,gotten,gotta',
                       'do,did,doing,done,doesn,didn', 'not,nots', 'want,wanted,wanting,wanna', 'will,willed,willing,won,ll', 'would',
                       'have,ve,has,hasn,had,hadn,d,having', 'mum', 'city,citys', 'live,lived,living', 'life', 'because,coz', 'cause,caused,causing', 'true,trues'])
    open(os.path.join(d, 'NGSL-Spoken_12_lemmatized_for_research.csv'), 'w').write(bicim + '\n')
    sub = 'Word\tFREQcount\tCDcount\n' + '\n'.join('%s\t%d\t1' % (w, c) for w, c in [
        ('the', 1500), ('is', 900), ('was', 400), ('i', 2000), ('me', 100), ('you', 2100), ('your', 50), ('know', 600), ('knows', 10),
        ('went', 100), ('go', 300), ('goes', 5), ('gonna', 250), ('yeah', 700), ('okay', 300), ('ok', 20), ('mom', 200), ('left', 90),
        ('leave', 60), ('see', 300), ('get', 500), ('don', 400), ('t', 800), ('m', 300), ('ll', 200), ('d', 100), ('wanna', 50),
        ('want', 200), ('will', 100), ('won', 30), ('would', 150), ('have', 700), ('does', 40), ('city', 20), ('cities', 7), ('john', 90),
        ('lives', 40), ('live', 60), ('life', 80), ('because', 300), ('cause', 100), ('caused', 10), ('causing', 5), ('oh', 1000), ('hello', 50), ('pause', 3),
        ('true', 70), ('s', 999)])
    open(os.path.join(d, 'subtlexus.txt'), 'w').write(sub)
    s = calistir(d, sayi=12, gunsayi=4, ozel_isim={'john'}, yaz=False, ek_aday=['oh', 'hello'])
    ok = True
    def bak(kosul, metin):
        nonlocal ok
        print(('  tamam  ' if kosul else '  HATA   ') + metin); ok &= kosul
    el = {e['kelime']: e['neden'] for e in s['elenen']}
    o = {a['kelime']: a for a in s['ortak']}
    bak('true' in o and o['true']['ngsl_kaynak_sira'] == len(kel) + 1, 'Excel TRUE -> true, sırası boşluktan (%d) bulundu' % (len(kel) + 1))
    bak(el.get('pause', '').startswith('döküm işareti'), 'pause elendi (döküm işareti)')
    bak(el.get('shit') == 'küfür / kaba söz', 'shit elendi (küfür)')
    bak(el.get('b') == 'tek harf', 'b elendi (tek harf)')
    bak(el.get('john') == 'özel isim', 'john elendi (özel isim)')
    bak('tekrar' in el.get('okay', ''), 'ok / okay tek kelime sayıldı')
    bak('mom' in o and 'mum' not in o, 'mum -> mom (Amerikan yazımı)')
    bak(o['okay']['subtlex_sayim'] == 320, 'okay = okay + ok')
    bak(o['go']['subtlex_sayim'] == 300 + 100 + 5 + 250, 'go = go + went + goes (LemmInflect) + gonna')
    bak(o['know']['subtlex_sayim'] == 610, 'know = know + knows (NGSL dosyasında olmayan -s çekimi eklendi)')
    bak(o['i']['subtlex_sayim'] == 2100 and o['you']['subtlex_sayim'] == 2150, 'zamir biçimleri: i + me, you + your')
    bak(o['city']['subtlex_sayim'] == 27, 'city = city + cities')
    bak(o['leave']['subtlex_sayim'] == 60 and o['left']['subtlex_sayim'] == 90, 'left leave köküne sayılmadı (yön anlamıyla karışık)')
    bak(o['live']['subtlex_sayim'] == 60 + 20 and o['life']['subtlex_sayim'] == 80 + 20, 'lives live ile life arasında eşit bölündü')
    bak(o['not']['subtlex_sayim'] == 800, "t parçası not'a sayıldı")
    bak(o['be']['subtlex_sayim'] == 900 + 400 + 300, "be = is + was + 'm (s sayılmadı)")
    bak(o['will']['subtlex_sayim'] == 100 + 200 + 30, "will = will + 'll + won (won't)")
    bak(o['would']['subtlex_sayim'] == 150 + 50 and o['have']['subtlex_sayim'] == 700 + 50, "'d would ile have arasında yarı yarıya")
    bak(o['do']['subtlex_sayim'] == 400 + 40, 'do = don parçası + does')
    bak(o['want']['subtlex_sayim'] == 250, 'want = want + wanna')
    bak(o['cause']['subtlex_sayim'] == 15 + 15 and o['because']['subtlex_sayim'] == 300 + 85, "cause = çekimleri (15) + tahmini kök (15); kalan 85 because'a")
    bak(o['cause']['puan'] == o['cause']['subtlex_sira'], 'cause: NGSL sırası güvenilmez, yalnız SUBTLEX sırası')
    bak(o['oh']['ek'] and o['oh']['ngsl_sira'] == o['oh']['subtlex_sira'], 'ünlem adayı oh: NGSL sırası yerine SUBTLEX sırası')
    bak(not o['go'].get('simge') and o['go']['puan'] == (o['go']['ngsl_sira'] + o['go']['subtlex_sira']) / 2, 'sayı olmayan kelimede ortak puan')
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
    print('kapsama: SUBTLEX %%%.1f, NGSL %%%.1f' % (s['kapsama']['subtlex'] * 100, s['kapsama']['ngsl'] * 100))
    print('rapor: veri/liste_rapor.md')
