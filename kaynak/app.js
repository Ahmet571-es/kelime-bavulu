/* Kelime Bavulu — ekranlar. Motor (seviyeler, kutu sistemi, soru türleri, ezberlendi kuralı, sınavlar) motor.js'te.
   12 Aralık 2026: seviye düzeni — ana ekranda sıradaki seviye + "Günlük tekrar"; seviye içinde 3 kart → telaffuz soruları → eşleştirme;
   seviye sonunda isteğe bağlı 15 kelimelik tekrar. "Kelimelerim" ekranı "Seviyeler" oldu (görünüm adı yine "words").
   14 Aralık 2026: ezber odağı — ana ekranda zamanı gelen "Günlük tekrar" seviyenin önünde; tekrar yokken "Karışık tekrar";
   Seviyeler ekranında turlar ayrı ayrı görünür, biten her tur tek başına yeniden yapılır; yarıda duran seviye baştan başlatılabilir.
   Sayfaya build.py şunları gömer: D (kelime verisi), AMB (seslerin toplam boyutu, MB), BUILD (derleme kimliği). 
   15 Aralık 2026: ezber odaklı düzen (Mehmet'in seçimleri) — 60 günlük hayat kelimesi Seviye 31–34 oldu (510 kelime). Ana ekranda TEK
   büyük düğme (sırada ne varsa: günlük tekrar → sıradaki seviye → karışık tekrar), geri kalan her şey altındaki menüde. İlk açılışta üç
   ekranlık tanıtım. Önce tekrar, sonra yeni (start: M.reviewFirst). Turun sonunda yazarak hatırlama (harflerden dizme). Seviye sonunda
   ezber sınavı (giriş öğesi k: "info"); hepsi doğru yapılmadan seviye bitmez. Yanlış kelime iki kez doğru yapılana kadar yeniden gelir.
   16 Aralık 2026: 30 kelime daha (Seviye 35–36; 540 kelime). Ezber odağı incelemesi: günlük tekrar akıldan çağırmaya dayanır (motor.js
   TYPES), harflerden dizme sorusunda "Hatırlamadım, cevabı göster" düğmesi, kartta "sesli söyle" ipucu, 501–540 için 11. sınav. */
"use strict";
const KEY = "kelime-bavulu-v1";
let S = (() => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } })();
S.cfg = S.cfg || {snd: 1};
const M = Motor(D, S);
function persist(){ try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
persist();

const $ = id => document.getElementById(id);
const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[c]));
const fmt = n => (+n || 0).toLocaleString("tr-TR");
const TOP = (() => { try { return window.top === window; } catch (e) { return false; } })();
const WEB = TOP && location.protocol === "https:";
const STANDALONE = (() => { try { return TOP && ((window.matchMedia && matchMedia("(display-mode: standalone)").matches) || navigator.standalone === true); } catch (e) { return false; } })();
const IOS = /iPad|iPhone|iPod/.test(navigator.userAgent);

/* ---------- ses ---------- */
/* Her ses için bir Audio öğesi saklanır (tekrar dinlemek anında olsun diye), ama en çok ACN tanesi: Chrome bir sayfada belli sayının üstünde
   ses öğesine izin vermiyor ("too many WebMediaPlayers"). En eski kullanılan bırakılır. (ingilizce app.js keepA, 7 Aralık 2026) */
const AC = {}, ACQ = [], ACN = 24; let curA = null, actx = null;
function keepA(n){
  const i = ACQ.indexOf(n); if (i >= 0) ACQ.splice(i, 1); ACQ.push(n);
  while (ACQ.length > ACN) { const k = ACQ.shift(), o = AC[k]; delete AC[k]; try { o.pause(); o.removeAttribute("src"); o.load(); } catch (e) {} }
}
function play(n, rate){
  if (!n) return;
  try {
    if (curA) curA.pause();
    const a = AC[n] || (AC[n] = new Audio("a/" + n + ".mp3"));
    keepA(n);
    try { a.currentTime = 0; } catch (e) {}
    try { a.defaultPlaybackRate = a.playbackRate = rate || 1; } catch (e) {}
    curA = a;
    const p = a.play(); if (p && p.catch) p.catch(() => {});
  } catch (e) {}
}
function beep(ok){
  if (!S.cfg.snd) return;
  try {
    actx = actx || new (window.AudioContext || window.webkitAudioContext)();
    if (actx.state === "suspended") actx.resume();
    const t = actx.currentTime;
    (ok ? [[660, 0], [880, .09]] : [[196, 0]]).forEach(([f, d]) => {
      const o = actx.createOscillator(), g = actx.createGain();
      o.type = ok ? "sine" : "triangle"; o.frequency.value = f;
      g.gain.setValueAtTime(.0001, t + d); g.gain.exponentialRampToValueAtTime(.14, t + d + .012); g.gain.exponentialRampToValueAtTime(.0001, t + d + (ok ? .16 : .24));
      o.connect(g); g.connect(actx.destination); o.start(t + d); o.stop(t + d + .3);
    });
  } catch (e) {}
}
const SPK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9H4z" fill="currentColor"/><path d="M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>';
const sayBtn = (n, label, cls) => n ? `<button class="say ${cls || ""}" data-act="say" data-n="${n}" aria-label="${esc(label || "Dinle")}">${SPK}</button>` : "";

/* ---------- yardımcılar ---------- */
let toastT = 0;
function toast(msg){
  let t = $("toast"); if (!t) { t = document.createElement("div"); t.id = "toast"; t.setAttribute("role", "status"); document.body.appendChild(t); }
  t.textContent = msg; t.className = "on"; clearTimeout(toastT); toastT = setTimeout(() => { t.className = ""; }, 2600);
}
const W = D.W, BY = M.BY;
const kalHtml = k => k.bl ? esc(k.pre) + "<b>" + esc(k.bl) + "</b>" + esc(k.post) : esc(k.e);
const blankHtml = k => esc(k.pre) + '<span class="blank">' + "&nbsp;".repeat(6) + "</span>" + esc(k.post);
function ring(fr, size){
  const r = 15, C = 2 * Math.PI * r, f = Math.max(0, Math.min(1, fr));
  return `<svg class="ring" viewBox="0 0 36 36" width="${size || 44}" height="${size || 44}" aria-hidden="true"><circle cx="18" cy="18" r="${r}" fill="none" stroke="var(--line)" stroke-width="4"/>`
    + (f > 0 ? `<circle cx="18" cy="18" r="${r}" fill="none" stroke="var(--ok)" stroke-width="4" stroke-linecap="round" stroke-dasharray="${(C * f).toFixed(2)} ${C.toFixed(2)}" transform="rotate(-90 18 18)"/>` : "")
    + (f >= 1 ? `<path d="M12 18.5l4 4 8-9" fill="none" stroke="var(--ok)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>` : "") + `</svg>`;
}
const LOGO = `<svg class="logo" viewBox="0 0 64 64" aria-hidden="true"><rect x="22" y="8" width="20" height="12" rx="4" fill="none" stroke="currentColor" stroke-width="4"/>`
  + `<rect x="6" y="18" width="52" height="38" rx="8" fill="var(--accent)"/><rect x="6" y="18" width="52" height="38" rx="8" fill="none" stroke="currentColor" stroke-width="3"/>`
  + `<path d="M20 18v38M44 18v38" stroke="currentColor" stroke-width="3"/><circle cx="32" cy="37" r="5" fill="#fff" stroke="currentColor" stroke-width="2.5"/></svg>`;
const TNAME = {1: "dinleme", 2: "anlam", 3: "Türkçeden İngilizceye", 33: "Türkçeden İngilizceye (harflerle)", 4: "boşluk doldurma", 5: "cümle dinleme", 6: "okunuş", 7: "eşleştirme", 8: "dinleyip anlam"};

/* ---------- durum ---------- */
let view = "home", L = null, Q = null, A = null, back = "home", detail = null, endR = null, examR = null, lvR = null, openDay = {}, how = 0, deferred = null;
const TAG = `Konuşmada en çok lazım olan ${D.N} İngilizce kelime`;
let origin = "home", wordsY = -1;      /* origin: ders hangi ekrandan başlatıldı (✕ oraya döner) · wordsY: Seviyeler'de kaldığı yer */

