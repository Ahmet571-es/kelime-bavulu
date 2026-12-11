#!/usr/bin/env python3
"""Kelime Bavulu — ORTAK SES ARACI. Bütün gruplar kayıtları yalnız bununla üretir; gruplar bu dosyayı değiştirmez
(hata bulunursa grup raporuna yazılır, düzeltmeyi Birleştirme sohbeti yapar). ingilizce/kaynak/tts.py, asr.py, gen.py'den uyarlandı.

Ne yapar: icerik/*.json dosyalarındaki her kelime (kadın + erkek ses) ve her kalıp (kalıbın "ses" alanındaki ses) için kaydı
Kokoro ile üretir, Whisper small.en ile dinleyip metinle karşılaştırır; tutmazsa başka hızla yeniden üretir. Sonuç rapor/ses/ altına.
Kayıt dosyası: ses/<kimlik>.mp3   — kimlik metinden, ses kodundan (k/e) ve varsa fonem düzeltmesinden türetilir: kimlik().

Kurulum (bir kez):  bash kaynak/ses_kur.sh
Kullanım:
  python3 kaynak/ses.py uret icerik/gun-03.json [icerik/gun-04.json …]    eksik kayıtları üretir ve denetler
  python3 kaynak/ses.py uret --yeniden icerik/gun-03.json                  hepsini baştan üretir
  python3 kaynak/ses.py denetle icerik/gun-03.json …                       var olan kayıtları yeniden dinler (üretmez)
  python3 kaynak/ses.py fonem "I live here."                               ses motorunun okuyacağı fonemler
"""
import hashlib, json, os, re, subprocess, sys, unicodedata
import numpy as np

KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
MODEL = os.environ.get('KB_MODEL', '/home/claude/modeller')
SES_DIR = os.path.join(KOK, 'ses')
RAPOR_DIR = os.path.join(KOK, 'rapor', 'ses')

KADIN = 'af_heart'          # kadın ses (Kokoro'nun en iyi Amerikan sesi)
ERKEK = 'am_michael'        # erkek ses — 11 Aralık 2026'da seçildi (seçim sonuçları PARALEL.md bölüm 6)
SESLER = {'k': KADIN, 'e': ERKEK}
HIZLAR = [0.92, 1.0, 0.85, 0.96]     # ilk hız varsayılan; konuşma tanımadan geçmezse sırayla denenir

# Kelime kayıtlarında (kelime tek başına) uygulanan fonem düzeltmeleri — veri/okunus.json'daki "PHON" işaretleri
FONEM = {
    'live': [('lˈaɪv', 'lˈɪv')], 'use': [('jˈuːs', 'jˈuːz')], 'close': [('klˈoʊs', 'klˈoʊz')],
    'worry': [('wˈʌɹi', 'wˈɜːɹi')], 'than': [('ðɐn', 'ðˈæn')],
    'thirteen': [('θˈɜːtiːn', 'θˌɜːtˈiːn')], 'fourteen': [('fˈɔːɹtiːn', 'fˌɔːɹtˈiːn')], 'fifteen': [('fˈɪftiːn', 'fˌɪftˈiːn')],
    'sixteen': [('sˈɪkstiːn', 'sˌɪkstˈiːn')], 'seventeen': [('sˈɛvəntˌiːn', 'sˌɛvəntˈiːn')], 'eighteen': [('ˈeɪtiːn', 'ˌeɪtˈiːn')],
    'nineteen': [('nˈaɪntiːn', 'nˌaɪntˈiːn')],
}
# Kalıplarda bu kelimeler geçiyorsa yazar fonemlere bakmak zorundadır (python3 kaynak/ses.py fonem "…"):
# yanlışsa kalıba "phon": [["yanlış", "doğru"]] yazar, doğruysa "phon_kontrol": true yazar (icerik_denetle.py bunu arar).
RISKLI = set('''live lives lived living use used uses close closed closer read lead minute minutes record present excuse
 worry wind tear does row bow wound house houses content object desert live'''.split()) | set(FONEM)

