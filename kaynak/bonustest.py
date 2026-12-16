#!/usr/bin/env python3
"""Bonus bölümleri telefon ekranında baştan sona dener (Playwright; 15 Aralık 2026, bonus bölümler eklenirken yazıldı).
Hiçbir ana seviyeye başlamamış, yeni bir telefonda (en zor durum: yanlış seçenekler yalnız bonus kelimelerden gelebilir):
  1. ana ekrandaki "Bonus bölümler" düğmesi Seviyeler ekranının bonus bölümüne götürüyor mu; üç bölümün kelimeleri ve kartları açılıyor mu;
  2. her bölüm (şimdi 8 bölüm, 90 kelime) ekranda baştan sona çözülür: kartlar bonus.json sırasıyla mı, turlar (11 → 3+3+3+2, 7 → 3+4, 12 → 3+3+3+3), ses / okunuş
     sorusu, eşleştirme, hatırlama; bitiş ekranı ("sıradaki seviyeye geç" yazmamalı, "Bonus bölümlere dön" olmalı);
  3. bonus kelimeler 450 sayacına ve seviye sayısına karışmıyor mu; ana ekran satırı "biten 8 / 8" diyor mu;
  4. her bonus kelimenin her kalıbında, YALNIZ bonus kelimeler bilinirken, boşluk sorusu için en az iki geçerli yanlış seçenek kalıyor mu;
     her bonus kelimeye ekranda bir boşluk sorusu (3 seçenek, doğru cevap doğru sayılıyor);
  5. bir bölümün seviye tekrarı ve 30 bonus kelimenin günlük tekrarı ekranda çözülür (bütün soru türleri, harf dizme dahil);
  6. hiçbir adımda taşma, sayfa hatası ya da bulunamayan ses yok.
Hepsi 390 ve 360 px'te. Ekran görüntüleri: /home/claude/work/shots/bonus_*.png      Kullanım: python3 kaynak/bonustest.py"""
import sys, os, json, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = '/home/claude/work/shots'; os.makedirs(OUT, exist_ok=True)
PORT = 8796
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.ThreadingTCPServer(('127.0.0.1', PORT), functools.partial(H, directory=ROOT)); srv.daemon_threads = True
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = 'http://127.0.0.1:%d/index.html' % PORT
OVER = """() => { const w = window.innerWidth, out = []; const sw = document.documentElement.scrollWidth; if (sw > w + 1) out.push('sayfa genişliği ' + sw);
  document.querySelectorAll('#app *').forEach(e => { const r = e.getBoundingClientRect(); if (r.width && r.height && (r.right > w + 1 || r.left < -1)) out.push(e.tagName.toLowerCase() + '.' + String(e.className).split(' ')[0] + ' sağ ' + Math.round(r.right)); });
  return out.slice(0, 4); }"""
errs = []; shots = []; info = []

