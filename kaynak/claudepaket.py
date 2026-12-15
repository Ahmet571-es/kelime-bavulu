#!/usr/bin/env python3
"""Claude bağlantısı için paket (11 Aralık 2026, Gün 9–10 sohbeti).

Neden: Claude bağlantısının (artifact) bir sürümü en çok 512 dosya tutabiliyor. Gün 1–8'de 480 ses + 4 dosya vardı; Gün 9–10 ile ses 600
oldu ve yükleme "manifest exceeds 512 entries" hatasıyla reddedildi. 450 kelime bitince ~1800 ses olacak.
Çözüm: Claude bağlantısında sesler GÜN BAŞINA TEK DOSYADA durur (p/g01.mp3 …): o günün a/<numara>.mp3 dosyaları numara sırasıyla uç uca
eklenir; sayfaya her sesin hangi pakette, kaçıncı bayttan başlayıp kaç bayt olduğu yazılır. Sayfa açılınca paketler sırayla indirilir;
ses çalınacağında paketten o sesin baytları kesilip (blob) çalınır — kesilen baytlar a/<numara>.mp3 dosyasının kendisidir.
GitHub sitesi (gh-pages) DEĞİŞMEZ: orada sesler yine tek tek a/<numara>.mp3 (service worker, internetsiz indirme onlara göre kurulu).
Ses numaraları ve telefondaki ilerleme (localStorage) bundan etkilenmez.

Kullanım: python3 kaynak/claudepaket.py      (önce build.py ve gen.py) → /home/claude/work/claude/ (index.html, p/*.mp3, manifest, simgeler)
Sonra python3 kaynak/claudetest.py, ardından publish_files mode "replace" ile bu klasördeki dosyalar (DEVAM.md bölüm 6)."""
import os, re, json, shutil, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = '/home/claude/work/claude'
OLD = 'new Audio("a/" + n + ".mp3")'
BONUS = 99      # bonus bölümlerin paket numarası (15 Aralık 2026)

def main():
    html = open(ROOT + '/index.html', encoding='utf-8').read()
    D = json.loads(re.search(r'const D = (\{.*?\});\n', html, re.S).group(1))
    day = {}
    for x in D['W']:
        for n in [x['af'], x['am']] + [k['a'] for k in x['k']]:
            if n: day[n] = x['g'] or BONUS      # bonus kelimelerde gün 0'dır: hepsi tek pakette (p/g99.mp3), gün paketlerinden SONRA iner
    # clips.json'daki her ses bir pakete girmeli (sessizce atlanmasın)
    eksik = sorted(int(n) for n in json.load(open(ROOT + '/kaynak/clips.json'))['clips'] if int(n) not in day)
    if eksik: raise SystemExit('pakete girmeyen sesler var (kelime verisinde yok): %s' % eksik[:20])
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT + '/p')
    idx, files = {}, {}
    for g in sorted(set(day.values())):
        name = 'p/g%02d.mp3' % g; files[g] = name
        off = 0
        with open(OUT + '/' + name, 'wb') as f:
            for n in sorted(k for k, v in day.items() if v == g):
                b = open(ROOT + '/a/%d.mp3' % n, 'rb').read()
                f.write(b); idx[n] = [g, off, len(b)]; off += len(b)
    js = ('/* Claude bağlantısı: sesler gün paketlerinden (kaynak/claudepaket.py) */\n'
          'const PKF = ' + json.dumps({str(g): f for g, f in files.items()}, separators=(',', ':')) + ';\n'
          'const PKI = ' + json.dumps({str(n): v for n, v in sorted(idx.items())}, separators=(',', ':')) + ';\n'
          'const PKB = {}, PKU = {}, PKW = {};\n'
          'function pkLoad(g){ return PKW[g] || (PKW[g] = fetch(PKF[g]).then(r => { if (!r.ok) throw new Error("http " + r.status); return r.arrayBuffer(); })'
          '.then(b => (PKB[g] = b)).catch(e => { delete PKW[g]; throw e; })); }\n'
          'function pkUrl(n){ if (PKU[n]) return PKU[n]; const x = PKI[n]; if (!x || !PKB[x[0]]) return "";'
          ' return (PKU[n] = URL.createObjectURL(new Blob([PKB[x[0]].slice(x[1], x[1] + x[2])], {type: "audio/mpeg"}))); }\n'
          'function pkAudio(n){ const a = new Audio(), u = pkUrl(n); if (u) { a.src = u; return a; } const x = PKI[n];'
          ' if (x) pkLoad(x[0]).then(() => { a.src = pkUrl(n); if (curA === a) { const p = a.play(); if (p && p.catch) p.catch(() => {}); } }).catch(() => {});'
          ' return a; }\n'
          '(async () => { for (const g of Object.keys(PKF).sort((a, b) => a - b)) { try { await pkLoad(g); } catch (e) {} } })();\n')
    m = re.search(r'const BUILD = "[0-9a-f]+";\n', html)
    if not m or html.count(OLD) != 1: raise SystemExit('index.html beklenen yerleri içermiyor (BUILD satırı / ses oluşturma satırı)')
    html = html[:m.end()] + js + html[m.end():]
    html = html.replace(OLD, 'pkAudio(n)')
    open(OUT + '/index.html', 'w', encoding='utf-8').write(html)
    for f in ['manifest.json', 'icon-192.png', 'apple-touch-icon.png']: shutil.copy(ROOT + '/' + f, OUT + '/' + f)
    # paketten kesilen baytlar özgün dosyayla aynı mı
    for n, (g, off, ln) in idx.items():
        with open(OUT + '/' + files[g], 'rb') as f:
            f.seek(off)
            if f.read(ln) != open(ROOT + '/a/%d.mp3' % n, 'rb').read(): raise SystemExit('paket bozuk: %d' % n)
    tot = sum(os.path.getsize(OUT + '/' + f) for f in files.values())
    print('paket: %d ses → %d paket dosyası (%.1f MB), Claude bağlantısında toplam %d dosya; baytlar özgün dosyalarla aynı. Klasör: %s'
          % (len(idx), len(files), tot / 1e6, len(files) + 4, OUT))

if __name__ == '__main__':
    main()
