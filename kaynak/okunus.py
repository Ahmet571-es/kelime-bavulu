#!/usr/bin/env python3
"""Kelime Bavulu — okunuş aracı.

Her kelime için üç şey üretir:
  1. tr     : Türkçe harflerle YAKLAŞIK okunuş. Ses motorunun (Kokoro, espeak-ng en-us) o kelimeyi okurken kullandığı
              seslerden üretilir; böylece kartta yazan okunuş, öğrencinin duyduğu kayıtla aynı olur.
              Vurgulu hece ayrıca işaretlenir (hece listesi + vurgu sırası; ekranda kalın gösterilir).
  2. ipa    : Fonetik yazım. CMU Pronouncing Dictionary'den (Amerikan) alınır, Cambridge Dictionary'nin Amerikan yazım
              geleneğine göre yazılır (iː, uː, ɑː, ɔː, ɝː, ɚ, t̬ …). Sözlükte birden çok okunuş varsa ses motorunun
              okuyuşuna en yakını seçilir.
  3. uyari  : "Bu ses Türkçede yok" uyarıları ve tek cümlelik ipuçları (en çok iki tane, önem sırasıyla).
Ayrıca 'isaret' listesi: sözlük ile ses motoru birbirini tutmuyorsa, sözlükte yoksa ya da birden çok okunuş varsa
kelime elle denetlenmek üzere işaretlenir (bunlar yanlış okunmuş ses kaydının erken haberidir).

Küçük kelimelerin güçlü (tek başına) ve zayıf (cümle içinde) okunuşları ZAYIF tablosundadır.
Elle düzeltmeler ELLE sözlüğüne yazılır (anahtar: kelime, değer: hece listesi ve vurgu sırası).

Kullanım:
  python3 okunus.py think water about           -> tablo
  python3 okunus.py --json kelimeler.txt > o.json
  python3 okunus.py --test                       -> örnek kelimelerle kendi kendini sınar
Gerekenler: pip install --break-system-packages cmudict kokoro-onnx   (kokoro-onnx yalnız sesleri çözmek için; model gerekmez)
"""
import sys, json, re, functools

# ----------------------------------------------------------------------------------------------------------
# Ortak: ses parçaları, heceleme
# ----------------------------------------------------------------------------------------------------------
IPA_VOWELS = {'ə', 'ɐ', 'ᵻ', 'ɚ', 'ɜː', 'ɜ', 'ɝː', 'ɝ', 'ɪ', 'i', 'iː', 'ɛ', 'e', 'æ', 'ʌ', 'ɑː', 'ɑ', 'ɔː', 'ɔ', 'ʊ', 'u', 'uː',
              'aɪ', 'aʊ', 'eɪ', 'oʊ', 'ɔɪ', 'oː', 'o', 'n̩', 'l̩'}
# Hecenin başında birlikte durabilen ünsüzler (en uzun başlangıç ilkesi)
_ON2 = 'pl pr bl br tr dr kl kr ɡl ɡr fl fr θr ʃr sp st sk sm sn sl sw sf tw dw kw ɡw θw pj bj kj ɡj fj mj vj hj'.split()
_ON3 = 'spl spr str skr skw spj skj'.split()
ONSETS = {(c,) for c in 'p b t d k ɡ f v θ ð s z ʃ ʒ h tʃ dʒ m n l r j w ɾ t̬ ʔ'.split()}
def _tok_onset(s):
    out, i = [], 0
    while i < len(s):
        if s[i:i + 2] in ('tʃ', 'dʒ'): out.append(s[i:i + 2]); i += 2
        else: out.append(s[i]); i += 1
    return tuple(out)
for _o in _ON2 + _ON3: ONSETS.add(_tok_onset(_o))
ONSETS = {tuple('r' if c == 'ɹ' else c for c in o) for o in ONSETS}

def _norm_c(c):
    return 'r' if c == 'ɹ' else c

def syllabify(toks, is_vowel, tr=False):
    """toks: ses parçaları listesi. Dönüş: [(başlangıç, bitiş)] hece aralıkları (ünlü başına bir hece).
    tr=True: Türkçe okunuş için — kelime içinde "s + ünsüz" hece başı yapılmaz (excuse: iks-kyuuz, ik-skyuuz değil)."""
    vs = [i for i, t in enumerate(toks) if is_vowel(t)]
    if not vs: return [(0, len(toks))]
    starts = [0]
    for a, b in zip(vs, vs[1:]):
        cl = list(range(a + 1, b))                      # iki ünlü arasındaki ünsüzler
        k = 0                                           # sonraki hecenin başına geçen ünsüz sayısı
        for n in range(len(cl), 0, -1):
            on = tuple(_norm_c(toks[j]) for j in cl[len(cl) - n:])
            if on in ONSETS and not (tr and len(on) > 1 and on[0] == 's'): k = n; break
        starts.append(b - k)
    return [(s, e) for s, e in zip(starts, starts[1:] + [len(toks)])]

