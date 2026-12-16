#!/usr/bin/env python3
"""Ezber odaklı düzenin ekrandan denemesi (Playwright, gerçek tıklamalar; 15 Aralık 2026).
Mehmet'in istediği dört ezber kuralı ile iki kolaylık ekranda, tıklayarak denenir:
  A. İlk açılış tanıtımı: hiç ilerlemesi olmayan kişiye üç kısa ekran (İleri, İleri, Başla); "Geç" ile atlanır; bir daha çıkmaz;
     ilerlemesi olan kişiye hiç çıkmaz. 390 ve 360 px'te taşma.
  B. Tek büyük düğme + menü: yeni kullanıcıda "Başla", yarım seviyede "Devam et", turlar bitince "son adım: ezber sınavı".
  C. Yanlış kelime peşini bırakmaz: telaffuz sorusunda bilerek yanlış → kelime turun sonunda aynı türle, doğru yapılınca bir de
     harflerden dizerek gelir; eşleştirme yanlışı da öyle; yeniden sormada yine yanlış yapılırsa sayaç baştan başlar.
  D. Her turda yazarak hatırlama: turun son üç sorusu harflerden dizme (seçenek yok).
  E. Hepsi doğru olmadan bitmez: 5 tur bitince seviye BİTMEZ, ezber sınavı gelir; sınav yarıda bırakılınca seviye "son adım: ezber
     sınavı" diye durur, sonraki seviye kilitli kalır, ders yalnız sınavdan sürer; sınavdaki yanlış iki kez doğru yapılınca seviye biter.
  F. Önce tekrar, sonra yeni: ertesi gün ana düğme yalnız günlük tekrardır; Seviyeler'den yeni seviyeye ya da bonus bölüme basınca
     günlük tekrar açılır; biten seviyeyi / turu yeniden yapmak engellenmez; tekrar bitince seviye açılır.
  G. Hepsi bitmiş telefon: 36 seviye, 540 kelime, 11 sınav (sonuncusu 501–540) + büyük sınav; ana düğme karışık tekrar.
  H. (16 Aralık 2026) Günlük tekrar akıldan çağırmaya dayanır: ertesi günün tekrarında yalnız harflerden dizme ve "dinle, Türkçesini
     seç" soruları; harflerden dizmede "Hatırlamadım, cevabı göster" düğmesi (yanlış sayar, doğrusunu gösterir, kelime yeniden gelir);
     yeni kelime kartında "yüksek sesle söyle" ipucu.
Kullanım: python3 kaynak/ezbertest.py [--shots]   (önce python3 kaynak/build.py)"""
import sys, os, json, threading, http.server, socketserver, functools
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = '/home/claude/work/shots'; os.makedirs(OUT, exist_ok=True)
SHOTS = '--shots' in sys.argv
PORT = 8793
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
socketserver.TCPServer.allow_reuse_address = True
srv = socketserver.ThreadingTCPServer(('127.0.0.1', PORT), functools.partial(H, directory=ROOT)); srv.daemon_threads = True
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = 'http://127.0.0.1:%d/index.html' % PORT
CLOCK = """(() => { const off = +(localStorage.getItem('kbt-off') || 0); const n = Date.now.bind(Date); Date.now = () => n() + off; })();"""
NOINTRO = "try { localStorage.setItem('kelime-bavulu-v1-intro', '1'); } catch (e) {}"
OVER = """() => { const w = window.innerWidth, out = []; const sw = document.documentElement.scrollWidth; if (sw > w + 1) out.push('sayfa genişliği ' + sw);
  document.querySelectorAll('#app *').forEach(e => { const r = e.getBoundingClientRect(); if (r.width && r.height && (r.right > w + 1 || r.left < -1)) out.push(e.tagName.toLowerCase() + '.' + String(e.className).split(' ')[0] + ' sağ ' + Math.round(r.right)); });
  return out.slice(0, 4); }"""
errs = []; notes = []; shots = []