/* ---------- ana ekran ---------- */
function vHome(){
  const T = M.today(), c = M.counts(), t = M.todo(T), done = M.goalDone(T), sk = M.streak(T);
  const LS = M.levels().filter(l => !l.bonus), ready = LS.filter(l => l.avail), fin = ready.filter(l => l.done).length, cur = LS.find(l => l.cur);
  const p = M.plan(T), fr = done ? 1 : Math.max(cur ? cur.r / (cur.R + 1) : 0, p.r0 ? Math.min(1, p.rd / p.r0) : 0);      /* seviyede R tur + ezber sınavı */
  const due = t.rev.length, started = Object.keys(S.w).length > 0, fn = started ? M.freeList().length : 0;
  let h = `<header class="top">${LOGO}<div><h1>Kelime Bavulu</h1><p>${TAG}</p></div></header>`;
  h += `<section class="counter"><div class="big"><b>${fmt(c.mem)}</b><span>/ ${fmt(c.N)}</span></div><div class="lbl">Ezberlediğim kelime</div>`
    + `<div class="bar"><i style="width:${(100 * c.mem / c.N).toFixed(1)}%"></i><s style="width:${(100 * c.intro / c.N).toFixed(1)}%"></s></div>`
    + `<div class="sub">Biten seviye: <b>${fin}</b> / ${LS.length} · Öğrenmeye başladığım: <b>${fmt(c.intro)}</b>${c.bonusMem ? ` · Bonus: <b>${c.bonusMem}</b> / ${c.bonusN}` : ""}</div></section>`;
  h += `<section class="stats"><div><span class="ic">🔥</span><b>${sk}</b><small>gün seri</small></div><div><span class="ic">⭐</span><b>${fmt(S.xp)}</b><small>puan</small></div>`
    + `<div class="goal">${ring(fr)}<small>${done ? "Hedef tamam" : "Günlük hedef"}</small></div></section>`;
  /* tek büyük düğme (15 Aralık 2026): sırada ne varsa onu uygulama seçer. Önce zamanı gelen günlük tekrar ("önce tekrar, sonra yeni":
     tekrar bitmeden yeni kelime getiren seviye başlamaz), sonra sıradaki seviye; hepsi bittiyse karışık tekrar. Ötekiler alttaki menüde. */
  if (due) {
    h += `<button class="main revbtn" data-act="start" data-k="gun"><span>Devam et</span><small>Günlük tekrar · ${due} kelime · yaklaşık ${Math.max(1, Math.round(t.sec / 60))} dakika</small></button>`
      + `<p class="goalnote">Önce tekrar: eski kelimeler unutulmadan sorulur.${cur && !cur.fin ? ` Bitince ${esc(cur.ad)} açılır.` : ""}</p>`;
  } else if (cur) {
    h += `<button class="main" data-act="lv" data-k="${cur.key}"><span>${started ? "Devam et" : "Başla"}</span><small>${esc(cur.ad)} · ${cur.fin ? "son adım: ezber sınavı" : cur.r ? `Tur ${cur.r + 1} / ${cur.R}` : `${cur.ws.length} yeni kelime · yaklaşık 20 dakika`}</small></button>`
      + `<p class="goalnote">${done ? "✓ Bugünün hedefi tamam. İstersen devam et." : "Bugünün hedefi: 1 seviye"}${started ? `<br>${nextText(T)}` : ""}</p>`;
  } else {
    h += (c.avail >= c.N
      ? `<div class="donebox"><b>✓ ${ready.length} seviyenin hepsini bitirdin, tebrikler!</b><span>${c.N} kelimenin tamamını gördün. Ezberin oturması için günlük tekrarı sürdür.</span></div>`
      : `<div class="donebox"><b>✓ Hazır olan ${ready.length} seviyenin hepsini bitirdin</b><span>Yeni seviyeler sırayla eklenecek. O zamana kadar günlük tekrarı yap.</span></div>`)
      + (fn ? `<button class="main" data-act="start" data-k="serbest"><span>Devam et</span><small>Karışık tekrar · ${fn} kelime</small></button>` : "")
      + `<p class="goalnote">${done ? "✓ Bugünün hedefi tamam." : "Bugünün hedefi: bitirdiğin bir seviyeyi yeniden yap ya da tekrar et"}<br>${nextText(T)}</p>`;
  }
  if (remAsk(T)) h += `<section class="panel remc"><div class="lh">🔔 Her gün hatırlatma ister misin?</div><p class="foot">Ezber her gün birkaç dakikalık tekrarla olur. Telefonunun takvimi sana her gün seçtiğin saatte haber versin.</p>`
    + `<div class="two"><button class="primary" data-act="remgo">Hatırlatma kur</button><button class="secondary" data-act="remlater">Şimdi değil</button></div></section>`;
  /* küçük menü: ana düğmenin dışındaki her şey */
  const ex = M.exams().find(e => e.open && !e.r), wr = M.wrongs().length, LB = M.levels().filter(l => l.bonus && l.avail);
  const row = (attr, ic, ad, sub, em) => `<button ${attr}><span>${ic}</span><div><b>${ad}</b>${sub ? `<small>${sub}</small>` : ""}</div>${em ? `<em>${em}</em>` : ""}<i>›</i></button>`;
  h += `<div class="menuh">Menü</div><nav class="menu">`
    + row(`data-act="go" data-v="words"`, "🧳", "Seviyeler", fin || (cur && cur.r) ? "bitirdiğini yeniden yap, kelimelerine bak" : `${LS.length} seviye, ${fmt(c.N)} kelime`)
    + (fn && !due && cur ? row(`data-act="start" data-k="serbest"`, "🔁", "Karışık tekrar", `beklemeden çalış · ${fn} kelime`) : "")
    + (LB.length ? row(`class="bonusbar" data-act="go" data-v="words" data-b="1"`, "🎁", "Bonus bölümler", LB.some(l => l.r) ? `${c.bonusN} kelime · biten ${LB.filter(l => l.done).length} / ${LB.length} bölüm` : `${LB.map(l => esc(l.ad)).join(", ")} · ${c.bonusN} kelime`) : "")
    + row(`data-act="go" data-v="exams"`, "🎓", "Sınavlar", ex ? `${ex.big ? "Büyük sınav" : ex.n + ". sınav"} hazır` : "her 50 kelimede bir", ex ? "hazır" : "")
    + row(`data-act="go" data-v="wrongs"`, "✍️", "Yanlışlarım", wr ? "yanlış yaptığın kelimeleri çalış" : "", wr ? String(wr) : "")
    + row(`data-act="go" data-v="tools"`, "🧰", "Araçlar", "sesleri indir, hatırlatma, yedek, nasıl çalışır")
    + `</nav>`;
  if (DLOK && dl.have >= 0) h += vOffline(false);
  h += c.avail >= c.N ? `<p class="foot">${ready.length} seviyenin hepsi (${fmt(c.N)} kelime) hazır.</p>`
    : `<p class="foot">Deneme sürümü · Şimdilik ${ready.length} seviye (${c.avail} kelime) hazır, kalanlar sırayla eklenecek.</p>`;
  return h;
}

/* günlük tekrar bugün bittiyse ya da yoksa: sıradaki tekrar ne zaman */
function nextText(T){
  const tm = M.dueList(T + 1).length;
  if (tm) return `Bugün tekrar edilecek kelime yok. Yarın ${tm} kelime tekrar edilecek.`;
  const ds = Object.values(S.w).filter(s => s.b >= 1).map(s => s.due).filter(d => d > T);
  if (!ds.length) return "Seviye bitirdikçe kelimeler günlük tekrara girer.";
  return `Bugün tekrar edilecek kelime yok. Sıradaki tekrar ${Math.min(...ds) - T} gün sonra.`;
}

/* ---------- kelime kartı ---------- */
function cardHtml(x, inLesson){
  let h = `<div class="card"><div class="cw">${esc(x.w)}</div>`
    + `<div class="voices">${sayBtn(x.af, x.w + " kadın sesi", "lg")}<span>Kadın sesi</span>${sayBtn(x.am, x.w + " erkek sesi", "lg")}<span>Erkek sesi</span>`
    + `<button class="slow" data-act="slow" data-n="${x.af}">🐢 Yavaş</button></div>`
    + (inLesson ? `<p class="sayit">🗣️ Dinle, sonra <b>yüksek sesle</b> 3 kez söyle.</p>` : "")      /* sesli söylemek ezberi güçlendirir (16 Aralık 2026) */
    + `<div class="ok"><span class="tag">Yaklaşık okunuş</span><b class="pr">${x.oh}</b>${x.z ? `<div class="weak">tek başına: <b>${x.oh}</b> · cümlede: <b>${esc(x.z)}</b></div>` : ""}</div>`;
  x.u.forEach(u => { h += `<div class="warn"><b>⚠️ ${esc(u.s)} ${esc(u.e)}</b><span>${esc(u.i)}</span></div>`; });
  h += `<div class="mean"><span class="tag">Türkçesi</span><b>${esc(x.tr)}</b>${x.ac ? `<p>${esc(x.ac)}</p>` : ""}</div>`;
  if (x.cek) h += `<div class="cek"><span class="tag">Biçimleri</span>${esc(x.cek)}</div>`;
  if (x.k.length) h += `<div class="kal"><span class="tag">Kalıplar</span>` + x.k.map(k => `<div class="kr">${sayBtn(k.a, k.e + " dinle")}<div><div class="ke">${kalHtml(k)}</div><div class="kt">${esc(k.t)}</div></div></div>`).join("") + `</div>`;
  h += `<details class="ipa"><summary>Fonetik yazımı göster</summary><p>${esc(x.ipa)}</p><small>Uluslararası Fonetik Alfabe (Amerikan okunuşu). Türkçe harfli okunuş yaklaşıktır; en doğrusu sesi dinlemek.</small></details>`;
  return h + `</div>`;
}

