#!/usr/bin/env python3
"""Claude bağlantısı paketinin denemesi (11 Aralık 2026, Gün 9–10 sohbeti). Önce: python3 kaynak/claudepaket.py
Claude bağlantısında sayfa bir çerçevenin (iframe) içinde açılır; burada da öyle açılır (indirme düğmesi ve service worker devre dışı kalır).
Denetlenenler: sayfa hatası ve bulunamayan dosya yok; gün paketlerinin hepsi iniyor; paket henüz inmeden basılan ses (son gün, paket
bilerek geciktirilir) paket inince çalıyor; HER sesin paketten kesilen baytları tarayıcıda ses olarak çözülüyor (süre > 0,15 sn);
Seviyeler ekranında (eski adı Kelimelerim) yeni günün bir kartında hoparlöre basınca ses çalıyor."""
import sys, os, time, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright
OUT = '/home/claude/work/claude'; PORT = 8799
open(OUT + '/_cerceve.html', 'w').write('<!DOCTYPE html><html><body style="margin:0"><iframe id="f" src="index.html" style="border:0;width:390px;height:780px"></iframe></body></html>')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.ThreadingTCPServer(('127.0.0.1', PORT), functools.partial(H, directory=OUT)); srv.daemon_threads = True
threading.Thread(target=srv.serve_forever, daemon=True).start()
errs = []; notes = []
with sync_playwright() as p:
    b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    c = b.new_context(viewport={'width': 390, 'height': 780}); c.add_init_script("try { localStorage.setItem('kelime-bavulu-v1-intro', '1'); } catch (e) {}")
    pg = c.new_page()
    pg.on('pageerror', lambda e: errs.append('sayfa hatası: %s' % e))
    pg.on('response', lambda r: errs.append('bulunamadı: %s (%d)' % (r.url, r.status)) if r.status >= 400 else None)
    held = []      # son günün paketi bekletilir (istek bırakılana kadar inmez)
    def slow(route): held.append(route)
    pg.goto('http://127.0.0.1:%d/_cerceve.html' % PORT)
    f = pg.frame_locator('#f'); fr = pg.frames[1]
    fr.wait_for_selector('.counter')
    if fr.evaluate('window.top === window'): errs.append('sayfa çerçevede açılmadı')
    G = fr.evaluate('Object.keys(PKF).sort((a, b) => a - b)')
    # paket henüz inmeden basılan ses: son günün paketi geciktirilir, sayfa yeniden açılır, hemen o günün son sesi çalınır
    pg.route('**/p/g%02d.mp3' % int(G[-1]), slow)
    fr.evaluate('localStorage.clear()'); fr.goto('http://127.0.0.1:%d/index.html' % PORT)
    fr = pg.frames[1]; fr.wait_for_selector('.counter')
    n = fr.evaluate('(() => { const g = Object.keys(PKF).sort((a, b) => a - b).pop(); const ns = Object.keys(PKI).filter(k => String(PKI[k][0]) === g).map(Number); const n = Math.max(...ns); play(n); return [n, !!PKB[g], AC[n].src]; })()')
    notes.append('paket inmeden basılan ses %d (paket o an inmiş mi: %s, src: "%s")' % (n[0], n[1], n[2][:5]))
    if n[1]: errs.append('geciktirme işlemedi: paket ses basılmadan inmişti')
    time.sleep(.5)
    if fr.evaluate('(n) => AC[n].src', n[0]): errs.append('paket inmeden ses kaynağı dolu çıktı')
    for r in held: r.continue_()
    ok = False
    for _ in range(40):
        time.sleep(.25)
        st = fr.evaluate('(n) => { const a = AC[n]; return [a.src.slice(0, 5), a === curA, !a.paused || a.currentTime > 0 || a.ended, a.error ? a.error.code : 0]; }', n[0])
        if st[0] == 'blob:' and st[1] and st[2]: ok = True; break
    if not ok: errs.append('paket inince ses çalmadı: %s' % st)
    pg.unroute('**/p/g%02d.mp3' % int(G[-1]))
    # bütün paketler iniyor mu, her ses çözülüyor mu
    for _ in range(80):
        if fr.evaluate('Object.keys(PKB).length === Object.keys(PKF).length'): break
        time.sleep(.25)
    else: errs.append('paketlerin hepsi inmedi: %s' % fr.evaluate('Object.keys(PKB)'))
    res = fr.evaluate("""async () => { const ctx = new OfflineAudioContext(1, 24000, 24000), bad = [], ds = [];
        for (const n of Object.keys(PKI)) { const [g, o, l] = PKI[n];
          try { const d = (await ctx.decodeAudioData(PKB[g].slice(o, o + l))).duration; ds.push(d); if (!(d > .15)) bad.push(n + ':' + d); } catch (e) { bad.push(n + ':' + e); } }
        return {n: ds.length, bad, min: Math.min(...ds), max: Math.max(...ds)}; }""")
    notes.append('çözülen ses %d (en kısa %.2f sn, en uzun %.2f sn)' % (res['n'], res['min'], res['max']))
    if res['bad']: errs.append('çözülemeyen ses: %s' % res['bad'][:10])
    # ekrandan: Seviyeler (eski Kelimelerim) → yeni günün son kelimesi → hoparlör
    w = fr.evaluate('KB.D.W[KB.D.W.length - 1].w')
    fr.click('button[data-v=words]'); fr.evaluate("""(w => { const d = document.querySelector('#lv' + KB.M.BY[w].g + ' .dh'); if (d && d.getAttribute('aria-expanded') !== 'true') d.click(); })""", w); fr.click('.chips .ch[data-w="%s"]' % w); fr.wait_for_selector('.card')
    fr.click('.card button[data-act=say] >> nth=0'); time.sleep(1.2)
    st = fr.evaluate('curA ? [curA.src.slice(0, 5), !curA.paused || curA.currentTime > 0 || curA.ended, curA.error ? curA.error.code : 0] : null')
    notes.append('ekranda %s kartının hoparlörü: %s' % (w, st))
    if not st or st[0] != 'blob:' or not st[1] or st[2]: errs.append('kartta hoparlöre basınca ses çalmadı: %s' % st)
    pg.screenshot(path='/home/claude/work/shots/claude_kart_%s.png' % w)
    b.close()
os.remove(OUT + '/_cerceve.html')
print('\n'.join(notes))
print('\n'.join(errs) if errs else 'HEPSİ TAMAM')
sys.exit(1 if errs else 0)