# ----------------------------------------------------------------------------------------------------------
# 1) Ses motorunun (Kokoro / espeak-ng en-us) sesleri -> Türkçe okunuş
# ----------------------------------------------------------------------------------------------------------
@functools.lru_cache(maxsize=None)
def _tokenizer():
    from kokoro_onnx.tokenizer import Tokenizer
    return Tokenizer()

def kokoro_phonemes(text):
    return _tokenizer().phonemize(text, 'en-us').strip()

_MULTI = ['tʃ', 'dʒ', 'aɪ', 'aʊ', 'eɪ', 'oʊ', 'ɔɪ', 'ɑː', 'ɔː', 'iː', 'uː', 'ɜː', 'ɝː', 'oː', 'n̩', 'l̩', 't̬']
def parse_espeak(ph):
    """'ɐbˈaʊt' -> [('ɐ',0), ('b',None), ('aʊ',1)]  (ünlülerde vurgu: 1 birincil, 2 ikincil, 0 vurgusuz; ünsüzde None)"""
    toks, stress, i = [], 0, 0
    ph = ph.replace('ˈ', '\x01').replace('ˌ', '\x02')
    while i < len(ph):
        ch = ph[i]
        if ch == '\x01': stress = 1; i += 1; continue
        if ch == '\x02': stress = 2; i += 1; continue
        if ch in ' -.': i += 1; continue
        m = next((x for x in _MULTI if ph.startswith(x, i)), None)
        t = m or ch
        i += len(t)
        if t in IPA_VOWELS:
            toks.append((t, stress)); stress = 0
        else:
            toks.append((t, None))
    toks = [t for k, t in enumerate(toks) if not (k and t[1] is None and t == toks[k - 1])]   # during dˈʊɹɹɪŋ: çift ɹ tek
    for k in range(1, len(toks)):                           # button bˈʌʔn: ʔ'den sonraki n hece yapar
        if toks[k][0] == 'n' and toks[k - 1][0] == 'ʔ' and (k == len(toks) - 1 or toks[k + 1][1] is None):
            toks[k] = ('n̩', 0)
    return toks

# Türkçe karşılıklar (Amerikan İngilizcesi). Uzun ii / uu yalnız birincil vurgulu hecede yazılır.
TR_V = {'ə': 'ı', 'ɐ': 'ı', 'ᵻ': 'i', 'ɚ': 'ır', 'ɜː': 'ör', 'ɜ': 'ör', 'ɝː': 'ör', 'ɝ': 'ör', 'ɪ': 'i', 'i': 'i', 'iː': 'ii',
        'ɛ': 'e', 'e': 'e', 'æ': 'e', 'ʌ': 'a', 'ɑː': 'a', 'ɑ': 'a', 'ɔː': 'o', 'ɔ': 'o', 'ʊ': 'u', 'u': 'u', 'uː': 'uu',
        'aɪ': 'ay', 'aʊ': 'au', 'eɪ': 'ey', 'oʊ': 'ou', 'ɔɪ': 'oy', 'oː': 'o', 'o': 'o', 'n̩': 'ın', 'l̩': 'ıl'}
TR_C = {'p': 'p', 'b': 'b', 't': 't', 'd': 'd', 'k': 'k', 'ɡ': 'g', 'g': 'g', 'f': 'f', 'v': 'v', 'θ': 't', 'ð': 'd', 's': 's',
        'z': 'z', 'ʃ': 'ş', 'ʒ': 'j', 'h': 'h', 'tʃ': 'ç', 'dʒ': 'c', 'm': 'm', 'n': 'n', 'ŋ': 'ng', 'l': 'l', 'ɹ': 'r', 'r': 'r',
        'j': 'y', 'w': 'u', 'ɾ': 'd', 't̬': 'd', 'ʔ': 't', 'x': 'h'}

# Uyarılar: (kod, ses, etiket, ipucu) — önem sırasıyla; bir kartta en çok iki tanesi gösterilir.
UYARI = [
    ('θ', 'th (θ)', 'Türkçede yok', 'Dilinin ucunu üst dişlerinin arasına koy ve üfleyerek “t” de.'),
    ('ð', 'th (ð)', 'Türkçede yok', 'Dilinin ucunu dişlerinin arasına koy ve titreterek “d” de.'),
    ('w', 'w', 'Türkçede yok', 'Dudaklarını “u” der gibi öne yuvarla; alt dudağın dişine değmesin, “v” deme.'),
    ('æ', 'geniş e (æ)', 'Türkçede yok', 'Bu “e”yi ağzını iyice açarak söyle: e ile a arası bir ses.'),
    ('r', 'Amerikan r', 'Türkçede yok', 'Dilinin ucunu geriye kıvır; damağa değdirme, titretme.'),
    ('ŋ', 'ng (ŋ)', 'Türkçede yok', 'Sondaki “g”yi neredeyse hiç söyleme; ses burundan çıkar.'),
    ('ɾ', 't', 'ipucu', 'İki ünlü arasındaki “t”, Amerikan konuşmasında hızlı ve hafif bir “d” gibi çıkar.'),
]
_UYARI_SIRA = {u[0]: n for n, u in enumerate(UYARI)}

