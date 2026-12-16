/* Kelime Bavulu — öğretim motoru (ekrandan bağımsız; tarayıcıda app.js, denemede node ile kaynak/motortest.js kullanır).
   PLAN.md bölüm 6: kutu sistemi, soru türleri, "ezberlendi" kuralı, sınavlar, puan / seri / rozet, bonus bölümler.
   SEVİYE DÜZENİ (12 Aralık 2026, Mehmet'in isteği; PLAN.md bölüm 6.8): yeni kelimeler yalnız seviyelerle gelir. Her seviye bir günün
   15 kelimesi; 3'er kelimelik turlar: 3 kart → her kelimeye bir telaffuz sorusu (sırayla ses / okunuş) → eşleştirme (İngilizce ↔
   Türkçe). 2. turdan itibaren eşleştirmeye önceki turlardan 3 kelime karışır (birikimli tekrar; o ana kadar en az tekrar edilmiş olanlar,
   eşitlikte bu seviyede yanlış yapılanlar önce). Yanlış yapılan kelime turun sonunda bir kez daha sorulur. Seviye sonunda isteğe bağlı "15 kelimeyi tekrar et". Seviyeler
   sırayla açılır, günde istediği kadar seviye yapılır; günlük hedef 1 seviye. Eski günlük tekrar (kutu sistemi) "Günlük tekrar" olarak
   kaldı: yalnız zamanı gelen tekrarları sorar, yeni kelime getirmez. Eski sürümde başlanmış kelimelerden seviye ilerlemesi çıkarılır.

   Veri (D):
     D.W  kelimeler (yalnız içeriği yazılmış olanlar), tanıtım sırasıyla. Her biri:
          {w, s (sıklık sırası; bonus kelimede 0), g (gün; bonus kelimede 0), bs (bonus bölüm kimliği ya da yok), tr, o (okunuş, düz),
           x (isteğe bağlı: Türkçesi çok yakın kelimeler; anlam sorularında birbirine seçenek olmaz),
           k: [{e (tam cümle), pre, bl (boşluk; yoksa ""), post, t (Türkçesi), alt: [yanlış seçenek…], altl: [seçeneğin kelimesi…], a}], af, am}
     D.B  bonus bölümleri: [{id, ad, n (kelime sayısı)}]
     D.N  toplam ana kelime sayısı (16 Aralık 2026'dan beri 540: 450 sıklık + 60 günlük hayat + 30 "en çok lazım olan")
   Durum (S, telefonda saklanır):
     S.w[kelime] = {b kutu 0–6, due sonraki soru günü, in tanıtıldığı gün, d [doğru bilindiği günler], t3 Türkçeden İngilizceye doğru (1),
                    au sesle doğru (1), lt {tür: son sorulduğu gün}, lw son yanlış günü, u son değişiklik zamanı (ms)}
     S.xp puan · S.gd [hedefin tamamlandığı günler] · S.pl {g gün, nt yeni kelime hedefi, ex ek yeni kelime, rd bugün cevaplanan tekrar}
     S.ex {sınav no: {b en iyi %, n deneme sayısı, d gün}} · S.bd [rozet kimlikleri] · S.bs {bölüm: başlatıldığı gün}
     S.lv {seviye anahtarı ("1"…"30", bonus için "b:<bölüm>"): {r biten tur sayısı, d ilk bitirildiği gün}}

   14 Aralık 2026 (Mehmet: "tamamen ezber odaklı olsun; isteyen bitirdiği bölümü tekrardan yapabilsin"):
   - Biten her TUR tek başına yeniden yapılabilir (levelLesson(key, "tur", turNo)); yarıda duran seviye baştan da yapılabilir
     (levelLesson(key, "bastan")). İkisi de seviye kaydını azaltmaz.
   - Günlük hedef: bir seviyeyi bitirmek (yeni ya da baştan), seviye tekrarını bitirmek YA DA günlük tekrarı bitirmek. Eskiden yalnız yeni
     seviye sayılıyordu; yalnız tekrar yapan kişinin serisi bozuluyor, bütün seviyeler bitip o gün tekrar da yoksa hedef hiç tamamlanamıyordu.
   - "Karışık tekrar" (lesson("serbest")): zamanı gelen tekrar yokken, öğrenilmiş kelimelerden en uzun süredir sorulmayan 20 kelime.
     Doğru cevap kutuyu ilerletmez (aralıklı tekrarın takvimi bozulmaz), yanlış cevap kelimeyi kutu 1'e indirir.
   - Turun sonunda HATIRLAMA (Mehmet: "uygulama kelimeleri ezberletme odaklı olacak"): eşleştirmeden sonra turun her kelimesi bir kez
     Türkçeden İngilizceye sorulur (tür 3). Eşleştirme eleyerek de çözülür; bu soru kelimeyi tek başına akıldan çağırtır.
   - Yeni soru türü 8: kelimeyi yalnız DUY (yazısı yok), Türkçesini seç. Konuşmada lazım olan beceri; günlük tekrarda, seviye tekrarında
     ve sınavda çıkar. Sesteş kelimeler (to / two / too) birbirine seçenek olmaz.

   16 Aralık 2026 (Mehmet: "uygulama tamamen kelime ezberleme odaklı olacak; tespit ettiğin eksikleri sormadan hallet"; PLAN.md 6.12):
   - Günlük tekrar, karışık tekrar ve Yanlışlarım artık kelimeyi AKILDAN ÇAĞIRTIR: 33 (harflerden diz) ↔ 8 (duy, Türkçesini seç) ↔
     4 (boşluk doldur). Eski sıralama tanımaya dayanıyordu (ayrıntı TYPES'ın üstünde). Eksik şart da bu türlerle tamamlanır.
   - Bu derslerde yanlış yapılan kelime, seviyelerdeki gibi, önce yanlış yapılan türle sonra harflerden dizerek yeniden sorulur.
   - Sınavlar: sonda kalan yarım blok (en az bir seviye) kendi sınavını alır (540 kelimede 11. sınav: 501–540). Son rozet: D.N kelime.
*/
(function (root) {
"use strict";
const INT = [0, 1, 2, 4, 7, 14, 30];          /* kutu → sonraki soruya kadar gün */
const DAY_SEC = 900, REV_SEC = 10, NEW_SEC = 45, NEW_MAX = 15, REV_CAP = 100, MORE = 5;      /* REV_SEC: bir tekrar sorusu yaklaşık kaç saniye (harflerden dizme seçenekten uzun sürer) */
const EXAM_EVERY = 50, EXAM_Q = 25, EXAM_OLD = 5, FINAL_Q = 60, FREE_N = 20;
/* Türü önceden belli olmayan sorular (günlük tekrar, karışık tekrar, Yanlışlarım) kutuya göre şu türlerden seçilir; en uzun süredir
   sorulmayan tür öne geçer (chooseType). 16 Aralık 2026 (Mehmet: "uygulama tamamen kelime ezberleme odaklı olacak"): tekrar artık hazır
   seçenekten TANIMAYA değil, kelimeyi AKILDAN ÇAĞIRMAYA dayanır. Önceki sıralamada bir kelime "görüp duy, Türkçesini seç" (2), boşluk
   doldurma (4) ve "duyduğun cümle hangisi" (5) sorularıyla, seviyeden sonra İngilizcesini bir kez bile kendisi kurmadan "ezberlendi"
   sayılabiliyordu. Şimdi üç tür dönüşümlü gelir: 33 = Türkçesini gör, İngilizcesini harflerden diz (üretme) · 8 = yalnız duy, Türkçesini
   seç (dinleyip anlama) · 4 = kalıptaki boşluğu doldur (cümle içinde kullanma; kutu 2'den itibaren). Bir kelime en erken 7. gündeki
   tekrarda "ezberlendi" olur; o güne kadar üçü de sorulmuş olur. Ötekiler (1, 2, 3, 5, 6) seviyelerde, seviye tekrarında, sınavlarda ve
   bir tür kurulamadığında yedek olarak durur. */
const TYPES = {0: [1, 2], 1: [33, 8], 2: [33, 8, 4], 3: [33, 8, 4]};      /* 3 = Türkçeden seçenekli, 33 = harflerden diz, 6 = okunuşu bul, 8 = duy, Türkçesini seç */
const AUDIO_T = {1: 1, 5: 1, 8: 1}, TR2EN_T = {3: 1, 33: 1};
const NEED = 2;      /* yanlış yapılan kelime aynı derste kaç kez doğru yapılana kadar yeniden sorulur (15 Aralık 2026: "yanlış kelime peşini bırakmaz") */

function Motor(D, S, opt) {
  opt = opt || {};
  const now = opt.now || (() => Date.now());
  const rnd = opt.rnd || Math.random;
  const W = D.W, BY = {}; W.forEach((x, i) => { x.i = i; BY[x.w] = x; });
  const MAIN = W.filter(x => !x.bs);
  const LV = [];
  init();

  function init() {
    S.v = 1; S.w = S.w || {}; S.xp = S.xp || 0; S.gd = S.gd || []; S.pl = S.pl || {}; S.ex = S.ex || {}; S.bd = S.bd || []; S.bs = S.bs || {}; S.lv = S.lv || {};
    const NL = Math.ceil(D.N / 15);
    for (let g = 1; g <= NL; g++) { const ws = MAIN.filter(x => x.g === g); LV.push({key: String(g), n: g, ad: "Seviye " + g, ws, R: rounds(ws).length, bonus: false}); }
    D.B.forEach(b => { const ws = W.filter(x => x.bs === b.id); LV.push({key: "b:" + b.id, n: 0, id: b.id, ad: b.ad, ws, R: rounds(ws).length, bonus: true}); });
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

  /* ---------- günlük tekrar (6.3; 12 Aralık 2026'dan beri yeni kelime getirmez, yeni kelimeler seviyelerle gelir) ---------- */
  const isDue = (x, T) => { const s = st(x); return s && s.b >= 1 && s.due <= T && (!x.bs || S.bs[x.bs] !== undefined); };
  function dueList(T) {
    return W.filter(x => isDue(x, T)).sort((a, b) => (st(a).due - st(b).due) || (st(a).b - st(b).b) || (a.i - b.i));
  }
  function plan(T) {
    T = T === undefined ? today() : T;
    if (S.pl.g !== T) { const ra = dueList(T).length; S.pl = {g: T, rd: 0, r0: Math.min(REV_CAP, ra), ra}; }
    return S.pl;
  }
  /* bugün daha yapılacak tekrarlar (en çok REV_CAP) */
  function todo(T) {
    T = T === undefined ? today() : T;
    const p = plan(T), rev = dueList(T).slice(0, Math.max(0, REV_CAP - p.rd));
    return {rev, nw: [], sec: rev.length * REV_SEC, more: 0};
  }
  function goalDone(T) { return S.gd.indexOf(T === undefined ? today() : T) >= 0; }
  function streak(T) {
    T = T === undefined ? today() : T;
    const g = new Set(S.gd); let d = g.has(T) ? T : T - 1, n = 0;
    while (g.has(d)) { n++; d--; }
    return n;
  }

  /* ---------- ders kurulumu ---------- */
  /* Karışık tekrar: öğrenilmiş (kutu ≥ 1) kelimelerden en uzun süredir sorulmayanlar; eşitlikte kutusu düşük olan önce. Aynı gün yeniden
     başlatılınca o gün sorulanlar sona kalır, böylece kişi istediği kadar tur atıp bütün kelimelerini dolaşabilir. */
  function freeList(n) {
    return W.filter(x => { const s = st(x); return !!s && s.b >= 1; })
      .map(x => { const s = st(x); return [x, s.u || 0, s.b, rnd()]; })      /* u: kelimenin son cevaplandığı an */
      .sort((a, b) => a[1] - b[1] || a[2] - b[2] || a[3] - b[3]).slice(0, n === undefined ? FREE_N : n).map(a => a[0]);
  }
  /* kind: "gun" (günlük tekrar: zamanı gelen tekrarlar) | "yanlis" (Yanlışlarım çalışması) | "serbest" (karışık tekrar). Seviyeler: levelLesson. */
  function lesson(kind, arg) {
    const T = today();
    plan(T);
    const rev = kind === "gun" ? todo(T).rev : kind === "yanlis" ? wrongs().slice(0, 30) : kind === "serbest" ? freeList() : [];
    const items = [];
    const revItems = kind === "serbest" ? shuf(rev) : shuf(rev.slice(0, 12)).concat(rev.slice(12));      /* en gecikmişler önde, ilk parça karışık */
    revItems.forEach(x => items.push({k: "q", w: x, ph: kind === "gun" ? "rev" : "pr"}));
    return {kind, arg, T, items, k: 0, ok: 0, bad: 0, xp: 0, newN: 0, revN: rev.length, memo0: counts().mem + counts().bonusMem, done: false};
  }

  /* ---------- seviyeler ---------- */
  /* turlar: 3'er kelime; 1 kelime artarsa son tura katılır (4), 2 artarsa ayrı tur olur (ör. 11 → 3+3+3+2, 7 → 3+4) */
  function rounds(ws) {
    const out = []; let i = 0;
    while (i < ws.length) { const left = ws.length - i, n = left === 4 ? 4 : Math.min(3, left); out.push(ws.slice(i, i + n)); i += n; }
    return out;
  }
  function lvByKey(k) { return LV.find(l => l.key === String(k)); }
  /* bitmiş seviye: bütün turlar + seviye sonundaki ezber sınavı (15 Aralık 2026). Bitiş günü (d) yalnız ezber sınavı da bitince yazılır;
     önceki sürümlerde biten seviyelerde d zaten vardır (turlar bitince yazılıyordu), onlar bitmiş kalır. Turları bitip sınavı kalan
     seviyede r = R, d yoktur: seviye "sıradaki" olarak durur ve ders doğrudan ezber sınavından başlar. */
  function lvDone(lv) { const s = S.lv[lv.key]; return !!s && s.r >= lv.R && (s.d !== undefined || s.r > lv.R); }      /* r > R: ezber sınavı da bitti */
  /* önce tekrar, sonra yeni (15 Aralık 2026): zamanı gelen günlük tekrar varken yeni kelime getiren seviye dersi başlatılmaz.
     Dönen değer bekleyen tekrar sayısıdır (0: engel yok). Biten seviyeyi / turu yeniden yapmak ve turları bitmiş seviyenin ezber sınavı
     yeni kelime getirmez, engellenmez. */
  function reviewFirst(key, T) {
    const lv = lvByKey(key); if (!lv || !lv.ws.length) return 0;
    const s = S.lv[lv.key] || {r: 0};
    if (lvDone(lv) || s.r >= lv.R) return 0;
    return todo(T).rev.length;
  }
  /* sıradaki ana seviye: içeriği hazır olup bitmemiş ilk seviye (seviyeler sırayla açılır) */
  function current() { return LV.find(l => !l.bonus && l.ws.length && !lvDone(l)) || null; }
  function levels() {
    const cur = current();
    return LV.map(l => {
      const s = S.lv[l.key] || {r: 0}, done = lvDone(l), avail = l.ws.length > 0;
      const open = avail && (l.bonus || done || (!!cur && l.n <= cur.n));
      return {key: l.key, n: l.n, ad: l.ad, bonus: l.bonus, id: l.id, ws: l.ws, R: l.R, r: Math.min(s.r, l.R), d: s.d, done, avail, open,
              fin: avail && !done && s.r >= l.R,      /* turlar bitti, ezber sınavı bekliyor */
              cur: !!cur && cur.key === l.key, mem: l.ws.filter(memo).length};
    });
  }
  /* eski sürümden geçiş: seviye kaydı olmayan seviyede, baştan başlanmış (en az bir kez cevaplanmış) kelimelerin bitirdiği turlar biter sayılır.
     Eski sürüm kelimeleri liste sırasıyla tanıttığı için başlanmış kelimeler her seviyede baştan bir dizi oluşturur.
     force: eski biçim yedek birleştirilince var olan seviye kayıtları da kelimelere göre (büyük olan) güncellenir. Hiçbir şey azaltılmaz. */
  function migrate(force) {
    let ch = false;
    LV.forEach(lv => {
      if (!lv.ws.length || (S.lv[lv.key] && !force)) return;
      const seen = x => { const s = st(x); return !!s && (s.b >= 1 || s.d.length > 0); };
      let k = 0; while (k < lv.ws.length && seen(lv.ws[k])) k++;
      let r = 0, c = 0;
      for (const g of rounds(lv.ws)) { if (c + g.length <= k) { c += g.length; r++; } else break; }
      const cur = S.lv[lv.key];
      if (!r || (cur && cur.r >= r)) return;
      const n = Object.assign({}, cur || {}, {r});
      if (r >= lv.R && n.d === undefined) n.d = Math.max(...lv.ws.map(x => st(x).in));
      S.lv[lv.key] = n; ch = true;
    });
    return ch;
  }
  /* mode: "ders" (seviyeyi yap: kaldığı turdan; bitmişse baştan) | "bastan" (yarıda duran seviyeyi de 1. turdan başlat; biten turlar
     silinmez) | "tur" (biten tek bir turu yeniden yap; arg = tur sırası, 0'dan) | "tekrar" (seviye sonu tekrarı: 5'lik eşleştirme +
     5 karışık soru, üç kez) */
  function levelLesson(key, mode, arg) {
    const lv = lvByKey(key), T = today();
    if (!lv || !lv.ws.length) return null;
    if (lv.bonus && S.bs[lv.id] === undefined) S.bs[lv.id] = T;
    const base = {arg: lv.key, T, k: 0, ok: 0, bad: 0, xp: 0, revN: 0, memo0: counts().mem + counts().bonusMem, done: false, R: lv.R, ad: lv.ad};
    const items = [];
    if (mode === "tekrar") {
      let ws = shuf(lv.ws), blocks = [];
      for (let t = 0; t < 20; t++) {      /* Türkçesi çok yakın iki kelime aynı eşleştirmeye düşmesin */
        blocks = []; for (let i = 0; i < ws.length; i += 5) blocks.push(ws.slice(i, i + 5));
        if (blocks.length > 1 && blocks[blocks.length - 1].length < 3) blocks[blocks.length - 2] = blocks[blocks.length - 2].concat(blocks.pop());
        if (!blocks.some(g => g.some(a => (a.x || []).some(l => g.some(b => b.w === l))))) break;
        ws = shuf(lv.ws);
      }
      const TT = [3, 8, 4, 6, 1]; let z = 0;
      blocks.forEach((g, bi) => {
        items.push({k: "m", ws: g, ph: "lvt", r: bi});
        g.forEach(x => items.push({k: "q", w: x, ph: "lvt", t: TT[z++ % TT.length], r: bi}));
      });
      return Object.assign(base, {kind: "lvt", items, newN: 0, R: blocks.length});
    }
    const rs = rounds(lv.ws), was = lvDone(lv), r0 = Math.min(rs.length, (S.lv[lv.key] || {r: 0}).r);      /* r0: derse başlarken bitmiş tur sayısı */
    let from = was || mode === "bastan" ? 0 : r0, to = rs.length, single = false;
    if (mode === "tur") {      /* yalnız bitmiş tur yeniden yapılır */
      const ri = +arg;
      if (!(ri >= 0 && ri < r0)) return null;
      from = ri; to = ri + 1; single = true;
    }
    if (!S.lv[lv.key]) S.lv[lv.key] = {r: 0};
    const replay = from < r0;      /* bu derste daha önce bitirilmiş tur var */
    let z = rs.slice(0, from).reduce((a, g) => a + g.length, 0);      /* telaffuz sorusu sırayla: ses (1), okunuş (6), ses … */
    const pt = {};      /* kelimenin bu dersteki telaffuz sorusunun türü (ezber sınavında öteki yönden sorulur) */
    rs.forEach((g, ri) => {
      if (ri < from || ri >= to) return;
      g.forEach((x, j) => items.push({k: "card", w: x, r: ri, j, n: g.length}));
      shuf(g).forEach(x => { const t = z++ % 2 ? 6 : 1; pt[x.w] = t; items.push({k: "q", w: x, ph: "lv", t, r: ri, pool: g}); });
      items.push({k: "m", ws: g, ph: "lv", r: ri, prev: [].concat(...rs.slice(0, ri))});      /* prev: önceki turların kelimeleri (birikimli tekrar) */
      /* hatırlama: Türkçeden İngilizceye, YAZARAK — harflerden dizilir, seçenek yok (15 Aralık 2026; önce seçenekliydi). Tek harfli
         kelimede (I, a) harf dizme kurulamaz, question() seçenekli soruya düşer. */
      shuf(g).forEach(x => items.push({k: "q", w: x, ph: "lv", t: 33, r: ri, hat: 1}));
    });
    /* ezber sınavı (15 Aralık 2026, "hepsi doğru olmadan bitmez"): turlardan sonra seviyenin bütün kelimeleri tek tek sorulur; yanlış
       yapılan kelime NEED kez doğru yapılana kadar geri gelir (answer), yani ders ancak her kelime doğru yapılınca biter ve seviye ancak
       o zaman bitmiş sayılır (levelFinish). Sınav, tur sırası R olan sahte bir turdur; tek tur tekrarında yoktur. Türler: turda sesi
       dinlemiş kelime Türkçeden İngilizceye seçenekli (3), turda yalnız okunuşu görmüş kelime "dinle, Türkçesini seç" (8) — böylece her
       kelime seviye içinde en az bir kez sesle sorulmuş olur. */
    if (!single) {
      let zz = 0;
      items.push({k: "info", r: rs.length, fin: 1, n: lv.ws.length});
      spread(shuf(lv.ws).map(x => ({k: "q", w: x, ph: "lv", t: pt[x.w] === 6 ? 8 : pt[x.w] === 1 ? 3 : (zz++ % 2 ? 8 : 3), r: rs.length, fin: 1}))).forEach(y => items.push(y));
    }
    return Object.assign(base, {kind: "lv", items, replay, was, single, fin: !single, ri: single ? from : -1, r0, from, oc: {}, bw: {},
                                newN: rs.slice(Math.max(from, r0), to).reduce((a, g) => a + g.length, 0)});
  }
  /* bir sonraki öğeye geç; seviyede tur bittiyse seviye kaydına yazılır */
  function next(L) {
    const it = L.items[L.k], nx = L.items[L.k + 1];
    let round = -1;
    if (L.kind === "lv" && it && (!nx || nx.r !== it.r)) {
      round = it.r;
      const s = S.lv[L.arg] || (S.lv[L.arg] = {r: 0});
      if (s.r < it.r + 1) s.r = it.r + 1;
    }
    L.k++;
    return {round, last: !nx};
  }
  function levelFinish(L) {
    L.done = true;
    const T = today(), lv = lvByKey(L.arg), s = S.lv[L.arg] || {r: 0};
    let first = false, goalNew = false;
    /* seviye, ezber sınavı da (sahte tur R) bitince bitmiş sayılır: next() o zaman r'yi R + 1 yapar */
    if (L.kind === "lv" && L.fin && s.r >= lv.R + 1 && s.d === undefined) { s.d = T; first = true; S.lv[L.arg] = s; }
    /* günlük hedef: bir seviyeyi baştan sona bitirmek (yeni ya da yeniden) ya da seviye tekrarını bitirmek; tek tur tekrarı sayılmaz */
    if (!L.single && (L.kind === "lvt" || (L.fin && s.r >= lv.R + 1)) && S.gd.indexOf(T) < 0) { S.gd.push(T); goalNew = true; }
    const c = counts();
    return {first, goalNew, single: !!L.single, ri: L.ri, was: !!L.was, goal: goalDone(T), streak: streak(T), mem: c.mem + c.bonusMem - L.memo0, tomorrow: dueList(T + 1).length,
            next: lv.bonus ? null : current(), lv: levels().find(l => l.key === L.arg)};
  }
  /* birikimli tekrar: eşleştirmeye katılacak önceki tur kelimeleri (en çok OLD). Önce bu derste eski kelime olarak en az gelmiş olanlar,
     eşitlikte bu derste yanlış yapılanlar, sonra en eski tur. Türkçesi çok yakın (kar) kelime aynı eşleştirmeye girmez. Bir kez seçilir. */
  const OLD = 3;
  function oldWords(L, it) {
    if (it.all) return it.all.slice(it.ws.length);
    const oc = (L && L.oc) || {}, bw = (L && L.bw) || {}, out = [], grp = it.ws.slice();
    const kar = (a, b) => (a.x || []).indexOf(b.w) >= 0 || (b.x || []).indexOf(a.w) >= 0;
    (it.prev || []).map((x, i) => [x, (oc[x.w] || 0) * 2 - (bw[x.w] ? 1 : 0), i]).sort((a, b) => a[1] - b[1] || a[2] - b[2]).forEach(([x]) => {
      if (out.length < OLD && !grp.some(y => kar(x, y))) { out.push(x); grp.push(x); }
    });
    out.forEach(x => { oc[x.w] = (oc[x.w] || 0) + 1; });
    it.all = it.ws.concat(out);
    return out;
  }
  /* eşleştirme: soldaki İngilizce kelimeler, sağda karışık Türkçeleri; 2. turdan itibaren önceki turlardan kelimeler de karışır */
  function matchQ(it, L) {
    const old = oldWords(L, it), all = it.ws.concat(old);
    const left = shuf(all);
    let right = shuf(all);
    if (right.length > 1 && right.every((x, i) => x === left[i])) right = right.slice(1).concat(right[0]);      /* hepsi karşı karşıya gelmesin */
    const tx = trList(right);
    return {t: 7, ws: all, nw: it.ws.length, old, L: left, R: right.map((x, i) => ({x: tx[i], w: x.w})), label: "Eşleştir"};
  }
  /* eşleştirme bitince: ilk denemede doğru eşleşen kelime doğru, yanlış eşleştirilen yanlış sayılır */
  function answerMatch(L, it, bad) {
    let lost = false, got = false, bd = [];
    (it.all || it.ws).forEach(x => { const r = answer(L, {k: "q", w: x, ph: it.ph, r: it.r}, {t: 7}, !bad.has(x.w)); lost = lost || r.lost; got = got || r.got; bd = bd.concat(r.badges); });
    return {lost, got, badges: bd};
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
    let list = TYPES[b].slice();
    if (s && s.b >= 1) {      /* eksik şart varsa eksik tür zorla seçilir (6.4) */
      /* 16 Aralık 2026: eksik şart da akıldan çağırtan türle tamamlanır — Türkçeden İngilizceye harflerden dizerek (tek harfli kelimede
         seçenekli 3), ses şartı "yalnız duy, Türkçesini seç" ile (eskiden: seçenekli 3; dinleyip yazılı kelimeyi seçme 1 / cümle 5) */
      if (!s.t3) list = [33, 3];
      else if (!s.au) list = [8, 1];
    }
    if (list.length > 1) {      /* en uzun süredir sorulmayan tür öne geçer */
      const lt = (s && s.lt) || {};
      list = list.map((t, k) => [t, lt[t] === undefined ? -1e9 + k : lt[t] * 10 + k]).sort((a, c) => a[1] - c[1]).map(a => a[0]);
    }
    return list;
  }
  function question(it) {
    const tries = it.t ? [it.t] : chooseType(it.w, it.ph);
    const all = tries.concat(tries.indexOf(33) >= 0 ? [3] : [], tries.indexOf(8) >= 0 ? [2] : [], [1, 2, 3, 5, 4]);
    for (const t of all) { const q = make(it.w, t, it.ph === "ex", it.pool); if (q) return q; }
    return make(it.w, 2, false) || make(it.w, 1, false);
  }
  /* harf harf Türkçe okuma: kelimeyi yazıldığı gibi Türkçe okuyan birinin söyleyeceği (okunuş sorusunda tuzak seçenek; ör. worry → vori) */
  function harf(w) {
    return w.toLowerCase().replace(/[^a-z]/g, "").replace(/tch/g, "ç").replace(/ch/g, "ç").replace(/sh/g, "ş").replace(/ph/g, "f").replace(/th/g, "t")
      .replace(/ck/g, "k").replace(/gh/g, "").replace(/wh/g, "v").replace(/qu/g, "kv").replace(/ee/g, "i").replace(/oo/g, "u").replace(/c(?=[eiy])/g, "s")
      .replace(/c/g, "k").replace(/x/g, "ks").replace(/q/g, "k").replace(/w/g, "v").replace(/([^aeiou])y$/, "$1i").replace(/(.)\1+/g, "$1");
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
  function others(x, n, by, skip) {
    let pool = intro().filter(y => y !== x && !(skip && skip.indexOf(y) >= 0));
    if (by === "o") pool = pool.filter(y => y.o !== x.o);      /* sesteş kelimeler (to / two / too) birbirine seçenek olmaz */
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
  /* soruda gösterilen Türkçe: içinde kelimenin kendisi geçen İngilizce parantez gizlenir (ör. "çok (a lot)" → "çok", "görmek / anlamak (I see)"
     → "görmek / anlamak"); yoksa cevap seçeneğin içinde yazıyor olur. Cevaptan sonraki geri bildirimde Türkçenin tamamı görünür. */
  const TRK = /[çğıöşüÇĞİÖŞÜ]/;
  function trShow(x) {
    const lw = x.w.toLowerCase();
    return x.tr.replace(/\s*\(([^)]*)\)/g, (m, par) => TRK.test(par) || !(par.match(/[A-Za-z']+/g) || []).some(w => w.toLowerCase().indexOf(lw) === 0) ? m : "")
      .replace(/\s+/g, " ").replace(/^[\s\/]+|[\s\/]+$/g, "");
  }
  /* bir grup kelimenin gösterilecek Türkçeleri; gizleme yüzünden iki seçenek aynı görünecekse (very / lot: "çok") Türkçenin tamamı gösterilir */
  function trList(ws) { const a = ws.map(trShow); return new Set(a).size === a.length ? a : ws.map(y => y.tr); }
  function make(x, t, exam, pool) {
    const wo = y => ({x: y.w});
    if (t === 1) {      /* dinle, doğru kelimeyi seç (seviyede: turun kelimeleri + daha önce öğrenilmiş, sesi benzeyen bir kelime) */
      let ot;
      if (pool) { const p = pool.filter(y => y !== x && y.o !== x.o); ot = p.concat(others(x, Math.max(1, 3 - p.length), "o", pool)).slice(0, 3); }
      else ot = others(x, 3, "o");
      if (ot.length < 1) return null;
      const r = opts(wo(x), ot.map(wo));
      return {t, w: x, say: pick([x.af, x.am]), after: null, opts: r.opts, ans: r.ans, label: "Dinle ve doğru kelimeyi seç"};
    }
    if (t === 6) {      /* kelimeyi gör (sesi yok), doğru okunuşu seç: tuzaklar harf harf okuma ve okunuşu benzeyen kelimeler */
      const bad = new Set([x.o, x.z || ""]), wrong = [];
      const add = o => { if (o && !bad.has(o) && wrong.indexOf(o) < 0) wrong.push(o); };
      add(harf(x.w));
      others(x, 4, "o").forEach(y => add(y.o));
      if (pool) pool.forEach(y => { if (y !== x) add(y.o); });
      if (wrong.length < 1) return null;
      const r = opts({x: x.o}, wrong.slice(0, 3).map(o => ({x: o})));
      return {t, w: x, show: x.w, after: x.af, opts: r.opts, ans: r.ans, label: "Bu kelime nasıl okunur?"};
    }
    if (t === 2) {      /* İngilizceyi gör ve duy, Türkçesini seç */
      const ot = others(x, 3, "tr"); if (ot.length < 1) return null;
      const all = [x].concat(ot), tx = trList(all), o = all.map((y, i) => ({x: tx[i], w: y.w}));
      const r = opts(o[0], o.slice(1));
      return {t, w: x, say: x.af, show: x.w, opts: r.opts, ans: r.ans, label: "Türkçesi hangisi?"};
    }
    if (t === 8) {      /* yalnız duy (yazı yok), Türkçesini seç; aynı okunan kelimenin Türkçesi seçenek olmaz */
      const ot = others(x, 4, "tr").filter(y => y.o !== x.o).slice(0, 3); if (ot.length < 1) return null;
      const all = [x].concat(ot), tx = trList(all), o = all.map((y, i) => ({x: tx[i], w: y.w}));
      const r = opts(o[0], o.slice(1));
      return {t, w: x, say: pick([x.af, x.am]), after: x.af, opts: r.opts, ans: r.ans, label: "Dinle, Türkçesini seç"};
    }
    if (t === 3) {      /* Türkçeyi gör, İngilizcesini seç */
      const ot = others(x, 3, "w").filter(y => y.tr !== x.tr); if (ot.length < 1) return null;
      const r = opts(wo(x), ot.map(wo));
      return {t, w: x, tr: trShow(x), after: x.af, opts: r.opts, ans: r.ans, label: "İngilizcesi hangisi?"};
    }
    if (t === 33) {      /* Türkçeyi gör, İngilizcesini harflerden diz */
      const word = x.w;
      if (word.replace(/[^A-Za-z]/g, "").length < 2) return null;
      const letters = word.split("");
      const extra = "etaonisrhldcum".split("").filter(c => word.toLowerCase().indexOf(c) < 0);
      const ex = word.length >= 3 ? shuf(extra).slice(0, 2) : shuf(extra).slice(0, 1);
      let tiles = shuf(letters.concat(ex));
      if (tiles.join("") === word) tiles = tiles.reverse();
      return {t, w: x, tr: trShow(x), after: x.af, tiles, target: word, label: "İngilizcesini harflerden diz"};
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
  /* ph: "lv" (seviye), "lvt" (seviye sonu tekrarı), "rev" (günlük tekrar), "re" (yanlıştan sonra yeniden), "ex" (sınav),
         "pr" (Yanlışlarım çalışması); "n1" / "n2" / "end" eski sürümün yeni kelime soruları (artık üretilmez) */
  function answer(L, it, q, ok) {
    const T = today(), x = it.w, s = st(x) || (introduce(x), st(x));
    const was = memo(x), wasB = memo(x) && x.bs;
    s.lt[q.t] = T; s.u = now();
    if (ok) {
      if (s.d.indexOf(T) < 0) s.d.push(T);
      if (TR2EN_T[q.t]) s.t3 = 1;
      if (AUDIO_T[q.t]) s.au = 1;
      S.xp += it.ph === "ex" ? 20 : 10; L.xp += it.ph === "ex" ? 20 : 10; L.ok++;
    } else { L.bad++; if (L.bw) L.bw[x.w] = 1; }
    if (it.ph === "rev") {
      S.pl.rd = (S.pl.g === T ? S.pl.rd : 0) + 1;
      if (ok) { s.b = Math.min(6, s.b + 1); s.due = T + INT[s.b]; }
      else { s.b = 1; s.due = T + 1; s.lw = T; }
    } else if (it.ph === "end") {
      s.b = 1; s.due = T + 1; if (!ok) s.lw = T;
    } else if (it.ph === "ex" || it.ph === "pr") {
      if (!ok) { s.b = 1; s.due = T + 1; s.lw = T; }
    } else if (L.kind === "lv" || L.kind === "lvt") {      /* seviyede ilk cevaplanan kelime ertesi gün günlük tekrara girer */
      if (s.b === 0) { s.b = 1; s.due = T + 1; }
      else if (!ok && s.b > 1) { s.b = 1; s.due = T + 1; }
      if (!ok) s.lw = T;
    } else if (!ok && s.b > 1) { s.b = 1; s.due = T + 1; s.lw = T; }
    /* yanlış kelime peşini bırakmaz (15 Aralık 2026): yanlış yapılan kelime aynı derste NEED (2) kez doğru yapılana kadar yeniden sorulur.
       Sayılan, yeniden sorma sorularına ("re") verilen doğru cevaptır; her yeni yanlış sayacı baştan başlatır. Sınavda uygulanmaz.
       Seviyede yeniden sorma turun (tekrarda 5'li bölümün, ezber sınavında sınavın) sonuna eklenir, öteki derslerde 3–5 soru sonraya.
       İlk yeniden sorma yanlış yapılan türle (eşleştirme yanlışında Türkçeden İngilizceye seçenekli), ikincisi harflerden dizerek
       (yazarak) sorulur: aynı soru art arda iki kez gelmez, kelime bir de akıldan çağrılır. Kalıp soruları (4, 5) kendi türüyle kalır.
       16 Aralık 2026'dan beri seviye dışındaki derslerde de (günlük tekrar, karışık tekrar, Yanlışlarım) türler böyle seçilir. */
    if (it.ph !== "ex") {
      const nd = L.need || (L.need = {}), ft = L.ft || (L.ft = {});
      if (!ok) { nd[x.w] = NEED; if (it.ph !== "re" || ft[x.w] === undefined) ft[x.w] = q.t === 7 ? 3 : q.t; }
      else if (it.ph === "re" && nd[x.w]) nd[x.w]--;
      if (nd[x.w] && (!ok || it.ph === "re")) {
        const lvl = L.kind === "lv" || L.kind === "lvt";
        let j = L.k;
        if (lvl) while (j + 1 < L.items.length && L.items[j + 1].r === it.r) j++; else j = L.items.length - 1;
        const pend = L.items.slice(L.k + 1, j + 1).some(y => y.w === x && y.ph === "re");
        if (!pend) {
          const t0 = ft[x.w], t = ok && t0 !== 4 && t0 !== 5 ? 33 : t0;
          if (lvl) L.items.splice(j + 1, 0, {k: "q", w: x, ph: "re", t, r: it.r, pool: it.pool, fin: it.fin});
          /* günlük tekrar, karışık tekrar, Yanlışlarım (16 Aralık 2026): tür artık rastgele değil, seviyelerdeki gibi — önce yanlış yapılan
             türle, o doğru yapılınca harflerden dizerek. Eskiden yeniden sorma başka (çoğu zaman daha kolay) bir türle geliyordu. */
          else L.items.splice(Math.min(L.items.length, L.k + 4 + Math.floor(rnd() * 3)), 0, {k: "q", w: x, ph: "re", t});
        }
      }
    }
    const lost = was && !memo(x), got = !was && memo(x);
    return {lost, got, badges: badges()};
  }
  function finish(L) {
    L.done = true;
    const T = today();
    /* günlük tekrarı bitirmek (bugün sorulacak tekrar kalmaması) günlük hedefi tamamlar */
    let goalNew = false;
    if (L.kind === "gun" && L.ok + L.bad > 0 && !todo(T).rev.length && S.gd.indexOf(T) < 0) { S.gd.push(T); goalNew = true; }
    return {goalNew, goal: goalDone(T), streak: streak(T), mem: counts().mem + counts().bonusMem - L.memo0, tomorrow: dueList(T + 1).length};
  }

  /* ---------- Yanlışlarım: son yanlış yapılan ve hâlâ kutu 1–2'deki kelimeler ---------- */
  function wrongs() {
    return W.filter(x => { const s = st(x); return s && s.lw !== undefined && s.b <= 2; }).sort((a, b) => st(b).lw - st(a).lw);
  }

  /* ---------- sınavlar (6.5): her 50 yeni kelimede bir; sonda büyük sınav ---------- */
  function examBlocks() { return Math.floor(D.N / EXAM_EVERY) + (D.N % EXAM_EVERY >= 15 ? 1 : 0); }
  function exams() {
    const c = counts(), out = [];
    /* 16 Aralık 2026: 50'ye tam bölünmeyen sonda bir seviye (15 kelime) ya da daha fazlası kalıyorsa onlar da kendi sınavını alır
       (540 kelimede 11. sınav: 501–540). Eskiden son 10 / 40 kelime yalnız büyük sınavda, şansa bağlı soruluyordu. */
    for (let n = 1; n <= examBlocks(); n++) {
      const to = Math.min(n * EXAM_EVERY, D.N), from = (n - 1) * EXAM_EVERY + 1;
      out.push({n, from, to, q: Math.min(EXAM_Q, to - from + 1 + EXAM_OLD), open: MAIN.length >= to && MAIN.slice(0, to).every(x => !!st(x)), r: S.ex[n] || null});      /* sınavın kelimelerinin hepsi görülmüş olmalı (kelimeler sırayla gelir; sayıya değil kelimelere bakılır) */
    }
    out.push({n: 99, from: 1, to: D.N, q: FINAL_Q, open: c.intro >= D.N, r: S.ex[99] || null, big: true});
    return out;
  }
  function exam(n) {
    const T = today(), types = [1, 2, 3, 33, 4, 5, 6, 8];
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
    if (D.N % 50) out.push({id: "m" + D.N, ic: "👑", ad: D.N + " kelime", ac: D.N + " kelimenin hepsini ezberledin"});
    exams().forEach(e => out.push({id: "s" + e.n, ic: e.big ? "🏆" : "🎓", ad: e.big ? "Büyük sınav" : e.n + ". sınav", ac: (e.big ? "Büyük sınavı" : e.n + ". sınavı") + " %80 ve üstüyle geçtin"}));
    return out;
  }
  function badges() {
    const c = counts(), got = [];
    const add = id => { if (S.bd.indexOf(id) < 0) { S.bd.push(id); got.push(id); } };
    for (let m = 50; m <= c.mem; m += 50) add("m" + m);
    if (D.N % 50 && c.mem >= D.N) add("m" + D.N);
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
    Object.keys(o.lv || {}).forEach(k => {
      const a = S.lv[k], b = o.lv[k]; if (!b || typeof b.r !== "number") return;
      const n = {r: Math.max(b.r, a ? a.r : 0)}, d = [a && a.d, b.d].filter(v => typeof v === "number");
      if (d.length) n.d = Math.min(...d);
      if (JSON.stringify(n) !== JSON.stringify(a)) { S.lv[k] = n; ch = true; }
    });
    if (migrate(!o.lv)) ch = true;      /* eski biçim yedek (seviye kaydı yok): seviyeler kelimelerden çıkarılır */
    return ch;
  }

  migrate(false);      /* eski sürümden gelen ilerleme (yardımcılar tanımlandıktan sonra) */
  return {today, plan, todo, lesson, question, introduce, answer, finish, exams, exam, examFinish, memo, status, counts, streak, goalDone,
          wrongs, badgeList, badges, merge, dueList, chooseType, make, st, BY, INT, consts: {DAY_SEC, REV_SEC, NEW_SEC, NEW_MAX, REV_CAP, MORE, FREE_N}, freeList,
          rounds, levels, current, levelLesson, next, levelFinish, matchQ, answerMatch, migrate, harf, trShow, lvDone, reviewFirst, NEED};
}
if (typeof module !== "undefined" && module.exports) module.exports = Motor; else root.Motor = Motor;
})(this);
