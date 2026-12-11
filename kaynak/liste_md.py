#!/usr/bin/env python3
"""veri/liste.json + veri/okunus.json -> LISTE.md (30 gün, her kelimenin okunuşu, IPA'sı, uyarıları).
Kullanım: python3 kaynak/liste_md.py"""
import json, os
KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
L = json.load(open(os.path.join(KOK, 'veri', 'liste.json'), encoding='utf-8'))
O = {r['kelime']: r for r in json.load(open(os.path.join(KOK, 'veri', 'okunus.json'), encoding='utf-8'))}

def notlar(r):
    n = ['%s Türkçede yok' % u['ses'] if u['etiket'] == 'Türkçede yok' else 'Amerikan hızlı t' for u in r.get('uyari_metin', [])]
    if 'zayif' in r: n.append('cümlede: %s' % r['zayif'])
    if any('PHON' in x for x in r['isaret']): n.append('⚙ kayıtta okunuş düzeltilecek')
    return '; '.join(n)

out = ['# Kelime Bavulu — 450 kelime, 30 gün', '',
       'Sıklık sırasıyla. **Okunuş yaklaşıktır** (Türkçe harflerle; vurgulu hece kalın). IPA: Amerikan, Cambridge yazımı.',
       'Türkçe anlamlar ve kalıplar içerik aşamalarında eklenecek. Nasıl seçildiği: [KAYNAK.md](KAYNAK.md). '
       'Bu dosya `kaynak/liste_md.py` ile üretilir; elle düzenlenmez.', '']
for g in range(1, max(x['gun'] for x in L) + 1):
    out += ['## Gün %d' % g, '', '| Sıra | Kelime | Okunuş | IPA | Not |', '|---|---|---|---|---|']
    for x in (x for x in L if x['gun'] == g):
        r = O[x['kelime']]
        out.append('| %d | **%s** | %s | %s | %s |' % (x['sira'], x.get('yazim', x['kelime']), r.get('tr_md', ''), r.get('ipa', ''), notlar(r)))
    out.append('')
B = json.load(open(os.path.join(KOK, 'veri', 'bonus.json'), encoding='utf-8'))
out += ['# Bonus bölümler (450\'nin dışında)', '',
        'Sıklık yönteminin dışında kalan, yolcu için gerekli 30 kelime (Mehmet\'in seçimi, 11 Aralık 2026). '
        '450 sayacına girmez; ayrı bölümlerde öğretilir.', '']
for kod in dict.fromkeys(b['bolum'] for b in B):
    bb = [b for b in B if b['bolum'] == kod]
    out += ['## %s' % bb[0]['bolum_adi'], '', '| Kelime | Okunuş | IPA | Not |', '|---|---|---|---|']
    for b in bb:
        r = O[b['kelime']]
        out.append('| **%s** | %s | %s | %s |' % (b['yazim'], r.get('tr_md', ''), r.get('ipa', ''), notlar(r)))
    out.append('')
open(os.path.join(KOK, 'LISTE.md'), 'w', encoding='utf-8').write('\n'.join(out))
print('LISTE.md yazıldı: %d kelime + %d bonus' % (len(L), len(B)))
