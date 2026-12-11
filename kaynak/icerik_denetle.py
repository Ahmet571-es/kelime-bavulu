#!/usr/bin/env python3
"""Kelime Bavulu — içerik denetleyicisi. Bütün gruplar bitirmeden önce çalıştırır; HATA kalmamalıdır.

Kullanım:
  python3 kaynak/icerik_denetle.py icerik/gun-03.json icerik/gun-04.json …   biçim ve kural denetimi
  python3 kaynak/icerik_denetle.py --ses icerik/gun-03.json …                 ayrıca her kaydın ses/ içinde olduğuna ve
                                                                              rapor/ses/ raporunda "gecti" olduğuna bakar
  python3 kaynak/icerik_denetle.py --hepsi [--ses]                            icerik/ içindeki bütün dosyalar (Birleştirme)
Biçim: PARALEL.md bölüm 4. HATA = düzeltilmeden bitirilemez; UYARI = bakılır, gerekçesi varsa kalabilir.
"""
import json, os, re, sys, glob
sys.dont_write_bytecode = True
KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

L = json.load(open(os.path.join(KOK, 'veri', 'liste.json'), encoding='utf-8'))
B = json.load(open(os.path.join(KOK, 'veri', 'bonus.json'), encoding='utf-8'))
O = {r['kelime']: r for r in json.load(open(os.path.join(KOK, 'veri', 'okunus.json'), encoding='utf-8'))}
GUN = {}
for x in L: GUN.setdefault(x['gun'], []).append(x['kelime'])
BONUS = {}
for b in B: BONUS.setdefault(b['bolum'], []).append(b['kelime'])
KELIME_GUN = {x['kelime']: x['gun'] for x in L}
KELIME_GUN.update({b['kelime']: 0 for b in B})          # bonus kelimeler: "gün 0" (kalıplarda serbest değil, uyarı verir)
BICIM = {}                                               # biçim -> kök (öğretilmemiş kelime uyarısı için)
for x in L:
    for f in [x['kelime']] + x.get('bicimler', []): BICIM.setdefault(f, x['kelime'])
for b in B: BICIM.setdefault(b['kelime'], b['kelime'])
for k, v in {'me': 'i', 'my': 'i', 'mine': 'mine', 'him': 'he', 'his': 'he', 'her': 'she', 'us': 'we', 'our': 'we', 'your': 'you',
             'them': 'they', 'their': 'they', 'its': 'it', 'an': 'a', 'these': 'this', 'those': 'that', 'am': 'be', 'is': 'be',
             'are': 'be', 'was': 'be', 'were': 'be', 'been': 'be', 'being': 'be', 'ok': 'okay', 'gonna': 'go', 'wanna': 'want',
             'gotta': 'get'}.items():
    BICIM.setdefault(k, v)
KISALTMA = {"n't": 'not', "'m": 'be', "'re": 'be', "'s": 'be', "'ll": 'will', "'ve": 'have', "'d": 'would'}
KOK_KIS = {"don't": 'do', "doesn't": 'do', "didn't": 'do', "can't": 'can', "won't": 'will', "isn't": 'be', "aren't": 'be',
           "wasn't": 'be', "weren't": 'be', "haven't": 'have', "hasn't": 'have', "couldn't": 'could', "wouldn't": 'would',
           "shouldn't": 'should', "let's": 'let', "i'm": 'i', "it's": 'it', "that's": 'that', "what's": 'what', "there's": 'there'}
TURLER = {'isim', 'fiil', 'sıfat', 'zarf', 'zamir', 'edat', 'bağlaç', 'ünlem', 'tanımlık', 'yardımcı fiil', 'sayı',
          'soru sözcüğü', 'belirleyici', 'kalıp fiil'}
ALANLAR = {'kelime', 'yazim', 'tur', 'anlam', 'aciklama', 'cekimler', 'kaliplar', 'karisan', 'not', 'okunus_duzelt'}
KALIP_ALAN = {'en', 'tr', 'hedef', 'ses', 'phon', 'phon_kontrol'}
from ses import RISKLI, kimlik, FONEM

def kelimeler(en):
    return re.findall(r"[A-Za-z]+(?:'[A-Za-z]+)?", en.replace('’', "'"))

def kok_bul(tok):
    t = tok.lower()
    if t in KOK_KIS: return KOK_KIS[t]
    for e, k in KISALTMA.items():
        if t.endswith(e) and t != e: return BICIM.get(t[:-len(e)], t[:-len(e)])
    return BICIM.get(t)

