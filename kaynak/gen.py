#!/usr/bin/env python3
"""Kelime Bavulu ses üretimi ve denetimi (Aşama 2, 11 Aralık 2026).

Girdi: kaynak/clips.json (build.py yazar): {"clips": {numara: {"text", "voice" ("f"/"m"), "kind" ("w" kelime / "k" kalıp), "word", "phon"}}}
Çıktı: a/<numara>.mp3 (depo kökü), kaynak/ses_rapor.json

Her kayıt iki denetimden geçer (PLAN.md bölüm 5):
  1. Konuşma tanıma (Whisper small.en): tanınan metin beklenenle aynı mı (ses.same: eş sesliler, sayılar, yazım farkları).
     Tek kelimelik kayıtlarda Whisper bağlamsız kısa sesi sık sık yanlış yazıyor ("be" → "B", "have" → "halves"). Bu yüzden kelime kaydı
     ayrıca bir TAŞIYICI cümlenin sonunda dinlenir: aynı sesle üretilmiş "The word is" + yayınlanacak dosyanın kendisi → "the word is have".
     İkisinden biri tutarsa geçer; ikisi de tutmazsa başka hızla yeniden üretilir (ses değişmez: kartta "kadın / erkek sesi" yazıyor).
  2. Fonem denetimi: ses motoruna giden fonemler (PHON düzeltmesi uygulanmış) beklenen okunuşla aynı mı. Kelimede beklenen okunuş
     veri/okunus.json "kokoro" alanıdır (kartta yazan okunuş bundan üretildi). Kalıplarda tools/phoncheck mantığı: eş yazımlı kelimeler.
Kullanım: python3 kaynak/gen.py [numara …] [--hepsi]   (numara verilirse yalnız onlar yeniden üretilir)
"""
import sys, os, json, re, time
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import numpy as np
import tts, asr, ses

VOICE = {'f': 'af_heart', 'm': None}      # erkek ses build.py'deki ERKEK sabitinden gelir (clips.json "male")
SPEEDS = [.92, 1.0, .85]
OKU = {o['kelime']: o for o in json.load(open(ROOT + '/veri/okunus.json'))}
STRESS = re.compile(r'[ˈˌ]')
_car = {}

def carrier(voice, speed):
    k = (voice, speed)
    if k not in _car: _car[k] = ses.render('The word is', voice, speed)[0]
    return _car[k]

def genel(ph):
    """Her kayda uygulanan düzeltmeler. yeah: ses motoru "jˈɛh" okuyup sondaki h'yi seslendiriyor → /jeə/ (ana daldaki ses.py ile aynı düzeltme)."""
    return re.sub(r'j([ˈˌ]?)ɛh', r'j\1eə', ph)

def phon_final(text, fix):
    ph = genel(ses.phon(text)).replace('ɔɪ', 'oɪ').replace('lˈaɪv', 'lˈɪv').replace('klˈoʊs', 'klˈoʊz')
    for a, b in fix: ph = ph.replace(a, b)
    return ph

def word_phon_ok(word, ph, fix=()):
    """Beklenen: okunus.json "kokoro" alanı. Kelimeye PHON düzeltmesi verildiyse (içerikte 'w:<kelime>'; use, than) beklenen, düzeltilmiş
    "kokoro" olur ve bu, kartta yazan IPA ile de aynı olmalıdır (ör. use: jˈuːs → juːz = /juːz/) — düzeltmenin kendisi de denetlenir."""
    o = OKU.get(word) or OKU.get(word.lower())
    if not o: return False, 'okunus.json\'da yok'
    got = STRESS.sub('', re.sub(r'[.,!?]', '', ph)).strip()
    # phon_final() her kayıtta ɔɪ'yi oɪ olarak ses motoruna veriyor (ses.py render() ile aynı kural); beklenen okunuşa da aynı kural
    # uygulanır, yoksa ɔɪ'li her kelime (point, boy) sahte uyuşmazlık verir (Gün 13–14'te eklendi; kartın IPA'sı /ɔɪ/ olarak kalır).
    want = genel(o['kokoro']).replace('ɔɪ', 'oɪ')
    for a, b in fix: want = want.replace(a, b)
    want = STRESS.sub('', want).strip()
    if fix:
        ipa = STRESS.sub('', o.get('ipa_guclu') or o['ipa']).strip('/ ').replace('ɔɪ', 'oɪ')
        # Gün 21–22: ses motorunun Amerikan yazımı r'li ünlüyü ɜː (work wˈɜːk), ünlü önünde ɜːɹ (hurry hˈɜːɹi) diye yazar; kartın IPA'sı
        # aynı sesi ɝː diye gösterir (worry /ˈwɝːi/). Yalnız bu karşılaştırmada ikisi aynı sayılır.
        # 15 Aralık 2026 (bonus sayılar): ses motoru ɛ ve ɹ yazar, kartın IPA'sı aynı sesleri e ve r ile gösterir (seventeen, fourteen).
        rc = lambda s: s.replace('ɜːɹ', 'ɝː').replace('ɜː', 'ɝː').replace('ɛ', 'e').replace('ɹ', 'r')
        if rc(want) != rc(ipa): return False, '%s / düzeltme kartın IPA\'sıyla uyuşmuyor (%s)' % (want, ipa)
    return got == want, '%s / beklenen %s' % (got, want)

