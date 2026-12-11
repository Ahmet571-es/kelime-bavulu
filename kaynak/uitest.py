#!/usr/bin/env python3
"""Telefon ekranında uçtan uca deneme (Playwright; gerçek tıklamalar). Aşama 2, 11 Aralık 2026.
Sahte saatle 1., 2., 4., 8. ve 15. günlerin dersleri baştan sona çözülür (bütün soru türleri çıkar: dinleme, anlam, Türkçeden seçme,
harflerden dizme, boşluk doldurma, cümle dinleme); bazı sorulara bilerek yanlış cevap verilir (yeniden sorma, Yanlışlarım).
Ardından bütün ekranlar gezilir: Kelimelerim, kelime kartı, Sınavlar, sınav (30 kelimeyle denemelik), sonuç, Yanlışlarım, Araçlar,
Nasıl çalışır, yedek alma. Her adımda yatay taşma ölçülür; deneme 390 px'te ve 360 px'te ayrı ayrı yapılır.
Çalınan her sesin dosyası var mı (404 yok) ve sayfa hatası var mı da denetlenir.
Kullanım: python3 kaynak/uitest.py [--shots]   (önce python3 kaynak/build.py)"""
import sys, os, re, json, time, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = '/home/claude/work/shots'; os.makedirs(OUT, exist_ok=True)
SHOTS = '--shots' in sys.argv
PORT = 8790
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.ThreadingTCPServer(('127.0.0.1', PORT), functools.partial(H, directory=ROOT)); srv.daemon_threads = True
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = 'http://127.0.0.1:%d/index.html' % PORT
errs = []; seen_types = {}; shots = []
CLOCK = """(() => { const off = +(localStorage.getItem('kbt-off') || 0); const n = Date.now.bind(Date); Date.now = () => n() + off; })();"""
OVER = """() => { const w = window.innerWidth, out = []; const sw = document.documentElement.scrollWidth; if (sw > w + 1) out.push('sayfa genişliği ' + sw);
  document.querySelectorAll('#app *').forEach(e => { const r = e.getBoundingClientRect(); if (r.width && r.height && (r.right > w + 1 || r.left < -1)) out.push(e.tagName.toLowerCase() + '.' + String(e.className).split(' ')[0] + ' sağ ' + Math.round(r.right)); });
  return out.slice(0, 4); }"""

def over(pg, where):
    o = pg.evaluate(OVER)
    if o: errs.append('TAŞMA %d px, %s: %s' % (pg.viewport_size['width'], where, '; '.join(o)))
def shot(pg, name, full=True):
    if not SHOTS: return
    p = '%s/%s_%d.png' % (OUT, name, pg.viewport_size['width']); pg.screenshot(path=p, full_page=full); shots.append(p)
def set_day(pg, d):
    pg.evaluate("d => localStorage.setItem('kbt-off', String(d * 86400000))", d)
    pg.goto(URL); pg.wait_for_selector('.counter')
def text(pg): return pg.evaluate("document.getElementById('app').innerText")