def run(width, full):
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        E = lambda m: errs.append('%d px: %s' % (width, m))
        def ctx(intro):
            c = b.new_context(viewport={'width': width, 'height': 780}, device_scale_factor=2, is_mobile=True, has_touch=True)
            c.add_init_script(CLOCK)
            if not intro: c.add_init_script(NOINTRO)
            pg = c.new_page()
            pg.on('pageerror', lambda e: E('sayfa hatası: %s' % e))
            pg.on('console', lambda m: E('konsol: %s' % m.text) if m.type == 'error' else None)
            return c, pg
        def over(pg, where):
            o = pg.evaluate(OVER)
            if o: errs.append('TAŞMA %d px, %s: %s' % (width, where, '; '.join(o)))
        def shot(pg, name, fullpage=True):
            if not SHOTS: return
            path = '%s/ezber_%s_%d.png' % (OUT, name, width); pg.screenshot(path=path, full_page=fullpage); shots.append(path)
        text = lambda pg: pg.evaluate("document.getElementById('app').innerText")
        toast = lambda pg: pg.evaluate("document.getElementById('toast').textContent")
        cur = lambda pg: pg.evaluate("(() => { const L = KB.L, it = L.items[L.k]; return {i: L.k, n: L.items.length, k: it.k, w: it.w ? it.w.w : '', ph: it.ph || '', t: it.t || 0, r: it.r, hat: !!it.hat, fin: !!it.fin}; })()")
        def match(pg, bad_word=None):
            q = pg.evaluate("(() => { const q = KB.Q; return {L: q.L.map(x => x.w), R: q.R.map(x => x.w)}; })()")
            if bad_word:      # bad_word'ü önce yanlış Türkçeyle eşleştir
                i = q['L'].index(bad_word); j = next(j for j, w in enumerate(q['R']) if w != bad_word)
                pg.click('.mb.en[data-i="%d"]' % i); pg.click('.mb.tr[data-i="%d"]' % j); pg.wait_for_timeout(750)
            for i, w in enumerate(q['L']): pg.click('.mb.en[data-i="%d"]' % i); pg.click('.mb.tr[data-i="%d"]' % q['R'].index(w))
            pg.wait_for_selector('.fb'); t = text(pg); pg.click('#nextb'); return t
        def ans(pg, wrong=False):
            """Açık soruyu cevaplar (kart / giriş ise geçer). Geri bildirim yazısını döndürür."""
            it = cur(pg)
            if it['k'] in ('card', 'info'): pg.click('button[data-act=next]'); return ''
            if it['k'] == 'm': return match(pg)
            q = pg.evaluate("(() => { const q = KB.Q; return {t: q.t, ans: q.ans, tiles: q.tiles || null, target: q.target || '', n: q.opts ? q.opts.length : 0}; })()")
            if q['tiles']:
                if wrong: pg.click('.tiles .tile[data-i="%d"]' % next(i for i, c in enumerate(q['tiles']) if c != q['target'][0]))
                else:
                    used = set()
                    for ch in q['target']:
                        i = next(i for i, c in enumerate(q['tiles']) if c == ch and i not in used); used.add(i)
                        pg.click('.tiles .tile[data-i="%d"]' % i)
                pg.click('button[data-act=chk]')
            else: pg.click('.opts .opt[data-i="%d"]' % ((q['ans'] + 1) % q['n'] if wrong else q['ans']))
            pg.wait_for_selector('.fb'); t = text(pg)
            if pg.evaluate("KB.A.ok") == bool(wrong): E('cevap sonucu beklenmedik (%s, tür %s, yanlış istenen %s)' % (it['w'], q['t'], wrong))
            pg.click('#nextb'); return t
        def finish(pg, until=None):
            """Dersi doğru cevaplarla sürdürür; until(it) doğru olunca durur."""
            n = 0
            while pg.evaluate("KB.view") == 'run':
                it = cur(pg)
                if until and until(it): return it
                over(pg, 'ders %s %s' % (it['k'], it['w'])); ans(pg); n += 1
                if n > 400: E('ders bitmedi'); break
            return None

        # ---------- A. ilk açılış tanıtımı ----------
        c, pg = ctx(True); pg.goto(URL); pg.wait_for_selector('.intro')
        t = text(pg); over(pg, 'tanıtım 1'); shot(pg, 'tanitim1')
        if pg.evaluate("KB.view") != 'intro' or 'Hoş geldin' not in t or '540 İngilizce kelimeyi' not in t or pg.locator('.counter').count(): E('ilk açılışta tanıtımın 1. ekranı yok: ' + t[:160])
        if pg.inner_text('#nextb') != 'İleri' or pg.locator('[data-act=introskip]').count() != 1 or pg.locator('.dots i').count() != 3 or pg.locator('.dots i.on').count() != 1: E('tanıtım: İleri / Geç / üç nokta yok')
        pg.click('#nextb'); t = text(pg); over(pg, 'tanıtım 2'); shot(pg, 'tanitim2')
        if 'Ezber tekrarla olur' not in t or 'doğru yapana kadar geri gelir' not in t: E('tanıtımın 2. ekranı beklenmedik: ' + t[:160])
        pg.click('#nextb'); t = text(pg); over(pg, 'tanıtım 3'); shot(pg, 'tanitim3')
        if 'Tek düğme yeter' not in t or pg.inner_text('#nextb') != 'Başla': E('tanıtımın 3. ekranı beklenmedik: ' + t[:160])
        if pg.evaluate("document.getElementById('nextb').getBoundingClientRect().bottom") > 780: E('tanıtımda "Başla" düğmesi ilk ekrana sığmıyor')
        pg.click('#nextb'); pg.wait_for_selector('.counter')
        if pg.evaluate("KB.view") != 'home' or pg.evaluate("KB.S.cfg.intro") != 1: E('tanıtım bitince ana ekran açılmadı / işaret yazılmadı')
        pg.reload(); pg.wait_for_selector('.counter')
        if pg.locator('.intro').count(): E('tanıtım ikinci açılışta yeniden çıktı')
        c.close()
        c, pg = ctx(True); pg.goto(URL); pg.wait_for_selector('.intro'); pg.click('[data-act=introskip]'); pg.wait_for_selector('.counter')
        if pg.evaluate("KB.S.cfg.intro") != 1: E('"Geç" tanıtımı kapatmadı')
        pg.reload(); pg.wait_for_selector('.counter')
        if pg.locator('.intro').count(): E('"Geç"ten sonra tanıtım yeniden çıktı')
        # ilerlemesi olan (eski) kullanıcı: tanıtım işareti yok ama kelimesi var → tanıtım çıkmaz
        pg.evaluate("""() => { const T = KB.M.today(); KB.M.introduce(KB.M.BY['I']); delete KB.S.cfg.intro; localStorage.setItem('kelime-bavulu-v1', JSON.stringify(KB.S)); }""")
        pg.reload(); pg.wait_for_selector('.counter')
        if pg.locator('.intro').count() or pg.evaluate("KB.view") != 'home': E('ilerlemesi olan kullanıcıya tanıtım çıktı')
        c.close()
        notes.append('%d px: tanıtım (3 ekran, Geç, yeniden çıkmama, eski kullanıcıya çıkmama) denendi' % width)

        # ---------- G. hepsi bitmiş telefon (iki genişlikte) ----------
        c, pg = ctx(False); pg.goto(URL); pg.wait_for_selector('.counter')
        pg.evaluate("""() => { const T = KB.M.today(); KB.D.W.filter(x => !x.bs).forEach(x => { KB.M.introduce(x); const s = KB.S.w[x.w]; s.b = 2; s.d = [T - 2, T - 1]; s.due = T + 5; s.in = T - 3; });
            KB.M.levels().forEach(l => { if (!l.bonus) KB.S.lv[l.key] = {r: l.R, d: T - 1}; }); localStorage.setItem('kelime-bavulu-v1', JSON.stringify(KB.S)); }""")
        pg.reload(); pg.wait_for_selector('.counter'); t = text(pg); over(pg, 'ana ekran (hepsi bitmiş)'); shot(pg, 'ana_hepsi_bitti')
        if '36 seviyenin hepsini bitirdin' not in t or '540 kelimenin tamamını gördün' not in t or 'Biten seviye: 36 / 36' not in t.replace('\n', ' '): E('hepsi bitmiş ana ekran beklenmedik: ' + t[:300])
        if pg.locator('button.main').count() != 1 or 'Karışık tekrar' not in pg.inner_text('button.main') or pg.locator('.menu button[data-k=serbest]').count(): E('hepsi bitince tek büyük düğme karışık tekrar olmalı')
        pg.click('button[data-v=words]'); over(pg, 'Seviyeler (36)'); shot(pg, 'seviyeler36')
        if pg.locator('.day').count() < 36 or pg.locator('#lv36').count() != 1 or pg.locator('#lv31 .dh').count() != 1: E('Seviyeler ekranında 36 seviye yok: %d' % pg.locator('.day').count())
        if pg.get_attribute('#lv36 .dh', 'aria-expanded') != 'true': pg.click('#lv36 .dh')
        over(pg, 'Seviye 36 açık')
        if pg.locator('#lv36 .rnd .ch').count() != 15 or pg.locator('#lv36 .ch[data-w="safe"]').count() != 1 or pg.locator('#lv34 .dh').count() != 1: E('Seviye 36 kelimeleri (… safe) görünmüyor')
        pg.click('.bk .x'); pg.click('button[data-v=exams]'); t = text(pg); over(pg, 'Sınavlar (540)'); shot(pg, 'sinavlar540')
        ne = pg.evaluate("KB.M.exams().map(e => [e.n, e.open, e.from, e.to])")
        if len(ne) != 12 or not all(e[1] for e in ne) or ne[9][2:] != [451, 500] or ne[10][2:] != [501, 540] or ne[11][2:] != [1, 540] or '540 kelimenin hepsinden' not in t or '501–540. kelimeler' not in t: E('sınavlar: 11 sınav (sonuncusu 501–540) + büyük sınav (1–540) açık olmalı: %s' % ne)
        c.close()
        if not full: b.close(); return

        # ---------- B–E. Seviye 1: yanlışlar, yazarak hatırlama, ezber sınavı ----------
        c, pg = ctx(False); pg.goto(URL); pg.wait_for_selector('.counter')
        if pg.locator('button.main').count() != 1 or 'Başla' not in pg.inner_text('button.main'): E('yeni kullanıcıda tek büyük "Başla" düğmesi yok')
        pg.click('button.main')
        if pg.locator('.card .sayit').count() != 1 or 'yüksek sesle' not in pg.inner_text('.card .sayit'): E('yeni kelime kartında "yüksek sesle söyle" ipucu yok')
        over(pg, 'yeni kelime kartı (sesli söyle ipucu)')
        for _ in range(3): ans(pg)      # 3 kart
        it = cur(pg); badw, badt, n0 = it['w'], it['t'], it['n']
        fb = ans(pg, wrong=True); shot(pg, 'yanlis')
        if 'iki kez doğru yapana kadar yeniden sorulacak' not in fb: E('yanlış geri bildiriminde "iki kez doğru yapana kadar" yazmıyor: ' + fb[-200:])
        st = pg.evaluate("w => { const L = KB.L, r0 = L.items.filter(x => x.r === 0); const re = r0.filter(x => x.ph === 're'); return {n: L.items.length, re: re.map(x => [x.w.w, x.t]), last: r0[r0.length - 1].ph, need: L.need[w]}; }", badw)
        if st != {'n': n0 + 1, 're': [[badw, badt]], 'last': 're', 'need': 2}: E('yanlıştan sonra turun sonuna aynı türle yeniden sorma eklenmedi: %s' % st)
        ans(pg); ans(pg); ans(pg)      # öteki 2 telaffuz sorusu + eşleştirme
        hats = []
        for _ in range(3):      # D: yazarak hatırlama
            it = cur(pg); hats.append((it['hat'], it['t'], pg.locator('.tiles .tile').count() > 0 or len(it['w']) == 1, pg.locator('.opts .opt').count() if len(it['w']) > 1 else 0))      # tek harfli kelimede (I) harf dizme kurulamaz, seçenekli sorulur
            if len(hats) == 1: over(pg, 'yazarak hatırlama'); shot(pg, 'yazarak_hatirla')
            ans(pg)
        if not all(h[0] and h[2] and not h[3] for h in hats) or sum(1 for h in hats if h[1] == 33) != 3: E('turun sonunda üç yazarak hatırlama (harflerden dizme, seçeneksiz) yok: %s' % hats)
        it = cur(pg)
        if not (it['ph'] == 're' and it['w'] == badw and it['t'] == badt and it['r'] == 0): E('turun sonunda yanlış kelime aynı türle gelmedi: %s' % it)
        ans(pg, wrong=True)      # yeniden sormada yine yanlış: sayaç baştan
        it = cur(pg)
        if not (it['ph'] == 're' and it['w'] == badw and it['t'] == badt) or pg.evaluate("w => KB.L.need[w]", badw) != 2: E('yeniden sormada yanlıştan sonra sayaç baştan başlamadı: %s' % it)
        ans(pg); it = cur(pg)
        if not (it['ph'] == 're' and it['w'] == badw and it['t'] == 33 and it['r'] == 0) or pg.evaluate("w => KB.L.need[w]", badw) != 1 or not pg.locator('.tiles .tile').count(): E('ilk doğrudan sonra kelime harflerden dizerek gelmedi: %s' % it)
        if pg.evaluate("KB.S.lv['1'].r") != 0: E('yeniden sormalar bitmeden tur bitmiş sayıldı')
        ans(pg)
        if pg.evaluate("KB.S.lv['1'].r") != 1 or pg.evaluate("w => KB.L.need[w]", badw) != 0 or cur(pg)['r'] != 1: E('iki doğrudan sonra tur bitmedi: %s' % cur(pg))
        # 2. tur: eşleştirmede bir kelime yanlış → turun sonunda seçenekli, sonra dizerek
        for _ in range(6): ans(pg)
        mw = pg.evaluate("KB.L.items[KB.L.k].ws[0].w"); fb = match(pg, mw)
        if 'iki kez doğru yapana kadar' not in fb: E('eşleştirme yanlışında "iki kez doğru yapana kadar" yazmıyor: ' + fb[-200:])
        for _ in range(3): ans(pg)
        it = cur(pg)
        if not (it['ph'] == 're' and it['w'] == mw and it['t'] == 3): E('eşleştirme yanlışı turun sonunda Türkçeden İngilizceye gelmedi: %s' % it)
        ans(pg); it = cur(pg)
        if not (it['ph'] == 're' and it['w'] == mw and it['t'] == 33): E('eşleştirme yanlışı ikinci kez harflerden dizerek gelmedi: %s' % it)
        ans(pg)
        if pg.evaluate("KB.S.lv['1'].r") != 2: E('2. tur bitmedi')
        # 3–5. turlar doğru; ezber sınavı girişinde dur
        it = finish(pg, lambda it: it['k'] == 'info')
        t = text(pg); over(pg, 'ezber sınavı girişi'); shot(pg, 'sinav_giris')
        if not it or 'Son adım: ezber sınavı' not in t or '15 kelimesi' not in t or 'Hepsini doğru yapınca biter' not in t: E('5 tur bitince ezber sınavı girişi gelmedi: ' + t[:200])
        lv = pg.evaluate("JSON.stringify(KB.S.lv['1'])")
        if json.loads(lv) != {'r': 5}: E('turlar bitince seviye kaydı {r: 5} olmalı (bitiş günü yok): ' + lv)
        if pg.evaluate("KB.M.levels()[0].done") or pg.evaluate("KB.M.goalDone()"): E('ezber sınavı yapılmadan seviye bitmiş / hedef tamam sayıldı')
        pg.click('button.x[data-act=quit]'); pg.wait_for_selector('.counter'); t = text(pg); over(pg, 'ana ekran (sınav kaldı)'); shot(pg, 'ana_sinav_kaldi')
        if 'son adım: ezber sınavı' not in pg.inner_text('button.main') or 'Devam et' not in pg.inner_text('button.main') or 'Biten seviye: 0 / 36' not in t.replace('\n', ' '): E('sınavı kalan seviye ana ekranda "Devam et · son adım: ezber sınavı" değil: ' + pg.inner_text('button.main'))
        pg.click('button[data-v=words]'); t = pg.inner_text('#lv1'); over(pg, 'Seviyeler (sınav kaldı)'); shot(pg, 'seviyeler_sinav_kaldi', False)
        if 'son adım: ezber sınavı' not in t or 'Ezber sınavına başla' not in t or pg.locator('#lv1 .rb').count() != 5: E('Seviyeler: sınavı kalan seviye beklenmedik: ' + t[:200])
        if pg.locator('#lv2 .lva button[data-act=lv]').count() or '🔒' not in pg.inner_text('#lv2'): E('ezber sınavı bitmeden Seviye 2 açıldı')
        pg.click('#lv1 .lva button[data-act=lv]')
        st = pg.evaluate("(() => { const L = KB.L; return [L.items.length, L.items[0].k, L.items.slice(1).every(x => x.k === 'q' && x.fin && (x.t === 3 || x.t === 8)), new Set(L.items.slice(1).map(x => x.w.w)).size]; })()")
        if st != [16, 'info', True, 15]: E('sınavı kalan seviyede ders yalnız ezber sınavı (giriş + 15 soru) değil: %s' % st)
        ans(pg); it = cur(pg); xw, xt = it['w'], it['t']
        if 'Ezber sınavı' not in text(pg): E('sınav sorusunda "Ezber sınavı" etiketi yok')
        over(pg, 'ezber sınavı sorusu'); shot(pg, 'sinav_soru')
        ans(pg, wrong=True)
        st = pg.evaluate("(() => { const L = KB.L, x = L.items[L.items.length - 1]; return [L.items.length, x.ph, x.w.w, x.t, !!x.fin]; })()")
        if st != [17, 're', xw, xt, True]: E('sınavda yanlış yapılan kelime sınavın sonuna eklenmedi: %s' % st)
        it = finish(pg, lambda it: it['ph'] == 're')
        if not it or it['w'] != xw or it['t'] != xt or it['i'] != 16: E('sınavın sonunda yanlış kelime gelmedi: %s' % it)
        if pg.evaluate("KB.M.levels()[0].done"): E('yanlış kelime doğru yapılmadan seviye bitti')
        ans(pg); it = cur(pg)
        if not (it['ph'] == 're' and it['w'] == xw and it['t'] == 33 and it['fin']): E('sınavdaki yanlış ikinci kez harflerden dizerek gelmedi: %s' % it)
        ans(pg); pg.wait_for_selector('.endc'); t = text(pg); over(pg, 'seviye sonu'); shot(pg, 'seviye_sonu')
        lv = json.loads(pg.evaluate("JSON.stringify(KB.S.lv['1'])"))
        if 'Seviye 1 bitti!' not in t or lv.get('r') != 6 or lv.get('d') != pg.evaluate("KB.M.today()") or not pg.evaluate("KB.M.levels()[0].done && KB.M.goalDone() && KB.M.current().key === '2'"): E('ezber sınavı bitince seviye bitmedi: %s | %s' % (lv, t[:120]))
        notes.append('%d px: Seviye 1 ekrandan çözüldü: yanlış kelime (%s) turun sonunda %s → yine yanlış → %s → harflerden dizme; eşleştirme yanlışı (%s) seçenekli → dizme; ezber sınavı yarıda bırakıldı, yalnız sınavdan sürdü; sınav yanlışı (%s) %s → dizme' % (width, badw, badt, badt, mw, xw, xt))

        # ---------- F. ertesi gün: önce tekrar, sonra yeni ----------
        pg.evaluate("localStorage.setItem('kbt-off', String(86400000))"); pg.goto(URL); pg.wait_for_selector('.counter'); t = text(pg); over(pg, 'ana ekran (ertesi gün)'); shot(pg, 'ana_ertesi_gun')
        if pg.locator('button.main').count() != 1 or pg.locator('button.main.revbtn').count() != 1 or 'Günlük tekrar · 15 kelime' not in pg.inner_text('button.main') or 'Bitince Seviye 2 açılır' not in t: E('ertesi gün tek büyük düğme günlük tekrar değil: ' + t[:300])
        pg.click('button[data-v=words]'); pg.click('#lv2 .lva button[data-act=lv]')
        if pg.evaluate("KB.L && KB.L.kind") != 'gun' or 'Önce günlük tekrar: 15 kelime' not in toast(pg) or 'Seviye 2' not in toast(pg): E('tekrar beklerken Seviye 2\'ye basınca günlük tekrar açılmadı: ' + toast(pg))
        shot(pg, 'once_tekrar', False); pg.click('button.x[data-act=quit]')
        if pg.evaluate("KB.view") != 'words': E('günlük tekrardan ✕ ile Seviyeler\'e dönülmedi')
        pg.click('#lv1 .dh'); pg.click('#lv1 .lva button[data-act=lv]')      # biten seviyeyi baştan yapmak engellenmez
        if pg.evaluate("KB.L && KB.L.kind + ':' + KB.L.arg + ':' + !!KB.L.was") != 'lv:1:true': E('biten seviyeyi yeniden yapmak engellendi: ' + str(pg.evaluate("KB.L && KB.L.kind")))
        pg.click('button.x[data-act=quit]'); pg.click('#lv1 .rb[data-r="0"]')      # biten turu yeniden yapmak engellenmez
        if pg.evaluate("KB.L && KB.L.kind === 'lv' && KB.L.single") is not True: E('biten turu yeniden yapmak engellendi')
        pg.click('button.x[data-act=quit]')
        pg.click('#bonus button[data-act=lv][data-k="b:gunler"]')      # bonus bölüm de yeni kelime getirir: önce tekrar
        if pg.evaluate("KB.L && KB.L.kind") != 'gun': E('tekrar beklerken bonus bölüme basınca günlük tekrar açılmadı')
        pg.click('button.x[data-act=quit]'); pg.click('.bk .x'); pg.wait_for_selector('.counter')
        pg.click('button.main.revbtn'); n = pg.evaluate("KB.L.items.length")
        # ---------- H. günlük tekrar akıldan çağırmaya dayanır (16 Aralık 2026) ----------
        seen = []; idk = None
        while pg.evaluate("KB.view") == 'run':
            it = cur(pg); qt = pg.evaluate("KB.Q.t"); seen.append((it['ph'], qt, it['w']))
            if qt == 33 and idk is None and it['ph'] == 'rev':      # hatırlamadım: yanlış sayılır, doğrusu gösterilir, kelime yeniden gelir
                if pg.locator('button.idk[data-act=idk]').count() != 1 or 'Hatırlamadım' not in pg.inner_text('button.idk'): E('harflerden dizme sorusunda "Hatırlamadım, cevabı göster" düğmesi yok')
                over(pg, 'harflerden dizme (Hatırlamadım düğmesi)'); shot(pg, 'hatirlamadim', False)
                n1 = pg.evaluate("KB.L.items.length"); pg.click('button.idk'); pg.wait_for_selector('.fb'); fb = text(pg); idk = it['w']
                if pg.evaluate("KB.A.ok") is not False or 'Doğrusu' not in fb or idk not in fb or 'iki kez doğru yapana kadar yeniden sorulacak' not in fb: E('"Hatırlamadım" yanlış sayıp doğrusunu göstermedi: ' + fb[-200:])
                if pg.locator('button.idk').count(): E('cevaptan sonra "Hatırlamadım" düğmesi duruyor')
                re = pg.evaluate("w => KB.L.items.filter(x => x.ph === 're' && x.w.w === w).map(x => x.t)", idk)
                if pg.evaluate("KB.L.items.length") != n1 + 1 or re != [33] or pg.evaluate("w => KB.S.w[w].b", idk) != 1: E('"Hatırlamadım"dan sonra kelime harflerden dizmeyle yeniden sorulmuyor: %s' % re)
                shot(pg, 'hatirlamadim_sonuc', False); pg.click('#nextb')
            else: ans(pg)
        t = text(pg); rv = [q for ph, q, w in seen if ph == 'rev']; one = lambda w: len(w) < 2
        if len(rv) != 15 or any(q not in (33, 8) and not (one(w) and q == 3) for ph, q, w in seen if ph == 'rev') or rv.count(33) < 4 or rv.count(8) < 4: E('ertesi günün tekrarı harflerden dizme + dinleme sorularından oluşmuyor: %s' % rv)
        if idk is None or [q for ph, q, w in seen if ph == 're' and w == idk] != [33, 33]: E('hatırlanmayan kelime iki kez (harflerden dizerek) yeniden sorulmadı: %s' % [(ph, q) for ph, q, w in seen if w == idk])
        notes.append('%d px: ertesi günün tekrarı: %d harflerden dizme, %d dinleme; "Hatırlamadım" (%s) yanlış sayıldı, kelime iki kez yeniden soruldu' % (width, rv.count(33), rv.count(8), idk))
        if n != 15 or len(seen) != 17 or 'Günlük tekrar bitti' not in t or 'Seviyelere devam et (Seviye 2)' not in t: E('günlük tekrar sonu beklenmedik (%d soru): %s' % (n, t[:200]))
        pg.click('button[data-act=lv]')
        if pg.evaluate("KB.L && KB.L.kind + ':' + KB.L.arg") != 'lv:2' or cur(pg)['k'] != 'card': E('tekrar bitince Seviye 2 açılmadı')
        pg.click('button.x[data-act=quit]'); pg.wait_for_selector('.counter')
        if pg.locator('button.main[data-act=lv]').count() != 1 or 'Seviye 2' not in pg.inner_text('button.main'): E('tekrar bitince ana düğme Seviye 2 olmadı: ' + pg.inner_text('button.main'))
        notes.append('%d px: ertesi gün önce tekrar kuralı denendi (yeni seviye ve bonus bölüm engelli, biten seviye / tur serbest, tekrar bitince Seviye 2 açıldı)' % width)
        c.close(); b.close()

if __name__ == '__main__':
    run(390, True); run(360, False)
    print('\n'.join(notes))
    print('\n'.join(errs[:40]) if errs else 'HATA YOK')
    if shots: print('ekran görüntüleri:', ' '.join(os.path.basename(s) for s in shots))
    sys.exit(1 if errs else 0)