def denetle(dosya, ses_bak=False):
    H, U = [], []
    ad = os.path.basename(dosya)
    m = re.fullmatch(r'gun-(\d\d)\.json', ad); mb = re.fullmatch(r'bonus-(sayilar|gunler|aylar)\.json', ad)
    if not (m or mb): return ['dosya adı gun-NN.json ya da bonus-(sayilar|gunler|aylar).json olmalı'], []
    try: veri = json.load(open(dosya, encoding='utf-8'))
    except Exception as e: return ['JSON okunamadı: %s' % e], []
    beklenen = GUN.get(int(m.group(1)), []) if m else BONUS.get(mb.group(1), [])
    gun = int(m.group(1)) if m else 99
    if not isinstance(veri, list): return ['dosya bir liste olmalı'], []
    var = [e.get('kelime') for e in veri]
    if sorted(var) != sorted(beklenen):
        H.append('kelimeler listeyle aynı değil: eksik %s, fazla %s' % (sorted(set(beklenen) - set(var)), sorted(set(var) - set(beklenen))))
    if len(var) != len(set(var)): H.append('aynı kelime iki kez var')
    gorulen_kalip = {}
    for e in veri:
        w = e.get('kelime', '?'); on = '%s: ' % w
        fazla = set(e) - ALANLAR
        if fazla: H.append(on + 'tanımsız alan %s' % sorted(fazla))
        if e.get('yazim') != ('I' if w == 'i' else next((b['yazim'] for b in B if b['kelime'] == w), w)):
            H.append(on + 'yazim alanı yanlış (%r)' % e.get('yazim'))
        if e.get('tur') not in TURLER: H.append(on + 'tur alanı şunlardan biri olmalı: %s' % ', '.join(sorted(TURLER)))
        an = e.get('anlam')
        if not (isinstance(an, list) and 1 <= len(an) <= 2 and all(isinstance(x, str) and x.strip() for x in an)):
            H.append(on + 'anlam 1 ya da 2 Türkçe ifadeden oluşan liste olmalı')
        elif any(len(x) > 40 for x in an): U.append(on + 'anlam uzun (40 karakterden fazla); kısa tut, açıklamaya taşı')
        if e.get('aciklama') is not None and (not isinstance(e['aciklama'], str) or len(e['aciklama']) > 140):
            H.append(on + 'aciklama ya null ya da en çok 140 karakterlik metin olmalı')
        ck = e.get('cekimler', [])
        if not isinstance(ck, list) or any(not (isinstance(c, dict) and set(c) <= {'en', 'not'} and c.get('en')) for c in ck):
            H.append(on + 'cekimler [{"en": "went", "not": "geçmiş"}] biçiminde olmalı')
        for k in e.get('karisan', []):
            if k not in KELIME_GUN: H.append(on + 'karisan listesindeki "%s" 450 kelimede ya da bonusta yok' % k)
        od = e.get('okunus_duzelt')
        if od is not None and not (isinstance(od, dict) and od.get('neden')):
            H.append(on + 'okunus_duzelt kullanılıyorsa "neden" yazılmalı')
        kp = e.get('kaliplar')
        zayif = 'zayif' in O.get(w, {})
        if not (isinstance(kp, list) and 1 <= len(kp) <= 2):
            H.append(on + 'kaliplar 1 ya da 2 kalıp olmalı'); kp = []
        elif zayif and len(kp) < 2:
            H.append(on + 'küçük kelime: 2 kalıp şart (kelime kalıp içinde öğretilir)')
        sesler = [k.get('ses') for k in kp]
        for i, k in enumerate(kp):
            kon = on + 'kalıp %d: ' % (i + 1)
            fazla = set(k) - KALIP_ALAN
            if fazla: H.append(kon + 'tanımsız alan %s' % sorted(fazla))
            en, tr, hd = k.get('en', ''), k.get('tr', ''), k.get('hedef', '')
            if not en or not tr: H.append(kon + 'en ve tr dolu olmalı'); continue
            if en.strip()[-1] not in '.?!': H.append(kon + 'sonda . ? ya da ! olmalı')
            if '"' in en or '"' in tr: H.append(kon + 'düz tırnak (") kullanılmaz')
            ks = kelimeler(en)
            if not 2 <= len(ks) <= 8: H.append(kon + '2–8 kelime olmalı (%d)' % len(ks))
            if len(en) > 60: U.append(kon + 'uzun kalıp (%d karakter)' % len(en))
            if k.get('ses') not in ('k', 'e'): H.append(kon + 'ses "k" (kadın) ya da "e" (erkek) olmalı')
            if not hd or not re.search(r"(?<![A-Za-z'])%s(?![A-Za-z'])" % re.escape(hd), en, re.I):
                H.append(kon + 'hedef "%s" kalıpta tam kelime olarak geçmiyor' % hd)
            elif kok_bul(hd) not in (w, None) and hd.lower() != w and w not in hd.lower():
                U.append(kon + 'hedef "%s" bu kelimenin biçimi gibi görünmüyor (kök: %s)' % (hd, kok_bul(hd)))
            riskli = sorted({t.lower() for t in ks} & RISKLI)
            if riskli and not k.get('phon') and not k.get('phon_kontrol'):
                H.append(kon + 'riskli kelime %s: fonemlere bakılmadı (phon ya da "phon_kontrol": true)' % riskli)
            if k.get('phon') is not None and not (isinstance(k['phon'], list) and all(isinstance(p, list) and len(p) == 2 for p in k['phon'])):
                H.append(kon + 'phon [["yanlış", "doğru"], …] biçiminde olmalı')
            yeni = []
            for t in ks:
                kk = kok_bul(t)
                if kk is None or KELIME_GUN.get(kk, 99) > gun: yeni.append(t)
            if yeni and gun >= 4: U.append(kon + 'henüz öğretilmemiş kelime: %s' % ', '.join(yeni))
            key = en.strip().lower()
            if key in gorulen_kalip: U.append(kon + 'aynı kalıp "%s" kelimesinde de var' % gorulen_kalip[key])
            gorulen_kalip[key] = w
        if len(kp) == 2 and len(set(sesler)) == 1: U.append(on + 'iki kalıp aynı seste; biri kadın biri erkek olsun')
        if ses_bak:
            rp = os.path.join(KOK, 'rapor', 'ses', ad.replace('.json', '.ses.json'))
            durum = {r['kimlik']: r['durum'] for r in json.load(open(rp, encoding='utf-8'))} if os.path.exists(rp) else {}
            ist = [kimlik(e['yazim'], s, FONEM.get(w)) for s in ('k', 'e')] + [kimlik(k['en'], k['ses'], k.get('phon')) for k in kp if k.get('en')]
            for kim in ist:
                if not os.path.exists(os.path.join(KOK, 'ses', kim + '.mp3')): H.append(on + 'ses dosyası yok: %s' % kim)
                elif durum.get(kim) != 'gecti': U.append(on + 'ses denetimden geçmedi ya da raporda yok: %s (%s)' % (kim, durum.get(kim)))
    return H, U

