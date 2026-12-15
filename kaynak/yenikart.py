#!/usr/bin/env python3
"""Yeni günlerin kelimelerini telefon ekranında denetler (Playwright; 11 Aralık 2026, Gün 7–8 sohbeti).
uitest.py ilk 15 günün derslerini çözer ama ancak ~70 kelimeye kadar ilerler; yeni eklenen kelimelerin kartları ve boşluk soruları
orada ekrana hiç gelmez. Bu araç: önceki bütün kelimeler bilinen bir telefon kurar, sonra
  1. sıradaki seviyeyi başlatır ve yeni seviyelerin hepsini ekranda baştan sona çözer (12 Aralık 2026'dan beri seviye düzeni): kartlar
     tanıtım sırasıyla geliyor mu; kart, ses / okunuş sorusu ve yeni kelimelerin gerçek Türkçeleriyle eşleştirme ekranlarında taşma var mı;
  2. her yeni kelimenin Seviyeler ekranındaki (eski Kelimelerim) kartını açar (taşma);
  3. her yeni kelimenin her kalıbında boşluk sorusu için en az iki geçerli yanlış seçenek kalıyor mu (motor), sonra her yeni kelimeye
     ekranda bir boşluk sorusu sorar (3 seçenek mi, doğru cevap doğru sayılıyor mu, taşma).
Hepsi 390 ve 360 px'te. Ekran görüntüleri: /home/claude/work/shots/yeni_*.png
Kullanım: python3 kaynak/yenikart.py <ilk sıra> <son sıra> [kart görüntüsü alınacak kelimeler…]   ör. 91 120 three use than too"""
import sys, os, json, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = '/home/claude/work/shots'; os.makedirs(OUT, exist_ok=True)
LO, HI = int(sys.argv[1]), int(sys.argv[2]); PICK = sys.argv[3:]
PORT = 8797
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.ThreadingTCPServer(('127.0.0.1', PORT), functools.partial(H, directory=ROOT)); srv.daemon_threads = True
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = 'http://127.0.0.1:%d/index.html' % PORT
OVER = """() => { const w = window.innerWidth, out = []; const sw = document.documentElement.scrollWidth; if (sw > w + 1) out.push('sayfa genişliği ' + sw);
  document.querySelectorAll('#app *').forEach(e => { const r = e.getBoundingClientRect(); if (r.width && r.height && (r.right > w + 1 || r.left < -1)) out.push(e.tagName.toLowerCase() + '.' + String(e.className).split(' ')[0] + ' sağ ' + Math.round(r.right)); });
  return out.slice(0, 4); }"""
errs = []; shots = []

