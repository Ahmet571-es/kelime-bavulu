#!/usr/bin/env python3
"""Kayıt sonunda tıslama taraması (11 Aralık 2026, Gün 5–6 sohbeti).
Ses motoru bazen soru sonundaki kelimenin ardına "s" benzeri bir tıslama ekliyor ("How many people?" → "peoples" gibi duyuluyor).
Konuşma tanıma bunu her zaman yakalamıyor ("What do you mean?" geçmişti). Bu araç her kaydın son 0,18 saniyesinde 4 kHz üstü enerjinin
oranını ölçer; sonu sürtünmesiz bir sesle (ünlü, n, m, l, r…) bitmesi gereken kayıtta oran 0,15'i aşıyorsa ŞÜPHELİ yazar.
Örnek değerler: temiz "n" sonu 0,004–0,05 · tıslamalı kayıt 0,46–0,89 · gerçek "s/z" sonu 0,95+.
Kullanım: python3 kaynak/tislama.py <ilk numara> <son numara>      (ör. yeni günün sesleri için 361 480)"""
import sys, os, json, re, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import asr, tts, gen
C = json.load(open(HERE + '/clips.json'))['clips']
lo, hi = int(sys.argv[1]), int(sys.argv[2])
FRIC = set('szʃʒfvθðtkpdgbh')
rows = []
for n in range(lo, hi + 1):
    c = C.get(str(n))
    if not c or not os.path.exists(ROOT + '/a/%d.mp3' % n): continue
    x = tts.trim(asr.load(ROOT + '/a/%d.mp3' % n, 24000), 24000)
    t = x[-int(.18 * 24000):]; F = np.abs(np.fft.rfft(t)) ** 2; f = np.fft.rfftfreq(len(t), 1 / 24000)
    r = float(F[f > 4000].sum() / F.sum())
    ph = gen.phon_final(c['text'], [tuple(p) for p in c.get('phon', [])])
    # 15 Aralık 2026: ses motoru g'yi "ɡ" (U+0261) yazıyor; harf süzgecinde düşüp "bag" ünlüyle bitiyor sayılıyordu (patlamalı sesin bırakılışı tıslama sanıldı)
    last = re.sub(r'[^a-zæɑɐɔəɛɜɪʊʌθðʃʒŋɹɾ]', '', ph.replace('ɡ', 'g'))[-1:]
    rows.append((r, n, c['text'], last))
sus = [x for x in rows if x[0] > .15 and x[3] not in FRIC]
print('taranan %d · şüpheli %d' % (len(rows), len(sus)))
for r, n, t, l in sus: print('  ŞÜPHELİ %d %.2f %s (son ses %s)' % (n, r, t, l))