if __name__ == '__main__':
    a = sys.argv[1:]
    ses_bak = '--ses' in a
    dosyalar = [x for x in a if not x.startswith('--')]
    if '--hepsi' in a: dosyalar = sorted(glob.glob(os.path.join(KOK, 'icerik', '*.json')))
    toplam_h = 0
    for d in dosyalar:
        H, U = denetle(d, ses_bak)
        toplam_h += len(H)
        print('== %s: %d HATA, %d UYARI' % (os.path.basename(d), len(H), len(U)))
        for h in H: print('  HATA   ' + h)
        for u in U: print('  UYARI  ' + u)
    if len(dosyalar) > 1:                                    # dosyalar arası: aynı kalıp iki ayrı kelimede (gruplar arası çakışma)
        yer = {}
        for d in dosyalar:
            try: veri = json.load(open(d, encoding='utf-8'))
            except Exception: continue
            for e in veri:
                for k in e.get('kaliplar', []):
                    yer.setdefault(k.get('en', '').strip().lower(), []).append('%s/%s' % (os.path.basename(d)[:-5], e.get('kelime')))
        cift = {k: v for k, v in yer.items() if k and len(v) > 1}
        print('== dosyalar arası: %d kalıp birden çok kelimede' % len(cift))
        for k, v in sorted(cift.items()): print('  UYARI  "%s": %s' % (k, ', '.join(v)))
    print('SONUÇ: %s' % ('TEMİZ' if toplam_h == 0 else '%d HATA var' % toplam_h))
    sys.exit(1 if toplam_h else 0)