/* ---------- ders ekranı ---------- */
function vRun(){
  const it = L.items[L.k], n = L.items.length, exam = L.kind === "sinav";
  let h = `<div class="runtop"><button class="x" data-act="quit" aria-label="Dersi kapat">✕</button><div class="prog"><i style="width:${(100 * L.k / n).toFixed(1)}%"></i></div><span class="cnt">${L.k + 1}/${n}</span></div>`;
  if (it.k === "card") {
    const tag = L.kind === "lv" ? `${it.r < L.r0 ? "Kelime" : "Yeni kelime"} ${it.j + 1}/${it.n} · Tur ${it.r + 1}/${L.R}${it.r < L.r0 ? " · yeniden" : ""}` : "Yeni kelime";
    return h + `<div class="newtag">${tag}</div>` + cardHtml(it.w, true) + `<button class="primary wide" data-act="next">Devam</button>`;
  }
  if (it.k === "info") {      /* ezber sınavının girişi: turlar bitti, seviyenin bütün kelimeleri tek tek sorulacak */
    return h + `<section class="endc finintro"><div class="big">🏁</div><h2>Son adım: ezber sınavı</h2>`
      + `<p class="lead">Bu ${L.kind === "lv" && M.levels().find(l => l.key === L.arg).bonus ? "bölümün" : "seviyenin"} <b>${it.n} kelimesi</b> tek tek sorulacak. Hepsini doğru yapınca biter.</p>`
      + `<p class="foot">Yanlış yaptığın kelime, iki kez doğru yapana kadar geri gelir. Acele etme; ezber burada oturur.</p></section>`
      + `<button class="primary wide" data-act="next" id="nextb">Sınava başla</button>`;
  }
  const q = Q;
  if (q.t === 7) return h + vMatch(it);
  h += `<div class="q"><div class="ql">${rtag(it)}${it.hat ? "Hatırla: " : ""}${esc(q.label)}</div>`;
  if (q.t === 1 || q.t === 8) h += `<div class="listen">${sayBtn(q.say, "Tekrar dinle", "xl")}${exam ? "" : `<button class="slow" data-act="slow" data-n="${q.say}">🐢 Yavaş</button>`}</div>`;
  else if (q.t === 2) h += `<div class="show"><b>${esc(q.show)}</b>${sayBtn(q.say, "Dinle")}</div>`;
  else if (q.t === 6) h += `<div class="show"><b>${esc(q.show)}</b></div>`;
  else if (q.t === 3 || q.t === 33) h += `<div class="show tr"><b>${esc(q.tr)}</b></div>`;
  else if (q.t === 4) h += `<div class="sent">${A ? kalHtml(q.k) : blankHtml(q.k)}</div><div class="sent-tr">${esc(q.k.t)}</div>`;
  else if (q.t === 5) h += `<div class="listen">${sayBtn(q.say, "Tekrar dinle", "xl")}${exam ? "" : `<button class="slow" data-act="slow" data-n="${q.say}">🐢 Yavaş</button>`}</div>`;
  if (q.t === 33) {
    const built = (A ? A.built : q.built) || [];
    h += `<div class="slots" aria-label="Dizdiğin kelime">${built.length ? built.map((ti, i) => `<button class="tile in" data-act="untile" data-i="${i}"${A ? " disabled" : ""}>${esc(q.tiles[ti])}</button>`).join("") : `<span class="ph">Harflere dokun</span>`}</div>`;
    h += `<div class="tiles">${q.tiles.map((c, i) => `<button class="tile" data-act="tile" data-i="${i}"${built.indexOf(i) >= 0 || A ? " disabled" : ""}>${esc(c)}</button>`).join("")}</div>`;
    if (!A) h += `<div class="two"><button class="secondary" data-act="clr"${built.length ? "" : " disabled"}>Sil</button><button class="primary" data-act="chk"${built.length ? "" : " disabled"}>Kontrol et</button></div>`
      + `<button class="ghost wide idk" data-act="idk">Hatırlamadım, cevabı göster</button>`;
  } else {
    h += `<div class="opts${q.t === 5 ? " long" : ""}">` + q.opts.map((o, i) => {
      let cls = "opt";
      if (A) { if (i === q.ans) cls += " right"; else if (i === A.pick) cls += " wrong"; else cls += " dim"; }
      return `<button class="${cls}" data-act="pick" data-i="${i}"${A ? " disabled" : ""}>${esc(o.x)}</button>`;
    }).join("") + `</div>`;
  }
  h += `</div>`;
  if (A) {
    const x = q.w;
    const right = q.t === 4 || q.t === 5 ? kalHtml(q.k) : `<b>${esc(x.w)}</b> = ${esc(x.tr)}`;
    h += `<div class="fb ${A.ok ? "good" : "bad"}"><div class="fbh">${A.ok ? `✓ Doğru! <small>+${exam ? 20 : 10}</small>` : "✗ Doğrusu:"}</div>`
      + `<div class="fbr">${right}${q.t === 5 ? `<div class="kt">${esc(q.k.t)}</div>` : ""}</div>`
      + `<div class="fbo">${sayBtn(q.t === 4 || q.t === 5 ? q.k.a : x.af, "Dinle")}<span>Okunuş: <b>${x.oh}</b></span></div>`
      + (A.msg ? `<div class="fbm">${A.msg}</div>` : "")
      + (!A.ok && !exam ? `<div class="fbm">Bu kelime, iki kez doğru yapana kadar yeniden sorulacak.</div>` : "")
      + `<button class="primary wide" data-act="next" id="nextb">Devam</button></div>`;
  }
  return h;
}
/* seviyede soru başlığının önündeki küçük etiket: hangi tur / hangi bölüm */
const rtag = it => L && it && it.r !== undefined && (L.kind === "lv" || L.kind === "lvt") ? `<span class="rt">${it.fin ? "Ezber sınavı" : (L.kind === "lv" ? "Tur" : "Bölüm") + " " + (it.r + 1) + "/" + L.R}</span>` : "";
/* eşleştirme: soldaki İngilizceye, sonra sağdaki Türkçesine dokunulur; yanlış çift kırmızı yanıp söner */
function vMatch(it){
  const q = Q, n = q.ws.length, good = n - q.bad.size;
  const hint = q.old && q.old.length ? `Bu turun ${q.nw} kelimesi + önceki turlardan ${q.old.length} kelime. İngilizceye dokun, sonra Türkçesine.` : "İngilizce kelimeye dokun, sonra Türkçesine.";
  let h = `<div class="q"><div class="ql">${rtag(it)}Eşleştir</div><p class="mhint">${A ? "Bitti." : hint}</p><div class="match"><div class="mc">`
    + q.L.map((x, i) => { const d = q.ok.has(x.w); return `<button class="mb en${d ? " done" : q.sl === i ? " sel" : q.fl && q.fl[0] === i ? " wrong" : ""}" data-act="ml" data-i="${i}"${d || A ? " disabled" : ""}>${esc(x.w)}</button>`; }).join("")
    + `</div><div class="mc">`
    + q.R.map((o, i) => { const d = q.ok.has(o.w); return `<button class="mb tr${d ? " done" : q.sr === i ? " sel" : q.fl && q.fl[1] === i ? " wrong" : ""}" data-act="mr" data-i="${i}"${d || A ? " disabled" : ""}>${esc(o.x)}</button>`; }).join("")
    + `</div></div></div>`;
  if (A) {
    h += `<div class="fb ${A.ok ? "good" : "bad"}"><div class="fbh">${A.ok ? "✓ Hepsini ilk denemede doğru eşleştirdin!" : `${good} / ${n} ilk denemede doğru`} <small>+${10 * good}</small></div>`
      + `<div class="fbr">${q.ws.map(x => `<div class="mr">${sayBtn(x.af, x.w + " dinle")}<span><b>${esc(x.w)}</b> = ${esc(x.tr)}${q.bad.has(x.w) ? ' <em class="xm">✗</em>' : ""}</span></div>`).join("")}</div>`
      + (A.ok ? "" : `<div class="fbm">✗ işaretli kelimeler ${L.kind === "lvt" ? "bu bölümün" : "turun"} sonunda, iki kez doğru yapana kadar yeniden sorulacak.</div>`)
      + (A.msg ? `<div class="fbm">${A.msg}</div>` : "")
      + `<button class="primary wide" data-act="next" id="nextb">Devam</button></div>`;
  }
  return h;
}
function mTap(side, i){
  const q = Q; if (!q || A || q.t !== 7) return;
  if (side === "l") { if (q.ok.has(q.L[i].w)) return; q.sl = i; play(q.L[i].af); }
  else { if (q.ok.has(q.R[i].w)) return; q.sr = i; }
  q.fl = null;
  if (q.sl >= 0 && q.sr >= 0) {
    const a = q.L[q.sl], b = q.R[q.sr];
    if (a.w === b.w) { q.ok.add(a.w); beep(true); }
    else { q.bad.add(a.w); q.fl = [q.sl, q.sr]; beep(false); setTimeout(() => { if (Q === q && q.fl && !A) { q.fl = null; draw(); } }, 700); }
    q.sl = -1; q.sr = -1;
    if (q.ok.size === q.ws.length) return matchDone();
  }
  draw();
}
function matchDone(){
  const r = M.answerMatch(L, L.items[L.k], Q.bad);
  persist();
  A = {ok: Q.bad.size === 0, msg: r.lost ? "Ezberlenmiş sayılan bir kelimede yanlış yaptın; sayaç 1 düştü. Yeniden ezberlenince geri sayılır." : r.got ? "🎉 Bir kelimeyi ezberledin! Sayaç arttı." : ""};
  draw();
  r.badges.forEach(id => { const b = M.badgeList().find(x => x.id === id); if (b) setTimeout(() => toast(b.ic + " Yeni rozet: " + b.ac), 900); });
  const nb = $("nextb"); if (nb) try { nb.focus({preventScroll: true}); } catch (e) {}
}
function showItem(){
  const it = L.items[L.k];
  A = null; Q = null;
  if (!it) return endLesson();
  const k0 = L.k, L0 = L, still = () => L === L0 && L.k === k0 && view === "run";      /* gecikmeli ses, kişi o arada ilerlediyse çalmaz */
  if (it.k === "card") { M.introduce(it.w); persist(); view = "run"; draw(true); setTimeout(() => { if (still()) play(it.w.af); }, 250); return; }
  if (it.k === "info") { view = "run"; draw(true); return; }
  if (it.k === "m") { Q = Object.assign(M.matchQ(it, L), {sl: -1, sr: -1, ok: new Set(), bad: new Set(), fl: null}); view = "run"; draw(true); return; }
  Q = M.question(it); if (Q.t === 33) Q.built = [];
  view = "run"; draw(true);
  const n = Q.say; if (n) setTimeout(() => { if (still() && !A) play(n); }, 250);
}
function answer(ok, pick, built){
  const it = L.items[L.k];
  const r = M.answer(L, it, Q, ok);
  if (L.kind === "sinav" && !ok) L.wrong.push(it.w);
  persist();
  let msg = "";
  if (r.lost) msg = "Bu kelime “ezberlendi” sayılıyordu; yanlış yapınca sayaç 1 düştü. Yeniden ezberlenince geri sayılır.";
  else if (r.got) msg = "🎉 Bu kelimeyi ezberledin! Sayaç 1 arttı.";
  A = {ok, pick, built, msg};
  beep(ok);
  draw();
  const n = Q.t === 4 || Q.t === 5 ? Q.k.a : Q.w.af, L0 = L, k0 = L.k;
  setTimeout(() => { if (L === L0 && L.k === k0 && view === "run") play(n); }, ok ? 380 : 450);
  r.badges.forEach(id => { const b = M.badgeList().find(x => x.id === id); if (b) setTimeout(() => toast(b.ic + " Yeni rozet: " + b.ac), 900); });
  const nb = $("nextb"); if (nb) try { nb.focus({preventScroll: true}); } catch (e) {}
}
function endLesson(){
  if (L.kind === "lv" || L.kind === "lvt") { lvR = Object.assign(M.levelFinish(L), {xp: L.xp, ok: L.ok, bad: L.bad, kind: L.kind}); persist(); view = "lvend"; draw(true); return; }
  if (L.kind === "sinav") { examR = Object.assign(M.examFinish(L), {n: L.arg, ok: L.ok, bad: L.bad, wrong: L.wrong, xp: L.xp}); persist(); view = "exres"; draw(true); return; }
  endR = Object.assign(M.finish(L), {xp: L.xp, ok: L.ok, bad: L.bad, kind: L.kind, newN: L.newN, revN: L.revN}); persist();
  view = "end"; draw(true);
}
function start(kind, arg, arg2){
  const from = view;
  /* önce tekrar, sonra yeni (15 Aralık 2026): zamanı gelen günlük tekrar varken yeni kelime getiren seviye başlamaz; tekrar açılır */
  if (kind === "lv" || kind === "lvb") {
    const due = M.reviewFirst(arg);
    if (due) { const lv = M.levels().find(l => l.key === String(arg)); toast(`Önce günlük tekrar: ${due} kelime. Bitince ${lv ? lv.ad : "seviye"} açılır.`); kind = "gun"; arg = undefined; }
  }
  L = kind === "sinav" ? M.exam(arg) : kind === "lv" ? M.levelLesson(arg, "ders") : kind === "lvb" ? M.levelLesson(arg, "bastan") : kind === "tur" ? M.levelLesson(arg, "tur", arg2)
    : kind === "lvt" ? M.levelLesson(arg, "tekrar") : M.lesson(kind, arg);
  persist();
  if (!L || !L.items.length) { toast(kind === "yanlis" ? "Çalışılacak yanlış yok." : kind === "serbest" ? "Önce bir seviyeye başla; öğrendiğin kelimeler burada sorulur." : "Şu an yapılacak bir şey yok."); L = null; return; }
  if (from === "words") { origin = "words"; wordsY = window.scrollY; } else if (from === "home" || from === "wrongs" || from === "exintro" || from === "exams") origin = "home";
  L.k = 0; showItem();
}
function vEnd(){
  const r = endR, cur = M.current();
  let h = `<section class="endc"><div class="big">👍</div><h2>${r.kind === "yanlis" ? "Çalışma bitti" : r.kind === "serbest" ? "Karışık tekrar bitti" : "Günlük tekrar bitti"}</h2>`
    + `<div class="endst"><div><b>+${r.xp}</b><small>puan</small></div><div><b>${r.streak}</b><small>gün seri 🔥</small></div><div><b>${r.mem > 0 ? r.mem : 0}</b><small>bugün ezberlenen</small></div></div>`
    + `<p>${r.ok} doğru · ${r.bad} yanlış</p>`
    + `<p class="lead">${r.goalNew ? "Bugünün hedefi tamam. 👏 " : ""}${r.tomorrow ? `Yarın <b>${r.tomorrow}</b> kelime tekrar edilecek. Kelimeler unutulmaya başlamadan sorulur; her gün birkaç dakika yeter.` : nextText(M.today())}</p>`
    + (r.kind === "serbest" && r.bad ? `<p class="foot">Yanlış yaptığın kelimeler yarın günlük tekrarda yeniden sorulacak ve Yanlışlarım'a girdi.</p>` : "") + `</section>`;
  if (r.kind === "serbest" && M.freeList().length) h += `<button class="primary wide" data-act="start" data-k="serbest">Bir tur daha (başka kelimeler)</button>`;
  if (cur) h += `<button class="${r.kind === "serbest" ? "secondary" : "primary"} wide" data-act="lv" data-k="${cur.key}">Seviyelere devam et (${esc(cur.ad)})</button>`;
  return h + `<button class="${cur || r.kind === "serbest" ? "secondary" : "primary"} wide" data-act="go" data-v="home">Ana ekran</button>`;
}
/* seviye, seviye tekrarı ya da tek tur tekrarı bitince */
function vLvEnd(){
  const r = lvR, lv = r.lv, nx = r.next, rev = r.kind === "lvt", n = lv.ws.length, again = !rev && !r.single && r.was;
  const ws = r.single ? M.rounds(lv.ws)[r.ri] : lv.ws, goal = r.goalNew ? "Bugünün hedefi tamam. 👏 " : "";
  const title = r.single ? `${esc(lv.ad)} · Tur ${r.ri + 1} yeniden yapıldı` : rev ? `${esc(lv.ad)} tekrarı bitti` : again ? `${esc(lv.ad)} yeniden bitti` : `${esc(lv.ad)} bitti!`;
  const lead = r.single ? "Bu turun kelimeleri günlük tekrarda sorulmaya devam edecek. İstediğin turu istediğin kadar yeniden yapabilirsin."
    : rev ? goal + "Bu kelimeler günlük tekrarda yeniden sorulacak."
    : again ? goal + "Seviyeyi baştan sona bir kez daha yaptın. Kelimeler günlük tekrarda sorulmaya devam edecek."
    : goal + `Ezber sınavında ${n} kelimenin hepsini doğru yaptın. Yarından itibaren günlük tekrarda sorulacaklar; ezber orada kalıcı olur.`;
  let h = `<section class="endc"><div class="big">${rev || r.single || again ? "🔁" : "🎉"}</div><h2>${title}</h2>`
    + `<div class="endst"><div><b>+${r.xp}</b><small>puan</small></div><div><b>${r.streak}</b><small>gün seri 🔥</small></div><div><b>${M.levels().filter(l => !l.bonus && l.done).length}</b><small>biten seviye</small></div></div>`
    + `<p>${r.ok} doğru · ${r.bad} yanlış</p><p class="lead">${lead}</p></section>`;
  h += `<section class="panel"><div class="lh">${r.single ? "Bu turun kelimeleri" : "Bu seviyenin kelimeleri"}</div><div class="chips cl">` + ws.map(x => `<button class="ch ${M.status(x)}" data-act="det" data-w="${esc(x.w)}">${esc(x.w)}</button>`).join("") + `</div></section>`;
  if (r.single) {
    h += `<button class="primary wide" data-act="tur" data-k="${lv.key}" data-r="${r.ri}">Bu turu bir kez daha yap</button>`;
    if (r.ri + 1 < lv.r) h += `<button class="secondary wide" data-act="tur" data-k="${lv.key}" data-r="${r.ri + 1}">Sonraki turu yeniden yap (Tur ${r.ri + 2})</button>`;
    else if (lv.cur) h += `<button class="secondary wide" data-act="lv" data-k="${lv.key}">Seviyeye kaldığın yerden devam et (Tur ${lv.r + 1})</button>`;
    return h + `<button class="secondary wide" data-act="go" data-v="words">Seviyeler</button><button class="ghost wide" data-act="go" data-v="home">Ana ekran</button>`;
  }
  if (nx) h += `<button class="primary wide" data-act="lv" data-k="${nx.key}">${again || (rev && r.was && nx.n !== lv.n + 1) ? `Kaldığın seviyeye dön (${esc(nx.ad)})` : `Sıradaki seviyeye geç (${esc(nx.ad)})`}</button>`;
  if (!rev) h += `<button class="${nx ? "secondary" : "primary"} wide" data-act="lvt" data-k="${lv.key}">${n} kelimeyi bir kez daha tekrar et</button>`;
  if (!nx && !lv.bonus) h += M.counts().avail >= M.counts().N
    ? `<p class="note">Bu son seviyeydi: ${M.counts().N} kelimenin tamamını gördün. Ezberin oturması için günlük tekrarı sürdür; bitirdiğin seviyeleri Seviyeler'den yeniden yapabilirsin.</p>`
    : `<p class="note">Sıradaki seviye yakında eklenecek. O zamana kadar günlük tekrarı yap; bitirdiğin seviyeleri Seviyeler'den yeniden yapabilirsin.</p>`;
  if (rev) h += `<button class="secondary wide" data-act="lvt" data-k="${lv.key}">Bir kez daha tekrar et</button>`;
  if (lv.bonus) h += `<button class="secondary wide" data-act="go" data-v="words" data-b="1">Bonus bölümlere dön</button>`;
  else if (again || rev) h += `<button class="secondary wide" data-act="go" data-v="words">Seviyeler</button>`;
  return h + `<button class="ghost wide" data-act="go" data-v="home">Ana ekran</button>`;
}

