#!/usr/bin/env node
/* Motor benzetimi (PLAN.md 8.2; 12 Aralık 2026'da seviye düzenine göre yeniden yazıldı). 450 kelimelik sahte veriyle (yazılmış gerçek içerik
   450'ye varana kadar çoğaltılarak) farklı kullanıcılar 40+ gün çalıştırılır.
   Denetlenenler: seviyeler (sırayla açılma, 3'erli turlar, kart → telaffuz soruları sırayla ses / okunuş → eşleştirme, yanlışın turun
   sonunda bir kez yeniden sorulması, yarıda bırakılınca biten turların kalması, seviye sonu tekrarı, günlük hedef), günlük tekrar
   (yalnız zamanı gelenler, en çok 100, kutular ve aralıklar), "ezberlendi" kuralı ve sayaç düşmesi, soru türleri ve seçeneklerin
   doğruluğu (sesteş kelimeler aynı dinleme / okunuş sorusunda yok), birikimli tekrar (2. turdan itibaren eşleştirmede önceki turlardan
   3 kelime; seviye boyunca 1–(R-1). turların bütün kelimeleri en az bir kez geri gelir), sınavlar, bonus bölümler, 04:00 gün değişimi, yedek birleştirme,
   eski sürümden geçiş (seviyelerin başlanmış kelimelerden çıkarılması). 14 Aralık 2026: biten turun tek başına yeniden yapılması, yarıda
   duran seviyenin baştan başlatılması, günlük hedefin günlük tekrar / seviye / seviye tekrarıyla tamamlanması, karışık tekrar, turun
   sonunda her kelimeye hatırlama sorusu (Türkçeden İngilizceye), tür 8 (yalnız duy, Türkçesini seç; sesteş kelime seçenek olmaz).
   Kullanım: node kaynak/motortest.js            (önce python3 kaynak/build.py; veriyi index.html'den okur) */
"use strict";
const fs = require("fs"), path = require("path");
const ROOT = path.join(__dirname, "..");
const Motor = require("./motor.js");
const page = fs.readFileSync(path.join(ROOT, "index.html"), "utf8");
const REAL = JSON.parse(/const D = (\{.*?\});\n/s.exec(page)[1]);
let fails = 0, checks = 0, karSeen = 0;
function ok(c, msg) { checks++; if (!c) { fails++; if (fails <= 40) console.log("  HATA:", msg); } }

/* ---------- sahte veri: 450 ana kelime + 30 bonus ---------- */
function fake() {
  const W = [];
  const R = REAL.W.length;      /* gerçek içerik (şu an R kelime) 450'ye varana kadar çoğaltılır */
  for (let n = 0; n < 450; n++) {
    const r = Math.floor(n / R), i = n % R, x = REAL.W[i], nm = r ? x.w + r : x.w;
    const y = JSON.parse(JSON.stringify(x));
    y.w = nm; y.s = n + 1; y.g = Math.floor(n / 15) + 1; y.tr = r ? x.tr + " #" + r : x.tr; y.o = x.o + (r ? String(r) : "");
    y.af = 10000 + n * 2; y.am = 10001 + n * 2;
    if (y.x) y.x = y.x.map(l => r ? l + r : l);
    y.k.forEach((k, j) => { k.e = r ? k.e.replace(/[.?!]$/, " " + r + "$&") : k.e; k.a = 20000 + n * 2 + j; k.altl = k.altl.map(l => l === x.w ? nm : (r ? l + r : l)); if (r) k.post = k.post.replace(/[.?!]$/, " " + r + "$&"); });
    W.push(y);
  }
  const B = [{id: "sayilar", ad: "Sayılar", n: 11}, {id: "gunler", ad: "Günler", n: 7}, {id: "aylar", ad: "Aylar", n: 12}];
  let bi = 0;
  B.forEach(b => { for (let j = 0; j < b.n; j++) { const x = JSON.parse(JSON.stringify(REAL.W[bi % R])); bi++;
    x.w = b.id + j; x.s = 0; x.g = 0; x.bs = b.id; delete x.x; x.tr = b.ad + " " + j; x.o = x.o + "b" + bi; x.af = 30000 + bi * 2; x.am = 30001 + bi * 2; x.k.forEach((k, kk) => { k.e = k.e + " b" + bi; k.a = 40000 + bi * 2 + kk; k.altl = k.altl.map(() => x.w); }); W.push(x); } });
  return {W, B, N: 450, ALL: []};
}