def tr_from_espeak(ph):
    return tr_from_toks(parse_espeak(ph))

_R_UNLU = ('ɚ', 'ɜː', 'ɜ', 'ɝː', 'ɝ')
def tr_from_toks(toks):
    """toks: [(ses, vurgu|None)]. Dönüş: (heceler, vurgulu_hece_sırası ya da None, uyarı_kodları)"""
    is_v = lambda t: t[1] is not None
    yeni = []
    for k, t in enumerate(toks):                            # worry wˈɝːi: r sonraki ünlünün hecesine geçer (uö-ri)
        yeni.append(t)
        if t[0] in _R_UNLU and k + 1 < len(toks) and is_v(toks[k + 1]): yeni.append(('ɹ', None))
    toks = yeni
    # birincil vurgu: ˈ varsa o; yoksa ilk ˌ
    prim = next((i for i, t in enumerate(toks) if t[1] == 1), None)
    if prim is None: prim = next((i for i, t in enumerate(toks) if t[1] == 2), None)
    vidx = [i for i, t in enumerate(toks) if is_v(t)]
    if prim is None and len(vidx) == 1: prim = vidx[0]        # tek heceli küçük kelimeler (you, she): vurgu işareti yok
    codes = set()
    out = []
    n = len(toks)
    for i, (t, st) in enumerate(toks):
        nxt = toks[i + 1][0] if i + 1 < n else None
        if st is not None:                                  # ünlü
            s = TR_V.get(t)
            if s is None: s = '?'
            if t in ('iː', 'uː') and i != prim: s = s[0]    # uzunluk yalnız vurgulu hecede
            if t == 'ɐ' and i == prim: s = 'a'
            if t in _R_UNLU:
                codes.add('r')
                if nxt in ('ɹ', 'r') and i + 2 < n and is_v(toks[i + 2]):
                    s = s[:-1]                              # around ɚɹˈaʊnd: r sonraki hecenin başına geçer (ı-raund)
            if t == 'æ': codes.add('æ')
            out.append(s)
        else:                                               # ünsüz
            if t in ('ɹ', 'r') and i > 0 and toks[i - 1][0] in ('ɜː', 'ɜ', 'ɝː', 'ɝ', 'ɚ') and not (i + 1 < n and is_v(toks[i + 1])):
                out.append(''); continue                    # "ör" / "ır" zaten r'yi içeriyor
            if t == 'h' and i == n - 1 and i > 0 and is_v(toks[i - 1]):
                out.append(''); continue                    # "yeah" jˈɛh: sondaki h yazılmaz
            s = TR_C.get(t)
            if s is None: s = '?'
            if t == 'ŋ':
                if nxt in ('k', 'ɡ', 'g'): s = 'n'
                else: codes.add('ŋ')
            if t in ('θ', 'ð', 'w', 'ɾ'): codes.add(t)
            if t in ('ɹ', 'r'): codes.add('r')
            if t == 'ʔ': s = 't'                            # button bˈʌʔn̩ -> batın
            out.append(s)
    spans = syllabify([t for t, _ in toks], lambda t: t in IPA_VOWELS, tr=True)
    heceler = [''.join(out[a:b]) for a, b in spans]
    vurgu = None
    if prim is not None and len(spans) > 1:
        vurgu = next(k for k, (a, b) in enumerate(spans) if a <= prim < b)
    return heceler, vurgu, sorted(codes, key=lambda c: _UYARI_SIRA[c])

# ----------------------------------------------------------------------------------------------------------
# 2) CMU sözlüğü (ARPAbet) -> IPA (Cambridge Amerikan yazımı)
# ----------------------------------------------------------------------------------------------------------
@functools.lru_cache(maxsize=None)
def _cmu():
    import cmudict
    return cmudict.dict()

def cmu_variants(word):
    return _cmu().get(word.lower(), [])

A_V = {'AA': 'ɑː', 'AE': 'æ', 'AO': 'ɔː', 'AW': 'aʊ', 'AY': 'aɪ', 'EH': 'e', 'EY': 'eɪ', 'IH': 'ɪ', 'OW': 'oʊ', 'OY': 'ɔɪ',
       'UH': 'ʊ'}
A_C = {'B': 'b', 'CH': 'tʃ', 'D': 'd', 'DH': 'ð', 'F': 'f', 'G': 'ɡ', 'HH': 'h', 'JH': 'dʒ', 'K': 'k', 'L': 'l', 'M': 'm',
       'N': 'n', 'NG': 'ŋ', 'P': 'p', 'R': 'r', 'S': 's', 'SH': 'ʃ', 'T': 't', 'TH': 'θ', 'V': 'v', 'W': 'w', 'Y': 'j',
       'Z': 'z', 'ZH': 'ʒ'}