/* ---------- sınavlar ---------- */
function vExams(){
  let h = `<div class="bk"><button class="x" data-act="go" data-v="home" aria-label="Geri">←</button><h2>Sınavlar</h2></div>`
    + `<p class="lead">Her 50 yeni kelimede bir karışık sınav açılır: 25 soru (20'si o 50 kelimeden, 5'i öncekilerden), bütün soru türleri, ipucu yok. Sınavda yanlış yaptığın kelime yeniden sık sorulmaya başlar ve Yanlışlarım'a girer.${D.N % 50 >= 15 ? ` Son ${D.N % 50} kelimenin de kendi sınavı var.` : ""} Sonda 60 soruluk büyük sınav var.</p><div class="exl">`;
  M.exams().forEach(e => {
    h += `<div class="exr${e.open ? "" : " lock"}"><div><b>${e.big ? "🏆 Büyük sınav" : "🎓 " + e.n + ". sınav"}</b><small>${e.big ? D.N + " kelimenin hepsinden" : e.from + "–" + e.to + ". kelimeler"} · ${e.q} soru</small></div>`
      + (e.open ? `<button class="secondary" data-act="exam" data-n="${e.n}">${e.r ? `Yeniden (en iyi %${e.r.b})` : "Başla"}</button>` : `<span class="lk">🔒 ${e.to} kelimede açılır</span>`) + `</div>`;
  });
  return h + `</div>`;
}
function vExIntro(){
  const e = M.exams().find(x => x.n === back.n);
  return `<div class="bk"><button class="x" data-act="go" data-v="exams" aria-label="Geri">←</button><h2>${e.big ? "Büyük sınav" : e.n + ". sınav"}</h2></div>`
    + `<section class="panel"><p class="lead">${e.q} soru · ${e.big ? D.N + " kelimenin hepsinden" : e.from + "–" + e.to + ". kelimelerden"}. İpucu ve yavaş dinleme yok. Her doğru +20 puan.</p>`
    + `<p class="foot">Yanlış yaptığın kelimeler ertesi gün yeniden sorulur ve Yanlışlarım listesine girer. %80 ve üstü rozet kazandırır.</p></section>`
    + `<button class="primary wide" data-act="exstart" data-n="${e.n}">Sınava başla</button>`;
}
function vExRes(){
  const r = examR;
  let h = `<section class="endc"><div class="big">${r.pc >= 80 ? "🏅" : "📝"}</div><h2>Sınav sonucu: %${r.pc}</h2><p>${r.ok} doğru · ${r.bad} yanlış · +${r.xp} puan</p>`
    + `<p class="lead">${r.pc >= 80 ? "Harika! Bu sınavın rozetini kazandın." : "Yanlış yaptığın kelimeler ertesi gün yeniden sorulacak. İstersen sınavı sonra yeniden çöz."}</p></section>`;
  if (r.wrong.length) h += `<section class="panel"><div class="lh">Yanlış yaptıkların</div>` + r.wrong.map(x => `<button class="wrow" data-act="det" data-w="${esc(x.w)}"><b>${esc(x.w)}</b><span>${esc(x.tr)}</span></button>`).join("") + `</section>`;
  return h + `<button class="primary wide" data-act="go" data-v="home">Ana ekran</button>`;
}