# ---------------------------------------------------------------------------------------------------------
# Ses üretimi (Kokoro)
# ---------------------------------------------------------------------------------------------------------
_k = None
def K():
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro
        _k = Kokoro(os.path.join(MODEL, 'kokoro-v1.0.onnx'), os.path.join(MODEL, 'voices-v1.0.bin'))
    return _k

def ttsmetin(t):
    t = t.strip()
    if t[-1] not in '.!?': t += '.'
    return t[0].upper() + t[1:]

_UNLU = re.compile(r'[aeiouæɑɐɔəɛɜɪʊʌɚɝ]')
def fonem(metin, phon=None, tek=False):
    """Ses motoruna gidecek fonemler (düzeltmeler uygulanmış). tek=True: tek kelime kaydı — vurgusuz okunan küçük
    kelimelere (it, he, a …) vurgu eklenir; vurgusuz tek kelime yutulmuş, belirsiz çıkıyor."""
    ph = K().tokenizer.phonemize(ttsmetin(metin), 'en-us').strip()
    ph = ph.replace('ɔɪ', 'oɪ')                                  # ingilizce'den: boy / toilet daha doğal
    ph = re.sub(r'j([ˈˌ]?)ɛh', r'j\1eə', ph)                      # yeah: motor "jˈɛh" okuyup sondaki h'yi seslendiriyor ("yaheh")
    for a, b in (phon or []): ph = ph.replace(a, b)
    if tek and 'ˈ' not in ph and 'ˌ' not in ph:
        m = _UNLU.search(ph)
        if m: ph = ph[:m.start()] + 'ˈ' + ph[m.start():]
    return ph

def _trim(x, sr, thr=0.012):
    a = np.abs(x); idx = np.where(a > thr)[0]
    if len(idx) == 0: return x
    s = max(0, idx[0] - int(0.02 * sr)); e = min(len(x), idx[-1] + int(0.06 * sr))
    y = x[s:e].copy()
    f = int(0.008 * sr); y[:f] *= np.linspace(0, 1, f); g = int(0.03 * sr); y[-g:] *= np.linspace(1, 0, g)
    return y

def _pad(x, sr, pre=0.3, post=0.35):
    return np.concatenate([np.zeros(int(pre * sr), np.float32), x, np.zeros(int(post * sr), np.float32)])

def _norm(x, peak=0.89):
    m = np.max(np.abs(x)) or 1
    return x * (peak / m)

def _mp3(x, sr, path):
    p = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-ar', '24000', '-ac', '1',
                        '-c:a', 'libmp3lame', '-b:a', '48k', path], input=x.astype(np.float32).tobytes(), capture_output=True)
    if p.returncode: raise RuntimeError(p.stderr.decode())

def uret_dosya(metin, ses, hiz, phon, yol, tek=False, kuyruk_ms=0, cumle=False):
    """Kaydı üretir. kuyruk_ms: sondaki kalıntı sesi kes (have → "halves"). cumle: kelimeyi "word. word. X." cümlesinin sonunda
    üretip kes (tek başına üretilince başında kayma olan kelimeler: it → "yet")."""
    ph = fonem(metin, phon, tek)
    x, sr = K().create(('wˈɜːd. wˈɜːd. ' + ph) if cumle else ph, voice=SESLER[ses], speed=hiz, lang='en-us', is_phonemes=True)
    x = np.asarray(x, dtype=np.float32)
    if cumle:
        x = _son_kelime(x, sr)
        if x is None: return None
    x = _trim(x, sr)
    if kuyruk_ms:
        x = x[:len(x) - int(kuyruk_ms / 1000 * sr)].copy(); g = int(0.03 * sr); x[-g:] *= np.linspace(1, 0, g)
    if not 0.15 <= len(x) / sr <= 3.0 and cumle: return None
    _mp3(_pad(_norm(x), sr), sr, yol)
    return ph