LEADS = ['lˈɪsən. ', 'ðə nˈɛkst wˈɜːd ɪz. ']      # taşıyıcı cümle: kelime bu cümleden sonra söylenir, son duraktan kesilir

def lastcut(x, sr, thr=.02):
    """Taşıyıcı cümleden sonraki kelimeyi ayırır: en az 0,08 sn süren SON sessizlikten sonrası (ingilizce gen.py letter() yöntemi)."""
    fr = int(.01 * sr); n = len(x) // fr
    sil = np.array([np.sqrt(np.mean(x[i * fr:(i + 1) * fr] ** 2)) for i in range(n)]) < thr
    runs = []; i = 5
    while i < n:
        if sil[i]:
            j = i
            while j < n and sil[j]: j += 1
            if j - i >= 8 and j < n - 8: runs.append((i, j))
            i = j
        else: i += 1
    return x[max(0, runs[-1][1] * fr - int(.02 * sr)):] if runs else None

def edgecut(x, sr, z0=.3):
    """Sürtünmeli sesle başlayıp biten kelimede baştaki ve sondaki fazladan ünlüyü atar (Gün 21–22, "Since." erkek sesi): ilk ve son
    sürtünme dilimi (sıfır geçişi yüksek, sesli dilim) bulunur, dışında kalan kırpılır. Denetim: aynı yolla üretilen "sense" iki seste de
    "since" duyulmadı (konuşma tanıma ayırt ediyor)."""
    fr = int(.01 * sr); n = len(x) // fr
    env = np.array([np.sqrt(np.mean(x[i * fr:(i + 1) * fr] ** 2)) for i in range(n)])
    zcr = np.array([np.mean(np.abs(np.diff(np.sign(x[i * fr:(i + 1) * fr])))) / 2 for i in range(n)])
    hi = np.where((zcr > z0) & (env > .01))[0]
    if len(hi) < 4: return None
    y = x[max(0, (hi[0] - 1) * fr):(hi[-1] + 2) * fr].copy()
    f = int(.006 * sr); y[:f] *= np.linspace(0, 1, f); g = int(.02 * sr); y[-g:] *= np.linspace(1, 0, g)
    return y

def headcut(x, sr):
    """Baş kırpma (15 Aralık 2026, bonus sayılar): ses motoru s / ş ile başlayan tek kelimenin önüne bazen kısa bir ünlü ekliyor
    ("ı-sixteen"; ikinci ve üçüncü konuşma tanıma programı "A sixteen", "The system", "Zix" yazdı, Whisper fark etmiyor). İlk sürtünme
    diliminden (sıfır geçişi yüksek) önce en az 30 ms süren ve enerjisinin yarıdan çoğu 1 kHz'in altında olan ses varsa atılır.
    Böyle bir ses yoksa None döner (kayda dokunulmaz)."""
    fr = int(.01 * sr); n = len(x) // fr
    env = np.array([np.sqrt(np.mean(x[i * fr:(i + 1) * fr] ** 2)) for i in range(n)])
    zcr = np.array([np.mean(np.abs(np.diff(np.sign(x[i * fr:(i + 1) * fr])))) / 2 for i in range(n)])
    act = np.where(env > .01)[0]; hi = np.where((zcr > .3) & (env > .01))[0]
    if not len(act) or not len(hi) or hi[0] - act[0] < 3: return None
    s = x[act[0] * fr:hi[0] * fr]; F = np.abs(np.fft.rfft(s * np.hanning(len(s)))) ** 2; f = np.fft.rfftfreq(len(s), 1 / sr)
    if F[(f > 80) & (f < 1000)].sum() < .5 * F.sum(): return None
    y = x[max(0, (hi[0] - 1) * fr):].copy(); k = int(.006 * sr); y[:k] *= np.linspace(0, 1, k)
    return y