/* ---------- sahte saat: yerel öğlen ---------- */
const BASE = new Date(2027, 0, 4, 12, 0, 0).getTime();
function runUser(name, o) {
  const D = fake(), S = {};
  let day = 0, rnd = mulberry(o.seed || 1);
  const clock = () => BASE + day * 86400000;
  const M = Motor(D, S, {now: clock, rnd});
  const firstMem = {}, log = [];
  let lostSeen = 0, gotSeen = 0, fallback = 0, revMaxDay = 0, examsDone = 0, lvDone = 0, quits = 0, reviews = 0, reSeen = 0, t6 = 0, t8 = 0, hatSeen = 0, oldSlots = 0, cover = [0, 0];
  for (day = 0; day < o.days; day++) {
    if (o.skip && o.skip(day, rnd)) continue;
    const T = M.today();
    /* günlük tekrar: yalnız zamanı gelen tekrarlar, yeni kelime yok */
    const L = M.lesson("gun");
    ok(L.items.every(it => it.k === "q" && it.ph === "rev"), name + " günlük tekrarda tekrar dışı öğe");
    ok(L.items.every(it => M.st(it.w) && M.st(it.w).b >= 1 && M.st(it.w).due <= T), name + " günlük tekrarda zamanı gelmemiş kelime");
    let rev = 0;
    play(L, it => { if (it.ph === "rev") rev++; });
    M.finish(L);
    ok(rev <= 100, name + " günde 100'den çok tekrar: " + rev);
    revMaxDay = Math.max(revMaxDay, rev);
    ok(M.todo(T).rev.length === 0 || rev === 100, name + " günlük tekrar bitti ama tekrar kaldı (gün " + day + ")");
    /* bonus bölüm */
    if (o.bonusDay === day) { playLevel("b:sayilar", T); ok(S.lv["b:sayilar"].r === 4, name + " bonus seviyesi (11 kelime → 4 tur) bitmedi"); }
    /* seviyeler */
    for (let i = 0; i < (o.lvPerDay || 1); i++) {
      const cur = M.current(); if (!cur) break;
      const lvs = M.levels(), li = lvs.findIndex(l => l.key === cur.key);
      ok(lvs.slice(0, li).every(l => l.bonus || l.done), name + " sıradaki seviyeden önce bitmemiş seviye var");
      ok(lvs.slice(li + 1).filter(l => !l.bonus).every(l => !l.open && !l.done), name + " sıradaki seviyeden sonrası açık");
      if (o.quit && rnd() < o.quit) {      /* yarıda bırak, sonra kaldığı turdan devam */
        const r0 = (S.lv[cur.key] || {r: 0}).r, Lq = M.levelLesson(cur.key, "ders"), stop = 3 + Math.floor(rnd() * 15);
        play(Lq, null, stop); quits++;
        const r1 = S.lv[cur.key].r, done = Lq.items.slice(0, Lq.k).filter((it, k) => { const nx = Lq.items[k + 1]; return nx && nx.r !== it.r; }).map(it => it.r);
        ok(r1 === (done.length ? Math.max(r0, ...done) + 1 : r0), name + " yarıda bırakılınca biten tur sayısı yanlış: " + r1);
        const L2 = M.levelLesson(cur.key, "ders");
        ok(L2.items[0].k === "card" && L2.items[0].r === r1, name + " devamda kaldığı turdan başlamadı");
      }
      playLevel(cur.key, T);
      if (o.review) {      /* seviye sonu tekrarı */
        const Lt = M.levelLesson(cur.key, "tekrar"), ms = Lt.items.filter(it => it.k === "m");
        ok(ms.length === 3 && ms.every(m => m.ws.length === 5), name + " seviye tekrarı 3 × 5 eşleştirme değil");
        ok(Lt.items.filter(it => it.k === "q").length === 15 && new Set(Lt.items.filter(it => it.k === "q").map(it => it.w.w)).size === 15, name + " seviye tekrarında 15 kelimeye birer soru yok");
        const r0 = S.lv[cur.key].r; play(Lt); reviews++;
        ok(S.lv[cur.key].r === r0, name + " seviye tekrarı seviye kaydını değiştirdi");
      }
    }
    /* açılan sınav varsa çöz */
    M.exams().filter(e => e.open && !e.r).forEach(e => {
      const E = M.exam(e.n), ws = E.items.map(i => i.w);
      ok(ws.length === e.q || e.n === 1, name + " sınav soru sayısı " + ws.length);
      if (e.n > 1 && e.n !== 99) {
        const block = new Set(D.W.filter(x => !x.bs).slice((e.n - 1) * 50, e.n * 50).map(x => x.w));
        const inB = ws.filter(x => block.has(x.w)).length;
        ok(inB === 20 && ws.length - inB === 5, name + " sınav dağılımı " + inB + "/" + (ws.length - inB));
      }
      ok(new Set(ws.map(x => x.w)).size === ws.length, name + " sınavda aynı kelime iki kez");
      E.items.slice().forEach((it, k) => {
        E.k = k; const q = M.question(it); checkQ(q, it, true);
        const s = M.st(it.w), b0 = s.b, good = rnd() < o.p;
        M.answer(E, it, q, good);
        if (good) ok(M.st(it.w).b === b0, name + " sınavda doğru kutuyu değiştirdi");
        else ok(M.st(it.w).b === 1 && M.st(it.w).lw === T, name + " sınavda yanlış kutu 1'e inmedi");
      });
      ok(E.items.length === ws.length, name + " sınavda yeniden sorma olmamalı");
      M.examFinish(E); examsDone++;
    });
    const c = M.counts();
    log.push([day, rev, c.intro, c.mem, M.levels().filter(l => !l.bonus && l.done).length]);
  }
  function playLevel(key, T) {
    const lv0 = M.levels().find(l => l.key === key), first = !lv0.done, L = M.levelLesson(key, "ders");
    /* yapı: her turda kartlar, her kelimeye bir telaffuz sorusu (sırayla 1 / 6), sonda eşleştirme */
    const rs = M.rounds(lv0.ws);
    ok(L.R === rs.length && rs.every((g, i) => g.length === (i < rs.length - 1 || lv0.ws.length % 3 !== 1 ? (lv0.ws.length - i * 3 >= 3 ? 3 : lv0.ws.length - i * 3) : 4) || g.length === 4), name + " tur bölümü yanlış");
    const from = L.items[0].r;
    rs.slice(from).forEach((g, k) => {
      const ri = from + k, its = L.items.filter(it => it.r === ri);
      ok(its.slice(0, g.length).every((it, j) => it.k === "card" && it.w === g[j]), name + " turda kartlar sırayla değil");
      const qs = its.slice(g.length, g.length * 2);
      ok(qs.every(it => it.k === "q" && (it.t === 1 || it.t === 6)) && new Set(qs.map(it => it.w)).size === g.length && qs.every(it => g.indexOf(it.w) >= 0), name + " turda her kelimeye bir telaffuz sorusu yok");
      ok(its[g.length * 2].k === "m" && its[g.length * 2].ws.length === g.length && its.length === g.length * 3 + 1, name + " telaffuz sorularından sonra eşleştirme yok");
      const hs = its.slice(g.length * 2 + 1);      /* hatırlama: turun her kelimesine bir kez Türkçeden İngilizceye */
      ok(hs.length === g.length && hs.every(it => it.k === "q" && it.t === 3 && it.hat && it.ph === "lv") && new Set(hs.map(it => it.w)).size === g.length && hs.every(it => g.indexOf(it.w) >= 0), name + " turun sonunda her kelimeye bir hatırlama sorusu yok");
      hatSeen += hs.length;
    });
    const ts = L.items.filter(it => it.k === "q" && !it.hat).map(it => it.t);
    ok(ts.every((t, i) => i === 0 || t !== ts[i - 1]), name + " telaffuz soruları ses / okunuş sırayla gelmiyor: " + ts.join(""));
    const back = {};      /* birikimli tekrar: hangi önceki kelime eşleştirmede geri geldi */
    play(L, null, undefined, (it, q) => { q.old.forEach(x => back[x.w] = 1); });
    if (from === 0) {
      const need = [].concat(...rs.slice(0, rs.length - 1)).map(x => x.w);
      cover[0] += need.filter(w => back[w]).length; cover[1] += need.length;
    }
    const lf = M.levelFinish(L);
    ok(S.lv[key].r === lv0.R, name + " seviye bitti ama kayıt eksik");
    if (first) { lvDone++; ok(lf.first && S.lv[key].d === T && M.goalDone(T), name + " ilk bitişte gün / hedef işaretlenmedi"); }
    ok(lv0.ws.every(x => M.st(x) && M.st(x).b >= 1 && M.st(x).due >= T), name + " seviye kelimesi günlük tekrara girmedi");
    if (first && lv0.bonus === false) ok(lv0.ws.every(x => M.st(x).b !== 1 || M.st(x).due === T + 1), name + " yeni kelime ertesi gün tekrara girmedi");
  }
  function play(L, cb, stop, onMatch) {
    let n = 0;
    while (L.k < L.items.length && (stop === undefined || n++ < stop)) {
      const it = L.items[L.k];
      if (it.k === "card") { M.introduce(it.w); M.next(L); continue; }
      if (it.k === "m") {
        const q = M.matchQ(it, L), all = it.ws.concat(q.old);
        ok(q.L.length === all.length && q.R.length === all.length && all.every(x => q.R.some(r => r.w === x.w && (r.x === M.trShow(x) || r.x === x.tr))), name + " eşleştirme seçenekleri eksik");
        if (L.kind === "lv") {
          const prev = it.prev || [];
          ok(q.old.length === Math.min(3, prev.length) || q.old.length < 3 && prev.some(x => all.indexOf(x) < 0 && all.some(y => (y.x || []).indexOf(x.w) >= 0 || (x.x || []).indexOf(y.w) >= 0)),
             name + " birikimli tekrarda önceki tur kelimesi sayısı " + q.old.length + " / " + prev.length);
          ok(q.old.every(x => prev.indexOf(x) >= 0 && it.ws.indexOf(x) < 0), name + " birikimli tekrarda önceki turlardan olmayan kelime");
          ok(!all.some(a => all.some(b => a !== b && (a.x || []).indexOf(b.w) >= 0)), name + " eşleştirmede Türkçesi çok yakın iki kelime");
          ok(JSON.stringify(M.matchQ(it, L).old.map(x => x.w)) === JSON.stringify(q.old.map(x => x.w)), name + " aynı eşleştirmede önceki kelimeler değişti");
          oldSlots += q.old.length;
          if (onMatch) onMatch(it, q);
        } else ok(q.old.length === 0, name + " seviye tekrarında birikimli kelime olmamalı");
        ok(q.R.every(r => r.x === M.BY[r.w].tr || !(r.x.toLowerCase().split(/[^a-z']+/).indexOf(r.w.toLowerCase()) >= 0)), name + " eşleştirmede Türkçenin içinde kelimenin kendisi yazıyor");
        ok(new Set(q.R.map(r => r.x)).size === q.R.length, name + " eşleştirmede aynı Türkçe iki kez");
        const len0 = L.items.length;
        const bad = new Set(all.filter(() => rnd() >= o.p).map(x => x.w));
        const pend0 = new Set(L.items.slice(L.k + 1).filter(x => x.ph === "re" && x.r === it.r).map(x => x.w.w));
        const hat0 = new Set(L.items.slice(L.k + 1).filter(x => x.hat && x.r === it.r).map(x => x.w.w));      /* turun bekleyen hatırlama soruları */
        M.answerMatch(L, it, bad);
        if (it.ph !== "re") {
          const fresh = [...bad].filter(w => !pend0.has(w) && !hat0.has(w));
          ok(L.items.length === len0 + fresh.length, name + " eşleştirme yanlışları yeniden eklenmedi (ya da iki kez eklendi)");
          ok(fresh.every(w => L.items.slice(L.k + 1).some(x => x.ph === "re" && x.w.w === w && x.t === 3 && x.r === it.r)), name + " eşleştirme yanlışı Türkçeden seçme sorusuyla yeniden sorulmuyor");
          ok([...bad].every(w => L.items.slice(L.k + 1).filter(x => (x.ph === "re" || x.hat) && x.w.w === w && x.r === it.r && x.t === 3).length >= 1 && L.items.slice(L.k + 1).filter(x => x.ph === "re" && x.w.w === w && x.r === it.r).length <= 1), name + " eşleştirme yanlışı turda Türkçeden İngilizceye yeniden sorulmuyor");
          reSeen += fresh.length;
        }
        roundShape(L, it.r);
        M.next(L); continue;
      }
      if (cb) cb(it);
      const q = M.question(it); checkQ(q, it, false);
      if (q.t === 6) t6++;
      const s0 = JSON.parse(JSON.stringify(M.st(it.w))), was = M.memo(it.w), mem0 = M.counts().mem;
      const good = rnd() < o.p, len0 = L.items.length;
      const r = M.answer(L, it, q, good);
      const s = M.st(it.w), T = M.today();
      ok(s.b >= 0 && s.b <= 6, "kutu aralık dışı");
      if (it.ph === "rev") {
        if (good) ok(s.b === Math.min(6, s0.b + 1) && s.due === T + M.INT[s.b], name + " doğru tekrarda kutu/aralık yanlış");
        else ok(s.b === 1 && s.due === T + 1, name + " yanlış tekrarda kutu 1 / yarın değil");
      }
      if (L.kind === "lv" || L.kind === "lvt") {
        if (s0.b === 0) ok(s.b === 1 && s.due === T + 1, name + " seviyede ilk cevapta kutu 1 / yarın değil");
        else if (!good && s0.b > 1) ok(s.b === 1 && s.due === T + 1, name + " seviyede yanlışta kutu 1'e inmedi");
        else ok(s.b === s0.b && s.due === s0.due, name + " seviyede kutu gereksiz değişti");
        if (!good && it.ph !== "re") {
          const pend = L.items.slice(L.k + 1).filter(x => x.ph === "re" && x.w === it.w && x.r === it.r);
          ok(pend.length === 1 && L.items.length - len0 <= 1, name + " seviyede yanlış turda bir kez yeniden sorulmuyor");
          if (L.items.length > len0) { ok(pend[0].t === q.t, name + " yeniden sorma aynı türde değil"); reSeen++; }
          roundShape(L, it.r);
        }
        if (!good && it.ph === "re") ok(L.items.length === len0, name + " seviyede ikinci yanlışta yine eklendi");
      } else if (!good) ok(L.items.length === len0 + 1 && L.items.slice(L.k + 4, L.k + 7).some(x => x.w === it.w && x.ph === "re") || L.items.length - L.k < 6, name + " yanlıştan sonra 3–5 soru sonra yeniden sorulmadı");
      if (was && !good && !it.w.bs) { ok(r.lost && M.counts().mem === mem0 - 1, name + " ezberlenmiş kelime yanlışta sayaç 1 düşmedi"); lostSeen++; }
      if (r.got) { gotSeen++; if (firstMem[it.w.w] === undefined) firstMem[it.w.w] = T - s.in; }
      ok(M.memo(it.w) === (s.d.length >= 3 && !!s.t3 && !!s.au && s.b >= 4), "ezber kuralı");
      M.next(L);
    }
  }
  /* turun (bölümün) yeniden sorma öğeleri, turun bütün asıl öğelerinden sonra ve tur bitmeden gelir */
  function roundShape(L, r) {
    const ks = L.items.map((x, k) => x.r === r ? k : -1).filter(k => k >= 0);
    ok(ks.every((k, i) => i === 0 || k === ks[i - 1] + 1), name + " tur öğeleri bitişik değil");
    const firstRe = ks.find(k => L.items[k].ph === "re");
    ok(firstRe === undefined || ks.filter(k => k > firstRe).every(k => L.items[k].ph === "re"), name + " yeniden sorma turun sonunda değil");
  }
  function checkQ(q, it, exam) {
    ok(!!q, name + " soru üretilemedi " + it.w.w);
    if (!q) return;
    const s = M.st(it.w), b = s ? Math.min(3, s.b) : 0;
    const allowed = it.t ? [it.t] : exam ? [1, 2, 3, 33, 4, 5, 6, 8] : ({0: [1, 2], 1: [2, 8, 1, 3, 6], 2: [3, 8, 4, 5, 6], 3: [33, 5, 4, 8, 1]})[b];
    if (q.t === 8) t8++;
    if (allowed.indexOf(q.t) < 0) { fallback++; }
    if (q.t === 33) { ok(q.target === it.w.w, "diz hedefi"); return; }
    ok(q.opts.length >= 2 && q.ans >= 0 && q.ans < q.opts.length, name + " seçenek sayısı/cevap");
    ok(new Set(q.opts.map(x => x.x)).size === q.opts.length, name + " aynı seçenek iki kez: " + q.opts.map(x => x.x));
    const right = q.opts[q.ans].x;
    if (q.t === 1 || q.t === 3) {
      ok(right === it.w.w, "doğru seçenek kelime değil");
      q.opts.forEach(x => ok(!!M.st(M.BY[x.x]), name + " tanıtılmamış kelime seçenekte: " + x.x));
    }
    if (q.t === 1) {
      q.opts.forEach((x, i) => ok(i === q.ans || M.BY[x.x].o !== it.w.o, name + " dinleme sorusunda sesteş kelime: " + it.w.w + " / " + x.x));
      if (it.pool) it.pool.forEach(y => ok(y.o === it.w.o || q.opts.some(x => x.x === y.w), name + " dinleme sorusunda turun kelimesi yok: " + y.w));
    }
    if (q.t === 6) {
      ok(right === it.w.o, name + " okunuş sorusunun cevabı kelimenin okunuşu değil");
      q.opts.forEach((x, i) => ok(i === q.ans || (x.x !== it.w.o && x.x !== it.w.z), name + " okunuş sorusunda doğru okunuş iki kez: " + it.w.w));
    }
    if (q.t === 2 || q.t === 8) ok(q.opts[q.ans].w === it.w.w && (right === it.w.tr || right === M.trShow(it.w)), "doğru seçenek kelimenin Türkçesi değil");
    if (q.t === 8) {      /* yalnız ses: yazı gösterilmez, sesteş kelimenin Türkçesi seçenek olmaz */
      ok(!q.show && (q.say === it.w.af || q.say === it.w.am), name + " dinleyip anlam sorusunda yazı var ya da ses yok");
      q.opts.forEach((x, i) => ok(i === q.ans || M.BY[x.w].o !== it.w.o, name + " dinleyip anlam sorusunda sesteş kelime: " + it.w.w + " / " + x.w));
    }
    if (q.t === 3) ok(q.tr === M.trShow(it.w), "Türkçeden seçme sorusunda gösterilen Türkçe");
    if (q.t === 2 || q.t === 3 || q.t === 8) {      /* Türkçesi çok yakın kelimeler (x) birbirine seçenek olmamalı */
      const kx = (it.w.x || []).map(l => M.BY[l]).filter(Boolean);
      karSeen += kx.length ? 1 : 0;
      q.opts.forEach(o => ok(!kx.some(y => (q.t !== 3 ? y.w === o.w : y.w === o.x)), name + " yakın anlamlı kelime seçenekte: " + it.w.w + " / " + o.x));
    }
    if (q.t === 4) ok(right === q.k.bl, "boşluk cevabı");
    if (q.t === 5) ok(right === q.k.e, "kalıp cevabı");
  }
  const fm = Object.values(firstMem);
  return {name, log, lostSeen, gotSeen, fallback, revMaxDay, examsDone, lvDone, quits, reviews, reSeen, t6, t8, hatSeen, oldSlots, cover, earliest: fm.length ? Math.min(...fm) : null, M, S, D};
}
function mulberry(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

/* ---------- kullanıcılar ---------- */
const users = [
  runUser("A (hep doğru, günde 1 seviye + seviye tekrarı)", {p: 1, days: 60, seed: 1, review: true}),
  runUser("B (%85 doğru, günde 2 seviye, ara sıra yarıda bırakıyor)", {p: .85, days: 45, seed: 2, lvPerDay: 2, quit: .3}),
  runUser("C (%70 doğru, günlerin %25'ini atlıyor, seviye tekrarı)", {p: .7, days: 60, seed: 3, skip: (d, r) => r() < .25, review: true}),
  runUser("D (%90 doğru, 15. günden sonra 12 gün ara)", {p: .9, days: 60, seed: 4, skip: d => d >= 15 && d < 27}),
  runUser("E (%85 doğru, 3. gün Sayılar bonus seviyesi)", {p: .85, days: 45, seed: 5, bonusDay: 3}),
];
users.forEach(u => {
  const c = u.M.counts();
  const all = u.log.find(r => r[4] >= 30), mem450 = u.log.find(r => r[3] >= 450);
  console.log(`${u.name}: ${u.log.length} çalışılan gün · biten seviye ${u.lvDone} · tanıtılan ${c.intro} · ezber ${c.mem}` + (c.bonusMem ? ` · bonus ezber ${c.bonusMem}` : "")
    + ` · 30 seviye günü ${all ? all[0] + 1 : "-"} · 450 ezber günü ${mem450 ? mem450[0] + 1 : "-"} · en erken ezber ${u.earliest} gün sonra`
    + ` · en çok tekrar/gün ${u.revMaxDay} · sayaç düşmesi ${u.lostSeen} · sınav ${u.examsDone} · yarıda bırakma ${u.quits} · seviye tekrarı ${u.reviews}`
    + ` · turun sonunda yeniden sorulan ${u.reSeen} · okunuş sorusu ${u.t6} · eşleştirmede geri gelen önceki kelime ${u.oldSlots}`
    + ` · seviye içinde geri gelme ${u.cover[0]} / ${u.cover[1]} · tür yedeğe düşme ${u.fallback}`);
});
ok(users[0].earliest === 7, "hep doğru kullanıcıda en erken ezber 7 gün olmalı: " + users[0].earliest);
ok(users[0].lostSeen === 0, "hep doğru kullanıcıda sayaç düşmemeli");
ok(users[0].lvDone === 30 && users[0].log.find(r => r[4] >= 30)[0] === 29, "hep doğru kullanıcı 30 günde 30 seviye bitirmeli");
ok(users.slice(1, 4).every(u => u.lostSeen > 0), "yanlış yapan kullanıcılarda sayaç düşmesi görülmeli");
ok(users[0].examsDone === 10, "hep doğru kullanıcı 9 sınav + büyük sınav çözmeli: " + users[0].examsDone);
ok(users[1].lvDone === 30 && users[1].quits > 3, "günde 2 seviye yapan kullanıcı 30 seviyeyi bitirmeli, yarıda bırakma denenmeli");
ok(users.slice(1).every(u => u.reSeen > 0), "yanlış yapan kullanıcılarda turun sonunda yeniden sorma görülmeli");
ok(users.every(u => u.t6 > 0), "okunuş sorusu hiç çıkmadı");
ok(users.every(u => u.t8 > 50), "dinleyip anlam sorusu (tür 8) yeterince çıkmadı: " + users.map(u => u.t8));
ok(users.every(u => u.hatSeen >= 400) && users[0].hatSeen === 450, "her kelimeye seviyede hatırlama sorusu gelmedi: " + users.map(u => u.hatSeen));      /* yarıda bırakıp süren kullanıcıda önceki turlar sayılmaz */
ok(users.every(u => u.cover[1] > 0 && u.cover[0] / u.cover[1] >= .97), "birikimli tekrarda 1–4. turların kelimeleri seviye içinde geri gelmeli: " + users.map(u => u.cover.join("/")));
ok(users[4].M.counts().bonus.sayilar.mem > 0, "bonus bölüm ilerlemeli");
ok(users[4].M.counts().bonus.gunler.intro === 0, "başlatılmayan bonus bölüm tanıtılmamalı");
ok(users.every(u => u.revMaxDay <= 100), "günde en çok 100 tekrar");
const dRet = users[3].log.find(r => r[0] === 27);
ok(dRet && dRet[4] === users[3].log.find(r => r[0] === 14)[4] + 1, "uzun aradan sonra seviyeye devam edilebilmeli");
console.log("D dönüş günü (27): sorulan tekrar", dRet[1], "· biten seviye", dRet[4]);
console.log("A ilk 10 gün [gün, sorulan tekrar, tanıtılan, ezber, biten seviye]:", JSON.stringify(users[0].log.slice(0, 10)));

/* ---------- eski sürümden geçiş ---------- */
{
  const D = fake(), S = {}, T0 = 20000;
  const W = D.W.filter(x => !x.bs);
  /* eski sürüm: ilk 100 kelime cevaplanmış (kutu ≥ 1), 101–104 yalnız kartı görülmüş (kutu 0); bonus "gunler" başlatılmış, 2 kelimesi cevaplanmış */
  const S0 = {}; W.forEach((x, i) => { if (i < 100) S0[x.w] = {b: 1 + (i % 4), due: T0 + 1, in: T0 - 10 + Math.floor(i / 15), d: [T0 - 3], t3: 1, au: 0, lt: {}, u: 1}; else if (i < 104) S0[x.w] = {b: 0, due: T0, in: T0, d: [], t3: 0, au: 0, lt: {}, u: 1}; });
  const G = D.W.filter(x => x.bs === "gunler"); S0[G[0].w] = {b: 1, due: T0 + 1, in: T0, d: [T0], t3: 0, au: 0, lt: {}, u: 1}; S0[G[1].w] = {b: 1, due: T0 + 1, in: T0, d: [T0], t3: 0, au: 0, lt: {}, u: 1};
  const SS = {w: JSON.parse(JSON.stringify(S0)), xp: 500, gd: [T0 - 1], bs: {gunler: T0}};
  const before = JSON.stringify(SS.w);
  const M = Motor(D, SS, {now: () => BASE + 3 * 86400000});
  ok(JSON.stringify(SS.w) === before, "geçişte kelime kayıtları değişti");
  ok([1, 2, 3, 4, 5, 6].every(g => SS.lv[g] && SS.lv[g].r === 5 && typeof SS.lv[g].d === "number"), "geçişte 1–6. seviyeler (90 kelime) bitmiş sayılmadı: " + JSON.stringify(SS.lv));
  ok(SS.lv[7] && SS.lv[7].r === 3 && SS.lv[7].d === undefined, "geçişte 7. seviyede 10 kelimeden 3 tur bitmiş sayılmadı: " + JSON.stringify(SS.lv[7]));
  ok(!SS.lv[8] && M.current().key === "7", "geçişten sonra sıradaki seviye 7 olmalı");
  ok(SS.lv["b:gunler"] === undefined, "2 kelimesi görülen bonus bölüm (7 kelime → 3+4) tur bitmiş sayılmamalı");
  const L = M.levelLesson("7", "ders");
  ok(L.items[0].k === "card" && L.items[0].w === W[99] && L.items[0].r === 3, "geçişten sonra 7. seviye 4. turdan (91+9 = 100. kelimeden) başlamalı");
  const lv1 = JSON.stringify(SS.lv); Motor(D, SS, {now: () => BASE + 3 * 86400000});
  ok(JSON.stringify(SS.lv) === lv1, "geçiş ikinci açılışta değişiklik yapmamalı");
  /* yeni sistemde başlanmış seviyeye, eski kelimeler yüzünden dokunulmaz (seviye kaydı varsa) */
  const S2 = {w: JSON.parse(JSON.stringify(S0)), lv: {"3": {r: 1}}};
  Motor(D, S2, {now: () => BASE});
  ok(S2.lv["3"].r === 1 && S2.lv["2"].r === 5, "seviye kaydı olan seviyeye geçiş dokunmamalı, olmayana dokunmalı");
}
/* ---------- 04:00 gün değişimi ---------- */
{
  const D = fake(), S = {}; let t = new Date(2027, 0, 5, 3, 59).getTime();
  const M = Motor(D, S, {now: () => t});
  const a = M.today(); t = new Date(2027, 0, 5, 4, 1).getTime(); const b = M.today(); t = new Date(2027, 0, 5, 23, 59).getTime(); const c = M.today();
  t = new Date(2027, 0, 6, 3, 30).getTime(); const d = M.today();
  ok(b === a + 1 && c === b && d === b, "gün 04:00'te değişmeli: " + [a, b, c, d]);
}
/* ---------- yedek birleştirme ---------- */
{
  const u1 = users[1], u2 = users[2];
  const S1 = JSON.parse(JSON.stringify(u1.S)), S2 = JSON.parse(JSON.stringify(u2.S));
  const M1 = Motor(u1.D, S1, {now: () => BASE + 70 * 86400000});
  const ch = M1.merge(S2);
  ok(ch, "birleştirme değişiklik bildirmeli");
  ok(Object.keys(S2.w).every(k => S1.w[k] && S2.w[k].d.every(d => S1.w[k].d.indexOf(d) >= 0)), "birleştirmede doğru günler kaybolmamalı");
  ok(Object.keys(S2.lv).every(k => S1.lv[k] && S1.lv[k].r >= S2.lv[k].r), "birleştirmede seviyeler kaybolmamalı");
  ok(S1.xp === Math.max(u1.S.xp, u2.S.xp), "puan büyük olan");
  ok(!M1.merge(S2), "ikinci birleştirme değişiklik getirmemeli");
  const S3 = {}; const M3 = Motor(u1.D, S3, {now: () => BASE}); M3.merge(JSON.parse(JSON.stringify(u1.S)));
  ok(JSON.stringify(S3.w) === JSON.stringify(u1.S.w) && JSON.stringify(S3.lv) === JSON.stringify(u1.S.lv), "boş telefona yedek aynen gelmeli (seviyeler dahil)");
  /* eski biçim yedek (seviye kaydı yok): seviyeler kelimelerden çıkarılır */
  const old = JSON.parse(JSON.stringify(u1.S)); delete old.lv;
  const S4 = {}; const M4 = Motor(u1.D, S4, {now: () => BASE}); M4.merge(old);
  ok(M4.levels().filter(l => !l.bonus && l.done).length === 30, "eski biçim yedekten seviyeler çıkarılmalı");
}
/* ---------- harf harf okuma (okunuş sorusundaki tuzak) ---------- */
{
  const M = Motor(fake(), {}, {now: () => BASE});
  const ex = {worry: "vori", phone: "fone", know: "knov", business: "busines", check: "çek", through: "trou", since: "sinse"};
  Object.keys(ex).forEach(w => ok(M.harf(w) === ex[w], "harf harf okuma " + w + " → " + M.harf(w)));
  /* gizlenen parantez: yalnız kelimenin kendisi geçen İngilizce parantez */
  const tv = {lot: "çok", there: "orada, oraya / var", see: "görmek / anlamak", much: "çok (miktar) / ne kadar", at: "-de, -da (yer, saat)", he: "o (erkek)", such: "öyle, böyle / çok", guy: "adam (samimi) / arkadaşlar"};
  Object.keys(tv).forEach(w => ok(M.trShow(M.BY[w]) === tv[w], "gösterilen Türkçe " + w + " → " + M.trShow(M.BY[w])));
}
/* ---------- 14 Aralık 2026: tur tekrarı, baştan başlama, günlük hedef, karışık tekrar ---------- */
{
  const D = fake(), S = {}; let day = 0, tick = 0; const rnd = mulberry(7);
  const M = Motor(D, S, {now: () => BASE + day * 86400000 + (tick++ % 3600000), rnd}), MM = M;      /* saat her okunuşta 1 ms ilerler (karışık tekrar sırası için) */
  /* basit oyuncu: wrong(kelime) doğruysa o kelime yanlış cevaplanır; stop: en çok bu kadar öğe */
  const run = (L, wrong, stop, M0) => {
    const M = M0 || MM; let n = 0;
    while (L.k < L.items.length && (stop === undefined || n++ < stop)) {
      const it = L.items[L.k];
      if (it.k === "card") M.introduce(it.w);
      else if (it.k === "m") { const q = M.matchQ(it, L); M.answerMatch(L, it, new Set(q.ws.filter(x => wrong && wrong(x.w)).map(x => x.w))); }
      else { const q = M.question(it); M.answer(L, it, q, !(wrong && wrong(it.w.w))); }
      M.next(L);
    }
    return L;
  };
  const T0 = M.today();
  ok(M.levelLesson("1", "tur", 0) === null, "bitmemiş tur yeniden yapılamamalı");
  ok(M.lesson("serbest").items.length === 0, "hiç kelime öğrenilmeden karışık tekrar boş olmalı");
  /* Seviye 1: 2 tur yap, bırak */
  run(M.levelLesson("1", "ders"), null, 20);
  ok(S.lv["1"].r === 2, "2 tur bitmeliydi: " + S.lv["1"].r);
  ok(!M.goalDone(T0), "yarım seviye günlük hedefi tamamlamamalı");
  ok(M.levelLesson("1", "tur", 2) === null && M.levelLesson("1", "tur", 5) === null && M.levelLesson("1", "tur", -1) === null, "bitmemiş / olmayan tur yeniden yapılamamalı");
  /* biten tek turu yeniden yap */
  const W1 = M.levels().find(l => l.key === "1").ws, R1 = M.rounds(W1);
  const snap = JSON.stringify(S.lv), b0 = W1.slice(0, 6).map(x => M.st(x).b);
  let Lt = M.levelLesson("1", "tur", 1);
  ok(Lt && Lt.single && Lt.ri === 1 && Lt.replay && Lt.newN === 0, "tur tekrarı işaretleri yanlış");
  ok(Lt.items.every(it => it.r === 1) && Lt.items.filter(it => it.k === "card").map(it => it.w.w).join() === R1[1].map(x => x.w).join(), "tur tekrarında yalnız o turun kartları olmalı");
  ok(Lt.items.length === 10 && Lt.items.filter(it => it.k === "q" && !it.hat).length === 3 && Lt.items.filter(it => it.k === "m").length === 1 && Lt.items.slice(7).every(it => it.hat && it.t === 3), "tur tekrarı: 3 kart + 3 telaffuz sorusu + eşleştirme + 3 hatırlama olmalı");
  ok(Lt.items[6].prev.map(x => x.w).join() === R1[0].map(x => x.w).join(), "tur tekrarında eşleştirmeye önceki turun kelimeleri karışmalı");
  run(Lt);
  let lf = M.levelFinish(Lt);
  ok(lf.single && lf.ri === 1 && !lf.first && !lf.goalNew && !M.goalDone(T0), "tek tur tekrarı günlük hedefi tamamlamamalı");
  ok(JSON.stringify(S.lv) === snap, "tur tekrarı seviye kaydını değiştirdi");
  ok(W1.slice(0, 6).every((x, i) => M.st(x).b === b0[i]), "doğru cevaplanan tur tekrarı kutuları değiştirmemeli");
  /* yarıda duran seviyeyi baştan başlat, 1 tur sonra bırak: biten tur sayısı azalmaz */
  let Lb = M.levelLesson("1", "bastan");
  ok(Lb.items[0].r === 0 && Lb.replay && !Lb.was && Lb.r0 === 2 && Lb.newN === 9, "baştan başla: 1. turdan başlamalı, 9 yeni kelime kalmalı: " + Lb.newN);
  run(Lb, null, 10);
  ok(S.lv["1"].r === 2, "baştan başlayıp bırakınca biten tur sayısı azalmamalı: " + S.lv["1"].r);
  ok(M.levelLesson("1", "ders").items[0].r === 2, "baştan başlayıp bıraktıktan sonra “devam” kaldığı turdan sürmeli");
  /* baştan başlayıp sonuna kadar: seviye biter, hedef tamamlanır */
  Lb = run(M.levelLesson("1", "bastan")); lf = M.levelFinish(Lb);
  ok(lf.first && lf.goalNew && M.goalDone(T0) && S.lv["1"].r === 5 && S.lv["1"].d === T0, "baştan başlanan seviye bitince ilk bitiş + hedef sayılmalı");
  ok(M.levelLesson("1", "tur", 4) !== null, "biten seviyenin son turu da yeniden yapılabilmeli");
  /* ertesi gün: yalnız günlük tekrar → hedef tamam (seviye yapmadan) */
  day = 1; let T = M.today();
  ok(!M.goalDone(T) && M.todo(T).rev.length === 15, "ertesi gün 15 tekrar bekliyor olmalı");
  let Lg = M.lesson("gun"); run(Lg, null, 5);
  let f = M.finish(Lg);
  ok(!f.goalNew && !M.goalDone(T), "yarım bırakılan günlük tekrar hedefi tamamlamamalı");
  Lg = run(M.lesson("gun")); f = M.finish(Lg);
  ok(f.goalNew && M.goalDone(T) && M.streak(T) === 2, "günlük tekrarı bitirmek hedefi tamamlamalı ve seriyi sürdürmeli: seri " + M.streak(T));
  ok(!M.finish(M.lesson("gun")).goalNew, "boş günlük tekrar yeniden hedef saymamalı");
  /* karışık tekrar: kutuyu ilerletmez, yanlış kutu 1'e indirir, hedef saymaz; ikinci turda başka kelimeler */
  run(M.levelLesson("2", "ders")); M.levelFinish(M.levelLesson("2", "tekrar"));
  day = 2; T = M.today();
  run(M.lesson("gun"));      /* tekrarlar bitti; hedef bugün günlük tekrardan */
  const due0 = {}, box0 = {}; D.W.forEach(x => { const st = M.st(x); if (st) { due0[x.w] = st.due; box0[x.w] = st.b; } });
  const g0 = S.gd.slice();
  let Lf = M.lesson("serbest");
  ok(Lf.kind === "serbest" && Lf.items.length === 20 && new Set(Lf.items.map(it => it.w.w)).size === 20 && Lf.items.every(it => it.ph === "pr" && M.st(it.w).b >= 1), "karışık tekrar: öğrenilmiş 20 ayrı kelime olmalı: " + Lf.items.length);
  const first20 = new Set(Lf.items.map(it => it.w.w)), bad1 = Lf.items[3].w.w;
  let once = 0; run(Lf, w => w === bad1 && !once++); f = M.finish(Lf);      /* bir kez yanlış; birkaç soru sonra yeniden sorulunca doğru */
  ok(JSON.stringify(S.gd) === JSON.stringify(g0) && !f.goalNew, "karışık tekrar günlük hedefi değiştirmemeli");
  ok([...first20].filter(w => w !== bad1).every(w => M.st(w).b === box0[w] && M.st(w).due === due0[w]), "karışık tekrarda doğru cevap kutuyu / tekrar gününü değiştirmemeli");
  ok(M.st(bad1).b === 1 && M.st(bad1).due === T + 1 && M.st(bad1).lw === T && M.wrongs().some(x => x.w === bad1), "karışık tekrarda yanlış: kutu 1, ertesi gün, Yanlışlarım");
  const Lf2 = M.lesson("serbest"), second = Lf2.items.map(it => it.w.w);
  ok(second.length === 10 + 0 || second.length === 20, "ikinci karışık tur boyu: " + second.length);
  ok(second.filter(w => !first20.has(w)).length === Math.min(20, 30 - 20), "ikinci karışık turda önce hiç sorulmayan kelimeler gelmeli: " + second.filter(w => !first20.has(w)).length);
  /* bitmiş seviyeyi baştan yapmak ve seviye tekrarı: o gün hedef yoksa hedefi tamamlar; yarıda bırakmak seviyeyi bozmaz */
  day = 9; T = M.today();
  ok(!M.goalDone(T), "9. gün başında hedef boş");
  let Lr = M.levelLesson("1", "ders");
  ok(Lr.was && Lr.replay && Lr.items[0].r === 0 && Lr.newN === 0, "bitmiş seviye baştan: was / replay / 0 yeni kelime");
  run(Lr, null, 9); ok(S.lv["1"].r === 5 && S.lv["1"].d === T0 && !M.goalDone(T), "bitmiş seviye baştan yapılırken bırakılınca kayıt aynı kalmalı, hedef sayılmamalı");
  Lr = run(M.levelLesson("1", "ders")); lf = M.levelFinish(Lr);
  ok(!lf.first && lf.was && lf.goalNew && M.goalDone(T) && S.lv["1"].d === T0, "bitmiş seviyeyi baştan sona yeniden yapmak hedefi tamamlamalı, ilk bitiş gününü değiştirmemeli");
  day = 11; T = M.today();
  lf = M.levelFinish(run(M.levelLesson("2", "tekrar")));
  ok(lf.goalNew && M.goalDone(T), "seviye tekrarını bitirmek hedefi tamamlamalı");
  /* bütün seviyeler bitmiş, o gün tekrar yok: hedef yine tamamlanabilmeli (eskiden olanaksızdı) */
  const S9 = {}; let d9 = 0; const M9 = Motor(D, S9, {now: () => BASE + d9 * 86400000, rnd});
  M9.levels().filter(l => !l.bonus).forEach(l => { const L = run(M9.levelLesson(l.key, "ders"), null, undefined, M9); M9.levelFinish(L); });
  d9 = 1; run(M9.lesson("gun"), null, undefined, M9); d9 = 2;      /* 450 kelimenin 100'ü soruldu; 2. gün yine tekrar var */
  ok(M9.current() === null, "30 seviye bitmiş olmalı: " + (M9.current() || {}).key + " " + JSON.stringify(S9.lv[(M9.current() || {}).key]));
  Object.values(S9.w).forEach(st => { st.due = M9.today() + 5; }); S9.pl = {};
  ok(M9.todo().rev.length === 0 && !M9.goalDone(), "bütün seviyeler bitik, tekrar yok, hedef boş");
  lf = M9.levelFinish(run(M9.levelLesson("30", "tekrar"), null, undefined, M9));
  ok(lf.goalNew && M9.goalDone(), "bütün seviyeler bitince de hedef (seviye tekrarıyla) tamamlanabilmeli");
}
if (REAL.W.some(x => x.x)) { ok(karSeen > 0, "yakın anlamlı kelimeler için anlam sorusu hiç denenmedi"); console.log("yakın anlamlı kelimelerde denenen anlam sorusu:", karSeen); }
console.log(`\n${checks} denetim, ${fails} hata`);
process.exit(fails ? 1 : 0);
