/* Kelime Bavulu — ekranlar. Motor (kutu sistemi, soru türleri, esnek tempo, ezberlendi kuralı, sınavlar) motor.js'te.
   Sayfaya build.py şunları gömer: D (kelime verisi), AMB (seslerin toplam boyutu, MB), BUILD (derleme kimliği). */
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
const TNAME = {1: "dinleme", 2: "anlam", 3: "Türkçeden İngilizceye", 33: "Türkçeden İngilizceye (harflerle)", 4: "boşluk doldurma", 5: "cümle dinleme"};

/* ---------- durum ---------- */
let view = "home", L = null, Q = null, A = null, back = "home", detail = null, endR = null, examR = null, openDay = {}, how = 0, deferred = null;

/* ---------- ana ekran ---------- */
function vHome(){
  const T = M.today(), c = M.counts(), t = M.todo(T), p = M.plan(T), done = M.goalDone(T), sk = M.streak(T);
  const left = t.rev.length + t.nw.length, whole = Math.max(1, p.r0 + p.nt + p.ex), fr = done ? 1 : 1 - left / whole;
  const missing = offlineMissing();
  let h = `<header class="top">${LOGO}<div><h1>Kelime Bavulu</h1><p>Konuşmada en çok kullanılan 450 İngilizce kelime</p></div></header>`;
  if (missing) h += vOffline(true);
  h += `<section class="counter"><div class="big"><b>${fmt(c.mem)}</b><span>/ ${fmt(c.N)}</span></div><div class="lbl">Ezberlediğim kelime</div>`
    + `<div class="bar"><i style="width:${(100 * c.mem / c.N).toFixed(1)}%"></i><s style="width:${(100 * c.intro / c.N).toFixed(1)}%"></s></div>`
    + `<div class="sub">Öğrenmeye başladığım: <b>${fmt(c.intro)}</b>${c.bonusMem ? ` · Bonus: <b>${c.bonusMem}</b> / ${c.bonusN}` : ""}</div></section>`;
  h += `<section class="stats"><div><span class="ic">🔥</span><b>${sk}</b><small>gün seri</small></div><div><span class="ic">⭐</span><b>${fmt(S.xp)}</b><small>puan</small></div>`
    + `<div class="goal">${ring(fr)}<small>${done ? "Hedef tamam" : "Günlük hedef"}</small></div></section>`;
  if (left) {
    const parts = []; if (t.rev.length) parts.push(t.rev.length + " tekrar"); if (t.nw.length) parts.push(t.nw.length + " yeni");
    h += `<button class="main" data-act="start" data-k="gun"><span>Bugünün dersi</span><small>${parts.join(" + ")} · ~${Math.max(1, Math.round(t.sec / 60))} dk</small></button>`;
  } else {
    h += `<div class="donebox"><b>✓ Bugünün dersi bitti</b><span>${nextText(T, c)}</span></div>`;
    if (t.more) h += `<button class="secondary wide" data-act="start" data-k="ek">İstersen ${t.more} yeni kelime daha</button>`;
    else if (c.intro >= c.avail && c.avail < c.N) h += `<p class="note">Şimdilik hazır olan ${c.avail} kelimenin hepsine başladın. Yeni kelimeler sırayla eklenecek; o zamana kadar her gün tekrarlarını yap.</p>`;
  }
  const ex = M.exams().find(e => e.open && !e.r);
  if (ex) h += `<button class="exambar" data-act="exam" data-n="${ex.n}">🎓 <b>${ex.big ? "Büyük sınav" : ex.n + ". sınav"} hazır</b><span>${ex.from}–${ex.to}. kelimeler · ${ex.q} soru</span></button>`;
  const wr = M.wrongs().length;
  h += `<nav class="grid"><button data-act="go" data-v="words"><span>📚</span>Kelimelerim</button><button data-act="go" data-v="exams"><span>🎓</span>Sınavlar</button>`
    + `<button data-act="go" data-v="wrongs"><span>✍️</span>Yanlışlarım${wr ? `<em>${wr}</em>` : ""}</button><button data-act="go" data-v="tools"><span>🧰</span>Araçlar</button></nav>`;
  if (!missing && DLOK && dl.have >= 0) h += vOffline(false);
  h += `<p class="foot">Deneme sürümü · Şimdilik ilk ${c.avail} kelime (Gün 1–${Math.max(1, ...W.filter(x => !x.bs).map(x => x.g))}) hazır, kalanlar sırayla eklenecek.</p>`;
  return h;
}