def run(width):
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        c = b.new_context(viewport={'width': width, 'height': 780}, device_scale_factor=2, is_mobile=True, has_touch=True)
        c.add_init_script("try { localStorage.setItem('kelime-bavulu-v1-intro', '1'); } catch (e) {}")      # ilk açılış tanıtımı atlanır
        pg = c.new_page()
        pg.on('pageerror', lambda e: errs.append('%d px sayfa hatası: %s' % (width, e)))
        bad_audio = []
        pg.on('response', lambda r: bad_audio.append(r.url) if '/a/' in r.url and r.status >= 400 else None)
        E = lambda m: errs.append('%d px: %s' % (width, m))
        def over(where):
            o = pg.evaluate(OVER)
            if o: errs.append('TAŞMA %d px, %s: %s' % (width, where, '; '.join(o)))
        def shot(name):
            path = '%s/bonus_%s_%d.png' % (OUT, name, width); pg.screenshot(path=path, full_page=True); shots.append(path)
        def text(): return pg.evaluate("document.querySelector('#app').innerText")
        def solve(tag, snap=None):
            """Açık dersi ekrandan çözer: kartların sırası ve soru türlerinin sayısı döner."""
            cards, kinds = [], {}
            while pg.evaluate("KB.view") == 'run':
                it = pg.evaluate("(() => { const it = KB.L.items[KB.L.k]; return {k: it.k, w: it.w ? it.w.w : ''}; })()")
                if it['k'] == 'info':
                    kinds['info'] = kinds.get('info', 0) + 1; over('%s ezber sınavı girişi' % tag)
                    if 'bölümün' not in text(): E('%s: bonus bölümde ezber sınavı girişi "bu bölümün" demiyor' % tag)
                    if snap: shot('ezber_giris_' + tag)
                    pg.click('#nextb'); continue
                if it['k'] == 'card':
                    cards.append(it['w']); over('%s kartı %s' % (tag, it['w']))
                    if snap and it['w'] in snap: shot('kart_' + it['w'])
                    pg.click('button[data-act=next]'); continue
                if it['k'] == 'm':
                    q = pg.evaluate("(() => { const q = KB.Q; return {L: q.L.map(x => x.w), R: q.R.map(x => x.w)}; })()")
                    over('%s eşleştirme %s' % (tag, '/'.join(q['L']))); kinds['m'] = kinds.get('m', 0) + 1
                    if snap and kinds['m'] == 1: shot('eslestir_' + tag)
                    for i, w in enumerate(q['L']): pg.click('.mb.en[data-i="%d"]' % i); pg.click('.mb.tr[data-i="%d"]' % q['R'].index(w))
                    pg.wait_for_selector('.fb')
                    if not pg.evaluate("KB.A.ok"): E('%s: doğru eşleştirme yanlış sayıldı: %s' % (tag, q['L']))
                    over('%s eşleştirme sonucu' % tag); pg.click('#nextb'); continue
                q = pg.evaluate("""(() => { const q = KB.Q; return {t: q.t, ans: q.ans, w: q.w.w, n: q.opts ? q.opts.length : 0, tiles: q.tiles || null, target: q.target || '',
                    opts: q.opts ? q.opts.map(o => o.x) : []}; })()""")
                kinds[q['t']] = kinds.get(q['t'], 0) + 1; over('%s soru tür %s %s' % (tag, q['t'], q['w']))
                if snap and kinds[q['t']] == 1: shot('soru_%s_tur%s' % (tag, q['t']))
                if q['opts'] and len(set(q['opts'])) != len(q['opts']): E('%s: aynı seçenek iki kez (%s): %s' % (tag, q['w'], q['opts']))
                if q['tiles']:
                    used = set()
                    for ch in q['target']:
                        i = next(i for i, t in enumerate(q['tiles']) if t == ch and i not in used); used.add(i)
                        pg.click('.tiles .tile[data-i="%d"]' % i)
                    over('%s harf dizme %s' % (tag, q['w'])); pg.click('[data-act=chk]')
                else: pg.click('.opts .opt[data-i="%d"]' % q['ans'])
                pg.wait_for_selector('.fb')
                if not pg.evaluate("KB.A.ok"): E('%s: doğru cevap yanlış sayıldı: %s (tür %s)' % (tag, q['w'], q['t']))
                over('%s geri bildirim %s' % (tag, q['w'])); pg.click('#nextb')
            return cards, kinds

        pg.goto(URL); pg.wait_for_selector('.counter'); pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_selector('.counter')
        secs = pg.evaluate("KB.D.B.map(b => ({id: b.id, ad: b.ad, n: b.n, ws: KB.D.W.filter(x => x.bs === b.id).map(x => x.w)}))")
        NB = sum(s['n'] for s in secs); NS = len(secs)      # bonus kelime ve bölüm sayısı (15 Aralık 2026 akşamı: 8 bölüm, 90 kelime)
        if [len(s['ws']) for s in secs] != [s['n'] for s in secs] or NB != len(json.load(open(ROOT + '/veri/bonus.json'))): E('bonus kelime sayıları tutmuyor: %s' % [(s['id'], len(s['ws']), s['n']) for s in secs])
        # 1. ana ekran → bonus bölümler
        over('ana ekran'); shot('ana_ekran')
        if pg.locator('button.bonusbar').count() != 1: E('ana ekranda Bonus bölümler düğmesi yok')
        if 'yakında eklenecek' in text(): E('ana ekranda hâlâ "yakında eklenecek" yazıyor')
        pg.click('button.bonusbar'); pg.wait_for_selector('#bonus'); pg.wait_for_timeout(150)
        top = pg.evaluate("document.getElementById('bonus').getBoundingClientRect().top")
        if not -5 <= top <= 400: E('Bonus bölümler düğmesi bonus bölümüne kaydırmadı (üstten %d px)' % top)
        over('Seviyeler, bonus bölümü'); shot('seviyeler_bonus')
        if pg.locator('#bonus .lk').count(): E('bonus bölümde hâlâ "yakında" yazan satır var')
        if pg.locator('#bonus .chips .ch').count() != NB: E('bonus bölümde %d kelime görünmüyor: %d' % (NB, pg.locator('#bonus .chips .ch').count()))
        for w in (secs[0]['ws'][2], secs[1]['ws'][2], secs[2]['ws'][4]):      # thirteen, Wednesday, May
            pg.click('#bonus .chips .ch[data-w="%s"]' % w); pg.wait_for_selector('.card'); over('kart ' + w); shot('kart_baslamadan_' + w)
            if 'Bonus bölümünü başlatınca' not in text(): E('başlanmamış bonus kelimenin kartında açıklama yok: ' + w)
            pg.click('.bk .x'); pg.wait_for_selector('#bonus')
        # 2. her bölüm ekranda baştan sona
        want_r = {11: 4, 7: 2, 12: 4}
        for s in secs:
            pg.goto(URL); pg.wait_for_selector('.counter'); pg.click('button.bonusbar'); pg.wait_for_selector('#bonus')
            pg.click('#bonus button[data-act=lv][data-k="b:%s"]' % s['id'])
            R = pg.evaluate("KB.L.R")
            if R != want_r[s['n']]: E('%s: tur sayısı %s, beklenen %s' % (s['ad'], R, want_r[s['n']]))
            cards, kinds = solve(s['id'], snap=(s['ws'][0], s['ws'][-1]))
            if cards != s['ws']: E('%s: kartlar bonus.json sırasıyla gelmedi: %s' % (s['ad'], cards))
            if kinds.get(1, 0) + kinds.get(6, 0) != s['n'] or kinds.get(33, 0) != s['n'] or kinds.get(3, 0) + kinds.get(8, 0) != s['n'] or kinds.get('m', 0) != R or kinds.get('info', 0) != 1: E('%s: soru sayıları beklenenden farklı (telaffuz, yazarak hatırlama, ezber sınavı birer kez): %s' % (s['ad'], kinds))
            t = text(); over('%s bitiş ekranı' % s['ad']); shot('bitis_' + s['id'])
            if (s['ad'] + ' bitti!') not in t: E('%s: bitiş başlığı yok' % s['ad'])
            if 'ıradaki seviyeye geç' in t: E('%s: bitiş ekranında "sıradaki seviyeye geç" yazıyor' % s['ad'])
            if pg.locator('button[data-act=go][data-b="1"]').count() != 1: E('%s: "Bonus bölümlere dön" düğmesi yok' % s['ad'])
            pg.click('button[data-act=go][data-b="1"]'); pg.wait_for_selector('#bonus')
            row = pg.evaluate("(k => { const b = document.querySelector('#bonus button[data-act=lvt][data-k=\"' + k + '\"]'); return b ? b.closest('.exr').innerText : ''; })", 'b:' + s['id'])
            if '✓ bitti' not in row: E('%s: Seviyeler ekranında "bitti" görünmüyor: %r' % (s['ad'], row))
            info.append('%d px %s: %d kart, %d tur, soru türleri %s' % (width, s['ad'], len(cards), R, kinds))
        # 3. sayaçlar
        pg.goto(URL); pg.wait_for_selector('.counter')
        c0 = pg.evaluate("(() => { const c = KB.M.counts(); return {intro: c.intro, mem: c.mem, lv: KB.M.levels().filter(l => !l.bonus && l.done).length, cur: KB.M.current().key, bi: Object.values(c.bonus).reduce((a, b) => a + b.intro, 0)}; })()")
        if c0 != {'intro': 0, 'mem': 0, 'lv': 0, 'cur': '1', 'bi': NB}: E('bonus kelimeler ana sayaçlara karıştı ya da eksik tanıtıldı: %s' % c0)
        t = text(); over('ana ekran, bonus bitmiş'); shot('ana_ekran_bonus_bitti')
        if 'biten %d / %d' % (NS, NS) not in t: E('ana ekran satırında "biten %d / %d" yok' % (NS, NS))
        if 'Biten seviye: 0 / 36' not in t.replace('\n', ' '): E('ana ekranda seviye sayısı değişmiş')
        # 4. boşluk soruları: yalnız bonus kelimeler bilinirken
        allb = [w for s in secs for w in s['ws']]
        weak = pg.evaluate("""(ws) => { const out = []; ws.forEach(w => { const x = KB.M.BY[w]; x.k.filter(k => k.bl).forEach(k => {
            const alt = k.alt.filter((a, i) => k.altl[i] === x.w || (KB.M.BY[k.altl[i]] && KB.S.w[k.altl[i]]));
            if (alt.length < 2) out.push(k.e + ' → ' + alt.join(', ')); }); }); return out; }""", allb)
        for x in weak: E('boşluk sorusunda iki geçerli yanlış seçenek yok (yalnız bonus bilinirken): %s' % x)
        pg.evaluate("""(ws) => { const M = KB.M, T = M.today(); M.lesson = () => ({kind: 'yanlis', arg: null, T, items: ws.map(w => ({k: 'q', w: M.BY[w], ph: 'pr', t: 4})),
            k: 0, ok: 0, bad: 0, xp: 0, newN: 0, revN: 0, memo0: 0, done: false}); KB.start('yanlis'); }""", allb)
        n4 = 0
        while pg.evaluate("KB.view") == 'run':
            q = pg.evaluate("(() => { const q = KB.Q; return {t: q.t, w: q.w.w, n: q.opts ? q.opts.length : 0, ans: q.ans, e: q.k ? q.k.e : '', bl: q.k ? q.k.bl : '', opts: q.opts ? q.opts.map(o => o.x) : []}; })()")
            if q['t'] != 4 or q['n'] != 3: E('%s için boşluk sorusu çıkmadı (tür %s, %d seçenek)' % (q['w'], q['t'], q['n']))
            elif q['opts'][q['ans']] != q['bl']: E('boşluk sorusunda doğru cevap boşluktaki kelime değil: %s' % q['e'])
            over('boşluk sorusu ' + q['e'])
            if n4 in (2, 13, 22, 40, 61, 80): shot('bosluk_' + q['w'])
            pg.click('.opts .opt[data-i="%d"]' % q['ans']); pg.wait_for_selector('.fb')
            if not pg.evaluate("KB.A.ok"): E('doğru cevap yanlış sayıldı: %s' % q['e'])
            over('geri bildirim ' + q['e']); n4 += 1; pg.click('#nextb')
        if n4 != NB: E('%d boşluk sorusu bekleniyordu, %d çıktı' % (NB, n4))
        # 4b. öteki soru türleri her bonus kelimeyle (uzun kelimelerde harf dizme taşmasın: Wednesday, September, seventeen)
        for t in (33, 5, 8, 2, 3, 6, 1):
            pg.evaluate("""([ws, t]) => { const M = KB.M, T = M.today(); M.lesson = () => ({kind: 'yanlis', arg: null, T, items: ws.map(w => ({k: 'q', w: M.BY[w], ph: 'pr', t})),
                k: 0, ok: 0, bad: 0, xp: 0, newN: 0, revN: 0, memo0: 0, done: false}); KB.start('yanlis'); }""", [allb, t])
            cards, kinds = solve('tür %d' % t, snap=() if t != 33 else None)
            if kinds.get(t, 0) != NB: E('tür %d: %d soru bekleniyordu: %s' % (t, NB, kinds))
        pg.evaluate("""() => { const M = KB.M, T = M.today(); M.lesson = () => ({kind: 'yanlis', arg: null, T, items: ['Wednesday', 'September', 'seventeen'].map(w => ({k: 'q', w: M.BY[w], ph: 'pr', t: 33})),
            k: 0, ok: 0, bad: 0, xp: 0, newN: 0, revN: 0, memo0: 0, done: false}); KB.start('yanlis'); }""")
        shot('harf_dizme_Wednesday'); solve('harf dizme')
        pg.evaluate("""() => { const M = KB.M, T = M.today(); M.lesson = () => ({kind: 'yanlis', arg: null, T, items: ['reservation', 'appointment', 'restaurant'].map(w => ({k: 'q', w: M.BY[w], ph: 'pr', t: 33})),
            k: 0, ok: 0, bad: 0, xp: 0, newN: 0, revN: 0, memo0: 0, done: false}); KB.start('yanlis'); }""")
        shot('harf_dizme_reservation'); solve('harf dizme 2')
        info.append('%d px: %d bonus kelimenin her biri 7 soru türünde ekranda çözüldü' % (width, NB))
        # 5. seviye tekrarı (Aylar) ve günlük tekrar (30 bonus kelime)
        pg.goto(URL); pg.wait_for_selector('.counter'); pg.click('button.bonusbar'); pg.wait_for_selector('#bonus')
        pg.click('#bonus button[data-act=lvt][data-k="b:aylar"]'); cards, kinds = solve('aylar-tekrar')
        if sum(v for k, v in kinds.items() if k != 'm') != 12: E('Aylar tekrarında 12 soru bekleniyordu: %s' % kinds)
        over('tekrar bitişi'); info.append('%d px Aylar tekrarı: soru türleri %s' % (width, kinds))
        pg.evaluate("""() => { const T = KB.M.today(); KB.D.W.filter(x => x.bs).forEach(x => { const s = KB.S.w[x.w]; s.b = Math.max(1, s.b); s.due = T; });
            localStorage.setItem('kelime-bavulu-v1', JSON.stringify(KB.S)); }""")
        pg.goto(URL); pg.wait_for_selector('.counter')
        if pg.locator('button[data-act=start][data-k=gun]').count() != 1: E('bonus kelimeler günlük tekrara girmedi')
        else:
            pg.click('button[data-act=start][data-k=gun]'); n = pg.evaluate("KB.L.items.length"); cards, kinds = solve('gunluk', snap=())
            if n < NB: E('günlük tekrarda %d kelime bekleniyordu: %d' % (NB, n))
            over('günlük tekrar bitişi'); info.append('%d px günlük tekrar (%d bonus kelime): %d adım, soru türleri %s' % (width, NB, n, kinds))
        if bad_audio: E('bulunamayan ses: %s' % sorted(set(bad_audio))[:5])
        b.close()

if __name__ == '__main__':
    for w in (390, 360): run(w)
    print('\n'.join(info))
    print('\n'.join(errs[:40]) if errs else 'HATA YOK')
    print('ekran görüntüleri:', ' '.join(os.path.basename(s) for s in shots))
    sys.exit(1 if errs else 0)