def solve_lesson(pg, tag, wrong_every=0):
    """Dersi baştan sona çözer. wrong_every: her n. soruya bilerek yanlış cevap verir."""
    k = 0; qn = 0; t0 = time.time()
    while pg.evaluate("KB.view") == 'run':
        it = pg.evaluate("(() => { const L = KB.L, it = L.items[L.k]; return {k: it.k, w: it.w.w, ph: it.ph || ''}; })()")
        over(pg, '%s %s %s' % (tag, it['k'], it['w']))
        if it['k'] == 'card':
            if 'card' not in seen_types: seen_types['card'] = tag; shot(pg, 'kart')
            pg.click('button[data-act=next]'); continue
        q = pg.evaluate("(() => { const q = KB.Q; return {t: q.t, ans: q.ans, tiles: q.tiles || null, target: q.target || null, n: q.opts ? q.opts.length : 0}; })()")
        qn += 1
        bad = wrong_every and qn % wrong_every == 0
        if q['t'] not in seen_types: seen_types[q['t']] = tag; shot(pg, 'soru%d' % q['t'])
        if q['t'] == 33:
            if bad: pg.click('.tiles .tile[data-i="0"]')
            else:
                used = set()
                for ch in q['target']:
                    i = next(i for i, c in enumerate(q['tiles']) if c == ch and i not in used); used.add(i)
                    pg.click('.tiles .tile[data-i="%d"]' % i)
            over(pg, '%s diz' % tag)
            pg.click('button[data-act=chk]')
        else:
            i = q['ans'] if not bad else (q['ans'] + 1) % q['n']
            pg.click('.opts .opt[data-i="%d"]' % i)
        pg.wait_for_selector('.fb')
        ok = pg.evaluate("KB.A.ok")
        if ok == bool(bad): errs.append('%s: cevap sonucu beklenmedik (t=%s, yanlış istenen=%s)' % (tag, q['t'], bad))
        over(pg, '%s geri bildirim t=%s' % (tag, q['t']))
        if not ok and 'fb_bad' not in seen_types: seen_types['fb_bad'] = tag; shot(pg, 'yanlis_geribildirim')
        if ok and 'fb_ok' not in seen_types: seen_types['fb_ok'] = tag; shot(pg, 'dogru_geribildirim')
        pg.click('#nextb'); k += 1
        if time.time() - t0 > 400: errs.append(tag + ': ders bitmedi (zaman aşımı)'); break
    return qn