/* ---------- Kelimelerim ---------- */
function vWords(){
  const c = M.counts(), LS = M.levels(), anyCur = LS.some(l => l.cur);
  let h = `<div class="bk"><button class="x" data-act="go" data-v="home" aria-label="Geri">←</button><h2>Seviyeler</h2></div>`
    + `<p class="foot">Her seviye 15 kelime: 3'er kelimelik 5 tur, sonunda ezber sınavı. <b>Bitirdiğin her turu ve her seviyeyi istediğin zaman yeniden yapabilirsin:</b> seviyeye dokun, turun yanındaki “Yeniden” düğmesine ya da alttaki düğmelere bas. Yeniden yapmak ilerlemeni silmez.</p>`
    + `<div class="legend"><span class="ch ezber">ezberlendi</span><span class="ch ogren">öğreniliyor</span><span class="ch yok">başlanmadı</span><span class="ch lock">yakında</span></div>`
    + `<p class="foot">Ezberlenen <b>${c.mem}</b> · öğreniliyor <b>${c.intro - c.mem}</b> · hazır <b>${c.avail}</b> / ${c.N}. Bir kelimeye dokununca kartı açılır.</p>`;
  const lastDone = LS.filter(l => !l.bonus && l.done).pop();
  LS.filter(l => !l.bonus).forEach(l => {
    /* kendiliğinden açık gelen: sıradaki seviye (hepsi bittiyse son biten); ötekiler dokununca açılır */
    const open = openDay[l.n] !== undefined ? openDay[l.n] : l.cur || (!anyCur && lastDone === l);
    const st = !l.avail ? "yakında" : l.done ? `✓ bitti · ${l.mem} / ${l.ws.length} ezber` : l.cur ? (l.fin ? "son adım: ezber sınavı" : l.r ? `devam: tur ${l.r + 1} / ${l.R}` : "sıradaki") : "🔒 kilitli";
    h += `<section class="day${l.avail ? "" : " locked"}${l.cur ? " cur" : ""}${l.done ? " fin" : ""}" id="lv${l.n}"><button class="dh" data-act="day" data-g="${l.n}" aria-expanded="${open ? "true" : "false"}"><b>${esc(l.ad)}</b><span>${st}</span><i>${open ? "▾" : "▸"}</i></button>`;
    if (open) {
      const chip = x => `<button class="ch ${M.status(x)}" data-act="det" data-w="${esc(x.w)}">${esc(x.w)}</button>`;
      if (l.avail && l.open) {      /* turlar ayrı ayrı: biten turun yanında "Yeniden" */
        h += `<div class="rnds">` + M.rounds(l.ws).map((g, ri) => `<div class="rnd${ri < l.r ? " ok" : ""}"><span class="rn">Tur ${ri + 1}${ri < l.r ? " ✓" : ""}</span><div class="chips cl">${g.map(chip).join("")}</div>`
          + (ri < l.r ? `<button class="rb" data-act="tur" data-k="${l.key}" data-r="${ri}" aria-label="${esc(l.ad)}, Tur ${ri + 1}: yeniden yap">Yeniden</button>` : ri === l.r ? `<span class="rs">sıradaki</span>` : `<span class="rs"></span>`) + `</div>`).join("") + `</div>`;
        h += `<div class="lva">` + (l.done ? `<button class="secondary" data-act="lvt" data-k="${l.key}">${l.ws.length} kelimeyi tekrar et</button><button class="secondary" data-act="lv" data-k="${l.key}">Baştan yap</button>`
          : `<button class="primary" data-act="lv" data-k="${l.key}">${l.fin ? "Ezber sınavına başla" : l.r ? `Devam et (Tur ${l.r + 1})` : "Başla"}</button>` + (l.r ? `<button class="secondary" data-act="lvb" data-k="${l.key}">Baştan başla</button>` : "")) + `</div>`;
      } else {
        h += `<div class="chips">` + D.ALL.filter(a => a[1] === l.n).map(a => { const x = BY[a[0]]; return x ? chip(x) : `<span class="ch lock">${esc(a[0])}</span>`; }).join("") + `</div>`;
        if (l.avail) h += `<div class="lva"><p class="foot">🔒 Seviye ${l.n - 1} bitince açılır.</p></div>`;
      }
    }
    h += `</section>`;
  });
  h += `<section class="panel" id="bonus"><div class="lh">Bonus bölümler</div><p class="foot">${fmt(c.N)} kelimenin dışında; ayrı sayılır. İstediğin zaman başlayabilirsin.</p>`;
  LS.filter(l => l.bonus).forEach(l => {
    const b = D.B.find(y => y.id === l.id);
    h += `<div class="exr${l.avail ? "" : " lock"}"><div><b>${esc(l.ad)}</b><small>${b.n} kelime${l.avail ? (l.done ? " · ✓ bitti" : l.fin ? " · ezber sınavı kaldı" : l.r ? ` · tur ${l.r + 1} / ${l.R}` : "") + ` · ezber ${l.mem} / ${l.ws.length}` : ""}</small></div>`
      + (l.avail ? (l.done ? `<span class="bb"><button class="secondary" data-act="lvt" data-k="${l.key}">Tekrar et</button><button class="secondary" data-act="lv" data-k="${l.key}">Baştan yap</button></span>`
        : `<button class="secondary" data-act="lv" data-k="${l.key}">${l.r ? "Devam et" : "Başla"}</button>`) : `<span class="lk">yakında</span>`) + `</div>`;
    if (l.avail) h += `<div class="chips bch">` + l.ws.map(x => `<button class="ch ${M.status(x)}" data-act="det" data-w="${esc(x.w)}">${esc(x.w)}</button>`).join("") + `</div>`;
  });
  return h + `</section>`;
}
function vDet(){
  const x = BY[detail], s = M.st(x);
  let h = `<div class="bk"><button class="x" data-act="go" data-v="${back}" aria-label="Geri">←</button><h2>${esc(x.w)}</h2></div>` + cardHtml(x, false);
  if (s) {
    const ok = M.memo(x), parts = [];
    parts.push(`${s.d.length} farklı günde doğru` + (s.d.length >= 3 ? " ✓" : " (3 gerekir)"));
    parts.push("Türkçeden İngilizceye " + (s.t3 ? "✓" : "henüz yok"));
    parts.push("sesle " + (s.au ? "✓" : "henüz yok"));
    parts.push(`kutu ${s.b}` + (s.b >= 4 ? " ✓" : " (4 gerekir)"));
    const dd = s.due - M.today();
    h += `<section class="panel"><div class="lh">${ok ? "✓ Ezberlendi" : s.b === 0 ? "Yeni" : "Öğreniliyor"}</div><p class="foot">${parts.join(" · ")}</p>`
      + `<p class="foot">${s.b === 0 ? "Seviyesi bitince günlük tekrara girer." : dd <= 0 ? "Bugün günlük tekrarda sorulacak." : dd === 1 ? "Yarın günlük tekrarda sorulacak." : dd + " gün sonra günlük tekrarda sorulacak."}</p></section>`;
  } else h += `<p class="foot">Bu kelimeye henüz başlamadın. ${x.bs ? "Bonus bölümünü başlatınca" : "Seviye " + x.g + " sırası gelince"} karşına çıkar.</p>`;
  return h;
}

/* ---------- Yanlışlarım ---------- */
function vWrongs(){
  const ws = M.wrongs();
  let h = `<div class="bk"><button class="x" data-act="go" data-v="home" aria-label="Geri">←</button><h2>Yanlışlarım</h2></div>`
    + `<p class="lead">Son zamanlarda yanlış yaptığın ve henüz yerine oturmamış kelimeler. Burada istediğin kadar çalışabilirsin. Bir kelime, <b>günlük tekrarda</b> iki kez üst üste doğru bilinince listeden çıkar.</p>`;
  if (!ws.length) return h + `<section class="panel"><p class="lead">Şu an listede kelime yok. 👏</p></section>`;
  h += `<button class="primary wide" data-act="start" data-k="yanlis">Bunları çalış (${Math.min(30, ws.length)} kelime)</button><section class="panel">`
    + ws.map(x => `<button class="wrow" data-act="det" data-w="${esc(x.w)}"><b>${esc(x.w)}</b><span>${esc(x.tr)}</span></button>`).join("") + `</section>`;
  return h;
}

/* ---------- internetsiz kullanım: bütün sesler telefona (Cache Storage) indirilir; sw.js internet yokken oradan çalar ----------
   ingilizce app.js'den uyarlandı (11 Aralık 2026). Dinlenen her ses zaten kendiliğinden önbelleğe girer; düğme kalanları toplu indirir.
   İndirme kaldığı yerden sürer (önbellekte olan atlanır); ?dl ile istenir ki service worker karışmasın. */
const SES = "kb-ses-1", DLOK = WEB && typeof caches !== "undefined" && "serviceWorker" in navigator;
const ANUMS = Array.from(new Set([].concat(...W.map(x => [x.af, x.am].concat(x.k.map(k => k.a)))))).filter(Boolean).sort((a, b) => a - b);
const DLKEY = KEY + "-dl";
const dl = {have: -1, busy: false, err: "", del: 0, on: (() => { try { return !!localStorage.getItem(DLKEY); } catch (e) { return false; } })()};
const offlineMissing = () => DLOK && dl.have >= 0 && dl.have < ANUMS.length;
const mbLeft = () => Math.max(1, Math.round(AMB * (ANUMS.length - Math.max(0, dl.have)) / Math.max(1, ANUMS.length)));
async function dlCount(){
  const c = await caches.open(SES), s = new Set();
  (await c.keys()).forEach(r => { const m = /\/a\/(\d+)\.mp3$/.exec(r.url); if (m) s.add(+m[1]); });
  dl.have = ANUMS.filter(n => s.has(n)).length;
  return s;
}
let dlT = 0;
function dlShow(){
  const t = Date.now(); if (t - dlT < 200 && dl.have < ANUMS.length) return; dlT = t;
  const i = $("dli"), x = $("dlt"), pc = Math.floor(100 * dl.have / ANUMS.length);
  if (i) i.style.width = pc + "%";
  if (x) x.textContent = fmt(dl.have) + " / " + fmt(ANUMS.length) + " · %" + pc;
}
async function dlStart(){
  if (dl.busy || !DLOK) return;
  dl.busy = true; dl.err = ""; dl.del = 0; dl.on = true;
  try { localStorage.setItem(DLKEY, "1"); } catch (e) {}
  draw();
  try { if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => {}); } catch (e) {}
  let stop = "", fail = 0;
  try {
    const c = await caches.open(SES), s = await dlCount(), todo = ANUMS.filter(n => !s.has(n));
    let i = 0; dlShow();
    const one = async n => {
      const u = "a/" + n + ".mp3";
      for (let t = 0; t < 3 && !stop; t++) {
        try {
          const r = await fetch(u + "?dl", {cache: "no-store"});
          if (r.status !== 200) throw new Error("http " + r.status);
          await c.put(u, r); dl.have++; dlShow(); return;
        } catch (e) {
          if (e && e.name === "QuotaExceededError") { stop = "yer"; return; }
          await new Promise(ok => setTimeout(ok, 700 * (t + 1)));
        }
      }
      if (++fail >= 12) stop = stop || "ag";
    };
    const work = async () => { while (!stop && i < todo.length) await one(todo[i++]); };
    await Promise.all([work(), work(), work(), work()]);
    await dlCount();
  } catch (e) { stop = stop || "ag"; }
  if (dl.have < ANUMS.length) dl.err = stop === "yer" ? "Telefonda yer kalmadı. Biraz yer açıp yeniden dene; inen sesler silinmedi."
    : navigator.onLine === false ? "İnternet bağlantısı kesildi. Bağlanınca kaldığı yerden devam edebilirsin."
    : "Bazı sesler inmedi. Biraz sonra kaldığı yerden devam et.";
  else toast("Bütün sesler telefonda. Artık internetsiz de çalışır.");
  dl.busy = false;
  if (view === "home" || view === "tools") draw();
}
async function dlDelete(){
  dl.del = 0;
  try { await caches.delete(SES); } catch (e) {}
  dl.on = false; try { localStorage.removeItem(DLKEY); } catch (e) {}
  try { await dlCount(); } catch (e) { dl.have = 0; }
  if (view === "home" || view === "tools") draw();
}
function vOffline(top){
  if (!DLOK || dl.have < 0) return "";
  const N = ANUMS.length, full = dl.have >= N;
  let h = `<section class="panel${top ? " hl" : ""}"><div class="lh">İnternetsiz kullanım</div>`;
  if (dl.busy) {
    const pc = Math.floor(100 * dl.have / N);
    h += `<p class="lead">Sesler telefona iniyor…</p><div class="dlb"><span class="tr"><i id="dli" style="width:${pc}%"></i></span><b id="dlt">${fmt(dl.have)} / ${fmt(N)} · %${pc}</b></div>`
      + `<p class="foot">Bu sırada ders çözebilirsin. Uygulamayı kapatırsan sonra kaldığı yerden devam eder.</p>`;
  } else if (full) {
    h += `<p class="lead">✓ Bütün sesler telefonda. İnternet olmadan da her kelime sesli çalışır.</p>`;
    h += dl.del ? `<p class="foot">Sesler telefondan silinsin mi? İnternet varken yine sesli çalışır; internetsiz kullanmak için yeniden indirmen gerekir.</p><div class="two"><button class="secondary" data-act="dldel2">Sil</button><button class="secondary" data-act="dlno">Vazgeç</button></div>`
      : `<button class="ghost" data-act="dldel">Sesleri telefondan sil${AMB ? ` (yaklaşık ${AMB} MB yer açar)` : ""}</button>`;
  } else {
    h += dl.on ? `<p class="lead">Seslerin <b>${fmt(dl.have)} / ${fmt(N)}</b> tanesi telefonda. Kalanını da indir; internet olmadan da her kelime sesli çalışsın.</p>`
      : `<p class="lead">Bütün sesleri bir kez telefona indir; sonra internet olmadan da her kelime sesli çalışır.</p>`;
    if (dl.err) h += `<p class="foot err">${dl.err}</p>`;
    h += `<p class="foot">${AMB ? `İndirilecek: yaklaşık ${mbLeft()} MB. ` : ""}Wi-Fi'deyken indirmen iyi olur.${IOS && !STANDALONE ? " iPhone'da önce uygulamayı ana ekrana ekle (Araçlar'da anlatılıyor), sesleri ana ekrandaki uygulamadan indir." : ""}</p>`
      + `<button class="secondary" data-act="dl">${dl.on ? "Kaldığı yerden devam et" : "Sesleri telefona indir"}</button>`;
  }
  return h + `</section>`;
}