def _son_kelime(x, sr, esik=0.012, en_az=0.06):
    """Cümledeki en uzun sessizlikten sonrası (ingilizce gen.py _tail uyarlaması)."""
    fr = int(.01 * sr); n = len(x) // fr
    sil = np.array([np.sqrt(np.mean(x[i * fr:(i + 1) * fr] ** 2)) for i in range(n)]) < esik
    best = None; i = 20
    while i < n:
        if sil[i]:
            j = i
            while j < n and sil[j]: j += 1
            if j < n - 5 and (best is None or j - i > best[1] - best[0]): best = (i, j)
            i = j
        else: i += 1
    if best is None or (best[1] - best[0]) * .01 < en_az: return None
    return x[max(0, best[1] * fr - int(.02 * sr)):]

# ---------------------------------------------------------------------------------------------------------
# Konuşma tanıma (Whisper small.en, sherpa-onnx) ve karşılaştırma
# ---------------------------------------------------------------------------------------------------------
_rec = None
def _tani():
    global _rec
    if _rec is None:
        import sherpa_onnx
        m = os.path.join(MODEL, 'sherpa-onnx-whisper-small.en')
        _rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=m + '/small.en-encoder.onnx', decoder=m + '/small.en-decoder.onnx',
                                                          tokens=m + '/small.en-tokens.txt', num_threads=2, language='en', task='transcribe')
    return _rec