def run(width):
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c = b.new_context(viewport={'width': width, 'height': 780}, device_scale_factor=2, is_mobile=True, has_touch=True)
        c.add_init_script(CLOCK)
        pg = c.new_page()
        pg.on('pageerror', lambda e: errs.append('sayfa hatası: %s | %s' % (e, (e.stack or '').split(chr(10))[1:3])))
        pg.on('console', lambda m: errs.append('konsol: %s' % m.text) if m.type == 'error' else None)
        bad_audio = []
        pg.on('response', lambda r: bad_audio.append(r.url) if '/a/' in r.url and r.status >= 400 else None)
        pg.goto(URL); pg.wait_for_selector('.counter'); pg.evaluate("localStorage.clear()"); set_day(pg, 0)
        t = text(pg)
        if 'Bugünün dersi' not in t or '15 yeni' not in t: errs.append('ilk açılış: "Bugünün dersi · 15 yeni" yok: ' + t[:200])
        over(pg, 'ana ekran'); shot(pg, 'ana_ekran')
        stats = {}
        for day, wr in [(0, 5), (1, 7), (3, 0), (7, 6), (14, 0)]:
            set_day(pg, day)
            t = text(pg)
            if 'Bugünün dersi' not in t: errs.append('gün %d: ders düğmesi yok: %s' % (day + 1, t[:160])); continue
            m = re.search(r'Bugünün dersi\s*\n?\s*(.*?dk)', t); stats[day + 1] = m.group(1) if m else '?'
            pg.click('button.main[data-act=start]')
            n = solve_lesson(pg, 'gün %d' % (day + 1), wr)
            over(pg, 'gün sonu');
            if day == 0: shot(pg, 'gun_sonu')
            if 'tamam' not in text(pg) and 'bitti' not in text(pg).lower(): errs.append('gün %d: gün sonu ekranı beklenmedik' % (day + 1))
            pg.click('button[data-act=go][data-v=home]')
            if 'Bugünün dersi bitti' not in text(pg): errs.append('gün %d: ana ekranda "Bugünün dersi bitti" yok' % (day + 1))
            stats[day + 1] += ' → %d soru' % n
        over(pg, 'ana ekran (ders sonrası)'); shot(pg, 'ana_ekran_sonra')
        # Kelimelerim ve kart
        pg.click('button[data-v=words]'); over(pg, 'Kelimelerim'); shot(pg, 'kelimelerim')
        pg.click('.chips .ch[data-w="be"]'); pg.wait_for_selector('.card'); over(pg, 'kelime kartı (be)'); shot(pg, 'kart_detay')
        pg.click('details.ipa summary'); over(pg, 'IPA açık')
        pg.click('.bk .x'); pg.click('button.dh[data-g="3"]'); over(pg, 'Gün 3 (yakında) açık'); pg.click('.bk .x')
        # Yanlışlarım
        pg.click('button[data-v=wrongs]'); over(pg, 'Yanlışlarım'); shot(pg, 'yanlislarim')
        if pg.locator('button[data-act=start][data-k=yanlis]').count():
            pg.click('button[data-act=start][data-k=yanlis]'); solve_lesson(pg, 'yanlışlar'); pg.click('button[data-act=go][data-v=home]')
        else: errs.append('Yanlışlarım boş (bilerek yanlış yapılmıştı)')
        # Sınavlar + denemelik sınav (30 kelimeyle; gerçekte 50'de açılır)
        pg.click('button[data-v=exams]'); over(pg, 'Sınavlar'); shot(pg, 'sinavlar')
        intro = pg.evaluate("KB.M.counts().intro"); opened = pg.locator('.exr button[data-act=exam]').count()
        if (intro >= 50) != (opened > 0): errs.append('sınav açılması yanlış: %d kelimeye başlanmış, açık sınav %d' % (intro, opened))
        if opened:      # 50 kelimeden sonra 1. sınav ekrandan, gerçek tıklamayla
            pg.click('.exr button[data-act=exam][data-n="1"]'); over(pg, 'sınav girişi'); pg.click('button[data-act=exstart]')
        else:           # 50 kelime yoksa sınav ekranı denemelik olarak doğrudan açılır
            pg.click('.bk .x'); pg.evaluate("KB.start('sinav', 1)")
        solve_lesson(pg, 'sınav', 4)
        over(pg, 'sınav sonucu'); shot(pg, 'sinav_sonuc')
        if 'Sınav sonucu' not in text(pg): errs.append('sınav sonucu ekranı yok')
        pg.click('button[data-act=go][data-v=home]')
        # Araçlar, yedek, Nasıl çalışır
        pg.click('button[data-v=tools]'); over(pg, 'Araçlar'); shot(pg, 'araclar')
        pg.click('button[data-act=bkmake]'); pg.wait_for_selector('button[data-act=bkcopy]'); over(pg, 'yedek hazır')
        code = pg.evaluate("(async () => { return await (async () => { const m = /KB1J?-[A-Za-z0-9_-]+/.exec(document.querySelector('a.secondary') ? decodeURIComponent(document.querySelector('a.secondary').href) : ''); return m ? m[0] : ''; })(); })()")
        pg.click('button[data-act=bkno]'); pg.click('button[data-act=bkput]'); over(pg, 'yedek geri yükleme kutusu')
        pg.click('button[data-act=bkno]')
        pg.click('button[data-v=how]'); over(pg, 'Nasıl çalışır'); shot(pg, 'nasil')
        if bad_audio: errs.append('bulunamayan ses: %s' % sorted(set(bad_audio))[:5])
        b.close()
        return stats, code

if __name__ == '__main__':
    t0 = time.time()
    for w in (390, 360):
        st, code = run(w)
        print('%d px: günlük ders özetleri %s · yedek kodu %d karakter' % (w, st, len(code)))
    print('görülen soru türleri:', sorted(str(k) for k in seen_types))
    need = {'card', 1, 2, 3, 33, 4, 5}
    miss = [x for x in need if x not in seen_types]
    if miss: errs.append('çıkmayan soru türü: %s' % miss)
    print('süre %ds' % (time.time() - t0))
    print('\n'.join(errs[:40]) if errs else 'HATA YOK')
    if shots: print('ekran görüntüleri:', OUT)
    sys.exit(1 if errs else 0)
