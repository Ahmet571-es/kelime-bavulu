#!/usr/bin/env node
/* Motor benzetimi (PLAN.md 8.2): 450 kelimelik sahte veriyle (yazılmış gerçek içerik 450'ye varana kadar çoğaltılarak) farklı kullanıcılar 40+ gün çalıştırılır.
   Denetlenenler: kutular ve aralıklar, "ezberlendi" kuralı ve sayaç düşmesi, esnek tempo (15 dk sınırı, en çok 100 tekrar), soru türleri ve
   seçeneklerin doğruluğu, yanlıştan sonra yeniden sorma, sınavların açılması ve kuralları, bonus bölümler, 04:00 gün değişimi, yedek birleştirme.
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
    x.w = b.id + j; x.s = 0; x.g = 0; x.bs = b.id; delete x.x; x.tr = b.ad + " " + j; x.af = 30000 + bi * 2; x.am = 30001 + bi * 2; x.k.forEach((k, kk) => { k.e = k.e + " b" + bi; k.a = 40000 + bi * 2 + kk; k.altl = k.altl.map(() => x.w); }); W.push(x); } });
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
  let lostSeen = 0, gotSeen = 0, typeBad = 0, fallback = 0, maxDayItems = 0, revMaxDay = 0, examsDone = 0;
  for (day = 0; day < o.days; day++) {
    if (o.skip && o.skip(day, rnd)) continue;
    const T = M.today(), p = M.plan(T);
    ok(p.nt >= 0 && p.nt <= 15, name + " nt aralık dışı " + p.nt);
    ok(p.nt === 0 || p.ra * 7 + p.nt * 45 <= 900, name + " tempo süresi aşıldı");
    ok(p.nt === 15 || p.ra * 7 + (p.nt + 1) * 45 > 900, name + " tempo gereksiz düşük");
    if (o.bonusDay === day) { const L0 = M.lesson("bonus", "sayilar"); play(L0); }
    const L = M.lesson("gun");
    let rev = 0;
    play(L, it => { if (it.ph === "rev") rev++; });
    if (L.items.length) M.finish(L);
    ok(rev <= 100, name + " günde 100'den çok tekrar: " + rev);
    revMaxDay = Math.max(revMaxDay, rev); maxDayItems = Math.max(maxDayItems, L.items.length);
    const t = M.todo(T);
    ok(t.rev.length === 0 && t.nw.length === 0, name + " ders bitti ama yapılacak kaldı (gün " + day + ")");
    ok(M.goalDone(T), name + " hedef işaretlenmedi");
    if (o.more && day % 3 === 0 && t.more) { const L2 = M.lesson("ek"); play(L2); M.finish(L2); }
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
    log.push([day, p.nt, p.r0, rev, c.intro, c.mem]);
  }
  function play(L, cb) {
    while (L.k < L.items.length) {
      const it = L.items[L.k];
      if (it.k === "card") { M.introduce(it.w); L.k++; continue; }
      if (cb) cb(it);
      const q = M.question(it); checkQ(q, it, false);
      const s0 = JSON.parse(JSON.stringify(M.st(it.w))), was = M.memo(it.w), mem0 = M.counts().mem;
      const good = rnd() < o.p, len0 = L.items.length;
      const r = M.answer(L, it, q, good);
      const s = M.st(it.w), T = M.today();
      ok(s.b >= 0 && s.b <= 6, "kutu aralık dışı");
      if (it.ph === "rev") {
        if (good) ok(s.b === Math.min(6, s0.b + 1) && s.due === T + M.INT[s.b], name + " doğru tekrarda kutu/aralık yanlış");
        else ok(s.b === 1 && s.due === T + 1, name + " yanlış tekrarda kutu 1 / yarın değil");
      }
      if (it.ph === "end") ok(s.b === 1 && s.due === T + 1, name + " yeni kelime ders sonunda kutu 1'e geçmedi");
      if (!good) ok(L.items.length === len0 + 1 && L.items.slice(L.k + 4, L.k + 7).some(x => x.w === it.w && x.ph === "re") || L.items.length - L.k < 6, name + " yanlıştan sonra 3–5 soru sonra yeniden sorulmadı");
      if (was && !good && !it.w.bs) { ok(r.lost && M.counts().mem === mem0 - 1, name + " ezberlenmiş kelime yanlışta sayaç 1 düşmedi"); lostSeen++; }
      if (r.got) { gotSeen++; if (firstMem[it.w.w] === undefined) firstMem[it.w.w] = T - s.in; }
      ok(M.memo(it.w) === (s.d.length >= 3 && !!s.t3 && !!s.au && s.b >= 4), "ezber kuralı");
      L.k++;
    }
  }
  function checkQ(q, it, exam) {
    ok(!!q, name + " soru üretilemedi " + it.w.w);
    if (!q) return;
    const s = M.st(it.w), b = s ? Math.min(3, s.b) : 0;
    const allowed = it.t ? [it.t] : exam ? [1, 2, 3, 33, 4, 5] : ({0: [1, 2], 1: [2, 1, 3], 2: [3, 4, 5], 3: [33, 5, 4, 1]})[["n1", "n2", "end"].indexOf(it.ph) >= 0 ? 0 : b];
    if (allowed.indexOf(q.t) < 0) { fallback++; }
    if (q.t === 33) { ok(q.tiles.slice().sort().join("").indexOf("") >= 0 && q.target === it.w.w, "diz hedefi"); return; }
    ok(q.opts.length >= 2 && q.ans >= 0 && q.ans < q.opts.length, name + " seçenek sayısı/cevap");
    ok(new Set(q.opts.map(x => x.x)).size === q.opts.length, name + " aynı seçenek iki kez: " + q.opts.map(x => x.x));
    const right = q.opts[q.ans].x;
    if (q.t === 1 || q.t === 3) {
      ok(right === it.w.w, "doğru seçenek kelime değil");
      q.opts.forEach(x => ok(!!M.st(M.BY[x.x]), name + " tanıtılmamış kelime seçenekte: " + x.x));
    }
    if (q.t === 2) ok(right === it.w.tr, "doğru seçenek Türkçe değil");
    if (q.t === 2 || q.t === 3) {      /* Türkçesi çok yakın kelimeler (x) birbirine seçenek olmamalı */
      const kx = (it.w.x || []).map(l => M.BY[l]).filter(Boolean);
      karSeen += kx.length ? 1 : 0;
      q.opts.forEach(o => ok(!kx.some(y => (q.t === 2 ? y.tr : y.w) === o.x), name + " yakın anlamlı kelime seçenekte: " + it.w.w + " / " + o.x));
    }
    if (q.t === 4) ok(right === q.k.bl, "boşluk cevabı");
    if (q.t === 5) ok(right === q.k.e, "kalıp cevabı");
  }
  const fm = Object.values(firstMem);
  return {name, log, lostSeen, gotSeen, fallback, maxDayItems, revMaxDay, examsDone, earliest: fm.length ? Math.min(...fm) : null, M, S, D};
}
function mulberry(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }

