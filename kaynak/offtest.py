#!/usr/bin/env python3
"""İnternetsiz kullanım ve ilerleme yedeği denemesi (Playwright). ingilizce/kaynak/offtest.py'den uyarlandı (Aşama 2, 11 Aralık 2026).
Bütün sesleri indir → ağı kes → hiç dinlenmemiş kelimelerde ses çalıyor mu; parça (Range) isteği; indirme yarıda kesilince kaldığı yerden
sürüyor mu; sesleri sil; yedek kodu başka tarayıcıda aynı ilerlemeyi getiriyor mu; 360 px'te taşma.
Service worker yalnız https'te kaydedildiği için sayfanın bir kopyasında https denetimi "true" yapılır (sw.js sürümü kopyaya göre yeniden hesaplanır).
Kullanım: python3 kaynak/offtest.py   (önce python3 kaynak/build.py ve bütün sesler a/ altında)"""
import os, sys, time, json, hashlib, shutil, threading, http.server, socketserver, re
from playwright.sync_api import sync_playwright
SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = '/tmp/kboff'; D = ROOT + '/kelime-bavulu'
shutil.rmtree(ROOT, ignore_errors=True); os.makedirs(D)
for f in ['index.html', 'sw.js', 'manifest.json', 'icon-192.png', 'icon-512.png', 'apple-touch-icon.png', 'kapak.jpg']: shutil.copy(SRC + '/' + f, D)
shutil.copytree(SRC + '/a', D + '/a'); shutil.copytree(SRC + '/h', D + '/h')
h = open(SRC + '/index.html', encoding='utf-8').read(); assert h.count('location.protocol === "https:"') == 1
h = h.replace('location.protocol === "https:"', 'true'); open(D + '/index.html', 'w', encoding='utf-8').write(h)
sw = open(SRC + '/sw.js', encoding='utf-8').read(); sw = re.sub(r'const V = "kb-[0-9a-f]+";', 'const V = "kb-%s";' % hashlib.sha256(h.encode()).hexdigest()[:10], sw)
open(D + '/sw.js', 'w', encoding='utf-8').write(sw)
STATE = {'down': False, 'n': 0, 'cut': 0}
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        p = self.path.split('?')[0]
        if p.endswith('.mp3'): STATE['n'] += 1
        if STATE['down'] or (STATE['cut'] and STATE['n'] > STATE['cut'] and p.endswith('.mp3')): self.connection.close(); return
        if p.endswith('/'): p += 'index.html'
        f = ROOT + p
        if not os.path.isfile(f): self.send_response(404); self.end_headers(); return
        b = open(f, 'rb').read(); ct = {'html': 'text/html; charset=utf-8', 'js': 'text/javascript', 'json': 'application/json', 'png': 'image/png', 'jpg': 'image/jpeg', 'mp3': 'audio/mpeg', 'ics': 'text/calendar; charset=utf-8'}.get(f.rsplit('.', 1)[-1], 'application/octet-stream')
        self.send_response(200); self.send_header('Content-Type', ct); self.send_header('Content-Length', str(len(b))); self.send_header('Cache-Control', 'no-store')
        self.send_header('ETag', '"%s"' % hashlib.md5(b).hexdigest()); self.end_headers()
        try: self.wfile.write(b)
        except Exception: pass