def dinle(yol):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', yol, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.float32)
    r = _tani(); s = r.create_stream(); s.accept_waveform(16000, x); r.decode_stream(s)
    return s.result.text.strip()

ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def _sayi(n):
    n = int(n)
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ('' if n % 10 == 0 else ' ' + ONES[n % 10])
    if n < 1000: return ONES[n // 100] + ' hundred' + ('' if n % 100 == 0 else ' ' + _sayi(n % 100))
    if n < 1000000: return _sayi(n // 1000) + ' thousand' + ('' if n % 1000 == 0 else ' ' + _sayi(n % 1000))
    return _sayi(n // 1000000) + ' million' + ('' if n % 1000000 == 0 else ' ' + _sayi(n % 1000000))
# Eş sesliler: konuşma tanıma hangisini yazarsa yazsın aynı sayılır
_ES = '''two to too|four for|there their theyre|your youre|hi high|bye by buy|no know|i eye|here hear|right write|eight ate|one won
|its its|our hour|see sea|son sun|new knew|where wear|piece peace|would wood|wait weight|week weak|whole hole|meet meat|way weigh
|be bee|so sew|read red|weather whether|which witch|pair pear|ok okay|alright all right|hey hay|oh o owe|mr mister|dear deer|wear ware
|sale sail|sell cell|fair fare|break brake|plane plain|mail male|road rode|threw through|aunt ant|cent sent scent|whose whos
|yeah yea|bye bye|its it s'''
ES = {}
for _g in _ES.replace('\n', '').split('|'):
    _w = _g.split()
    for _x in _w: ES[_x] = _w[0]
YAZIM = {'colour': 'color', 'favourite': 'favorite', 'centre': 'center', 'mum': 'mom', 'grey': 'gray', 'travelling': 'traveling'}
def kanon(t):
    t = t.lower().replace('’', "'").replace('-', ' ')
    t = ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn')
    t = re.sub(r'(\d+)(st|nd|rd|th)\b', r'\1', t)
    t = re.sub(r'\$\s*(\d+)', lambda m: m.group(1) + ' dollars', t)
    t = re.sub(r'(\d+)\s*%', lambda m: m.group(1) + ' percent', t)
    t = re.sub(r'(\d+)', lambda m: ' ' + _sayi(m.group(1)) + ' ', t)
    t = re.sub(r"[^a-z' ]", ' ', t).replace("'", '')
    t = t.replace('all right', 'alright')
    return ' '.join(ES.get(w, w) for w in (YAZIM.get(w, w) for w in t.split()))

_tas = {}
def tasiyici(yol, metin, ses):
    """Tek kelime kaydının ikinci denetimi: aynı sesle üretilmiş "The word is" + kayıt birlikte dinlenir.
    Bağlamsız tek küçük kelimede (of, a, I, yeah) konuşma tanıma zorlanır; bağlam içinde doğru duyulursa kayıt doğrudur."""
    if ses not in _tas:
        ph = K().tokenizer.phonemize('The word is', 'en-us').strip()
        x, sr = K().create(ph, voice=SESLER[ses], speed=HIZLAR[0], lang='en-us', is_phonemes=True)
        _tas[ses] = (_trim(np.asarray(x, dtype=np.float32), sr), sr)
    c, sr = _tas[ses]
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', yol, '-f', 'f32le', '-ac', '1', '-ar', str(sr), '-'], capture_output=True, check=True).stdout
    w = _trim(np.frombuffer(raw, dtype=np.float32).copy(), sr)
    y = np.concatenate([np.zeros(int(.3 * sr), np.float32), c, np.zeros(int(.15 * sr), np.float32), w, np.zeros(int(.35 * sr), np.float32)])
    _mp3(y, sr, '/tmp/_kb_tas.mp3')
    got = dinle('/tmp/_kb_tas.mp3')
    return got, ayni(got, 'the word is ' + metin)

def ayni(duyulan, metin):
    a, b = kanon(duyulan), kanon(metin)
    return a == b or a.replace(' ', '') == b.replace(' ', '')

# ---------------------------------------------------------------------------------------------------------
# Kimlik (dosya adı) ve iş listesi
# ---------------------------------------------------------------------------------------------------------
def kimlik(metin, ses, phon=None):
    """Aynı metin + ses (+ düzeltme) her yerde aynı dosya adını verir; farklı metinler farklı ad alır."""
    t = metin.strip().replace('’', "'")
    son = {'?': '_q', '!': '_x'}.get(t[-1:], '')
    s = re.sub(r"'", '_', t.lower())
    s = re.sub(r'[^a-z0-9_ ]+', ' ', s)
    s = re.sub(r'\s+', '-', s.strip())
    if len(s) > 60: s = s[:50] + '-' + hashlib.sha1(s.encode()).hexdigest()[:8]
    k = '%s%s.%s' % (s, son, ses)
    if phon: k += '.' + hashlib.sha1(json.dumps(phon, ensure_ascii=False).encode()).hexdigest()[:6]
    return k

def isler(dosya):
    """Bir içerik dosyasındaki bütün kayıtlar: (kimlik, metin, ses, phon, tür, kelime)."""
    out = []
    for e in json.load(open(dosya, encoding='utf-8')):
        w = e['kelime']
        phon = FONEM.get(w)
        for ses in ('k', 'e'):
            out.append((kimlik(e['yazim'], ses, phon), e['yazim'], ses, phon, 'kelime', w))
        for kp in e.get('kaliplar', []):
            ph = kp.get('phon')
            out.append((kimlik(kp['en'], kp['ses'], ph), kp['en'], kp['ses'], ph, 'kalip', w))
    return out

def _rapor_yolu(dosya):
    return os.path.join(RAPOR_DIR, os.path.basename(dosya).replace('.json', '.ses.json'))

def calis(dosyalar, uretme=False, yeniden=False):
    os.makedirs(SES_DIR, exist_ok=True); os.makedirs(RAPOR_DIR, exist_ok=True)
    genel = {'gecti': 0, 'supheli': 0, 'yeniden_uretildi': 0, 'atlandi': 0, 'yok': 0}
    for dosya in dosyalar:
        eski = {}
        if os.path.exists(_rapor_yolu(dosya)):
            eski = {r['kimlik']: r for r in json.load(open(_rapor_yolu(dosya), encoding='utf-8'))}
        sonuc, gorulen = [], set()
        for kim, metin, ses, phon, tur, kelime in isler(dosya):
            if kim in gorulen: continue
            gorulen.add(kim)
            yol = os.path.join(SES_DIR, kim + '.mp3')
            if not uretme:
                if not os.path.exists(yol):
                    sonuc.append(dict(kimlik=kim, metin=metin, ses=ses, tur=tur, kelime=kelime, durum='yok')); genel['yok'] += 1; continue
                got = dinle(yol); ok = ayni(got, metin)
                if not ok and tur == 'kelime':
                    got_t, ok = tasiyici(yol, metin, ses); got += ' | [the word is] ' + got_t
                sonuc.append(dict(eski.get(kim, {}), kimlik=kim, metin=metin, ses=ses, tur=tur, kelime=kelime, duyulan=got,
                                  durum='gecti' if ok else 'supheli'))
                genel['gecti' if ok else 'supheli'] += 1; continue
            if os.path.exists(yol) and not yeniden and eski.get(kim, {}).get('durum') == 'gecti':
                sonuc.append(eski[kim]); genel['atlandi'] += 1; continue
            denemeler = []; ok = False; yol_adi = None; tek = tur == 'kelime'
            def dene(etiket, hiz, **kw):
                tmp = '/tmp/_kb_aday.mp3'
                ph_ = uret_dosya(metin, ses, hiz, phon, tmp, tek=tek, **kw)
                if ph_ is None: denemeler.append(dict(yol=etiket, hiz=hiz, duyulan='(kesilemedi)')); return None
                got = dinle(tmp)
                if ayni(got, metin):
                    denemeler.append(dict(yol=etiket, hiz=hiz, duyulan=got)); os.replace(tmp, yol); return ph_
                if tek:                                               # tek kelime: bağlam içinde ikinci denetim
                    got_t, ok_t = tasiyici(tmp, metin, ses)
                    denemeler.append(dict(yol=etiket, hiz=hiz, duyulan=got + ' | [the word is] ' + got_t))
                    if ok_t: os.replace(tmp, yol); return ph_
                else:
                    denemeler.append(dict(yol=etiket, hiz=hiz, duyulan=got))
                return None
            adaylar = [('dogrudan', h, {}) for h in HIZLAR]
            if tek:
                adaylar += [('kuyruk-%d' % k, h, dict(kuyruk_ms=k)) for k in (80, 120, 160) for h in HIZLAR[:2]]
                adaylar += [('cumle-kes', h, dict(cumle=True)) for h in HIZLAR[:2]]
            ph = None
            for etiket, hiz, kw in adaylar:
                ph = dene(etiket, hiz, **kw)
                if ph is not None: ok = True; yol_adi = etiket; break
            if not ok:                                                # hiçbiri geçmedi: varsayılan kayıt kalır, şüpheli
                ph = uret_dosya(metin, ses, HIZLAR[0], phon, yol, tek=tek)
            durum = 'gecti' if ok else 'supheli'
            genel[durum] += 1
            if len(denemeler) > 1 and ok: genel['yeniden_uretildi'] += 1
            if ok and yol_adi != 'dogrudan': genel.setdefault('yol_' + yol_adi.split('-')[0], 0); genel['yol_' + yol_adi.split('-')[0]] += 1
            sonuc.append(dict(kimlik=kim, metin=metin, ses=ses, tur=tur, kelime=kelime, fonem=ph, phon=phon,
                              hiz=denemeler[-1]['hiz'] if ok else HIZLAR[0], yol=yol_adi, duyulan=denemeler[-1]['duyulan'] if ok else denemeler[0]['duyulan'],
                              deneme=len(denemeler), durum=durum, denemeler=denemeler if not ok else None))
            print('%-8s %-40s %s' % (durum, kim, (yol_adi or '') if ok else ' / '.join(d['duyulan'] for d in denemeler[:4])), flush=True)
        json.dump(sonuc, open(_rapor_yolu(dosya), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        s = [r for r in sonuc if r['durum'] == 'supheli']
        print('%s: %d kayıt, %d şüpheli%s' % (os.path.basename(dosya), len(sonuc), len(s), (': ' + ', '.join(r['kimlik'] for r in s)) if s else ''))
    print('TOPLAM:', genel)
    return genel

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(0)
    if a[0] == 'fonem':
        for t in a[1:]: print(fonem(t))
    elif a[0] == 'uret':
        yen = '--yeniden' in a
        calis([x for x in a[1:] if not x.startswith('--')], uretme=True, yeniden=yen)
    elif a[0] == 'denetle':
        calis(a[1:], uretme=False)
    else:
        print(__doc__)