/* ---------- ilerleme yedeği: ilerleme bir koda (KB1-…) çevrilir, kişi kendine gönderir; başka telefonda yapıştırınca birleştirilir (hiçbir şey silinmez) ----------
   Kod: {v:1, w, xp, gd, ex, bd, bs, lv} → JSON → gzip → base64url. CompressionStream yoksa sıkıştırmasız: KB1J-…
   lv (seviyeler) 12 Aralık 2026'da eklendi; lv'siz eski yedek yüklenince seviyeler kelimelerden çıkarılır. */
const bk = {m: 0, code: "", copy: 0, txt: "", msg: "", busy: false};
const b64u = u => { let s = ""; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return btoa(s).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); };
const unb64u = t => { const s = atob(t.replace(/-/g, "+").replace(/_/g, "/")), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); return u; };
const gz = async (u, on) => new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(on ? new CompressionStream("gzip") : new DecompressionStream("gzip"))).arrayBuffer());
async function bkMake(){
  const o = {v: 1, w: S.w, xp: S.xp, gd: S.gd, ex: S.ex, bd: S.bd, bs: S.bs, lv: S.lv};
  const j = new TextEncoder().encode(JSON.stringify(o)), z = typeof CompressionStream !== "undefined";
  return (z ? "KB1-" : "KB1J-") + b64u(z ? await gz(j, true) : j);
}
const bkText = code => `Kelime Bavulu ilerleme yedeğim (${new Date().toLocaleDateString("tr-TR")}: ${M.counts().intro} kelime, ${fmt(S.xp)} puan).\nGeri yüklemek için uygulamada Araçlar → "Yedeği geri yükle"ye dokun ve bu mesajın tamamını yapıştır.\n\n${code}`;
async function bkLoad(txt){
  const m = /KB1(J?)-([A-Za-z0-9_-]{8,})/.exec(txt || "");
  if (!m) return "Yedek kodu bulunamadı. Kendine gönderdiğin mesajın tamamını kopyalayıp buraya yapıştır.";
  let o;
  try {
    let u = unb64u(m[2]);
    if (!m[1]) { if (typeof DecompressionStream === "undefined") return "Bu telefonun tarayıcısı yedeği açamıyor. Tarayıcıyı güncelleyip yeniden dene."; u = await gz(u, false); }
    o = JSON.parse(new TextDecoder().decode(u));
    if (!o || o.v !== 1 || typeof o.w !== "object") throw 0;
  } catch (e) { return "Kod okunamadı. Mesajın tamamını eksiksiz yapıştırdığından emin ol."; }
  const ch = M.merge(o);
  if (ch) { M.badges(); persist(); }
  return ch ? "" : "Bu yedekteki ilerlemenin hepsi zaten bu telefonda var.";
}
function vBackup(){
  let h = `<section class="panel"><div class="lh">İlerleme yedeği</div>`;
  if (bk.m === 1) {
    if (!bk.code) h += `<p class="lead">Yedek hazırlanıyor…</p>`;
    else {
      h += `<p class="lead">Yedeğin hazır. Kendine WhatsApp'tan gönder ya da bir yere kaydet. Yeni telefonda "Yedeği geri yükle" ile geri gelir.</p><div class="cta">`
        + (navigator.share && TOP ? `<button class="secondary" data-act="bkshare">Kendine gönder (WhatsApp vb.)</button>` : `<a class="secondary" href="https://wa.me/?text=${encodeURIComponent(bkText(bk.code))}" target="_blank" rel="noopener">WhatsApp'ta kendine gönder</a>`)
        + `<button class="secondary" data-act="bkcopy">${bk.copy === 1 ? "Kopyalandı" : "Yedeği kopyala"}</button><button class="ghost" data-act="bkno">Kapat</button></div>`;
      if (bk.copy === 2) h += `<pre class="copybox">${esc(bkText(bk.code))}</pre><p class="foot">Kopyalama izni verilmedi. Yukarıdaki metne basılı tutup tamamını seç ve kopyala.</p>`;
    }
  } else if (bk.m === 2) {
    h += `<p class="lead">Kendine gönderdiğin yedek mesajının tamamını kopyala, aşağıya yapıştır. Yedekteki ilerleme bu telefondakiyle birleşir; hiçbir şey silinmez.</p>`
      + `<textarea id="bkt" class="ti" rows="4" autocomplete="off" autocapitalize="none" autocorrect="off" spellcheck="false" placeholder="Yedek mesajını buraya yapıştır">${esc(bk.txt)}</textarea>`
      + (bk.msg ? `<p class="foot err">${bk.msg}</p>` : "")
      + `<div class="two"><button class="secondary" data-act="bkload"${bk.busy ? " disabled" : ""}>${bk.busy ? "Yükleniyor…" : "Yükle"}</button><button class="secondary" data-act="bkno">Vazgeç</button></div>`;
  } else {
    h += `<p class="lead">İlerlemen bu telefonda saklanıyor. Telefon değiştirirsen ya da tarayıcı verilerini silersen kaybolmasın diye arada bir yedek al.</p>`
      + `<div class="cta"><button class="secondary" data-act="bkmake">Yedek al</button><button class="secondary" data-act="bkput">Yedeği geri yükle</button></div>`;
  }
  return h + `</section>`;
}

/* ---------- günlük hatırlatma (14 Aralık 2026) ----------
   Uygulama kendisi bildirim gönderemez: bunun için bir sunucu ve telefonun kaydı gerekir, uygulama ise hiçbir veri toplamaz. Onun yerine
   telefonun kendi takvimine her gün yinelenen bir etkinlik kurdurulur; bildirimi takvim gönderir, bildirimdeki bağlantı uygulamayı açar.
   iPhone: build.py'nin ürettiği hazır dosya (h/<saat>.ics) Safari'de "Takvime ekle" ekranını açar. Android: Google Takvim'in hazır
   etkinlik bağlantısı. S.cfg.rem = {h saat, d kurulduğu gün} (kişi düğmeye basınca kurulmuş sayılır; "Yeniden kur" ile sıfırlanır),
   S.cfg.remNo = ana ekrandaki öneriye "Şimdi değil" denen gün (3 gün sonra yeniden önerilir). */
const REMH = Array.from({length: 18}, (_, i) => i + 6), REM_TITLE = "Kelime Bavulu: bugünkü tekrar", REM_URL = "https://ahmet571-es.github.io/kelime-bavulu/";
const pad2 = n => (n < 10 ? "0" : "") + n;
const remHour = () => { const h = +(S.cfg.remh === undefined ? 20 : S.cfg.remh); return REMH.indexOf(h) >= 0 ? h : 20; };
function remGoogle(h){
  const d = new Date(), day = d.getFullYear() + pad2(d.getMonth() + 1) + pad2(d.getDate());
  return "https://calendar.google.com/calendar/render?action=TEMPLATE&text=" + encodeURIComponent(REM_TITLE) + "&dates=" + day + "T" + pad2(h) + "0000/" + day + "T" + pad2(h) + "1000"
    + "&recur=" + encodeURIComponent("RRULE:FREQ=DAILY") + "&details=" + encodeURIComponent("Bugünkü kelime tekrarını yap; birkaç dakika yeter.\n" + REM_URL);
}
const remAsk = T => !S.cfg.rem && M.counts().intro >= 15 && (S.cfg.remNo === undefined || T - S.cfg.remNo >= 3);
function vReminder(){
  const h = remHour(), r = S.cfg.rem;
  let s = `<section class="panel" id="rem"><div class="lh">🔔 Günlük hatırlatma</div>`;
  if (r) return s + `<p class="lead">✓ Hatırlatma kuruldu: her gün saat <b>${pad2(r.h)}:00</b>.</p>`
    + `<p class="foot">Takvimde “${REM_TITLE}” adıyla durur. Bildirim gelmiyorsa telefonunun ayarlarında takvim uygulamasının bildirimlerine bak. Kaldırmak için takvimde o etkinliği sil (“bütün etkinlikler”).</p>`
    + `<button class="ghost" data-act="remre">Kuramadım / saati değiştir</button></section>`;
  const g = `<a class="${IOS ? "secondary" : "primary"}" href="${esc(remGoogle(h))}" target="_blank" rel="noopener" data-act="remset" data-how="g">Google Takvim'e ekle${IOS ? "" : " (Android)"}</a>`;
  const f = WEB ? `<a class="${IOS ? "primary" : "secondary"}" href="h/${pad2(h)}.ics" data-act="remset" data-how="i">Telefonun takvimine ekle${IOS ? "" : " (iPhone)"}</a>` : "";
  return s + `<p class="lead">Ezber her gün birkaç dakikalık tekrarla olur. Telefonunun takvimi sana her gün seçtiğin saatte <b>“${REM_TITLE}”</b> diye bildirim göndersin; bildirimdeki bağlantı uygulamayı açar.</p>`
    + `<label class="rl">Saat <select id="remh" aria-label="Hatırlatma saati">${REMH.map(x => `<option value="${x}"${x === h ? " selected" : ""}>${pad2(x)}:00</option>`).join("")}</select></label>`
    + `<div class="cta">${IOS ? f + g : g + f}</div>`
    + `<p class="foot">Açılan takvim ekranında <b>Kaydet</b> (ya da <b>Ekle</b>) düğmesine basman gerekir. Uygulama kendisi bildirim gönderemez ve hiçbir veri toplamaz; hatırlatmayı telefonunun kendi takvimi yapar.</p></section>`;
}