def _avowel(p):
    base, st = p[:-1], int(p[-1])
    if base == 'AH': return ('ə' if st == 0 else 'ʌ'), st
    if base == 'ER': return ('ɚ' if st == 0 else 'ɝː'), st
    if base == 'IY': return ('i' if st == 0 else 'iː'), st
    if base == 'UW': return ('u' if st == 0 else 'uː'), st
    return A_V[base], st

def arpa_to_ipa_toks(arpa):
    """ARPAbet -> [(ipa, vurgu|None)]; r'li ünlüler ve Amerikan hızlı t (t̬) uygulanır."""
    arpa = list(arpa)
    birler = [i for i, p in enumerate(arpa) if p.endswith('1')]
    for i in birler[:-1]: arpa[i] = arpa[i][:-1] + '2'           # outside: /ˌaʊtˈsaɪd/
    prim = next((i for i, p in enumerate(arpa) if p.endswith('1')), None)
    if prim is not None:                                   # ana vurgudan sonraki ikincil vurgu sözlüklerde gösterilmez
        for i in range(prim + 1, len(arpa)):
            if arpa[i].endswith('2'): arpa[i] = arpa[i][:-1] + '0'
    toks = []
    for p in arpa:
        if p[-1].isdigit(): toks.append(list(_avowel(p)))
        else: toks.append([A_C[p], None])
    n = len(toks)
    for i, (t, st) in enumerate(toks):
        if st is not None and i + 1 < n and toks[i + 1][0] == 'r' and (i + 2 >= n or toks[i + 2][1] is None):
            if t == 'iː' or t == 'i': toks[i][0] = 'ɪ'          # here /hɪr/
            if t == 'uː' or t == 'u': toks[i][0] = 'ʊ'          # tour /tʊr/
        if t == 't' and 0 < i < n - 1:
            prev, nxt = toks[i - 1], toks[i + 1]
            prev_ok = prev[1] is not None or (prev[0] == 'r' and i >= 2 and toks[i - 2][1] is not None)
            nasal = nxt[0] == 'ə' and i + 2 < n and toks[i + 2][0] == 'n'       # button: hızlı t değil
            if prev_ok and nxt[1] == 0 and not nasal: toks[i][0] = 't̬'
    return [tuple(x) for x in toks]

def ipa_string(toks):
    spans = syllabify([t for t, _ in toks], lambda t: t in IPA_VOWELS)
    syl_cnt = len(spans)
    out = []
    for a, b in spans:
        st = next((toks[i][1] for i in range(a, b) if toks[i][1] is not None), 0)
        mark = ('ˈ' if st == 1 else 'ˌ' if st == 2 else '') if syl_cnt > 1 else ''
        out.append(mark + ''.join(t for t, _ in toks[a:b]))
    return '/' + ''.join(out) + '/'

# ----------------------------------------------------------------------------------------------------------
# 3) Sözlük ile ses motorunu karşılaştırma (kaba ses sınıfları + ağırlıklı düzenleme uzaklığı)
# ----------------------------------------------------------------------------------------------------------
K_V = {'ɑː': 'O', 'ɑ': 'O', 'ɔː': 'O', 'ɔ': 'O', 'ə': '@', 'ɐ': '@', 'ᵻ': '@', 'ʌ': 'A', 'æ': 'Æ', 'ɛ': 'E', 'e': 'E',
       'ɚ': 'R', 'ɜː': 'R', 'ɜ': 'R', 'ɝː': 'R', 'ɝ': 'R', 'ɪ': 'I', 'i': 'i', 'iː': 'i', 'ʊ': 'U', 'u': 'u', 'uː': 'u',
       'aʊ': 'W', 'aɪ': 'Y', 'eɪ': 'e', 'oʊ': 'o', 'oː': 'o', 'o': 'o', 'ɔɪ': 'y', 'n̩': '@n', 'l̩': '@l'}
K_C = {'t': 'T', 'd': 'T', 'ɾ': 'T', 't̬': 'T', 'ʔ': 'T', 'ɹ': 'r', 'r': 'r', 'ɡ': 'g'}
NEAR = {frozenset('@A'): .3, frozenset('@I'): .4, frozenset('Ii'): .5, frozenset('Uu'): .5, frozenset('@R'): .6,
        frozenset('OA'): .6, frozenset('@E'): .7, frozenset('EÆ'): .7}