/* ---------- kullanıcılar ---------- */
const users = [
  runUser("A (hep doğru, her gün)", {p: 1, days: 60, seed: 1}),
  runUser("B (%85 doğru, her gün, ara sıra +5)", {p: .85, days: 60, seed: 2, more: true}),
  runUser("C (%70 doğru, günlerin %25'ini atlıyor)", {p: .7, days: 60, seed: 3, skip: (d, r) => r() < .25}),
  runUser("D (%90 doğru, 15. günden sonra 12 gün ara)", {p: .9, days: 60, seed: 4, skip: d => d >= 15 && d < 27}),
  runUser("E (%85 doğru, 3. gün Sayılar bölümünü başlatıyor)", {p: .85, days: 45, seed: 5, bonusDay: 3}),
];
users.forEach(u => {
  const last = u.log[u.log.length - 1], c = u.M.counts();
  const all450 = u.log.find(r => r[4] >= 450), mem450 = u.log.find(r => r[5] >= 450);
  console.log(`${u.name}: ${u.log.length} çalışılan gün · tanıtılan ${c.intro} · ezber ${c.mem}` + (c.bonusMem ? ` · bonus ezber ${c.bonusMem}` : "")
    + ` · 450'ye ulaşma günü ${all450 ? all450[0] + 1 : "-"} · 450 ezber günü ${mem450 ? mem450[0] + 1 : "-"} · en erken ezber ${u.earliest} gün sonra`
    + ` · en çok tekrar/gün ${u.revMaxDay} · sayaç düşmesi ${u.lostSeen} · sınav ${u.examsDone} · tür yedeğe düşme ${u.fallback}`);
});
/* hep doğru kullanıcı: en erken ezber tam 7 gün sonra (PLAN 6.4: tanıtıldığı gün + 1 + 3 + 7) */
ok(users[0].earliest === 7, "hep doğru kullanıcıda en erken ezber 7 gün olmalı: " + users[0].earliest);
ok(users[0].lostSeen === 0, "hep doğru kullanıcıda sayaç düşmemeli");
ok(users.slice(1, 4).every(u => u.lostSeen > 0), "yanlış yapan kullanıcılarda sayaç düşmesi görülmeli");
ok(users[0].examsDone === 10, "hep doğru kullanıcı 9 sınav + büyük sınav çözmeli: " + users[0].examsDone);
ok(users[4].M.counts().bonus.sayilar.mem > 0, "bonus bölüm ilerlemeli");
ok(users[4].M.counts().bonus.gunler.intro === 0, "başlatılmayan bonus bölüm tanıtılmamalı");
/* tempo: D kullanıcısı aradan sonra yeni kelime almamalı (tekrar yığını) */
const dRet = users[3].log.find(r => r[0] === 27);
ok(dRet && dRet[1] === 0, "uzun aradan sonra yeni kelime sayısı düşmeli: " + (dRet && dRet[1]));
console.log("D dönüş günü (27): yeni hedef", dRet[1], "· sorulacak tekrar", dRet[2], "· o gün sorulan tekrar", dRet[3]);
console.log("A ilk 10 gün [gün, yeni hedef, tekrar, sorulan tekrar, tanıtılan, ezber]:", JSON.stringify(users[0].log.slice(0, 10)));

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
  ok(S1.xp === Math.max(u1.S.xp, u2.S.xp), "puan büyük olan");
  ok(!M1.merge(S2), "ikinci birleştirme değişiklik getirmemeli");
  const S3 = {}; const M3 = Motor(u1.D, S3, {now: () => BASE}); M3.merge(JSON.parse(JSON.stringify(u1.S)));
  ok(JSON.stringify(S3.w) === JSON.stringify(u1.S.w), "boş telefona yedek aynen gelmeli");
}
if (REAL.W.some(x => x.x)) { ok(karSeen > 0, "yakın anlamlı kelimeler için anlam sorusu hiç denenmedi"); console.log("yakın anlamlı kelimelerde denenen anlam sorusu:", karSeen); }
console.log(`\n${checks} denetim, ${fails} hata`);
process.exit(fails ? 1 : 0);
