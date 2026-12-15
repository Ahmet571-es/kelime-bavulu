"""Kelime Bavulu ses araçları. same/canon/variants/phon/render: Ahmet571-es/ingilizce kaynak/gen.py'den kopyalandı (11 Aralık 2026),
yalnız yollar ve render() düzeltmeleri bu projeye uyarlandı."""
import sys, os, json, re, numpy as np, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tts, asr
C = {'phon': {}}
HOMO = {}
for grp in ['two to too', 'four for', 'there their theyre', 'your youre', 'ali ollie alley allie olly ally oli olley', 'hi high', 'bye by buy', 'no know', 'i eye', 'here hear', 'right write', 'eight ate', 'one won', 'emma ema', 'its its', 'hes his', 'toilet toilette', 'ok okay', 'bus buss', 'bank banc', 'our hour', 'bag beg', 'gate gait', 'tea t tee', 'see c sea', 'son sun',
            # A2 eş seslileri (konuşma tanıma hangisini yazarsa yazsın aynı sayılır)
            'flew flu', 'new knew', 'where wear ware', 'piece peace', 'whose whos', 'theirs theres', 'road rode', 'through threw', 'sent cent scent', 'made maid',
            'plane plain', 'allowed aloud', 'break brake', 'steal steel', 'way weigh', 'sale sail', 'mail male', 'sell cell', 'meet meat', 'fare fair', 'would wood',
            'wait weight', 'past passed', 'bored board', 'guest guessed', 'heard herd', 'week weak', 'whole hole', 'blue blew', 'read red', 'fourth forth', 'aunt ant',
            'weather whether', 'which witch', 'pair pear', 'hair hare', 'poor pour', 'anna ana', 'lisa liza leesa', 'tom thom']:
    w = grp.split()
    for x in w: HOMO[x] = w[0]
del HOMO['hes'], HOMO['his']
# Kelime Bavulu: tek kelimelik kayıtlarda konuşma tanımanın yazabileceği eş sesliler (harf adları dahil: "be" → "B")
for grp in ['a ay', 'be b bee', 'so sew sow', 'we wee', 'in inn', 'but butt', 'you u ewe yew', 'oh o owe', 'are r', 'why y', 'what watt', 'by bye buy', 'hour our', 'or oar ore',
            'seem seam', 'few phew']:      # Gün 15–16: seem ile seam aynı okunur (konuşma tanıma tek başına "seam" yazıyor); Gün 17–18: few ile phew aynı okunur (/fjuː/)
    w = grp.split()
    for x in w: HOMO[x] = w[0]
# İngiliz yazımı -> Amerikan yazımı (konuşma tanıma Amerikan yazar; karşılaştırmada iki taraf da buna çevrilir)
SPELLING = dict(x.split('>') for x in '''centre>center centres>centers theatre>theater theatres>theaters metre>meter metres>meters kilometre>kilometer kilometres>kilometers
 litre>liter litres>liters colour>color colours>colors favourite>favorite favourites>favorites neighbour>neighbor neighbours>neighbors neighbourhood>neighborhood behaviour>behavior
 labour>labor honour>honor flavour>flavor humour>humor harbour>harbor programme>program programmes>programs organise>organize organised>organized organising>organizing
 organisation>organization apologise>apologize apologised>apologized apologising>apologizing realise>realize realised>realized recognise>recognize recognised>recognized
 practise>practice practised>practiced practising>practicing licence>license defence>defense offence>offense grey>gray travelling>traveling travelled>traveled traveller>traveler
 travellers>travelers cancelled>canceled cancelling>canceling enrol>enroll enrols>enrolls enrolment>enrollment jewellery>jewelry cheque>check tyre>tire pyjamas>pajamas mum>mom
 catalogue>catalog dialogue>dialog analyse>analyze storey>story aeroplane>airplane cosy>cozy moustache>mustache towards>toward learnt>learned dreamt>dreamed burnt>burned
 spelt>spelled percent>percent'''.split())
def canon(t):
    t = asr.norm(t).replace('a hundred', 'one hundred').replace('a thousand', 'one thousand').replace('a million', 'one million')
    t = re.sub(r'\b(hundred|thousand) and\b', r'\1', t).replace('per cent', 'percent')      # "one hundred and five" = "one hundred five"
    t = re.sub(r'\bturkiye (yeah|yay|ye|yea|yes)\b', 'turkiye', t)
    t = ' '.join(HOMO.get(w, w) for w in (SPELLING.get(w, w) for w in t.replace('wi fi', 'wifi').split()))
    return DATE.sub(r'\1 \2', t)      # "the fifth of june" = "fifth june" (konuşma tanıma tarihi "5 June" diye yazar)