/* yarın ne var: tekrar sayısı; yoksa yeni kelime; o da yoksa sıradaki tekrarın günü */
function nextText(T, c){
  const tm = M.dueList(T + 1).length;
  if (tm) return `Yarın ${tm} tekrar seni bekliyor.`;
  if (c.intro < c.avail) return "Yarın yeni kelimelerle devam.";
  const ds = Object.values(S.w).filter(s => s.b >= 1).map(s => s.due).filter(d => d > T);
  if (!ds.length) return "Yeni kelimeler eklenince devam.";
  const d = Math.min(...ds) - T;
  return `Sıradaki tekrar ${d} gün sonra. O zamana kadar dinlenebilirsin.`;
}

/* ---------- kelime kartı ---------- */
function cardHtml(x, inLesson){
  let h = `<div class="card"><div class="cw">${esc(x.w)}</div>`
    + `<div class="voices">${sayBtn(x.af, x.w + " kadın sesi", "lg")}<span>Kadın sesi</span>${sayBtn(x.am, x.w + " erkek sesi", "lg")}<span>Erkek sesi</span>`
    + `<button class="slow" data-act="slow" data-n="${x.af}">🐢 Yavaş</button></div>`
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
  if (it.k === "card") return h + `<div class="newtag">Yeni kelime</div>` + cardHtml(it.w, true) + `<button class="primary wide" data-act="next">Devam</button>`;
  const q = Q;
  h += `<div class="q"><div class="ql">${esc(q.label)}${exam ? "" : ""}</div>`;
  if (q.t === 1) h += `<div class="listen">${sayBtn(q.say, "Tekrar dinle", "xl")}${exam ? "" : `<button class="slow" data-act="slow" data-n="${q.say}">🐢 Yavaş</button>`}</div>`;
  else if (q.t === 2) h += `<div class="show"><b>${esc(q.show)}</b>${sayBtn(q.say, "Dinle")}</div>`;
  else if (q.t === 3 || q.t === 33) h += `<div class="show tr"><b>${esc(q.tr)}</b></div>`;
  else if (q.t === 4) h += `<div class="sent">${A ? kalHtml(q.k) : blankHtml(q.k)}</div><div class="sent-tr">${esc(q.k.t)}</div>`;
  else if (q.t === 5) h += `<div class="listen">${sayBtn(q.say, "Tekrar dinle", "xl")}${exam ? "" : `<button class="slow" data-act="slow" data-n="${q.say}">🐢 Yavaş</button>`}</div>`;
  if (q.t === 33) {
    const built = (A ? A.built : q.built) || [];
    h += `<div class="slots" aria-label="Dizdiğin kelime">${built.length ? built.map((ti, i) => `<button class="tile in" data-act="untile" data-i="${i}"${A ? " disabled" : ""}>${esc(q.tiles[ti])}</button>`).join("") : `<span class="ph">Harflere dokun</span>`}</div>`;
    h += `<div class="tiles">${q.tiles.map((c, i) => `<button class="tile" data-act="tile" data-i="${i}"${built.indexOf(i) >= 0 || A ? " disabled" : ""}>${esc(c)}</button>`).join("")}</div>`;
    if (!A) h += `<div class="two"><button class="secondary" data-act="clr"${built.length ? "" : " disabled"}>Sil</button><button class="primary" data-act="chk"${built.length ? "" : " disabled"}>Kontrol et</button></div>`;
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
      + `<button class="primary wide" data-act="next" id="nextb">Devam</button></div>`;
  }
  return h;
}
function showItem(){
  const it = L.items[L.k];
  A = null; Q = null;
  if (!it) return endLesson();
  const k0 = L.k, L0 = L, still = () => L === L0 && L.k === k0 && view === "run";      /* gecikmeli ses, kişi o arada ilerlediyse çalmaz */
  if (it.k === "card") { M.introduce(it.w); persist(); view = "run"; draw(true); setTimeout(() => { if (still()) play(it.w.af); }, 250); return; }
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
  if (L.kind === "sinav") { examR = Object.assign(M.examFinish(L), {n: L.arg, ok: L.ok, bad: L.bad, wrong: L.wrong, xp: L.xp}); persist(); view = "exres"; draw(true); return; }
  endR = Object.assign(M.finish(L), {xp: L.xp, ok: L.ok, bad: L.bad, kind: L.kind, newN: L.newN, revN: L.revN}); persist();
  view = "end"; draw(true);
}
function start(kind, arg){
  L = kind === "sinav" ? M.exam(arg) : M.lesson(kind, arg);
  persist();
  if (!L.items.length) { toast(kind === "yanlis" ? "Çalışılacak yanlış yok." : "Şu an yapılacak bir şey yok."); L = null; return; }
  L.k = 0; showItem();
}
function vEnd(){
  const r = endR;
  let h = `<section class="endc"><div class="big">${r.goal && (r.kind === "gun" || r.kind === "ek") ? "🎉" : "👍"}</div><h2>${r.kind === "yanlis" ? "Çalışma bitti" : r.goal ? "Bugünün dersi tamam!" : "Ders bitti"}</h2>`
    + `<div class="endst"><div><b>+${r.xp}</b><small>puan</small></div><div><b>${r.streak}</b><small>gün seri 🔥</small></div><div><b>${r.mem > 0 ? r.mem : 0}</b><small>bugün ezberlenen</small></div></div>`
    + `<p>${r.ok} doğru · ${r.bad} yanlış${r.newN ? ` · ${r.newN} yeni kelime` : ""}</p>`
    + `<p class="lead">${r.tomorrow ? `Yarın <b>${r.tomorrow}</b> tekrar seni bekliyor. Kelimeler unutulmaya başlamadan sorulur; her gün birkaç dakika yeter.` : nextText(M.today(), M.counts())}</p></section>`;
  const t = M.todo();
  h += `<button class="primary wide" data-act="go" data-v="home">Ana ekran</button>`;
  if (r.goal && t.more) h += `<button class="secondary wide" data-act="start" data-k="ek">İstersen ${t.more} yeni kelime daha</button>`;
  return h;
}