K_FINE = {'ɑ': 'ɑː', 'ɔ': 'ɔː', 'ɛ': 'e', 'ɜː': 'ɝː', 'ɜ': 'ɝː', 'ɝ': 'ɝː', 'ɐ': 'ə', 'ᵻ': 'ɪ', 'u': 'uː', 'i': 'iː', 'oː': 'oʊ'}
def coarse(toks):
    out = []
    for t, st in toks:
        if st is not None: out.extend(K_V.get(t, '?'))
        else: out.append(K_C.get(t, t))
    return out
def dist(a, b):
    m, n = len(a), len(b)
    d = [[0.0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1): d[i][0] = i
    for j in range(n + 1): d[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            c = 0 if a[i - 1] == b[j - 1] else NEAR.get(frozenset((a[i - 1], b[j - 1])), 1)
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + c)
    return d[m][n]

def _stress_vowel_class(toks):
    """Dönüş: (birincil vurgulu ünlünün sırası ya da None, ünlü sayısı) — sıra ünlüler arasındaki konumdur."""
    vs = [st for t, st in toks if st is not None]
    p = [k for k, st in enumerate(vs) if st == 1]
    if not p: p = [k for k, st in enumerate(vs) if st == 2]
    return (p[-1] if p else None), len(vs)

# ----------------------------------------------------------------------------------------------------------
# 4) Küçük kelimeler: güçlü ve zayıf okunuş   (tr güçlü, tr zayıf, ipa güçlü, ipa zayıf)
# ----------------------------------------------------------------------------------------------------------
ZAYIF = {
    'a': ('ey', 'ı', '/eɪ/', '/ə/'), 'an': ('en', 'ın', '/æn/', '/ən/'),
    'the': ('dı', 'dı (ünlüden önce: di)', '/ðə/', '/ðə/, ünlüden önce /ði/'), 'to': ('tuu', 'tı', '/tuː/', '/tə/'),
    'of': ('av', 'ıv', '/ʌv/', '/əv/'), 'and': ('end', 'ın', '/ænd/', '/ən/'), 'for': ('for', 'fır', '/fɔːr/', '/fɚ/'),
    'from': ('fram', 'frım', '/frʌm/', '/frəm/'), 'at': ('et', 'ıt', '/æt/', '/ət/'), 'can': ('ken', 'kın', '/kæn/', '/kən/'),
    'was': ('uaz', 'uız', '/wʌz/', '/wəz/'), 'were': ('uör', 'uır', '/wɝː/', '/wɚ/'),
    'have': ('hev', 'ıv', '/hæv/', '/həv/, /əv/'), 'has': ('hez', 'ız', '/hæz/', '/həz/, /əz/'),
    'had': ('hed', 'ıd', '/hæd/', '/həd/, /əd/'), 'do': ('duu', 'dı', '/duː/', '/də/'), 'does': ('daz', 'dız', '/dʌz/', '/dəz/'),
    'you': ('yuu', 'yı', '/juː/', '/jə/'), 'your': ('yor', 'yır', '/jɔːr/', '/jɚ/'), 'he': ('hii', 'i', '/hiː/', '/i/'),
    'her': ('hör', 'ır', '/hɝː/', '/ɚ/'), 'him': ('him', 'im', '/hɪm/', '/ɪm/'), 'his': ('hiz', 'iz', '/hɪz/', '/ɪz/'),
    'them': ('dem', 'dım', '/ðem/', '/ðəm/'), 'us': ('as', 'ıs', '/ʌs/', '/əs/'), 'some': ('sam', 'sım', '/sʌm/', '/səm/'),
    'than': ('den', 'dın', '/ðæn/', '/ðən/'), 'that': ('det', 'dıt (bağlaç olarak)', '/ðæt/', '/ðət/'),
    'but': ('bat', 'bıt', '/bʌt/', '/bət/'), 'or': ('or', 'ır', '/ɔːr/', '/ɚ/'), 'as': ('ez', 'ız', '/æz/', '/əz/'),
    'are': ('ar', 'ır', '/ɑːr/', '/ɚ/'), 'am': ('em', 'ım', '/æm/', '/əm/'), 'will': ('uil', 'ıl (’ll)', '/wɪl/', '/əl/'),
    'would': ('uud', 'uıd, ıd (’d)', '/wʊd/', '/wəd/, /əd/'), 'could': ('kud', 'kıd', '/kʊd/', '/kəd/'),
    'should': ('şud', 'şıd', '/ʃʊd/', '/ʃəd/'), 'must': ('mast', 'mıst', '/mʌst/', '/məst/'), 'be': ('bii', 'bi', '/biː/', '/bi/'),
    'been': ('bin', 'bın', '/bɪn/', '/bən/'), 'there': ('der', 'dır (there is)', '/ðer/', '/ðɚ/'),
    'just': ('cast', 'cıst', '/dʒʌst/', '/dʒəst/'), 'me': ('mii', 'mi', '/miː/', '/mi/'), 'we': ('uii', 'ui', '/wiː/', '/wi/'),
    'she': ('şii', 'şi', '/ʃiː/', '/ʃi/'),
}

# ----------------------------------------------------------------------------------------------------------
# 4b) Yazılışı aynı, okunuşu anlama göre değişen kelimeler: konuşmada en sık anlamın okunuşu (ARPAbet), anlam
#     Ses motoru başka okuyorsa kelime işaretlenir; ses üretiminde fonem düzeltmesi (PHON) yapılır.
# ----------------------------------------------------------------------------------------------------------
HOMOGRAF = {
    'live': ('L IH1 V', 'fiil: yaşamak'), 'use': ('Y UW1 Z', 'fiil: kullanmak'), 'close': ('K L OW1 Z', 'fiil: kapatmak'),
    'read': ('R IY1 D', 'fiil, şimdiki zaman: okumak'), 'excuse': ('IH0 K S K Y UW1 Z', 'fiil: affetmek (excuse me)'),
    'lead': ('L IY1 D', 'fiil: önderlik etmek'), 'tear': ('T IH1 R', 'isim: gözyaşı'), 'wind': ('W IH1 N D', 'isim: rüzgâr'),
    'minute': ('M IH1 N AH0 T', 'isim: dakika'), 'present': ('P R EH1 Z AH0 N T', 'isim: hediye / şimdiki'),
    'record': ('R EH1 K ER0 D', 'isim: kayıt'), 'object': ('AA1 B JH EH0 K T', 'isim: nesne'),
    'used': ('Y UW1 Z D', 'fiil: kullandı (used to = juːst ayrı öğretilir)'), 'house': ('HH AW1 S', 'isim: ev'),
    'does': ('D AH1 Z', 'fiil: yapar'), 'row': ('R OW1', 'isim: sıra'), 'bow': ('B AW1', 'fiil: eğilmek'),
    'worry': ('W ER1 IY0', 'Amerikan okunuşu; ses motoru İngiliz okuyuşu /ˈwʌri/ veriyor'),
    'nineteen': ('N AY2 N T IY1 N', 'tek başına -teen vurgulu (nayn-TİİN); ses motoru ilk heceyi vurguluyor, ninety ile karışır'),
    'thirteen': ('TH ER2 T IY1 N', '-teen vurgulu; thirty ile karışmasın'), 'fourteen': ('F AO2 R T IY1 N', '-teen vurgulu; forty ile karışmasın'),
    'fifteen': ('F IH2 F T IY1 N', '-teen vurgulu; fifty ile karışmasın'), 'sixteen': ('S IH2 K S T IY1 N', '-teen vurgulu; sixty ile karışmasın'),
    'seventeen': ('S EH2 V AH0 N T IY1 N', '-teen vurgulu; seventy ile karışmasın'), 'eighteen': ('EY2 T IY1 N', '-teen vurgulu; eighty ile karışmasın'),
}

# ----------------------------------------------------------------------------------------------------------
# 5) Elle düzeltmeler: kelime -> (heceler, vurgulu hece sırası ya da None, neden)
# ----------------------------------------------------------------------------------------------------------
ELLE = {   # yalnız ses motorunun okuyuşu Türkçe harflerle yanıltıcı olacaksa; okunuş kayıtla aynı kalmalı
    'yeah': (['yea'], None, 'ses motoru jˈɛh; sondaki h duyulmaz, "yea" gibi duyulur'),
    'husband': (['haz', 'bınd'], 0, 'ses motoru hˈʌsbənd (s) okuyor; sözlük /ˈhʌzbənd/ (z) — kayıt PHON ile z okutulur (16 Aralık 2026)'),
}
ELLE_IPA = {   # CMU sözlüğünün okunuşu öğrenci sözlüklerinden farklıysa (Cambridge Amerikan)
    'yeah': ('/jeə/', 'CMU /jæ/; Cambridge /jeə/'),
    'around': ('/əˈraʊnd/', 'CMU /ɚˈaʊnd/; Cambridge /əˈraʊnd/'),
    'yourself': ('/jɔːrˈself/', 'CMU vurguyu ilk heceye koyuyor; kayıt ve Cambridge ikinci hecede'),
    'anybody': ('/ˈenibɑːdi/', 'kayıttaki okuyuş (ɑː); Cambridge /ˈen.iˌbɑː.di/'),
    'saturday': ('/ˈsæt̬ɚdeɪ/', 'kayıttaki okuyuş (-deɪ), öbür günlerle aynı'),
}

# ----------------------------------------------------------------------------------------------------------
# Hepsi bir arada
# ----------------------------------------------------------------------------------------------------------
def analiz(word):
    w = word.strip()
    r = {'kelime': w, 'isaret': [], 'bilgi': []}
    try:
        kph = kokoro_phonemes(w)
    except Exception as e:                                   # kokoro-onnx yoksa
        kph = None; r['isaret'].append('ses motoru sesleri alınamadı: %s' % e)
    r['kokoro'] = kph
    if kph:
        hec, vur, codes = tr_from_espeak(kph)
        r['heceler'], r['vurgu'], r['uyari'] = hec, vur, codes
    variants = cmu_variants(w)
    if variants:
        cand = [arpa_to_ipa_toks(v) for v in variants]
        if kph:
            ktoks = parse_espeak(kph); kc = coarse(ktoks)
            kv = [K_FINE.get(t, t) for t, st in ktoks if st is not None]
            def exact(c):
                cv = [K_FINE.get(t, t) for t, st in c if st is not None]
                return sum(1 for x, y in zip(cv, kv) if x == y)
            ks0, kn0 = _stress_vowel_class(ktoks)
            def vurgu_ceza(c):
                cs0, cn0 = _stress_vowel_class(c)
                return 1.0 if (cn0 == kn0 and cn0 > 1 and ks0 is not None and cs0 is not None and cs0 != ks0) else 0.0
            scored = sorted(((dist(coarse(c), kc) + vurgu_ceza(c), -exact(c), i) for i, c in enumerate(cand)))
            best_d, _, best_i = scored[0]
            best_d = dist(coarse(cand[best_i]), kc)
            r['mesafe'] = round(best_d, 2)
            ks, kn = _stress_vowel_class(ktoks)
            cs, cn = _stress_vowel_class(arpa_to_ipa_toks(variants[best_i]))
            if best_d >= 1: r['isaret'].append('sözlük ile ses motoru farklı (uzaklık %.1f)' % best_d)
            if kn == cn and kn > 1 and ks is not None and cs is not None and ks != cs:
                r['isaret'].append('vurgu farklı: sözlükte %d., ses motorunda %d. hece' % (cs + 1, ks + 1))
        else:
            best_i = 0
        r['ipa'] = ipa_string(cand[best_i])
        r['cmu'] = ' '.join(variants[best_i])
        if len(variants) > 1:
            r['bilgi'].append('sözlükte %d okunuş var (%d. seçildi)' % (len(variants), best_i + 1))
    else:
        r['ipa'] = None
        r['isaret'].append('CMU sözlüğünde yok')
    lw = w.lower()
    if lw in HOMOGRAF:
        arpa, anlam = HOMOGRAF[lw]
        it = arpa_to_ipa_toks(arpa.split())
        r['ipa'], r['cmu'] = ipa_string(it), arpa
        kt = parse_espeak(kph) if kph else None
        farkli = (not kph) or dist(coarse(it), coarse(kt)) >= 1
        if kph and not farkli:                                       # sesler aynı olsa da vurgu yeri farklı olabilir
            (a1, n1), (a2, n2) = _stress_vowel_class(it), _stress_vowel_class(kt)
            farkli = n1 == n2 and n1 > 1 and a1 is not None and a2 is not None and a1 != a2
        if farkli:
            if kph:
                r['isaret'].append('eş yazımlı: ses motoru %s okuyor, öğretilecek okunuş %s (%s) — seste PHON düzeltmesi gerekir'
                                   % (kph, r['ipa'], anlam))
            hec, vur, codes = tr_from_toks(it)                 # kayıt düzeltilmiş okunuşla üretilecek
            r['heceler'], r['vurgu'], r['uyari'] = hec, vur, codes
    if lw in ELLE_IPA:
        r['ipa'] = ELLE_IPA[lw][0]; r['bilgi'].append('IPA elle: ' + ELLE_IPA[lw][1])
    if lw in ELLE:
        h, v, why = ELLE[lw]
        r['heceler'], r['vurgu'] = h, v
        r['isaret'].append('elle düzeltildi: ' + why)
    if lw in ZAYIF:
        g, z, ig, iz = ZAYIF[lw]
        r['guclu'], r['zayif'], r['ipa_guclu'], r['ipa_zayif'] = g, z, ig, iz
        r['heceler'], r['vurgu'] = [g], None                         # kartın ana okunuşu = tek başına (kelime sesiyle aynı)
        r['ipa'] = ig.split(',')[0].strip()                          # IPA da tek başına biçimi gösterir
        guclu_toks = parse_espeak(ig.split(',')[0].strip().strip('/'))
        if kph and dist(coarse(guclu_toks), coarse(parse_espeak(kph))) >= 1:
            r['isaret'].append('küçük kelime: ses motoru tek başına %s okuyor; kelime sesi güçlü biçimle (%s) üretilmeli — PHON' % (kph, ig))
    if 'heceler' in r:
        r['tr'] = ''.join(r['heceler'])
        r['tr_md'] = ''.join(('**%s**' % h if k == r['vurgu'] else h) for k, h in enumerate(r['heceler']))
        r['uyari_metin'] = [dict(kod=c, ses=s, etiket=e, ipucu=t) for c, s, e, t in UYARI if c in r.get('uyari', [])][:2]
    return r

# ----------------------------------------------------------------------------------------------------------
# Kendi kendini sınama: bu kelimelerde beklenen Türkçe okunuş (vurgulu hece **…**) ve IPA
# ----------------------------------------------------------------------------------------------------------
BEKLENEN = {
    'think': ('tink', '/θɪŋk/'), 'thing': ('ting', '/θɪŋ/'), 'about': ('ı**baut**', '/əˈbaʊt/'),
    'water': ('**uo**dır', '/ˈwɔːt̬ɚ/'), 'what': ('uat', '/wʌt/'), 'work': ('uörk', '/wɝːk/'), 'have': ('hev', '/hæv/'),
    'people': ('**pii**pıl', '/ˈpiːpəl/'), 'little': ('**li**dıl', '/ˈlɪt̬əl/'), 'better': ('**be**dır', '/ˈbet̬ɚ/'),
    'mother': ('**ma**dır', '/ˈmʌðɚ/'), 'because': ('bi**kaz**', '/bɪˈkʌz/'), 'go': ('gou', '/ɡoʊ/'), 'know': ('nou', '/noʊ/'),
    'okay': ('ou**key**', '/ˌoʊˈkeɪ/'), 'now': ('nau', '/naʊ/'), 'time': ('taym', '/taɪm/'), 'very': ('**ve**ri', '/ˈveri/'),
    'would': ('uud', '/wʊd/'), 'you': ('yuu', '/juː/'), 'see': ('sii', '/siː/'), 'she': ('şii', '/ʃiː/'),
    'much': ('maç', '/mʌtʃ/'), 'just': ('cast', '/dʒʌst/'), 'here': ('hir', '/hɪr/'), 'there': ('der', '/ðer/'),
    'sorry': ('**sa**ri', '/ˈsɑːri/'), 'together': ('tı**ge**dır', '/təˈɡeðɚ/'), 'something': ('**sam**ting', '/ˈsʌmθɪŋ/'),
    'really': ('**ri**ıli', '/ˈriːli/'), 'actually': ('**ek**çuıli', '/ˈæktʃuəli/'), 'outside': ('aut**sayd**', '/ˌaʊtˈsaɪd/'),
    'expect': ('eks**pekt**', '/ɪkˈspekt/'), 'worry': ('**uö**ri', '/ˈwɝːi/'), 'around': ('ı**raund**', '/əˈraʊnd/'), 'yeah': ('yea', None), 'remember': ('ri**mem**bır', '/rɪˈmembɚ/'),
    'button': ('**ba**tın', '/ˈbʌtən/'), 'everything': ('**ev**riting', '/ˈevriθɪŋ/'), 'probably': ('**pra**bıbli', '/ˈprɑːbəbli/'),
    'live': ('liv', '/lɪv/'), 'thirteen': ('tör**tiin**', '/ˌθɝːˈtiːn/'), 'eighteen': ('ey**tiin**', '/ˌeɪˈtiːn/'), 'nineteen': ('nayn**tiin**', '/ˌnaɪnˈtiːn/'), 'than': ('den', '/ðæn/'), 'yourself': ('yor**self**', '/jɔːrˈself/'), 'during': ('**du**ring', None), 'around': ('ı**raund**', None), 'excuse': ('iks**kyuuz**', '/ɪkˈskjuːz/'), 'minute': ('**mi**nit', '/ˈmɪnət/'), 'use': ('yuuz', '/juːz/'), 'want': ('uont', '/wɔːnt/'), 'family': ('**fe**mili', None),
}
def _test():
    bad = 0
    for w, (tr, ipa) in BEKLENEN.items():
        r = analiz(w)
        ok_tr = r.get('tr_md') == tr
        ok_ipa = ipa is None or r.get('ipa') == ipa
        if not (ok_tr and ok_ipa):
            bad += 1
            print('UYMADI  %-10s tr=%-14s (beklenen %-14s) ipa=%-14s (beklenen %s)  kokoro=%s  %s' % (
                w, r.get('tr_md'), tr, r.get('ipa'), ipa, r.get('kokoro'), '; '.join(r['isaret'])))
    print('%d kelime, %d uymadı' % (len(BEKLENEN), bad))
    return bad == 0

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a == ['--test']:
        sys.exit(0 if _test() else 1)
    if a[0] == '--json':
        words = [w for x in open(a[1], encoding='utf-8') if not x.startswith('#') for w in x.split()]
        json.dump([analiz(w) for w in words], sys.stdout, ensure_ascii=False, indent=1)
        sys.exit(0)
    for w in a:
        r = analiz(w)
        print('%-10s %-14s %-16s kokoro=%-14s uyarı=%-8s %s%s' % (
            w, r.get('tr_md'), r.get('ipa'), r.get('kokoro'), ','.join(r.get('uyari', [])),
            ('zayıf: %s / %s  ' % (r['guclu'], r['zayif'])) if 'zayif' in r else '', '; '.join(r['isaret'] + r['bilgi'])))