/* ---------- Araçlar ---------- */
function vTools(){
  let h = `<div class="bk"><button class="x" data-act="go" data-v="home" aria-label="Geri">←</button><h2>Araçlar</h2></div>`;
  h += vOffline(false) || (WEB ? "" : `<section class="panel"><div class="lh">İnternetsiz kullanım</div><p class="foot">Bu bağlantıda sesler internetten çalınır. Sesleri telefona indirip internetsiz kullanma, uygulamanın kendi sitesi yayına girince açılacak.</p></section>`);
  h += vReminder();
  h += vBackup();
  h += `<section class="panel"><div class="lh">Ana ekrana ekle</div>`
    + (STANDALONE ? `<p class="lead">✓ Uygulama ana ekranından açılmış.</p>`
      : (deferred ? `<button class="secondary" data-act="install">Ana ekrana ekle</button>` : "")
        + `<p class="foot"><b>Android (Chrome):</b> sağ üstteki ⋮ menüsüne dokun → <b>Ana ekrana ekle</b> (ya da <b>Uygulamayı yükle</b>).</p>`
        + `<p class="foot"><b>iPhone (Safari):</b> alttaki Paylaş düğmesine (kare ve yukarı ok) dokun → <b>Ana Ekrana Ekle</b>.</p>`)
    + `</section>`;
  h += `<section class="panel"><div class="lh">Ayarlar</div><label class="sw"><input type="checkbox" data-act="snd"${S.cfg.snd ? " checked" : ""}> Doğru / yanlış sesleri</label></section>`;
  h += `<button class="secondary wide" data-act="go" data-v="how">Nasıl çalışır?</button>`;
  return h;
}
function vHow(){
  return `<div class="bk"><button class="x" data-act="go" data-v="tools" aria-label="Geri">←</button><h2>Nasıl çalışır?</h2></div>`
  + `<section class="panel prose"><div class="lh">Hangi kelimeler?</div><p>İlk 450 kelime, İngilizce konuşmada en sık geçenlerdir (Seviye 1–30). İki kaynak birlikte kullanıldı: gerçek, senaryosuz konuşmalardan çıkarılmış <b>NGSL-Spoken 1.2</b> ve 51 milyon kelimelik Amerikan film ve dizi altyazısından çıkarılmış <b>SUBTLEX-US</b>. Bir kelimenin iki listedeki sırasının ortalaması alındı. Bu 450 kelime, gündelik konuşmada geçen kelimelerin yaklaşık %80'ini oluşturur; en sık olanlar önce gelir.</p><p>Sonraki 60 kelime (Seviye 31–34) sıklık listesinden değil, <b>günlük hayattan</b> seçildi: yurt dışına yeni giden birinin ilk günlerde en çok ihtiyaç duyacağı kelimeler (yolculuk, otel ve şehir, yemek, sağlık ve acil durum, alışveriş ve para).</p><p>Son 30 kelime (Seviye 35–36) iki ölçütle seçildi: <b>çok kullanılan</b> (yarısı sıklık sıralamasında 450'nin hemen ardından gelir, öteki yarısı film ve dizi konuşmalarında çok sık geçer) ve <b>her gün lazım olan</b>: kibarlık ve anlaşma sözleri (excuse me, welcome, repeat, slowly, spell), zaman, aile, şehir, banka, ev ve kira.</p></section>`
  + `<section class="panel prose"><div class="lh">Seviyeler</div><p>Her seviye 15 kelime ve 3'er kelimelik 5 turdan oluşur. Her turda önce 3 kelimenin kartını görürsün (anlamı, okunuşu, sesi, kalıpları). Sonra her kelimeye bir telaffuz sorusu gelir: sırayla ya sesi dinleyip kelimeyi bulursun ya da kelimeyi görüp doğru okunuşunu seçersin. Ardından kelimeleri Türkçeleriyle eşleştirirsin. 2. turdan itibaren bu eşleştirmeye önceki turlardan 3 kelime de karışır; böylece seviye boyunca eski kelimeler tekrar tekrar karşına çıkar. Turun en sonunda <b>yazarak hatırlama</b> gelir: her kelimenin Türkçesini görür, İngilizcesini harflerden kendin dizersin (seçenek yok). Ezber en çok burada, kelimeyi akıldan çağırırken yerleşir.</p><p><b>Yanlış kelime peşini bırakmaz:</b> yanlış yaptığın kelime, aynı derste iki kez doğru yapana kadar yeniden sorulur.</p><p><b>Ezber sınavı:</b> 5 tur bitince seviyenin 15 kelimesi tek tek sorulur. Hepsini doğru yapmadan seviye bitmiş sayılmaz. Bitince istersen 15 kelimeyi bir kez daha tekrar edersin ya da sıradaki seviyeye geçersin. Seviyeler sırayla açılır.</p></section>`
  + `<section class="panel prose"><div class="lh">Bitirdiğini yeniden yapmak</div><p>“Seviyeler” ekranında bir seviyeye dokununca turları ayrı ayrı görünür. Bitirdiğin her turun yanında <b>Yeniden</b> düğmesi vardır: yalnız o 3 kelimeyi baştan çalışırsın. Bitmiş seviyede <b>Baştan yap</b> (5 tur ve ezber sınavı) ve <b>15 kelimeyi tekrar et</b>; yarıda duran seviyede <b>Baştan başla</b> düğmesi çıkar. Yeniden yapmak ilerlemeni silmez; yalnız yanlış yaptığın kelime ertesi gün yeniden sorulur.</p></section>`
  + `<section class="panel prose"><div class="lh">Günlük hedef ve seri</div><p>Günlük hedef şunlardan biriyle tamamlanır: <b>günlük tekrarı bitirmek</b>, <b>bir seviyeyi bitirmek</b> (yeni ya da baştan) ya da bir seviyenin 15 kelimelik tekrarını bitirmek. Hedefi üst üste tamamladığın günler “gün seri” olarak sayılır. Yeni kelimeye yetişemediğin gün yalnız tekrarı yapman da seriyi korur.</p></section>`
  + `<section class="panel prose"><div class="lh">Günlük tekrar</div><p>Seviyede öğrendiğin her kelime ertesi gün günlük tekrara girer. Ana ekrandaki “Günlük tekrar” yalnız zamanı gelen kelimeleri sorar, yeni kelime getirmez. Böylece eski kelimeler unutulmaz. <b>Ezberin asıl yapıldığı yer burasıdır.</b> Bu yüzden kural şudur: <b>önce tekrar, sonra yeni kelime.</b> Zamanı gelen tekrar bitmeden yeni seviye açılmaz; ana ekrandaki büyük düğme seni önce tekrara götürür.</p><p>O gün sorulacak kelime yoksa menüde <b>Karışık tekrar</b> çıkar: öğrendiğin kelimelerden, en uzun süredir sorulmayan 20 tanesi. İstediğin kadar tur atabilirsin. Buradaki doğru cevaplar kelimenin sıradaki tekrar gününü değiştirmez; yanlış yaptığın kelime ertesi gün yeniden sorulur.</p></section>`
  + `<section class="panel prose"><div class="lh">Kutu sistemi (aralıklı tekrar)</div><p>Her kelime bir kutudadır. Doğru bildikçe bir üst kutuya çıkar ve daha seyrek sorulur: 1 gün, 2 gün, 4 gün, 7 gün, 14 gün, 30 gün sonra. Yanlış yaparsan aynı derste, iki kez doğru yapana kadar yeniden sorulur ve ertesi gün yine gelir. Böylece her kelime tam unutulmaya başlarken karşına çıkar.</p><p><b>Tekrarda kelime akıldan çağrılır.</b> Günlük tekrarda üç soru türü dönüşümlü gelir: Türkçesini görüp İngilizcesini <b>harflerden kendin dizersin</b> (seçenek yok), kelimeyi <b>yalnız duyup</b> (yazısı olmadan) anlamını bulursun, cümledeki boşluğu doldurursun. Hazır seçenekler arasından tanımak kolaydır ama çabuk unutulur; kelimeyi kendin hatırlamaya çalışmak ezberi asıl güçlendiren şeydir. Hatırlayamadığında <b>“Hatırlamadım, cevabı göster”</b>e bas: doğrusunu görürsün, kelime aynı derste yeniden sorulur.</p></section>`
  + `<section class="panel prose"><div class="lh">Ne zaman “ezberlendi” sayılır?</div><p>Şu dördü birlikte olunca:</p><ul><li>En az 3 farklı günde doğru bildin.</li><li>En az bir kez Türkçesini görüp İngilizcesini buldun.</li><li>En az bir kez sesini duyup doğru seçtin.</li><li>Son doğru cevabı en az 4 gün aradan sonra verdin (kalıcı hafıza).</li></ul><p>En erken yaklaşık bir hafta sürer. Ezberlenmiş bir kelimeyi yanlış bilirsen sayaç 1 düşer; yeniden ezberlenince geri sayılır. Sayaç her zaman o anki gerçeği gösterir.</p></section>`
  + `<section class="panel prose"><div class="lh">Okunuş ve sesler</div><p>Türkçe harfli okunuş <b>yaklaşıktır</b>; vurgulu hece kalın yazılır. Türkçede olmayan seslerde (th, w, geniş e, Amerikan r…) kartta uyarı ve ipucu çıkar. En doğrusu sesi dinlemek.</p><p>Sesler insan kaydı değildir; <b>Kokoro</b> adlı yapay ses motoruyla üretildi (Amerikan okunuşu, bir kadın ve bir erkek sesi). Her kayıt bir konuşma tanıma programıyla (Whisper) dinlenip denetlendi.</p></section>`
  + `<section class="panel prose"><div class="lh">Gizlilik</div><p>Hiçbir veri toplanmaz: hesap, e-posta ya da kişisel bilgi yok. İlerlemen yalnız bu telefonda saklanır. Uygulama başka bir siteye bağlanmaz.</p><p>Günlük hatırlatmayı uygulama değil, telefonunun kendi takvimi yapar (Araçlar → Günlük hatırlatma). “Google Takvim'e ekle”ye basarsan Google Takvim açılır; etkinliği sen kaydedersin.</p></section>`
  + `<section class="panel prose"><div class="lh">Kaynaklar</div><p>Browne, C. ve Culligan, B. (2013, sürüm 1.2: 2017). <i>The New General Service List – Spoken</i>. newgeneralservicelist.com — Creative Commons Attribution-ShareAlike 4.0 lisansıyla. Bu uygulamadaki kelime listesi de aynı lisansla paylaşılır.</p><p>Brysbaert, M. ve New, B. (2009). Moving beyond Kučera and Francis: SUBTLEX-US. <i>Behavior Research Methods</i>, 41(4), 977–990.</p><p>Fonetik yazım: CMU Pronouncing Dictionary. Ses: Kokoro (kokoro-onnx).</p></section>`;
}

/* ---------- ilk açılış tanıtımı (15 Aralık 2026) ---------- */
/* Hiç ilerlemesi olmayan kişiye, ilk açılışta üç kısa ekran. Bitince ya da geçilince bir daha çıkmaz (S.cfg.intro). Denemeler tanıtımı
   localStorage'daki KEY + "-intro" işaretiyle atlar. */
