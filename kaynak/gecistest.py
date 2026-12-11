#!/usr/bin/env python3
"""Eski sürümden yeni sürüme geçiş denemesi (11 Aralık 2026, Gün 3–4 sohbeti).
Telefonunda bir önceki sürüm (depodaki son commit'in index.html / sw.js'i) kurulu ve ilerlemesi olan kullanıcı, yeni derleme yayına
çıkınca ne yaşar? Denetlenenler: ilk açılışta telefondaki eski kopya açılır; sonraki açılışta yeni sürüme geçer; kutular, doğru günler,
puan aynen kalır; yeni kelimeler gelir ve bugünün dersi yeni günün kelimeleriyle tanıtım sırasında başlar; yeni sesler açılır; sayfa hatası yok.
Service worker yalnız https'te kaydedildiği için (offtest.py gibi) kopyalarda https denetimi "true" yapılır, sw.js sürümü kopyaya göre hesaplanır.
Kullanım: python3 kaynak/gecistest.py     (önce python3 kaynak/build.py; commit'ten ÖNCE çalıştırılır — eski sürüm HEAD'den alınır)"""
import sys, os, re, json, glob, shutil, hashlib, subprocess, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = '/home/claude/work/gecis'; SITE = W + '/site'; PORT = 8795
shutil.rmtree(W, ignore_errors=True); os.makedirs(SITE + '/a')
git = lambda f: subprocess.run(['git', '-C', ROOT, 'show', 'HEAD:' + f], capture_output=True, text=True, check=True).stdout
OLD_HTML, OLD_SW = git('index.html'), git('sw.js')
data = lambda h: json.loads(re.search(r'const D = (\{.*?\});\n', h, re.S).group(1))
OD, ND = data(OLD_HTML), data(open(ROOT + '/index.html', encoding='utf-8').read())
if len(ND['W']) <= len(OD['W']): sys.exit('Yeni derlemede yeni kelime yok (eski %d, yeni %d); bu deneme yeni gün eklenince anlamlı.' % (len(OD['W']), len(ND['W'])))
for f in ['manifest.json', 'icon-192.png', 'icon-512.png', 'apple-touch-icon.png', 'kapak.jpg']: shutil.copy(ROOT + '/' + f, SITE)
need = {n for x in OD['W'] for n in [x['af'], x['am']] + [k['a'] for k in x['k']]}
for n in need: shutil.copy(ROOT + '/a/%d.mp3' % n, SITE + '/a/')
open(SITE + '/manifest.json', 'w').write(git('manifest.json'))

def deploy(html, sw):
    assert html.count('location.protocol === "https:"') == 1
    html = html.replace('location.protocol === "https:"', 'true'); open(SITE + '/index.html', 'w', encoding='utf-8').write(html)
    h = hashlib.sha256(html.encode()).hexdigest()[:10]
    open(SITE + '/sw.js', 'w').write(re.sub(r'^const V = "kb-[0-9a-f]*";', 'const V = "kb-%s";' % h, sw, count=1, flags=re.M))
deploy(OLD_HTML, OLD_SW)