class Srv(socketserver.ThreadingMixIn, socketserver.TCPServer): allow_reuse_address = True; daemon_threads = True
srv = Srv(('127.0.0.1', 8791), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = 'http://127.0.0.1:8791/kelime-bavulu/'
ok = True
def check(label, cond, extra=''):
    global ok; ok = ok and bool(cond); print(('  TAMAM  ' if cond else '  HATA   ') + label + (' | ' + str(extra) if extra != '' else ''))
def text(pg): return pg.evaluate("document.getElementById('app').innerText")
def wait_dl(pg, limit=300):
    t = time.time()
    while time.time() - t < limit:
        if pg.evaluate("!KB.dl.busy"): return time.time() - t
        time.sleep(.4)
    return -1
def ses_count(pg): return pg.evaluate("caches.open('kb-ses-1').then(c => c.keys()).then(k => k.length)")
with sync_playwright() as p:
    b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    errs = []
    def ctxpage(w=390):
        c = b.new_context(viewport={'width': w, 'height': 800}); c.add_init_script("try { localStorage.setItem('kelime-bavulu-v1-intro', '1'); } catch (e) {}"); pg = c.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); return c, pg
    def load(pg): pg.goto(URL, wait_until='domcontentloaded'); pg.wait_for_selector('.counter'); time.sleep(.8)
    print('1) İlk açılış: menünün altında "Sesleri telefona indir" paneli')
    c1, pg = ctxpage(); load(pg); time.sleep(2.5); load(pg)
    t = text(pg); n = pg.evaluate("KB.ANUMS.length")
    check('service worker kuruldu ve sayfayı yönetiyor', pg.evaluate("!!navigator.serviceWorker.controller"), '')
    check('panel görünüyor, boyut yazıyor', 'Sesleri telefona indir' in t and 'MB' in t, re.findall(r'İndirilecek[^.]*\.', t))
    check('panel ana düğmenin ve menünün altında (15 Aralık 2026: tek büyük düğme önde)', t.index('İnternetsiz kullanım') > t.index('Araçlar') > t.index('Seviye 1'), '')
    print('2) Hepsini indir')
    pg.click('[data-act="dl"]'); time.sleep(.6)
    sec = wait_dl(pg); have = pg.evaluate("KB.dl.have"); k = ses_count(pg)
    check('bütün sesler indi', have == n and k >= n, '%d / %d ses, önbellekte %d kayıt, %.1f sn' % (have, n, k, sec))
    t = text(pg); check('panel alta indi ve "tamam" yazıyor', 'Bütün sesler telefonda' in t and t.index('Bütün sesler telefonda') > t.index('Seviyeler'), '')
    print('3) İnternet yok (uçak modu): hiç dinlenmemiş kelimelerde ses')
    STATE['down'] = True; c1.set_offline(True); load(pg)
    check('sayfa internetsiz açıldı', 'Seviye 1' in text(pg), '')
    sample = pg.evaluate("KB.ANUMS.filter((_, i) => i % 11 === 0)")
    res = pg.evaluate("""async ns => { const out = []; for (const n of ns) { try { const r = await fetch('a/' + n + '.mp3'); out.push(r.status === 200 && (await r.arrayBuffer()).byteLength > 500); } catch (e) { out.push(false); } } return out; }""", sample)
    check('internetsiz %d farklı ses dosyası açıldı' % len(sample), all(res), '%d / %d' % (sum(res), len(res)))
    played = []
    for w in ('there', 'like', 'of'):
        pg.evaluate("w => { document.querySelector('[data-v=words]').click(); }", w); time.sleep(.3)
        pg.evaluate("""(w => { const d = document.querySelector('#lv' + KB.M.BY[w].g + ' .dh'); if (d && d.getAttribute('aria-expanded') !== 'true') d.click(); })""", w)      # 14 Aralık 2026: Seviyeler'de yalnız sıradaki seviye açık gelir; kelimenin seviyesi açılır
        pg.click('.chips .ch[data-w="%s"]' % w); time.sleep(.3)
        n2 = pg.evaluate("w => KB.D.W.find(x => x.w === w).am", w)
        played.append(pg.evaluate("""n => new Promise(ok => { const a = new Audio('a/' + n + '.mp3'); a.oncanplaythrough = () => ok([true, a.readyState, a.duration > 0]); a.onerror = () => ok([false, a.error && a.error.code]); a.play().catch(() => {}); setTimeout(() => ok([false, 'zaman aşımı', a.readyState]), 5000); })""", n2))
        pg.click('.bk .x'); pg.click('.bk .x')
    check('there, like, of (erkek sesi, hiç çalınmamış) internetsiz çalıyor', all(x[0] and x[1] >= 3 and x[2] for x in played), played)
    rg = pg.evaluate("fetch('a/%d.mp3', {headers: {Range: 'bytes=10-'}}).then(async r => [r.status, r.headers.get('content-range'), (await r.arrayBuffer()).byteLength])" % sample[3])
    check('internetsiz parça (Range) isteği 206', rg[0] == 206 and rg[1].startswith('bytes 10-'), rg)
    STATE['down'] = False; c1.set_offline(False)
    print('4) İndirme yarıda kesilip sürüyor')
    c2, pg2 = ctxpage(); load(pg2); time.sleep(2.5); load(pg2)
    STATE['n'] = 0; STATE['cut'] = 45; pg2.click('[data-act="dl"]'); wait_dl(pg2); h1 = pg2.evaluate("KB.dl.have"); t = text(pg2)
    check('kesilince durdu, uyarı ve "kaldığı yerden devam" düğmesi çıktı', h1 < n and 'Kaldığı yerden devam et' in t, '%d indi | %s' % (h1, re.findall(r'(Bazı sesler[^.]*\.|İnternet bağlantısı[^.]*\.)', t)))
    STATE['cut'] = 0; STATE['n'] = 0; load(pg2)
    # Gün 17–18: ses sayısı 1000'i geçti; sayfa sayıları Türkçe biçimde yazıyor (1080 → "1.080"), denetim de öyle bakar
    trn = lambda v: format(v, ',').replace(',', '.')
    t = text(pg2); check('yeniden açınca kaç sesin indiğini gösteriyor', ('%s / %s' % (trn(h1), trn(n))) in t, re.findall(r'Seslerin .*? tanesi', t)[:1])
    pg2.click('[data-act="dl"]'); wait_dl(pg2)
    check('kaldığı yerden tamamlandı, yalnız eksikler indi', pg2.evaluate("KB.dl.have") == n and STATE['n'] <= n - h1 + 5, 'ikinci turda %d istek (eksik %d)' % (STATE['n'], n - h1))
    print('5) Sesleri sil')
    pg2.click('[data-act="dldel"]'); time.sleep(.3); pg2.click('[data-act="dldel2"]'); time.sleep(1)
    check('silindi, panel yeniden "indir" diyor', ses_count(pg2) == 0 and 'Sesleri telefona indir' in text(pg2), ses_count(pg2))
    c2.close()
    print('6) İlerleme yedeği')
    c3, a = ctxpage(); load(a)
    a.evaluate("""() => { const M = KB.M; ['1', '2'].forEach((key, n) => { const L = M.levelLesson(key, 'ders'); let k = 0;
        while (L.k < L.items.length && !(n === 1 && k++ > 12)) { const it = L.items[L.k];
          if (it.k === 'card') M.introduce(it.w); else if (it.k === 'info') {} else if (it.k === 'm') M.answerMatch(L, it, new Set(n === 0 && Math.random() < .3 ? [it.ws[0].w] : []));
          else M.answer(L, it, M.question(it), n === 1 || Math.random() < .8);
          M.next(L); }
        if (n === 0) M.levelFinish(L); }); localStorage.setItem('kelime-bavulu-v1', JSON.stringify(KB.S)); }""")
    load(a)
    ref = a.evaluate("JSON.parse(JSON.stringify({w: KB.S.w, xp: KB.S.xp, gd: KB.S.gd, lv: KB.S.lv}))")
    a.click('button[data-v=tools]'); a.click('[data-act="bkmake"]'); a.wait_for_selector('[data-act=bkcopy]')
    code = a.evaluate("KB.bkMake()"); msg = a.evaluate("c => KB.bkText(c)", code)
    check('yedek kodu hazır', code.startswith('KB1-') and ('Kendine gönder' in text(a) or 'WhatsApp' in text(a)), '%d kelime, mesaj %d karakter' % (len(ref['w']), len(msg)))
    a.evaluate("delete window.CompressionStream"); codej = a.evaluate("KB.bkMake()"); check('sıkıştırmasız yedek de üretiliyor (eski tarayıcı)', codej.startswith('KB1J-'), '%d karakter' % len(codej))
    c4, bpg = ctxpage(); load(bpg); bpg.click('button[data-v=tools]')
    bpg.click('[data-act="bkput"]'); time.sleep(.3); bpg.fill('#bkt', 'çöp metin 123'); bpg.click('[data-act="bkload"]'); time.sleep(.8)
    check('yanlış metinde uyarı', 'Yedek kodu bulunamadı' in text(bpg), '')
    bpg.fill('#bkt', msg[: len(msg) - 40]); bpg.click('[data-act="bkload"]'); time.sleep(.8)
    check('eksik yapıştırılan kodda uyarı', 'Kod okunamadı' in text(bpg), '')
    bpg.fill('#bkt', 'Tamam işte yedeğim:\n' + msg); bpg.click('[data-act="bkload"]'); time.sleep(1.2)
    got = bpg.evaluate("JSON.parse(JSON.stringify({w: KB.S.w, xp: KB.S.xp, gd: KB.S.gd, lv: KB.S.lv}))")
    check('başka telefonda geri yüklendi: kelimeler, kutular, puan, hedef günleri, seviyeler aynı', got == ref and ref['lv'].get('1', {}).get('r') == 6 and isinstance(ref['lv']['1'].get('d'), int) and ref['lv'].get('2', {}).get('r', 0) == 1, {k: got[k] == ref[k] for k in ref})
    load(bpg); check('sayfa yenilenince de duruyor', bpg.evaluate("Object.keys(KB.S.w).length") == len(ref['w']) and bpg.evaluate("KB.S.xp") == ref['xp'], '')
    bpg.click('button[data-v=tools]'); bpg.click('[data-act="bkput"]'); time.sleep(.3); bpg.fill('#bkt', msg); bpg.click('[data-act="bkload"]'); time.sleep(.8)
    check('aynı yedek ikinci kez: "zaten var" deniyor', 'zaten bu telefonda var' in text(bpg), '')
    c5, cpg = ctxpage(); load(cpg); cpg.evaluate("v => KB.bkLoad(v)", codej); time.sleep(.5)
    check('sıkıştırmasız yedek de geri yükleniyor', cpg.evaluate("Object.keys(KB.S.w).length") == len(ref['w']), '')
    print('7) 360 px ekranda taşma')
    c6, s6 = ctxpage(360); load(s6); time.sleep(2.5); load(s6)
    ov = lambda: s6.evaluate("document.documentElement.scrollWidth")
    w0 = ov(); s6.click('[data-act="dl"]'); time.sleep(.5); w1 = ov(); wait_dl(s6); w2 = ov()
    s6.click('button[data-v=tools]'); w3 = ov(); s6.click('[data-act="bkmake"]'); s6.wait_for_selector('[data-act=bkcopy]'); w4 = ov()
    s6.click('[data-act="bkno"]'); s6.click('[data-act="bkput"]'); w5 = ov(); s6.click('[data-act="bkno"]'); s6.click('[data-act="dldel"]'); w6 = ov()
    check('hiçbir durumda yatay taşma yok', max(w0, w1, w2, w3, w4, w5, w6) <= 360, [w0, w1, w2, w3, w4, w5, w6])
    print('8) Günlük hatırlatma (https sitede takvim dosyası bağlantısı; service worker dosyayı aynen geçiriyor)')
    s6.select_option('#remh', '7')
    hr = s6.evaluate("[...document.querySelectorAll('#rem a[data-act=remset]')].map(a => a.getAttribute('href'))")
    check('iki bağlantı: Google Takvim + h/07.ics', len(hr) == 2 and 'h/07.ics' in hr and any('calendar.google.com' in x and 'T070000' in x for x in hr), [x[:60] for x in hr])
    r = s6.evaluate("fetch('h/07.ics').then(async r => ({st: r.status, ct: r.headers.get('Content-Type'), t: await r.text()}))")
    check('takvim dosyası service worker üzerinden aynen geliyor', r['st'] == 200 and 'text/calendar' in (r['ct'] or '') and 'T070000' in r['t'] and r['t'].startswith('BEGIN:VCALENDAR') and 'RRULE:FREQ=DAILY' in r['t'], [r['st'], r['ct']])
    w7 = ov(); check('hatırlatma bölümünde yatay taşma yok', w7 <= 360, w7)
    check('sayfa hatası yok', not errs, errs[:3])
    b.close()
print('SONUÇ:', 'HEPSİ TAMAM' if ok else 'HATA VAR')
sys.exit(0 if ok else 1)