def check(x, sr, c, voice, sp):
    tts.save_mp3(tts.pad(x, sr), sr, '/tmp/_kb.mp3')
    got = asr.transcribe('/tmp/_kb.mp3')
    if ses.same(got, c['text']): return 2, got
    if c['kind'] != 'w': return 0, got
    z = asr.load('/tmp/_kb.mp3', sr)      # yayınlanacak dosyanın çözülmüş hâli taşıyıcının sonuna eklenir
    tts.save_mp3(np.concatenate([tts.pad(carrier(voice, sp), sr, .3, .0), np.zeros(int(.12 * sr), np.float32), z]), sr, '/tmp/_kbc.mp3')
    got2 = asr.transcribe('/tmp/_kbc.mp3')
    return (1 if ses.same(got2, 'The word is ' + c['text']) else 0), got + ' | taşıyıcı: ' + got2

def make(n, c, male):
    """Kelime: önce doğrudan üretilir; tek başına dinlenince tanınmazsa taşıyıcı cümle içinden kesilmiş hâli denenir (tek kelimelik kayıtta
    ses motoru bazen kelimenin başına ses ekliyor: erkek seste "it" → "wid", "on" → "lawn"). Tek başına tanınan ilk aday seçilir; hiçbiri
    tek başına tanınmazsa taşıyıcı cümlede tanınan ilk aday. Kalıp: doğrudan, üç hızla."""
    voice = VOICE['f'] if c['voice'] == 'f' else male
    fix = [tuple(x) for x in c.get('phon', [])]
    ph = phon_final(c['text'], fix)
    pok, pinfo = (word_phon_ok(c['word'], ph, fix) if c['kind'] == 'w' else (True, ph))
    tried = []; fallback = None
    # vurgusuz okunan tek kelime ("hiː") ses motorunda zayıf çıkabiliyor; vurgu eklenmiş hâli de denenir ("hˈiː"; fonem denetimi vurguya bakmaz)
    vph = re.sub(r'^([^aeiouæɑɐɔəɛɜɪʊʌ]*)', r'\1ˈ', ph, count=1) if c['kind'] == 'w' and not STRESS.search(ph) else None
    plan = [('doğrudan', .92, None)] + ([('vurgulu', .92, None)] if vph else []) + ([('kesme', .92, L) for L in LEADS] if c['kind'] == 'w' else []) + [('doğrudan', 1.0, None), ('doğrudan', .85, None)]
    # Gün 15–16: tek kelimede sondaki nokta olmadan üretilen hâl (ses motoru noktada kelimeyi uzatıp ünlüyü kaydırabiliyor: kadın "sit" → "set",
    # erkek "quite" → "quiet" duyuldu; noktasız hâl tek başına doğru tanındı). Var olan kayıtların yolu değişmesin diye sona eklendi.
    if c['kind'] == 'w': plan += [('noktasız', .92, None), ('noktasız', 1.0, None)]
    # Gün 17–18: noktasız hâl iki hızla daha (erkek "Speak." tek başına "speaker", "Once." "want" duyuluyordu; noktasız 1,05 / 0,88 hızda
    # tek başına doğru tanındı). Yine sona eklendi: önceki yollardan biriyle tanınan kayıtlar değişmez.
    if c['kind'] == 'w': plan += [('noktasız', .88, None), ('noktasız', 1.05, None)]
    # Gün 19–20: noktasız hâl 0,80 hızla (kadın "Pick." 0,85–1,05 hızlarda tek başına "PEC" / "PEG" duyuluyordu, yalnız taşıyıcıda
    # tanınıyordu; 0,80 hızda tek başına "pick" tanındı). Sona eklendi: önceki yollardan biriyle tanınan kayıtlar değişmez.
    if c['kind'] == 'w': plan += [('noktasız', .80, None)]
    # Gün 21–22: erkek sesi "Since." her yolda kelimenin önüne ve arkasına kısa bir ünlü ekliyordu ("a-sins-a" → "Ascenta", "A center").
    # Kelime sürtünmeli bir sesle başlayıp bitiyorsa (s, z, ş, f, θ…) sonu "..." ile (sondaki s uzar) üretilir, ilk ve son sürtünme
    # diliminin dışında kalan ünlüler kırpılır. Yalnız böyle kelimelerde ve en sonda denenir: önceki yollarla tanınan kayıtlar değişmez.
    if c['kind'] == 'w' and re.match(r'^[szʃʒfvθð].*[szʃʒfvθð]$', STRESS.sub('', ph.rstrip('.!?'))): plan += [('kırpma', sp, None) for sp in (.92, 1.0, .85)]
    # icerik/yol.py: üç programın da doğru duyduğu yol önce denenir; üçüncü değer varsa taşıyıcı cümlenin sırasıdır ('kesme' yolu, LEADS[i])
    if c.get('yol'): plan = [(c['yol'][0], c['yol'][1], LEADS[c['yol'][2]] if len(c['yol']) > 2 else None)] + plan
    for how, sp, lead in plan:
        if how == 'vurgulu': x, sr = tts.synth(vph, voice=voice, speed=sp, phon=True)
        elif how == 'kırpma':
            x, sr = tts.synth(ph.rstrip('.!?') + '...', voice=voice, speed=sp, phon=True); x = edgecut(x, sr)
            if x is None or len(x) / sr < .15: tried.append((how, sp, 'kırpılamadı')); continue
        elif how == 'noktasız': x, sr = tts.synth(ph.rstrip('.!?'), voice=voice, speed=sp, phon=True)
        elif lead:
            x, sr = tts.synth(lead + ph, voice=voice, speed=sp, phon=True); x = lastcut(x, sr)
            if x is None or len(x) / sr < .15: tried.append((how, sp, 'kesilemedi')); continue
        else: x, sr = tts.synth(ph, voice=voice, speed=sp, phon=True)
        x = tts.peaknorm(tts.trim(x, sr))
        if c['kind'] == 'w' and how != 'kırpma' and STRESS.sub('', ph)[:1] in ('s', 'ʃ'):      # baştaki fazladan ünlü atılmış hâl önce denenir
            y = headcut(x, sr)
            if y is not None:
                y = tts.peaknorm(tts.trim(y, sr)); lvl, got = check(y, sr, c, voice, sp); tried.append((how + ' + baş kırpma', sp, got))
                if lvl == 2:
                    os.replace('/tmp/_kb.mp3', ROOT + '/a/%s.mp3' % n)
                    return {'ok': True, 'phon_ok': pok, 'phon': pinfo, 'voice': voice, 'speed': sp, 'got': got, 'how': how + ' + baş kırpma, tek başına tanındı', 'n': len(tried), 'text': c['text']}
        lvl, got = check(x, sr, c, voice, sp); tried.append((how, sp, got))
        if lvl == 2:
            os.replace('/tmp/_kb.mp3', ROOT + '/a/%s.mp3' % n)
            return {'ok': True, 'phon_ok': pok, 'phon': pinfo, 'voice': voice, 'speed': sp, 'got': got, 'how': how + ', tek başına tanındı', 'n': len(tried), 'text': c['text']}
        if lvl == 1 and fallback is None:
            fallback = (how, sp, got); os.replace('/tmp/_kb.mp3', '/tmp/_kb_fb.mp3')
    if fallback:
        os.replace('/tmp/_kb_fb.mp3', ROOT + '/a/%s.mp3' % n)
        return {'ok': True, 'phon_ok': pok, 'phon': pinfo, 'voice': voice, 'speed': fallback[1], 'got': fallback[2], 'how': fallback[0] + ', taşıyıcı cümlede tanındı', 'n': len(tried), 'text': c['text']}
    return {'ok': False, 'phon_ok': pok, 'phon': pinfo, 'voice': voice, 'tried': tried, 'text': c['text']}