const INTRO = [
  ["🧳", "Hoş geldin!", `Kelime Bavulu, konuşmada en çok lazım olan <b>${D.N} İngilizce kelimeyi</b> ezberletir.`, "Her kelime sesli; okunuşu Türkçe harflerle yazılı. Ücretsiz, hesap yok."],
  ["🔁", "Ezber tekrarla olur", "Kelimeler 3'er 3'er gelir: dinlersin, eşleştirirsin, harflerinden dizersin.", "Yanlış yaptığın kelime, doğru yapana kadar geri gelir. Her gün önce dünün tekrarı, sonra yeni kelimeler."],
  ["👆", "Tek düğme yeter", "Ana ekranda <b>Devam et</b>'e bas; sırada ne varsa uygulama onu açar.", "Günde 15–20 dakika yeter. Her gün aç; ezber azar azar, tekrar ede ede oturur."]
];
let introK = 0;
const needIntro = () => { try { return !S.cfg.intro && !Object.keys(S.w).length && !localStorage.getItem(KEY + "-intro"); } catch (e) { return false; } };
function vIntro(){
  const x = INTRO[introK], last = introK === INTRO.length - 1;
  return `<div class="introtop"><button class="ghost" data-act="introskip">Geç</button></div>`
    + `<section class="endc intro"><div class="big">${x[0]}</div><h2>${x[1]}</h2><p class="lead">${x[2]}</p><p class="foot">${x[3]}</p>`
    + `<div class="dots">${INTRO.map((_, i) => `<i class="${i === introK ? "on" : ""}"></i>`).join("")}</div></section>`
    + `<button class="primary wide" data-act="intronext" id="nextb">${last ? "Başla" : "İleri"}</button>`;
}

/* ---------- çizim ---------- */
function draw(top){
  const app = $("app");
  app.innerHTML = view === "intro" ? vIntro() : view === "home" ? vHome() : view === "run" ? vRun() : view === "end" ? vEnd() : view === "lvend" ? vLvEnd() : view === "exams" ? vExams() : view === "exintro" ? vExIntro()
    : view === "exres" ? vExRes() : view === "words" ? vWords() : view === "det" ? vDet() : view === "wrongs" ? vWrongs() : view === "tools" ? vTools() : view === "how" ? vHow() : vHome();
  app.className = "v-" + view;
  if (top) window.scrollTo(0, 0);
}
function go(v, bonus){
  if (v === "home" && L && !L.done && view === "run") L = null;
  const from = view;
  if (v === "home") wordsY = -1;
  view = v;
  if (v === "words") {      /* karttan ya da dersten dönünce kaldığı yere; ana ekrandan gelince sıradaki seviyeye; "Bonus bölümler" düğmesinden gelince bonus bölümlere */
    draw(false);
    const bp = bonus && document.getElementById("bonus");
    if (bp) window.scrollTo(0, Math.max(0, bp.getBoundingClientRect().top + window.scrollY - 70));
    else if (wordsY >= 0 && from !== "home") window.scrollTo(0, wordsY);
    else {
      const dh = document.querySelector('.dh[aria-expanded="true"]'), el = document.querySelector(".day.cur") || (dh && dh.parentNode);
      window.scrollTo(0, 0);
      if (el && el.getBoundingClientRect().top > window.innerHeight * .55) window.scrollTo(0, Math.max(0, el.getBoundingClientRect().top - 90));
    }
    wordsY = -1; return;
  }
  draw(true);
}
document.addEventListener("click", e => {
  const b = e.target.closest("[data-act]"); if (!b || b.disabled) return;
  const act = b.dataset.act;
  if (act === "intronext" || act === "introskip") {
    if (act === "intronext" && introK < INTRO.length - 1) { introK++; return draw(true); }
    S.cfg.intro = 1; persist(); view = "home"; return draw(true);
  }
  if (act === "say") return play(+b.dataset.n);
  if (act === "slow") return play(+b.dataset.n, .8);
  if (act === "go") { if (b.dataset.v === "home") L = null; return go(b.dataset.v, !!b.dataset.b); }
  if (act === "start") return start(b.dataset.k);
  if (act === "lv") return start("lv", b.dataset.k);
  if (act === "lvt") return start("lvt", b.dataset.k);
  if (act === "lvb") return start("lvb", b.dataset.k);
  if (act === "tur") return start("tur", b.dataset.k, +b.dataset.r);
  if (act === "ml") return mTap("l", +b.dataset.i);
  if (act === "mr") return mTap("r", +b.dataset.i);
  if (act === "next") {
    if (!A && L.items[L.k].k !== "card" && L.items[L.k].k !== "info") return;
    const r = M.next(L); persist();
    if (r.round >= 0 && !r.last) toast(r.round + 1 >= L.R ? `✓ ${L.R} turun hepsi bitti` : `✓ Tur ${r.round + 1} / ${L.R} bitti`);
    return showItem();
  }
  if (act === "pick") { if (A) return; const i = +b.dataset.i; return answer(i === Q.ans, i); }
  if (act === "tile") { if (A) return; Q.built.push(+b.dataset.i); return draw(); }
  if (act === "untile") { if (A) return; Q.built.splice(+b.dataset.i, 1); return draw(); }
  if (act === "clr") { Q.built = []; return draw(); }
  if (act === "chk") { const w = Q.built.map(i => Q.tiles[i]).join(""); return answer(w === Q.target, -1, Q.built.slice()); }
  /* hatırlamadım (16 Aralık 2026): yanlış sayılır, doğrusu gösterilir, kelime aynı derste yeniden sorulur. Eskiden hatırlamayan kişi
     ilerlemek için rastgele harf dizip "Kontrol et"e basmak zorundaydı. */
  if (act === "idk") { if (A || !Q || Q.t !== 33) return; return answer(false, -1, Q.built.slice()); }
  if (act === "quit") {
    const kind = L && L.kind, L0 = L;
    L = null;
    if (origin === "words") go("words"); else { view = "home"; draw(true); }
    return toast(kind === "sinav" ? "Sınav yarıda bırakıldı." : kind === "lv" && L0.single ? "Tur yarıda bırakıldı. Verdiğin cevaplar kaydedildi."
      : kind === "lv" && L0.was ? "Yarıda bırakıldı. Seviyen bitmiş olarak duruyor; verdiğin cevaplar kaydedildi."
      : kind === "lv" ? "Yarıda kaldı. Biten turlar kaydedildi; kaldığın yerden devam edersin." : "Yarıda bırakıldı. Verdiğin cevaplar kaydedildi.");
  }
  if (act === "exam") { back = {n: +b.dataset.n}; view = "exintro"; return draw(true); }
  if (act === "exstart") return start("sinav", +b.dataset.n);
  if (act === "det") { back = view === "det" ? back : view; if (view === "words") wordsY = window.scrollY; detail = b.dataset.w; view = "det"; draw(true); return setTimeout(() => play(BY[detail].af), 200); }
  if (act === "day") { openDay[+b.dataset.g] = b.getAttribute("aria-expanded") !== "true"; return draw(); }
  if (act === "dl") return dlStart();
  if (act === "dldel") { dl.del = 1; return draw(); }
  if (act === "dlno") { dl.del = 0; return draw(); }
  if (act === "dldel2") return dlDelete();
  if (act === "bkmake") { bk.m = 1; bk.code = ""; bk.copy = 0; draw(); bkMake().then(c => { bk.code = c; draw(); }).catch(() => { bk.m = 0; toast("Yedek hazırlanamadı."); draw(); }); return; }
  if (act === "bkput") { bk.m = 2; bk.msg = ""; bk.txt = ""; return draw(); }
  if (act === "bkno") { bk.m = 0; bk.msg = ""; return draw(); }
  if (act === "bkshare") { navigator.share({text: bkText(bk.code)}).catch(() => {}); return; }
  if (act === "bkcopy") {
    const t = bkText(bk.code);
    const ok = () => { bk.copy = 1; draw(); }, no = () => { bk.copy = 2; draw(); };
    try { navigator.clipboard.writeText(t).then(ok, no); } catch (err) { no(); }
    return;
  }
  if (act === "bkload") {
    const el = $("bkt"); bk.txt = el ? el.value : ""; bk.busy = true; draw();
    bkLoad(bk.txt).then(msg => { bk.busy = false; if (msg) { bk.msg = msg; draw(); } else { bk.m = 0; bk.msg = ""; bk.txt = ""; draw(); toast("Yedek yüklendi. İlerlemen birleştirildi."); } });
    return;
  }
  if (act === "remgo") { go("tools"); const el = $("rem"); if (el) window.scrollTo(0, Math.max(0, el.getBoundingClientRect().top + window.scrollY - 70)); return; }
  if (act === "remlater") { S.cfg.remNo = M.today(); persist(); return draw(); }
  if (act === "remset") { S.cfg.rem = {h: remHour(), d: M.today(), how: b.dataset.how}; persist(); setTimeout(() => { if (view === "tools") draw(); }, 800); return; }      /* bağlantı kendi işini yapar (takvim açılır) */
  if (act === "remre") { delete S.cfg.rem; persist(); return draw(); }
  if (act === "install") { if (deferred) { deferred.prompt(); deferred.userChoice.finally(() => { deferred = null; draw(); }); } return; }
});
document.addEventListener("change", e => {
  const b = e.target.closest("[data-act='snd']"); if (b) { S.cfg.snd = b.checked ? 1 : 0; persist(); }
  if (e.target.id === "remh") { S.cfg.remh = +e.target.value; persist(); draw(); }
});
document.addEventListener("input", e => { if (e.target.id === "bkt") bk.txt = e.target.value; });
window.addEventListener("beforeinstallprompt", e => { e.preventDefault(); deferred = e; if (view === "tools") draw(); });
/* gün değişince (gece 04:00) ya da uygulamaya geri dönülünce ana ekran tazelenir */
document.addEventListener("visibilitychange", () => { if (!document.hidden && (view === "home" || view === "end")) { if (view === "home") draw(); } });

/* ---------- service worker ---------- */
if (WEB && "serviceWorker" in navigator) {
  const had = !!navigator.serviceWorker.controller;
  navigator.serviceWorker.register("sw.js").then(reg => {
    reg.addEventListener("updatefound", () => { const nw = reg.installing; if (nw) nw.addEventListener("statechange", () => { if (nw.state === "activated" && had) toast("Yeni sürüm indi. Uygulamayı kapatıp açınca geçerli olur."); }); });
  }).catch(() => {});
}
if (DLOK) dlCount().then(() => { if (view === "home" || view === "tools") draw(); }).catch(() => {});
window.KB = {M, S, D, play, start, remGoogle, REMH, get L(){ return L; }, get Q(){ return Q; }, get A(){ return A; }, get view(){ return view; }, get lvR(){ return lvR; }, get dl(){ return dl; }, get ANUMS(){ return ANUMS; }, bkMake, bkLoad, bkText, BUILD};
if (needIntro()) view = "intro";
draw();