/* ---------- sınavlar ---------- */
function vExams(){
  let h = `<div class="bk"><button class="x" data-act="go" data-v="home" aria-label="Geri">←</button><h2>Sınavlar</h2></div>`
    + `<p class="lead">Her 50 yeni kelimede bir karışık sınav açılır: 25 soru (20'si o 50 kelimeden, 5'i öncekilerden), bütün soru türleri, ipucu yok. Sınavda yanlış yaptığın kelime yeniden sık sorulmaya başlar ve Yanlışlarım'a girer. Sonda 60 soruluk büyük sınav var.</p><div class="exl">`;
  M.exams().forEach(e => {
    h += `<div class="exr${e.open ? "" : " lock"}"><div><b>${e.big ? "🏆 Büyük sınav" : "🎓 " + e.n + ". sınav"}</b><small>${e.big ? "450 kelimenin hepsinden" : e.from + "–" + e.to + ". kelimeler"} · ${e.q} soru</small></div>`
      + (e.open ? `<button class="secondary" data-act="exam" data-n="${e.n}">${e.r ? `Yeniden (en iyi %${e.r.b})` : "Başla"}</button>` : `<span class="lk">🔒 ${e.to} kelimede açılır</span>`) + `</div>`;
  });
  return h + `</div>`;
}
function vExIntro(){
  const e = M.exams().find(x => x.n === back.n);
  return `<div class="bk"><button class="x" data-act="go" data-v="exams" aria-label="Geri">←</button><h2>${e.big ? "Büyük sınav" : e.n + ". sınav"}</h2></div>`
    + `<section class="panel"><p class="lead">${e.q} soru · ${e.big ? "450 kelimenin hepsinden" : e.from + "–" + e.to + ". kelimelerden"}. İpucu ve yavaş dinleme yok. Her doğru +20 puan.</p>`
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
  const c = M.counts();
  let h = `<div class="bk"><button class="x" data-act="go" data-v="home" aria-label="Geri">←</button><h2>Kelimelerim</h2></div>`
    + `<div class="legend"><span class="ch ezber">ezberlendi</span><span class="ch ogren">öğreniliyor</span><span class="ch yok">başlanmadı</span><span class="ch lock">yakında</span></div>`
    + `<p class="foot">Ezberlenen <b>${c.mem}</b> · öğreniliyor <b>${c.intro - c.mem}</b> · hazır <b>${c.avail}</b> / ${c.N}. Bir kelimeye dokununca kartı açılır.</p>`;
  for (let g = 1; g <= 30; g++) {
    const ws = D.ALL.filter(a => a[1] === g), have = ws.filter(a => BY[a[0]]), em = have.filter(a => M.memo(BY[a[0]])).length;
    const open = openDay[g] !== undefined ? openDay[g] : have.length > 0;
    h += `<section class="day${have.length ? "" : " locked"}"><button class="dh" data-act="day" data-g="${g}"><b>Gün ${g}</b><span>${have.length ? `${em} / ${ws.length} ezber` : "yakında"}</span><i>${open ? "▾" : "▸"}</i></button>`;
    if (open) h += `<div class="chips">` + ws.map(a => {
      const x = BY[a[0]];
      return x ? `<button class="ch ${M.status(x)}" data-act="det" data-w="${esc(x.w)}">${esc(x.w)}</button>` : `<span class="ch lock">${esc(a[0])}</span>`;
    }).join("") + `</div>`;
    h += `</section>`;
  }
  h += `<section class="panel"><div class="lh">Bonus bölümler</div><p class="foot">450 kelimenin dışında; ayrı sayılır.</p>`;
  D.B.forEach(b => {
    const bc = c.bonus[b.id] || {n: 0, N: b.n, mem: 0};
    h += `<div class="exr${bc.n ? "" : " lock"}"><div><b>${esc(b.ad)}</b><small>${b.n} kelime${bc.n ? ` · ezber ${bc.mem} / ${b.n}` : ""}</small></div>`
      + (bc.n ? (S.bs[b.id] === undefined ? `<button class="secondary" data-act="bstart" data-b="${b.id}">Başlat</button>` : `<span class="lk">başladı</span>`) : `<span class="lk">yakında</span>`) + `</div>`;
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
      + `<p class="foot">${s.b === 0 ? "Bugünün dersinde sorulacak." : dd <= 0 ? "Bugün sorulacak." : dd === 1 ? "Yarın sorulacak." : dd + " gün sonra sorulacak."}</p></section>`;
  } else h += `<p class="foot">Bu kelimeye henüz başlamadın; sırası gelince günün dersinde karşına çıkar.</p>`;
  return h;
}

/* ---------- Yanlışlarım ---------- */
function vWrongs(){
  const ws = M.wrongs();
  let h = `<div class="bk"><button class="x" data-act="go" data-v="home" aria-label="Geri">←</button><h2>Yanlışlarım</h2></div>`
    + `<p class="lead">Son zamanlarda yanlış yaptığın ve henüz yerine oturmamış kelimeler. Doğru bildikçe listeden kendiliğinden çıkarlar.</p>`;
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
   Kod: {v:1, w, xp, gd, ex, bd, bs} → JSON → gzip → base64url. CompressionStream yoksa sıkıştırmasız: KB1J-… */
const bk = {m: 0, code: "", copy: 0, txt: "", msg: "", busy: false};
const b64u = u => { let s = ""; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return btoa(s).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); };
const unb64u = t => { const s = atob(t.replace(/-/g, "+").replace(/_/g, "/")), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); return u; };
const gz = async (u, on) => new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(on ? new CompressionStream("gzip") : new DecompressionStream("gzip"))).arrayBuffer());
async function bkMake(){
  const o = {v: 1, w: S.w, xp: S.xp, gd: S.gd, ex: S.ex, bd: S.bd, bs: S.bs};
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

/* ---------- Araçlar ---------- */
function vTools(){
  let h = `<div class="bk"><button class="x" data-act="go" data-v="home" aria-label="Geri">←</button><h2>Araçlar</h2></div>`;
  h += vOffline(false) || (WEB ? "" : `<section class="panel"><div class="lh">İnternetsiz kullanım</div><p class="foot">Bu bağlantıda sesler internetten çalınır. Sesleri telefona indirip internetsiz kullanma, uygulamanın kendi sitesi yayına girince açılacak.</p></section>`);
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
  + `<section class="panel prose"><div class="lh">Hangi kelimeler?</div><p>İngilizce konuşmada en sık geçen 450 kelime. İki kaynak birlikte kullanıldı: gerçek, senaryosuz konuşmalardan çıkarılmış <b>NGSL-Spoken 1.2</b> ve 51 milyon kelimelik Amerikan film ve dizi altyazısından çıkarılmış <b>SUBTLEX-US</b>. Bir kelimenin iki listedeki sırasının ortalaması alındı. Bu 450 kelime, gündelik konuşmada geçen kelimelerin yaklaşık %80'ini oluşturur. 30 güne bölündü, en sık olanlar önce gelir.</p></section>`
  + `<section class="panel prose"><div class="lh">Günlük ders</div><p>Her gün önce zamanı gelen tekrarlar, sonra yeni kelimeler gelir. Günde 15 yeni kelimeyle başlanır; tekrarlar birikince yeni kelime sayısı kendiliğinden azalır, böylece ders yaklaşık 15 dakikayı geçmez. İstersen günün dersinden sonra 5 yeni kelime daha alabilirsin.</p></section>`
  + `<section class="panel prose"><div class="lh">Kutu sistemi (aralıklı tekrar)</div><p>Her kelime bir kutudadır. Doğru bildikçe bir üst kutuya çıkar ve daha seyrek sorulur: 1 gün, 2 gün, 4 gün, 7 gün, 14 gün, 30 gün sonra. Yanlış yaparsan aynı derste birkaç soru sonra yeniden sorulur ve ertesi gün yine gelir. Böylece her kelime tam unutulmaya başlarken karşına çıkar.</p></section>`
  + `<section class="panel prose"><div class="lh">Ne zaman “ezberlendi” sayılır?</div><p>Şu dördü birlikte olunca:</p><ul><li>En az 3 farklı günde doğru bildin.</li><li>En az bir kez Türkçesini görüp İngilizcesini buldun.</li><li>En az bir kez sesini duyup doğru seçtin.</li><li>Son doğru cevabı en az 4 gün aradan sonra verdin (kalıcı hafıza).</li></ul><p>En erken yaklaşık bir hafta sürer. Ezberlenmiş bir kelimeyi yanlış bilirsen sayaç 1 düşer; yeniden ezberlenince geri sayılır. Sayaç her zaman o anki gerçeği gösterir.</p></section>`
  + `<section class="panel prose"><div class="lh">Okunuş ve sesler</div><p>Türkçe harfli okunuş <b>yaklaşıktır</b>; vurgulu hece kalın yazılır. Türkçede olmayan seslerde (th, w, geniş e, Amerikan r…) kartta uyarı ve ipucu çıkar. En doğrusu sesi dinlemek.</p><p>Sesler insan kaydı değildir; <b>Kokoro</b> adlı yapay ses motoruyla üretildi (Amerikan okunuşu, bir kadın ve bir erkek sesi). Her kayıt bir konuşma tanıma programıyla (Whisper) dinlenip denetlendi.</p></section>`
  + `<section class="panel prose"><div class="lh">Gizlilik</div><p>Hiçbir veri toplanmaz: hesap, e-posta ya da kişisel bilgi yok. İlerlemen yalnız bu telefonda saklanır. Uygulama başka bir siteye bağlanmaz.</p></section>`
  + `<section class="panel prose"><div class="lh">Kaynaklar</div><p>Browne, C. ve Culligan, B. (2013, sürüm 1.2: 2017). <i>The New General Service List – Spoken</i>. newgeneralservicelist.com — Creative Commons Attribution-ShareAlike 4.0 lisansıyla. Bu uygulamadaki kelime listesi de aynı lisansla paylaşılır.</p><p>Brysbaert, M. ve New, B. (2009). Moving beyond Kučera and Francis: SUBTLEX-US. <i>Behavior Research Methods</i>, 41(4), 977–990.</p><p>Fonetik yazım: CMU Pronouncing Dictionary. Ses: Kokoro (kokoro-onnx).</p></section>`;
}

/* ---------- çizim ---------- */
function draw(top){
  const app = $("app");
  app.innerHTML = view === "home" ? vHome() : view === "run" ? vRun() : view === "end" ? vEnd() : view === "exams" ? vExams() : view === "exintro" ? vExIntro()
    : view === "exres" ? vExRes() : view === "words" ? vWords() : view === "det" ? vDet() : view === "wrongs" ? vWrongs() : view === "tools" ? vTools() : view === "how" ? vHow() : vHome();
  app.className = "v-" + view;
  if (top) window.scrollTo(0, 0);
}
function go(v){
  if (v === "home" && L && !L.done && view === "run") L = null;
  view = v; draw(true);
}
document.addEventListener("click", e => {
  const b = e.target.closest("[data-act]"); if (!b || b.disabled) return;
  const act = b.dataset.act;
  if (act === "say") return play(+b.dataset.n);
  if (act === "slow") return play(+b.dataset.n, .8);
  if (act === "go") { if (b.dataset.v === "home") L = null; return go(b.dataset.v); }
  if (act === "start") return start(b.dataset.k);
  if (act === "next") { if (!A && L.items[L.k].k === "q") return; L.k++; return showItem(); }
  if (act === "pick") { if (A) return; const i = +b.dataset.i; return answer(i === Q.ans, i); }
  if (act === "tile") { if (A) return; Q.built.push(+b.dataset.i); return draw(); }
  if (act === "untile") { if (A) return; Q.built.splice(+b.dataset.i, 1); return draw(); }
  if (act === "clr") { Q.built = []; return draw(); }
  if (act === "chk") { const w = Q.built.map(i => Q.tiles[i]).join(""); return answer(w === Q.target, -1, Q.built.slice()); }
  if (act === "quit") {
    const exam = L && L.kind === "sinav";
    L = null; view = "home"; draw(true);
    return toast(exam ? "Sınav yarıda bırakıldı." : "Ders yarıda kaldı. Cevapların kaydedildi; kaldığın yerden devam edersin.");
  }
  if (act === "exam") { back = {n: +b.dataset.n}; view = "exintro"; return draw(true); }
  if (act === "exstart") return start("sinav", +b.dataset.n);
  if (act === "det") { back = view === "det" ? back : view; detail = b.dataset.w; view = "det"; draw(true); return setTimeout(() => play(BY[detail].af), 200); }
  if (act === "day") { const g = +b.dataset.g, cur = openDay[g] !== undefined ? openDay[g] : W.some(x => x.g === g); openDay[g] = !cur; return draw(); }
  if (act === "bstart") return start("bonus", b.dataset.b);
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
  if (act === "install") { if (deferred) { deferred.prompt(); deferred.userChoice.finally(() => { deferred = null; draw(); }); } return; }
});
document.addEventListener("change", e => { const b = e.target.closest("[data-act='snd']"); if (b) { S.cfg.snd = b.checked ? 1 : 0; persist(); } });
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
window.KB = {M, S, D, play, start, get L(){ return L; }, get Q(){ return Q; }, get A(){ return A; }, get view(){ return view; }, get dl(){ return dl; }, get ANUMS(){ return ANUMS; }, bkMake, bkLoad, bkText, BUILD};
draw();