class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.ThreadingTCPServer(('127.0.0.1', PORT), functools.partial(H, directory=SITE)); srv.daemon_threads = True
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = 'http://127.0.0.1:%d/' % PORT
res = []
def ok(c, m, x=''): res.append(bool(c)); print(('TAMAM ' if c else 'HATA  ') + m, x if x != '' else '')
def load(pg, wait): pg.reload() if pg.url.startswith('http') else pg.goto(URL); pg.wait_for_selector('.counter'); pg.wait_for_timeout(wait)
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(W + '/profil', viewport={'width': 390, 'height': 800})
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    load(pg, 2500); load(pg, 800)
    old_build = pg.evaluate('KB.BUILD')
    ok(pg.evaluate('!!navigator.serviceWorker.controller'), 'eski sürüm kuruldu, service worker sayfayı yönetiyor', old_build)
    # eski sürümde bütün kelimelere başlanmış, ilk 10'u ezberlenmiş, gerisi yarın sorulacak olsun (5 gün önce başlamış)
    pg.evaluate("""() => { Object.values(KB.M.BY).forEach(x => KB.M.introduce(x)); const ws = Object.keys(KB.S.w), T = KB.M.today();
        ws.forEach((w, i) => { const s = KB.S.w[w]; s.in = T - 5; if (i < 10) { s.b = 4; s.d = [T - 5, T - 3, T - 1]; s.t3 = 1; s.au = 1; s.due = T + 3; }
                               else { s.b = 1; s.d = [T - 5]; s.due = T + 1; } });
        KB.S.xp = 1234; localStorage.setItem('kelime-bavulu-v1', JSON.stringify(KB.S)); }""")
    before = json.loads(pg.evaluate("localStorage.getItem('kelime-bavulu-v1')")); c0 = pg.evaluate('KB.M.counts()')
    ok(c0['avail'] == len(OD['W']) and c0['intro'] == len(OD['W']), 'eski sürümde %d kelime, hepsine başlanmış' % len(OD['W']), {k: c0[k] for k in ('avail', 'intro', 'mem')})
    # yayın: yeni derleme sunucuya konur
    shutil.copy(ROOT + '/manifest.json', SITE + '/manifest.json')
    for f in glob.glob(ROOT + '/a/*.mp3'): shutil.copy(f, SITE + '/a/')
    deploy(open(ROOT + '/index.html', encoding='utf-8').read(), open(ROOT + '/sw.js').read())
    load(pg, 2500)
    ok(pg.evaluate('KB.BUILD') == old_build, 'yayından sonraki ilk açılışta telefondaki eski kopya açıldı (yeni sürüm arkada iner)')
    load(pg, 1000)
    nb = pg.evaluate('KB.BUILD'); want = open(ROOT + '/index.html', encoding='utf-8').read().split('const BUILD = "')[1][:8]
    ok(nb == want and nb != old_build, 'sonraki açılışta yeni sürüme geçti', '%s → %s' % (old_build, nb))
    after = json.loads(pg.evaluate("localStorage.getItem('kelime-bavulu-v1')"))
    same = all(after['w'].get(w, {}).get(k) == v[k] for w, v in before['w'].items() for k in ('b', 'd', 't3', 'au', 'in', 'due'))
    ok(same and after.get('xp') == 1234, 'eski ilerleme aynen duruyor (kutular, doğru günler, tarihler, puan)')
    c1 = pg.evaluate('KB.M.counts()')
    ok(c1['avail'] == len(ND['W']) and c1['intro'] == c0['intro'] and c1['mem'] == c0['mem'],
       'yeni sürümde %d kelime; başlanmış ve ezberlenmiş sayısı değişmedi' % len(ND['W']), {k: c1[k] for k in ('avail', 'intro', 'mem')})
    nxt = pg.evaluate('KB.M.todo().nw.filter(x => !KB.S.w[x.w]).map(x => x.w)')
    exp = [x['w'] for x in ND['W'] if not x.get('bs')][len(OD['W']):len(OD['W']) + 15]
    ok(nxt == exp, 'bugünün dersinde yeni kelimeler tanıtım sırasıyla geliyor', nxt)
    newa = sorted({n for x in ND['W'] for n in [x['af'], x['am']] + [k['a'] for k in x['k']]} - need)
    st = pg.evaluate("ns => Promise.all(ns.map(n => fetch('a/' + n + '.mp3').then(r => r.status)))", [newa[0], newa[len(newa) // 2], newa[-1]])
    ok(st == [200, 200, 200], 'yeni ses dosyaları açılıyor', st)
    ok(not errs, 'sayfa hatası yok', errs)
    ctx.close()
print('SONUÇ:', 'HEPSİ TAMAM' if all(res) else 'HATA VAR')
sys.exit(0 if all(res) else 1)
