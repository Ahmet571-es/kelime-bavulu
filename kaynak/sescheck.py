#!/usr/bin/env python3
"""Her kartın istediği ses yerinde mi (dinlemez): index.html'deki verinin istediği her a/<numara>.mp3 var mı, açılıyor mu, süresi makul mü;
a/ altında kullanılmayan dosya var mı. Kullanım: python3 kaynak/sescheck.py   (Aşama 2, 11 Aralık 2026)"""
import os, re, json, glob, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.loads(re.search(r'const D = (\{.*?\});\n', open(ROOT + '/index.html', encoding='utf-8').read(), re.S).group(1))
need = {}
for x in D['W']:
    need[x['af']] = x['w'] + ' (kadın)'; need[x['am']] = x['w'] + ' (erkek)'
    for k in x['k']: need[k['a']] = k['e']
bad = []
for n, what in sorted(need.items()):
    f = ROOT + '/a/%d.mp3' % n
    if not os.path.exists(f): bad.append('%d yok: %s' % (n, what)); continue
    d = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip()
    if not d or not .5 <= float(d) <= 8: bad.append('%d süre %s: %s' % (n, d, what))
extra = sorted(int(os.path.basename(f)[:-4]) for f in glob.glob(ROOT + '/a/*.mp3') if int(os.path.basename(f)[:-4]) not in need)
print('istenen ses %d · sorunlu %d · kullanılmayan dosya %d %s' % (len(need), len(bad), len(extra), extra[:10]))
for b in bad: print('  ', b)