MONTHS = 'january|february|march|april|may|june|july|august|september|october|november|december'
DATE = re.compile(r'\b(?:the )?((?:(?:twenty|thirty) )?(?:first|second|third|fourth|fifth|sixth|seventh|eighth|ninth)|tenth|eleventh|twelfth|(?:thir|four|fif|six|seven|eigh|nine)teenth|twentieth|thirtieth) (?:of )?(%s)\b' % MONTHS)
# ---- A2: sayılar, yıllar, saatler, fiyatlar. Konuşma tanıma bunları rakamla yazar ("1995", "9:15", "€12.50", "3rd", "50%");
# her rakam grubunun olası okunuşları üretilir, beklenen metinle herhangi biri tutuyorsa kayıt doğru sayılır. ----
ORD1 = 'zeroth first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth'.split()
ORDT = {20: 'twentieth', 30: 'thirtieth', 40: 'fortieth', 50: 'fiftieth', 60: 'sixtieth', 70: 'seventieth', 80: 'eightieth', 90: 'ninetieth'}
# PARA: aşağıdaki CUR (üretilen kaydın adı) ile aynı adı taşıyordu; ikinci tanım bunu eziyor, "$2,000" gibi tanınan metinde
# variants() çöküyordu (Gün 15–16'da "It's two thousand dollars." kaydında görüldü) → adı PARA oldu.
PARA = {'$': ('dollar', 'dollars'), '€': ('euro', 'euros'), '£': ('pound', 'pounds')}
def card(n):
    if n < 1000: return asr.num(n)
    if n < 1000000: return card(n // 1000) + ' thousand' + ('' if n % 1000 == 0 else ' ' + card(n % 1000))
    return card(n // 1000000) + ' million' + ('' if n % 1000000 == 0 else ' ' + card(n % 1000000))
def ordw(n):
    if n < 20: return ORD1[n]
    if n < 100: return ORDT[n] if n % 10 == 0 else asr.TENS[n // 10] + ' ' + ORD1[n % 10]
    return card(n - n % 100) + ' ' + ordw(n % 100) if n % 100 else card(n) + 'th'
def numforms(d):
    n = int(d); f = [card(n)]
    if len(d) == 4 and 1100 <= n <= 2099:            # yıl okunuşu: 1995 = nineteen ninety five, 2005 = two thousand five / twenty oh five
        a, b = n // 100, n % 100
        f += [asr.num(a) + ' hundred'] if b == 0 else [asr.num(a) + ' oh ' + asr.num(b), asr.num(a) + ' hundred ' + asr.num(b)] if b < 10 else [asr.num(a) + ' ' + asr.num(b)]
    if len(d) == 2 and d[0] == '0': f += ['oh ' + asr.ONES[n], 'zero ' + asr.ONES[n]]      # 9:05 = nine oh five
    if len(d) >= 3: f += [' '.join(asr.ONES[int(c)] for c in d), ' '.join('oh' if c == '0' else asr.ONES[int(c)] for c in d)]      # oda ve telefon numarası: rakam rakam
    # Gün 17–18: iki noktasız yazılan saat. Konuşma tanıma "three thirty"yi "330" yazdı ("Check-in is at 330."); 330 = three thirty,
    # 1205 = twelve oh five. Yalnız saat 1–12 ve dakika 01–59 için (dakika 00 zaten "three hundred" okunuşunda).
    if len(d) in (3, 4) and 1 <= n // 100 <= 12 and 0 < n % 100 < 60:
        h, mi = n // 100, n % 100
        f += [asr.num(h) + ' ' + (asr.num(mi) if mi >= 10 else 'oh ' + asr.ONES[mi])]
    return list(dict.fromkeys(f))
def variants(t, cap=64):
    # Gün 29–30: para simgesinden sonra isim geliyorsa ("a $20 bill") okunuş tekildir ("a twenty-dollar bill"); çoğul okunuşun yanına
    # tekil okunuş da eklenir. Yalnız bu sıfat kullanımında; "It's $20." yine yalnız "twenty dollars" ile eşleşir.
    r = _variants(t, cap)
    if re.search(r'[$€£]\s*\d+\s+[A-Za-z]', t): r = r | _variants(t, cap, True)
    # 15 Aralık 2026 (bonus sayılar): konuşma tanıma "seventeen dollars and fifty cents"i "$17.50", "two million dollars"ı "$2 million" yazıyor.
    # Kuruşlu fiyat: "N dollars and MM cents" (and'li, and'siz) ve kısa söyleyiş "N MM"; yalnız sayılar aynıysa eşleşir.
    if re.search(r'\$\s*\d+\.\d\d(?!\d)', t):
        for f in (r'\1 dollars and \2 cents ', r'\1 dollars \2 cents ', r'\1 \2 '):
            r = r | _variants(re.sub(r'\$\s*(\d+)\.(\d\d)(?!\d)', f, t), cap)
    if re.search(r'\$\s*\d+\s+(?:million|billion|thousand)\b', t, re.I):
        r = r | _variants(re.sub(r'\$\s*(\d+)\s+(million|billion|thousand)\b', r'\1 \2 dollars ', t, flags=re.I), cap)
    return r
def _variants(t, cap=64, tekil=False):
    import itertools
    t = t.replace('’', "'")
    t = re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '', t)                                    # 1,200 -> 1200
    t = re.sub(r'(\d+)\s*%', r'\1 percent ', t)
    t = re.sub(r'\b(\d+)(st|nd|rd|th)\b', lambda m: ' ' + ordw(int(m.group(1))) + ' ', t, flags=re.I)      # 5th -> fifth
    t = re.sub(r'\b(\d{1,2})\s+(?=(?:of\s+)?(?:%s)\b)' % MONTHS, lambda m: ordw(int(m.group(1))) + ' ', t, flags=re.I)      # 5 June -> fifth June
    t = re.sub(r'([$€£])\s*(\d+)', lambda m: m.group(2) + ' ' + PARA[m.group(1)][0 if tekil else m.group(2) != '1'] + ' ', t)
    t = re.sub(r'(\d+)\s*([€£])', lambda m: m.group(1) + ' ' + PARA[m.group(2)][m.group(1) != '1'] + ' ', t)
    parts = re.split(r'(\d+)', t)
    opts = [[p] if i % 2 == 0 else numforms(p) for i, p in enumerate(parts)]
    return {canon(' '.join(c)) for c in itertools.islice(itertools.product(*opts), cap)}
# Harf adları: ses üretimi için fonemler, denetim için konuşma tanımanın yazabileceği eş sesli yazımlar
LETPH = {"A": "ˈeɪ", "B": "bˈiː", "C": "sˈiː", "D": "dˈiː", "E": "ˈiː", "F": "ˈɛf", "G": "dʒˈiː", "H": "ˈeɪtʃ", "I": "ˈaɪ", "J": "dʒˈeɪ", "K": "kˈeɪ", "L": "ˈɛl", "M": "ˈɛm",
         "N": "ˈɛn", "O": "ˈoʊ", "P": "pˈiː", "Q": "kjˈuː", "R": "ˈɑːɹ", "S": "ˈɛs", "T": "tˈiː", "U": "jˈuː", "V": "vˈiː", "W": "dˈʌbəljˌuː", "X": "ˈɛks", "Y": "wˈaɪ", "Z": "zˈiː"}
LETAL = {"a": "a ay", "b": "b be bee", "c": "c see sea", "d": "d dee", "e": "e", "f": "f ef eff", "g": "g gee", "h": "h aitch", "i": "i eye", "j": "j jay", "k": "k kay", "l": "l el elle ell",
         "m": "m em", "n": "n en", "o": "o oh", "p": "p pee pea", "q": "q queue cue", "r": "r are", "s": "s es ess", "t": "t tea tee", "u": "u you", "v": "v vee", "w": "w", "x": "x ex", "y": "y why", "z": "z zee"}
LETAL = {k: set(v.split()) for k, v in LETAL.items()}
SPELL = re.compile(r'\b[A-Z](?:, [A-Z])+\b')          # metnin içinde harf harf söylenen bölüm: "K, A, Y, A"
def toks(t, spelled):
    if '@' in t: t = re.sub(r'(?<=[A-Za-z0-9])\.(?=[A-Za-z])', ' dot ', t).replace('@', ' at ')
    t = re.sub(r'\d', lambda m: ' ' + asr.ONES[int(m.group(0))] + ' ', t)       # rakamlar tek tek: 0532 -> zero five three two
    if spelled: t = re.sub(r'\b[A-Z]{2,}\b', lambda m: ' '.join(m.group(0)), t)   # "ABCD" -> "A B C D"
    return canon(t).replace('double u', 'w').replace('double you', 'w').split()
def same(got, text):
    """Tanınan metin beklenenle aynı mı? Önce düz karşılaştırma; olmazsa rakam rakam ve harf harf karşılaştırma."""
    if canon(got) == canon(text): return True
    sp = bool(SPELL.search(text)) or bool(re.fullmatch(r'[A-Z]\.?', text.strip()))
    if not sp:      # sayıların farklı okunuşları; bitişik ya da ayrı yazım ("seat belt" = "seatbelt", "a.m." = "am", "I.D." = "ID")
        a, b = variants(got), variants(text)
        if a & b or {x.replace(' ', '') for x in a} & {x.replace(' ', '') for x in b}: return True
    g, w = toks(got, sp), toks(text, sp)
    if len(g) != len(w): return False
    return all(a == b or (sp and len(b) == 1 and a in LETAL.get(b, ())) for a, b in zip(g, w))
CAND = [('af_heart', .92), ('af_bella', .92), ('am_michael', .92), ('bf_emma', .9), ('af_heart', 1.0), ('af_sarah', .92), ('am_fenrir', .92), ('af_nicole', .95), ('bm_george', .92), ('af_bella', 1.0), ('am_michael', 1.0), ('af_heart', .85)]
def ttstext(t):
    t = re.sub(r'<[^>]+>', '', t).strip()
    if t[-1] not in '.!?': t += '.'
    return t[0].upper() + t[1:]
def phon(text):
    k = tts.K(); t = ttstext(text).replace('Türkiye', 'Turkey'); out = []; pos = 0
    for m in SPELL.finditer(t):
        if t[pos:m.start()].strip(): out.append(k.tokenizer.phonemize(t[pos:m.start()], 'en-us').strip())
        out.append(', '.join(LETPH[c] for c in m.group(0).split(', '))); pos = m.end()
    if t[pos:].strip(): out.append(k.tokenizer.phonemize(t[pos:], 'en-us').strip())
    return re.sub(r' ([,.!?])', r'\1', ' '.join(out))
CUR = [None]      # üretilmekte olan kaydın adı; dersin PHON sözlüğündeki okunuş düzeltmeleri bu ada göre uygulanır
def render(text, voice, speed):
    ph = phon(text).replace('ɔɪ', 'oɪ')
    ph = ph.replace('lˈaɪv', 'lˈɪv').replace('klˈoʊs', 'klˈoʊz')      # A1'de live ve close hep fiildir: "liv", "klouz" (ses motoru "layv", "klous" okuyor; konuşma tanıma bu farkı yakalamaz)
    if 'Türkiye' in text: ph = ph.replace('tˈɜːki', 'tˈɜːkijɛ')
    ph = ph.replace('ˌɛmˈɛs', 'mˈɪz')      # "Ms" harf harf okunmasın: "miz"
    for a, b in C.get('phon', {}).get(CUR[0], []): ph = ph.replace(a, b)      # derse özel düzeltme (örnek: geçmiş zamandaki read = "red")
    x, sr = tts.synth(ph, voice=voice, speed=speed, phon=True)
    return tts.peaknorm(tts.trim(x, sr)), sr

def _tail(x, sr):
    """Cümle arasındaki en uzun sessizlikten sonrasını döndürür (taşıyıcı cümleden harfi ayırır)."""
    fr = int(.01 * sr); n = len(x) // fr
    sil = np.array([np.sqrt(np.mean(x[i * fr:(i + 1) * fr] ** 2)) for i in range(n)]) < 0.012
    best = None; i = 25
    while i < n:
        if sil[i]:
            j = i
            while j < n and sil[j]: j += 1
            if j < n - 5 and (best is None or j - i > best[1] - best[0]): best = (i, j)
            i = j
        else: i += 1
    if best is None or (best[1] - best[0]) * .01 < .12: return None
    return x[max(0, best[1] * fr - int(.02 * sr)):]
