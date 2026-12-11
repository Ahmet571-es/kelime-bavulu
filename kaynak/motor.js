/* Kelime Bavulu — öğretim motoru (ekrandan bağımsız; tarayıcıda app.js, denemede node ile kaynak/motortest.js kullanır).
   PLAN.md bölüm 6: kutu sistemi, soru türleri, esnek tempo, "ezberlendi" kuralı, sınavlar, puan / seri / rozet, bonus bölümler.

   Veri (D):
     D.W  kelimeler (yalnız içeriği yazılmış olanlar), tanıtım sırasıyla. Her biri:
          {w, s (sıklık sırası; bonus kelimede 0), g (gün; bonus kelimede 0), bs (bonus bölüm kimliği ya da yok), tr, o (okunuş, düz),
           x (isteğe bağlı: Türkçesi çok yakın kelimeler; anlam sorularında birbirine seçenek olmaz),
           k: [{e (tam cümle), pre, bl (boşluk; yoksa ""), post, t (Türkçesi), alt: [yanlış seçenek…], altl: [seçeneğin kelimesi…], a}], af, am}
     D.B  bonus bölümleri: [{id, ad, n (kelime sayısı)}]
     D.N  toplam ana kelime sayısı (450; hepsinin içeriği henüz yazılmamış olabilir)
   Durum (S, telefonda saklanır):
     S.w[kelime] = {b kutu 0–6, due sonraki soru günü, in tanıtıldığı gün, d [doğru bilindiği günler], t3 Türkçeden İngilizceye doğru (1),
                    au sesle doğru (1), lt {tür: son sorulduğu gün}, lw son yanlış günü, u son değişiklik zamanı (ms)}
     S.xp puan · S.gd [hedefin tamamlandığı günler] · S.pl {g gün, nt yeni kelime hedefi, ex ek yeni kelime, rd bugün cevaplanan tekrar}
     S.ex {sınav no: {b en iyi %, n deneme sayısı, d gün}} · S.bd [rozet kimlikleri] · S.bs {bölüm: başlatıldığı gün}
*/
(function (root) {
"use strict";
const INT = [0, 1, 2, 4, 7, 14, 30];          /* kutu → sonraki soruya kadar gün */
const DAY_SEC = 900, REV_SEC = 7, NEW_SEC = 45, NEW_MAX = 15, REV_CAP = 100, MORE = 5;
const EXAM_EVERY = 50, EXAM_Q = 25, EXAM_OLD = 5, FINAL_Q = 60;
const TYPES = {0: [1, 2], 1: [2, 1, 3], 2: [3, 4, 5], 3: [33, 5, 4, 1]};      /* 3 = Türkçeden seçenekli, 33 = harflerden diz */
const AUDIO_T = {1: 1, 5: 1}, TR2EN_T = {3: 1, 33: 1};

function Motor(D, S, opt) {
  opt = opt || {};
  const now = opt.now || (() => Date.now());
  const rnd = opt.rnd || Math.random;
  const W = D.W, BY = {}; W.forEach((x, i) => { x.i = i; BY[x.w] = x; });
  const MAIN = W.filter(x => !x.bs);
  init();

  function init() {
    S.v = 1; S.w = S.w || {}; S.xp = S.xp || 0; S.gd = S.gd || []; S.pl = S.pl || {}; S.ex = S.ex || {}; S.bd = S.bd || []; S.bs = S.bs || {};
  }
  /* gün: telefonun yerel saatiyle gece 04:00'te değişir */
  function today(ts) {
    ts = ts === undefined ? now() : ts;
    const off = new Date(ts).getTimezoneOffset() * 60000;
    return Math.floor((ts - off - 4 * 3600000) / 86400000);
  }
  const st = w => S.w[w.w || w];
  const shuf = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const pick = a => a[Math.floor(rnd() * a.length)];

  /* ---------- "ezberlendi" kuralı (6.4): 3 farklı gün doğru + Türkçeden İngilizceye doğru + sesle doğru + kutu ≥ 4 ---------- */
  function memo(w) { const s = st(w); return !!s && s.d.length >= 3 && !!s.t3 && !!s.au && s.b >= 4; }
  function status(w) { const s = st(w); return !s ? "yok" : memo(w) ? "ezber" : "ogren"; }
  function counts() {
    let intro = 0, mem = 0, bm = {};
    MAIN.forEach(x => { if (st(x)) { intro++; if (memo(x)) mem++; } });
    D.B.forEach(b => bm[b.id] = {intro: 0, mem: 0, n: W.filter(x => x.bs === b.id).length, N: b.n});
    W.forEach(x => { if (x.bs && st(x)) { bm[x.bs].intro++; if (memo(x)) bm[x.bs].mem++; } });
    const bonusMem = Object.values(bm).reduce((a, b) => a + b.mem, 0);
    return {intro, mem, avail: MAIN.length, N: D.N, bonus: bm, bonusMem, bonusN: D.B.reduce((a, b) => a + b.n, 0)};
  }

  /* ---------- günlük plan ve esnek tempo (6.3) ---------- */
  const isDue = (x, T) => { const s = st(x); return s && s.b >= 1 && s.due <= T && (!x.bs || S.bs[x.bs] !== undefined); };
  function dueList(T) {
    return W.filter(x => isDue(x, T)).sort((a, b) => (st(a).due - st(b).due) || (st(a).b - st(b).b) || (a.i - b.i));
  }
  const introducedOn = (T, bonus) => W.filter(x => !!x.bs === !!bonus && st(x) && st(x).in === T).length;
  const nextNew = (list, n) => list.filter(x => !st(x)).slice(0, Math.max(0, n));
  function plan(T) {
    T = T === undefined ? today() : T;
    if (S.pl.g !== T) {
      /* yeni kelime sayısı, bekleyen tekrarların HEPSİNE göre hesaplanır (yığılma varsa yeni kelime gelmez); sorulacak tekrar en çok REV_CAP */
      const ra = dueList(T).length + W.filter(x => st(x) && st(x).b === 0).length, rev = Math.min(REV_CAP, ra);
      let nt = NEW_MAX;
      while (nt > 0 && ra * REV_SEC + nt * NEW_SEC > DAY_SEC) nt--;
      /* bonus bölümlerin yeni kelimeleri 15'lik sınıra sayılmaz ama süre sınırına sayılır: kalan süre kadar (gün başında bir kez hesaplanır) */
      const bn = Math.max(0, Math.floor((DAY_SEC - rev * REV_SEC - nt * NEW_SEC) / NEW_SEC));
      S.pl = {g: T, nt, bn, ex: 0, rd: 0, r0: rev, ra};
    }
    return S.pl;
  }
  /* bugün daha yapılacaklar */
  function todo(T) {
    T = T === undefined ? today() : T;
    const p = plan(T), due = dueList(T);
    const rev = due.slice(0, Math.max(0, REV_CAP - p.rd));
    const left0 = W.filter(x => st(x) && st(x).b === 0 && (!x.bs || S.bs[x.bs] !== undefined));
    const nMain = Math.max(0, p.nt + p.ex - introducedOn(T, false));
    const fresh = nextNew(MAIN, nMain);
    let room = Math.max(0, (p.bn || 0) - introducedOn(T, true)), bonus = [];
    D.B.forEach(b => {
      if (S.bs[b.id] === undefined) return;
      const add = nextNew(W.filter(x => x.bs === b.id), room);
      bonus = bonus.concat(add); room -= add.length;
    });
    const nw = left0.concat(fresh, bonus);
    return {rev, nw, sec: rev.length * REV_SEC + nw.length * NEW_SEC, more: nextNew(MAIN, MORE).length};
  }
  function goalDone(T) { return S.gd.indexOf(T === undefined ? today() : T) >= 0; }
  function streak(T) {
    T = T === undefined ? today() : T;
    const g = new Set(S.gd); let d = g.has(T) ? T : T - 1, n = 0;
    while (g.has(d)) { n++; d--; }
    return n;
  }

  /* ---------- ders kurulumu ---------- */
  /* kind: "gun" (bugünün dersi) | "ek" (5 yeni kelime daha) | "bonus" (bölümü başlat; arg = bölüm) | "yanlis" (Yanlışlarım çalışması) */
  function lesson(kind, arg) {
    const T = today(), p = plan(T);
    let rev = [], nw = [];
    if (kind === "gun") { const t = todo(T); rev = t.rev; nw = t.nw; }
    else if (kind === "ek") { p.ex += MORE; nw = nextNew(MAIN, MORE); }
    else if (kind === "bonus") { if (S.bs[arg] === undefined) S.bs[arg] = T; nw = nextNew(W.filter(x => x.bs === arg), 4); }
    else if (kind === "yanlis") rev = wrongs().slice(0, 30);
    const items = [];
    const revItems = shuf(rev.slice(0, 12)).concat(rev.slice(12));      /* en gecikmişler önde, ilk parça karışık */
    revItems.forEach(x => items.push({k: "q", w: x, ph: kind === "yanlis" ? "pr" : "rev"}));
    /* yeni kelimeler: 4'lü (sonra 3'lü) gruplar hâlinde kart, ardından gruptaki her kelimeye iki kolay soru (tür 1 ve 2) */
    let i = 0, size = 4;
    while (i < nw.length) {
      const g = nw.slice(i, i + size); i += size; size = 3;
      g.forEach(x => items.push({k: "card", w: x}));
      const qs = [];
      shuf(g).forEach(x => qs.push({k: "q", w: x, ph: "n1", t: 1}));
      shuf(g).forEach(x => qs.push({k: "q", w: x, ph: "n2", t: 2}));
      spread(qs).forEach(q => items.push(q));
    }
    spread(shuf(nw).map(x => ({k: "q", w: x, ph: "end", t: rnd() < .5 ? 1 : 2}))).forEach(q => items.push(q));
    return {kind, arg, T, items, k: 0, ok: 0, bad: 0, xp: 0, newN: nw.length, revN: rev.length, memo0: counts().mem + counts().bonusMem, done: false};
  }
  /* aynı kelime art arda gelmesin */
  function spread(qs) {
    for (let i = 1; i < qs.length; i++) if (qs[i].w === qs[i - 1].w) {
      const j = qs.findIndex((q, k) => k > i && q.w !== qs[i - 1].w && (!qs[k + 1] || qs[k + 1].w !== qs[i].w));
      if (j > 0) [qs[i], qs[j]] = [qs[j], qs[i]];
    }
    return qs;
  }
  /* kart gösterilince kelime tanıtılmış sayılır */
  function introduce(x) {
    const T = today();
    if (!st(x)) S.w[x.w] = {b: 0, due: T, in: T, d: [], t3: 0, au: 0, lt: {}, u: now()};
  }

  /* ---------- soru türü seçimi (6.2) ---------- */
  function chooseType(x, ph) {
    const s = st(x), b = Math.min(3, s ? s.b : 0);
    let list = TYPES[ph === "n1" || ph === "n2" || ph === "end" ? 0 : b].slice();
    if (s && s.b >= 1) {      /* eksik şart varsa eksik tür zorla seçilir (6.4) */
      if (!s.t3) list = b >= 3 ? [33, 3] : [3];
      else if (!s.au) list = [b >= 2 ? 5 : 1, 1];
    }
    if (list.length > 1) {      /* en uzun süredir sorulmayan tür öne geçer */
      const lt = (s && s.lt) || {};
      list = list.map((t, k) => [t, lt[t] === undefined ? -1e9 + k : lt[t] * 10 + k]).sort((a, c) => a[1] - c[1]).map(a => a[0]);
    }
    return list;
  }
  function question(it) {
    const tries = it.t ? [it.t] : chooseType(it.w, it.ph);
    const all = tries.concat(tries.indexOf(33) >= 0 ? [3] : [], [1, 2, 3, 5, 4]);
    for (const t of all) { const q = make(it.w, t, it.ph === "ex"); if (q) return q; }
    return make(it.w, 2, false) || make(it.w, 1, false);
  }

  /* ---------- soru üretimi ---------- */
  const intro = () => W.filter(x => !!st(x));
  function lev(a, b) {
    const m = a.length, n = b.length, d = []; for (let i = 0; i <= m; i++) { d[i] = [i]; }
    for (let j = 1; j <= n; j++) d[0][j] = j;
    for (let i = 1; i <= m; i++) for (let j = 1; j <= n; j++) d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    return d[m][n];
  }
  /* yanlış seçenek kelimeleri: tanıtılmış kelimelerden, mümkünse aynı bölümden, mümkünse ses/yazım bakımından benzer */
  function others(x, n, by) {
    let pool = intro().filter(y => y !== x);
    /* Türkçesi çok yakın kelimeler (x.x; ör. yes / yeah) anlam sorularında birbirine seçenek olmaz: iki doğru cevap çıkmasın */
    if (by === "tr" || by === "w") pool = pool.filter(y => !(x.x && x.x.indexOf(y.w) >= 0) && !(y.x && y.x.indexOf(x.w) >= 0));
    const same = pool.filter(y => (y.bs || "") === (x.bs || ""));
    if (same.length >= n) pool = same;
    if (by === "tr") pool = pool.filter(y => y.tr !== x.tr);
    if (by === "o" || by === "w") {
      const key = y => by === "o" ? y.o : y.w.toLowerCase();
      const sc = pool.map(y => [y, lev(key(x), key(y)) + rnd() * 1.5]).sort((a, b) => a[1] - b[1]);
      pool = shuf(sc.slice(0, Math.max(n + 2, 5)).map(a => a[0]));
    } else pool = shuf(pool);
    return pool.slice(0, n);
  }
  const opts = (right, wrong) => { const o = shuf([right].concat(wrong)); return {opts: o, ans: o.indexOf(right)}; };
  function make(x, t, exam) {
    const wo = y => ({x: y.w});
    if (t === 1) {      /* dinle, doğru kelimeyi seç */
      const ot = others(x, 3, "o"); if (ot.length < 1) return null;
      const r = opts(wo(x), ot.map(wo));
      return {t, w: x, say: pick([x.af, x.am]), after: null, opts: r.opts, ans: r.ans, label: "Dinle ve doğru kelimeyi seç"};
    }
    if (t === 2) {      /* İngilizceyi gör ve duy, Türkçesini seç */
      const ot = others(x, 3, "tr"); if (ot.length < 1) return null;
      const r = opts({x: x.tr}, ot.map(y => ({x: y.tr})));
      return {t, w: x, say: x.af, show: x.w, opts: r.opts, ans: r.ans, label: "Türkçesi hangisi?"};
    }
    if (t === 3) {      /* Türkçeyi gör, İngilizcesini seç */
      const ot = others(x, 3, "w").filter(y => y.tr !== x.tr); if (ot.length < 1) return null;
      const r = opts(wo(x), ot.map(wo));
      return {t, w: x, tr: x.tr, after: x.af, opts: r.opts, ans: r.ans, label: "İngilizcesi hangisi?"};
    }
    if (t === 33) {      /* Türkçeyi gör, İngilizcesini harflerden diz */
      const word = x.w;
      if (word.replace(/[^A-Za-z]/g, "").length < 2) return null;
      const letters = word.split("");
      const extra = "etaonisrhldcum".split("").filter(c => word.toLowerCase().indexOf(c) < 0);
      const ex = word.length >= 3 ? shuf(extra).slice(0, 2) : shuf(extra).slice(0, 1);
      let tiles = shuf(letters.concat(ex));
      if (tiles.join("") === word) tiles = tiles.reverse();
      return {t, w: x, tr: x.tr, after: x.af, tiles, target: word, label: "İngilizcesini harflerden diz"};
    }
    if (t === 4) {      /* kalıptaki boşluğu doldur */
      const ks = shuf(x.k.filter(k => k.bl));
      for (const k of ks) {
        const alt = k.alt.filter((a, i) => { const l = k.altl[i]; return l === x.w || (BY[l] && st(BY[l])); });
        if (alt.length < 2) continue;
        const r = opts({x: k.bl}, alt.slice(0, 2).map(a => ({x: a})));
        return {t, w: x, k, after: k.a, opts: r.opts, ans: r.ans, label: "Boşluğu doldur"};
      }
      return null;
    }
    if (t === 5) {      /* duyduğun kalıbı seç */
      if (!x.k.length) return null;
      const k = pick(x.k), n = k.e.split(" ").length;
      let pool = []; intro().forEach(y => { if (y !== x) y.k.forEach(kk => { if (kk.e !== k.e) pool.push(kk); }); });
      if (pool.length < 2) return null;
      pool = shuf(pool).sort((a, b) => Math.abs(a.e.split(" ").length - n) - Math.abs(b.e.split(" ").length - n));
      const r = opts({x: k.e, k}, pool.slice(0, 2).map(kk => ({x: kk.e, k: kk})));
      return {t, w: x, k, say: k.a, opts: r.opts, ans: r.ans, label: "Duyduğun cümle hangisi?"};
    }
    return null;
  }

  /* ---------- cevap ---------- */
  /* ph: "n1" / "n2" (yeni kelimenin ilk soruları), "end" (dersin sonundaki son soru), "rev" (tekrar), "re" (yanlıştan sonra yeniden),
         "ex" (sınav), "pr" (Yanlışlarım çalışması) */
  function answer(L, it, q, ok) {
    const T = today(), x = it.w, s = st(x) || (introduce(x), st(x));
    const was = memo(x), wasB = memo(x) && x.bs;
    s.lt[q.t] = T; s.u = now();
    if (ok) {
      if (s.d.indexOf(T) < 0) s.d.push(T);
      if (TR2EN_T[q.t]) s.t3 = 1;
      if (AUDIO_T[q.t]) s.au = 1;
      S.xp += it.ph === "ex" ? 20 : 10; L.xp += it.ph === "ex" ? 20 : 10; L.ok++;
    } else L.bad++;
    if (it.ph === "rev") {
      S.pl.rd = (S.pl.g === T ? S.pl.rd : 0) + 1;
      if (ok) { s.b = Math.min(6, s.b + 1); s.due = T + INT[s.b]; }
      else { s.b = 1; s.due = T + 1; s.lw = T; }
    } else if (it.ph === "end") {
      s.b = 1; s.due = T + 1; if (!ok) s.lw = T;
    } else if (it.ph === "ex" || it.ph === "pr") {
      if (!ok) { s.b = 1; s.due = T + 1; s.lw = T; }
    } else if (!ok && s.b > 1) { s.b = 1; s.due = T + 1; s.lw = T; }
    if (!ok && it.ph !== "ex") {      /* yanlış: aynı derste 3–5 soru sonra yeniden */
      const pos = Math.min(L.items.length, L.k + 4 + Math.floor(rnd() * 3));
      L.items.splice(pos, 0, {k: "q", w: x, ph: "re"});
    }
    const lost = was && !memo(x), got = !was && memo(x);
    return {lost, got, badges: badges()};
  }
  function finish(L) {
    L.done = true;
    const T = today();
    if (L.kind === "gun" || L.kind === "ek") {
      const t = todo(T);
      if (!t.rev.length && !t.nw.length && S.gd.indexOf(T) < 0) S.gd.push(T);
    }
    return {goal: goalDone(T), streak: streak(T), mem: counts().mem + counts().bonusMem - L.memo0, tomorrow: dueList(T + 1).length};
  }

  /* ---------- Yanlışlarım: son yanlış yapılan ve hâlâ kutu 1–2'deki kelimeler ---------- */
  function wrongs() {
    return W.filter(x => { const s = st(x); return s && s.lw !== undefined && s.b <= 2; }).sort((a, b) => st(b).lw - st(a).lw);
  }

  /* ---------- sınavlar (6.5): her 50 yeni kelimede bir; sonda büyük sınav ---------- */
  function exams() {
    const c = counts(), out = [];
    for (let n = 1; n * EXAM_EVERY <= D.N; n++) out.push({n, from: (n - 1) * EXAM_EVERY + 1, to: n * EXAM_EVERY, q: EXAM_Q, open: c.intro >= n * EXAM_EVERY, r: S.ex[n] || null});
    out.push({n: 99, from: 1, to: D.N, q: FINAL_Q, open: c.intro >= D.N, r: S.ex[99] || null, big: true});
    return out;
  }
  function exam(n) {
    const T = today(), types = [1, 2, 3, 33, 4, 5];
    let ws;
    if (n === 99) ws = shuf(MAIN.filter(x => st(x))).slice(0, FINAL_Q);
    else {
      const block = MAIN.slice((n - 1) * EXAM_EVERY, n * EXAM_EVERY).filter(x => st(x));
      const old = MAIN.slice(0, (n - 1) * EXAM_EVERY).filter(x => st(x));
      const o = shuf(old).slice(0, EXAM_OLD);
      ws = shuf(block).slice(0, EXAM_Q - o.length).concat(o);
    }
    const tt = shuf(types);
    const items = shuf(ws).map((x, i) => ({k: "q", w: x, ph: "ex", t: tt[i % tt.length]}));
    return {kind: "sinav", arg: n, T, items, k: 0, ok: 0, bad: 0, xp: 0, wrong: [], newN: 0, revN: 0, memo0: counts().mem + counts().bonusMem, done: false};
  }
  function examFinish(L) {
    L.done = true;
    const n = L.arg, pc = Math.round(100 * L.ok / Math.max(1, L.ok + L.bad)), r = S.ex[n] || {b: 0, n: 0};
    S.ex[n] = {b: Math.max(r.b, pc), n: r.n + 1, d: today()};
    return {pc, badges: badges()};
  }

  /* ---------- rozetler (6.6) ---------- */
  function badgeList() {
    const out = [];
    for (let m = 50; m <= D.N; m += 50) out.push({id: "m" + m, ic: "🧳", ad: m + " kelime", ac: m + " kelime ezberledin"});
    exams().forEach(e => out.push({id: "s" + e.n, ic: e.big ? "🏆" : "🎓", ad: e.big ? "Büyük sınav" : e.n + ". sınav", ac: (e.big ? "Büyük sınavı" : e.n + ". sınavı") + " %80 ve üstüyle geçtin"}));
    return out;
  }
  function badges() {
    const c = counts(), got = [];
    const add = id => { if (S.bd.indexOf(id) < 0) { S.bd.push(id); got.push(id); } };
    for (let m = 50; m <= c.mem; m += 50) add("m" + m);
    Object.keys(S.ex).forEach(n => { if (S.ex[n].b >= 80) add("s" + n); });
    return got;
  }

  /* ---------- ilerleme yedeği: birleştirme (hiçbir şey silinmez) ---------- */
  function merge(o) {
    let ch = false;
    Object.keys(o.w || {}).forEach(k => {
      const a = S.w[k], b = o.w[k];
      if (!b || typeof b.b !== "number") return;
      if (!a) { S.w[k] = JSON.parse(JSON.stringify(b)); ch = true; return; }
      const d = Array.from(new Set(a.d.concat(b.d || []))).sort((x, y) => x - y);
      const base = (b.u || 0) > (a.u || 0) ? b : a;
      const n = {b: base.b, due: base.due, in: Math.min(a.in, b.in === undefined ? a.in : b.in), d, t3: a.t3 || b.t3 ? 1 : 0, au: a.au || b.au ? 1 : 0,
                 lt: Object.assign({}, a.lt, b.lt, base.lt), u: Math.max(a.u || 0, b.u || 0)};
      if (base.lw !== undefined) n.lw = base.lw;
      if (JSON.stringify(n) !== JSON.stringify(a)) { S.w[k] = n; ch = true; }
    });
    if ((o.xp || 0) > S.xp) { S.xp = o.xp; ch = true; }
    (o.gd || []).forEach(g => { if (S.gd.indexOf(g) < 0) { S.gd.push(g); ch = true; } });
    S.gd.sort((a, b) => a - b);
    Object.keys(o.ex || {}).forEach(n => { const a = S.ex[n], b = o.ex[n]; if (!a || b.b > a.b || b.n > a.n) { S.ex[n] = {b: Math.max(b.b, a ? a.b : 0), n: Math.max(b.n, a ? a.n : 0), d: Math.max(b.d || 0, a ? a.d : 0)}; ch = true; } });
    (o.bd || []).forEach(b => { if (S.bd.indexOf(b) < 0) { S.bd.push(b); ch = true; } });
    Object.keys(o.bs || {}).forEach(b => { if (S.bs[b] === undefined || o.bs[b] < S.bs[b]) { S.bs[b] = o.bs[b]; ch = true; } });
    return ch;
  }

  return {today, plan, todo, lesson, question, introduce, answer, finish, exams, exam, examFinish, memo, status, counts, streak, goalDone,
          wrongs, badgeList, badges, merge, dueList, chooseType, make, st, BY, INT, consts: {DAY_SEC, REV_SEC, NEW_SEC, NEW_MAX, REV_CAP, MORE}};
}
if (typeof module !== "undefined" && module.exports) module.exports = Motor; else root.Motor = Motor;
})(this);
