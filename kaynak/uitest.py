#!/usr/bin/env python3
"""Telefon ekranında uçtan uca deneme (Playwright; gerçek tıklamalar). Aşama 2, 11 Aralık 2026; 12 Aralık 2026'da seviye düzenine göre yeniden yazıldı.
1. gün: Seviye 1 baştan sona (kartlar, ses ve okunuş soruları, eşleştirme; bilerek yanlış cevap ve yanlış eşleştirme → turun sonunda
yeniden sorma), seviye sonu "15 kelimeyi tekrar et", sonra "sonraki seviyeye geç" ile Seviye 2: yarıda bırakılır (✕), ana ekranda
"Kaldığın yerden devam · Tur …", kaldığı turdan devam edilir. 2., 4., 8., 15. günler: Günlük tekrar + bir seviye (kutular yükseldikçe
harflerden dizme, boşluk doldurma, cümle dinleme de çıkar). Ardından bütün ekranlar gezilir: Seviyeler (bitmiş seviyede "Tekrar et"),
kelime kartı, Yanlışlarım, Sınavlar, sınav, sonuç, Araçlar, Nasıl çalışır, yedek alma. Her adımda yatay taşma ölçülür; 390 ve 360 px.
Çalınan her sesin dosyası var mı (404 yok) ve sayfa hatası var mı da denetlenir.
14 Aralık 2026: karışık tekrar (tekrar yokken ana ekrandan), yalnız günlük tekrarla günlük hedef, Seviyeler ekranında turların ayrı
görünmesi, biten turu "Yeniden" ile tek başına yapma, bitmiş seviyede "Baştan yap"ı yarıda bırakma, yarıda duran seviyede "Baştan başla",
✕ ile çıkınca Seviyeler ekranına (kaldığı yere) dönme.
15 Aralık 2026 (ezber odaklı düzen): ana ekranda tek büyük düğme + menü; turun sonunda yazarak hatırlama; seviye sonunda ezber sınavı
(giriş ekranı, "Ezber sınavı" etiketi); yanlışlar iki kez doğru yapılana kadar geri gelir (dersler uzar); zamanı gelen tekrar varken ana
düğme yalnız günlük tekrardır. İlk açılış tanıtımı burada atlanır (ezbertest.py dener).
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

def solve_match(pg, tag, bad):
    q = pg.evaluate("(() => { const q = KB.Q; return {L: q.L.map(x => x.w), R: q.R.map(x => x.w)}; })()")
    if 7 not in seen_types: seen_types[7] = tag; shot(pg, 'eslestir')
    over(pg, '%s eşleştirme' % tag)
    if bad and len(q['L']) > 1:      # önce bir yanlış çift
        j = next(j for j, w in enumerate(q['R']) if w != q['L'][0])
        pg.click('.mb.en[data-i="0"]'); pg.click('.mb.tr[data-i="%d"]' % j)
        if pg.locator('.mb.wrong').count() != 2: errs.append('%s: yanlış eşleştirme kırmızı görünmedi' % tag)
        if 'esles_yanlis' not in seen_types: seen_types['esles_yanlis'] = tag; shot(pg, 'eslestir_yanlis')
        pg.wait_for_timeout(750)
    for i, w in enumerate(q['L']):
        pg.click('.mb.en[data-i="%d"]' % i); pg.click('.mb.tr[data-i="%d"]' % q['R'].index(w))
    pg.wait_for_selector('.fb')
    if pg.evaluate("KB.A.ok") == bool(bad and len(q['L']) > 1): errs.append('%s: eşleştirme sonucu beklenmedik' % tag)
    over(pg, '%s eşleştirme sonucu' % tag)
    if 'esles_sonuc' not in seen_types: seen_types['esles_sonuc'] = tag; shot(pg, 'eslestir_sonuc')
    pg.click('#nextb')

def solve_lesson(pg, tag, wrong_every=0, stop=0):
    """Dersi baştan sona çözer. wrong_every: her n. soruya bilerek yanlış cevap verir (eşleştirmede bir yanlış çift). stop: n öğeden sonra bırakır."""
    k = 0; qn = 0; t0 = time.time(); steps = 0
    while pg.evaluate("KB.view") == 'run':
        steps += 1
        if stop and steps > stop: return qn
        it = pg.evaluate("(() => { const L = KB.L, it = L.items[L.k]; return {k: it.k, w: it.w ? it.w.w : it.ws ? it.ws.map(x => x.w).join('/') : '', ph: it.ph || '', hat: !!it.hat, fin: !!it.fin}; })()")
        over(pg, '%s %s %s' % (tag, it['k'], it['w']))
        if it['k'] == 'info':      # ezber sınavının giriş ekranı
            if 'ezber_giris' not in seen_types: seen_types['ezber_giris'] = tag; shot(pg, 'ezber_sinavi_giris')
            if 'Son adım: ezber sınavı' not in text(pg) or 'Sınava başla' not in text(pg): errs.append('%s: ezber sınavı giriş ekranı beklenmedik: %s' % (tag, text(pg)[:200]))
            pg.click('#nextb'); continue
        if it['k'] == 'card':
            if 'card' not in seen_types: seen_types['card'] = tag; shot(pg, 'kart')
            pg.click('button[data-act=next]'); continue
        if it['k'] == 'm':
            qn += 1; solve_match(pg, tag, wrong_every and qn % wrong_every == 0); continue
        q = pg.evaluate("(() => { const q = KB.Q; return {t: q.t, ans: q.ans, tiles: q.tiles || null, target: q.target || null, n: q.opts ? q.opts.length : 0}; })()")
        qn += 1
        bad = wrong_every and qn % wrong_every == 0
        if q['t'] not in seen_types: seen_types[q['t']] = tag; shot(pg, 'soru%d' % q['t'])
        if it.get('hat') and len(it['w']) > 1 and 'hatirla' not in seen_types:      # tek harfli kelimede (I, a) harf dizme kurulamaz; seçenekli sorulur
            seen_types['hatirla'] = tag; shot(pg, 'hatirla')
            if 'Hatırla' not in text(pg): errs.append('hatırlama sorusunda "Hatırla" etiketi yok')
            if q['t'] != 33 or not pg.locator('.tiles .tile').count(): errs.append('turun sonundaki hatırlama harflerden dizme değil (%s, tür %s)' % (it['w'], q['t']))
        if it.get('fin') and 'ezber' not in seen_types:
            seen_types['ezber'] = tag; shot(pg, 'ezber_sinavi_soru')
            if 'Ezber sınavı' not in text(pg): errs.append('ezber sınavı sorusunda "Ezber sınavı" etiketi yok: ' + text(pg)[:120])
        if q['t'] == 8 and pg.locator('.show').count(): errs.append('%s: "duy, Türkçesini seç" sorusunda kelimenin yazısı görünüyor' % tag)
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
        c.add_init_script(CLOCK); c.add_init_script("try { localStorage.setItem('kelime-bavulu-v1-intro', '1'); } catch (e) {}")
        pg = c.new_page()
        pg.on('pageerror', lambda e: errs.append('sayfa hatası: %s | %s' % (e, (e.stack or '').split(chr(10))[1:3])))
        pg.on('console', lambda m: errs.append('konsol: %s' % m.text) if m.type == 'error' else None)
        bad_audio = []
        pg.on('response', lambda r: bad_audio.append(r.url) if '/a/' in r.url and r.status >= 400 else None)
        pg.goto(URL); pg.wait_for_selector('.counter'); pg.evaluate("localStorage.clear()"); set_day(pg, 0)
        t = text(pg)
        if 'Seviye 1' not in t or '15 yeni kelime' not in t or 'Günlük tekrar' in t: errs.append('ilk açılış: "Seviye 1 · 15 yeni kelime" yok ya da boş günlük tekrar var: ' + t[:240])
        if pg.locator('button.main').count() != 1 or 'Başla' not in pg.inner_text('button.main') or '510 İngilizce kelime' not in t: errs.append('ilk açılış: tek büyük "Başla" düğmesi / 510 kelime yazısı yok: ' + t[:240])
        if pg.locator('.menu button').count() < 5 or pg.locator('.menu button[data-act=start]').count(): errs.append('ilk açılış: menü satırları beklenmedik (%d satır)' % pg.locator('.menu button').count())
        over(pg, 'ana ekran'); shot(pg, 'ana_ekran')
        stats = {}
        # 1. gün: Seviye 1 → seviye tekrarı → Seviye 2 (yarıda bırak, devam et)
        pg.click('button.main[data-act=lv]')
        n = solve_lesson(pg, 'seviye 1', 4)
        t = text(pg); over(pg, 'seviye sonu'); shot(pg, 'seviye_sonu')
        if 'Seviye 1 bitti' not in t or '15 kelimeyi bir kez daha tekrar et' not in t or 'Sıradaki seviyeye geç (Seviye 2)' not in t or 'Ezber sınavında 15 kelimenin hepsini doğru yaptın' not in t: errs.append('seviye sonu ekranı beklenmedik: ' + t[:300])
        if pg.evaluate("(() => { const a = document.querySelector('button[data-act=lv]'), b = document.querySelector('button[data-act=lvt]'); return a.classList.contains('primary') && a.getBoundingClientRect().top < b.getBoundingClientRect().top; })()") is not True: errs.append('seviye sonunda "Sıradaki seviyeye geç" asıl (üstteki) düğme değil')
        if pg.evaluate("KB.S.lv['1'].r === 6 && KB.S.lv['1'].d === KB.M.today() && Object.values(KB.L.need).every(v => v === 0)") is not True: errs.append('seviye 1 kaydı / iki doğru sayaçları beklenmedik: ' + pg.evaluate("JSON.stringify([KB.S.lv['1'], KB.L.need])"))
        pg.click('button[data-act=lvt]')
        n2 = solve_lesson(pg, 'seviye 1 tekrarı', 5)
        t = text(pg); over(pg, 'seviye tekrarı sonu'); shot(pg, 'seviye_tekrari_sonu')
        if 'tekrarı bitti' not in t: errs.append('seviye tekrarı sonu ekranı yok: ' + t[:200])
        pg.click('button[data-act=lv][data-k="2"]')
        solve_lesson(pg, 'seviye 2 (yarım)', 0, stop=11)
        pg.click('button.x[data-act=quit]'); t = text(pg); over(pg, 'yarıda bırakılmış seviye'); shot(pg, 'ana_ekran_yarim')
        r = pg.evaluate("KB.S.lv['2'] ? KB.S.lv['2'].r : 0")
        if r < 1 or ('Seviye 2 · Tur %d / 5' % (r + 1)) not in t or 'Devam et' not in pg.inner_text('button.main') or pg.locator('button.main').count() != 1: errs.append('yarıda bırakınca ana ekranda "Devam et · Seviye 2 · Tur %d / 5" yok: %s' % (r + 1, t[:300]))
        pg.click('button.main[data-act=lv]')
        if pg.evaluate("KB.L.items[0].r") != r: errs.append('seviye 2 kaldığı turdan başlamadı')
        solve_lesson(pg, 'seviye 2 (devam)', 6)
        if 'Seviye 2 bitti' not in text(pg): errs.append('seviye 2 bitmedi')
        pg.click('button[data-act=go][data-v=home]')
        if 'Bugünün hedefi tamam' not in text(pg): errs.append('1. gün: ana ekranda "Bugünün hedefi tamam" yok')
        # karışık tekrar: bugün sorulacak tekrar yokken ana ekranda çıkar
        over(pg, 'ana ekran (karışık tekrar düğmesi)'); shot(pg, 'ana_ekran_karisik')
        if pg.locator('.menu button[data-act=start][data-k=serbest]').count() != 1 or 'Karışık tekrar' not in text(pg) or '20 kelime' not in pg.inner_text('.menu button[data-k=serbest]'): errs.append('1. gün: menüde "Karışık tekrar · 20 kelime" yok: ' + text(pg)[:400])
        else:
            due0 = pg.evaluate("JSON.stringify(Object.keys(KB.S.w).map(k => [k, KB.S.w[k].due]))")
            pg.click('button[data-act=start][data-k=serbest]')
            nk = solve_lesson(pg, 'karışık tekrar')
            t = text(pg); over(pg, 'karışık tekrar sonu'); shot(pg, 'karisik_tekrar_sonu')
            if 'Karışık tekrar bitti' not in t or 'Bir tur daha' not in t or nk != 20: errs.append('karışık tekrar sonu beklenmedik (%d soru): %s' % (nk, t[:200]))
            if pg.evaluate("JSON.stringify(Object.keys(KB.S.w).map(k => [k, KB.S.w[k].due]))") != due0: errs.append('karışık tekrarda doğru cevaplar tekrar günlerini değiştirdi')
            pg.click('button[data-act=start][data-k=serbest]'); solve_lesson(pg, 'karışık tekrar 2', 0, stop=3); pg.click('button.x[data-act=quit]')
            if pg.evaluate("KB.view") != 'home': errs.append('karışık tekrardan ✕ ile ana ekrana dönülmedi')
        stats[1] = 'seviye 1: %d soru, tekrarı: %d soru' % (n, n2)
        for day, wr in [(1, 7), (3, 0), (7, 6), (14, 0)]:
            set_day(pg, day)
            t = text(pg)
            m = re.search(r'Günlük tekrar · (\d+) kelime', t)
            if not m: errs.append('gün %d: "Günlük tekrar" düğmesi yok: %s' % (day + 1, t[:200])); continue
            stats[day + 1] = '%s tekrar' % m.group(1)
            if day == 1: shot(pg, 'ana_ekran_tekrar')
            if pg.locator('button.main').count() != 1 or pg.locator('button.main.revbtn').count() != 1 or pg.locator('.menu button[data-k=serbest]').count(): errs.append('gün %d: tekrar varken ana ekranda tek büyük düğme günlük tekrar olmalı' % (day + 1))
            if day == 1:      # önce tekrar, sonra yeni: Seviyeler'den sıradaki seviyeye basınca günlük tekrar açılır
                cur = pg.evaluate("KB.M.current().key")
                pg.click('button[data-v=words]'); pg.click('#lv%s .lva button[data-act=lv]' % cur)
                if pg.evaluate("KB.L && KB.L.kind") != 'gun' or 'Önce günlük tekrar' not in pg.evaluate("document.getElementById('toast').textContent"): errs.append('tekrar beklerken seviyeye basınca günlük tekrar açılmadı: ' + pg.evaluate("document.getElementById('toast').textContent"))
                shot(pg, 'once_tekrar', False); pg.click('button.x[data-act=quit]'); pg.click('.bk .x'); pg.wait_for_selector('.counter')
            pg.click('button.revbtn[data-act=start]')
            n = solve_lesson(pg, 'gün %d tekrar' % (day + 1), wr)
            if 'Günlük tekrar bitti' not in text(pg): errs.append('gün %d: günlük tekrar sonu ekranı yok' % (day + 1))
            over(pg, 'günlük tekrar sonu')
            if day == 1: shot(pg, 'gunluk_tekrar_sonu')
            pg.click('button[data-act=lv]')
            solve_lesson(pg, 'gün %d seviye' % (day + 1), wr)
            pg.click('button[data-act=go][data-v=home]')
            if 'Günlük tekrar' in text(pg) and pg.locator('button.revbtn').count(): errs.append('gün %d: tekrar bitti ama düğme duruyor' % (day + 1))
            stats[day + 1] += ' → %d soru + seviye' % n
        over(pg, 'ana ekran (ders sonrası)'); shot(pg, 'ana_ekran_sonra')
        # Seviyeler ve kart
        pg.click('button[data-v=words]'); over(pg, 'Seviyeler'); shot(pg, 'seviyeler')
        t = text(pg)
        if '✓ bitti' not in t or 'sıradaki' not in t or '🔒 kilitli' not in t: errs.append('Seviyeler ekranında bitti / sıradaki / kilitli durumları yok')
        cur = pg.evaluate("KB.M.current().key")
        if pg.locator('.dh[aria-expanded=true]').count() != 1 or pg.locator('#lv%s .dh[aria-expanded=true]' % cur).count() != 1: errs.append('Seviyeler: yalnız sıradaki seviye açık gelmeliydi')
        if pg.evaluate("document.querySelector('.day.cur').getBoundingClientRect().top") > 780: errs.append('Seviyeler: sıradaki seviye ekranda görünmüyor (kaydırılmadı)')
        pg.click('button.dh[data-g="1"]'); over(pg, 'Seviye 1 açık (turlar)'); shot(pg, 'seviye_turlar')
        if pg.locator('#lv1 .rnd').count() != 5 or pg.locator('#lv1 .rb').count() != 5 or pg.locator('#lv1 .rnd .ch').count() != 15: errs.append('Seviye 1: 5 tur × 3 kelime ve 5 "Yeniden" düğmesi yok')
        if pg.locator('#lv1 .lva button[data-act=lvt]').count() != 1 or pg.locator('#lv1 .lva button[data-act=lv]').count() != 1: errs.append('bitmiş seviyede "tekrar et" / "Baştan yap" yok')
        y0 = pg.evaluate("window.scrollY")
        pg.click('.rnd .ch[data-w="be"]'); pg.wait_for_selector('.card'); over(pg, 'kelime kartı (be)'); shot(pg, 'kart_detay')
        pg.click('details.ipa summary'); over(pg, 'IPA açık')
        pg.click('.bk .x')
        if abs(pg.evaluate("window.scrollY") - y0) > 2: errs.append('karttan dönünce Seviyeler ekranı kaldığı yerde değil (%s → %s)' % (y0, pg.evaluate("window.scrollY")))
        pg.click('button.dh[data-g="25"]'); over(pg, 'Seviye 25 (yakında) açık'); pg.click('button.dh[data-g="25"]')
        # biten tek turu yeniden yap
        lv0 = pg.evaluate("JSON.stringify(KB.S.lv)")
        pg.locator('#lv1 .rb[data-r="1"]').scroll_into_view_if_needed(); y0 = pg.evaluate("window.scrollY")
        pg.click('#lv1 .rb[data-r="1"]')
        if pg.evaluate("KB.L.items.length") != 10 or pg.evaluate("KB.L.items.every(it => it.r === 1 && !it.fin) && KB.L.items.slice(7).every(it => it.hat && it.t === 33)") is not True: errs.append('tur tekrarı 3 kart + 3 soru + eşleştirme + 3 yazarak hatırlama değil')
        if 'yeniden' not in text(pg) or 'Tur 2/5' not in text(pg): errs.append('tur tekrarında kart etiketi "Kelime 1/3 · Tur 2/5 · yeniden" değil: ' + text(pg)[:80])
        solve_lesson(pg, 'Seviye 1 Tur 2 yeniden', 3)
        t = text(pg); over(pg, 'tur tekrarı sonu'); shot(pg, 'tur_tekrari_sonu')
        if 'Tur 2 yeniden yapıldı' not in t or 'Bu turu bir kez daha yap' not in t or 'Sonraki turu yeniden yap (Tur 3)' not in t: errs.append('tur tekrarı sonu ekranı beklenmedik: ' + t[:300])
        if pg.evaluate("JSON.stringify(KB.S.lv)") != lv0: errs.append('tur tekrarı seviye kaydını değiştirdi')
        pg.click('button[data-act=go][data-v=words]')
        if pg.evaluate("KB.view") != 'words' or abs(pg.evaluate("window.scrollY") - y0) > 2: errs.append('tur tekrarından Seviyeler ekranına (kaldığı yere) dönülmedi')
        # bitmiş seviyede "Baştan yap": yarıda bırakılır → Seviyeler'e döner, seviye bitmiş kalır
        pg.click('#lv1 .lva button[data-act=lv]')
        if pg.evaluate("KB.L.was && KB.L.items[0].r === 0") is not True: errs.append('"Baştan yap" 1. turdan başlamadı')
        solve_lesson(pg, 'Seviye 1 baştan (yarım)', 0, stop=9); pg.click('button.x[data-act=quit]')
        t = pg.evaluate("document.getElementById('toast').textContent")
        if 'bitmiş olarak duruyor' not in t or pg.evaluate("KB.view") != 'words' or pg.evaluate("JSON.stringify(KB.S.lv)") != lv0: errs.append('"Baştan yap" yarıda bırakılınca: mesaj / ekran / kayıt beklenmedik: ' + t)
        # sıradaki seviye: Başla → 1 tur → bırak → "Baştan başla" + "Yeniden"; baştan başlayıp bırakınca biten tur azalmaz
        pg.click('#lv%s .lva button[data-act=lv]' % cur); solve_lesson(pg, 'sıradaki seviye 1 tur', 0, stop=11); pg.click('button.x[data-act=quit]')
        if pg.evaluate("KB.S.lv['%s'].r" % cur) != 1 or pg.evaluate("KB.view") != 'words': errs.append('sıradaki seviyede 1 tur bitmedi ya da Seviyeler\'e dönülmedi')
        over(pg, 'Seviyeler (yarım seviye)'); shot(pg, 'seviyeler_yarim', False)
        if pg.locator('#lv%s .rb' % cur).count() != 1 or pg.locator('#lv%s .lva button[data-act=lvb]' % cur).count() != 1 or 'Devam et (Tur 2)' not in text(pg): errs.append('yarım seviyede "Yeniden" (1 tur), "Devam et (Tur 2)" ve "Baştan başla" yok')
        pg.click('#lv%s .lva button[data-act=lvb]' % cur)
        if pg.evaluate("KB.L.items[0].r === 0 && KB.L.r0 === 1 && KB.L.newN === 12") is not True: errs.append('"Baştan başla" 1. turdan başlamadı')
        solve_lesson(pg, 'sıradaki seviye baştan (yarım)', 0, stop=4); pg.click('button.x[data-act=quit]')
        if pg.evaluate("KB.S.lv['%s'].r" % cur) != 1: errs.append('"Baştan başla" yarıda bırakılınca biten tur sayısı değişti')
        pg.click('#lv1 .lva button[data-act=lvt]'); solve_lesson(pg, 'Seviyeler → Seviye 1 tekrarı')
        if 'Seviyeler' not in text(pg): errs.append('seviye tekrarı sonunda "Seviyeler" düğmesi yok')
        pg.click('button[data-act=go][data-v=home]')
        if '· Tur 2 / 5' not in pg.inner_text('button.main') or 'Devam et' not in pg.inner_text('button.main'): errs.append('ana ekranda yarım seviye "Devam et · Tur 2 / 5" görünmüyor: ' + pg.inner_text('button.main'))
        # yalnız günlük tekrar → günlük hedef (seviye yapmadan)
        set_day(pg, 16); t = text(pg); over(pg, 'ana ekran (tekrar önde)'); shot(pg, 'ana_ekran_tekrar_onde')
        if 'Önce tekrar: eski kelimeler unutulmadan sorulur' not in t or 'Bitince Seviye' not in t: errs.append('16. gün: "Önce tekrar … Bitince Seviye … açılır" notu yok: ' + t[:400])
        if pg.locator('button.main').count() != 1 or pg.locator('button.main.revbtn').count() != 1 or pg.locator('button.main[data-act=lv]').count(): errs.append('16. gün: tek büyük düğme günlük tekrar olmalı, seviye düğmesi olmamalı')
        if pg.evaluate("(() => { const a = document.querySelector('button.main'), m = document.querySelector('.menu'); return a && m && a.getBoundingClientRect().top < m.getBoundingClientRect().top && a.getBoundingClientRect().bottom < 700; })()") is not True: errs.append('büyük düğme menünün üstünde / ilk ekranda değil')
        pg.click('button.revbtn[data-act=start]'); solve_lesson(pg, 'gün 17 tekrar', 9)
        if 'Bugünün hedefi tamam' not in text(pg): errs.append('günlük tekrar bitince "Bugünün hedefi tamam" yazmadı: ' + text(pg)[:300])
        pg.click('button[data-act=go][data-v=home]')
        if 'Bugünün hedefi tamam' not in text(pg) or pg.evaluate("KB.M.goalDone()") is not True: errs.append('yalnız günlük tekrarla günlük hedef tamamlanmadı')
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
        # günlük hatırlatma: ana ekranda öneri → Araçlar'daki bölüm → saat seçimi → takvim bağlantıları → kuruldu
        if pg.locator('.remc').count() != 1: errs.append('ana ekranda "Her gün hatırlatma ister misin?" önerisi yok')
        over(pg, 'ana ekran (hatırlatma önerisi)'); shot(pg, 'ana_ekran_hatirlatma')
        pg.click('button[data-act=remlater]')
        if pg.locator('.remc').count() or pg.evaluate("KB.S.cfg.remNo") is None: errs.append('"Şimdi değil" öneriyi kapatmadı')
        pg.evaluate("KB.S.cfg.remNo = KB.M.today() - 3; localStorage.setItem('kelime-bavulu-v1', JSON.stringify(KB.S))"); pg.reload(); pg.wait_for_selector('.counter')
        if pg.locator('.remc').count() != 1: errs.append('3 gün sonra hatırlatma önerisi yeniden çıkmadı')
        pg.click('button[data-act=remgo]')
        if pg.evaluate("KB.view") != 'tools' or pg.locator('#rem select#remh').count() != 1: errs.append('"Hatırlatma kur" Araçlar\'daki bölümü açmadı')
        if pg.evaluate("document.getElementById('rem').getBoundingClientRect().top") > 400: errs.append('hatırlatma bölümü ekrana kaydırılmadı')
        over(pg, 'Araçlar (hatırlatma)'); shot(pg, 'hatirlatma', False)
        pg.select_option('#remh', '21')
        hr = pg.evaluate("[...document.querySelectorAll('#rem a[data-act=remset]')].map(a => a.getAttribute('href'))")
        g = [h for h in hr if 'calendar.google.com' in h]; f = [h for h in hr if h.endswith('.ics')]
        if len(g) != 1 or 'T210000%2F' not in g[0].replace('/', '%2F') or 'FREQ%3DDAILY' not in g[0] or 'Kelime%20Bavulu' not in g[0]: errs.append('Google Takvim bağlantısı beklenmedik: %s' % g)
        if f:      # hazır takvim dosyası (yalnız https sitede gösterilir)
            if f != ['h/21.ics']: errs.append('takvim dosyası bağlantısı beklenmedik: %s' % f)
        ics = pg.evaluate("fetch('h/21.ics').then(r => r.text())")
        if 'DTSTART:' not in ics or 'T210000' not in ics or 'RRULE:FREQ=DAILY' not in ics or 'BEGIN:VALARM' not in ics or '\r\n' not in ics: errs.append('h/21.ics içeriği beklenmedik')
        pg.evaluate("(() => { const a = document.querySelector('#rem a[data-act=remset]'); a.addEventListener('click', e => e.preventDefault(), {once: true}); a.click(); })()")
        pg.wait_for_timeout(1000)
        if pg.evaluate("KB.S.cfg.rem && KB.S.cfg.rem.h") != 21 or 'Hatırlatma kuruldu' not in text(pg) or '21:00' not in text(pg): errs.append('hatırlatma kuruldu sayılmadı: ' + text(pg)[:200])
        over(pg, 'Araçlar (hatırlatma kuruldu)')
        pg.click('button[data-act=go][data-v=home]')
        if pg.locator('.remc').count(): errs.append('hatırlatma kurulduktan sonra ana ekranda öneri duruyor')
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
        print('%d px: günler %s · yedek kodu %d karakter' % (w, st, len(code)))
    print('görülen soru türleri:', sorted(str(k) for k in seen_types))
    need = {'card', 1, 2, 3, 33, 4, 5, 6, 7, 8, 'hatirla', 'esles_yanlis', 'ezber_giris', 'ezber'}
    miss = [x for x in need if x not in seen_types]
    if miss: errs.append('çıkmayan soru türü: %s' % miss)
    print('süre %ds' % (time.time() - t0))
    print('\n'.join(errs[:40]) if errs else 'HATA YOK')
    if shots: print('ekran görüntüleri:', OUT)
    sys.exit(1 if errs else 0)