def run(width):
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c = b.new_context(viewport={'width': width, 'height': 780}, device_scale_factor=2, is_mobile=True, has_touch=True)
        c.add_init_script("try { localStorage.setItem('kelime-bavulu-v1-intro', '1'); } catch (e) {}")      # ilk açılış tanıtımı atlanır
        pg = c.new_page()
        pg.on('pageerror', lambda e: errs.append('%d px sayfa hatası: %s' % (width, e)))
        bad_audio = []
        pg.on('response', lambda r: bad_audio.append(r.url) if '/a/' in r.url and r.status >= 400 else None)
        def over(where):
            o = pg.evaluate(OVER)
            if o: errs.append('TAŞMA %d px, %s: %s' % (width, where, '; '.join(o)))
        def shot(name):
            path = '%s/yeni_%s_%d.png' % (OUT, name, width); pg.screenshot(path=path, full_page=True); shots.append(path)
        pg.goto(URL); pg.wait_for_selector('.counter'); pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_selector('.counter')
        new = pg.evaluate("([lo, hi]) => KB.D.W.filter(x => !x.bs && x.s >= lo && x.s <= hi).map(x => x.w)", [LO, HI])
        if len(new) != HI - LO + 1: errs.append('%d px: %d–%d arası %d kelime bekleniyordu, derlemede %d var' % (width, LO, HI, HI - LO + 1, len(new)))
        # önceki bütün kelimeler bilinsin (kutu 2, 5 gün sonra sorulacak), önceki seviyeler bitmiş olsun
        pg.evaluate("""(lo) => { const T = KB.M.today(); KB.D.W.filter(x => !x.bs && x.s < lo).forEach(x => { KB.M.introduce(x); const s = KB.S.w[x.w];
            s.b = 2; s.d = [T - 2, T - 1]; s.due = T + 5; s.in = T - 3; });
            KB.M.levels().forEach(l => { if (!l.bonus && l.avail && l.ws.every(x => x.s < lo)) KB.S.lv[l.key] = {r: l.R, d: T - 1}; });
            localStorage.setItem('kelime-bavulu-v1', JSON.stringify(KB.S)); }""", LO)
        pg.reload(); pg.wait_for_selector('.counter')
        # 1. yeni seviyeler ekranda baştan sona: kartlar tanıtım sırasıyla, sorular, eşleştirme
        cards = []; nq = {1: 0, 6: 0, 7: 0}
        while pg.locator('button.main[data-act=lv]').count() or pg.locator('button[data-act=lv]').count():
            if pg.locator('button.main[data-act=lv]').count(): pg.click('button.main[data-act=lv]')
            else: pg.click('button[data-act=lv]')
            while pg.evaluate("KB.view") == 'run':
                it = pg.evaluate("(() => { const it = KB.L.items[KB.L.k]; return {k: it.k, w: it.w ? it.w.w : ''}; })()")
                if it['k'] == 'info': over('ezber sınavı girişi'); pg.click('#nextb'); continue
                if it['k'] == 'card':
                    cards.append(it['w']); over('ders kartı ' + it['w'])
                    if len(cards) <= 2: shot('derskarti_' + it['w'])
                    pg.click('button[data-act=next]'); continue
                if it['k'] == 'm':
                    q = pg.evaluate("(() => { const q = KB.Q; return {L: q.L.map(x => x.w), R: q.R.map(x => x.w)}; })()")
                    over('eşleştirme ' + '/'.join(q['L']))
                    if nq[7] == 0: shot('eslestir_' + q['L'][0])
                    for i, w in enumerate(q['L']): pg.click('.mb.en[data-i="%d"]' % i); pg.click('.mb.tr[data-i="%d"]' % q['R'].index(w))
                    pg.wait_for_selector('.fb'); over('eşleştirme sonucu'); nq[7] += 1
                    if not pg.evaluate("KB.A.ok"): errs.append('%d px: doğru eşleştirme yanlış sayıldı: %s' % (width, q['L']))
                    pg.click('#nextb'); continue
                q = pg.evaluate("(() => { const q = KB.Q; return {t: q.t, ans: q.ans, w: q.w.w, tiles: q.tiles || null, target: q.target || ''}; })()")
                over('soru t=%d %s' % (q['t'], q['w'])); nq[q['t']] = nq.get(q['t'], 0) + 1
                if q['t'] == 6 and nq[6] == 1: shot('okunus_' + q['w'])
                if q['tiles']:      # turun sonundaki yazarak hatırlama: harflerden dizilir
                    used = set()
                    for ch in q['target']:
                        i = next(i for i, t in enumerate(q['tiles']) if t == ch and i not in used); used.add(i)
                        pg.click('.tiles .tile[data-i="%d"]' % i)
                    over('harf dizme ' + q['w'])
                    if nq[33] == 1 or q['w'] in PICK: shot('diz_' + q['w'])
                    pg.click('[data-act=chk]')
                else: pg.click('.opts .opt[data-i="%d"]' % q['ans'])
                pg.wait_for_selector('.fb')
                if not pg.evaluate("KB.A.ok"): errs.append('%d px: doğru cevap yanlış sayıldı: %s' % (width, q['w']))
                over('geri bildirim ' + q['w']); pg.click('#nextb')
            over('seviye sonu')
            if pg.locator('button[data-act=lv]').count() == 0: break
        if cards != new or nq[7] != len(new) // 3: errs.append('%d px: yeni seviyelerde kartlar / eşleştirmeler eksik ya da sırasız: %d kart, %d eşleştirme' % (width, len(cards), nq[7]))
        if nq[1] + nq[6] != len(new) or not nq[6]: errs.append('%d px: her yeni kelimeye bir telaffuz sorusu çıkmadı: %s' % (width, nq))
        if nq.get(33, 0) != len(new) or nq.get(3, 0) + nq.get(8, 0) != len(new): errs.append('%d px: her yeni kelimeye bir yazarak hatırlama ve bir ezber sınavı sorusu çıkmadı: %s' % (width, nq))
        pg.goto(URL); pg.wait_for_selector('.counter')
        # 2. Seviyeler ekranında her yeni kelimenin kartı
        for w in new:
            pg.click('button[data-v=words]'); pg.evaluate("""(w => { const d = document.querySelector('#lv' + KB.M.BY[w].g + ' .dh'); if (d && d.getAttribute('aria-expanded') !== 'true') d.click(); })""", w); pg.click('.chips .ch[data-w="%s"]' % w); pg.wait_for_selector('.card'); over('kelime kartı ' + w)
            if w in PICK: shot('kart_' + w)
            pg.click('.bk .x'); pg.click('.bk .x')
        # 3. boşluk soruları: motor + ekran (bütün kelimeler bilinirken)
        pg.evaluate("() => { const T = KB.M.today(); KB.D.W.filter(x => !x.bs).forEach(x => { KB.M.introduce(x); const s = KB.S.w[x.w]; s.b = Math.max(s.b, 2); s.due = T + 5; }); }")
        weak = pg.evaluate("""(ws) => { const out = []; ws.forEach(w => { const x = KB.M.BY[w]; x.k.filter(k => k.bl).forEach(k => {
            const alt = k.alt.filter((a, i) => k.altl[i] === x.w || (KB.M.BY[k.altl[i]] && KB.S.w[k.altl[i]]));
            if (alt.length < 2) out.push(k.e + ' → ' + alt.join(', ')); }); }); return out; }""", new)
        for x in weak: errs.append('%d px: boşluk sorusunda iki geçerli yanlış seçenek yok: %s' % (width, x))
        pg.evaluate("""(ws) => { const M = KB.M, T = M.today(); M.lesson = () => ({kind: 'yanlis', arg: null, T, items: ws.map(w => ({k: 'q', w: M.BY[w], ph: 'pr', t: 4})),
            k: 0, ok: 0, bad: 0, xp: 0, newN: 0, revN: 0, memo0: 0, done: false}); KB.start('yanlis'); }""", new)
        n4 = 0
        while pg.evaluate("KB.view") == 'run':
            q = pg.evaluate("(() => { const q = KB.Q; return {t: q.t, w: q.w.w, n: q.opts ? q.opts.length : 0, ans: q.ans, e: q.k ? q.k.e : ''}; })()")
            if q['t'] != 4 or q['n'] != 3: errs.append('%d px: %s için boşluk sorusu çıkmadı (tür %s, %d seçenek)' % (width, q['w'], q['t'], q['n']))
            over('boşluk sorusu ' + q['e'])
            if q['w'] in PICK[:2]: shot('bosluk_' + q['w'])
            pg.click('.opts .opt[data-i="%d"]' % q['ans']); pg.wait_for_selector('.fb')
            if not pg.evaluate("KB.A.ok"): errs.append('%d px: doğru cevap yanlış sayıldı: %s' % (width, q['e']))
            over('geri bildirim ' + q['e']); n4 += 1
            pg.click('#nextb')
        if bad_audio: errs.append('%d px: bulunamayan ses: %s' % (width, sorted(set(bad_audio))[:5]))
        b.close()
        return len(new), cards, n4

if __name__ == '__main__':
    for w in (390, 360):
        n, cards, n4 = run(w)
        print('%d px: %d yeni kelime · seviyelerde ekranda %d kart (ilk 4: %s) · ekranda çözülen boşluk sorusu %d' % (w, n, len(cards), cards[:4], n4))
    print('\n'.join(errs[:40]) if errs else 'HATA YOK')
    print('ekran görüntüleri:', ' '.join(os.path.basename(s) for s in shots))
    sys.exit(1 if errs else 0)