if __name__ == '__main__':
    C = json.load(open(HERE + '/clips.json')); male = C['male']
    os.makedirs(ROOT + '/a', exist_ok=True)
    regen = set(a for a in sys.argv[1:] if not a.startswith('--'))
    rp = HERE + '/ses_rapor.json'; rep = json.load(open(rp)) if os.path.exists(rp) else {}
    todo = [(n, c) for n, c in C['clips'].items() if n in regen or '--hepsi' in sys.argv or not os.path.exists(ROOT + '/a/%s.mp3' % n)]
    t0 = time.time(); print('üretilecek:', len(todo), flush=True)
    for i, (n, c) in enumerate(todo):
        rep[n] = make(n, c, male)
        r = rep[n]
        if not r['ok']: print('TAKILDI', n, c['text'], r['tried'], flush=True)
        if not r['phon_ok']: print('FONEM', n, c['text'], r['phon'], flush=True)
        if i % 20 == 19: print(i + 1, '/', len(todo), round(time.time() - t0), 's', flush=True); json.dump(rep, open(rp, 'w'), ensure_ascii=False, indent=0)
    json.dump(rep, open(rp, 'w'), ensure_ascii=False, indent=0)
    cur = {n: rep[n] for n in C['clips'] if n in rep}
    bad = [n for n, r in cur.items() if not r['ok']]; pb = [n for n, r in cur.items() if not r['phon_ok']]
    first = sum(1 for r in cur.values() if r['ok'] and r['n'] == 1)
    import collections; hw = collections.Counter(r['how'] for r in cur.values() if r['ok'])
    print('bitti %ds | kayıt %d | geçen %d (ilk denemede %d) | yollar %s | takılan %d %s | fonem uyuşmayan %d %s'
          % (time.time() - t0, len(cur), len(cur) - len(bad), first, dict(hw), len(bad), bad, len(pb), pb), flush=True)
